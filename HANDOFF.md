# HANDOFF.md — business-documentary pipeline

## Ветка и worktree

- Ветка: `feature/business-documentary-footage-first`
- Worktree: `../OpenMontage-business-documentary` (отдельно от основной рабочей папки)
- База: `origin/main` `1342d4a` (зафиксирован в начале работы)
- Запушено: `git push -u origin feature/business-documentary-footage-first`
- Обратное слияние в main **не выполнялось** (по правилам задачи).

## Архитектура

Отдельный pipeline `business-documentary` для 20–40-минутных бизнес-документальных
фильмов; существующие конвейеры не переписывались.

```
pipeline_defs/business-documentary.yaml      манифест (8 стадий)
skills/pipelines/business-documentary/*      director skills (idea → publish)
schemas/artifacts/shot_list.schema.json      схема shot list
lib/shot_list.py                            валидация, покрытие, доля real_video
lib/source_provenance.py                    provenance (url/creator/license/restrictions/date)
scripts/business_doc_qa.py                  QA документалистики
scripts/sample_business_doc.py              сборка sample 45–60 с
tests/contracts/test_shot_list.py           тесты shot list
tests/contracts/test_source_provenance.py   тесты provenance
tests/contracts/test_business_doc_qa.py     тесты QA
samples/business-doc-sample/                артефакты пилота (контакт-лист, таймлайн, SRT)
```

Стадии пайплайна: `idea → script → shot_list → scene_plan → assets → edit → compose → publish`
(гейты: все ручные, кроме compose; publish всегда ручной).

### Ключевые принципы
- Реальные движущиеся кадры — основа (цель 60–70% хронометража).
- Происхождение каждого ассета явное: `mock` / `stock` / `kaggle` / `local`.
- Пробел в кадрах фиксируется (`gap: true`), а не подменяется молча графикой.
- Никаких узнаваемых лиц крупным планом и чужих логотипов; бренд называется текстом.
- Никакой AI-реконструкции под исторический материал.
- 2D-анимация объясняет бизнес-модель/деньги, а не декорирует.

## Изменения (коммиты)

1. `business-doc: pipeline manifest + director skills (footage-first)`
2. `business-doc: shot_list schema+lib, source_provenance`
3. `business-doc: business_doc_qa.py + contract tests (42 новых)` *(фактически 27 в этом коммите + позже)*
4. `business-doc: sample_business_doc.py + 54s пилот (контакт-лист, таймлайн, SRT, manifest)`

## Тесты и проверки

Команда (из worktree):

```
/workspaces/OpenMontage/.venv/bin/python -m pytest tests/contracts/ -q
```

Результат на момент передачи: **1692 passed, 9 skipped** (полный контрактный набор
репозитория, включая новые тесты shot_list / source_provenance / business_doc_qa).

Sample (54 с):

```
ffprobe: h264 1280x720 + aac, duration=54.292
business_doc_qa: passed=true
  - доля реального видео: 62% (ориентир 60–70%)
  - статичных отрезков > 8 c: нет
  - повторов ассетов: нет
  - битых файлов/лицензий: нет
```

Проверено живьём: реальные клипы из archive.org и Wikimedia Commons, edge-tts
озвучка (ru), локальные 2D-сцены (Pillow), монтаж FFmpeg, SRT, контакт-лист.
CLIP/vision-проверка кандидатов выполнена: CPU-версия torch+transformers
установлена локально в `projects/business-doc-sample/.pydeps` (вне git),
`lib/clip_embedder` прогнан по 16 скачанным кандидатам
(топ: department-store 0.294 к слоту «store», конвейер 0.281 к «factory»).
Kaggle-генерация ключом не проверялась (Kaggle CLI требует `KAGGLE_API_TOKEN`).

Дополнительные артефакты пилота (`samples/business-doc-sample/artifacts/`):
- `shot_list.json` — 8 битов: кадр, план/движение камеры, 2–3 запроса и источники на каждый бит; валидирован `lib/shot_list.py` (61.7% real_video).
- `color_consistency.json` — яркость по сценам: luma std 30.5 (вердикт ok).
- `editorial_review.md` — редакционная проверка (состав, замечания, вердикт `awaiting_human`).

## Ограничения окружения

- CLIP retrieval (`clip_search`) в основном venv недоступен, но CPU-torch
  установлен локально: `PYTHONPATH=projects/business-doc-sample/.pydeps`.
  Для tool-пути `clip_search` нужен полноценный venv, для проверки кандидатов
  достаточно `lib/clip_embedder`.
- Бесплатные источники без ключей: archive_org, loc, wikimedia, nasa, openverse, coverr.
  С ключом: pexels, pixabay, unsplash, nara и др.
- edge-tts нестабилен: голос `ru-RU-DmitryNeural` периодически отказывает,
  `ru-RU-SvetlanaNeural` работает (в sample используется Svetlana).

## Следующий шаг

1. Утвердить sample: контакт-лист `samples/business-doc-sample/contact_sheet.jpg`,
   таймлайн `samples/business-doc-sample/artifacts/edit_decisions.json`,
   редакционное ревью `samples/business-doc-sample/artifacts/editorial_review.md`.
2. Для tool-пути CLIP (`clip_search`) установить torch+transformers в основной venv (или согласовать).
3. Прогнать полный 20–40-минутный эпизод через `/goal`-manifest с утверждёнными кадрами.
4. По решению человека: слить ветку в main (`git merge --no-ff`) вручную.

## Раунд 2 (2026-12-11): исправления по ревью + пробный фильм о Sears

### Что исправлено (новые модули и правки)
| Проблема | Исправление |
|----------|-------------|
| CLIP как «вероятность», один запрос | `lib/clip_ranker.py`: similarity = косинус, НЕ вероятность; несколько содержательных запросов на кадр; vision-проверка точной фразы против фраз-обманок; относительное решение без абсолютного порога; сохраняются оценки и причины принятия/отклонения |
| Дубли обходились разными asset ID | `lib/asset_dedup.py`: совпадение source URL, provider ID, SHA256, perceptual hash (dHash); повторное использование источника только с разными source_in/out и `reuse_reason` |
| Archive.org считался Public Domain | `lib/license_policy.py`: неизвестные права БЛОКИРУЮТ публикацию; строка «verify per item» = unknown; атрибуция сохраняется |
| Качество кадров | `lib/frame_quality.py`: минимум для 1080p (апскейл ≤1.5x), длительность, кадрирование, размытие (variance of Laplacian), контакт-листы 3–5 кадров, эпоха, предметная достоверность |
| Обрезание фраз в shot list | `lib/shot_list.validate_against_script`: точное соответствие секции/полному предложению, обрезанные префиксы запрещены |
| Монтаж | `scripts/business_doc_qa.py`: проверяются source_in/source_out, реальное движение кадров, разнообразие планов, цвет по 3 метрикам (luma, saturation, hue-гистограмма) |
| Тесты | `tests/contracts/test_asset_dedup.py`, `test_license_policy.py`, `test_frame_quality.py`, `test_clip_ranker.py`, расширенные `test_shot_list.py` и `test_business_doc_qa.py` |

### Пробный фильм Sears (60–90 c)
- Сборка: `scripts/sears_documentary_sample.py sears-doc` (reproducible; общие помощники — `scripts/sample_business_doc.py`).
- Артефакты (в git): `samples/sears-doc/` — контакт-лист, субтитры, `artifacts/{asset_manifest,edit_decisions,shot_list,script,qa_report,clip_vision_report,editorial_review}`.
- final.mp4 (медиа, не в git): `projects/sears-doc/renders/final.mp4`.
- Результат: 70.6 c, 61.8% реального видео, QA passed (72 проверки), publish_ready.
- CLIP-аудит: `scripts/clip_audit.py` (запуск с `PYTHONPATH=projects/business-doc-sample/.pydeps`).
- Ограничения: b-001 не прошёл vision-проверку (нужен другой кадр/человек); Sears Tower-фото CC BY-SA 4.0; Prelinger/Chicago Scenes использованы как контекст эпохи, не как доказательство событий Sears.

### Окружение
- CPU torch/transformers установлены локально в `projects/business-doc-sample/.pydeps` (не в git):
  `PYTHONPATH=projects/business-doc-sample/.pydeps`.

## Раунд 3 (2026-12-17): гейты QA, Full HD, реальная музыка, пилот 119.6 c

### Исправлено
| Проблема | Исправление |
|----------|-------------|
| Разрешение финала и исходников смешаны | Исходники: «разрешение исходника <id>» (апскейл ≤1.5x); финал: **ровно 1920×1080** |
| publish_ready определялся только лицензиями | `publish_ready` = технический QA **И** права **И** CLIP/vision **И** редакционное утверждение; `awaiting_human` никогда не даёт true |
| CLIP по переписанному описанию | CLIP проверяет фактическую фразу сценария; CLIP ViT-B/32 обучен на английском → для скоринга используется дословный `exact_phrase_en`, оригинал сохраняется |
| Неоднозначные CLIP-результаты проходили | mismatch/ambiguous блокируют автоприёмку (гейт `clip_vision=false`) |
| Несколько вырезок одного фильма = «много источников» | QA считает уникальные source URL/ID; `metadata.min_unique_sources` (у пилота 3) |
| 1974 хроника выдавалась за события 2018–2019 | События 2018–2019 показаны карточками-документами с датами, без хроники |
| Нет музыки | «Water-Lilies in the Moonlight» (Roy Fox, 1937, PD Mark) с archive.org + эмбиент + акценты; проверка баланса (12.9 dB) |

### Пилот v2 (Sears)
- 119.58 c, ровно **1920×1080**, реального видео **60.6%**, уникальных видеоисточников **4**.
- Технический QA: passed; права: passed. CLIP/vision: 1 match / 4 ambiguous / 4 mismatch → **блокирует приёмку**.
- `publish_ready=false`, редакционный гейт `awaiting_human`.
- Артефакты: `samples/sears-doc/` (контакт-лист, субтитры, `artifacts/`: manifest, timeline, shot_list, script, qa_report, clip_vision_report, editorial_approval, editorial_review, audio_balance).
- MP4 (не в git): `projects/sears-doc/renders/final.mp4` (1920×1080, h264+aac, 119.6 c).

### Ограничения
- CLIP ViT-B/32 слаб на длинных фразах и английском тексте; 8/9 битов требуют человеческого отбора кадров.
- Уникальные движущиеся кадры именно о Sears (банкротство/руководство) не найдены в архивах с явной лицензией.
- Музыка PD-1937 использована как подложка (-34 dB); коммерческая лицензия проверена (PD Mark 1.0).

### Следующий шаг
1. Человек: закрыть CLIP/vision несоответствия (выбрать кадры) и утвердить редакционно.
2. При необходимости: item-level доступ к NARA/LOC для Sears-специфичных кадров.
3. После утверждения: `editorial_approval.json` → status=approved → QA пересчитать.

## Раунд 3b (2026-12-17): CLIP-подбор фрагментов и финальный vision-отчёт

- `scripts/clip_pick.py` — систематический подбор timestamp под точную фразу (скан окна кадрами, CLIP-ранжирование, без абсолютного порога).
- Подобраны лучшие фрагменты: p04 (Chicago 120 c) → **match**, p09 (завод 24 c) → **match**, p13 (магазин 2 c) → **match**; p02/p08 остались mismatch (лучшее из доступного).
- `scripts/final_vision_report.py` — полный vision-отчёт по кадрам готового фильма: **2 match, 1 ambiguous, 10 mismatch** → гейт блокирует приёмку.
- Итог QA: технический гейт пройден (91 проверка, 0 failures), `publish_ready=false` (CLIP/vision + awaiting_human).
- Новый тест: `tests/contracts/test_final_vision_report.py` (EN-переводы для всех фраз).
- final.mp4: 119.58 c, 1920x1080 h264+aac, 47.8 MB (не в git).

## Раунд 4 (2026-12-17): анализ референсных документалок

- `scripts/reference_analysis.py <url|file>`: yt-dlp (если URL) → детекция сцен → статистика планов → сэмплинг кадров → контакт-лист → профиль стиля в JSON.
- YouTube-скачивание в этом окружении **заблокировано** bot-check'ом yt-dlp (нужны cookies браузера или готовые файлы от человека).
- Проанализированы свободные референсы:
  | фильм | планов | медиана плана | планов/мин |
  |---|---|---|---|
  | Shopping Can Be Fun (1957) | 73 | 5.5 c | 4.2 |
  | Climate Tipping Points (2024) | 405 | 3.0 c | **14.7** |
  | наш Sears-пилот (1080p, 119.6 c) | 15 | 6.1 c | 7.5 |
- Вывод: современная документалка режет примерно **в 2 раза чаще** нашего пилота; половина планов короче 3 c. Для «как на YouTube» нужен более плотный монтаж (короткие cutaways, больше смен визуального фокуса внутри фразы), не меняя фактологию.
- Контакт-листы и профили сохранены в `samples/references/`.
- Замечен баг ядра: `tools/analysis/scene_detect.py` через lavfi/ffprobe возвращает пустые `pts_time` (всегда 1 сцена). Не правил ядро; в анализаторе референсов детекция сделана напрямую ffmpeg/showinfo.

## Раунд 5 (2026-12-17): исследование практик качественной документалки

- Выжимка из 12+ источников (Avid, Descript, JHagueMedia, Stitchr, Kliptory, GenbyGhost, Umbrella Creators,
  Transcript Desk, Adobe/МШК/Seedance/журн. «Медиа», Canon, Рабигер) сохранена в
  `samples/references/documentary_craft_research.md`.
- Ключевые выводы для пилота: cold open вместо контекста; rise & fall с «выдохом» на пике; 3 смены темпа за
  первую минуту; медиана плана 3–4 c (12–15 планов/мин); музыкальная арка до монтажа; «звук — торт»
  (bed + ambience + foley + accents); show-don't-tell графикой и документами с датой/источником; финал-инсайт,
  а не пересказ. Сводная таблица «проблема v3 → рекомендация» — в конце файла.
