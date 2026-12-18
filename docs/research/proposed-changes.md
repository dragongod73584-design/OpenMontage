# Proposed Changes — выводы из исследования (НЕ применено)

Дата: 2026-12-18. Трек C из `GOAL_DOC_RESEARCH.md`.
Ни одно из предложений ниже **не внесено** в `pipeline_defs/`, `skills/`, `styles/`, `schemas/` или
код QA. Это список для выбора человеком и отдельного `/goal`.

Основание: [docs/research/documentary-craft.md](documentary-craft.md) (Трек A) и
[docs/research/source-material-guide.md](source-material-guide.md) (Трек B).

Формат: что меняем → где → как проверить → зачем (ссылки).

---

## 1. Контракт cold open и central question в proposal

**Что:** в `proposal_packet.selected_concept` добавить обязательные поля:

- `central_question` — один вопрос одним предложением, на который отвечает выпуск;
- `cold_open` — тайминг-план 0–5 с (конкретный объект/факт/противоречие), 5–15 с (напряжение и
  ставка), 15–30 с (вопрос сформулирован, титульное обещание оплачено);
- `hook_type` (`consequence_first`, `documented_contradiction`, `decision_under_pressure`,
  `scale_comparison`, `object_changes_account`, `other`) и `hook_claim_ids` — ссылки на claim-ы
  evidence ledger для каждой цифры/факта в хуке.

**Где (предложение):** `pipeline_defs/corporate-falls.yaml` (proposal `review_focus` /
`success_criteria`), `skills/pipelines/explainer/proposal-director.md`,
`schemas/artifacts/proposal_packet.schema.json`.

**Как проверить:**

- proposal не проходит ревью, если нет `central_question` или `cold_open` не укладывается в
  0–15/30 с;
- хук не начинается с логотипа/интро/приветствия и не пересказывает ответ на центральный вопрос;
- у каждого числа/факта в хуке есть `claim_id` с источником; хук не обещает того, чего нет в
  материале.

**Зачем:**

- YouTube измеряет Intro как удержание после 30 с и связывает высокий показатель с совпадением
  ожиданиям заголовка/превью: [YouTube Help: retention](https://support.google.com/youtube/answer/9314415);
  тема должна быть ясна в первые пять секунд: [YouTube Creator Blog](https://blog.youtube/creator-and-artist-stories/four-tips-to-hook-your-viewers-on/).
- Структура первых 30 секунд «конкретный вход → напряжение/контекст → пункт назначения» и паттерны
  хука: [Onira: Documentary Hooks](https://onira.studio/guides/youtube-documentary-hooks).
- Cold open 8–20 с как объект → действие → вопрос → тезис: [RetentionYT](https://retentionyt.com/documentary-cold-open-20-seconds-before-thesis).
- Закрыть главную петлю позже и сделать re-hook на ~40%: [Asendify](https://www.asendify.co/blog/how-to-improve-documentary-video-retention).
- Бизнес-примеры «не начинать с контекста»: [Kliptory](https://blog.kliptory.com/how-to-make-business-documentary-videos-for-youtube/),
  [Stitchr](https://stitchr.app/guides/how-to-start-business-documentary-channel),
  [OutlierKit](https://outlierkit.com/resources/faceless-business-documentary-channels).

---

## 2. Шаблон rise-and-fall битов для сценария corporate-falls

**Что:** добавить шаблон разметки сценария (например, `samples/templates/rise_fall_beats.yaml` или
раздел в `skills/pipelines/explainer/script-director.md`), где каждая секция сценария имеет
`beat` из фиксированного набора:

`cold_open` → `setup_ordinary_world` → `rise_false_victory_peak` → `catalyst_turn` →
`escalation_cracks` → `crisis_all_is_lost` → `resolution_aftermath` → `lesson_broader_implication`.

Для каждого бита заданы целевые доли хронометража (для 90–120 с и для 8–15 мин) и обязательный
«вопрос главы» / «ответ главы / крючок в следующую». Отдельно требуется `final_image` — зеркало
открывающего образа.

**Где (предложение):** `skills/pipelines/explainer/script-director.md` (процесс и review_focus),
`pipeline_defs/corporate-falls.yaml` (script review_focus/success_criteria),
`schemas/artifacts/script.schema.json` (поле `beat` у секции).

**Как проверить:**

- в `script` присутствуют все обязательные биты в правильном порядке; доли хронометража в пределах
  ±10% от выбранного шаблона;
- каждая глава заканчивается новым вопросом/поворотом, а не просто сменой темы;
- есть финальный `lesson_broader_implication`, а не пересказ;
- для каждого факта/цифры в сценарии есть запись в evidence ledger.

**Зачем:**

- 15-битовая схема Save the Cat! с процентами: [Save the Cat!](https://savethecat.com/get-started),
  [No Film School](https://nofilmschool.com/save-the-cat-beat-sheet); документальная адаптация
  (режиссёр построил 15 битов для документалки): [Save the Cat! success story](https://savethecat.com/success-stories/using-the-beats-to-write-and-direct-a-documentary-that-swings-for-the-fences).
- Business-арка setup/rise/tension/crisis/outcome и финал-инсайт: [Kliptory](https://blog.kliptory.com/how-to-make-business-documentary-videos-for-youtube/);
  доли cold open/setup/escalation/resolution: [Stitchr](https://stitchr.app/guides/how-to-start-business-documentary-channel);
  act = изменение понимания: [Onira: structure](https://onira.studio/guides/documentary-storytelling-structure).
- Главы как мини-эпизоды с вопросом и крючком: [GenbyGhost](https://www.genbyghost.com/guides/storytelling-structures-for-youtube).
- «Поэтому / но» вместо «и затем»: [Movie School Free](https://movieschoolfree.com/documentary-filmmaking/how-to-structure-a-documentary-narrative).

---

## 3. Pacing report: WPM, длина плана, смены темпа, re-hook

**Что:**

1. В script stage добавить расчёт **фактического spoken WPM** по аудио/TTS-таймингам (слова /
   (длительность минус паузы >600 мс)), а не по словcount/хронометражу. Стартовая рабочая вилка
   для корпоративной документалки — 130–165 WPM (английские данные; для RU — откалибровать на
   первых 2–3 выпусках), с замедлением на именах/датах/числах.
2. В edit/QA добавить `pacing_report` в JSON QA и review_focus:
   - `shots_per_minute`, `median_shot_seconds`, `share_shots_1_5s`;
   - `tempo_changes_first_60s` ≥ 3 (смена длины планов/темпа музыки/звука/визуального движка);
   - `rehook_present_at_40pct` (10–20-секундный re-hook со сменой визуала/музыки);
   - для короткого формата — ориентир медианы плана 3–4 с и 12–15 планов/мин как цель, а не
     догма; для длинного — не хуже типичного киношного ~4 с/план без однообразия.
3. В `skills/pipelines/explainer/edit-director.md` прописать, как чинить метрики: менять длину
   плана, движение камеры, музыку, а не просто ускорять склейки.

**Где (предложение):** `scripts/qa_check.py` (или новый `scripts/pacing_report.py`),
`pipeline_defs/corporate-falls.yaml` (edit review), `skills/pipelines/explainer/edit-director.md`,
`skills/pipelines/explainer/script-director.md`.

**Как проверить:**

- QA-отчёт содержит `pacing_report` с полями выше; метрики считаются из финального `edit_decisions`
  и/или аудио; на первых 2–3 пилотах — режим `warn`, после калибровки — `block` для
  `tempo_changes_first_60s < 3` и `rehook_present_at_40pct=false`;
- script review показывает WPM-диапазон и флаги «плоского» темпа.

**Зачем:**

- WPM: медиана 179 по 50 видео, ~165 у 12 narrated documentary/explainer (141–189):
  [Umbrella Creators](https://umbrellacreators.com/blog/how-fast-should-you-talk-in-youtube-videos);
  длинные history-документалки медленнее (108 WPM): [YouTubeScribe](https://youtubescribe.com/blog/words-per-minute-on-youtube);
  разброс по жанрам и важность вариативности: [Vaatic](https://vaatic.com/blog/youtube-faceless-documentary-voiceover-pacing-wpm-por-genero).
- Длина плана: ~4 с в типичном современном фильме, 12,6–16,1 плана/мин:
  [Stephen Follows](https://stephenfollows.com/p/how-many-shots-are-in-the-average); 551 short shot:
  медиана 3 с, 76% в 1–5 с, 8% >8 с: [Story2Board](https://story2board.com/blog/shot-timing-data-551-films).
  Наш внутренний замер современной документалки: медиана 3,0 с, 14,7 плана/мин
  (`samples/references/climate-tipping-points-2024_profile.json`).
- 3 смены темпа в первую минуту: [JHagueMedia](https://jhaguemedia.com/blog/how-to-edit-a-youtube-documentary).
- Re-hook на 40%: [Asendify](https://www.asendify.co/blog/how-to-improve-documentary-video-retention).

---

## 4. Sound-first план и «бюджет тишины»

**Что:** до монтажа требовать `sound_plan` (в proposal или edit_decisions):

- музыкальная арка по битам (rise / peak / fall), выбранная **до** графики и склеек;
- три слоя: music bed + ambience/room tone + foley/акценты; не более N однотипных whoosh подряд
  (у нас уже есть правило про переходы — расширить на звук);
- ≥3 изменения темпа звука/музыки в первые 30–60 с (вход/снятие/смена на повороте);
- «бюджет тишины»: таймкод-таблица (≥2 осознанных паузы: перед ключевой строкой и после
  раскрытия/пиковой цифры), с указанием, что остаётся в тишине (room tone/эмбиент), а не цифровой
  ноль;
- в `styles/corporate-falls.yaml` (`audio.hero_moment_voice_shift`, `transition_voice_shift`)
  добавить конкретные длительности/сценарии применения и запрет на «dead silence» без room tone.

**Где (предложение):** `skills/pipelines/explainer/edit-director.md`,
`skills/pipelines/explainer/compose-director.md`, `styles/corporate-falls.yaml` (quality_rules),
`schemas/artifacts/edit_decisions.schema.json` (optional `sound_plan`).

**Как проверить:**

- edit_decisions содержит `sound_plan.events` (таймкод, тип, что происходит с музыкой/эмбиентом) и
  `silence_budget` (таймкод, зачем пауза, что звучит);
- QA/ревьюер проверяет: нет «цифровой тишины» под речью; голос не конфликтует с музыкой; паузы
  привязаны к смысловым точкам; хотя бы 2 паузы и 3 звуковых сдвига в первой минуте.

**Зачем:**

- Музыка первой, «звук — это торт» (bed + ambience + foley + accents), пример трёх смен звука за
  32 с: [JHagueMedia](https://jhaguemedia.com/blog/how-to-edit-a-youtube-documentary).
- Тишина как знак препинания, важная строка → длиннее пауза, вместо dead silence — room tone:
  [NoorLoops](https://noorloops.com/en/blog/using-silence-as-an-editing-tool);
  пауза до/после ключевой строки и снятие музыки на предложение:
  [Magickvid](https://www.magickvid.com/blog/how-documentary-editors-pace-a-story);
  пороги 0,75 с / 0,15 с для talking head и правило «слушать каждую паузу >1 с»:
  [Umbrella Creators](https://umbrellacreators.com/blog/how-to-fix-dead-air-in-youtube-videos).
- Пауза — не обязательно тишина; резкое вырезание хезитаций может менять смысл:
  [Pro Gear DB](https://new-cinema.com/en/glossary/filmmaking/directing-the-pause).

---

## 5. Анти-слоп линтер сценария и визуала

**Что:**

1. Добавить в `docs/NICHE_corporate-falls.md` (анти-слоп чек-лист) и
   `skills/pipelines/explainer/script-director.md` список запрещённых шаблонов:
   - англ.: `in today's video`, `let's dive in`, `delve`, `leverage`, `utilize`, `robust`,
     `cutting-edge`, `tapestry`, `realm`, `paramount`, «this is not X, it's Y», «what most people
     get wrong», «here's what nobody tells you», драма через двоеточие, `-ing`-хвосты;
   - для русского — функциональные аналоги («в этом видео мы разберём», «давайте погрузимся»,
     «вот что никто не говорит», «это не просто X — это Y»), список калибровать на реальных
     сценариях, чтобы не ловить нормальные фразы.
2. Автоматический `script_lint.py` (или расширение `qa_check.py`): считает плотность шаблонных
   фраз, повторяемость первых 20 слов между эпизодами, долю чисел без источника, длину предложений
   и вариативность ритма; выдаёт `slop_risk_report` (warn на старте).
3. Визуальный слоп-фильтр: в `scene_plan` запрещать как дефолт «static stock image + slow zoom»;
   каждый сток/архивный кадр обязан иметь `narrative_job` (что он доказывает/иллюстрирует) или
   использоваться только как короткая атмосферная пауза; визуал должен показывать масштаб
   сравнением, документ — с датой/источником, цифру — графиком, а не дублировать голос текстом.

**Где (предложение):** `docs/NICHE_corporate-falls.md`,
`skills/pipelines/explainer/script-director.md`, `skills/pipelines/explainer/scene-director.md`,
новый `scripts/script_lint.py` (или `scripts/qa_check.py`), `scripts/final_vision_report.py`
(флаг «visuals don't match words» через CLIP/ревью).

**Как проверить:**

- на 2–3 прошлых сценариях линтер не даёт ложных блокировок; на шаблонном тексте — ловит
  ≥80% маркеров;
- в review-чеклисте сценария: нет стоковых открытий, каждое число с источником, есть конкретные
  детали (имена, даты, суммы), ритм предложений варьируется;
- в ревью сцен: ни одной сцены «стоковая картинка + дословный текст голоса» без объяснения.

**Зачем:**

- Маркеры слопа и пустоты: [YTBait](https://ytbait.com/blog/how-to-spot-ai-slop-on-youtube).
- Признаки контент-ферм (повторяемость, синтетический голос, несовпадение картинки и слов,
  отсутствие источников): [DocumentaryTube](https://www.documentarytube.com/blog/youtube-is-drowning-in-ai-slop-channels),
  [SUS IT](https://susit.ai/blog/how-to-spot-ai-content-farm-channels-on-youtube);
  одинаковые первые 20 секунд и статистика без источника: [Prepublish](http://prepublish.ai/blog/how-to-tell-if-youtube-channel-is-ai).
- Политика YouTube об «inauthentic content» и шаблонных слайдшоу без оригинального инсайта:
  [YouTube monetization policy](https://support.google.com/youtube/answer/1311392).
- Что делать вместо: research first, show don't tell, иерархия/фокус/цвет, музыка как партитура,
  3 смены темпа: [JHagueMedia](https://jhaguemedia.com/blog/how-to-edit-a-youtube-documentary);
  смена слайдшоу на разнообразные движения/карты/архив: [Magickvid](https://www.magickvid.com/blog/how-documentary-editors-pace-a-story).

---

## 6. Усилить evidence ledger: независимое подтверждение, спор и второй проверяющий

**Что:**

1. Расширить `schemas/artifacts/claim_record.schema.json`:

   - `corroboration`: массив независимых источников `{url, publisher, source_type, independence_note}`;
   - `contested`: boolean — требует ли утверждение повышенной проверки (спорное/обвинение/ключевая
     цифра);
   - `dispute`: `{has_dispute, opposing_sources[], wording_both_sides, resolution_status}`;
   - `single_source_disclosure`: строка-оговорка, если второго независимого источника нет;
   - `second_checker`: кто независимо перепроверил (человек/агент), дата.

2. В `lib/evidence_ledger.py`:

   - `script_approval_blocked` блокирует `financial`/`causal` claim без источника (как сейчас) **и**
     `contested=true` claim, у которого меньше двух независимых источников или нет
     `single_source_disclosure`;
   - `verification.status == "disputed"` не блокирует, если заполнены `dispute.opposing_sources` и
     `dispute.wording_both_sides`; иначе блокирует;
   - `verification.status == "unverified"` для risky claim блокирует и при наличии URL (сейчас код
     проверяет только наличие source, но не статус — см. `unverified_risky_claims`).
3. В `skills/meta/claim-extraction.md` добавить правило: спорный факт формулировать как «по данным
   X …, Y оспаривает: …», обе версии класть в `dispute.opposing_sources` и выводить на экран
   короткую сноску/двойной источник; для одного источника — явная атрибуция и сужение тезиса.

**Где (предложение):** `schemas/artifacts/claim_record.schema.json`, `lib/evidence_ledger.py`,
`skills/meta/claim-extraction.md`, `skills/pipelines/business-documentary/script-director.md`,
тесты `tests/` на новые правила.

**Как проверить:**

- юнит-тесты: risky claim без источника → block; `contested` с одним источником и без disclosure →
  block; `disputed` с обеими сторонами → allow; `unverified` risky с URL → block;
- на пилоте evidence_ledger показывает по каждому contested claim ≥2 независимых источника или
  disclosure, а в сценарии нет безатрибуционных спорных утверждений.

**Зачем:**

- PBS: как общее правило ≥2 авторитетных независимых источника on the record для спорных
  утверждений: [PBS Standards](https://www.pbs.org/standards/accuracy).
- AFP: минимум два независимых источника в каждом фактчеке + позиция заинтересованной стороны:
  [AFP Fact-Checking Stylebook](https://factcheck.afp.com/afp-fact-checking-stylebook).
- BBC: well sourced, corroborated where possible; неверифицированное атрибутировать; статистику
  проверять по первоисточнику: [BBC Accuracy](https://www.bbc.co.uk/editorialguidelines/guidelines/accuracy),
  [BBC Reporting Statistics (PDF)](https://www.bbc.co.uk/editorialguidelines/documents/reporting-statistics.pdf).
- Документальная практика: master-документ, вторая пара глаз, независимый фактчекер:
  [IDA](https://www.documentary.org/feature/no-spin-zone-how-journalistic-documentaries-check-their-facts).

---

## 7. Матрица лицензий и обязательные поля provenance в asset gate

**Что:**

1. В `lib/license_policy.py` и `skills/pipelines/business-documentary/asset-director.md` закрепить
   матрицу источников (из `docs/research/source-material-guide.md`):
   - `archive.org` — только при подтверждённой лицензии конкретного item; поле «verify per item» =
     unknown → block;
   - Wikimedia Commons — проверять тег лицензии файла; CC BY/BY-SA требуют атрибуцию/SA;
   - Library of Congress — Free to Use set или явный rights statement; NARA — поле Use
     Restriction(s); госсайты вне США — отдельная проверка;
   - пресс-киты с «editorial only» / «no commercial use» → `restricted` для монетизируемого канала,
     пока нет письменного разрешения;
   - Pexels/Pixabay — commercial ok, но проверять отсутствие recognizable people/trademarks и
     сохранять условия;
   - NASA/ESA — особые правила (NASA: no endorsement/logo; ESA: editorial vs CC BY-SA 3.0 IGO).
2. Обязательные поля provenance для каждого ассета: `license`, `license_url`,
   `license_snapshot_path` (скриншот/сохранённая страница), `downloaded_at`, `author`,
   `attribution_text`, `source_item_url`. Для CC BY/BY-SA `attribution_text` обязателен и
   выводится в титрах/описании.
3. `publish_rights_gate` проверяет: unknown/restricted/editorial-only → block; отсутствие
   обязательных полей → block; для share-alike — предупреждение о влиянии на производное
   произведение.

**Где (предложение):** `lib/license_policy.py`,
`skills/pipelines/business-documentary/asset-director.md`,
`schemas/artifacts/asset_manifest.schema.json`, `scripts/business_doc_qa.py`.

**Как проверить:**

- тесты: ассет с `editorial only` → `restricted`; `archive.org` без конкретной лицензии →
  `unknown`; Pexels/Pixabay с `license_url` и `license_snapshot_path` → проходят, но без
  `no_people_no_logo_check` — warn/block по правилу ниши;
- в манифесте каждого финального ассета есть все поля, у CC BY/BY-SA есть `attribution_text`.

**Зачем:**

- Archive.org не гарантирует права и задаёт их per item:
  [IA Rights](https://help.archive.org/help/rights), [IA Terms](https://archive.org/about/terms).
- Wikimedia: только free/PD, commercial + derivatives, атрибуция/SA по лицензии:
  [Commons Licensing](https://commons.wikimedia.org/wiki/Commons:Licensing).
- LOC Free to Use / NARA Use Restriction(s):
  [LOC Free to Use](https://loc.gov/free-to-use/),
  [NARA FAQ](https://www.archives.gov/faqs),
  [NARA Permissions](https://www.archives.gov/research/motion-pictures/permissions).
- Пресс-киты editorial-only и commercial restrictions:
  [Nasdaq](https://www.nasdaq.com/nasdaq-press-kit-terms-and-conditions),
  [Optum](https://www.optum.com/en/newsroom/media-resources/terms-of-use-images-logos.html),
  [Siemens](https://press.siemens.com/global/en/article/press-pictures-copyright),
  [Nordstrom](https://press.nordstrom.com/media-disclaimer).
- Stock: commercial use, но третьи права/логотипы/люди:
  [Pexels Terms](https://www.pexels.com/terms-of-service),
  [Pixabay FAQ](https://pixabay.com/service/faq/).
- NASA/ESA ограничения:
  [NASA guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media),
  [ESA terms](https://www.esa.int/terms-and-conditions/terms-and-conditions-for-images-and-videos),
  [ESA Open Access](https://open.esa.int/image-usage-creative-commons).
- Fair use — защита, а не лицензия; credit не спасает:
  [YouTube Help](https://support.google.com/youtube/answer/9783148),
  [Documentary Filmmakers' Statement](https://cmsimpact.org/code/documentary-filmmakers-statement-of-best-practices-in-fair-use/).

---

## 8. Правило «свой график из сырых данных» и обязательный on-screen источник

**Что:**

1. В `skills/pipelines/explainer/asset-director.md`, `scene-director.md` и
   `styles/corporate-falls.yaml` (`quality_rules`) добавить:
   - по умолчанию брать **числа** из первичного источника (10-K/10-Q/8-K, XBRL, годовой отчёт,
     официальная статистика) и строить собственную 2D-визуализацию в палитре канала;
   - не копировать оригинальный дизайн графика (цвета, иконки, компоновку); скриншот чужого
     графика — только если без него нельзя, с юридической проверкой и минимальным фрагментом;
   - в `scene_plan`/`edit_decisions` для каждой data-сцены обязательны `data_source_url`,
     `source_form` (например, Form 10-K FY2017), `source_period`, `accessed_at`, `own_redraw: bool`;
   - на экране и в описании — короткая строка источника; не использовать печать/логотипы SEC,
     логотипы компаний как элемент графика.
2. В QA или отдельном чек-скрипте проверять наличие `on_screen_credit`/`data_source_url` для
   сцен с цифрами.

**Где (предложение):** `skills/pipelines/explainer/asset-director.md`,
`skills/pipelines/explainer/scene-director.md`, `styles/corporate-falls.yaml`,
`schemas/artifacts/scene_plan.schema.json`, `scripts/qa_check.py`.

**Как проверить:**

- каждая сцена с числом/графиком имеет `data_source_url`, `source_form`, `source_period`,
  `own_redraw`; `own_redraw=false` требует комментария и не может быть по умолчанию;
- визуальный ревьюер подтверждает, что график не является копией оригинального дизайна;
- в `final.mp4`/титрах/описании есть источник и дата обращения.

**Зачем:**

- Факты не защищены копирайтом (*Feist*): [U.S. Copyright Office Compendium §313.3(C)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf),
  [Emory: Copyright for Data](https://libraries.emory.edu/research/copyright/copyright-data).
- Дизайн/выразительное оформление графика может быть защищено; простые функциональные таблицы —
  нет: [University of Michigan](https://guides.lib.umich.edu/copyrightbasics/copyrightability),
  [University of Illinois](https://guides.library.illinois.edu/copyrightreferenceguide/fairuse),
  [Victor Lalli v. Big Red Apple](https://www.courtlistener.com/opinion/563656/victor-lalli-enterprises-inc-by-change-of-name-to-val-publishing).
- SEC EDGAR: public filing content free to access/reuse, но не использовать печать/логотип SEC и
  цитировать SEC: [SEC Webmaster FAQ](https://www.sec.gov/about/webmaster-frequently-asked-questions),
  [SEC Privacy/Dissemination](https://www.sec.gov/privacy).
- Осторожно с третье-сторонними вложениями в filing: [ISDA v. Socratek summary](http://www.pattishall.com/pdf/8-17-10_Copyright_Infringement_in_Edgar_Docs_Blog_Post.pdf),
  [Altss](https://altss.com/blog/public-investment-documents-access-reuse-terms).
- Документы с датой и источником на экране — сильный сторителлинг-приём:
  [Umbrella Creators](https://umbrellacreators.com/blog/how-to-edit-business-and-company-story-videos).

---

## 9. Политика B-roll/архива: narrative job, нейтральный фильтр, тайминги

**Что:**

1. В `skills/pipelines/business-documentary/asset-director.md` и
   `docs/NICHE_corporate-falls.md` добавить обязательное поле для каждого сток/архивного кадра:
   `narrative_job` (какой тезис/сцену он обслуживает) и `is_atmosphere_only: bool`.
   Атмосферные кадры без доказательной функции — только как короткие переходы/дыхание, не более
   ~15–20% хронометража (стартовый порог для калибровки).
2. Формализовать нейтральный фильтр: `no_closeup_person`, `no_prominent_logo`,
   `no_political_symbols`, `license_allows_commercial`, `manual_review_status`; без всех `true`
   ассет не попадает в монтаж. Ручное решение фиксируется в `source_media_review` notes.
3. Тайминг-ориентир: типичный план 2–5 с (медиана ~3 с), не более 8 с без смены визуального
   фокуса (уже есть в style quality_rules); не более N однотипных планов подряд; для
   короткого формата — не менее 12–15 планов/мин (цель, не блокер на первом пилоте).

**Где (предложение):** `skills/pipelines/business-documentary/asset-director.md`,
`skills/pipelines/explainer/scene-director.md`, `docs/NICHE_corporate-falls.md`,
`schemas/artifacts/source_media_review.schema.json`, `scripts/qa_check.py`.

**Как проверить:**

- в `asset_manifest`/`scene_plan` у каждого кадра заполнены `narrative_job` и флаги фильтра;
- QA считает долю atmosphere-only и длину планов, флагирует превышения;
- ручной ревьюер подтверждает отсутствие узнаваемых лиц/логотипов; спорные кадры отклоняются.

**Зачем:**

- Внутреннее правило ниши: без реальных фото/портретов людей и копий логотипов, ручной просмотр
  каждого кандидата: `docs/NICHE_corporate-falls.md`, `lib/source_media_review.py`.
- Лицензия стока не отменяет права третьих лиц:
  [Pexels Terms](https://www.pexels.com/terms-of-service),
  [Pixabay FAQ](https://pixabay.com/service/faq/).
- У каждого archive shot/B-roll должна быть работа; иначе это визуальный шум:
  [Asendify](https://www.asendify.co/blog/how-to-improve-documentary-video-retention),
  [Onira: structure](https://onira.studio/guides/documentary-storytelling-structure).
- Длина плана: [Stephen Follows](https://stephenfollows.com/p/how-many-shots-are-in-the-average),
  [Story2Board](https://story2board.com/blog/shot-timing-data-551-films); 3 смены темпа:
  [JHagueMedia](https://jhaguemedia.com/blog/how-to-edit-a-youtube-documentary).

---

## 10. Контракт «визуальное доказательство» и show-don't-tell для сцены

**Что:**

1. В `scene_plan` для каждой сцены добавить поля:
   - `focal_point` (что зритель видит первым; держать в одной трети кадра между склейками);
   - `visual_evidence` (конкретный объект/сравнение/график/документ/метафора, которая несёт тезис);
   - `vo_duplication: bool` — запрещён `true` без обоснования (текст на экране не должен дословно
     повторять закадровый голос);
   - `color_role` — какой из 3 ролей (primary/secondary/accent) работает в сцене;
   - `visual_engine` из существующей квоты (`diagram`, `abstract_2d`, `kinetic_type`, `comparison`,
     `archival`).
2. В `skills/pipelines/explainer/scene-director.md` и `styles/corporate-falls.yaml`
   (`quality_rules`) добавить проверку: сцена отклоняется, если её единственный визуал — стоковая
   картинка/слайд с медленным зумом + дословный текст голоса; предпочтение — сравнение масштабов,
   датированный документ/заголовок, график из данных, авторская 2D-метафора.
3. В `skills/pipelines/explainer/proposal-director.md` (distinctness review) добавить вопрос:
   «какая сцена этого выпуска могла бы быть в любом другом выпуске канала?» — если да, переделать
   (уже есть общий distinctness-вопрос, расширить на сцену/визуальный движок).

**Где (предложение):** `schemas/artifacts/scene_plan.schema.json`,
`skills/pipelines/explainer/scene-director.md`, `pipeline_defs/corporate-falls.yaml` (scene_plan
review_focus), `styles/corporate-falls.yaml` (`quality_rules`).

**Как проверить:**

- scene_plan валидируется с новыми полями; ревьюер выборочно проверяет 3–5 сцен;
- нет сцены с `vo_duplication=true` без комментария; в каждой сцене есть `visual_evidence` и
  `focal_point`;
- визуальная квота и запрет >8 с без смены фокуса продолжают выполняться.

**Зачем:**

- Show, don't tell; иерархия/фокус/сетка; 1 primary + 1 secondary + 1 accent; фокус в одной трети
  кадра между склейками: [JHagueMedia](https://jhaguemedia.com/blog/how-to-edit-a-youtube-documentary).
- Чередование доказательства/масштаба/человеческой детали; реконструкции помечать; финал —
  последствие: [Onira: structure](https://onira.studio/guides/documentary-storytelling-structure).
- Документы/заголовки с датой и источником, сравнения и таймлайн-бар:
  [Umbrella Creators](https://umbrellacreators.com/blog/how-to-edit-business-and-company-story-videos).
- «Слайдшоу с медленным зумом» — типичный признак шаблонного/ИИ-контента:
  [Prepublish](http://prepublish.ai/blog/how-to-tell-if-youtube-channel-is-ai),
  [YTBait](https://ytbait.com/blog/how-to-spot-ai-slop-on-youtube);
  альтернатива — разнообразные движения/карты/архив:
  [Magickvid](https://www.magickvid.com/blog/how-documentary-editors-pace-a-story).

---

## Приоритет для следующего `/goal` (рекомендация автора исследования)

1. **P1:** №1 (хук/central question), №2 (rise-and-fall beats), №6 (фактчек-гейт), №7 (лицензии) —
   дают наибольший прирост достоверности и удержания при малом риске.
2. **P2:** №3 (pacing report), №4 (sound plan), №5 (анти-слоп линтер), №8 (свои графики).
3. **P3:** №9 (B-roll политика), №10 (визуальное доказательство) — требуют ручной калибровки на
   пилотах, чтобы не получить ложные блокировки.

**Ничего из перечисленного не применено.** Файлы `pipeline_defs/`, `skills/`, `styles/`,
`schemas/`, `lib/`, `scripts/` не изменялись в рамках этого исследования (кроме новых файлов в
`docs/research/`, `GOAL_DOC_RESEARCH.md` и записи в `docs/PROGRESS.md`).
