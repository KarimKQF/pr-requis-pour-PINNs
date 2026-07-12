"""Repository-level policy, schema, secret and size checks."""

from __future__ import annotations

import csv
import json
import re
import subprocess
from pathlib import Path

from library_common import (
    CATALOG_CSV,
    CATALOG_FIELDS,
    CATALOG_JSON,
    LEVELS,
    PRIORITIES,
    REQUIRED_FIELDS,
    ROOT,
    STATUSES,
    load_resources,
)

REQUIRED_PATHS = [
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CITATION.cff",
    ".gitignore",
    "pyproject.toml",
    "requirements.txt",
    "Makefile",
    "catalog/resources.csv",
    "catalog/resources.json",
    "catalog/resources.bib",
    "curriculum/00_parcours_global.md",
    "indexes/INDEX_GLOBAL.md",
    "scripts/download_resources.py",
    "scripts/validate_urls.py",
]
SECRET_PATTERNS = [
    re.compile(r"gh[opusr]_[A-Za-z0-9_]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]
FORBIDDEN_TRACKED_SUFFIXES = {".token", ".cookie", ".part", ".tmp", ".pyc"}


def tracked_files() -> list[Path]:
    output = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True)
    return [ROOT / line for line in output.splitlines() if line]


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    for relative in REQUIRED_PATHS:
        if not (ROOT / relative).exists():
            errors.append(f"missing required path: {relative}")

    resources = load_resources()
    seen: set[str] = set()
    for index, resource in enumerate(resources, 1):
        missing = [field for field in REQUIRED_FIELDS if field not in resource]
        if missing:
            errors.append(f"resource #{index} missing fields: {', '.join(missing)}")
        resource_id = resource.get("resource_id")
        if not resource_id:
            errors.append(f"resource #{index} has empty resource_id")
        elif resource_id in seen:
            errors.append(f"duplicate resource_id: {resource_id}")
        seen.add(resource_id)
        if resource.get("priority") not in PRIORITIES:
            errors.append(f"{resource_id}: invalid priority {resource.get('priority')}")
        if resource.get("level") not in LEVELS:
            errors.append(f"{resource_id}: invalid level {resource.get('level')}")
        if resource.get("status") not in STATUSES:
            errors.append(f"{resource_id}: invalid status {resource.get('status')}")
        if resource.get("license_status") == "unclear" and resource.get("redistribution_allowed"):
            errors.append(f"{resource_id}: unclear license cannot allow redistribution")
        if resource.get("downloaded") and not resource.get("sha256"):
            errors.append(f"{resource_id}: downloaded file has no sha256")

    if CATALOG_CSV.exists():
        with CATALOG_CSV.open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != CATALOG_FIELDS:
                errors.append("catalog/resources.csv header differs from canonical schema")
            csv_count = sum(1 for _ in reader)
        if csv_count != len(resources):
            errors.append(f"CSV/JSON row count mismatch: {csv_count} vs {len(resources)}")
    if CATALOG_JSON.exists():
        json.loads(CATALOG_JSON.read_text(encoding="utf-8"))

    ignored = subprocess.run(["git", "check-ignore", "local_library/probe.pdf"], cwd=ROOT, capture_output=True, text=True)
    if ignored.returncode != 0:
        errors.append("local_library/ is not ignored by Git")

    for path in tracked_files():
        relative = path.relative_to(ROOT).as_posix()
        if path.suffix.lower() in FORBIDDEN_TRACKED_SUFFIXES or path.name.startswith(".env"):
            errors.append(f"forbidden tracked file: {relative}")
        if path.is_file() and path.stat().st_size > 20 * 1024 * 1024:
            errors.append(f"tracked file exceeds 20 MiB: {relative}")
        if path.suffix.lower() == ".pdf":
            warnings.append(f"tracked PDF requires explicit redistribution audit: {relative}")
        if path.is_file() and path.stat().st_size < 5 * 1024 * 1024:
            try:
                text = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for pattern in SECRET_PATTERNS:
                if pattern.search(text):
                    errors.append(f"possible secret in {relative}: {pattern.pattern}")

    print(f"Resources: {len(resources)}")
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    print(f"Repository verification: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

