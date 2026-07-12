from __future__ import annotations

from library_common import canonical_url
from validate_urls import check_url


def test_canonical_url_removes_tracking_and_fragment() -> None:
    url = "HTTPS://WWW.Example.org/a//b/?utm_source=x&z=2#section"
    assert canonical_url(url) == "https://example.org/a/b?z=2"


def test_invalid_url_is_rejected_without_network() -> None:
    result = check_url("file:///tmp/a.pdf")
    assert not result["ok"]
    assert "unsupported" in result["error"]

