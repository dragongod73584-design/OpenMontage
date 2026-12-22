# docs/architecture/anti-slop-style-guide.md

# Anti-„AI-slop“ Visual Style Guide — corporate-falls / animated-explainer

**Статус:** проектный стандарт визуального стиля. Обязателен для каждого выпуска ниши `corporate-falls` и пайплайна `animated-explainer` (используется через `skills/pipelines/animated-explainer/anti-slop-visual-director.md`).

**Цель:** видеоряд не должен выглядеть как „ИИ-слоп“ — однообразный синий/фиолетовый фон, избыток kinetic-typography и диаграмм вместо реального футажа, повторяющийся шаблон кадра. Визуал должен быть 다양ным, осмысленным и связанным с темой выпуска.

Каждое правило сопровождается источником и проверяемым критерием ( gates ). Правила проверяются скриптом `scripts/visual_diversity_check.py` и вручную перед гейтом `compose`.

---

## 1. Что считается „ИИ-слопом“ — и чего нельзя Shipping

Ниже — конкретные признаки „слопа“, на которые отзываются зрители, и запрет на их использование. Источники: исследования признаков ИИ-видео, практика документального монтажа YouTube, рекомендации по motion design.

| # | Признак слопа (почему отталкивает) | Запрет / правило | Источник |
|---|---|---|---|
| S1 | Однотипный синий/фиолетовый градиент во всех кадрах — „каждое видео выглядит как технопродукт“, даже если тема не про технологии. | На видео не должен доминировать один цвет фона. Минимум 3明显不同 цветовых фона/обработки на выпуск; ни один цвет не более 40% хронометража. | [konecz.com — 13 признаков ИИ-видео, знак 8 „Dark theme with a vivid accent“](https://konecz.com/en/blog/sinais-de-video-com-cara-de-ia); [cinemadrop.com — „Generic cinematic look“](https://www.cinemadrop.com/blog/what-is-ai-slop) |
| S2 | Everything centered — центрирование по умолчанию, глаза не ведутся. | Ось ведения взгляда одна на видео; не центрировать каждый элемент. | [konecz.com, знак 2 „Everything centered“](https://konecz.com/en/blog/sinais-de-video-com-cara-de-ia) |
| S3 | Избыток kinetic typography — слова всплывают по одному,唯一动 action в сцене. | Кинетическая типографика только как акцент (пауза на ключевом факте 1.5–3 с), никогда не единственное движение сцены. Общая доля kinetic-typography сцен ≤ 25%. | [NICHE_corporate-falls.md анти-слоп чек-лист](docs/NICHE_corporate-falls.md); [maiductuan/video-edit-skill — „Uniform Metronome Animation & Elastic Bounce Spam“](https://github.com/maiductuan/video-edit-skill/blob/main/references/anti-ai-slop.md) |
| S4 | Диаграммы/карточки вместо футажа — PowerPoint-эффект, нет реального мира. | Реальный футаж ≥ 60% хронометража (цель ≈ 79%, как v2). Диаграммы + текстовые карточки вместе ≤ 40%. Каждая диаграммаillстрирует конкретную мысль narration, а не заполняет время. | [viaforcreators.com — „Filler shots“](https://viaforcreators.com/guides/avoid-ai-slop); [cinemadrop.com — „Prompt-only volume“](https://www.cinemadrop.com/blog/what-is-ai-slop) |
| S5 | Повторяющийся шаблон кадра — 3+ сцены подряд с одинаковым макетом. | Не более 2 сцен подряд с одинаковым макетом/типом подачи; минимум 4 разных типа подачи на выпуск >90 с. | [NICHE_corporate-falls.md визуальная квота](docs/NICHE_corporate-falls.md); [scene-director.md variedad check](skills/pipelines/explainer/scene-director.md) |
| S6 | Einheitliche переходы — один и тот же переход между каждой сценой. | Не более 2 одинаковых переходов подряд; переходы варьируются по смыслу сцены. | [NICHE_corporate-falls.md чек-лист](docs/NICHE_corporate-falls.md) |
| S7 | Движение ради движения — постоянный slow push-in / зум на каждом кадре. | Движение камеры оправдано смыслом сцены; не более одного зума/пуша на 10 с; статичные gehaltenы там, где важна информация. | [rend.ai — „Floaty camera moves“](https://rend.ai/blog/make-ai-videos-not-look-like-ai); [viaforcreators.com — „Motion for its own sake“](https://viaforcreators.com/guides/avoid-ai-slop) |
| S8 | Одинаковая длина каждого клипа (метроном). | Длина сцены подчинена ритму речи/на narration, а не фиксированному клипу; меняйте темп минимум 3 раза за первую минуту. | [rend.ai — „Same rhythm“](https://rend.ai/blog/make-ai-videos-not-look-like-ai); [jhaguemedia.com — „Pacing and transitions“](http://jhaguemedia.com/blog/how-to-edit-a-youtube-documentary) |
| S9 | Картинка не соответствует речи — голос об одном, экран показывает vaguely related filler. | Каждый кадровый бит ilustрирует именно то, что говорит голос в эту секунду; generic filler (золотой час, пустые комнаты) запрещён. | [viaforcreators.com — „Pictures that ignore the narration“ + „Filler shots“](https://viaforcreators.com/guides/avoid-ai-slop); [azelify.com — „B-roll that matches the line“](https://azelify.com/blog/editing-styles/documentary-style-editing) |
| S10 | Generaded text в кадре (надписи, вывески, интерфейсы) — плывут, ошибки. | Текст на экране только через редактор (Remotion text_card / ателье-композиция), никогда не генерируется картинкой. Текст на экране не дублирует закадровый голос слово в слово. | [rend.ai — „Fix text, don’t generate it“](https://rend.ai/blog/make-ai-videos-not-look-like-ai); [scene-director.md “Using generated type for CTA”](skills/pipelines/explainer/scene-director.md) |
| S11 | One-note pacing, «assembly» монтаж без причин перехода. | Каждая сцена несет свой бит значения; причина перехода к следующей сцены документируется в scene_plan. | [cinemadrop.com — „Prompt-only volume“](https://www.cinemadrop.com/blog/what-is-ai-slop); [jhaguemedia.com — “change the pace at least three times in the first minute”](http://jhaguemedia.com/blog/how-to-edit-a-youtube-documentary) |
| S12 | Дублирование одного и того же клипа/кадра в разных част выпуска. | Повтор одного клипа запрещён; 가까운 по смыслу дубли флагуются `scripts/visual_diversity_check.py`. | [viaforcreators.com — „Repetition“](https://viaforcreators.com/guides/avoid-ai-slop) |

---

## 2. Проверяемые визуальные квоты ( gates )

Эти квоты проверяются автоматически (`scripts/visual_diversity_check.py`) и вручную перед composes. „Процентный гейт“ не достаточно — нужен ручной осмотр на повторяющийся синий фон и шаблонность.

| Gate | Проверка | Порог | Как проверяется |
|------|----------|-------|-----------------|
| G1 | Доля реального футажа (archival / stock / captured video) | ≥ 60%, цель ≈ 79% (v2) | `asset_manifest` — сумма durations видео-ассетов с `kind: footage` ÷ общая длительность |
| G2 | Количество типов подачи на видео >90 с | ≥ 4 | `scene_plan.metadata.visual_types` — число уникальных значений |
| G3 | Доля любого одного типа подачи | ≤ 40% хронометража | `scene_plan.metadata.visual_types` — max share |
| G4 | Фоновой цвет — не более одного доминирующего | ≤ 40% на один цвет | Ручное сэмплирование кадров + цветовой анализ (`ffmpeg` / `scene_detect`) |
| G5 | Кинетическая типографика | ≤ 25% хронометража; акцент 1.5–3 с | `edit_decisions.subtitles.kinetic_type_scenes` сумма |
| G6 | Сцен подряд с одинаковым макетом | ≤ 2 | `scene_plan.scenes[].layout` — нет 3+ подряд совпадающих |
| G7 | Одинаковых переходов подряд | ≤ 2 | `scene_plan.transitions_sequence` |
| G8 | Длина сцены | 2.5–6.0 с для б-ролла/архива; нет суб-1 с флэшей без `dramatic_flashes` | `scene_plan.scenes[].end-start` |

**Ручной осмотр (обязателен, не заменяется автоматикой):** открыть финальный рендер, просмотреть подряд, подтвердить: нет повторяющегося синего фона, нет одинаковых кадров-шаблонов, ритм монтажа естественный (не метроном), каждый кадр соответствует сказанному.

---

## 3. Естественный ритм монтажа (документальный YouTube)

Правила темпа и монтажа, заимствованные из практики документальных каналов.

- **Режь под голос, а не под бит.** Переход картины должен совпадать с turning point narration (новое предложение, имя, место), а не с фиксированным ритмом. [umbrellacreators.com — „Cut to the voice“](https://umbrellacreators.com/blog/how-to-edit-documentary-youtube-videos)
- **Три смены темпа за первую минуту.** Монтаж не должен быть монотонным:montage (время проходит быстро), breaker (выход из сюжета), переход (замедление/ускорение). [jhaguemedia.com — „6 Principles“](http://jhaguemedia.com/blog/how-to-edit-a-youtube-documentary)
- **Холд держать, когда линия того требует; уходить, когда линия исчерпана.** Длительность сцены определяется смыслом, а не фиксированным клипом. [umbrellacreators.com — „Pace as a curve“](https://umbrellacreators.com/blog/how-to-edit-documentary-youtube-videos)
- **Движение помогает больше, чем новые cortes.** На длинныхstatic-строках медленный пUSH или короткий архивный клип работает лучше лишнего жёсткого перехода. [umbrellacreators.com — „Moving footage“](https://umbrellacreators.com/blog/how-to-edit-documentary-youtube-videos)
- **Б-ролл показывает именно то, что говорит голос.** Если называется компания/год — показываем её/то время. Generic footage под конкретной строкой ломает доверие. [azelify.com — „B-roll that matches the line“](https://azelify.com/blog/editing-styles/documentary-style-editing)
- **Пауза на ключевом факте.** Кинетическая типографика или задержка на кадре 1.5–3 с на важнейшем факте выпуска. [NICHE_corporate-falls.md чек-лист](docs/NICHE_corporate-falls.md)

### Порядок работы над ритмом (additive, редакторская)

1. `paper edit` — собрать билды на бумаге/транскрипте до начала монтажа. [hanna-eng.com — этапы монтажа документа](https://www.hanna-eng.com/guides/monter-un-documentaire)
2. `assembly` → `rough cut` → `fine cut` — ритм оттачивается на стадии fine cut (frame-level: вхождение/выход каждого кадра, позиция архива). [hanna-eng.com](https://www.hanna-eng.com/guides/monter-un-documentaire)
3. `picture lock` — заморозить монтаж перед звуком/миксом, чтобы не гонять loudness на нечистом аудио. [hanna-eng.com](https://www.hanna-eng.com/guides/monter-un-documentaire)

---

## 4. Цвет и фон — отказ от одного доминирующего шаблона

- Минимум 3 разных цветовых обработки/фона на выпуск (например, тёмный для плашки „падение“, светлый для „подъём“, нейтральный для контекста).
- Ни один фоновый цвет не более 40% хронометража (G4).
- Запрещён дефолтный „ИИ-синий/фиолетовый“ градиент как фон по умолчанию (S1).
- Палитра ниши фиксируется в art-direction.md проекта и applies ко всем сгенерированным картинкам и диаграммам (scene-director.md Step 5).

---

## 5. Кинетическая типографика и диаграммы — дозированно

- Кинетическая типографика только как акцент на ключевом факте (1.5–3 с), иначе — статичная чистая типографика. Суммарно ≤ 25% хронометража (G5).
- Диаграммы — только там, где они иллюстрируют конкретную мысль narration; диаграмма без narration-связи — filler, убирается (S4).
- Текст на экране рендерится редактором (Remotion `text_card` / ателье), не генерируется картинкой (S10). Текст не дублирует закадровый голос слово в слово.

---

## 6. Реальный футаж ≥ цель ~79% (как v2)

- Футаж = архив, сток, съёмка (реальный мир), не AI-генерированные картинки.
- На видео без людей крупным планом и без копий логотипов (NICHE_corporate-falls.md правило 4–5).
- Кадр подбирается ПО ТЕМЕ эпизода (редакции, типографии, станки, газеты, витрины, цеха), а не generic filler. [NICHE_corporate-falls.md «Архивная атмосферная съёмка»](docs/NICHE_corporate-falls.md)
- Каждый кадр проверяется вручную: нет узнаваемого лица крупно, нет чужого логотипа крупно, нет политических символов. [NICHE_corporate-falls.md критерии отбора](docs/NICHE_corporate-falls.md)

---

## 7. Дистинктность (не спутать с другим выпуском канала)

Перед принятием каждой сцены ответить: „можно ли спутать эту сцену с другим выпуском этого канала?“. Если „да“ — сцена переделывается. [NICHE_corporate-falls.md «Ателье и дистинктность»](docs/NICHE_corporate-falls.md)

Переиспользуется только знание движка (Remotion / HyperFrames), никогда готовые креативные компоненты (atelier mode). [PROJECT_CONTEXT.md «Composition Authoring Mode»](PROJECT_CONTEXT.md)

---

## 8. Гейты перед composes (обязательно)

Перед тем как пометитьステージ `compose` завершённой:

- [ ] `qa_check.py` проходит (ffprobe, длительность, звук, не чёрные кадры).
- [ ] `scripts/visual_diversity_check.py` проходит (G1–G7).
- [ ] Ручное подтверждение: нет повторяющегося синего фона/шаблона, ритм естественный.
- [ ] Нет debug-оверлеев в финальном кадре (таймлайн-скраббер, счётчик сцен, safe-area, fps HUD). [compose-director.md](skills/pipelines/explainer/compose-director.md)
- [ ] Публикация остаётся `awaiting_human` / `dry-run` — geen реальной загрузки на YouTube.

---

## 9. Язык выпуска (ниша corporate-falls)

Язык выпуска — английский (`en`): сценарий, TTS, титры, описания, все текстовые материалы. Настройка фиксируется в `pipeline_defs/corporate-falls.yaml` (`language: en`) и `docs/NICHE_corporate-falls.md` (язык по умолчанию `en`).

---

## Источники (полный список)

1. JMIR Medical Education — AI-Generated “Slop” in Online Biomedical Science Educational Videos (2025-11-20): https://mededu.jmir.org/2025/1/e80084
2. fal-ai-community/skills/reels-creator/references/design.md — «Tells: the AI-slop look»: https://github.com/fal-ai-community/skills/blob/main/skills/reels-creator/references/design.md
3. konecz.com — «Video that looks AI-made: 13 signs and how to avoid them» (2026-12-10): https://konecz.com/en/blog/sinais-de-video-com-cara-de-ia
4. viaforcreators.com — «What Makes AI Video Look Like Slop (and How to Avoid It)» (2026-09-18): https://viaforcreators.com/guides/avoid-ai-slop
5. theconversation.com — «Three ways to avoid being fooled by AI slop» (2026-05-25): https://theconversation.com/three-ways-to-avoid-being-fooled-by-ai-slop-282974
6. maiductuan/video-edit-skill/references/anti-ai-slop.md — «Never Ship These 10 AI Slop Tells»: https://github.com/maiductuan/video-edit-skill/blob/main/references/anti-ai-slop.md
7. cinemadrop.com — «What Is AI Slop? Meaning, How to Spot It, and How to Avoid It» (2026-11-13): https://www.cinemadrop.com/blog/what-is-ai-slop
8. hilomedia.com — «How to Make an AI Video That Does Not Look AI-Generated» (2026-08-10): https://hilomedia.com/blog/how-to-make-ai-video-not-look-ai-generated
9. rend.ai — «Make AI Videos Not Look Like AI» (2026-11-17): https://rend.ai/blog/make-ai-videos-not-look-like-ai
10. npr.org — «AI video slop is everywhere, take our quiz» (2025-11-30): https://www.npr.org/2025/11/30/nx-s1-5610951/fake-ai-videos-slop-quiz
11. jhaguemedia.com — «How to Edit a YouTube Documentary: 6 Principles» (2026-11-27): http://jhaguemedia.com/blog/how-to-edit-a-youtube-documentary
12. umbrellacreators.com — «How to Edit Documentary Videos for YouTube (2026 Guide)» (2026-10-18): https://umbrellacreators.com/blog/how-to-edit-documentary-youtube-videos
13. avid.com — «Essential Guide to Editing Documentaries»: https://www.avid.com/resource-center/how-to-edit-documentary
14. adobe.com — «How to make a documentary film» (2026-01-12): https://www.adobe.com/creativecloud/video/discover/how-to-make-a-documentary-video.html
15. adobe.com — «What is B-roll footage and why is it important?» (2026-01-12): https://www.adobe.com/creativecloud/video/discover/b-roll.html
16. azelify.com — «Documentary-style editing for YouTube» (2026-11-26): https://azelify.com/blog/editing-styles/documentary-style-editing
17. hanna-eng.com — «How to Edit a Documentary: Method and Stages» (2026-06-03): https://www.hanna-eng.com/guides/monter-un-documentaire
18. globalgenes.org — «Rarely Told Stories B-roll basics» (PDF): https://globalgenes.org/wp-content/uploads/Rarely-Told-Stories-B-roll-basics.pdf
19. austenmenges.com — «How to edit a documentary using 4 professional techniques» (2025-03-23): https://www.austenmenges.com/blog/documentary-editing-professional-techniques
20. adobevideoworld.com — «How to Edit a Documentary» (2026-06-26): https://adobevideoworld.com/documentary-editing
21. PROJECT_CONTEXT.md — Composition Authoring Mode / atelier: PROJECT_CONTEXT.md
22. NICHE_corporate-falls.md — анти-слоп чек-лист, визуальная квота, дистинктность: docs/NICHE_corporate-falls.md
