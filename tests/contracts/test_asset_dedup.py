"""Тесты lib/asset_dedup.py: дубли по URL, provider ID, SHA256, dHash и правила reuse."""

from __future__ import annotations

from pathlib import Path

from lib.asset_dedup import dhash, find_duplicates, hamming


def _asset(aid: str, path: str | None = None, **overrides) -> dict:
    asset = {"id": aid}
    if path:
        asset["path"] = path
    asset.update(overrides)
    return asset


def _make_project(tmp: Path) -> Path:
    (tmp / "assets").mkdir(parents=True, exist_ok=True)
    (tmp / "assets" / "a.mp4").write_bytes(b"same-content")
    (tmp / "assets" / "b.mp4").write_bytes(b"other-content")
    return tmp


class TestUrlAndProviderId:
    def test_same_url_different_ids(self, tmp_path):
        _make_project(tmp_path)
        assets = [
            _asset("a-1", "assets/a.mp4", provenance={"url": "https://x/y"}),
            _asset("a-2", "assets/b.mp4", provenance={"url": "https://x/y"}),
        ]
        issues = find_duplicates(assets, tmp_path)
        assert any(i["kind"] == "same_url" for i in issues)

    def test_same_provider_id_different_ids(self, tmp_path):
        _make_project(tmp_path)
        assets = [
            _asset("a-1", "assets/a.mp4", provider="wikimedia", source_id="f-1"),
            _asset("a-2", "assets/b.mp4", provider="wikimedia", source_id="f-1"),
        ]
        issues = find_duplicates(assets, tmp_path)
        assert any(i["kind"] == "same_provider_id" for i in issues)


class TestContentHashes:
    def test_same_sha256_different_ids(self, tmp_path):
        _make_project(tmp_path)
        assets = [
            _asset("a-1", "assets/a.mp4"),
            _asset("a-2", "assets/a.mp4"),  # тот же файл под новым id
        ]
        issues = find_duplicates(assets, tmp_path)
        assert any(i["kind"] == "same_sha256" for i in issues)

    def test_dhash_detects_visually_identical(self, tmp_path):
        from PIL import Image

        tmp_path.joinpath("assets").mkdir()
        img = Image.new("RGB", (160, 90), (120, 30, 200))
        img.save(tmp_path / "assets" / "x.png")
        img.save(tmp_path / "assets" / "y.png")
        assets = [_asset("a-1", "assets/x.png"), _asset("a-2", "assets/y.png")]
        issues = find_duplicates(assets, tmp_path)
        assert any(i["kind"] == "same_phash" for i in issues)

    def test_hamming_basics(self):
        assert hamming("0000000000000000", "0000000000000000") == 0
        assert hamming("0000000000000000", "0000000000000001") == 1


class TestReuseRule:
    def test_reuse_same_span_without_reason_fails(self, tmp_path):
        _make_project(tmp_path)
        assets = [
            _asset("a-1", "assets/a.mp4", provenance={"url": "https://x/y"},
                   source_in=0, source_out=2),
            _asset("a-2", "assets/b.mp4", provenance={"url": "https://x/y"},
                   source_in=0, source_out=2),
        ]
        issues = find_duplicates(assets, tmp_path)
        assert any(i["kind"] == "reuse_conflict" and "совпадают" in i["detail"] for i in issues)

    def test_reuse_different_span_with_reason_passes(self, tmp_path):
        _make_project(tmp_path)
        assets = [
            _asset("a-1", "assets/a.mp4", provenance={"url": "https://x/y"},
                   source_in=0, source_out=2),
            _asset("a-2", "assets/b.mp4", provenance={"url": "https://x/y"},
                   source_in=10, source_out=12, reuse_reason="другой фрагмент той же хроники"),
        ]
        issues = find_duplicates(assets, tmp_path)
        assert not any(i["kind"] == "reuse_conflict" for i in issues)

    def test_reuse_different_span_without_reason_fails(self, tmp_path):
        _make_project(tmp_path)
        assets = [
            _asset("a-1", "assets/a.mp4", provenance={"url": "https://x/y"}, source_in=0, source_out=2),
            _asset("a-2", "assets/b.mp4", provenance={"url": "https://x/y"}, source_in=10, source_out=12),
        ]
        issues = find_duplicates(assets, tmp_path)
        assert any(i["kind"] == "reuse_conflict" and "ОТСУТСТВУЕТ" in i["detail"] for i in issues)
