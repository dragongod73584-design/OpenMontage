"""CLIP-ранжирование кандидатов и vision-проверка соответствия фразе.

ПРИНЦИПЫ (по требованиям ревью):
  - CLIP similarity НЕ является вероятностью правильности кадра;
  - CLIP используется ТОЛЬКО для предварительного ранжирования;
  - на один кадр проверяется несколько содержательных текстовых запросов;
  - vision-проверка сравнивает кадр с ТОЧНОЙ фразой сценария против
    фраз-обманок (distractors);
  - НЕТ универсального абсолютного порога CLIP: решение принимается по
    относительному рангу (точная фраза должна быть №1 среди distractors),
    а запас (margin) только СОХРАНЯЕТСЯ; маленький запас → нужен человек;
  - оценки, причины принятия и отклонения сохраняются в отчёт.

`embed_fn` инжектируется: тесты передают фейковые векторы, без torch.
"""

from __future__ import annotations

from typing import Any, Callable, Sequence

EmbedFn = Callable[[Sequence[str]], Any]  # -> np.ndarray (n, dim)


def _default_embed():
    from lib import clip_embedder

    return clip_embedder.embed_texts


def _cosine(a, b) -> float:
    import numpy as np

    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    denom = (np.linalg.norm(a) * np.linalg.norm(b)) or 1.0
    return float(a @ b / denom)


def rank_candidates(
    *,
    image_embeddings,
    queries: Sequence[str],
    embed_fn: EmbedFn | None = None,
) -> dict[str, Any]:
    """Предварительное ранжирование кадров по нескольким запросам.

    ``image_embeddings`` — матрица (n_images, dim) уже посчитанных эмбеддингов
    (или список векторов). Возвращает оценки по каждому запросу и порядок.

    ВАЖНО: scores — косинусная близость, НЕ вероятность.
    """
    import numpy as np

    embed = embed_fn or _default_embed()
    text = np.asarray(embed(list(queries)), dtype=float)
    images = np.asarray(image_embeddings, dtype=float)
    if images.ndim == 1:
        images = images[None, :]
    if images.shape[0] != len(images) or text.shape[0] != len(queries):  # pragma: no cover
        pass
    # нормализация
    images_n = images / (np.linalg.norm(images, axis=1, keepdims=True) + 1e-12)
    text_n = text / (np.linalg.norm(text, axis=1, keepdims=True) + 1e-12)
    sims = images_n @ text_n.T  # (n_images, n_queries)

    per_image = []
    for idx in range(sims.shape[0]):
        scores = {q: round(float(sims[idx, j]), 4) for j, q in enumerate(queries)}
        best = max(scores, key=scores.get)
        per_image.append({"image_index": idx, "scores": scores, "best_query": best,
                          "best_score": scores[best]})
    order = sorted(range(len(per_image)), key=lambda i: per_image[i]["best_score"], reverse=True)
    return {
        "note": "CLIP similarity = косинусная близость, НЕ вероятность. Только предварительный ранг.",
        "queries": list(queries),
        "per_image": per_image,
        "ranking": order,
    }


def vision_check(
    *,
    image_embedding,
    exact_phrase: str,
    distractor_phrases: Sequence[str],
    embed_fn: EmbedFn | None = None,
    small_margin_ratio: float = 0.10,
) -> dict[str, Any]:
    """Vision-проверка: кадр соответствует ТОЧНОЙ фразе, а не фразам-обманкам.

    Правило решения (относительное, без абсолютного порога CLIP):
      - точная фраза не №1 среди [exact + distractors] → verdict "mismatch" (reject);
      - №1, но margin < small_margin_ratio × exact_score → "ambiguous", нужен человек;
      - иначе → "match" (accept как предварительный).

    Возвращает оценки, margin, verdict и reason.
    """
    embed = embed_fn or _default_embed()
    phrases = [exact_phrase, *distractor_phrases]
    text = embed(phrases)
    scores = [_cosine(image_embedding, t) for t in text]
    exact_score = round(scores[0], 4)
    ranked = sorted(range(len(phrases)), key=lambda i: scores[i], reverse=True)
    best_idx = ranked[0]
    best_distractor_idx = next((i for i in ranked if i != 0), None)
    best_distractor_score = round(scores[best_distractor_idx], 4) if best_distractor_idx is not None else 0.0
    margin = round(exact_score - best_distractor_score, 4)
    margin_ratio = (margin / exact_score) if exact_score > 0 else 0.0

    if best_idx != 0:
        verdict = "mismatch"
        reason = (
            f"точная фраза не лучшая: '{phrases[best_idx]}' = {round(scores[best_idx],4)} "
            f"> '{exact_phrase}' = {exact_score}"
        )
    elif margin < small_margin_ratio * exact_score:
        verdict = "ambiguous"
        reason = (
            f"маленький запас {margin} ({margin_ratio:.0%}) между точной фразой и "
            f"'{phrases[best_distractor_idx]}' ({best_distractor_score}) — нужен человек"
        )
    else:
        verdict = "match"
        reason = f"точная фраза №1 с запасом {margin} ({margin_ratio:.0%})"

    return {
        "exact_phrase": exact_phrase,
        "exact_score": exact_score,
        "best_distractor": phrases[best_distractor_idx] if best_distractor_idx is not None else "",
        "best_distractor_score": best_distractor_score,
        "margin": margin,
        "verdict": verdict,
        "accept": verdict == "match",
        "requires_human": verdict != "match",
        "reason": reason,
        "scores": {p: round(s, 4) for p, s in zip(phrases, scores)},
        "note": "scores = CLIP cosine, не вероятность; абсолютный порог не используется.",
    }
