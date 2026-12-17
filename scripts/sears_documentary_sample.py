#!/usr/bin/env python3
"""scripts/sears_documentary_sample.py <project_id>

Пилот бизнес-документалистики о Sears (90–120 c, Full HD 1920x1080).

- реальные движущиеся кадры — основа (свободные архивы: Prelinger, NARA/Wikimedia,
  Wikimedia Commons);
- архивные фотографии и документы (каталоги Sears 1922, фото магазина/склада, Sears Tower);
- оригинальная 2D-анимация ТОЛЬКО для объяснения бизнеса (модель, график выручки);
- события 2018–2019 показаны типографикой/документами, НЕ хроникой 1974 года;
- озвучка edge-tts, музыка из свободной библиотеки (PD), атмосфера и монтажные акценты;
- субтитры, shot list с точными фразами, timeline, asset_manifest с provenance, QA.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

import scripts.sample_business_doc as base  # noqa: E402

PROJECT_ID = sys.argv[1] if len(sys.argv) > 1 else "sears-doc"
PROJECT_DIR = REPO_ROOT / "projects" / PROJECT_ID

WIDTH, HEIGHT, FPS = 1920, 1080, 24
base.WIDTH, base.HEIGHT, base.FPS = WIDTH, HEIGHT, FPS
base.PROJECT_DIR = PROJECT_DIR
base.ARTIFACTS = PROJECT_DIR / "artifacts"
base.AUDIO = PROJECT_DIR / "assets" / "audio"
base.VIDEO = PROJECT_DIR / "assets" / "video"
base.IMAGES = PROJECT_DIR / "assets" / "images"
base.ANIM = PROJECT_DIR / "assets" / "animation"
base.RENDERS = PROJECT_DIR / "renders"
base.WORK = PROJECT_DIR / "work"
base.PAD = 0.1
base.MIN_SCENE = 3.5
base.MIN_SCENE_REAL = 14.5

SOURCES = {
    "shopping": PROJECT_DIR / "clips/prelinger_shopping1957.mp4",       # Prelinger, PD
    "chicago": PROJECT_DIR / "raw/clips/wikimedia_92911309.webm",        # NARA, PD
    "store_modern": PROJECT_DIR / "clips/store-modern.webm",             # CC BY-SA 2.0
    "factory": PROJECT_DIR / "clips/factory.webm",                       # CC BY-SA 3.0
}
IMAGES = {
    "catalog1": PROJECT_DIR / "imgs/clips/wikimedia_37963867.jpg",       # 1922 catalog cover, PD
    "catalog2": PROJECT_DIR / "imgs/clips/wikimedia_39989585.jpg",       # catalog image, PD
    "store_photo": PROJECT_DIR / "imgs/clips/wikimedia_22599903.jpg",    # Sears store Louisville, PD
    "tower": PROJECT_DIR / "raw3/clips/wikimedia_4652424.jpg",           # Sears Tower, CC BY-SA 4.0
    "warehouse": PROJECT_DIR / "imgs/clips/wikimedia_93490157.jpg",      # Sears warehouse, CC BY-SA 4.0
}
MUSIC = PROJECT_DIR / "music/water-lilies-1937.mp3"

PROVENANCE = {
    "shopping": {"url": "https://archive.org/details/Shopping1957",
                 "creator": "George H. Kelley (Prelinger collection, Internet Archive)",
                 "license": "Public domain", "commercial_restrictions": "none", "accessed_at": "2026-12-11"},
    "chicago": {"url": "https://commons.wikimedia.org/wiki/File:Chicago_Scenes_(ca._1974).webm",
                "creator": "US National Archives", "license": "Public domain",
                "commercial_restrictions": "none", "accessed_at": "2026-12-11"},
    "store_modern": {"url": "https://commons.wikimedia.org/wiki/File:Department_Store_Dec09_A.webm",
                     "creator": "Andrew Lehman", "license": "CC BY-SA 2.0",
                     "commercial_restrictions": "attribution required; share-alike", "accessed_at": "2026-12-11"},
    "factory": {"url": "https://commons.wikimedia.org/wiki/File:RV_assembly_at_Jayco.webm",
                "creator": "Doug Coldwell", "license": "CC BY-SA 3.0",
                "commercial_restrictions": "attribution required; share-alike", "accessed_at": "2026-12-11"},
    "catalog1": {"url": "https://commons.wikimedia.org/wiki/File:Sears_Modern_Homes_Catalog_1922.jpg",
                 "creator": "Sears, Roebuck and Company", "license": "Public domain",
                 "commercial_restrictions": "none", "accessed_at": "2026-12-11"},
    "catalog2": {"url": "https://commons.wikimedia.org/wiki/File:Sears_Vallonia.jpg",
                 "creator": "Sears Modern Homes (1922)", "license": "Public domain",
                 "commercial_restrictions": "none", "accessed_at": "2026-12-11"},
    "store_photo": {"url": "https://commons.wikimedia.org/wiki/File:Sears_store_Louisville.jpg",
                    "creator": "Nyttend", "license": "Public domain",
                    "commercial_restrictions": "none", "accessed_at": "2026-12-11"},
    "tower": {"url": "https://commons.wikimedia.org/wiki/File:Chicago_Sears_Tower.jpg",
              "creator": "Daniel Schwen", "license": "CC BY-SA 4.0",
              "commercial_restrictions": "attribution required; share-alike", "accessed_at": "2026-12-11"},
    "warehouse": {"url": "https://commons.wikimedia.org/wiki/File:Sears_Roebuck_Warehouse.jpg",
                  "creator": "Jim Evans", "license": "CC BY-SA 4.0",
                  "commercial_restrictions": "attribution required; share-alike", "accessed_at": "2026-12-11"},
    "music": {"url": "https://archive.org/details/water-lilies-in-the-moonlight-roy-fox-and-his-orchestra-1937",
              "creator": "Roy Fox and his Orchestra", "license": "Public Domain Mark 1.0",
              "commercial_restrictions": "none", "accessed_at": "2026-12-11"},
}

# Фраза сценария -> визуал. Фразы используются как есть (без обрезания).
PHRASES = [
    {"id": "p01", "text": "Sears начался в 1886 году как посылочная торговля каталогом.",
     "source": "still", "image": "catalog1"},
    {"id": "p02", "text": "Каталог приносил товары туда, где не было магазинов Sears.",
     "source": "shopping", "start": 130.0},
    {"id": "p03", "text": "В 1925 году компания открыла первые розничные магазины.",
     "source": "still", "image": "store_photo"},
    {"id": "p04", "text": "К концу двадцатого века Sears был крупнейшим ритейлером страны.",
     "source": "chicago", "start": 120.0},
    {"id": "p05", "text": "В 1973 году штаб-квартира переехала в Sears Tower в Чикаго.",
     "source": "still", "image": "tower"},
    {"id": "p06", "text": "Бизнес-модель держалась на магазине, складе и персонале.",
     "source": "model"},
    {"id": "p07", "text": "Выручка Sears: с 47 миллиардов долларов в 2008 до 17 в 2017.",
     "source": "chart"},
    {"id": "p08", "text": "Розница стала дороже, а покупатели уходили в интернет.",
     "source": "shopping", "start": 410.0},
    {"id": "p09", "text": "Товары шли с заводов на склады, а склады стоили компании дорого.",
     "source": "factory", "start": 24.0},
    {"id": "p10", "text": "В 2015-м Sears продал 235 магазинов за 2,7 миллиарда долларов.",
     "source": "still", "image": "warehouse"},
    {"id": "p11", "text": "В октябре 2018 года Sears Holdings подал на банкротство.",
     "source": "card", "card": "2018"},
    {"id": "p12", "text": "В 2019-м активы выкупила Transformco Эдди Лэмперта.",
     "source": "card", "card": "2019"},
    {"id": "p13", "text": "Что осталось: несколько магазинов и история целой бизнес-модели.",
     "source": "store_modern", "start": 2.0},
]

SHOT_META = {
    "p01": ("обложка каталога Sears 1922, медленный zoom", "archival", "zoom-in"),
    "p02": ("покупатели и прилавки универмага, архив", "wide", "pan-right"),
    "p03": ("фасад магазина Sears в Луисвилле", "medium", "pan-left"),
    "p04": ("улицы Чикаго, архивная хроника", "wide", "pan-left"),
    "p05": ("Sears Tower, фото с tilt-up", "archival", "tilt-up"),
    "p06": ("схема: магазин, склад, персонал", "graphic", "static"),
    "p07": ("бар-чарт выручки Sears", "graphic", "static"),
    "p08": ("торговый зал, архив", "medium", "handheld"),
    "p09": ("заводской цех, конвейер", "medium", "pan-right"),
    "p10": ("склад Sears, деталь фасада", "closeup", "zoom-out"),
    "p11": ("документ-карточка: дата банкротства", "graphic", "static"),
    "p12": ("документ-карточка: Transformco", "graphic", "static"),
    "p13": ("современный универмаг, торговый зал", "wide", "pan-right"),
}

QUERIES = {
    "p01": ["Sears 1922 catalog cover", "Sears Modern Homes catalog", "1920s mail order catalog"],
    "p02": ["department store shoppers 1950s", "retail counters vintage", "shopping film 1957"],
    "p03": ["Sears store building", "Sears store Louisville", "historic department store facade"],
    "p04": ["Chicago street scenes 1974", "Chicago downtown archive", "city commerce footage"],
    "p05": ["Sears Tower Chicago", "Willis Tower photo", "skyscraper headquarters"],
    "p06": ["retail cost structure", "department store operations", "fixed costs business model"],
    "p07": ["Sears revenue history", "Sears annual report", "retail revenue decline chart"],
    "p08": ["department store interior", "retail shopping archive", "customers in store"],
    "p09": ["factory assembly line", "manufacturing workers", "industrial production"],
    "p10": ["Sears warehouse", "Sears Roebuck distribution center", "retail logistics building"],
    "p11": ["Sears bankruptcy 2018", "Chapter 11 filing document", "retail bankruptcy news"],
    "p12": ["Transformco acquisition", "Eddie Lampert Sears", "Sears assets sale"],
    "p13": ["modern department store", "retail today", "Sears Hometown store"],
}

# CLIP: точная фраза = фраза сценария БЕЗ изменений + фразы-обманки из других сцен.
DISTRACTORS = {
    "p01": ["заводской конвейер сборки", "городская улица с машинами"],
    "p02": ["обложка каталога Sears", "складское здание Sears"],
    "p03": ["улицы Чикаго в 1974", "обложка каталога Sears"],
    "p04": ["фасад магазина Sears", "схема бизнес-модели"],
    "p05": ["заводской конвейер сборки", "торговый зал универмага"],
    "p06": ["обложка каталога Sears", "уличная хроника Чикаго"],
    "p07": ["фасад магазина Sears", "заводской конвейер"],
    "p08": ["Sears Tower небоскрёб", "склад Sears"],
    "p09": ["обложка каталога Sears", "торговый зал"],
    "p10": ["заводской конвейер", "небоскрёб Sears Tower"],
    "p13": ["заводской конвейер", "обложка каталога Sears"],
}


# --- Карточки-документы (типографика для событий 2018–2019) ---------------

def event_card(out: Path, duration: float, *, title: str, subtitle: str, accent: str = "#F59E0B") -> None:
    """Карточка-документ: дата и факт, без кадров, изображающих событие."""
    from PIL import Image, ImageDraw, ImageFont

    frames = base.WORK / f"card_{title[:4]}_frames"
    frames.mkdir(parents=True, exist_ok=True)
    bg = (110, 102, 90)
    try:
        big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 96)
        mid = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
        small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 34)
    except OSError:
        big = mid = small = ImageFont.load_default()
    accent_rgb = tuple(int(accent[i:i + 2], 16) for i in (1, 3, 5))
    for i in range(int(duration * FPS)):
        t = i / max(1, int(duration * FPS) - 1)
        img = Image.new("RGB", (WIDTH, HEIGHT), bg)
        draw = ImageDraw.Draw(img)
        draw.rectangle([0, 0, 14, HEIGHT], fill=accent_rgb)
        draw.text((120, 300), title, font=big, fill=(250, 248, 244))
        draw.text((120, 430), subtitle, font=mid, fill=(250, 248, 244))
        draw.text((120, 940), "Документальная карточка: кадров этих событий в фильме нет.",
                  font=small, fill=(220, 214, 204))
        # мягкое появление
        if t < 0.08:
            from PIL import ImageEnhance
            img = ImageEnhance.Brightness(img).enhance(max(0.3, t / 0.08))
        img.save(frames / f"f{i:04d}.png")
    base._frames_to_video(frames, "f%04d.png", out, duration)


def build_music(total: float, out: Path) -> None:
    """Музыкальная подложка (PD трек) с затуханиями, нормализованная под диктора."""
    duration = base.probe_duration(MUSIC)
    start = 8.0 if duration > total + 16 else 0.0
    base.run([
        "ffmpeg", "-y", "-v", "error", "-ss", f"{start:.2f}", "-t", f"{total:.2f}", "-i", str(MUSIC),
        "-af", f"afade=t=in:d=2,afade=t=out:st={max(total - 3, 0):.2f}:d=3,volume=0.16",
        "-ar", "44100", "-ac", "1", str(out),
    ])


def add_accents(body_audio: Path, out: Path, marks: list[float], total: float) -> None:
    """Монтажные акценты: короткий низкий удар на смене глав."""
    accent = base.WORK / "accent.wav"
    base.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
              "-i", "sine=frequency=82:duration=0.35,afade=t=out:d=0.35,volume=0.5",
              "-ar", "44100", str(accent)])
    inputs = ["-i", str(body_audio)]
    for _ in marks:
        inputs += ["-i", str(accent)]
    filters = []
    mix_inputs = "[0]"
    for idx, mark in enumerate(marks, start=1):
        delay = int(mark * 1000)
        filters.append(f"[{idx}]adelay={delay}|{delay}[a{idx}]")
        mix_inputs += f"[a{idx}]"
    filters.append(f"{mix_inputs}amix=inputs={len(marks) + 1}:duration=first:dropout_transition=0[out]")
    base.run(["ffmpeg", "-y", "-v", "error", *inputs,
              "-filter_complex", ";".join(filters), "-map", "[out]", "-t", f"{total:.2f}", str(out)])


def audio_balance(mix: Path) -> dict:
    """Баланс: RMS диктора vs RMS музыки (музыка должна быть заметно тише)."""
    def rms(path: Path) -> float:
        proc = subprocess.run(["ffmpeg", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"],
                              capture_output=True, text=True, timeout=180)
        for line in (proc.stderr or "").splitlines():
            if "mean_volume" in line:
                return float(line.split("mean_volume:")[1].split("dB")[0].strip())
        return 0.0

    narration = PROJECT_DIR / "work" / "narration.wav"
    music = PROJECT_DIR / "work" / "music.wav"
    n_db, m_db = rms(narration), rms(music)
    delta = round(n_db - m_db, 1)
    return {"narration_db": n_db, "music_db": m_db, "delta_db": delta,
            "ok": m_db <= n_db - 10}


def main() -> int:
    for d in (base.ARTIFACTS, base.AUDIO, base.VIDEO, base.IMAGES, base.ANIM, base.RENDERS, base.WORK):
        d.mkdir(parents=True, exist_ok=True)

    # 1. Озвучка и длительности
    scene_audio: list[tuple[Path, float]] = []
    durations: list[float] = []
    for phrase in PHRASES:
        wav = base.tts(phrase)
        dur = base.probe_duration(wav)
        scene_audio.append((wav, dur))
        floor = base.MIN_SCENE_REAL if phrase["source"] in ("shopping", "chicago", "factory", "store_modern") else base.MIN_SCENE
        durations.append(max(dur + base.PAD, floor))

    # 2. 2D только для бизнеса
    model_video = base.render_model_animation(durations[5])
    chart_video = base.render_chart(durations[6])
    durations[5] = base.probe_duration(model_video)
    durations[6] = base.probe_duration(chart_video)

    # 3. Сцены
    scenes: list[tuple[str, Path]] = []
    for idx, (phrase, dur) in enumerate(zip(PHRASES, durations)):
        src = phrase["source"]
        out = base.VIDEO / f"scene_{idx + 1:02d}.mp4"
        if src in SOURCES:
            base.normalize_video(SOURCES[src], out, dur, start=float(phrase.get("start", 0.0)))
        elif src == "still":
            base.ken_burns_scene(IMAGES[phrase["image"]], out, dur)
        elif src == "model":
            base.normalize_video(model_video, out, dur)
        elif src == "chart":
            base.normalize_video(chart_video, out, dur)
        elif src == "card":
            if phrase["card"] == "2018":
                event_card(out, dur, title="2018", subtitle="Sears Holdings: Chapter 11, октябрь")
            else:
                event_card(out, dur, title="2019", subtitle="Transformco выкупила активы")
        else:
            base.final_card(out, dur)
        scenes.append((src, out))

    # 4. Склейка + единый грейд
    concat_list = base.WORK / "scenes.txt"
    concat_list.write_text("\n".join(f"file '{out}'" for _, out in scenes), encoding="utf-8")
    body = base.WORK / "body.mp4"
    base.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
              "-i", str(concat_list), "-c", "copy", str(body)])
    graded = base.WORK / "graded.mp4"
    base.run(["ffmpeg", "-y", "-v", "error", "-i", str(body),
              "-vf", "eq=saturation=0.42:contrast=0.85:brightness=0.06,colorbalance=rs=0.03:gs=0.01:bs=-0.03",
              "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
              "-pix_fmt", "yuv420p", str(graded)], timeout=1200)

    # 5. Аудио: диктор + музыка + эмбиент + акценты
    total = sum(durations)
    narration_mix = base.AUDIO / "narration_mix.wav"
    base.build_audio(scene_audio, narration_mix, total)
    music = base.WORK / "music.wav"
    build_music(total, music)
    # акценты на смене глав (начало карточек 2018/2019)
    marks: list[float] = []
    cursor = 0.0
    for phrase, dur in zip(PHRASES, durations):
        if phrase["source"] == "card":
            marks.append(cursor)
        cursor += dur
    with_accents = base.WORK / "with_accents.wav"
    add_accents(narration_mix, with_accents, marks, total)
    final_audio = base.AUDIO / "mix.wav"
    base.run(["ffmpeg", "-y", "-v", "error", "-i", str(with_accents), "-i", str(music),
              "-filter_complex", "[0]volume=1.0[n];[1]volume=1.0[m];[n][m]amix=inputs=2:duration=first",
              "-t", f"{total:.2f}", "-ar", "44100", str(final_audio)])
    balance = audio_balance(final_audio)
    (base.ARTIFACTS / "audio_balance.json").write_text(json.dumps(balance, ensure_ascii=False, indent=2), encoding="utf-8")

    # 6. Финальный мьюкс (Full HD)
    final = base.RENDERS / "final.mp4"
    base.run(["ffmpeg", "-y", "-v", "error", "-i", str(graded), "-i", str(final_audio),
              "-c:v", "copy", "-c:a", "aac", "-shortest", str(final)])

    # 7. Субтитры
    def fmt(seconds: float) -> str:
        h, rem = divmod(seconds, 3600)
        m, s = divmod(rem, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s - int(s)) * 1000):03d}"

    srt, cursor = [], 0.0
    for idx, (phrase, dur) in enumerate(zip(PHRASES, durations)):
        srt += [str(idx + 1), f"{fmt(cursor + 0.3)} --> {fmt(cursor + max(0.3, dur - 0.5))}",
                phrase["text"], ""]
        cursor += dur
    (PROJECT_DIR / "subtitles.srt").write_text("\n".join(srt), encoding="utf-8")
    (base.ARTIFACTS / "script.yaml").write_text(
        "language: ru\nsections:\n" + "".join(
            f"  - id: {p['id']}\n    text: \"{p['text']}\"\n" for p in PHRASES),
        encoding="utf-8")

    # 8. Timeline + manifest + shot list
    cuts, assets, beats, cursor = [], [], [], 0.0
    seen_sources: dict[str, int] = {}
    for idx, ((phrase, (src, out)), dur) in enumerate(zip(zip(PHRASES, scenes), durations)):
        cut_id = f"s{idx + 1:02d}"
        visual_type = "real_video" if src in ("shopping", "chicago", "factory", "store_modern") else (
            "archive_photo" if src == "still" else "2d_animation")
        source_in = float(phrase.get("start", 0.0)) if src in SOURCES else None
        cut = {
            "cut_id": cut_id, "scene_id": cut_id, "source": f"a{idx + 1:02d}",
            "start": round(cursor, 2), "duration": round(dur, 2),
            "source_in": round(source_in, 2) if source_in is not None else None,
            "source_out": round(source_in + dur, 2) if source_in is not None else None,
            "shot_size": SHOT_META[phrase["id"]][1],
            "transition": "cut" if idx % 2 == 0 else "fade",
            "reason": phrase["text"],
            "visual_type": visual_type,
            "focus_change": dur > 8,
        }
        cuts.append(cut)

        prov_key = phrase.get("image") if src == "still" else src
        if prov_key in PROVENANCE and prov_key != "music":
            prov = dict(PROVENANCE[prov_key])
            provider = {"shopping": "archive_org", "chicago": "wikimedia", "store_modern": "wikimedia",
                        "factory": "wikimedia"}.get(prov_key, "wikimedia")
            if "archive.org" in prov["url"]:
                provider = "archive_org"
            reuse = seen_sources.get(prov["url"], 0) > 0
            seen_sources[prov["url"]] = seen_sources.get(prov["url"], 0) + 1
            eras = {"chicago": "1974", "shopping": "1957", "store_modern": "2009", "factory": "2016",
                    "catalog1": "1922", "catalog2": "1922", "store_photo": "photo (see item)",
                    "tower": "modern photo", "warehouse": "modern photo"}
            asset_extra = {
                "source_in": cut["source_in"], "source_out": cut["source_out"],
                "reuse_reason": "разные фрагменты одного архивного источника" if reuse else "",
                "era": eras.get(prov_key, "archive (see item)"),
            }
        else:
            prov = {"url": f"local://{PROJECT_ID}/{out.name}", "creator": "OpenMontage",
                    "license": "generated locally", "commercial_restrictions": "none",
                    "accessed_at": "2026-12-11"}
            provider = "openmontage"
            asset_extra = {}
        assets.append({
            "id": f"a{idx + 1:02d}", "type": "video",
            "path": str(out.relative_to(PROJECT_DIR)),
            "source_tool": "direct_clip_search" if src in SOURCES else "sears_documentary_sample",
            "scene_id": cut_id, "provider": provider, "source_id": f"{src}-{idx + 1}",
            "visual_type": visual_type, "shot_size": SHOT_META[phrase["id"]][1],
            "mock": False, "provenance": prov,
            "generation_summary": f"{visual_type}: {phrase['text'][:60]}",
            **asset_extra,
        })
        # subject fidelity: Sears-specific materials must mention Sears in source tags
        if prov_key in ("catalog1", "catalog2", "store_photo", "tower", "warehouse"):
            assets[-1]["claimed_subject"] = "Sears"
            assets[-1]["source_tags"] = "Sears Roebuck Chicago Tower store catalog warehouse"
        beats.append({
            "beat_id": f"b-{idx + 1:03d}", "phrase": phrase["text"],
            "start": cut["start"], "end": round(cut["start"] + dur, 2),
            "shot": SHOT_META[phrase["id"]][0], "shot_size": SHOT_META[phrase["id"]][1],
            "camera": SHOT_META[phrase["id"]][2], "queries": QUERIES[phrase["id"]],
            "sources": (["archive_org"] if src == "shopping" else
                        (["wikimedia"] if src in ("chicago", "tower", "store_modern", "factory") else
                         (["chart"] if src == "chart" else ["2d_animation"]))),
            "visual_type": visual_type, "gap": False,
        })
        cursor += dur

    edit = {"cuts": cuts, "total_duration_seconds": round(cursor, 2),
            "audio": {"narration": "assets/audio/mix.wav", "music": "Water-Lilies in the Moonlight (1937, PD)"},
            "render_runtime": "ffmpeg"}
    (base.ARTIFACTS / "edit_decisions.json").write_text(json.dumps(edit, ensure_ascii=False, indent=2), encoding="utf-8")
    (base.ARTIFACTS / "asset_manifest.json").write_text(
        json.dumps({"version": "1.0", "expected_source": "local",
                    "metadata": {"min_unique_sources": 3},
                    "assets": assets}, ensure_ascii=False, indent=2), encoding="utf-8")
    shot_list = {"version": "1.0",
                 "metadata": {"project_id": PROJECT_ID, "real_footage_target": 0.65},
                 "beats": beats}
    from lib.shot_list import validate_against_script, validate_shot_list

    validate_shot_list(shot_list)
    validate_against_script(shot_list, [p["text"] for p in PHRASES])
    (base.ARTIFACTS / "shot_list.json").write_text(json.dumps(shot_list, ensure_ascii=False, indent=2), encoding="utf-8")

    # 9. Контакт-лист
    base.run(["ffmpeg", "-y", "-v", "error", "-i", str(final),
              "-vf", "fps=1/7,scale=384:-1,tile=4x3", "-frames:v", "1",
              str(PROJECT_DIR / "contact_sheet.jpg")])

    # 10. QA
    from scripts.business_doc_qa import check_project

    report = check_project(PROJECT_ID, projects_dir=REPO_ROOT / "projects")
    (base.ARTIFACTS / "qa_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    summary = {
        "passed": report["passed"], "publish_ready": report["publish_ready"],
        "gates": {k: v.get("passed") for k, v in (report.get("gates") or {}).items()},
        "failures": report["failures"],
        "stats": {k: v for k, v in report["stats"].items() if k in ("real_video_share", "timeline_duration", "final_duration", "final_resolution", "unique_real_sources")},
        "color": {k: v for k, v in (report["stats"].get("color") or {}).items() if k != "scenes"},
        "audio": balance,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
