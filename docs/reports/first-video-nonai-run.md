# Первый полный выпуск без ИИ-генерации — corporate-falls-topic-04

**Дата:** 2026-12-19. **Ветка:** `track/first-video-nonai`.
**Статус:** видео собрано, QA-гейты пройдены, публикация НЕ выполнялась (`awaiting_human`, dry-run).

## 1. Мерж веток в main

- `main` до мержей: `0ad0c54f0b216b60fd89bfb1b192f5d1522124af`.
- Последовательно смержены через `--no-ff` с push после каждой:
  1. `track/ffmpeg-env-fix` → `40eb6c5`
  2. `track/architecture-research` → `ecd174c`
  3. `track/doc-2d-playbook` → `edf7c5b`
  4. `track/gpu-alternatives` → `193c33b`
  5. `track/decisions-needed` → `a513591`
- Конфликтов не было. После мержей `make test-contracts` выявил 3 битые ссылки в объединённых docs (ссылка на `BLOCKERS.md` была оформлена как docs/BLOCKERS.md, а ссылка на файлы пакетов — с многоточием в имени); ссылки исправлены на существующие пути (`BLOCKERS.md`, каталог `docs/research/packaging/`).
- **Итоговый SHA main после мержей и фикса ссылок:** `757449f5214815d997b830bd7afde2426b06c4af`.
- **`make test-contracts`:** `1729 passed, 9 skipped` (exit 0). Примечание: для прогона сняты `KAGGLE_KEY`/`KAGGLE_USERNAME`, иначе тест `test_image_selector_no_provider` выбирал `kaggle_image` (Kaggle в этом прогоне не вызывается).

## 2. Временные дефолты (ВРЕМЕННЫЕ, обратимые, не финальные решения владельца)

Подробно: [`docs/reports/first-video-nonai-defaults.md`](first-video-nonai-defaults.md) и `projects/corporate-falls-topic-04/artifacts/decision_log.json` (d-001…d-011).

- Тема: `corporate-falls-topic-04` (печатная пресса США). Компании/темы 01/02/03/05 не трогались.
- Рендер: HyperFrames (`render_runtime: hyperframes`, `composition_mode: atelier`), Remotion недоступен (нет `node_modules`), FFmpeg — для Ken Burns/аудио/субтитров.
- TTS: `edge-tts` `ru-RU-SvetlanaNeural` (женский деловой ru-голос), rate +8%. Риск коммерческих условий edge-tts зафиксирован в playbook; финальный голос — за владельцем.
- Визуал: БЕЗ ИИ-генерации — HyperFrames HTML/CSS/SVG/GSAP, FFmpeg Ken Burns на 7 архивных кадрах Wikimedia Commons, allowlist SVG Lucide (ISC, notice сохранён), оригинальный FFmpeg-drone, edge-tts.
- Запрещённые действия: Kaggle, FLUX, LTX, ComfyUI, платные API — не вызывались. Реальная публикация — не выполнялась.

## 3. Пересборка с нуля (проект `projects/corporate-falls-topic-04`)

Старый пилот сохранён локально в `projects/corporate-falls-topic-04-pilot-2026-12-09`; проект инициализирован заново 2026-12-19.

| Этап | Артефакт | Результат |
|---|---|---|
| research | `artifacts/research_brief.json` | 8 источников (CRS R47018, Pew, US Census), 15 data points, 3 угла |
| proposal | `artifacts/proposal_packet.json`, `artifacts/decision_log.json`, `art-direction.md` | 3 концепции, выбран c1; `hook_15s` + `central_question` + 9 editorial thesis полей — гейты пройдены; pre-auth нетерминальных этапов целью сессии, publish — ручной |
| script | `artifacts/script.json`, `artifacts/evidence_ledger.json` | 11 секций, 198.72 с; 15 claims, у всех финансовых/причинных есть источник; спорные помечены `disputed` (оценки редакционной занятости, причины, тезис «газеты умерли»); `script_approval_blocked.allowed=true` |
| scene_plan | `artifacts/scene_plan.json` | 40 сцен, 5 типов подачи (diagram 24.6%, kinetic_type 22.5%, comparison 19.7%, archival 17.8%, abstract_2d 15.3%); все сцены ≤6 c; переходы без повторов >2 |
| assets | `artifacts/asset_manifest.json`, `artifacts/rights_registry.json`, `assets/**` | 7 архивных KB-клипов (Wikimedia Commons; safety sidecars `manual_frame_review`, флаги people/logos/watermark=false; dedup SHA-256+dHash — 0 дублей); 11 озвучек edge-tts; SRT; drone; Lucide ISC notice |
| edit | `artifacts/edit_decisions.json` | 40 cuts, render_runtime=hyperframes, atelier; дублирование/аудио/субтитры настроены |
| compose | `renders/final.mp4`, `artifacts/render_report.json`, `artifacts/final_review.json` | HyperFrames `render_existing --quality high --strict` (check ok=true, 0 errors) + FFmpeg-пост (аудио-микс с ducking, loudnorm, прожиг субтитров) |
| QA | `artifacts/qa_report.json`, `artifacts/visual_diversity_report.json`, `artifacts/ffprobe_final.json` | см. ниже |
| publish | `artifacts/publish_log.json`, `publish/metadata.json`, `checkpoint_publish.json` | `awaiting_human`, `dry_run`, `upload_executed=false` |

## 4. Метрики результата

- Путь: `projects/corporate-falls-topic-04/renders/final.mp4` (в `/workspaces/OpenMontage/projects/corporate-falls-topic-04/renders/final.mp4` — symlink на тот же проект).
- Длительность: 198.72 с.
- ffprobe: `mp4 (mov,mp4,m4a,3gp,3g2,mj2)`, `198.720000 s`, `1920x1080`, `30/1 fps`, `h264` video + `aac` audio `48000 Hz` stereo, размер `28 827 788` байт (`~28.8 МБ`), битрейт `~1.16 Мбит/с`. blackdetect: 0 сегментов; volumedetect: mean −19.6 dB, max −2.3 dB (без клиппинга)..
- `scripts/qa_check.py corporate-falls-topic-04`: `passed=true`, `failed=0`, `failures=[]` (ffprobe, аудио/видео потоки, blackdetect 0, происхождение ассетов, visual diversity — все проверки пройдены)..
- `scripts/visual_diversity_check.py corporate-falls-topic-04`: `passed=true`, `unique_types=5`; доли: diagram 24.63%, kinetic_type 22.52%, comparison 19.73%, archival 17.85%, abstract_2d 15.27%; `failures=[]`..
- Гиперфреймс check: lint 0 errors (42 предупреждения: монолитная композиция 40 сцен), runtime/layout/motion/contrast/craft/audio — ok; validate — ok.

## 4a. Диагностика прерывания и продолжение (второй заход)

- Первый полный рендер HyperFrames (`elapsed 846.1 s`, exit 0) был технически успешен, но первая финальная сборка не прошла QA: после исправления размера субтитров (ASS 1920×1080 вместо libass-дефолта 384×288) `qa_check.py` обнаружил 4 коротких «чёрных» сегмента на старте сцен (`65.6–66.37`, `70.9–71.57`, `118.73–119.47`, `128.03–128.53 c`) — тёмно-синий фон `#0B1020` оказывался ниже порога `blackdetect pix_th=0.10`, пока элементы сцены ещё не появились (старый пилот по той же причине уже светлил фон).
- Причина установлена по логу blackdetect и исходному HTML; сценарий, TTS, тайминги, сценарий 40 сцен и архивные ассеты не переделывались. В `index.html` и `edit_decisions.json` фон заменён на `#18233A` (как в одобренном пилоте), после чего перезапущен только рендер HyperFrames (`success=True, elapsed 834.1 s, exit 0`). Первый рендер не удалялся до успешного завершения второго.
- После завершения второго рендера выполнены только оставшиеся шаги: FFmpeg-микс (нарация по таймингам + оригинальный drone с sidechain ducking + loudnorm I=-16), ASS-субтитры 1920×1080 (65 cues, DejaVu Sans 32 px, MarginV=74) и финальные QA-скрипты. Итог: `blackdetect=0`, `qa_check` passed, `visual_diversity_check` passed, `final_review.status=pass`, publish-чекпоинт `awaiting_human`.
- Проверенные кадры с прожигом субтитров: `artifacts/review_frames/` (11 кадров); вручную просмотрен контакт-лист — текст читаем, перекрытий и гигантских субтитров нет.

## 5. Честные оговорки

- Голос `edge-tts` и тема `corporate-falls-topic-04` — **временные дефолты одного прогона**; выбор голоса и темы для следующих видео остаётся за владельцем.
- Публикация **не выполнена**: publish-гейт `awaiting_human`, dry-run; для реальной загрузки нужно явное одобрение владельца.
- Человеческое прослушивание финального микса в сессии не выполнялось (уровни/длительность/отсутствие клиппинга проверены технически) — рекомендуется прослушать перед публикацией.
- Лицензии архивных кадров: Wikimedia Commons, public domain / CC BY 4.0 / CC BY 2.0 / No restrictions; полные атрибуции в `artifacts/rights_registry.json` и `publish/metadata.json`.
- Remotion не использовался (недоступен в окружении); тихой подмены runtime нет — зафиксирован HyperFrames.
