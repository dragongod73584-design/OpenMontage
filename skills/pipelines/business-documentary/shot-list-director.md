# Shot List Director — business-documentary

## Goal

Разбить сценарий на фразы и составить shot list: для каждого бита — кадр, план/движение камеры, 2–3 поисковых запроса и источники. Кадр должен соответствовать именно этой фразе.

## Per beat (обязательные поля)

| Поле | Значение |
|------|----------|
| `beat_id` | id фразы (соответствует section id + порядок) |
| `phrase` | текст фразы (или диапазон слов) |
| `start` / `end` | тайминг из сценария (если уже известен) |
| `shot` | что видим: описание кадра |
| `shot_size` | wide / medium / closeup / macro / archival / graphic |
| `camera` | static / pan-left / pan-right / tilt / zoom-in / zoom-out / handheld / parallax |
| `queries` | 2–3 коротких поисковых запроса |
| `sources` | предпочтительные источники (archive_org, wikimedia, loc, nara, company_press, pexels, ...) |
| `visual_type` | real_video / archive_photo / document / 2d_animation / chart |
| `gap` | true, если кадр может не найтись (и что тогда честно показать) |

## Rules

1. **Каждая фраза покрыта** минимум одним битом; длинные фразы могут дробиться на несколько кадров.
2. **Не more real than needed, не less than planned.** Ориентир: 60–70% хронометража — real_video.
3. **2D-анимация и графики только там, где объясняют** бизнес-модель, деньги, конкуренцию, цепочку поставок или решение.
4. **Разнообразие планов:** не 5 wide подряд; чередуй archival/closeup/macro/graphic.
5. **Гэп не замещается молча:** если кадра по теме нет, `gap: true` + описание, что показать (документ, карта, схема), и это подтверждает человек.
6. **Не использовать узнаваемых лиц крупным планом и чужие логотипы** в описании кадра.

## Output (shot_list)

```yaml
version: "1.0"
metadata:
  project_id: ...
  real_footage_target: 0.65
beats:
  - beat_id: b-001
    phrase: "..."
    start: 0
    end: 6.5
    shot: "витрина универмага 1960-х, общий план"
    shot_size: wide
    camera: pan-right
    queries: ["department store 1960s", "retail storefront vintage", "shopping mall interior 1970"]
    sources: ["archive_org", "wikimedia"]
    visual_type: real_video
    gap: false
```

## Quality bar

- Валидация: `lib/shot_list.py` (`validate_shot_list`) — обязательные поля, покрытие фраз, доля real_video.
- Отчёт: сколько битов, сколько gap, ожидаемая доля real_video.
