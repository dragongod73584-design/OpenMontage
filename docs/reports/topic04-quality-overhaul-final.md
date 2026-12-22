# corporate-falls-topic-04 — quality overhaul final report (v5)

Дата: 2026-12-22
Ветка: `track/topic04-quality-overhaul`
Проект: `corporate-falls-topic-04`
Рендер: `projects/corporate-falls-topic-04/renders/final.mp4`

## КОРОТКО

- Новых уникальных материалов, доступных для сборки, не найдено: Internet Archive — все запросы 429 Too Many Requests; NARA moving-image (видео) — Restricted; LoC — tile.loc.gov 403; Commons — прямые загрузки файлов (upload.wikimedia.org) 403. Поиск Commons по `linotype`/`rotary press` нашёл кандидатов с лицензией Public domain, но они не включены (см. `docs/research/footage-shortlist-topic-04.md`, раздел 9).
- В сборку включены **24 уникальных NARA public-domain фото** (N01–N18, N22–N23, N27–N30) + 31 footage-клипов из этих фото (12 archival singles, 10 split-screen comparisons, 9 kinetic accents) + 6 diagram-карточек + title/end (локально сгенерированы, не архив).
- Финальная длительность: **198.0 с** (цель 190–200 с; не короче — выполнено).
- Доля реального футажа: **79.8%** (158.0/198.0 с; цель ≈79%, минимум 65% — оба выполнены).
- `visual_diversity_check`: **PASS** (4 типа подачи; максимальная доля одного типа 36.4% ≤ 40%; kinetic-тип 23.2% ≤ 25%).
- Язык: `en`; TTS: Kokoro (`af_bella`); субтитры: нет (0 subtitle streams).
- `publish_status`: `awaiting_human` (сухой прогон, загрузка не выполнялась).
- Статус push: **не выполнен** — push не удался (нет учётных данных: git credential helper не настроен, gh недоступен, анонимный push запрещён GitHub).

## Материалы (исходники и лицензии)

| Источник | Материал | Лицензия | Примечание |
|---|---|---|---|
| NARA (Catalog API, naId) | 24 фото: N01–N18, N22–N23, N27–N30 | Public domain (U.S. Government work, `useRestriction: Unrestricted`) | Источники: `https://catalog.archives.gov/id/<naId>` |
| NARA (существующие фото) | 31 footage-клипов, образованных из тех же 24 фото (архивные single, split-screen comparisons, kinetic accents; 7 источников с кроп/зумом) | Public domain | Реальные видео-материалы; производные обработки кадров |
| Локально сгенерировано | 6 diagram-карточек, title card, end card | — (AI-генерация не использовалась; текстовые/анимационные карточки редакторского рендера) | Не архив |

Полный перечень материалов и повторных проверок источников: `docs/research/footage-shortlist-topic-04.md` (разделы 1–6 и 9).

## Сцена-план и целевые показатели

- Сцен: **39**; длительность: **198.0 s** (цель 190–200 s).
- Футаж: **158.0 s** из 198.0 s = **79.8%** (`footage_share_target: 0.79`, минимум 65%).
- Типы подачи (`metadata.visual_types`): `archival_photo` 36.4%, `comparison` 25.2%, `kinetic_type` 23.2%, `diagram` 15.2% (все ≤ 40%; kinetic ≤ 25%).
- Переходы: цикл `fade, cut, dissolve, wipe, slide-left` (длиннее 2 одинаковых подряд: максимум 1).
- Исключения от правила G8 (2.5–6.0 s): `s01` (2.0 s, title) и `s39` (8.0 s, end).

## ffprobe -show_format (итоговый файл)

```
[FORMAT]
filename=projects/corporate-falls-topic-04/renders/final.mp4
nb_streams=2
nb_programs=0
format_name=mov,mp4,m4a,3gp,3g2,mj2
format_long_name=QuickTime / MOV
start_time=0.000000
duration=198.000000
size=59375215
bit_rate=2398998
probe_score=100
TAG:major_brand=isom
TAG:minor_version=512
TAG:compatible_brands=isomiso2avc1mp41
TAG:encoder=Lavf58.76.100
[/FORMAT]
```

## visual_diversity_check (scene_plan)

```
Visual diversity: PASS
  хронометраж: 198.0 с (порог 90 с)
  типов: 4 (нужно >= 4)
    диаграмма/график: 30.0 с (15.2%)
    кинетическая типографика: 46.0 с (23.2%)
    сравнительная раскладка (было/стало): 50.0 с (25.2%)
    ARCHIVAL — фото (кенбернс): 72.0 с (36.4%)
```

## Язык, TTS, субтитры

- `metadata.language: en`, `tts_provider: kokoro`, voice `af_bella`.
- Субтитры: `edit_decisions.subtitles.enabled: false`, `burned: false`; в файле 2 потока (video h264 1920x1080 30 fps + audio aac 48000 Hz stereo), subtitle streams: 0.

## publish

`publish_status: awaiting_human` — публикация не выполнялась (dry-run).
