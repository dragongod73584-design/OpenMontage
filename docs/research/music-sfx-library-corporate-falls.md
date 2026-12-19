# Музыка и SFX для corporate-falls: проверенный плейлист для YouTube

Дата проверки ссылок: **2026-12-19 (UTC)**. Ветка: `track/music-sfx-library`.
Назначение: фоновая музыка и звуковые эффекты для документальной серии
`corporate-falls` (аналитический, не обвинительный тон; YouTube-монтаж
2–8 минут, закадровый голос + цифры/графики).

Собрано: **14 треков**. Ссылки на музыку, страницы источников и лицензий
проверены в дату выше и отвечают **HTTP 200**.
Изменён только этот файл; секреты и ключи в документ не добавлялись.

## 0. Быстрый итог

| Пул | Количество | Источник | Лицензия | Атрибуция | Ограничения для YouTube-документалки |
|---|---:|---|---|---|---|
| Музыка | 8 | [Mixkit Music](https://mixkit.co/free-stock-music/) | [Mixkit Stock Music Free License](https://mixkit.co/license/#musicFree) | Не требуется | Разрешены YouTube, соцсети, онлайн-реклама, подкасты; нельзя использовать в CD/DVD, ТВ/радио, видеоиграх, делать ремикс/музыкальный релиз и регистрировать в rights management. |
| Музыка | 6 | [Incompetech / Kevin MacLeod](https://incompetech.com/music/royalty-free/music.html) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | **Да**, точный текст в §2.3 | Коммерческое использование и YouTube разрешены при наличии атрибуции; при Content ID claim сначала добавить кредит в описание, затем оспорить по [инструкции Incompetech](https://incompetech.com/music/royalty-free/youtube-contentid.html). |
| SFX | 15 | [Mixkit Sound Effects](https://mixkit.co/free-sound-effects/) | [Mixkit Sound Effects Free License](https://mixkit.co/license/#sfxFree) | Не требуется | Разрешены YouTube, коммерческие проекты, фильмы, презентации; нельзя перераспространять сам звук отдельно как сток/шаблон. |

### Почему в проверенном списке нет строк из YouTube Audio Library и Pixabay Music

- **YouTube Audio Library** доступна только внутри YouTube Studio после входа в
  аккаунт; публичных стабильных URL отдельных треков нет, поэтому включить их
  в таблицу с проверяемыми прямыми ссылками нельзя. Справка платформы:
  [support.google.com/youtube/answer/3376882](https://support.google.com/youtube/answer/3376882)
  (проверено 2026-12-19, HTTP 200). При ручном выборе в Studio фильтровать по
  «Attribution not required» или копировать готовый кредит для треков с
  обязательной атрибуцией.
- **Pixabay Music** на 2026-12-19 отдавал автоматическому клиенту HTTP 403 на
  страницы музыки, поэтому ни один трек не включён без фактической проверки
  ссылки. Если добавлять позже — проверять лицензию конкретного трека
  (Pixabay Content License) и дату проверки отдельно.

## 1. Правила отбора для тона «аналитическая документалка»

- Только инструментал без вокала/лирики, чтобы не конкурировать с закадровым
  голосом.
- Настроение: сдержанное, рефлексивное, суспенс/атмосфера/документальный
  андерскоринг. Не брать агрессивные, победные, злорадные или «обвинительные»
  треки, а также трейлерные хиты с постоянными ударами.
- Темп: преимущественно медленный/средний (60–100 BPM), ровная динамика, без
  резких дропов; для эмбиента допустим темп без явного бита.
- Один трек — одна смысловая функция (контекст, подъём, анализ, падение,
  вывод), чтобы музыка не подменяла факты эмоциональной оценкой.

## 2. Плейлист фоновой музыки — 14 треков

### 2.1 Mixkit Music — 8 треков (атрибуция не требуется)

Лицензия для всех строк: [Mixkit Stock Music Free License](https://mixkit.co/license/#musicFree)
(модальное окно лицензии: [musicFree](https://mixkit.co/license/modal/musicFree/),
обе ссылки проверены 2026-12-19, HTTP 200). Авторство и метаданные взяты со
страниц категорий Mixkit; длительность сверена через `ffprobe` по прямому MP3.
Темп для Mixkit указан ориентировочно (в каталоге BPM не публикуется): оценка
по аудиоанализу и характеру трека.

| # | Трек (длительность) | Автор | Источник (страница) | Прямая ссылка | Лицензия | Атрибуция | Настроение / темп | Проверено |
|---:|---|---|---|---|---|---|---|---|
| M1 | Silent Descent (2:40) | Eugenio Mininni | [Mixkit: Reflective](https://mixkit.co/free-stock-music/mood/reflective/) | [MP3](https://assets.mixkit.co/music/614/614.mp3) | Mixkit Stock Music Free License | Не требуется | Рефлексивное, сдержанно-драматичное, Film Score; медленно-средний темп, плавное нарастание | 2026-12-19, HTTP 200 |
| M2 | Piano Reflections (3:19) | Ahjay Stelino | [Mixkit: Reflective](https://mixkit.co/free-stock-music/mood/reflective/) | [MP3](https://assets.mixkit.co/music/22/22.mp3) | Mixkit Stock Music Free License | Не требуется | Спокойное, рефлексивное, Corporate Music; медленный (~60 BPM), сольное фортепиано | 2026-12-19, HTTP 200 |
| M3 | Vastness (3:50) | Andrew Ev | [Mixkit: Reflective](https://mixkit.co/free-stock-music/mood/reflective/) | [MP3](https://assets.mixkit.co/music/184/184.mp3) | Mixkit Stock Music Free License | Не требуется | Просторное, созерцательное, Ambient; очень медленный (~60 BPM), эмбиент без ударных | 2026-12-19, HTTP 200 |
| M4 | Echoes (3:46) | Andrew Ev | [Mixkit: Documentary](https://mixkit.co/free-stock-music/tag/documentary/) | [MP3](https://assets.mixkit.co/music/188/188.mp3) | Mixkit Stock Music Free License | Не требуется | Атмосферное, с оттенком напряжения, Atmospheres; медленно-средний (~90 BPM), эмбиент-пульс | 2026-12-19, HTTP 200 |
| M5 | Fallen (Asper) (4:55) | Eugenio Mininni | [Mixkit: Serious](https://mixkit.co/free-stock-music/mood/serious/) | [MP3](https://assets.mixkit.co/music/565/565.mp3) | Mixkit Stock Music Free License | Не требуется | Серьёзное, суспенс без истерики, Atmospheres; медленный (~57 BPM), тёмная подложка | 2026-12-19, HTTP 200 |
| M6 | Fragments Of Bangkok (5:00) | Eugenio Mininni | [Mixkit: Suspenseful](https://mixkit.co/free-stock-music/mood/suspenseful/) | [MP3](https://assets.mixkit.co/music/625/625.mp3) | Mixkit Stock Music Free License | Не требуется | Исследовательское напряжение, урбан-нуар, Film Score; медленный (~56 BPM), кинематографичная подложка | 2026-12-19, HTTP 200 |
| M7 | Selpan (3:14) | Eugenio Mininni | [Mixkit: Documentary](https://mixkit.co/free-stock-music/tag/documentary/) | [MP3](https://assets.mixkit.co/music/612/612.mp3) | Mixkit Stock Music Free License | Не требуется | Нейтрально-документальное, дроновое, Drone Music; без явного бита, медленное развитие | 2026-12-19, HTTP 200 |
| M8 | Staring at the Night Sky (2:22) | Alejandro Magaña (A. M.) | [Mixkit: Documentary](https://mixkit.co/free-stock-music/tag/documentary/) | [MP3](https://assets.mixkit.co/music/168/168.mp3) | Mixkit Stock Music Free License | Не требуется | Созерцательное, ночное, чуть меланхоличное, Film Score; медленный (~60 BPM), плавные пэды/фортепиано | 2026-12-19, HTTP 200 |

### 2.2 Incompetech / Kevin MacLeod — 6 треков (CC BY 4.0)

Лицензия для всех строк: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
(проверено 2026-12-19, HTTP 200). Метаданные (BPM, feel, длительность, ISRC)
взяты из официального каталога [pieces.json](https://incompetech.com/music/royalty-free/pieces.json)
и страницы [Music by Kevin MacLeod](https://incompetech.com/music/royalty-free/music.html)
(проверены 2026-12-19, HTTP 200). **Атрибуция обязательна**; готовый текст для
каждого трека — в §2.3.

| # | Трек (длительность) | Автор | Источник (страница) | Прямая ссылка | Лицензия | Атрибуция | Настроение / темп | Проверено |
|---:|---|---|---|---|---|---|---|---|
| I1 | Immersed (4:09, ISRC USUAN1600010) | Kevin MacLeod | [Incompetech](https://incompetech.com/music/royalty-free/music.html) | [MP3](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Immersed.mp3) | CC BY 4.0 | **Да** — «Immersed» Kevin MacLeod (incompetech.com), CC BY 4.0; полный текст в §2.3 | Calming, Mystical, Relaxed, Somber; минималистичный дрон/пэды; **64 BPM** | 2026-12-19, HTTP 200 |
| I2 | Disquiet (3:05, ISRC USUAN1500036) | Kevin MacLeod | [Incompetech](https://incompetech.com/music/royalty-free/music.html) | [MP3](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Disquiet.mp3) | CC BY 4.0 | **Да** — «Disquiet» Kevin MacLeod (incompetech.com), CC BY 4.0; полный текст в §2.3 | Somber, Calming; сольное фортепиано, тихая тревога и надежда; **70 BPM** | 2026-12-19, HTTP 200 |
| I3 | Stay the Course (4:32, ISRC USUAN1900018) | Kevin MacLeod | [Incompetech](https://incompetech.com/music/royalty-free/music.html) | [MP3](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Stay%20the%20Course.mp3) | CC BY 4.0 | **Да** — «Stay the Course» Kevin MacLeod (incompetech.com), CC BY 4.0; полный текст в §2.3 | Suspenseful, Dark, Calming; низкий пульсирующий румбл, нагнетание без агрессии; **60 BPM** | 2026-12-19, HTTP 200 |
| I4 | Envision (1:25, ISRC USUAN1900000) | Kevin MacLeod | [Incompetech](https://incompetech.com/music/royalty-free/music.html) | [MP3](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Envision.mp3) | CC BY 4.0 | **Да** — «Envision» Kevin MacLeod (incompetech.com), CC BY 4.0; полный текст в §2.3 | Calming, Grooving, Mysterious; разгадка/расследование, короткая synth/guitar тема; **99 BPM** | 2026-12-19, HTTP 200 |
| I5 | Floating Cities (3:04, ISRC USUAN1600018) | Kevin MacLeod | [Incompetech](https://incompetech.com/music/royalty-free/music.html) | [MP3](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Floating%20Cities.mp3) | CC BY 4.0 | **Да** — «Floating Cities» Kevin MacLeod (incompetech.com), CC BY 4.0; полный текст в §2.3 | Somber, Relaxed, Mystical, Calming; синтезаторный эмбиент для контекста/хроники; **120 BPM** (ощущается как полутемп ~60) | 2026-12-19, HTTP 200 |
| I6 | Dreams Become Real (6:50, ISRC USUAN1500027) | Kevin MacLeod | [Incompetech](https://incompetech.com/music/royalty-free/music.html) | [MP3](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Dreams%20Become%20Real.mp3) | CC BY 4.0 | **Да** — «Dreams Become Real» Kevin MacLeod (incompetech.com), CC BY 4.0; полный текст в §2.3 | Calming, Somber; мечтательное фортепиано + синтезаторы для финала/послевкусия; **60 BPM** | 2026-12-19, HTTP 200 |

### 2.3 Готовый текст атрибуции для Incompetech (вставлять в описание YouTube)

Формат взят со страницы лицензий и каталога Incompetech. Для каждого трека
вставлять соответствующий блок целиком (можно в конец описания видео или в
раздел «Музыка»):

**I1 — Immersed**
```text
"Immersed" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/
```

**I2 — Disquiet**
```text
"Disquiet" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/
```

**I3 — Stay the Course**
```text
"Stay the Course" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/
```

**I4 — Envision**
```text
"Envision" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/
```

**I5 — Floating Cities**
```text
"Floating Cities" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/
```

**I6 — Dreams Become Real**
```text
"Dreams Become Real" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/
```

Альтернативная короткая строка для описания (пример для I1):
`Music: Immersed by Kevin MacLeod (incompetech.com), Licensed under Creative Commons: By Attribution 4.0`.
При этом полный блок выше надёжнее для проверки лицензии.

### 2.4 Как расставлять треки по структуре «подъём → пик → падение → урок»

- **Вступление/контекст:** I1 Immersed или M2 Piano Reflections — нейтрально,
  без оценки.
- **Подъём/рост:** I5 Floating Cities, I4 Envision — движение и любопытство,
  не победный пафос.
- **Пик/анализ:** M4 Echoes, I3 Stay the Course, M6 Fragments Of Bangkok —
  суспенс для цифр и причинных связей.
- **Падение/последствия:** M5 Fallen (Asper), M7 Selpan, M1 Silent Descent —
  тёмнее, но без злорадства и агрессии.
- **Вывод/урок:** I6 Dreams Become Real, M8 Staring at the Night Sky,
  M3 Vastness — спокойное послевкусие.

Не ставить два трека с явным битом встык без паузы/перехода; под голосом
держать музыку тише (см. §4), чтобы цифры и формулировки читались как
аналитика, а не как обвинительная речь.
