"""Validate official landing and download URLs with a modest request rate."""

from __future__ import annotations

import argparse
import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from typing import Any

import requests

from library_common import CATALOG_DIR, ROOT, atomic_write_text, load_resources, markdown_escape

USER_AGENT = "PINNsPrerequisitesLibrary/0.1 (+https://github.com/KarimKQF/pr-requis-pour-PINNs)"


def check_url(url: str, timeout: float = 20.0) -> dict[str, Any]:
    result: dict[str, Any] = {
        "url": url,
        "ok": False,
        "status_code": None,
        "final_url": "",
        "error": "",
        "classification": "invalid",
    }
    if not url.startswith(("http://", "https://")):
        result["error"] = "unsupported or empty URL"
        return result
    headers = {"User-Agent": USER_AGENT, "Accept": "text/html,application/pdf;q=0.9,*/*;q=0.5"}
    try:
        response = requests.get(url, headers=headers, timeout=timeout, allow_redirects=True, stream=True)
        status = response.status_code
        if 200 <= status < 400:
            classification = "valid"
        elif status in {401, 403, 429}:
            classification = "restricted_or_rate_limited"
        elif status in {404, 410}:
            classification = "broken"
        elif 400 <= status < 500:
            classification = "client_error"
        else:
            classification = "server_error"
        result.update(
            status_code=response.status_code,
            final_url=response.url,
            content_type=response.headers.get("Content-Type", "").split(";")[0],
            ok=200 <= response.status_code < 400,
            classification=classification,
        )
        response.close()
    except requests.RequestException as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
        result["classification"] = "network_error"
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=float, default=20.0)
    parser.add_argument("--workers", type=int, default=3, help="Small concurrency limit; default 3")
    parser.add_argument("--topic")
    parser.add_argument("--limit", type=int)
    args = parser.parse_args()
    resources = load_resources()
    if args.topic:
        resources = [resource for resource in resources if resource.get("topic") == args.topic]

    jobs: list[tuple[str, str, str]] = []
    for resource in resources:
        for field in ("url_landing_page", "url_direct_download"):
            url = resource.get(field) or ""
            if url:
                jobs.append((resource.get("resource_id", ""), field, url))
    if args.limit:
        jobs = jobs[: args.limit]

    results: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=max(1, min(args.workers, 4))) as executor:
        futures = {executor.submit(check_url, url, args.timeout): (resource_id, field) for resource_id, field, url in jobs}
        for future in as_completed(futures):
            resource_id, field = futures[future]
            checked = future.result()
            checked.update(resource_id=resource_id, field=field, date_checked=date.today().isoformat())
            results.append(checked)
            time.sleep(0.05)

    results.sort(key=lambda item: (item["resource_id"], item["field"]))
    atomic_write_text(CATALOG_DIR / "broken_links.json", json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    failures = [item for item in results if not item["ok"]]
    broken = [item for item in failures if item["classification"] in {"broken", "client_error", "invalid"}]
    restricted = [item for item in failures if item["classification"] == "restricted_or_rate_limited"]
    lines = [
        "# Validation des liens",
        "",
        f"Contrôle du {date.today().isoformat()} — {len(results)} URL testées, {len(broken)} cassées, "
        f"{len(restricted)} accessibles mais restreintes aux requêtes automatisées, {len(failures) - len(broken) - len(restricted)} erreurs réseau/serveur.",
        "",
        "| Ressource | Champ | Classe | HTTP | URL | Erreur |",
        "|---|---|---|---:|---|---|",
    ]
    lines.extend(
        f"| {markdown_escape(item['resource_id'])} | {item['field']} | {item['classification']} | {item.get('status_code') or '-'} | "
        f"[{markdown_escape(item['url'])}]({item['url']}) | {markdown_escape(item.get('error'))} |"
        for item in failures
    )
    if not failures:
        lines.append("| — | — | — | — | Aucun échec détecté | — |")
    atomic_write_text(CATALOG_DIR / "broken_links.md", "\n".join(lines) + "\n")
    print(f"Checked {len(results)} URLs: {len(broken)} broken, {len(restricted)} restricted, {len(failures)} total alerts")
    return 1 if broken or any(item["classification"] in {"network_error", "server_error"} for item in failures) else 0


if __name__ == "__main__":
    raise SystemExit(main())
