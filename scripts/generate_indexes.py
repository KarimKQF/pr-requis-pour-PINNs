"""Generate thematic Markdown indexes and per-topic resource pages."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any, Callable

import yaml

from library_common import ROOT, atomic_write_text, load_resources

INDEX_FILTERS: dict[str, Callable[[dict[str, Any]], bool]] = {
    "COURS.md": lambda r: r.get("resource_type") in {"course", "lecture_notes"},
    "LIVRES_OPEN_ACCESS.md": lambda r: r.get("resource_type") == "book" and bool(r.get("open_access")),
    "ARTICLES.md": lambda r: r.get("resource_type") == "article",
    "DEMONSTRATIONS.md": lambda r: bool(r.get("has_proofs")),
    "VIDEOS.md": lambda r: r.get("resource_type") == "video",
    "CODE_REPOSITORIES.md": lambda r: r.get("resource_type") == "code_repository" or bool(r.get("code_repository")),
    "DOCUMENTATIONS.md": lambda r: r.get("resource_type") == "documentation",
    "A_CONSULTER_OU_ACHETER.md": lambda r: not bool(r.get("open_access")) or r.get("license_status") == "unclear",
}
PRIORITY_ORDER = {"essential": 0, "high": 1, "medium": 2, "optional": 3}


def value_text(value: Any) -> str:
    if isinstance(value, list):
        return "; ".join(str(item) for item in value) or "—"
    if isinstance(value, bool):
        return "oui" if value else "non"
    return str(value) if value not in (None, "") else "—"


def entry(resource: dict[str, Any]) -> str:
    status = "téléchargé localement" if resource.get("downloaded") else "lien seulement"
    sections = value_text(resource.get("sections_priority"))
    demonstrations = "preuves/démonstrations présentes" if resource.get("has_proofs") else "non signalées"
    exercises = "oui" if resource.get("has_exercises") else "non"
    code = resource.get("code_repository") or ("oui" if resource.get("has_code") else "non")
    link = resource.get("url_landing_page") or resource.get("url_direct_download") or ""
    return "\n".join(
        [
            f"### {resource.get('title', 'Sans titre')}",
            "",
            f"- **Auteur/institution :** {value_text(resource.get('authors'))} / {value_text(resource.get('institution'))}",
            f"- **Année :** {value_text(resource.get('year'))}",
            f"- **Type :** {value_text(resource.get('resource_type'))}",
            f"- **Niveau :** {value_text(resource.get('level'))}",
            f"- **Thème :** {value_text(resource.get('topic'))} — {value_text(resource.get('subtopic'))}",
            f"- **Langue :** {value_text(resource.get('language'))}",
            f"- **Statut :** {status}",
            f"- **Licence :** {value_text(resource.get('license'))} ({value_text(resource.get('license_status'))})",
            f"- **Pourquoi cette ressource est utile :** {value_text(resource.get('notes'))}",
            f"- **Sections prioritaires :** {sections}",
            f"- **Démonstrations importantes :** {demonstrations}",
            f"- **Exercices disponibles :** {exercises}",
            f"- **Code disponible :** {value_text(code)}",
            f"- **Lien officiel :** [{link}]({link})" if link else "- **Lien officiel :** —",
            f"- **Chemin local :** {value_text(resource.get('local_path'))}",
            "",
        ]
    )


def render_index(title: str, resources: list[dict[str, Any]]) -> str:
    ordered = sorted(resources, key=lambda r: (PRIORITY_ORDER.get(r.get("priority"), 9), r.get("topic", ""), r.get("title", "").casefold()))
    header = f"# {title}\n\n{len(ordered)} ressources sélectionnées depuis le catalogue canonique.\n\n"
    return header + "\n".join(entry(resource) for resource in ordered)


def render_global(resources: list[dict[str, Any]]) -> str:
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for resource in resources:
        groups[resource.get("topic") or "autre"].append(resource)
    lines = ["# Index global", "", f"Catalogue structuré de {len(resources)} ressources.", ""]
    for topic in sorted(groups):
        lines.extend([f"## {topic}", ""])
        for resource in sorted(groups[topic], key=lambda r: (PRIORITY_ORDER.get(r.get("priority"), 9), r.get("title", "").casefold())):
            url = resource.get("url_landing_page") or resource.get("url_direct_download")
            lines.append(f"- **[{resource['title']}]({url})** — {resource.get('subtopic')} · {resource.get('level')} · {resource.get('priority')}")
        lines.append("")
    return "\n".join(lines)


def render_priorities(resources: list[dict[str, Any]]) -> str:
    limits = {"essential": 10, "high": 20, "medium": 30}
    labels = {"essential": "10 ressources essentielles", "high": "20 ressources hautement prioritaires", "medium": "30 ressources complémentaires"}
    lines = [
        "# Ressources prioritaires",
        "",
        "Sélection courte destinée à guider le travail. Les quotas sont des maxima : une catégorie peut être plus petite si la vérification ne justifie pas de la remplir.",
        "",
    ]
    for priority in ("essential", "high", "medium"):
        selected = sorted(
            (r for r in resources if r.get("priority") == priority),
            key=lambda r: (-(r.get("relevance_score") or 0), -(r.get("quality_score") or 0), r.get("title", "").casefold()),
        )[: limits[priority]]
        lines.extend([f"## {labels[priority]}", ""])
        for index, resource in enumerate(selected, 1):
            url = resource.get("url_landing_page") or resource.get("url_direct_download")
            lines.append(f"{index}. **[{resource['title']}]({url})** — {resource.get('topic')}/{resource.get('subtopic')} : {resource.get('notes')}")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    resources = load_resources()
    indexes = ROOT / "indexes"
    atomic_write_text(indexes / "INDEX_GLOBAL.md", render_global(resources))
    for filename, predicate in INDEX_FILTERS.items():
        atomic_write_text(indexes / filename, render_index(filename.removesuffix(".md").replace("_", " ").title(), [r for r in resources if predicate(r)]))
    atomic_write_text(indexes / "RESSOURCES_PRIORITAIRES.md", render_priorities(resources))

    topics = yaml.safe_load((ROOT / "config" / "topics.yaml").read_text(encoding="utf-8"))["topics"]
    for key, topic in topics.items():
        selected = [resource for resource in resources if resource.get("topic") == key]
        path = ROOT / topic["resource_dir"] / "README.md"
        atomic_write_text(path, render_index(topic["label"], selected))
    print(f"Generated indexes for {len(resources)} resources")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

