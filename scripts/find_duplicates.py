"""Find likely duplicate catalog entries using stable identifiers and similarity."""

from __future__ import annotations

from collections import defaultdict
from difflib import SequenceMatcher

from library_common import CATALOG_DIR, atomic_write_text, canonical_url, load_resources, normalize_text


def add_groups(groups: list[tuple[str, list[str]]], resources: list[dict], field: str, normalizer=lambda value: str(value).strip().lower()) -> None:
    index: dict[str, list[str]] = defaultdict(list)
    for resource in resources:
        value = resource.get(field)
        if value:
            index[normalizer(value)].append(resource["resource_id"])
    for value, ids in index.items():
        if value and len(ids) > 1:
            groups.append((f"même {field}: {value}", ids))


def main() -> int:
    resources = load_resources()
    groups: list[tuple[str, list[str]]] = []
    reviewed_shared_landings: list[tuple[str, list[str]]] = []
    add_groups(groups, resources, "sha256")
    add_groups(groups, resources, "doi")
    add_groups(groups, resources, "arxiv_id")
    add_groups(groups, resources, "url_direct_download", canonical_url)
    add_groups(groups, resources, "title", normalize_text)

    landing_index: dict[str, list[dict]] = defaultdict(list)
    for resource in resources:
        landing = canonical_url(resource.get("url_landing_page", ""))
        if landing:
            landing_index[landing].append(resource)
    for landing, candidates in landing_index.items():
        if len(candidates) < 2:
            continue
        direct_urls = {canonical_url(item.get("url_direct_download", "")) for item in candidates if item.get("url_direct_download")}
        titles = {normalize_text(item.get("title", "")) for item in candidates}
        ids = [item["resource_id"] for item in candidates]
        if len(direct_urls) <= 1 or len(titles) <= 1:
            groups.append((f"même url_landing_page: {landing}", ids))
        else:
            reviewed_shared_landings.append((landing, ids))

    for index, left in enumerate(resources):
        left_title = normalize_text(left.get("title", ""))
        if len(left_title) < 12:
            continue
        for right in resources[index + 1 :]:
            right_title = normalize_text(right.get("title", ""))
            if len(right_title) < 12 or left_title == right_title:
                continue
            ratio = SequenceMatcher(None, left_title, right_title).ratio()
            if ratio >= 0.94:
                groups.append((f"titres similaires ({ratio:.2f})", [left["resource_id"], right["resource_id"]]))

    unique: list[tuple[str, list[str]]] = []
    seen: set[tuple[str, ...]] = set()
    for reason, ids in groups:
        key = tuple(sorted(ids))
        if key not in seen:
            unique.append((reason, list(key)))
            seen.add(key)
    lines = ["# Doublons potentiels", "", f"{len(unique)} groupe(s) nécessitent une décision humaine.", ""]
    for number, (reason, ids) in enumerate(unique, 1):
        lines.extend([f"## Groupe {number}", "", f"- Motif : {reason}", f"- Entrées : {', '.join(f'`{item}`' for item in ids)}", "- Décision : à confirmer; conserver une entrée principale et relier les alternatives.", ""])
    if not unique:
        lines.append("Aucun doublon potentiel détecté.")
    lines.extend(["", "## Pages de collection partagées — vérifiées comme ressources distinctes", ""])
    if reviewed_shared_landings:
        for landing, ids in reviewed_shared_landings:
            lines.append(f"- `{landing}` : {', '.join(f'`{item}`' for item in ids)} — titres et téléchargements directs distincts.")
    else:
        lines.append("Aucune.")
    atomic_write_text(CATALOG_DIR / "duplicates.md", "\n".join(lines) + "\n")
    print(f"Detected {len(unique)} possible duplicate groups")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
