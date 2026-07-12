"""Build the external repository registry from catalog code links."""

from __future__ import annotations

import json
import re
import subprocess
from collections import defaultdict
from datetime import date
from pathlib import Path
from typing import Any

import requests

from library_common import ROOT, atomic_write_text, load_resources

GITHUB_RE = re.compile(r"^https?://github\.com/([^/]+)/([^/#?]+)", re.I)
PRIORITY_ORDER = {"essential": 0, "high": 1, "medium": 2, "optional": 3}


def best_priority(values: set[str]) -> str:
    return min(values or {"optional"}, key=lambda value: PRIORITY_ORDER.get(value, 9))


def github_token_from_cli() -> str:
    """Reuse the authenticated GitHub CLI token without writing or displaying it."""
    try:
        return subprocess.check_output(
            ["gh", "auth", "token"], text=True, stderr=subprocess.DEVNULL
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def github_metadata(url: str, session: requests.Session) -> dict[str, Any]:
    match = GITHUB_RE.match(url)
    if not match:
        return {"name": url.rstrip("/").split("/")[-1], "commit_sha": "", "default_branch": "", "license": "unclear", "api_status": "non_github"}
    owner, repository = match.groups()
    repository = repository.removesuffix(".git")
    response = session.get(f"https://api.github.com/repos/{owner}/{repository}", timeout=20)
    response.raise_for_status()
    data = response.json()
    branch = data.get("default_branch") or ""
    commit = session.get(f"https://api.github.com/repos/{owner}/{repository}/commits/{branch}", timeout=20)
    commit.raise_for_status()
    return {
        "name": data.get("full_name", f"{owner}/{repository}"),
        "authors": owner,
        "description": data.get("description") or "",
        "commit_sha": commit.json().get("sha", ""),
        "default_branch": branch,
        "license": (data.get("license") or {}).get("spdx_id") or "unclear",
        "api_status": "verified",
    }


def main() -> int:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for resource in load_resources():
        url = str(resource.get("code_repository") or "").strip().rstrip("/")
        if url:
            grouped[url].append(resource)

    session = requests.Session()
    session.headers.update({"User-Agent": "PINNsPrerequisitesLibrary/0.1", "Accept": "application/vnd.github+json"})
    github_token = github_token_from_cli()
    if github_token:
        session.headers["Authorization"] = f"Bearer {github_token}"
    registry: list[dict[str, Any]] = []
    for url, resources in sorted(grouped.items()):
        try:
            metadata = github_metadata(url, session)
        except requests.RequestException as exc:
            metadata = {"name": url.rstrip("/").split("/")[-1], "commit_sha": "", "default_branch": "", "license": "unclear", "api_status": f"failed: {exc}"}
        topics = sorted({resource.get("topic", "") for resource in resources if resource.get("topic")})
        titles = [resource.get("title", "") for resource in resources]
        priorities = {resource.get("priority", "optional") for resource in resources}
        repository_folder = str(metadata.get("name", "")).split("/")[-1]
        local_clone = ROOT / "local_library" / "code_archives" / repository_folder
        local_sha = ""
        if (local_clone / ".git").exists():
            try:
                local_sha = subprocess.check_output(
                    ["git", "-C", str(local_clone), "rev-parse", "HEAD"], text=True, stderr=subprocess.DEVNULL
                ).strip()
            except (OSError, subprocess.CalledProcessError):
                local_sha = ""
        registry.append(
            {
                "name": metadata.get("name"),
                "url": url,
                "authors": metadata.get("authors", "voir la page officielle"),
                "license": metadata.get("license", "unclear"),
                "objective": "; ".join(titles),
                "topic": topics,
                "commit_sha_consulted": metadata.get("commit_sha", ""),
                "default_branch": metadata.get("default_branch", ""),
                "date_checked": date.today().isoformat(),
                "clone_command": f"git clone --depth 1 {url}.git" if GITHUB_RE.match(url) else "",
                "priority": best_priority(priorities),
                "status": metadata.get("api_status", ""),
                "description": metadata.get("description", ""),
                "local_clone_path": f"local_library/code_archives/{repository_folder}" if local_sha else "",
                "local_clone_sha": local_sha,
            }
        )
    output = ROOT / "external_repositories" / "repositories.json"
    atomic_write_text(output, json.dumps(registry, ensure_ascii=False, indent=2) + "\n")
    print(f"Recorded {len(registry)} external repositories")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
