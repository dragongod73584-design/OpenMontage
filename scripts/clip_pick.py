#!/usr/bin/env python3
"""scripts/clip_pick.py <source_video> --phrase EN --duration SEC [--window START:END]

Систематический подбор фрагмента видео под точную фразу сценария:
  - извлекает кадры через равные интервалы окна;
  - считает CLIP-близость к фразе и к фразам-обманкам;
  - возвращает лучший timestamp, оценки и verdict (match/ambiguous/mismatch).

CLIP similarity = косинус, НЕ вероятность; абсолютный порог не используется.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))


def _frames(video: Path, start: float, end: float, step: float, out_dir: Path) -> list[tuple[float, Path]]:
    out_dir.mkdir(parents=True, exist_ok=True)
    frames: list[tuple[float, Path]] = []
    t = start
    while t <= end:
        out = out_dir / f"f_{int(t):05d}.jpg"
        if not out.exists():
            proc = subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.1f}", "-i", str(video),
                 "-frames:v", "1", "-vf", "scale=640:-1", str(out)],
                capture_output=True, text=True, timeout=120,
            )
            if proc.returncode != 0 or not out.exists():
                t += step
                continue
        frames.append((t, out))
        t += step
    return frames


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Подбор фрагмента видео под фразу через CLIP")
    parser.add_argument("source")
    parser.add_argument("--phrase", required=True)
    parser.add_argument("--phrase-ru", default="")
    parser.add_argument("--distractor", action="append", default=[])
    parser.add_argument("--window", default="0:120")
    parser.add_argument("--step", type=float, default=5.0)
    parser.add_argument("--json-out", default="")
    args = parser.parse_args(argv[1:])

    from lib import clip_embedder
    from lib.clip_ranker import vision_check

    source = Path(args.source)
    start, end = (float(x) for x in args.window.split(":"))
    work = REPO_ROOT / "projects" / "_clip_pick" / source.stem
    frames = _frames(source, start, end, args.step, work)
    if not frames:
        print("нет кадров в окне", file=sys.stderr)
        return 2
    embeddings = clip_embedder.embed_images([str(p) for _, p in frames])
    results = []
    for idx, (timestamp, path) in enumerate(frames):
        check = vision_check(
            image_embedding=embeddings[idx],
            exact_phrase=args.phrase,
            distractor_phrases=args.distractor,
        )
        check["timestamp"] = timestamp
        check["frame"] = str(path)
        results.append(check)
    results.sort(key=lambda r: r["exact_score"], reverse=True)
    best = results[0]
    out = {
        "source": str(source),
        "window": [start, end],
        "step": args.step,
        "phrase": args.phrase,
        "phrase_ru": args.phrase_ru,
        "best_timestamp": best["timestamp"],
        "best_verdict": best["verdict"],
        "best_score": best["exact_score"],
        "margin": best["margin"],
        "reason": best["reason"],
        "top5": [
            {"t": r["timestamp"], "score": r["exact_score"], "verdict": r["verdict"]}
            for r in results[:5]
        ],
        "note": "CLIP cosine, не вероятность; решение относительное.",
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
