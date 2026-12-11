#!/usr/bin/env python3
"""scripts/sears_documentary_sample.py <project_id>

60–90-секундный пробный фильм о Sears: реальные видео из архивов, архивный
стилл с движением камеры, оригинальная 2D-анимация, график с источником,
озвучка edge-tts, звуковой дизайн, субтитры, timeline, asset_manifest и QA.

Использует общие помощники из scripts/sample_business_doc.py (переопределяя
пути/константы модуля для этого проекта).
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

# Перенастраиваем общие помощники на этот проект.
base.PROJECT_DIR = PROJECT_DIR
base.ARTIFACTS = PROJECT_DIR / "artifacts"
base.AUDIO = PROJECT_DIR / "assets" / "audio"
base.VIDEO = PROJECT_DIR / "assets" / "video"
base.IMAGES = PROJECT_DIR / "assets" / "images"
base.ANIM = PROJECT_DIR / "assets" / "animation"
base.RENDERS = PROJECT_DIR / "renders"
base.WORK = PROJECT_DIR / "work"
base.PAD = 1.2
base.MIN_SCENE = 4.5
base.MIN_SCENE_REAL = 7.0

# --- Источники (все скачаны из свободных архивов) ------------------------
SOURCES = {
    "chicago": PROJECT_DIR / "raw/clips/wikimedia_92911309.webm",          # NARA, PD, 1080p
    "shopping": PROJECT_DIR / "clips/prelinger_shopping1957.mp4",          # Prelinger, PD
    "tower": PROJECT_DIR / "raw3/clips/wikimedia_4652424.jpg",              # CC BY-SA 4.0
}

PROVENANCE = {
    "chicago": {
        "url": "https://commons.wikimedia.org/wiki/File:Chicago_Scenes_(ca._1974).webm",
        "creator": "US National Archives",
        "license": "Public domain",
        "commercial_restrictions": "none",
        "accessed_at": "2026-12-11",
    },
    "shopping": {
        "url": "https://archive.org/details/Shopping1957",
        "creator": "George H. Kelley (Prelinger collection, Internet Archive)",
        "license": "Public domain (creativecommons.org/licenses/publicdomain)",
        "commercial_restrictions": "none",
        "accessed_at": "2026-12-11",
    },
    "tower": {
        "url": "https://commons.wikimedia.org/wiki/File:Chicago_Sears_Tower.jpg",
        "creator": "Daniel Schwen",
        "license": "CC BY-SA 4.0",
        "commercial_restrictions": "attribution required; share-alike",
        "accessed_at": "2026-12-11",
    },
}

# --- Сценарий: фраза -> визуал -------------------------------------------
PHRASES = [
    {"id": "p1", "text": "В двадцатом веке универмаг был сердцем американского города.",
     "source": "shopping", "start": 120.0},
    {"id": "p2", "text": "Здесь покупали всё: одежду, мебель, инструменты.",
     "source": "shopping", "start": 260.0},
    {"id": "p3", "text": "Sears вырос из каталога посылочной торговли до гиганта розницы.",
     "source": "tower"},
    {"id": "p4", "text": "В 1973 году штаб-квартира переехала в Sears Tower, тогда самое высокое здание мира.",
     "source": "chicago", "start": 60.0},
    {"id": "p5", "text": "Бизнес-модель держалась на трёх опорах: магазин, склад, персонал.",
     "source": "model"},
    {"id": "p6", "text": "Выручка Sears упала с 47 миллиардов долларов в 2008 до 17 миллиардов в 2017.",
     "source": "chart"},
    {"id": "p7", "text": "К 2018 году долг компании превысил пять миллиардов долларов.",
     "source": "chicago", "start": 200.0},
    {"id": "p8", "text": "Пятнадцатого октября 2018 года Sears Holdings подал на банкротство.",
     "source": "shopping", "start": 700.0},
    {"id": "p9", "text": "Часть магазинов купила Transformco, связанная с бывшим CEO Эдди Лэмпертом.",
     "source": "chicago", "start": 340.0},
    {"id": "p10", "text": "История Sears - это история целой бизнес-модели.",
     "source": "card"},
]

# Планы/движение камеры для shot list и разнообразия монтажа.
SHOT_META = {
    "p1": ("витрина и залы универмага 1950-х", "wide", "pan-right"),
    "p2": ("покупатели у прилавков", "medium", "handheld"),
    "p3": ("Sears Tower, архивное фото с zoom", "archival", "zoom-in"),
    "p4": ("улицы Чикаго, архивная хроника 1974", "wide", "pan-left"),
    "p5": ("схема: магазин, склад, персонал", "graphic", "static"),
    "p6": ("бар-чарт выручки Sears", "graphic", "static"),
    "p7": ("городской пейзаж Чикаго", "medium", "tilt-up"),
    "p8": ("кадры торговли, архив", "archival", "zoom-out"),
    "p9": ("улицы Чикаго, другой фрагмент", "wide", "cut-on-beat"),
    "p10": ("финальный титр", "graphic", "static"),
}

QUERIES = {
    "p1": ["department store 1950s", "shopping merchandising vintage", "retail store interior"],
    "p2": ["shoppers at counters 1950s", "department store customers", "retail sales vintage"],
    "p3": ["Sears Tower photo", "Willis Tower Chicago", "Sears headquarters building"],
    "p4": ["Chicago street scenes 1974", "Chicago downtown archive", "State Street Chicago"],
    "p5": ["business model fixed costs", "retail store costs", "department store operations"],
    "p6": ["Sears revenue by year", "Sears annual report", "retail revenue decline"],
    "p7": ["Chicago skyline 1974", "Loop Chicago archive", "city business district"],
    "p8": ["retail shopping footage", "department store 1957", "merchandising film"],
    "p9": ["Chicago street 1974", "downtown Chicago people", "city archive"],
    "p10": ["business model history", "retail summary"],
}


def main() -> int:
    for d in (base.ARTIFACTS, base.AUDIO, base.VIDEO, base.IMAGES, base.ANIM, base.RENDERS, base.WORK):
        d.mkdir(parents=True, exist_ok=True)

    # 1. Озвучка + длительности
    scene_audio: list[tuple[Path, float]] = []
    durations: list[float] = []
    for phrase in PHRASES:
        wav = base.tts(phrase)
        dur = base.probe_duration(wav)
        scene_audio.append((wav, dur))
        floor = base.MIN_SCENE_REAL if phrase["source"] in ("shopping", "chicago") else base.MIN_SCENE
        durations.append(max(dur + base.PAD, floor))

    # 2. 2D-анимация (схема + график) и стилл
    model_video = base.render_model_animation(durations[4])
    chart_video = base.render_chart(durations[5])
    durations[4] = base.probe_duration(model_video)
    durations[5] = base.probe_duration(chart_video)

    still_src = SOURCES["tower"]
    scenes: list[tuple[str, Path]] = []
    for idx, (phrase, dur) in enumerate(zip(PHRASES, durations)):
        src = phrase["source"]
        out = base.VIDEO / f"scene_{idx + 1:02d}.mp4"
        if src in ("shopping", "chicago"):
            base.normalize_video(SOURCES[src], out, dur, start=float(phrase.get("start", 0.0)))
        elif src == "tower":
            base.ken_burns_scene(still_src, out, dur)
        elif src == "model":
            base.normalize_video(model_video, out, min(dur, base.probe_duration(model_video)))
        elif src == "chart":
            base.normalize_video(chart_video, out, min(dur, base.probe_duration(chart_video)))
        else:
            base.final_card(out, dur)
        scenes.append((src, out))

    # 3. Конкатенация
    concat_list = base.WORK / "scenes.txt"
    concat_list.write_text("\n".join(f"file '{out}'" for _, out in scenes), encoding="utf-8")
    body = base.WORK / "body.mp4"
    base.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
              "-i", str(concat_list), "-c", "copy", str(body)])

    # 3b. Единый грейд для смешанных эпох (ч/б архив + цвет + цифровые карточки).
    graded = base.WORK / "graded.mp4"
    base.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(body),
        "-vf", "eq=saturation=0.55:contrast=0.85:brightness=0.06,"
               "colorbalance=rs=0.03:gs=0.01:bs=-0.03",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(graded),
    ])

    # 4. Аудио (озвучка + эмбиент)
    final_audio = base.AUDIO / "mix.wav"
    base.build_audio(scene_audio, final_audio, sum(durations))

    # 5. Финальный мьюкс
    final = base.RENDERS / "final.mp4"
    base.run(["ffmpeg", "-y", "-v", "error", "-i", str(graded), "-i", str(final_audio),
              "-c:v", "copy", "-c:a", "aac", "-shortest", str(final)])

    # 6. Субтитры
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

    # 7. Manifest + timeline + shot list (полные фразы, без обрезания)
    cuts, assets, beats, cursor = [], [], [], 0.0
    for idx, ((phrase, (src, out)), dur) in enumerate(zip(zip(PHRASES, scenes), durations)):
        cut_id = f"s{idx + 1:02d}"
        visual_type = "real_video" if src in ("shopping", "chicago") else (
            "2d_animation" if src == "model" else ("chart" if src == "chart" else "archive_photo"))
        if src == "card":
            visual_type = "2d_animation"
        cut = {
            "cut_id": cut_id, "scene_id": cut_id, "source": f"a{idx + 1:02d}",
            "start": round(cursor, 2), "duration": round(dur, 2),
            "source_in": round(float(phrase.get("start", 0.0)), 2) if src in ("shopping", "chicago") else None,
            "source_out": round(float(phrase.get("start", 0.0)) + dur, 2) if src in ("shopping", "chicago") else None,
            "shot_size": SHOT_META[phrase["id"]][1],
            "transition": "cut" if idx % 2 == 0 else "fade",
            "reason": phrase["text"],  # полная фраза, не обрезанная
            "visual_type": visual_type,
            "focus_change": dur > 8,
        }
        cuts.append(cut)

        if src in PROVENANCE:
            prov = dict(PROVENANCE[src])
            provider = {"shopping": "archive_org", "chicago": "wikimedia", "tower": "wikimedia"}[src]
            asset_extra = {
                "source_in": cut["source_in"],
                "source_out": cut["source_out"],
                "reuse_reason": (
                    "разные фрагменты одного архивного источника"
                    if any(a["provenance"]["url"] == prov["url"] for a in assets) else ""
                ),
                "era": ("1970s" if src == "chicago" else
                        ("1950s" if src == "shopping" else "modern photo (year unknown)")),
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
            "source_tool": "direct_clip_search" if src in ("shopping", "chicago") else "sears_documentary_sample",
            "scene_id": cut_id, "provider": provider, "source_id": f"{src}-{idx + 1}",
            "visual_type": visual_type, "shot_size": SHOT_META[phrase["id"]][1],
            "claimed_subject": "Sears Tower" if src == "tower" else "",
            "source_tags": "Sears Tower Willis Tower Chicago" if src == "tower" else "",
            "mock": False, "provenance": prov,
            "generation_summary": f"{visual_type}: {phrase['text'][:60]}",
            **asset_extra,
        })
        beats.append({
            "beat_id": f"b-{idx + 1:03d}", "phrase": phrase["text"],
            "start": cut["start"], "end": round(cut["start"] + dur, 2),
            "shot": SHOT_META[phrase["id"]][0], "shot_size": SHOT_META[phrase["id"]][1],
            "camera": SHOT_META[phrase["id"]][2], "queries": QUERIES[phrase["id"]],
            "sources": (["archive_org"] if src == "shopping" else
                        (["wikimedia"] if src in ("chicago", "tower") else
                         (["chart"] if src == "chart" else ["2d_animation"]))),
            "visual_type": visual_type, "gap": False,
        })
        cursor += dur

    edit = {"cuts": cuts, "total_duration_seconds": round(cursor, 2),
            "audio": {"narration": "assets/audio/mix.wav", "music": None}, "render_runtime": "ffmpeg"}
    (base.ARTIFACTS / "edit_decisions.json").write_text(json.dumps(edit, ensure_ascii=False, indent=2), encoding="utf-8")
    (base.ARTIFACTS / "asset_manifest.json").write_text(
        json.dumps({"version": "1.0", "expected_source": "local", "assets": assets}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    shot_list = {"version": "1.0",
                 "metadata": {"project_id": PROJECT_ID, "real_footage_target": 0.65},
                 "beats": beats}
    from lib.shot_list import validate_shot_list

    validate_shot_list(shot_list)
    (base.ARTIFACTS / "shot_list.json").write_text(json.dumps(shot_list, ensure_ascii=False, indent=2), encoding="utf-8")

    # 8. Контакт-лист
    base.run(["ffmpeg", "-y", "-v", "error", "-i", str(final),
              "-vf", "fps=1/5,scale=320:-1,tile=4x2", "-frames:v", "1",
              str(PROJECT_DIR / "contact_sheet.jpg")])

    # 9. QA
    from scripts.business_doc_qa import check_project

    report = check_project(PROJECT_ID, projects_dir=REPO_ROOT / "projects")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
