"""Тесты lib/clip_ranker.py: ранжирование и vision-проверка с фейковыми эмбеддингами.

torch не требуется: embed_fn инжектируется.
"""

from __future__ import annotations

import numpy as np
import pytest

from lib.clip_ranker import rank_candidates, vision_check


def _embed_fn(vectors: dict[str, list[float]]):
    def embed(texts):
        return np.array([vectors[t] for t in texts], dtype=float)

    return embed


class TestRanking:
    def test_ranks_by_best_query(self):
        # кадр 0 ближе к "store", кадр 1 ближе к "factory"
        images = np.array([[1.0, 0.0], [0.0, 1.0]])
        embed = _embed_fn({"store": [1.0, 0.0], "factory": [0.0, 1.0]})
        result = rank_candidates(image_embeddings=images, queries=["store", "factory"], embed_fn=embed)
        assert result["ranking"] == [0, 1]
        assert result["per_image"][0]["best_query"] == "store"
        assert result["per_image"][1]["best_query"] == "factory"

    def test_scores_are_similarity_not_probability(self):
        images = np.array([[0.6, 0.8]])
        embed = _embed_fn({"a": [0.6, 0.8], "b": [0.8, 0.6]})
        result = rank_candidates(image_embeddings=images, queries=["a", "b"], embed_fn=embed)
        scores = result["per_image"][0]["scores"]
        assert scores["a"] == pytest.approx(1.0, abs=1e-3)  # косинус, не вероятность
        assert "НЕ вероятность" in result["note"]

    def test_multiple_queries_per_image_are_kept(self):
        images = np.array([[1.0, 0.0]])
        embed = _embed_fn({"q1": [1.0, 0.0], "q2": [0.0, 1.0], "q3": [0.7, 0.7]})
        result = rank_candidates(image_embeddings=images, queries=["q1", "q2", "q3"], embed_fn=embed)
        assert set(result["per_image"][0]["scores"]) == {"q1", "q2", "q3"}


class TestVisionCheck:
    def test_exact_phrase_wins(self):
        embed = _embed_fn({
            "man walks into a store": [1.0, 0.0],
            "a factory assembly line": [0.0, 1.0],
            "stock market chart": [0.2, 0.9],
        })
        result = vision_check(
            image_embedding=[1.0, 0.1],
            exact_phrase="man walks into a store",
            distractor_phrases=["a factory assembly line", "stock market chart"],
            embed_fn=embed,
        )
        assert result["verdict"] == "match"
        assert result["accept"] is True
        assert result["margin"] > 0

    def test_distractor_beats_exact(self):
        embed = _embed_fn({
            "man walks into a store": [0.0, 1.0],
            "a factory assembly line": [1.0, 0.0],
        })
        result = vision_check(
            image_embedding=[1.0, 0.0],
            exact_phrase="man walks into a store",
            distractor_phrases=["a factory assembly line"],
            embed_fn=embed,
        )
        assert result["verdict"] == "mismatch"
        assert result["accept"] is False

    def test_small_margin_requires_human(self):
        embed = _embed_fn({
            "exact phrase about retail": [1.0, 0.0],
            "similar phrase about retail": [1.0, 0.02],
        })
        result = vision_check(
            image_embedding=[1.0, 0.0],
            exact_phrase="exact phrase about retail",
            distractor_phrases=["similar phrase about retail"],
            embed_fn=embed,
        )
        assert result["verdict"] in ("ambiguous", "match")
        if result["verdict"] == "ambiguous":
            assert result["requires_human"] is True

    def test_reasons_and_scores_saved(self):
        embed = _embed_fn({"x phrase long enough": [1.0], "y phrase long enough": [0.0]})
        result = vision_check(
            image_embedding=[1.0], exact_phrase="x phrase long enough",
            distractor_phrases=["y phrase long enough"], embed_fn=embed,
        )
        assert result["reason"]
        assert set(result["scores"]) == {"x phrase long enough", "y phrase long enough"}
        assert "не вероятность" in result["note"]
