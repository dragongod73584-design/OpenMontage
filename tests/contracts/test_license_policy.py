"""Тесты lib/license_policy.py: неизвестные права блокируют публикацию."""

from __future__ import annotations

import pytest

from lib.license_policy import classify_license, publish_rights_gate


def _prov(license: str, creator: str = "Author") -> dict:
    return {"url": "https://example.com/x", "creator": creator, "license": license,
            "commercial_restrictions": "none", "accessed_at": "2026-12-11"}


class TestClassify:
    @pytest.mark.parametrize("license_str", [
        "Public Domain", "CC0", "CC BY 4.0", "CC BY-SA 2.0", "CC BY-SA 3.0", "Generated locally",
    ])
    def test_known_allowed(self, license_str):
        info = classify_license(_prov(license_str))
        assert info["status"] == "known"

    def test_archive_org_verify_is_unknown(self):
        info = classify_license(_prov("Public Domain / CC (archive.org - verify per item)"))
        assert info["status"] == "unknown"

    def test_missing_license_is_unknown(self):
        assert classify_license({"url": "https://x"})["status"] == "unknown"
        assert classify_license(None)["status"] == "unknown"

    def test_noncommercial_is_restricted(self):
        assert classify_license(_prov("CC BY-NC 4.0"))["status"] == "restricted"

    def test_no_derivatives_is_restricted(self):
        assert classify_license(_prov("CC BY-ND 4.0"))["status"] == "restricted"

    def test_unrecognized_is_unknown(self):
        assert classify_license(_prov("Special archive terms"))["status"] == "unknown"

    def test_attribution_required_for_cc_by(self):
        assert classify_license(_prov("CC BY 4.0"))["attribution_required"] is True

    def test_public_domain_no_attribution(self):
        assert classify_license(_prov("Public Domain"))["attribution_required"] is False


class TestPublishGate:
    def test_unknown_blocks_publish(self):
        assets = [{"id": "a-1", "provenance": _prov("Public Domain / CC (archive.org - verify per item)")}]
        gate = publish_rights_gate(assets)
        assert gate["allowed"] is False
        assert gate["unknown"] == ["a-1"]

    def test_known_allows_publish(self):
        assets = [{"id": "a-1", "provenance": _prov("CC BY-SA 2.0")}]
        gate = publish_rights_gate(assets)
        assert gate["allowed"] is True
        assert gate["attribution"][0]["license"] == "CC BY-SA 2.0"

    def test_restricted_blocks_publish(self):
        assets = [{"id": "a-1", "provenance": _prov("CC BY-NC 4.0")}]
        gate = publish_rights_gate(assets)
        assert gate["allowed"] is False
        assert gate["restricted"] == ["a-1"]

    def test_mixed_set_blocks_on_any_unknown(self):
        assets = [
            {"id": "a-1", "provenance": _prov("CC0")},
            {"id": "a-2", "provenance": _prov("Public Domain / CC (archive.org - verify per item)")},
        ]
        assert publish_rights_gate(assets)["allowed"] is False
