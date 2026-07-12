"""Conservative, resumable downloader for legally available local resources."""

from __future__ import annotations

import argparse
import logging
import mimetypes
import time
from datetime import date
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

import requests
import yaml
from pypdf import PdfReader
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from library_common import ROOT, load_resources, relative_to_root, sha256_file, suggested_filename, write_resources

LOG = logging.getLogger("resource_downloader")


def build_session(user_agent: str, retries: int, backoff: float) -> requests.Session:
    session = requests.Session()
    session.headers.update({"User-Agent": user_agent, "Accept": "application/pdf,application/zip;q=0.9,*/*;q=0.5"})
    retry = Retry(
        total=retries,
        connect=retries,
        read=retries,
        status=retries,
        backoff_factor=backoff,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=frozenset({"GET"}),
        respect_retry_after_header=True,
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session


def extension_for(url: str, content_type: str) -> str:
    content_type = content_type.split(";")[0].strip().lower()
    if content_type == "application/pdf":
        return ".pdf"
    if "zip" in content_type:
        return ".zip"
    suffix = Path(urlsplit(url).path).suffix.lower()
    if suffix in {".pdf", ".zip", ".md", ".txt"}:
        return suffix
    return mimetypes.guess_extension(content_type) or ".bin"


def destination_group(resource: dict[str, Any]) -> str:
    resource_type = resource.get("resource_type", "")
    if resource_type == "book":
        return "books"
    if resource_type == "article":
        return "papers"
    if resource_type in {"course", "lecture_notes", "thesis"}:
        return "lecture_notes"
    if resource_type == "slides":
        return "slides"
    if resource_type == "code_repository":
        return "code_archives"
    return "pdf"


def unique_target(path: Path) -> Path:
    """Return a non-existing v2/v3 path without silently overwriting a collision."""
    if not path.exists():
        return path
    version = 2
    while True:
        candidate = path.with_name(f"{path.stem}_v{version}{path.suffix}")
        if not candidate.exists():
            return candidate
        version += 1


def pdf_page_count(path: Path) -> int | None:
    if path.suffix.lower() != ".pdf":
        return None
    try:
        return len(PdfReader(str(path)).pages)
    except Exception:  # malformed metadata must not invalidate a legal download
        return None


def eligible(resource: dict[str, Any]) -> tuple[bool, str]:
    if not resource.get("open_access"):
        return False, "open_access is not true"
    if str(resource.get("license_status", "")).lower() == "unclear" and not resource.get("local_download_allowed"):
        return False, "license status is unclear and local download permission is not established"
    if not resource.get("url_direct_download"):
        return False, "no direct download URL"
    if resource.get("status") in {"failed", "duplicate"}:
        return False, f"catalog status is {resource.get('status')}"
    return True, "eligible"


def verify_existing(resource: dict[str, Any]) -> tuple[bool, str]:
    local_path = resource.get("local_path")
    if not local_path:
        return False, "no local_path"
    path = ROOT / local_path
    if not path.is_file():
        return False, "file missing"
    digest = sha256_file(path)
    expected = resource.get("sha256") or ""
    if expected and digest != expected:
        return False, f"checksum mismatch: expected {expected}, got {digest}"
    return True, digest


def download_one(
    session: requests.Session,
    resource: dict[str, Any],
    destination_root: Path,
    timeout: float,
    maximum_bytes: int,
    accepted_types: set[str],
    dry_run: bool,
) -> tuple[bool, str]:
    ok, reason = eligible(resource)
    if not ok:
        return False, f"SKIP: {reason}"
    if resource.get("downloaded"):
        verified, detail = verify_existing(resource)
        if verified:
            return True, f"EXISTS: {detail}"
        LOG.warning("Existing metadata failed verification for %s: %s", resource["resource_id"], detail)

    url = resource["url_direct_download"]
    if dry_run:
        return True, f"DRY-RUN: {url}"

    with session.get(url, timeout=timeout, allow_redirects=True, stream=True) as response:
        response.raise_for_status()
        content_type = response.headers.get("Content-Type", "").split(";")[0].strip().lower()
        if content_type not in accepted_types:
            return False, f"rejected MIME type {content_type or '<missing>'}"
        declared = int(response.headers.get("Content-Length") or 0)
        if declared > maximum_bytes:
            return False, f"declared size {declared} exceeds limit {maximum_bytes}"

        extension = extension_for(response.url, content_type)
        folder = destination_root / destination_group(resource)
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / suggested_filename(resource, extension)
        if target.exists() and (
            resource.get("local_path") == relative_to_root(target)
            or (resource.get("sha256") and resource.get("sha256") == sha256_file(target))
        ):
            current_hash = sha256_file(target)
            resource.update(
                downloaded=True,
                local_path=relative_to_root(target),
                file_size_bytes=target.stat().st_size,
                sha256=current_hash,
                page_count=resource.get("page_count") or pdf_page_count(target),
                date_downloaded=resource.get("date_downloaded") or date.today().isoformat(),
            )
            return True, f"EXISTS: {target.name}"
        target = unique_target(target)

        part = target.with_suffix(target.suffix + ".part")
        size = 0
        try:
            with part.open("wb") as output:
                for chunk in response.iter_content(chunk_size=1024 * 1024):
                    if not chunk:
                        continue
                    size += len(chunk)
                    if size > maximum_bytes:
                        raise ValueError(f"stream exceeded maximum size {maximum_bytes}")
                    output.write(chunk)
            part.replace(target)
        except Exception:
            part.unlink(missing_ok=True)
            raise

    digest = sha256_file(target)
    resource.update(
        downloaded=True,
        local_path=relative_to_root(target),
        file_size_bytes=target.stat().st_size,
        sha256=digest,
        page_count=resource.get("page_count") or pdf_page_count(target),
        date_downloaded=date.today().isoformat(),
    )
    return True, f"DOWNLOADED: {target.name} ({target.stat().st_size} bytes, sha256={digest})"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--topic")
    parser.add_argument("--priority", choices=["essential", "high", "medium", "optional"])
    parser.add_argument("--verify-only", action="store_true")
    parser.add_argument("--max-size-mb", type=float)
    args = parser.parse_args()

    policy = yaml.safe_load((ROOT / "config" / "download_policy.yaml").read_text(encoding="utf-8"))["download"]
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[logging.StreamHandler(), logging.FileHandler(ROOT / "catalog" / "download.log", encoding="utf-8")],
    )
    resources = load_resources()
    selected = [
        resource
        for resource in resources
        if (not args.topic or resource.get("topic") == args.topic)
        and (not args.priority or resource.get("priority") == args.priority)
    ]

    if args.verify_only:
        failures = 0
        for resource in selected:
            if not resource.get("downloaded"):
                continue
            ok, detail = verify_existing(resource)
            LOG.info("%s %s: %s", "OK" if ok else "FAIL", resource["resource_id"], detail)
            failures += int(not ok)
        return 1 if failures else 0

    session = build_session(policy["user_agent"], int(policy["retries"]), float(policy["retry_backoff_seconds"]))
    maximum_bytes = int((args.max_size_mb or policy["maximum_file_size_mb"]) * 1024 * 1024)
    destination_root = ROOT / policy["destination_root"]
    accepted_types = set(policy["accepted_mime_types"])
    failures = 0
    for resource in selected:
        try:
            ok, message = download_one(
                session,
                resource,
                destination_root,
                float(policy["timeout_seconds"]),
                maximum_bytes,
                accepted_types,
                args.dry_run,
            )
        except (requests.RequestException, OSError, ValueError) as exc:
            ok, message = False, f"ERROR: {type(exc).__name__}: {exc}"
        LOG.info("%s: %s", resource.get("resource_id"), message)
        failures += int(not ok and not message.startswith("SKIP:"))
        time.sleep(float(policy["minimum_delay_seconds"]))
    if not args.dry_run:
        write_resources(resources)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
