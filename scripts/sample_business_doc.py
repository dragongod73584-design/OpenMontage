#!/usr/bin/env python3
"""scripts/sample_business_doc.py <project_id>

Собирает 45–60-секундный sample бизнес-документалистики:
  - реальные видео из свободных архивов (archive.org / Wikimedia Commons);
  - архивный стилл с движением камеры (Ken Burns);
  - оригинальная 2D-анимация (бизнес-модель) и график (конкретные данные с источником);
  - озвучка edge-tts, субтитры (SRT), эмбиент-звук (локально сгенерированный ffmpeg);
  - timeline (edit_decisions) и asset_manifest с provenance;
  - в конце прогоняет scripts/business_doc_qa.py.

Всё бесплатно и без ключей. Реальные кадры уже скачаны в
projects/business-doc-sample/raw* (через direct_clip_search).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

WIDTH, HEIGHT, FPS = 1280, 720, 24
PROJECT_ID = sys.argv[1] if len(sys.argv) > 1 else "business-doc-sample"
PROJECT_DIR = REPO_ROOT / "projects" / PROJECT_ID
ARTIFACTS = PROJECT_DIR / "artifacts"
ASSETS = PROJECT_DIR / "assets"
RENDERS = PROJECT_DIR / "renders"
AUDIO = ASSETS / "audio"
VIDEO = ASSETS / "video"
IMAGES = ASSETS / "images"
ANIM = ASSETS / "animation"
WORK = PROJECT_DIR / "work"

# Источники реальных кадров (скачаны direct_clip_search).
SOURCE_CLIPS = {
    "store": REPO_ROOT / "projects/business-doc-sample/raw2/clips/wikimedia_79787576.webm",
    "closing": REPO_ROOT / "projects/business-doc-sample/raw/clips/archive_org_wolf-wyle-closing.mp4",
    "factory": REPO_ROOT / "projects/business-doc-sample/raw/clips/wikimedia_50312936.webm",
}

PROVENANCE = {
    "store": {
        "url": "https://commons.wikimedia.org/wiki/File:Department_Store_Dec09_A.webm",
        "creator": "Andrew Lehman",
        "license": "CC BY-SA 2.0",
        "commercial_restrictions": "attribution required; share-alike",
        "accessed_at": "2026-12-09",
    },
    "closing": {
        "url": "https://archive.org/details/wolf-wyle-closing",
        "creator": "Lexington Herald Leader (item uploaded to Internet Archive)",
        "license": "Public Domain / CC (archive.org - verify per item)",
        "commercial_restrictions": "verify on archive.org item page",
        "accessed_at": "2026-12-09",
    },
    "factory": {
        "url": "https://commons.wikimedia.org/wiki/File:RV_assembly_at_Jayco.webm",
        "creator": "Doug Coldwell",
        "license": "CC BY-SA 3.0",
        "commercial_restrictions": "attribution required; share-alike",
        "accessed_at": "2026-12-09",
    },
}

# Сценарий: фраза -> визуальный источник.
PHRASES = [
    {"id": "p1", "text": "Товар начинается на заводе.", "source": "factory"},
    {"id": "p2", "text": "Оттуда он едет на склад, а потом в универмаг.", "source": "store"},
    {"id": "p3", "text": "Универмаг двадцатого века продавал всё: одежду, мебель, инструменты.", "source": "store"},
    {"id": "p4", "text": "Но каждый магазин - это аренда, склад и сотни сотрудников.", "source": "still"},
    {"id": "p5", "text": "Постоянные расходы растут, а покупатели уходят в интернет.", "source": "model"},
    {"id": "p6", "text": "Выручка Sears упала с 47 миллиардов долларов в 2008 до 17 миллиардов в 2017.", "source": "chart"},
    {"id": "p7", "text": "В 2018 году Sears подал на банкротство и начал закрывать магазины.", "source": "closing"},
    {"id": "p8", "text": "Это история не одного магазина, а целой бизнес-модели.", "source": "closing"},
]

MIN_SCENE = 5.0   # секунд
MIN_SCENE_REAL = 6.5  # реальные кадры держим чуть дольше
PAD = 1.2        # пауза после фразы


def run(cmd: list[str], *, timeout: int = 300) -> subprocess.CompletedProcess:
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                          encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        raise RuntimeError(f"cmd failed ({cmd[0]}): {(proc.stderr or '')[-800:]}")
    return proc


def probe_duration(path: Path) -> float:
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=noprint_wrappers=1:nokey=1", str(path)])
    return float(out.stdout.strip())


def tts(phrase: dict) -> Path:
    """Озвучка фразы через edge_tts (бесплатно) с повторами при сбоях сети."""
    out = AUDIO / f"{phrase['id']}.wav"
    if out.exists():
        try:
            if probe_duration(out) > 0.2:
                return out
        except Exception:
            pass
        out.unlink(missing_ok=True)  # битый файл от прерванного прогона
    from tools.audio.edge_tts import EdgeTTS
    last_error = None
    for attempt in range(3):
        result = EdgeTTS().execute({
            "text": phrase["text"], "language": "ru",
            "voice": "ru-RU-SvetlanaNeural", "output_path": str(out), "pitch": "+0Hz",
        })
        if result.success:
            return out
        last_error = result.error
    raise RuntimeError(f"edge_tts: {last_error}")


def ken_burns_still() -> Path:
    """Стилл из архивного видео с медленным zoom (движение камеры)."""
    out = IMAGES / "archive-still.jpg"
    if not out.exists():
        run(["ffmpeg", "-y", "-v", "error", "-ss", "8", "-i", str(SOURCE_CLIPS["closing"]),
             "-frames:v", "1", str(out)])
    return out


# --- 2D-анимация (Pillow frames -> ffmpeg) --------------------------------

def _frames_to_video(frames_dir: Path, pattern: str, out: Path, seconds: float) -> None:
    run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
         "-i", str(frames_dir / pattern), "-t", f"{seconds:.2f}",
         "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)])


def render_model_animation(seconds: float) -> Path:
    """2D-анимация бизнес-модели: три блока появляются по очереди + рост расходов."""
    out = ANIM / "model.mp4"
    if out.exists():
        return out
    from PIL import Image, ImageDraw, ImageFont
    frames = WORK / "model_frames"
    frames.mkdir(parents=True, exist_ok=True)
    total = int(seconds * FPS)
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    try:
        big = ImageFont.truetype(font_path, 44)
        small = ImageFont.truetype(font_path, 28)
    except OSError:
        big = small = ImageFont.load_default()
    blocks = [("Аренда", 0.0), ("Склад", 0.3), ("Люди", 0.6)]
    for i in range(total):
        t = i / max(1, total - 1)
        img = Image.new("RGB", (WIDTH, HEIGHT), (110, 102, 90))
        draw = ImageDraw.Draw(img)
        draw.text((60, 48), "Модель универмага: постоянные расходы", font=big, fill=(255, 255, 255))
        for idx, (label, appear) in enumerate(blocks):
            if t < appear:
                continue
            alpha = min(1.0, (t - appear) / 0.12)
            x = 140 + idx * 340
            color = (56 * alpha + 15, 189 * alpha + 23, 248 * alpha + 42)
            draw.rounded_rectangle([x, 250, x + 280, 390], radius=16,
                                   fill=tuple(int(c) for c in color))
            draw.text((x + 40, 300), label, font=big, fill=(15, 23, 42))
        # растущая полоса расходов
        cost = int(t * (WIDTH - 200))
        draw.rectangle([100, 560, 100 + cost, 610], fill=(245, 158, 11))
        draw.text((100, 500), "расходы", font=small, fill=(245, 158, 11))
        img.save(frames / f"f{i:04d}.png")
    _frames_to_video(frames, "f%04d.png", out, seconds)
    return out


def render_chart(seconds: float) -> Path:
    """Анимированный бар-чарт выручки Sears (конкретные данные + источник)."""
    out = ANIM / "chart.mp4"
    if out.exists():
        return out
    from PIL import Image, ImageDraw, ImageFont
    frames = WORK / "chart_frames"
    frames.mkdir(parents=True, exist_ok=True)
    data = [("2008", 46.8), ("2010", 42.7), ("2012", 39.9), ("2014", 31.2),
            ("2015", 25.1), ("2016", 22.1), ("2017", 16.7)]
    max_val = 50.0
    total = int(seconds * FPS)
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    try:
        big = ImageFont.truetype(font_path, 44)
        small = ImageFont.truetype(font_path, 24)
    except OSError:
        big = small = ImageFont.load_default()
    for i in range(total):
        t = i / max(1, total - 1)
        img = Image.new("RGB", (WIDTH, HEIGHT), (110, 102, 90))
        draw = ImageDraw.Draw(img)
        draw.text((60, 40), "Выручка Sears, $ млрд", font=big, fill=(255, 255, 255))
        base_y = 600
        for idx, (year, value) in enumerate(data):
            appear = idx / len(data)
            if t < appear:
                continue
            grow = min(1.0, (t - appear) / 0.15)
            h = int((value / max_val) * 400 * grow)
            x = 90 + idx * 165
            draw.rectangle([x, base_y - h, x + 110, base_y], fill=(56, 189, 248))
            draw.text((x + 10, base_y + 8), year, font=small, fill=(148, 163, 184))
            if grow >= 1.0:
                draw.text((x + 10, base_y - h - 34), f"{value:.0f}", font=small, fill=(255, 255, 255))
        draw.text((60, 680), "Источник: годовые отчёты Sears, BBC/AP (2018)", font=small, fill=(148, 163, 184))
        img.save(frames / f"f{i:04d}.png")
    _frames_to_video(frames, "f%04d.png", out, seconds)
    return out


# --- Сборка сцены ---------------------------------------------------------

def normalize_video(src: Path, out: Path, duration: float, start: float = 0.0) -> None:
    """Обрезка + масштаб/кроп до 1280x720 + 24 fps."""
    run([
        "ffmpeg", "-y", "-v", "error", "-ss", f"{start:.2f}", "-i", str(src),
        "-t", f"{duration:.2f}",
        "-vf", f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase,"
               f"crop={WIDTH}:{HEIGHT},fps={FPS}",
        "-an", "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out),
    ])


def ken_burns_scene(still: Path, out: Path, duration: float) -> None:
    """Медленный zoom-in стилла (движение камеры, не слайд)."""
    frames = int(duration * FPS)
    run([
        "ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", str(still),
        "-t", f"{duration:.2f}",
        "-vf", f"scale={WIDTH * 2}:{HEIGHT * 2},"
               f"zoompan=z='min(1.0+0.0008*on,1.15)':d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS},"
               f"trim=duration={duration:.2f}",
        "-an", "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out),
    ])


def final_card(out: Path, duration: float) -> None:
    frames_dir = WORK / "card_frames"
    frames_dir.mkdir(parents=True, exist_ok=True)
    from PIL import Image, ImageDraw, ImageFont
    try:
        big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 54)
        small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30)
    except OSError:
        big = small = ImageFont.load_default()
    for i in range(int(duration * FPS)):
        img = Image.new("RGB", (WIDTH, HEIGHT), (110, 102, 90))
        draw = ImageDraw.Draw(img)
        draw.text((90, 290), "Бизнес-модели меняются.", font=big, fill=(255, 255, 255))
        draw.text((90, 380), "Sample business-documentary pipeline", font=small, fill=(148, 163, 184))
        img.save(frames_dir / f"c{i:04d}.png")
    _frames_to_video(frames_dir, "c%04d.png", out, duration)


# --- Аудио ----------------------------------------------------------------

def build_audio(scene_audio: list[tuple[Path, float]], out: Path, total_duration: float) -> None:
    """Склейка озвучки с паузами + тихий эмбиент, микс в один WAV."""
    concat_dir = WORK / "audio_parts"
    concat_dir.mkdir(parents=True, exist_ok=True)
    silence = concat_dir / "sil.wav"
    if not silence.exists():
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
             "-i", f"anullsrc=r=44100:cl=mono", "-t", f"{PAD:.2f}", str(silence)])
    parts: list[str] = []
    narration = WORK / "narration.wav"
    for idx, (wav, dur) in enumerate(scene_audio):
        parts.append(str(wav))
        parts.append(str(silence))
    list_file = WORK / "audio_list.txt"
    list_file.write_text("\n".join(f"file '{p}'" for p in parts), encoding="utf-8")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", str(list_file), "-ar", "44100", "-ac", "1", str(narration)])
    total = probe_duration(narration)
    # эмбиент: низкий аккорд + лёгкое дрожание, на всю длину таймлайна
    ambience = WORK / "ambience.wav"
    run(["ffmpeg", "-y", "-v", "error",
         "-f", "lavfi", "-i", f"sine=frequency=110:duration={total_duration:.2f}",
         "-f", "lavfi", "-i", f"sine=frequency=164.81:duration={total_duration:.2f}",
         "-filter_complex", "[0][1]amix=inputs=2:weights=0.6 0.4,tremolo=f=0.3:d=0.6,volume=0.06",
         str(ambience)])
    run(["ffmpeg", "-y", "-v", "error", "-i", str(narration), "-i", str(ambience),
         "-filter_complex", "[0]volume=1.0,apad[n];[1]volume=1.0[a];[n][a]amix=inputs=2:duration=longest",
         "-t", f"{total_duration:.2f}", "-ar", "44100", str(out)])


# --- main -----------------------------------------------------------------

def main() -> int:
    for d in (ARTIFACTS, AUDIO, VIDEO, IMAGES, ANIM, RENDERS, WORK):
        d.mkdir(parents=True, exist_ok=True)

    # 1. Озвучка + длительности сцен
    scene_audio: list[tuple[Path, float]] = []
    scene_durations: list[float] = []
    for phrase in PHRASES:
        wav = tts(phrase)
        duration = probe_duration(wav)
        scene_audio.append((wav, duration))
        floor = MIN_SCENE_REAL if phrase["source"] in SOURCE_CLIPS else MIN_SCENE
        scene_durations.append(max(duration + PAD, floor))

    # 2. 2D-анимация (длительность сцены = длительности рендера)
    model_video = render_model_animation(scene_durations[4])
    chart_video = render_chart(scene_durations[5])
    scene_durations[4] = probe_duration(model_video)
    scene_durations[5] = probe_duration(chart_video)

    # 3. Реальные сцены и стилл
    still = ken_burns_still()
    scene_sources: list[tuple[str, Path | None]] = []
    for idx, phrase in enumerate(PHRASES):
        src = phrase["source"]
        duration = scene_durations[idx]
        out = VIDEO / f"scene_{idx + 1:02d}.mp4"
        if src in SOURCE_CLIPS:
            start = 2.0 + (idx * 3.0) % 10  # разные стартовые точки, не повторяя кадры
            normalize_video(SOURCE_CLIPS[src], out, duration, start=start)
        elif src == "still":
            ken_burns_scene(still, out, duration)
        elif src == "model":
            normalize_video(model_video, out, min(duration, probe_duration(model_video)))
        elif src == "chart":
            normalize_video(chart_video, out, min(duration, probe_duration(chart_video)))
        else:
            final_card(out, duration)
        scene_sources.append((src, out))

    # 4. Конкатенация сцен
    concat_list = WORK / "scenes.txt"
    concat_list.write_text("\n".join(f"file '{out}'" for _, out in scene_sources), encoding="utf-8")
    body = WORK / "body.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", str(concat_list), "-c", "copy", str(body)])

    # 5. Аудио
    final_audio = AUDIO / "mix.wav"
    build_audio(scene_audio, final_audio, sum(scene_durations))

    # 6. Финальный мьюкс
    final = RENDERS / "final.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(body), "-i", str(final_audio),
         "-c:v", "copy", "-c:a", "aac", "-shortest", str(final)])

    # 7. Субтитры (SRT из таймингов фраз)
    def fmt(seconds: float) -> str:
        h, rem = divmod(seconds, 3600)
        m, s = divmod(rem, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s - int(s)) * 1000):03d}"

    srt_lines, cursor = [], 0.0
    for idx, (phrase, duration) in enumerate(zip(PHRASES, scene_durations)):
        start, end = cursor + 0.3, cursor + max(0.3, duration - 0.5)
        srt_lines += [str(idx + 1), f"{fmt(start)} --> {fmt(end)}", phrase["text"], ""]
        cursor += duration
    (PROJECT_DIR / "subtitles.srt").write_text("\n".join(srt_lines), encoding="utf-8")

    # 8. Timeline (edit_decisions) + asset_manifest с provenance
    cuts, assets, cursor = [], [], 0.0
    for idx, ((phrase, (src, out)), duration) in enumerate(zip(zip(PHRASES, scene_sources), scene_durations)):
        cut_id = f"s{idx + 1:02d}"
        visual_type = "real_video" if src in SOURCE_CLIPS else (
            "2d_animation" if src == "model" else (
                "chart" if src == "chart" else "archive_photo"))
        cuts.append({
            "cut_id": cut_id, "scene_id": cut_id, "source": f"a{idx + 1:02d}",
            "start": round(cursor, 2), "duration": round(duration, 2),
            "transition": "cut", "reason": phrase["text"][:60],
            "visual_type": visual_type, "focus_change": duration > 8,
        })
        if src in SOURCE_CLIPS:
            prov = dict(PROVENANCE[src])
            provider, model = src, "archive footage"
        elif src == "still":
            prov = dict(PROVENANCE["closing"])
            prov["url"] = "local://business-doc-sample/archive-still.jpg"
            prov["creator"] = "кадр из Wolf Wyle closing (Internet Archive)"
            provider, model = "archive_org", "still from archive footage"
        elif src == "model":
            prov = {"url": "local://business-doc-sample/model.mp4", "creator": "OpenMontage",
                    "license": "generated locally", "commercial_restrictions": "none",
                    "accessed_at": "2026-12-09"}
            provider, model = "openmontage", "pillow-2d-animation"
        else:  # chart
            prov = {"url": "local://business-doc-sample/chart.mp4", "creator": "OpenMontage",
                    "license": "generated locally", "commercial_restrictions": "none",
                    "accessed_at": "2026-12-09"}
            provider, model = "openmontage", "pillow-chart (Sears 10-K data)"
        assets.append({
            "id": f"a{idx + 1:02d}",
            "type": "video",
            "path": str(out.relative_to(PROJECT_DIR)),
            "source_tool": "direct_clip_search" if src in SOURCE_CLIPS else "sample_business_doc",
            "scene_id": cut_id,
            "provider": provider,
            "model": model,
            "visual_type": visual_type,
            "mock": False,
            "provenance": prov,
            "generation_summary": f"{visual_type}: {phrase['text'][:50]}",
        })
        cursor += duration

    edit = {"cuts": cuts, "total_duration_seconds": round(cursor, 2),
            "audio": {"narration": "assets/audio/mix.wav", "music": None},
            "render_runtime": "ffmpeg"}
    (ARTIFACTS / "edit_decisions.json").write_text(json.dumps(edit, ensure_ascii=False, indent=2), encoding="utf-8")
    (ARTIFACTS / "asset_manifest.json").write_text(
        json.dumps({"version": "1.0", "expected_source": "local", "assets": assets}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    (ARTIFACTS / "script.yaml").write_text(
        "language: ru\nsections:\n" + "".join(
            f"  - id: {p['id']}\n    text: \"{p['text']}\"\n" for p in PHRASES),
        encoding="utf-8")

    # 9. Контакт-лист
    run(["ffmpeg", "-y", "-v", "error", "-i", str(final),
         "-vf", "fps=1/4,scale=320:-1,tile=4x2",
         "-frames:v", "1", str(PROJECT_DIR / "contact_sheet.jpg")])

    # 10. QA
    from scripts.business_doc_qa import check_project
    report = check_project(PROJECT_ID, projects_dir=REPO_ROOT / "projects")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
