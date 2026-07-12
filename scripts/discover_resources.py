"""Generate reproducible bilingual discovery queries and import reviewed candidates."""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path

import yaml

from library_common import ROOT, atomic_write_text, load_resources, normalize_resource, write_resources

QUERY_PATTERNS = [
    '"{term}" lecture notes open access university',
    '"{term}" course exercises solutions site:edu',
    '"{term}" notes de cours démonstration université',
    '"{term}" filetype:pdf site:hal.science OR site:arxiv.org',
    '"{term}" official documentation tutorial',
]


def generate_queries() -> list[str]:
    topics = yaml.safe_load((ROOT / "config" / "topics.yaml").read_text(encoding="utf-8"))["topics"]
    queries: list[str] = []
    for topic in topics.values():
        for subtopic in topic["subtopics"]:
            term = subtopic.replace("_", " ")
            queries.extend(pattern.format(term=term) for pattern in QUERY_PATTERNS)
    return queries


def merge_candidates(path: Path) -> int:
    incoming = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(incoming, list):
        raise ValueError("Candidate file must contain a JSON list")
    resources = load_resources()
    existing = {resource.get("resource_id") for resource in resources}
    added = 0
    for candidate in incoming:
        candidate.setdefault("date_checked", date.today().isoformat())
        candidate.setdefault("status", "partially_verified")
        normalized = normalize_resource(candidate)
        if not normalized["resource_id"] or normalized["resource_id"] in existing:
            continue
        resources.append(normalized)
        existing.add(normalized["resource_id"])
        added += 1
    write_resources(resources)
    return added


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "catalog" / "discovery_queries.md")
    parser.add_argument("--merge", type=Path, help="Merge a manually reviewed JSON candidate list")
    args = parser.parse_args()
    queries = generate_queries()
    text = "# Requêtes de découverte reproductibles\n\n" + "\n".join(f"- `{query}`" for query in queries) + "\n"
    atomic_write_text(args.output, text)
    print(f"Wrote {len(queries)} queries to {args.output}")
    if args.merge:
        print(f"Merged {merge_candidates(args.merge)} reviewed candidates")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

