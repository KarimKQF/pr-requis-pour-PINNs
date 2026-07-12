from __future__ import annotations

from library_common import LEVELS, PRIORITIES, REQUIRED_FIELDS, STATUSES, load_resources


def test_catalog_schema_and_identifiers() -> None:
    resources = load_resources()
    identifiers = [resource.get("resource_id") for resource in resources]
    assert all(identifiers)
    assert len(identifiers) == len(set(identifiers))
    for resource in resources:
        assert set(REQUIRED_FIELDS).issubset(resource)
        assert resource["priority"] in PRIORITIES
        assert resource["level"] in LEVELS
        assert resource["status"] in STATUSES


def test_catalog_has_balanced_core_topics() -> None:
    topics = {resource["topic"] for resource in load_resources()}
    required = {
        "edp",
        "analyse_fonctionnelle",
        "analyse_numerique",
        "lois_conservation",
        "pinns",
        "saint_venant_flood",
    }
    assert required.issubset(topics)

