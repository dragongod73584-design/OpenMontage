# Compose Director — business-documentary

## Goal

Собрать финальный рендер и прогнать QA: `ffprobe` + `scripts/business_doc_qa.py`.

## Steps

1. Проверить входы: `edit_decisions`, `asset_manifest`, `brief`.
2. Выбрать `render_runtime` (`remotion | hyperframes | ffmpeg`) и зафиксировать его; тихая смена запрещена.
3. Вызвать `video_compose` (обязателен) и при необходимости `audio_mixer`, `color_grade`, `video_trimmer`, `video_stitch`, `subtitle_gen`.
4. Проверить выход `ffprobe`: есть видео- и аудиопоток, длительность > 0, разрешение.
5. Запустить `scripts/business_doc_qa.py <project_id>`: доля реального видео, статичные отрезки, повторы, соответствие сцене, битые файлы, звук, лицензии.
6. Записать `render_report` с путём, параметрами кодирования и результатами проверок.
7. Гейт `publish` остаётся `awaiting_human` — не публиковать.

## Quality bar

- Все проверки QA пройдены или явно перечислены как gaps.
- Никаких секретов в render_report.
- Не публиковать без явного approvals.
