#!/usr/bin/env python3
"""scripts/reference_analysis.py <url|video_path> [--out DIR] [--frames N]

Анализ референсной документалки для изучения стиля монтажа (референсы НЕ попадают
в выходные фильмы):

  1. если дан URL — скачивание через yt-dlp (mp4, до 720p, с авто-субтитрами если есть);
  2. детекция сцен (scene_detect, ffmpeg);
  3. статистика планов: число, средняя/медианная длина, планов в минуту, распределение;
  4. сэмплирование кадров (frame_sampler) + контакт-лист;
  5. если есть субтитры — темп речи (слов/мин);
  6. профиль стиля в JSON.

Пример:
    python scripts/reference_analysis.py https://www.youtube.com/watch?v=...
"""

from __future__ import annotations

import argparse
import json
import statistics
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

DEFAULT_OUT = REPO_ROOT / "projects" / "_references"


def download(url: str, out_dir: Path) -> Path:
    """Скачивает референс через yt-dlp (mp4 <=720p). Возвращает путь к файлу."""
    out_dir.mkdir(parents=True, exist_ok=True)
    template = str(out_dir / "%(id)s.%(ext)s")
    proc = subprocess.run(
        ["yt-dlp", "-f", "best[height<=720][ext=mp4]/best[height<=720]/best",
         "--no-playlist", "--write-auto-subs", "--sub-langs", "ru,en",
         "--sub-format", "vtt", "-o", template, url],
        capture_output=True, text=True, timeout=900,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"yt-dlp не смог скачать: {(proc.stderr or '')[-500:]}")
    files = sorted(out_dir.glob("*.mp4"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not files:
        raise RuntimeError("yt-dlp: mp4 не найден после скачивания")
    return files[0]


def _detect_scenes(video: Path, threshold: float = 0.25, min_scene: float = 1.0) -> list[dict]:
    """Детекция сцен через ffmpeg showinfo (надёжнее lavfi/ffprobe)."""
    import re

    proc = subprocess.run(
        ["ffmpeg", "-i", str(video), "-filter:v", f"select='gt(scene,{threshold})',showinfo",
         "-f", "null", "-"],
        capture_output=True, text=True, timeout=1800,
    )
    times = [0.0]
    for match in re.finditer(r"pts_time:([0-9.]+)", proc.stderr or ""):
        ts = float(match.group(1))
        if ts - times[-1] >= min_scene:
            times.append(ts)
    duration = float(subprocess.run(
        ["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
        capture_output=True, text=True, timeout=120,
    ).stdout.strip() or 0)
    times.append(duration)
    return [
        {"index": i, "start_seconds": round(times[i], 3), "end_seconds": round(times[i + 1], 3),
         "duration_seconds": round(times[i + 1] - times[i], 3)}
        for i in range(len(times) - 1)
    ]


def _tool(name: str):
    from tools.tool_registry import registry

    registry.discover()
    tool = registry.get(name)
    if tool is None:
        raise RuntimeError(f"инструмент не найден: {name}")
    return tool


def scene_stats(scene_result: dict) -> dict:
    """Статистика длин планов из результата scene_detect."""
    scenes = scene_result.get("scenes") or []
    lengths = []
    for idx, scene in enumerate(scenes):
        start = float(scene.get("start_seconds", scene.get("start")) or 0)
        end = float(scene.get("end_seconds", scene.get("end")) or 0)
        if end > start:
            lengths.append(end - start)
    if not lengths:
        return {"shots": 0}
    total = sum(lengths)
    buckets = {"<1s": 0, "1-3s": 0, "3-6s": 0, "6-10s": 0, ">10s": 0}
    for length in lengths:
        if length < 1:
            buckets["<1s"] += 1
        elif length < 3:
            buckets["1-3s"] += 1
        elif length < 6:
            buckets["3-6s"] += 1
        elif length < 10:
            buckets["6-10s"] += 1
        else:
            buckets[">10s"] += 1
    return {
        "shots": len(lengths),
        "mean_seconds": round(statistics.mean(lengths), 2),
        "median_seconds": round(statistics.median(lengths), 2),
        "min_seconds": round(min(lengths), 2),
        "max_seconds": round(max(lengths), 2),
        "shots_per_minute": round(len(lengths) / (total / 60), 1) if total else 0,
        "duration_seconds": round(total, 1),
        "distribution": buckets,
    }


def speech_stats(vtt_path: Path) -> dict:
    """Темп речи по субтитрам VTT (если скачаны)."""
    text = vtt_path.read_text(encoding="utf-8", errors="ignore")
    lines = [ln.strip() for ln in text.splitlines()
             if ln.strip() and "-->" not in ln and not ln.startswith(("WEBVTT", "Kind:", "Language:", "NOTE"))]
    words = sum(len(ln.split()) for ln in lines)
    return {"subtitle_file": str(vtt_path.name), "words": words}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Анализ стиля референсной документалки")
    parser.add_argument("source", help="URL или локальный видеофайл")
    parser.add_argument("--out", default=str(DEFAULT_OUT))
    parser.add_argument("--frames", type=int, default=12)
    args = parser.parse_args(argv[1:])

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.source.startswith(("http://", "https://")):
        video = download(args.source, out_dir)
    else:
        video = Path(args.source)
        if not video.is_file():
            print(f"файл не найден: {video}", file=sys.stderr)
            return 2

    # 1. сцены
    # Примечание: tools/analysis/scene_detect.py через lavfi отдаёт пустые pts_time
    # (баг ядра, не правим) -> для анализа референсов режем напрямую ffmpeg/showinfo.
    scenes = _detect_scenes(video, threshold=0.25)
    (out_dir / f"{video.stem}_scenes.json").write_text(
        json.dumps({"scenes": scenes}, ensure_ascii=False, indent=2), encoding="utf-8")
    stats = scene_stats({"scenes": scenes})

    # 2. кадры + контакт-лист
    sampler = _tool("frame_sampler")
    duration = stats.get("duration_seconds") or 60
    frames_result = sampler.execute({
        "input_path": str(video),
        "strategy": "interval",
        "interval_seconds": max(duration / max(args.frames, 1), 1.0),
        "max_frames": args.frames,
        "output_dir": str(out_dir / f"{video.stem}_frames"),
        "format": "jpg",
    })
    frames = []
    if frames_result.success:
        frames = frames_result.data.get("frames") or []
        frame_files = [f.get("path") for f in frames if isinstance(f, dict) and f.get("path")]
        if frame_files:
            list_file = out_dir / f"{video.stem}_frames.txt"
            list_file.write_text("\n".join(f"file '{f}'" for f in frame_files), encoding="utf-8")
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(list_file),
                 "-vf", f"scale=320:-1,tile={min(len(frame_files), 4)}x{max(1, (min(len(frame_files), 12) + 3) // 4)}",
                 "-frames:v", "1", str(out_dir / f"{video.stem}_contact_sheet.jpg")],
                capture_output=True, timeout=300,
            )

    # 3. субтитры
    speech = {}
    vtts = sorted(out_dir.glob("*.vtt"))
    if vtts:
        speech = speech_stats(vtts[0])

    profile = {
        "source": args.source,
        "video": str(video),
        "scene_stats": stats,
        "speech": speech,
        "contact_sheet": str(out_dir / f"{video.stem}_contact_sheet.jpg"),
        "note": "Референс используется только для изучения стиля, не для включения в выходные фильмы.",
    }
    profile_path = out_dir / f"{video.stem}_profile.json"
    profile_path.write_text(json.dumps(profile, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(profile, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
