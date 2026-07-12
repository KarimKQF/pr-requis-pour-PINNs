"""Create a conservative license and redistribution audit."""

from __future__ import annotations

from collections import defaultdict

from library_common import CATALOG_DIR, atomic_write_text, load_resources, markdown_escape


def classification(resource: dict) -> str:
    if resource.get("license_status") == "unclear":
        return "licence incertaine"
    if resource.get("redistribution_allowed"):
        return "redistribution autorisée"
    if resource.get("open_access") and resource.get("url_direct_download"):
        return "téléchargement local autorisé, redistribution non confirmée"
    if not resource.get("open_access"):
        return "lien seulement"
    return "incompatible avec le dépôt public"


def main() -> int:
    groups: dict[str, list[dict]] = defaultdict(list)
    for resource in load_resources():
        groups[classification(resource)].append(resource)
    lines = [
        "# Audit des licences",
        "",
        "Classification conservatrice : une URL accessible ne vaut pas autorisation de redistribution.",
        "",
    ]
    for category in (
        "redistribution autorisée",
        "téléchargement local autorisé, redistribution non confirmée",
        "lien seulement",
        "licence incertaine",
        "incompatible avec le dépôt public",
    ):
        resources = groups.get(category, [])
        lines.extend([f"## {category.capitalize()} ({len(resources)})", "", "| ID | Ressource | Licence déclarée | Action |", "|---|---|---|---|"])
        for resource in sorted(resources, key=lambda r: r.get("title", "").casefold()):
            action = "Git permis selon licence" if category == "redistribution autorisée" else "hors Git; métadonnées/lien uniquement"
            lines.append(
                f"| {markdown_escape(resource.get('resource_id'))} | {markdown_escape(resource.get('title'))} | "
                f"{markdown_escape(resource.get('license') or 'non établie')} | {action} |"
            )
        if not resources:
            lines.append("| — | — | — | — |")
        lines.append("")
    atomic_write_text(CATALOG_DIR / "license_audit.md", "\n".join(lines))
    print("License audit generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

