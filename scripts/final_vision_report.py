#!/usr/bin/env python3
"""scripts/final_vision_report.py <project_id> [--json-out PATH]

Полный vision-отчёт по ФАКТИЧЕСКИМ кадрам готового фильма:
  - берёт edit_decisions (cuts) и script (фактические фразы);
  - извлекает кадр из середины каждой сцены final.mp4;
  - для каждого кадра сравнивает ТОЧНУЮ фразу сцены с фразами других сцен
    (distractors) через CLIP;
  - сохраняет оценки, verdict и причины.

CLIP similarity = косинус, НЕ вероятность; решение относительное, без
универсального абсолютного порога. Для English-only CLIP используется
дословный перевод фразы (exact_phrase_en), оригинал сохраняется.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

# Дословные английские переводы фраз (для English-only CLIP; оригинал хранится рядом).
EN = {
    "Sears начался в 1886 году как посылочная торговля каталогом.":
        "Sears began in 1886 as a mail-order catalog business.",
    "Каталог приносил товары туда, где не было магазинов.":
        "The catalog delivered goods where there were no stores.",
    "Каталог приносил товары туда, где не было магазинов Sears.":
        "The Sears catalog delivered goods where there were no Sears stores.",
    "В 1925 году компания открыла первые розничные магазины.":
        "In 1925 the company opened its first retail stores.",
    "К концу двадцатого века Sears был крупнейшим ритейлером страны.":
        "By the late twentieth century Sears was the largest retailer in the country.",
    "В 1973 году штаб-квартира переехала в Sears Tower в Чикаго.":
        "In 1973 headquarters moved into the Sears Tower in Chicago.",
    "Бизнес-модель держалась на магазине, складе и персонале.":
        "The business model relied on stores, warehouses and staff.",
    "Выручка Sears: с 47 миллиардов долларов в 2008 до 17 в 2017.":
        "Sears revenue fell from 47 billion dollars in 2008 to 17 in 2017.",
    "Розница стала дороже, а покупатели уходили в интернет.":
        "Retail became more expensive and shoppers went online.",
    "Товары шли с заводов на склады, а склады стоили компании дорого.":
        "Goods went from factories to warehouses, and warehouses cost the company a lot.",
    "В 2015-м Sears продал 235 магазинов за 2,7 миллиарда долларов.":
        "In 2015 Sears sold 235 stores for 2.7 billion dollars.",
    "В октябре 2018 года Sears Holdings подал на банкротство.":
        "In October 2018 Sears Holdings filed for bankruptcy.",
    "В 2019-м активы выкупила Transformco Эдди Лэмперта.":
        "In 2019 Eddie Lampert's Transformco bought the assets.",
    "Что осталось: несколько магазинов и история целой бизнес-модели.":
        "What remains: a few stores and the history of an entire business model.",
}


def _frame(video: Path, at: float, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-ss", f"{max(at, 0):.2f}", "-i", str(video),
         "-frames:v", "1", "-vf", "scale=640:-1", str(out)],
        capture_output=True, timeout=120,
    )
    if not out.exists():
        raise RuntimeError(f"кадр не извлечён: {video} @ {at}")
    return out


def _section_texts(script: dict) -> dict[str, str]:
    return {str(s.get("id")): str(s.get("text") or "") for s in script.get("sections") or []}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Финальный vision-отчёт по кадрам фильма")
    parser.add_argument("project_id")
    parser.add_argument("--json-out", default="")
    args = parser.parse_args(argv[1:])

    from lib import clip_embedder
    from lib.clip_ranker import vision_check

    project = REPO_ROOT / "projects" / args.project_id
    edit = json.loads((project / "artifacts" / "edit_decisions.json").read_text(encoding="utf-8"))
    script = json.loads((project / "artifacts" / "script.yaml").read_text(encoding="utf-8")) \
        if (project / "artifacts" / "script.yaml").suffix == ".json" else None
    if script is None:
        import yaml
        script = yaml.safe_load((project / "artifacts" / "script.yaml").read_text(encoding="utf-8"))
    texts = _section_texts(script)
    section_list = [texts[str(s.get("id"))] for s in script.get("sections") or []]
    final = project / "renders" / "final.mp4"

    beats = []
    frames_dir = project / "work" / "vision_frames"
    for idx, cut in enumerate(edit["cuts"]):
        phrase_ru = str(cut.get("reason") or "")  # полная фраза сценария
        if not phrase_ru:
            continue
        t = float(cut["start"]) + float(cut["duration"]) / 2
        frame = _frame(final, t, frames_dir / f"{cut['cut_id']}.jpg")
        others = [p for p in section_list if p != phrase_ru][:3]
        check = vision_check(
            image_embedding=clip_embedder.embed_images([str(frame)])[0],
            exact_phrase=EN.get(phrase_ru, phrase_ru),
            distractor_phrases=[EN.get(o, o) for o in others],
        )
        beats.append({
            "beat_id": cut["cut_id"],
            "exact_phrase": phrase_ru,          # оригинал (источник правды)
            "exact_phrase_en": EN.get(phrase_ru),
            "visual_type": cut.get("visual_type"),
            "frame": str(frame),
            "selected_verdict": check["verdict"],
            "vision_checks": [{**check, "candidate": str(frame)}],
            "selection_reason": check["reason"],
        })

    report = {
        "note": ("CLIP similarity = косинус, НЕ вероятность; только предварительный ранг. "
                 "English-only CLIP: скоринг по дословному переводу, оригинал сохранён."),
        "model": clip_embedder.model_info(),
        "film": {"final": str(final), "cuts": len(edit["cuts"])},
        "beats": beats,
    }
    out = Path(args.json_out) if args.json_out else project / "artifacts" / "clip_vision_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    from collections import Counter

    summary = Counter(b["selected_verdict"] for b in beats)
    for beat in beats:
        print(f"{beat['beat_id']} [{beat['visual_type']:14}] {beat['selected_verdict']:9} | {beat['selection_reason'][:100]}")
    print("итого:", dict(summary))
    print("отчёт:", out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
