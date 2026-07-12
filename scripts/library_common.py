"""Shared helpers for the curated PINNs resource library."""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
CATALOG_DIR = ROOT / "catalog"
CATALOG_JSON = CATALOG_DIR / "resources.json"
CATALOG_CSV = CATALOG_DIR / "resources.csv"

CATALOG_FIELDS = [
    "resource_id",
    "title",
    "authors",
    "institution",
    "year",
    "resource_type",
    "topic",
    "subtopic",
    "language",
    "level",
    "url_landing_page",
    "url_direct_download",
    "official_source",
    "open_access",
    "license",
    "license_status",
    "redistribution_allowed",
    "downloaded",
    "local_path",
    "file_size_bytes",
    "sha256",
    "page_count",
    "priority",
    "quality_score",
    "relevance_score",
    "has_proofs",
    "has_exercises",
    "has_solutions",
    "has_code",
    "code_repository",
    "notes",
    "date_checked",
    "date_downloaded",
    "status",
    "doi",
    "arxiv_id",
    "sections_priority",
    "alternate_urls",
    "local_download_allowed",
    "local_download_basis",
]

REQUIRED_FIELDS = CATALOG_FIELDS[:34]
BOOL_FIELDS = {
    "official_source",
    "open_access",
    "redistribution_allowed",
    "downloaded",
    "has_proofs",
    "has_exercises",
    "has_solutions",
    "has_code",
    "local_download_allowed",
}
INTEGER_FIELDS = {"year", "file_size_bytes", "page_count", "quality_score", "relevance_score"}
PRIORITIES = {"essential", "high", "medium", "optional"}
LEVELS = {"prerequisite", "L3", "M1", "M2", "research"}
STATUSES = {"verified", "partially_verified", "link_only", "failed", "duplicate", "license_unclear"}


def load_resources(path: Path = CATALOG_JSON) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        data = data.get("resources", [])
    if not isinstance(data, list):
        raise ValueError(f"Expected a JSON list in {path}")
    return [dict(item) for item in data]


def atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8", newline="\n")
    temporary.replace(path)


def write_resources(resources: list[dict[str, Any]], path: Path = CATALOG_JSON) -> None:
    atomic_write_text(path, json.dumps(resources, ensure_ascii=False, indent=2) + "\n")


def as_bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if value is None:
        return False
    return str(value).strip().lower() in {"1", "true", "yes", "oui", "y"}


def as_int_or_none(value: Any) -> int | None:
    if value in (None, "", "null", "None"):
        return None
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


def normalize_resource(resource: dict[str, Any]) -> dict[str, Any]:
    normalized: dict[str, Any] = {}
    for field in CATALOG_FIELDS:
        value = resource.get(field)
        if field in BOOL_FIELDS:
            value = as_bool(value)
        elif field in INTEGER_FIELDS:
            value = as_int_or_none(value)
        elif field in {"authors", "alternate_urls", "sections_priority"}:
            if value is None:
                value = []
            elif isinstance(value, str):
                separator = ";" if ";" in value else ","
                value = [part.strip() for part in value.split(separator) if part.strip()]
            elif not isinstance(value, list):
                value = [str(value)]
        elif value is None:
            value = ""
        normalized[field] = value
    return normalized


def normalize_text(value: str) -> str:
    folded = unicodedata.normalize("NFKD", value or "")
    ascii_text = "".join(ch for ch in folded if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", " ", ascii_text.lower()).strip()


def canonical_url(url: str) -> str:
    if not url:
        return ""
    parts = urlsplit(url.strip())
    host = parts.netloc.lower().removeprefix("www.")
    path = re.sub(r"/{2,}", "/", parts.path).rstrip("/") or "/"
    ignored = {"utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "ref", "source"}
    query = urlencode(sorted((k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if k.lower() not in ignored))
    return urlunsplit((parts.scheme.lower() or "https", host, path, query, ""))


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_component(value: str, maximum: int = 70) -> str:
    clean = unicodedata.normalize("NFKD", value or "")
    clean = "".join(ch for ch in clean if not unicodedata.combining(ch))
    clean = re.sub(r"[^A-Za-z0-9]+", "_", clean).strip("_")
    return (clean or "Resource")[:maximum].rstrip("_")


def suggested_filename(resource: dict[str, Any], extension: str = ".pdf") -> str:
    authors = resource.get("authors") or [resource.get("institution") or "Unknown"]
    first_author = authors[0] if isinstance(authors, list) else str(authors).split(";")[0]
    year = resource.get("year") or "ND"
    short_title = "_".join(safe_component(str(resource.get("title", "Resource")), 60).split("_")[:7])
    resource_type = safe_component(str(resource.get("resource_type", "Document")), 24)
    language = safe_component(str(resource.get("language", "XX")).upper(), 5)
    return f"{year}_{safe_component(first_author, 35)}_{short_title}_{resource_type}_{language}{extension}"


def relative_to_root(path: Path) -> str:
    return path.resolve().relative_to(ROOT.resolve()).as_posix()


def markdown_escape(value: Any) -> str:
    return str(value or "").replace("|", "\\|").replace("\n", " ")


def count_by(resources: Iterable[dict[str, Any]], field: str, value: Any) -> int:
    return sum(1 for resource in resources if resource.get(field) == value)
