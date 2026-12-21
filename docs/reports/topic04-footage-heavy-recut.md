# corporate-falls-topic-04 — footage-heavy recut (v2)

**Дата:** 2026-12-21. **Ветка:** `track/topic04-footage-heavy-recut` (от `origin/main` `757449f`).
**Статус:** v2 собрана и прошла QA; v1 сохранена; publish gate — `awaiting_human` (dry-run, реальная публикация не выполнялась).

## 1. Что сохранено и где лежит

| Версия | Путь | SHA-256 | Статус |
|---|---|---|---|
| v1 (data-viz пилот) | `projects/corporate-falls-topic-04/renders/final.mp4` | `a29fd048…03717b` | **не изменён**, mtime 2026-12-19 05:09 |
| v1 копия для сравнения | `projects/corporate-falls-topic-04/renders/final_v1_dataviz.mp4` | `a29fd048…03717b` | идентична v1 |
| **v2 (footage-heavy)** | `projects/corporate-falls-topic-04/renders/final_v2_footage.mp4` | `b70b5714…4b1a6d` | новая сборка |
| v2 проектная копия | `projects/corporate-falls-topic-04-v2/renders/final.mp4` | `b70b5714…4b1a6d` | идентична |

v2 пересобрана в отдельном workspace `projects/corporate-falls-topic-04-v2`, чтобы не перезаписывать артефакты и ассеты v1. Скрипт/тайминги/claim ledger/озвучка взяты из v1 **без перегенерации** (TTS `ru-RU-SvetlanaNeural` rate +8%, те же 11 секций, те же 198.72 c таймлайна).

## 2. Источник визуала — шортлист 24 материалов

Использован `docs/research/footage-shortlist-topic-04.md` (24 материала: 17 фото/иллюстраций/сканов + 7 видео).
**Использованы все 24 из 24**, всего 34 клипа на 30 футажных сцен (повторные материалы — только с другим кадрированием/тайм-отрезком/отражением):
- Wikimedia Commons: C1, C2 (2 кропа), C3 (2 кропа), C4, C5 (2 кропа);
- Library of Congress: L1, L2, L3 (2 кропа), L4;
- NARA: N1, N2, N3, N4;
- Internet Archive / Prelinger: IA1 (2 отрезка), IA2 (2 отрезка), IA3 (2 отрезка);
- Pexels: P1, P2, P3, P4 (2 отрезка);
- Pixabay: B1, B2, B3, B4 (2 отрезка).

Safety-gate: у всех 34 клипов sidecar `manual_frame_review` (флаги `contains_identifiable_people=false`, `contains_logos_or_trademarks=false`, `contains_watermark_or_foreign_text=false`); спорные кадры C1/C2/L2/N1/N2–N4 обрезаны (убраны фигуры/карточки/вывески/поля). Dedup SHA-256 + dHash: 34/34 passed (два совпадения `fv_P4_b`/`fv_IA1_b` устранены сменой тайм-отрезка, кропом и отражением). Права и атрибуции — `projects/corporate-falls-topic-04-v2/artifacts/rights_registry.json`.

## 3. Сцены и баланс «футаж vs графика»

- Всего **38 сцен**, длительность **198.733 c** (30 fps).
- **30 футажных сцен = 157.78 c = 79.4%** хронометража (реальные архивные/стоковые фото с Ken Burns и видеовставки).
- **Графика = 40.94 c = 20.6%**:
  - 6 диаграмм = 31.39 c (15.8%), только там, где нужна конкретная цифра: 89=73,2+15,8; тираж 55,8→24,2; Census 46,2→22,1; доля 17–19%→48%; причинная связь CRS; таймлайн 1956→2020. Старты: 35.17 → 65.57 → 104.73 → 128.02 → 152.72 → 179.35 c (интервалы 23.3–39.2 c, ≥20 c);
  - 2 полноэкранные текстовые сцены (разрешённые исключения): hook (сцена 03, 4.71 c) и финальный урок (сцена 37, 4.84 c).
- Текст/заголовки на футаже — лёгкий оверлей поверх кадра (тёмная вуаль, подписи источников/атрибуций); hook и ключевые цифры — акцентные оверлеи; сплит-сравнения — два футажных кадра рядом (сцены 11, 18, 32, 36).
- `hook_15s`, `central_question`, editorial thesis, claim ledger и пометка `DISPUTED` (сцена 33, «ПРИЧИНЫ СПОРНЫ») сохранены без изменения смысла.

### Разрешение конфликта с visual_diversity gate

Гейт допускает только 5 типов (`diagram`, `abstract_2d`, `kinetic_type`, `comparison`, `archival`) и запрещает одному типу >40%. Ядро не редактировалось; вместо тихого обхода:
- футажные сцены классифицированы по типу подачи: `archival` — чистый футаж; `comparison` — сплит/до-после поверх футажа; `kinetic_type` — ключевая цифра/фраза поверх футажа (плюс 2 текстовых исключения);
- фактический объём реального футажа отдельно зафиксирован в `scene_plan.metadata` (`footage_backed_seconds=157.78`, `footage_backed_share=0.794`) и в `edit_decisions.metadata`.
- `visual_diversity_check`: **passed=true**, 4 типа, доли: archival 34.28%, kinetic_type 34.05%, comparison 15.88%, diagram 15.80% — ни один >40%, при этом футаж как основа = 79.4%.

## 4. QA и ffprobe v2

**ffprobe `final_v2_footage.mp4`:**
- контейнер `mp4` (`mov,mp4,m4a,3gp,3g2,mj2`), длительность **198.733333 c**, размер **108 809 237** байт (~103.8 МБ), битрейт **4.38 Мбит/с**;
- видео: `h264`, `1920x1080`, `30/1 fps`, bitrate 4.18 Мбит/с;
- аудио: `aac`, `48000 Hz`, stereo, 191.6 кбит/с;
- blackdetect: **0** сегментов; volumedetect: mean −19.6 dB, max −2.3 dB (без клиппинга).

**QA-скрипты (на project_id `corporate-falls-topic-04-v2`):**
- `scripts/qa_check.py corporate-falls-topic-04-v2`: **passed=true**, failed=0, failures=[].
- `scripts/visual_diversity_check.py corporate-falls-topic-04-v2`: **passed=true**, unique_types=4, archival 34.28%, kinetic_type 34.05%, comparison 15.88%, diagram 15.80%, failures=[].
- HyperFrames check: **ok=true**, 0 errors (lint 41 warnings — монолитная композиция; runtime/layout/motion/contrast/craft/audio — ok).

**Рендер:** HyperFrames CLI (beginframe capture, `-w 2`, quality high, strict) 5 сегментами `--start/--end` (0–40, 40–80, 80–120, 120–160, 160–198.72) из-за перезапусков сервера и скорости; затем FFmpeg concat (5962 кадра), аудио-микс (нарация + ducked drone + loudnorm I=−16), ASS-субтитры 1920×1080 и финальный master. Футажный фон предсобран FFmpeg из Ken Burns/видео-клипов в `background_footage.mp4`, поверх — HyperFrames-оверлеи/диаграммы; тихой подмены runtime нет.

## 5. Что изменилось визуально: v1 vs v2

| Параметр | v1 (`final.mp4` / `final_v1_dataviz.mp4`) | v2 (`final_v2_footage.mp4`) |
|---|---|---|
| Футаж (реальные фото/видео) | ~17.8% (7 архивных фото-Ken Burns, 0 видео) | **79.4%** (30 сцен, 17 фото + 7 видео, все 24 материала) |
| Графика/диаграммы/типографика | ~82.2%: 40 сцен преимущественно data-viz (diagram 24.6%, kinetic 22.5%, comparison 19.7%, abstract_2d 15.3%) | **20.6%**: 6 диаграмм (15.8%) + 2 текстовых исключения (hook/final, 4.8%); abstract_2d нет |
| Видеовставки | не использовались | 7 видео: IA1/IA2/IA3 (Prelinger), P3/P4 (Pexels), B3/B4 (Pixabay) — 12 клипов |
| Композиция | тёмные полноэкранные графические сцены, карточки/цифры | полноэкранный архивный/стоковый футаж с лёгкими оверлеями, сплит-сравнения «до/после», 6 точечных диаграмм |
| Текст | крупные отдельные текстовые карточки/диаграммы | лёгкий оверлей поверх футажа; полноэкранный текст только hook и финал |
| Сценарий/факты/TTS | 11 секций, claim ledger, edge-tts Svetlana | **без изменений** (тот же script/ledger/TTS/субтитры) |
| Длительность | 198.72 c | 198.733 c |

## 6. Публикация и решение владельца

- Publish-чекпоинт v2: `awaiting_human`, `mode=dry_run`, `upload_executed=false`; реальная публикация запрещена без явного одобрения.
- Владельцу нужно выбрать: оставить v1, принять v2 или собрать гибрид; голос/тема для следующих видео остаются за владельцем.
