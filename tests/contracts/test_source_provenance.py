"""Тесты lib/source_provenance.py: обязательные поля, placeholder-ы, коммерческие ограничения."""

from __future__ import annotations

import pytest

from lib.source_provenance import (
    commercial_warning,
    make_provenance,
    attach_provenance,
    validate_provenance,
)


class TestValidateProvenance:
    def test_complete_provenance_passes(self):
        prov = make_provenance(
            url="https://archive.org/details/prelinger",
            creator="Prelinger Archives",
            license="Public Domain",
            commercial_restrictions="none",
            accessed_at="2026-12-09",
        )
        assert validate_provenance(prov) == []

    def test_missing_provenance_reports_fields(self):
        problems = validate_provenance(None)
        assert problems and "provenance" in problems[0]

    @pytest.mark.parametrize("field", ["url", "creator", "license", "commercial_restrictions", "accessed_at"])
    def test_each_required_field(self, field):
        prov = make_provenance(
            url="https://example.com/a", creator="X", license="CC0",
            commercial_restrictions="none", accessed_at="2026-12-09",
        )
        prov.pop(field)
        problems = validate_provenance(prov)
        assert any(field in p for p in problems), problems

    def test_placeholder_values_rejected(self):
        prov = make_provenance(
            url="https://example.com/a", creator="n/a", license="TBD",
            commercial_restrictions="none", accessed_at="2026-12-09",
        )
        problems = validate_provenance(prov)
        assert any("creator" in p for p in problems)
        assert any("license" in p for p in problems)

    def test_bad_url_rejected(self):
        prov = make_provenance(
            url="ftp://example.com/a", creator="X", license="CC0",
            commercial_restrictions="none", accessed_at="2026-12-09",
        )
        assert any("url" in p for p in validate_provenance(prov))

    def test_bad_date_rejected(self):
        prov = make_provenance(
            url="https://example.com/a", creator="X", license="CC0",
            commercial_restrictions="none", accessed_at="вчера",
        )
        assert any("accessed_at" in p for p in validate_provenance(prov))

    def test_commercial_none_is_allowed(self):
        prov = make_provenance(
            url="https://example.com/a", creator="X", license="CC0",
            commercial_restrictions="none", accessed_at="2026-12-09",
        )
        assert validate_provenance(prov) == []


class TestCommercialWarning:
    def test_noncommercial_license_warns(self):
        prov = make_provenance(
            url="https://example.com/a", creator="X", license="CC BY-NC 4.0",
            commercial_restrictions="non-commercial only", accessed_at="2026-12-09",
        )
        assert commercial_warning(prov) is not None

    def test_free_license_no_warning(self):
        prov = make_provenance(
            url="https://example.com/a", creator="X", license="Public Domain",
            commercial_restrictions="none", accessed_at="2026-12-09",
        )
        assert commercial_warning(prov) is None


class TestAttach:
    def test_attach_merges_flat_fields(self):
        prov = make_provenance(
            url="https://example.com/a", creator="X", license="CC0",
            commercial_restrictions="none", accessed_at="2026-12-09",
        )
        asset = attach_provenance({"id": "a-1", "type": "video"}, prov)
        assert asset["provenance"]["url"] == "https://example.com/a"
        assert asset["original_url"] == "https://example.com/a"
        assert asset["license"] == "CC0"

    def test_attach_rejects_incomplete(self):
        with pytest.raises(ValueError):
            attach_provenance({"id": "a-1"}, {"url": "https://example.com/a"})
