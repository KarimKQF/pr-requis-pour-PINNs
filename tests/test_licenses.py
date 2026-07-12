from __future__ import annotations

from audit_licenses import classification
from library_common import load_resources


def test_unclear_licenses_never_allow_redistribution() -> None:
    for resource in load_resources():
        if resource.get("license_status") == "unclear":
            assert resource.get("redistribution_allowed") is False


def test_license_classification() -> None:
    assert classification({"license_status": "unclear"}) == "licence incertaine"
    assert classification({"license_status": "verified", "redistribution_allowed": True}) == "redistribution autorisée"
    assert classification({"license_status": "verified", "open_access": False}) == "lien seulement"

