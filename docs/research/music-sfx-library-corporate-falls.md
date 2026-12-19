# Музыка и SFX для corporate-falls: проверенный плейлист для YouTube

Дата проверки ссылок: **2026-12-19 (UTC)**. Ветка: `track/music-sfx-library`.
Назначение: фоновая музыка и звуковые эффекты для документальной серии
`corporate-falls` (аналитический, не обвинительный тон; YouTube-монтаж
2–8 минут, закадровый голос + цифры/графики).

Собрано: **14 треков** и **15 звуковых эффектов**. Все прямые медиа-ссылки,
страницы источников и лицензий проверены в дату выше и отвечают **HTTP 200**.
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

## 3. Звуковые эффекты — 15 SFX

Все эффекты — из [Mixkit Sound Effects](https://mixkit.co/free-sound-effects/),
лицензия [Mixkit Sound Effects Free License](https://mixkit.co/license/#sfxFree)
([модальное окно](https://mixkit.co/license/modal/sfxFree/), проверено
2026-12-19, HTTP 200). **Атрибуция не требуется.** Прямые ссылки ведут на
оригинальные WAV/MP3 файлы (не preview): для S7 на странице загрузки отдаётся
MP3, для остальных — WAV; длительности сверены через `ffprobe`.

| # | Название (длительность) | Группа / применение | Источник (страница) | Прямая ссылка | Лицензия | Атрибуция | Характер / как использовать | Проверено |
|---:|---|---|---|---|---|---|---|---|
| S1 | Cinematic whoosh fast transition (1.33 с) | Переход | [Mixkit: Whoosh](https://mixkit.co/free-sound-effects/whoosh/) | [WAV](https://assets.mixkit.co/active_storage/sfx/1492/1492.wav) | Mixkit SFX Free License | Не требуется | Быстрый whoosh для смены сцены/карточки; старт за 10–20 мс до визуального среза, уровень −18…−12 dB | 2026-12-19, HTTP 200 `audio/wav` |
| S2 | Fast whoosh transition (1.76 с) | Переход | [Mixkit: Whoosh](https://mixkit.co/free-sound-effects/whoosh/) | [WAV](https://assets.mixkit.co/active_storage/sfx/1490/1490.wav) | Mixkit SFX Free License | Не требуется | Короткий нейтральный whoosh для перехода между тезисами; не ставить подряд с S1 | 2026-12-19, HTTP 200 `audio/wav` |
| S3 | Transition windy swoosh (3.20 с) | Переход | [Mixkit: Transition](https://mixkit.co/free-sound-effects/transition/) | [WAV](https://assets.mixkit.co/active_storage/sfx/1474/1474.wav) | Mixkit SFX Free License | Не требуется | Воздушный свист для смены главы/периода; хорошо ложится на смену эпохи в хронологии | 2026-12-19, HTTP 200 `audio/wav` |
| S4 | Cinematic tunnel reverb woosh (6.75 с) | Переход | [Mixkit: Whoosh](https://mixkit.co/free-sound-effects/whoosh/) | [WAV](https://assets.mixkit.co/active_storage/sfx/1486/1486.wav) | Mixkit SFX Free License | Не требуется | Глубокий реверб-переход для смены темы или «провала в детали»; использовать редко, на ключевых поворотах | 2026-12-19, HTTP 200 `audio/wav` |
| S5 | Cinematic trailer riser (2.57 с) | Акцент на цифре | [Mixkit: Cinematic](https://mixkit.co/free-sound-effects/cinematic/) | [WAV](https://assets.mixkit.co/active_storage/sfx/790/790.wav) | Mixkit SFX Free License | Не требуется | Короткий райзер перед появлением ключевой цифры/заголовка; пик совместить с появлением числа | 2026-12-19, HTTP 200 `audio/wav` |
| S6 | Cinematic synth riser (9.34 с) | Акцент на цифре | [Mixkit: Riser](https://mixkit.co/free-sound-effects/riser/) | [WAV](https://assets.mixkit.co/active_storage/sfx/645/645.wav) | Mixkit SFX Free License | Не требуется | Длинный синт-райзер под вывод/подготовку графика; не чаще одного раза на сцену, иначе появляется трейлерный тон | 2026-12-19, HTTP 200 `audio/wav` |
| S7 | Big cinematic impact (7.94 с) | Акцент на цифре | [Mixkit: Cinematic](https://mixkit.co/free-sound-effects/cinematic/) | [MP3](https://assets.mixkit.co/active_storage/sfx/788/788.mp3) | Mixkit SFX Free License | Не требуется | Крупный импакт на самом важном числе; для аналитического тона приглушать на 3–6 dB и не ставить на каждую цифру | 2026-12-19, HTTP 200 |
| S8 | Drum deep impact (5.50 с) | Акцент на цифре | [Mixkit: Cinematic](https://mixkit.co/free-sound-effects/cinematic/) | [WAV](https://assets.mixkit.co/active_storage/sfx/563/563.wav) | Mixkit SFX Free License | Не требуется | Глухой барабанный акцент для «падения» показателя или итогового вывода; альтернатива S7 без лишнего пафоса | 2026-12-19, HTTP 200 `audio/wav` |
| S9 | Clock ticker single (0.85 с) | Акцент на цифре | [Mixkit: Clock](https://mixkit.co/free-sound-effects/clock/) | [WAV](https://assets.mixkit.co/active_storage/sfx/1061/1061.wav) | Mixkit SFX Free License | Не требуется | Одиночный тик для таймлайна, даты или шага счётчика; ставить на границы периода | 2026-12-19, HTTP 200 `audio/wav` |
| S10 | Ticking counter (6.53 с) | Акцент на цифре | [Mixkit: Counter](https://mixkit.co/free-sound-effects/counter/) | [WAV](https://assets.mixkit.co/active_storage/sfx/1053/1053.wav) | Mixkit SFX Free License | Не требуется | Тикающий счётчик под count-up анимацию; подрезать по длительности анимации и не перекрывать голос | 2026-12-19, HTTP 200 `audio/wav` |
| S11 | Typewriter soft click (0.22 с) | Акцент на цифре | [Mixkit: Typewriter](https://mixkit.co/free-sound-effects/typewriter/) | [WAV](https://assets.mixkit.co/active_storage/sfx/1125/1125.wav) | Mixkit SFX Free License | Не требуется | Деликатный клик для посимвольного появления числа/термина; уровень −20…−15 dB, не на каждый символ | 2026-12-19, HTTP 200 `audio/wav` |
| S12 | Reverse cinematic impact trailer (10.08 с) | Акцент на цифре | [Mixkit: Cinematic](https://mixkit.co/free-sound-effects/cinematic/) | [WAV](https://assets.mixkit.co/active_storage/sfx/784/784.wav) | Mixkit SFX Free License | Не требуется | Обратный свелл перед ревилом/сравнением «до/после»; 2–3 с хвоста можно обрезать, чтобы не растягивать сцену | 2026-12-19, HTTP 200 `audio/wav` |
| S13 | Dark cinematic room tone (1:15) | Тишина / duck-пауза | [Mixkit: Room Tone](https://mixkit.co/free-sound-effects/room-tone/) | [WAV](https://assets.mixkit.co/active_storage/sfx/3081/3081.wav) | Mixkit SFX Free License | Не требуется | Тёмный room tone для заполнения пауз и «вырезанной» музыки; ставить на −42…−48 dBFS с фейдами 100–200 мс вместо цифрового нуля | 2026-12-19, HTTP 200 `audio/wav` |
| S14 | Cinematic room tone loop (12.38 с) | Тишина / duck-пауза | [Mixkit: Room Tone](https://mixkit.co/free-sound-effects/room-tone/) | [WAV](https://assets.mixkit.co/active_storage/sfx/3199/3199.wav) | Mixkit SFX Free License | Не требуется | Короткий луп room tone для паузы под голосом или паузы перед цифрой; стыковать с кроссфейдом 100–200 мс | 2026-12-19, HTTP 200 `audio/wav` |
| S15 | Vinyl stop fast scratch (3.73 с) | Тишина / duck-пауза | [Mixkit: Stop](https://mixkit.co/free-sound-effects/stop/) | [WAV](https://assets.mixkit.co/active_storage/sfx/704/704.wav) | Mixkit SFX Free License | Не требуется | Резкая остановка музыки «как плёнка» перед тишиной/ключевой цифрой; использовать один раз на эпизод, затем 0.5–1.5 с тишины/room tone | 2026-12-19, HTTP 200 `audio/wav` |

## 4. Паттерны тишины и ducking для аналитического тона

Ориентиры согласованы с `skills/creative/sound-design.md` и
`docs/research/documentary-2d-playbook.md`: голос — ведущий элемент, музыка —
фон, SFX — короткий акцент, а не постоянный шум.

1. **Ducking под голос (базовый).** Музыка уходит на **6–12 dB** при активной
   речи (в сложных объяснениях — до 18–20 dB), attack **100–200 мс**,
   release **400–800 мс**; итоговая подложка — примерно **−18…−20 dB
   относительно голоса**. Дополнительно можно срезать **2–4 кГц** на музыке
   на 2–3 dB, чтобы освободить полосу разборчивости речи.
2. **Пауза перед цифрой (silence beat).** Перед ключевым числом/графиком
   убрать музыку на **0.6–1.2 с** (фейд-аут 80–150 мс), оставить room tone
   S13/S14 на −42…−48 dBFS, затем дать один акцент (S8 или приглушённый S7) и
   вернуть музыку с фейд-ином 300–500 мс. Это создаёт внимание к факту без
   обвинительной интонации.
3. **Цифра под голосом.** Если число озвучивается, не глушить музыку в ноль:
   ducking до −24…−28 dBFS, S9/S10/S11 тише голоса на 12–15 dB; пик SFX
   синхронизировать с появлением цифры на экране (whoosh — за 10–20 мс до
   визуального изменения).
4. **Room tone вместо «мёртвой» тишины.** В паузах между главами и после
   S15 не оставлять абсолютный ноль: 0.5–2 с room tone (S13 для длинных пауз,
   S14 для коротких) на −42…−48 dBFS. Так тишина звучит как пауза для
   размышления, а не как обрыв дорожки.
5. **Лимиты на акценты.** Не больше одного акцента на 4–6 с и не больше двух
   одинаковых переходов подряд; не ставить S5/S6/S7/S12 одновременно. Для
   аналитической документалки достаточно 1–2 сильных акцентов на смысловой
   блок (например, на пике и на итоговом падении), остальное — тишина,
   whoosh и ровный фон.
6. **Loudness.** Финальный микс для YouTube — около **−14 LUFS integrated**,
   true peak **≤ −1.5 dBTP** (не выше −1 dBTP); проверять на наушниках,
   колонках и телефоне. См. `skills/creative/sound-design.md`.

## 5. Журнал проверки ссылок — 2026-12-19 (UTC)

Проверка выполнялась HTTP-запросами с пользовательским User-Agent и
контролем `Content-Type`, а для медиа — дополнительно `ffprobe` по
длительности. Результаты:

- **14/14 прямых MP3-ссылок музыки** — HTTP 200; Mixkit Music отдаёт
  `audio/mpeg`, Incompetech — `application/octet-stream` (MP3); длительности
  совпали с метаданными Mixkit/Incompetech.
- **15/15 прямых ссылок SFX** — HTTP 200; 14 WAV (`audio/wav`) + 1 MP3
  (`audio/mpeg`, S7); длительности совпали с карточками Mixkit.
- **Страницы источников и лицензий** — HTTP 200:

| Страница | Назначение | Проверено |
|---|---|---|
| [mixkit.co/free-stock-music/](https://mixkit.co/free-stock-music/) | Каталог музыки Mixkit | 2026-12-19, HTTP 200 |
| [mixkit.co/free-stock-music/mood/reflective/](https://mixkit.co/free-stock-music/mood/reflective/) | M1–M3 | 2026-12-19, HTTP 200 |
| [mixkit.co/free-stock-music/tag/documentary/](https://mixkit.co/free-stock-music/tag/documentary/) | M4, M7, M8 | 2026-12-19, HTTP 200 |
| [mixkit.co/free-stock-music/mood/serious/](https://mixkit.co/free-stock-music/mood/serious/) | M5 | 2026-12-19, HTTP 200 |
| [mixkit.co/free-stock-music/mood/suspenseful/](https://mixkit.co/free-stock-music/mood/suspenseful/) | M6 | 2026-12-19, HTTP 200 |
| [mixkit.co/free-sound-effects/](https://mixkit.co/free-sound-effects/) | Каталог SFX Mixkit | 2026-12-19, HTTP 200 |
| [mixkit.co/free-sound-effects/whoosh/](https://mixkit.co/free-sound-effects/whoosh/) | S1, S2, S4 | 2026-12-19, HTTP 200 |
| [mixkit.co/free-sound-effects/transition/](https://mixkit.co/free-sound-effects/transition/) | S3 | 2026-12-19, HTTP 200 |
| [mixkit.co/free-sound-effects/cinematic/](https://mixkit.co/free-sound-effects/cinematic/) | S5, S7, S8, S12 | 2026-12-19, HTTP 200 |
| [mixkit.co/free-sound-effects/riser/](https://mixkit.co/free-sound-effects/riser/) | S6 | 2026-12-19, HTTP 200 |
| [mixkit.co/free-sound-effects/clock/](https://mixkit.co/free-sound-effects/clock/) | S9 | 2026-12-19, HTTP 200 |
| [mixkit.co/free-sound-effects/counter/](https://mixkit.co/free-sound-effects/counter/) | S10 | 2026-12-19, HTTP 200 |
| [mixkit.co/free-sound-effects/typewriter/](https://mixkit.co/free-sound-effects/typewriter/) | S11 | 2026-12-19, HTTP 200 |
| [mixkit.co/free-sound-effects/room-tone/](https://mixkit.co/free-sound-effects/room-tone/) | S13, S14 | 2026-12-19, HTTP 200 |
| [mixkit.co/free-sound-effects/stop/](https://mixkit.co/free-sound-effects/stop/) | S15 | 2026-12-19, HTTP 200 |
| [mixkit.co/license/](https://mixkit.co/license/) | Все лицензии Mixkit | 2026-12-19, HTTP 200 |
| [mixkit.co/license/modal/musicFree/](https://mixkit.co/license/modal/musicFree/) | Stock Music Free License | 2026-12-19, HTTP 200 |
| [mixkit.co/license/modal/sfxFree/](https://mixkit.co/license/modal/sfxFree/) | Sound Effects Free License | 2026-12-19, HTTP 200 |
| [incompetech.com/music/royalty-free/music.html](https://incompetech.com/music/royalty-free/music.html) | Каталог Incompetech | 2026-12-19, HTTP 200 |
| [incompetech.com/music/royalty-free/pieces.json](https://incompetech.com/music/royalty-free/pieces.json) | Метаданные I1–I6 | 2026-12-19, HTTP 200 |
| [incompetech.com/music/royalty-free/licenses/](https://incompetech.com/music/royalty-free/licenses/) | Условия CC BY 4.0 | 2026-12-19, HTTP 200 |
| [incompetech.com/music/royalty-free/youtube-contentid.html](https://incompetech.com/music/royalty-free/youtube-contentid.html) | Content ID / атрибуция | 2026-12-19, HTTP 200 |
| [creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/) | Текст CC BY 4.0 | 2026-12-19, HTTP 200 |
| [support.google.com/youtube/answer/3376882](https://support.google.com/youtube/answer/3376882) | Справка YouTube Audio Library | 2026-12-19, HTTP 200 |
