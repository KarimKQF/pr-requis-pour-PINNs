"""Normalize the canonical JSON catalog and generate CSV, BibTeX, README stats and report."""

from __future__ import annotations

import csv
import io
import json
import os
import platform
import re
import subprocess
from collections import Counter
from pathlib import Path
from typing import Any

from library_common import (
    CATALOG_CSV,
    CATALOG_DIR,
    CATALOG_FIELDS,
    CATALOG_JSON,
    ROOT,
    atomic_write_text,
    load_resources,
    normalize_resource,
    safe_component,
    write_resources,
)

PRIORITY_ORDER = {"essential": 0, "high": 1, "medium": 2, "optional": 3}


def csv_value(value: Any) -> str | int:
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, list):
        return "; ".join(str(item) for item in value)
    return "" if value is None else value


def render_bibtex(resources: list[dict[str, Any]]) -> str:
    entries: list[str] = []
    used: Counter[str] = Counter()
    for resource in resources:
        authors = resource.get("authors") or []
        author_text = " and ".join(authors) if isinstance(authors, list) else str(authors)
        first = safe_component(authors[0] if authors else resource.get("institution", "resource"), 24)
        base_key = f"{first}{resource.get('year') or 'nd'}{safe_component(resource.get('title', ''), 24)}".lower()
        used[base_key] += 1
        key = base_key if used[base_key] == 1 else f"{base_key}{used[base_key]}"
        entry_type = "article" if resource.get("resource_type") == "article" else "misc"
        fields = {
            "title": resource.get("title"),
            "author": author_text,
            "year": resource.get("year"),
            "url": resource.get("url_landing_page"),
            "note": f"{resource.get('resource_type', '')}; licence: {resource.get('license') or 'non établie'}",
        }
        if resource.get("doi"):
            fields["doi"] = resource["doi"]
        body = ",\n".join(
            f"  {name} = {{{str(value).replace('{', '').replace('}', '')}}}"
            for name, value in fields.items()
            if value not in (None, "", [])
        )
        entries.append(f"@{entry_type}{{{key},\n{body}\n}}")
    return "\n\n".join(entries) + ("\n" if entries else "")


def update_readme_stats(resources: list[dict[str, Any]], broken_count: int) -> None:
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    stats = (
        "<!-- CATALOG_STATS_START -->\n"
        f"- Ressources totales : {len(resources)}\n"
        f"- Vérifiées : {sum(r['status'] == 'verified' for r in resources)}\n"
        f"- Téléchargées localement : {sum(bool(r['downloaded']) for r in resources)}\n"
        f"- Liens seulement : {sum(r['status'] == 'link_only' for r in resources)}\n"
        f"- Licences incertaines : {sum(r['license_status'] == 'unclear' for r in resources)}\n"
        f"- Liens cassés : {broken_count}\n"
        "<!-- CATALOG_STATS_END -->"
    )
    text = re.sub(r"<!-- CATALOG_STATS_START -->.*?<!-- CATALOG_STATS_END -->", stats, text, flags=re.S)
    atomic_write_text(readme, text)


def command_output(command: list[str]) -> str:
    try:
        return subprocess.check_output(command, cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.CalledProcessError):
        return "indisponible"


def directory_size(path: Path) -> int:
    return sum(item.stat().st_size for item in path.rglob("*") if item.is_file()) if path.exists() else 0


def render_report(resources: list[dict[str, Any]], broken_count: int) -> str:
    types = Counter(resource["resource_type"] for resource in resources)
    repo_size = directory_size(ROOT)
    local_size = directory_size(ROOT / "local_library")
    tracked = command_output(["git", "ls-files"]).splitlines()
    tracked_size = sum((ROOT / path).stat().st_size for path in tracked if (ROOT / path).is_file())
    largest = sorted((item for item in ROOT.rglob("*") if item.is_file()), key=lambda p: p.stat().st_size, reverse=True)[:10]
    priorities = sorted(resources, key=lambda r: (PRIORITY_ORDER.get(r["priority"], 9), -(r["relevance_score"] or 0), r["title"]))[:20]
    lines = [
        "# Rapport de construction et de téléchargement",
        "",
        "## Environnement",
        "",
        f"- OS : {platform.platform()}",
        f"- Bureau : `{Path.home() / 'Desktop'}`",
        f"- Git : {command_output(['git', '--version'])}",
        f"- Python : {platform.python_version()}",
        f"- GitHub CLI : {command_output(['gh', '--version']).splitlines()[0]}",
        f"- Dépôt : `{ROOT}`",
        "",
        "## GitHub",
        "",
        "- URL : https://github.com/KarimKQF/pr-requis-pour-PINNs",
        f"- Branche : `{command_output(['git', 'branch', '--show-current'])}`",
        f"- Dernier commit : `{command_output(['git', 'rev-parse', '--short', 'HEAD'])}`",
        f"- État : `{command_output(['git', 'status', '--short']) or 'propre'}`",
        "",
        "## Ressources",
        "",
        f"- Total identifié : {len(resources)}",
        f"- Vérifié : {sum(r['status'] == 'verified' for r in resources)}",
        f"- Téléchargé localement : {sum(bool(r['downloaded']) for r in resources)}",
        f"- Lien seulement : {sum(r['status'] == 'link_only' for r in resources)}",
        f"- Livres open access : {sum(r['resource_type'] == 'book' and r['open_access'] for r in resources)}",
        f"- Cours/notes : {types['course'] + types['lecture_notes']}",
        f"- Articles : {types['article']}",
        f"- Ressources avec preuves : {sum(bool(r['has_proofs']) for r in resources)}",
        f"- Dépôts de code : {types['code_repository']}",
        f"- Vidéos : {types['video']}",
        f"- Ressources essentielles : {sum(r['priority'] == 'essential' for r in resources)}",
        "",
        "## Stockage",
        "",
        f"- Taille du dossier : {repo_size / 1024 / 1024:.2f} Mio",
        f"- Bibliothèque locale : {local_size / 1024 / 1024:.2f} Mio",
        f"- Fichiers suivis par Git : {tracked_size / 1024 / 1024:.2f} Mio",
        "- Fichiers les plus volumineux :",
        *[f"  - `{item.relative_to(ROOT).as_posix()}` — {item.stat().st_size / 1024 / 1024:.2f} Mio" for item in largest],
        "",
        "## Qualité",
        "",
        f"- Liens cassés : {broken_count}",
        f"- Doublons marqués : {sum(r['status'] == 'duplicate' for r in resources)}",
        f"- Licences incertaines : {sum(r['license_status'] == 'unclear' for r in resources)}",
        "- Résultats des tests : voir la dernière exécution de `python -m pytest`.",
        f"- Vérification manuelle requise : {sum(r['status'] in {'partially_verified', 'license_unclear'} for r in resources)} ressources.",
        "",
        "## Priorités — 20 premières ressources",
        "",
        *[f"{index}. **{r['title']}** — {r['topic']} ({r['priority']})" for index, r in enumerate(priorities, 1)],
        "",
        "## Actions non réalisées ou limites",
        "",
        "- Les ressources commerciales et les licences non établies restent des liens seulement.",
        "- Les réponses HTTP peuvent varier selon la géolocalisation, les protections anti-robots ou les interruptions réseau.",
        "- Le catalogue est une sélection raisonnée, non une revue systématique exhaustive.",
        "- Une validation humaine reste nécessaire avant toute redistribution d’un fichier externe.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    resources = [normalize_resource(resource) for resource in load_resources()]
    seen: set[str] = set()
    for resource in resources:
        resource_id = resource["resource_id"]
        if not resource_id:
            raise ValueError("Every resource needs resource_id")
        if resource_id in seen:
            raise ValueError(f"Duplicate resource_id: {resource_id}")
        seen.add(resource_id)
    resources.sort(key=lambda r: (PRIORITY_ORDER.get(r["priority"], 9), r["topic"], r["title"].casefold()))
    write_resources(resources)

    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=CATALOG_FIELDS, extrasaction="ignore")
    writer.writeheader()
    for resource in resources:
        writer.writerow({field: csv_value(resource.get(field)) for field in CATALOG_FIELDS})
    atomic_write_text(CATALOG_CSV, buffer.getvalue())
    atomic_write_text(CATALOG_DIR / "resources.bib", render_bibtex(resources))

    broken_path = CATALOG_DIR / "broken_links.json"
    broken_count = 0
    if broken_path.exists():
        try:
            broken_count = sum(1 for item in json.loads(broken_path.read_text(encoding="utf-8")) if not item.get("ok"))
        except (json.JSONDecodeError, TypeError):
            broken_count = 0
    update_readme_stats(resources, broken_count)
    atomic_write_text(CATALOG_DIR / "download_report.md", render_report(resources, broken_count))
    print(f"Generated catalog for {len(resources)} resources")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

