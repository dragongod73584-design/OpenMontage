# Idea Director — business-documentary

## Goal

Превратить запрос в бриф: одна тема, один бизнес-вопрос, понятная длительность и план источников.

## Checks

- Тема — ОДНА компания/отрасль/решение с публичным документальным следом (filing, пресс-релизы, архивная хроника, суды).
- Бизнес-вопрос сформулирован явно: «как компания зарабатывала и где деньги исчезли?» (модель, деньги, конкуренция, цепочка поставок, решения).
- Длительность 20–40 минут, платформа указана.
- Есть план источников: какие архивы (Internet Archive/Prelinger, Wikimedia, LOC, NARA при настройке), press/IR-страницы, филинги, отчёты.
- Есть начальное понимание, какие реальные видео вообще существуют по теме (архивная хроника, реклама, заводы, магазины) — иначе тема будет «слайд-шоу».
- Этическая рамка: без узнаваемых лиц крупным планом, без чужих логотипов.

## Output (brief)

```yaml
brief:
  topic_id: ...
  title: ...
  language: ru
  duration: 30m
  format: yt
  niche: corporate-falls
  metadata:
    business_question: "..."
    source_plan: ["archive.org/Prelinger", "Wikimedia Commons", "SEC filings", "company IR page"]
    real_footage_expectation: "high|medium|low"
```

## Runtime selection (governance)

На этом этапе фиксируется `render_runtime` (`remotion | hyperframes | ffmpeg`) и
`renderer_family`. Если на машине доступны оба рантайма (Remotion и HyperFrames),
агент ОБЯЗАН **Present Both** пользователю с плюсами/минусами для этого фильма, а
выбор записывается решением `render_runtime_selection` в `decision_log`
(оба варианта в `options_considered`). Молчаливый дефолт на Remotion запрещён.

## Quality bar

Не пропускать бриф, если:
- нет бизнес-вопроса,
- нет плана источников,
- ожидание реальных кадров «low» и нет объяснения, чем это компенсируется (документы, анимация) с согласием человека.
