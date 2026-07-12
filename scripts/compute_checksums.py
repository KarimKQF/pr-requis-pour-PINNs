"""Compute checksums for local library files and synchronize catalog metadata."""

from __future__ import annotations

from datetime import date

from library_common import CATALOG_DIR, ROOT, atomic_write_text, load_resources, relative_to_root, sha256_file, write_resources


def main() -> int:
    resources = load_resources()
    by_path = {resource.get("local_path"): resource for resource in resources if resource.get("local_path")}
    root = ROOT / "local_library"
    lines: list[str] = []
    if root.exists():
        for path in sorted(
            item
            for item in root.rglob("*")
            if item.is_file()
            and item.name != "README.md"
            and "code_archives" not in item.relative_to(root).parts
        ):
            digest = sha256_file(path)
            relative = relative_to_root(path)
            lines.append(f"{digest}  {relative}")
            if relative in by_path:
                by_path[relative].update(
                    downloaded=True,
                    file_size_bytes=path.stat().st_size,
                    sha256=digest,
                    date_downloaded=by_path[relative].get("date_downloaded") or date.today().isoformat(),
                )
    atomic_write_text(CATALOG_DIR / "checksums.sha256", "\n".join(lines) + ("\n" if lines else ""))
    write_resources(resources)
    print(f"Computed {len(lines)} checksums")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
