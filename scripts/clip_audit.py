#!/usr/bin/env python3
"""scripts/clip_audit.py <report.json> --beats <beats.json> [--thumbnails DIR ...]

CLIP-аудит кандидатов для одной сцены/бита:
  - предварительное РАНЖИРОВАНИЕ по нескольким содержательным запросам
    (similarity = косинус, НЕ вероятность);
  - vision-проверка: точная фраза сценария против фраз-обманок
    (относительное решение, без универсального абсолютного порога);
  - сохраняет оценки, причины принятия/отклонения.

Требует torch+transformers (см. HANDOFF: локально в projects/*/.pydeps).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="CLIP-аудит кандидатов")
    parser.add_argument("report", help="куда сохранить JSON-отчёт")
    parser.add_argument("--beats", required=True, help="JSON: [{beat_id, exact_phrase, queries, distractors, candidates:[paths]}]")
    parser.add_argument("--thumbnails", nargs="*", default=[], help="доп. директории с кандидатами")
    args = parser.parse_args(argv[1:])

    from lib import clip_embedder
    from lib.clip_ranker import rank_candidates, vision_check

    beats = json.loads(Path(args.beats).read_text(encoding="utf-8"))
    report: dict = {
        "note": ("CLIP similarity = косинусная близость, НЕ вероятность; только предварительный ранг. "
                 "CLIP ViT-B/32 обучен на английском: при наличии exact_phrase_en скоринг идёт по нему, "
                 "оригинальная фраза сценария сохраняется как источник правды."),
        "model": clip_embedder.model_info(),
        "beats": [],
    }
    for beat in beats:
        candidates: list[str] = list(beat.get("candidates") or [])
        for directory in args.thumbnails:
            candidates += [str(p) for p in sorted(Path(directory).glob("*.jpg"))]
        candidates = [c for c in dict.fromkeys(candidates) if Path(c).is_file()]
        if not candidates:
            report["beats"].append({"beat_id": beat["beat_id"], "error": "нет кандидатов"})
            continue
        image_embeddings = clip_embedder.embed_images(candidates)
        ranking = rank_candidates(
            image_embeddings=image_embeddings,
            queries=list(beat.get("queries") or []),
        )
        # CLIP ViT-B/32 обучен на английском: если дан дословный перевод,
        # он используется ТОЛЬКО для скоринга, оригинальная фраза сохраняется.
        scoring_phrase = beat.get("exact_phrase_en") or beat["exact_phrase"]
        scoring_distractors = list(beat.get("distractors_en") or beat.get("distractors") or [])
        checks = []
        for idx, candidate in enumerate(candidates):
            check = vision_check(
                image_embedding=image_embeddings[idx],
                exact_phrase=scoring_phrase,
                distractor_phrases=scoring_distractors,
            )
            check["candidate"] = candidate
            check["status"] = "accepted" if check["accept"] else "rejected"
            checks.append(check)
        best = max(checks, key=lambda c: c["exact_score"])
        report["beats"].append({
            "beat_id": beat["beat_id"],
            "exact_phrase": beat["exact_phrase"],
            "exact_phrase_en": beat.get("exact_phrase_en"),
            "ranking": ranking,
            "vision_checks": checks,
            "selected": best["candidate"],
            "selected_verdict": best["verdict"],
            "selection_reason": best["reason"],
        })

    out = Path(args.report)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    for beat in report["beats"]:
        if "vision_checks" in beat:
            print(f"{beat['beat_id']}: selected={beat['selected']} verdict={beat['selected_verdict']} | {beat['selection_reason'][:120]}")
        else:
            print(f"{beat['beat_id']}: {beat.get('error')}")
    print(f"отчёт: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
