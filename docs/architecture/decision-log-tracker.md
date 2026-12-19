# Трекер решений владельца: corporate-falls и первый выпуск

> **Статус:** сводный трекер-черновик по `docs/architecture/decisions-needed.md`.
> Он фиксирует текущее состояние решений, а **не** принимает их за владельца.
> Все пять пунктов на 2026-12-19 остаются без явного ответа владельца в
> репозитории/коммитах; в прогоне первого видео применялись только временные,
> обратимые дефолты (см. `docs/reports/first-video-nonai-defaults.md` в ветке
> `track/first-video-nonai`). Секреты и ключи в документ не включались.

**Дата подготовки:** 2026-12-19. **Ветка:** `track/decision-tracker`.
В рамках задачи изменён только этот файл; код, `queue/topics.yaml`, `styles/`,
`pipeline_defs/`, `templates/`, `.env` и другие документы не менялись.

Основа:

- [`decisions-needed.md`](decisions-needed.md) — исходный перечень вариантов и
  рекомендаций (пять блоков: компании 01–05, TTS-голос, стек без ИИ/гибрид,
  CPU-fallback Kaggle, render-движок);
- [`factory-architecture-v2.md`](factory-architecture-v2.md) — архитектурные
  принципы (CPU-first, GPU off by default, гейты, стадии, политика
  `generated_ai` и `decision_log`);
- [`../NICHE_corporate-falls.md`](../NICHE_corporate-falls.md),
  [`../../queue/topics.yaml`](../../queue/topics.yaml),
  [`../../research/corporate-falls-topic-01.md`](../../research/corporate-falls-topic-01.md) …
  [`../../research/corporate-falls-topic-05.md`](../../research/corporate-falls-topic-05.md);
- [`../../styles/corporate-falls.yaml`](../../styles/corporate-falls.yaml),
  [`../../pipeline_defs/corporate-falls.yaml`](../../pipeline_defs/corporate-falls.yaml),
  [`../../templates/brief.corporate-falls.yaml`](../../templates/brief.corporate-falls.yaml);
- [`../GOAL_NICHE_REPORT.md`](../GOAL_NICHE_REPORT.md),
  [`../GOAL_VISUAL_REPORT.md`](../GOAL_VISUAL_REPORT.md),
  [`../PROGRESS.md`](../PROGRESS.md), [`../VOICES.md`](../VOICES.md),
  [`../KAGGLE_NOTEBOOK_WORKAROUND.md`](../KAGGLE_NOTEBOOK_WORKAROUND.md),
  [`../KAGGLE_LIVE_REPORT.md`](../KAGGLE_LIVE_REPORT.md),
  [`../KAGGLE_BRIDGE.md`](../KAGGLE_BRIDGE.md), [`../../BLOCKERS.md`](../../BLOCKERS.md);
- [`../research/non-ai-2d-video-proposals.md`](../research/non-ai-2d-video-proposals.md),
  [`../research/non-ai-2d-video-methods.md`](../research/non-ai-2d-video-methods.md),
  [`../research/documentary-2d-playbook.md`](../research/documentary-2d-playbook.md),
  [`../research/ab-test-protocol.md`](../research/ab-test-protocol.md).

> **Важно о ветках и локальных артефактах.** На 2026-12-19 в `main` нет
> `docs/reports/first-video-nonai-defaults.md` и `docs/reports/first-video-nonai-run.md`
> (они лежат в ветке `track/first-video-nonai`), а `projects/` в `.gitignore`.
> Ниже они указаны как источник фактов о фактическом прогоне; ссылки на них —
> в виде кода с указанием ветки/пути, чтобы не создавать битых ссылок в `main`.

## 0. Легенда статусов

| Статус | Значение |
|---|---|
| **подтверждён** | Есть явный ответ владельца в чате/коммите/`decision_log`, зафиксированный как окончательный выбор (для этих пяти пунктов на 2026-12-19 таких нет). |
| **временный** | Для первого видео применялся обратимый дефолт; владелец явно не утвердил его как постоянный стандарт. |
| **не решён** | Явного выбора нет; постоянный дефолт не закреплён (возможно, был тест/черновик или вариант заблокирован). |
| **заблокирован / не решён** | Частный случай: тема или путь имеют красный флаг/внешний блокер и требуют отдельного решения. |

**Проверка явных ответов:** в истории коммитов `origin/main` и `origin/track/first-video-nonai`
на 2026-12-19 нет коммита/сообщения вида «владелец утвердил вариант X» по этим
пяти пунктам. Коммиты `24b5960` и `a503ebf` в `track/first-video-nonai` прямо
называют использованные значения **временными дефолтами одного прогона**, а не
финальным выбором. `queue/topics.yaml` по-прежнему содержит `pending` для тем
01–03 и 05 и `completed` для темы 04.

---

## 1. Сводная таблица: что использовано и что не решено

| № | Пункт из `decisions-needed.md` | Текущий временный дефолт в прогоне первого видео | Статус | Где зафиксировано (основное) |
|---|---|---|---|---|
| 1 | **Компании 01–05** | Первое видео (пересборка, 2026-12-19 и пилот 2026-12-09) — **тема 04: кризис печатной прессы США** (отраслевой срез, не компания). Для 01–03 и 05 в research/packaging подготовлены черновые кандидаты (**Sears, WeWork, Nokia, Theranos**), но они **не утверждены и в первом видео не использованы**. | **не решён** (тема 04 — временный дефолт одного прогона; набор 01–05 не выбран) | `queue/topics.yaml`; `research/corporate-falls-topic-01…05.md`; `docs/research/packaging/topic-01…05.md`; `decision_log.json` d-001; `docs/reports/first-video-nonai-defaults.md` (ветка `track/first-video-nonai`) |
| 2 | **Голос TTS** | В пересобранном первом видео (2026-12-19): **`edge_tts` — `ru-RU-SvetlanaNeural`**, rate +8% (женский деловой голос). В пилоте 2026-12-09 из-за недоступности edge_tts — **локальный Silero TTS `aidar`**. В `styles/corporate-falls.yaml` и шаблоне брифа запланирован **`ru-RU-DmitryNeural` (edge_tts)**. | **временный** (финальный голос канала не выбран; три разных значения в трёх местах) | `styles/corporate-falls.yaml` `audio.voice_style`; `templates/brief.corporate-falls.yaml` `audio`; `docs/VOICES.md`; `docs/GOAL_NICHE_REPORT.md`; `decision_log.json` d-008 (текущий) / d-006, d-010 (пилот); `docs/reports/first-video-nonai-defaults.md` (ветка `track/first-video-nonai`) |
| 3 | **Стек без ИИ-генерации vs гибрид с GPU** | Первое видео собрано **полностью без ИИ-генерации**: HyperFrames HTML/CSS/SVG/GSAP + FFmpeg Ken Burns + allowlist SVG (Lucide) + легальный архив Wikimedia Commons + edge-tts; Kaggle/FLUX/LTX/ComfyUI и платные API не вызывались. | **временный** (обратимый дефолт одного прогона; финальный стандарт A/B/C не утверждён) | `docs/architecture/factory-architecture-v2.md` §0/§7 (CPU-first, GPU off by default); `docs/research/non-ai-2d-video-proposals.md`; `decision_log.json` d-007, d-010; `asset_manifest.json`/`rights_registry.json`; `docs/reports/first-video-nonai-defaults.md` (ветка `track/first-video-nonai`) |
| 4 | **Одобрение CPU-fallback на Kaggle** | В первом видео **не применялся** (Kaggle не вызывался). В отдельном smoke-тесте CPU-ноутбук `forts845/om-kaggle-cpu-gen` (`enable_gpu: false`, `stabilityai/sd-turbo`, 512×512 PNG, ~2.5 мин) успешно сгенерировал изображение; GPU-ядра оставались `QUEUED`. Политика использования CPU-fallback **не утверждена**. | **не решён** (политики нет; в первом видео не использовался) | `BLOCKERS.md` (запись 2026-12-18); `docs/KAGGLE_NOTEBOOK_WORKAROUND.md`; `docs/KAGGLE_LIVE_REPORT.md`; `docs/PROGRESS.md` (2026-12-18); `tools/graphics/kaggle_image.py`/`kaggle_video.py` (`"enable_gpu": True`); `docs/KAGGLE_BRIDGE.md` |
| 5 | **Фиксация render-движка (HyperFrames / Remotion)** | Первое видео: **HyperFrames** (`render_runtime: hyperframes`, `composition_mode: atelier`); FFmpeg — вспомогательно для Ken Burns/аудио/субтитров; Remotion был недоступен (`remotion-composer/node_modules` не установлены). | **временный** (совпадает с пилотом, но глобально владельцем не закреплён; Remotion/FFmpeg — рассмотренные альтернативы) | `templates/brief.corporate-falls.yaml` (`render_runtime: hyperframes`); `pipeline_defs/corporate-falls.yaml` (atelier/HyperFrames); `styles/corporate-falls.yaml` (`composition_mode: atelier`); `tools/video/video_compose.py`; `proposal_packet.json`/`decision_log.json` d-004–d-006; `docs/GOAL_NICHE_REPORT.md`, `docs/GOAL_VISUAL_REPORT.md`; `docs/reports/first-video-nonai-defaults.md` (ветка `track/first-video-nonai`) |

---

## 2. Детали по пунктам

### 2.1. Компании 01–05

**Исходный вопрос из `decisions-needed.md` §1:** выбрать состав/порядок тем 01–05
(варианты A: Sears/WeWork/Nokia/пресса/Theranos; B: осторожный набор с заменой
05; C: только 01–03, 05 на паузе). Рекомендация в `decisions-needed.md` — A с
жёстким условием для 05, но решения нет.

**Что было в первом видео:**

- **Использована только тема `corporate-falls-topic-04`** — кризис печатной
  прессы США (отраслевой срез, не одна компания). Она была пилотом 2026-12-09
  (166,3 с) и пересобрана 2026-12-19 как первый полный non-AI выпуск (198,72 с,
  40 сцен, 7 архивных клипов Wikimedia Commons, 11 озвучек edge-tts).
  `docs/reports/first-video-nonai-defaults.md` (ветка `track/first-video-nonai`)
  прямо указывает: тема 04 — временный дефолт одного прогона; компании/темы 01,
  02, 03, 05 не выбирались и не изменялись.
- **Темы 01–03 и 05 не использованы** в первом видео; в research-файлах и
  packaging-паках для них лежат лишь **черновые кандидаты**:
  - 01 — Sears Holdings (Sears + Kmart) — `research/corporate-falls-topic-01.md`:
    «кандидат… не утверждена»; `packaging/topic-01.md` + A/B-пары в
    `docs/research/ab-test-protocol.md` §1;
  - 02 — WeWork (The We Company) — `research/corporate-falls-topic-02.md`:
    «конкретный стартап не утверждён»; `packaging/topic-02.md`;
  - 03 — Nokia (мобильные телефоны) — `research/corporate-falls-topic-03.md`:
    «конкретный бренд не утверждён»; `packaging/topic-03.md`;
  - 04 — газетная индустрия США — `queue/topics.yaml`: `статус: completed`,
    `project_id: corporate-falls-topic-04`; `packaging/topic-04.md`;
  - 05 — Theranos — `research/corporate-falls-topic-05.md` (есть факты/суд),
    `queue/topics.yaml`: `статус: pending`, заметка про красный флаг (суд/
    обвинения/живые фигуранты); `packaging/topic-05.md`; в `decisions-needed.md`
    §1 помечена как высокорисковая.
- **Статус в очереди:** `queue/topics.yaml` — 01, 02, 03, 05 `pending` (с
  пометками «draft: требует подтверждения; конкретная компания не выбрана»),
  04 `completed`. `docs/GOAL_NICHE_REPORT.md` и `docs/PROGRESS.md` также
  фиксируют: «Утвердить конкретные компании для тем 01–05» остаётся открытым;
  публикация пилота не одобрена (`publish` — `awaiting_human`,
  `human_approved=false`).
- **Где зафиксировано:** `queue/topics.yaml`; research-файлы 01–05;
  `docs/research/packaging/topic-01…05.md`; `docs/research/ab-test-protocol.md` §1–5;
  `docs/architecture/decisions-needed.md` §1; проектный
  `projects/corporate-falls-topic-04/artifacts/decision_log.json` d-001
  (`concept_selection`, выбран только topic-04 как временный дефолт, 01/02/03/05
  отклонены как «не выбирать за владельца»); `docs/reports/first-video-nonai-defaults.md`
  и `docs/reports/first-video-nonai-run.md` (ветка `track/first-video-nonai`).

**Статус:** `не решён` (в части набора 01–05 и подтверждения кандидатов 01–03/05);
тема 04 — `временный` (использован в первом видео/пилоте, `completed` в очереди,
но финальное утверждение темы/публикации — за владельцем).

### 2.2. Голос TTS

**Исходный вопрос из `decisions-needed.md` §2:** выбрать голос канала:
A — `edge_tts` `ru-RU-DmitryNeural`; B — локальный Silero `aidar`; C — Azure
Speech `ru-RU-DmitryNeural`. Рекомендация — C для монетизируемого канала, A для
черновиков, B — только явный офлайн-резерв после проверки лицензии.

**Текущий временный дефолт в прогоне первого видео:**

- **Пересобранное первое видео (2026-12-19, проект `projects/corporate-falls-topic-04`):**
  `edge_tts`, голос **`ru-RU-SvetlanaNeural`** (женский деловой ru-голос), rate
  +8%, volume 0%, pitch 0 Hz. Это зафиксировано в
  `docs/reports/first-video-nonai-defaults.md` (ветка `track/first-video-nonai`),
  `artifacts/script.json` (`voice_performance.provider_notes`), `artifacts/decision_log.json`
  d-008 (`voice_selection`, `selected: edge_tts_svetlana`, reason: «Временный
  обратимый выбор на один прогон… финальный голос канала выбирает владелец»),
  и в `docs/reports/first-video-nonai-run.md` (11 озвучек edge-tts, SRT).
- **Пилот 2026-12-09 (`projects/corporate-falls-topic-04-pilot-2026-12-09`):**
  использован локальный **Silero TTS `aidar`** (fallback, потому что `edge_tts`
  был недоступен из сети); зафиксировано в `docs/GOAL_NICHE_REPORT.md`,
  `docs/PROGRESS.md` (запись о пилоте), `artifacts/decision_log.json` пилота
  d-006 (`voice_selection`, `selected: silero-local`) и d-010 (`fallback_decision`,
  `selected: silero`).
- **Запланированный в стиле/шаблоне голос:** `styles/corporate-falls.yaml`
  `audio.voice_style` — `ru: ru-RU-DmitryNeural (edge_tts)` (один мужской голос
  канала), `en: en-US-BrianNeural`; `templates/brief.corporate-falls.yaml`
  `audio.tts_provider: edge_tts`, `voice: ru-RU-DmitryNeural`;
  `docs/architecture/factory-architecture-v2.md` §5 (таблица) — приоритет
  `edge-tts`, другие TTS/запись только по approval.
- **Ограничения/риски:** `docs/VOICES.md` — `edge_tts` проверен на ru/kk/en
  (тайминги), `piper_tts` не имеет ru/kk голосов в текущей установке, `azure_tts`
  требует `AZURE_SPEECH_KEY` (не проверялся); `docs/research/documentary-2d-playbook.md`
  §5 предупреждает, что коммерческие права `edge_tts` не подтверждены публичной
  лицензией, и для монетизируемого выпуска рекомендует Azure Speech F0 / Piper с
  проверенным CC0-голосом / запись человека (Silero — non-commercial без
  отдельного разрешения). `docs/GOAL_NICHE_REPORT.md` фиксирует пункт
  «Выбрать голос канала на постоянку» как открытый.

**Статус:** `временный` (владелец не выбрал окончательный голос; в стиле — один
голос, в первом видео — другой, в пилоте — третий; тихая смена голоса между
выпусками запрещена, любая смена — через `decision_log`).

### 2.3. Стек без ИИ-генерации против гибрида с GPU

**Исходный вопрос из `decisions-needed.md` §3:** A — полностью без ИИ-генерации
(HyperFrames + FFmpeg + легальный сток/архив + allowlist SVG + Ken Burns + TTS);
B — гибрид с GPU по явному одобрению; C — GPU-first/генеративная основа.
Рекомендация — A как основной стандарт, B только как опциональное дополнение
для конкретных сцен после approval, C не рекомендуется.

**Текущий временный дефолт в первом видео:** **вариант A (без ИИ-генерации)**:

- `docs/reports/first-video-nonai-defaults.md` (ветка `track/first-video-nonai`):
  «Визуальный стек — БЕЗ ИИ-генерации: HyperFrames + FFmpeg Ken Burns +
  allowlist SVG + легальный сток/архив (Wikimedia Commons) + edge-tts; Kaggle/
  FLUX/LTX/ComfyUI и платные API не вызываются в этом прогоне». Музыка —
  оригинальная синтетическая подложка FFmpeg (`own_work`), без ИИ-генерации.
- Проектный `projects/corporate-falls-topic-04/artifacts/decision_log.json`
  d-007 (`provider_selection`, `selected: non_ai_stack`, reason: «Временный
  дефолт одного прогона, обратимый; в этом прогоне AI-генерация не вызывается»),
  alternatives `kaggle_flux_ltx` и `paid_image_video_api` отклонены;
  d-010 (`provider_selection`, `selected: wikimedia_commons`) — архивный
  источник; `artifacts/rights_registry.json` — политика «100% provenance…
  NO AI-generated media in this run»; `artifacts/asset_manifest.json` — все
  ассеты `generated_2d`/`archival`/`tts`/`music`/`svg`, без `generated_ai`.
- `docs/GOAL_NICHE_REPORT.md` и `docs/reports/first-video-nonai-run.md` —
  визуал собран на HyperFrames/SVG/архивных кадрах без GPU.
- Архитектурные предпосылки: `docs/architecture/factory-architecture-v2.md` §0
  и §7 — «CPU-first», «GPU-генерация опциональна; по умолчанию выключена;
  включается только для конкретных сцен по явному согласию, с бюджетом,
  раскрытием AI и без права незаметно заменить проблемный сток/2D»;
  `docs/research/non-ai-2d-video-proposals.md` — предложения P0/P1 (не
  применены в коде); `styles/corporate-falls.yaml` — `asset_generation` /
  anti-patterns (фотореализм, лица, логотипы, 3D запрещены).

**Статус:** `временный` (вариант A применён в первом видео как обратимый
дефолт; явного решения владельца о постоянном стандарте A/B/C нет; вариант B
требует отдельного approval на каждую сцену и записи `generated_ai`/AI
disclosure, вариант C противоречит текущему пилоту/правилам ниши).

### 2.4. Одобрение CPU-fallback на Kaggle

**Исходный вопрос из `decisions-needed.md` §4:** A — ограниченный CPU-fallback
(только черновые/вспомогательные статичные изображения, явная пометка
`provider/mode: kaggle-cpu`, без автоматической подмены GPU; видео/hero — нет);
B — не одобрять CPU-fallback; C — разрешить широко. Рекомендация — A.

**Что было в первом видео:** **ничего из Kaggle не использовалось** — первый
non-AI выпуск собран на HyperFrames/FFmpeg/архиве Wikimedia Commons; в отчёте
`docs/reports/first-video-nonai-run.md` (ветка `track/first-video-nonai`) прямо
сказано: «Запрещённые действия: Kaggle, FLUX, LTX, ComfyUI, платные API — не
вызывались». В проектном `decision_log.json` нет записи об использовании
Kaggle/CPU-fallback.

**Что было отдельно (не политика для первого видео):**

- `BLOCKERS.md` (2026-12-18): GPU-ядра Kaggle (T4/L4/A100/H100) остаются в
  `QUEUED` >5 мин (до 19+ мин); CPU-ноутбук `forts845/om-kaggle-cpu-gen`
  (`enable_gpu: false`) завершился `COMPLETE` за ~2.5 мин и сгенерировал
  реальный PNG 512×512 через `stabilityai/sd-turbo`;
  артефакт — `projects/kaggle-live-smoke/assets/images/cpu_generated.png`
  (gitignored), манифест — `cpu_generated_manifest.json`.
- `docs/KAGGLE_NOTEBOOK_WORKAROUND.md`: описание обхода, ссылки, ограничения;
  GPU-путь `kaggle_image`/`kaggle_video` (FLUX/LTX) остаётся заблокирован
  очередью; CPU-путь — отдельный внешний notebook, не оформленный как
  разрешённая политика фабрики.
- `docs/KAGGLE_LIVE_REPORT.md`: оба GPU-smoke ядра `QUEUED`, mock не
  использовался, квота не расходовалась; реальные ассеты через Kaggle GPU не
  сгенерированы.
- `docs/KAGGLE_BRIDGE.md`: инструменты `kaggle_image`/`kaggle_video` — GPU-мост
  (T4, FLUX/LTX), при сбое должны падать с ошибкой, без тихой подмены; в коде
  `tools/graphics/kaggle_image.py` и `tools/graphics/kaggle_video.py` параметр
  `"enable_gpu": True` задан жёстко (строка ~197/211), отдельного CPU-режима
  или флага `enable_gpu: false` в этих инструментах нет; `kaggle/kernel_template.py`
  и `tools/graphics/_kaggle_kernel.py` описывают GPU-процесс с CPU-offload,
  а не SD-Turbo CPU-ноутбук.
- `docs/PROGRESS.md` (записи 2026-12-18): фиксирует CPU-успех и открытый
  GPU-блокер; решения владельца по политике CPU-fallback нет.

**Статус:** `не решён` (политика не утверждена; в первом видео CPU-fallback не
применялся; есть только отдельный технический тест/обход).

### 2.5. Фиксация render-движка (HyperFrames / Remotion)

**Исходный вопрос из `decisions-needed.md` §5:** A — закрепить HyperFrames как
основной и зафиксированный (`render_runtime: hyperframes`,
`composition_mode: atelier`); B — Remotion основной; C — не фиксировать
глобально. Рекомендация — A.

**Текущий временный дефолт в первом видео:** **HyperFrames + atelier**:

- `docs/reports/first-video-nonai-defaults.md` (ветка `track/first-video-nonai`):
  «Рендер-движок — HyperFrames (`render_runtime: hyperframes`,
  `composition_mode: atelier`), не глобальный стандарт: Remotion/FFmpeg
  остаются рассмотренными опциями; смена — только через `decision_log`».
- `docs/reports/first-video-nonai-run.md` (ветка `track/first-video-nonai`):
  HyperFrames `render_existing --quality high --strict` + FFmpeg-пост
  (аудио-микс/субтитры/Ken Burns); Remotion не использовался, потому что
  `remotion-composer/node_modules` не установлены; тихой подмены runtime нет.
- `projects/corporate-falls-topic-04/artifacts/decision_log.json`: d-004
  (`render_runtime_selection`, `selected: hyperframes`; alternatives: Remotion
  отклонён как «runtime not available on this machine», FFmpeg — вспомогательный
  слой), d-005 (`composition_mode`, `selected: atelier`); в
  `artifacts/proposal_packet.json` `production_plan.render_runtime: hyperframes`,
  `composition_mode: atelier`.
- Запланировано в конфигах: `templates/brief.corporate-falls.yaml`
  `visual.render_runtime: hyperframes`, `composition_mode: atelier`;
  `pipeline_defs/corporate-falls.yaml` — описание/`review_focus` про atelier и
  HyperFrames, `tools_available` включает `hyperframes_compose`;
  `styles/corporate-falls.yaml` `quality_rules`/`taste_profile` —
  `composition_mode: atelier` обязателен, HyperFrames inherently atelier;
  `tools/video/video_compose.py` маршрутизирует по `edit_decisions.render_runtime`
  (`hyperframes` / `remotion` / `ffmpeg`) и запрещает тихую смену (runtime swap).
- Пилот 2026-12-09 также использовал HyperFrames/atelier (d-004/d-005 пилота;
  `docs/GOAL_NICHE_REPORT.md`, `docs/GOAL_VISUAL_REPORT.md` — atelier
  зафиксирован в стиле/пайплайне/шаблоне/`NICHE`).

**Статус:** `временный` (HyperFrames использован в первом видео и совпадает с
пилотом/atelier-стилем, но владелец не закрепил его как глобальный стандарт;
Remotion/FFmpeg — рассмотренные альтернативы; по `AGENT_GUIDE.md` смена
рантайма возможна только через отдельное решение и `decision_log`, без
тихой подмены).
