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
