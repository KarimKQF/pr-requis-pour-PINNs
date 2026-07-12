from __future__ import annotations

from download_resources import eligible, extension_for
from library_common import suggested_filename


def test_eligibility_is_conservative() -> None:
    base = {
        "open_access": True,
        "license_status": "verified",
        "url_direct_download": "https://example.edu/notes.pdf",
        "status": "verified",
    }
    assert eligible(base)[0]
    assert not eligible({**base, "open_access": False})[0]
    assert not eligible({**base, "license_status": "unclear"})[0]
    assert not eligible({**base, "url_direct_download": ""})[0]


def test_filename_convention() -> None:
    resource = {
        "year": 2024,
        "authors": ["Ada Lovelace"],
        "title": "Weak formulations & Sobolev spaces",
        "resource_type": "lecture_notes",
        "language": "EN",
    }
    name = suggested_filename(resource)
    assert name.startswith("2024_Ada_Lovelace_")
    assert name.endswith("_lecture_notes_EN.pdf")
    assert " " not in name


def test_content_type_extension() -> None:
    assert extension_for("https://example.org/file", "application/pdf") == ".pdf"
    assert extension_for("https://example.org/archive", "application/zip") == ".zip"

