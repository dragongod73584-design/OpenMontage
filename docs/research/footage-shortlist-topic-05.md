# Footage shortlist: corporate-falls-topic-05 (Theranos) — задел на будущее

**СТАТУС: ТЕМА НЕ УТВЕРЖДЕНА ВЛАДЕЛЬЦЕМ.** Это задел на будущее для
`corporate-falls-topic-05` (кейс Theranos) по уже существующему
[`research/corporate-falls-topic-05.md`](../../research/corporate-falls-topic-05.md).
Ничего не публиковать и не запускать пайплайн до отдельного решения владельца.

Дата проверки ссылок: **2026-12-19 (UTC)**. Ветка: `track/topic05-prep`.
Изменены только два документа подготовки: этот файл и
[`music-cue-sheet-topic-05.md`](music-cue-sheet-topic-05.md).

## 0. Что в шорт-листе

- **16 материалов**: 14 — Wikimedia Commons, 2 — Internet Archive.
- Только общие сцены: лабораторное/медицинское оборудование, лабораторная
  посуда, пустые коридоры, суд/документы, обобщённые офисные парки
  Кремниевой долины. **Нет узнаваемых живых людей, портретов, логотипов,
  вывесок, водяных знаков и кадров реального прибора/офиса Theranos.**
- Для каждого материала указаны: ссылка, источник, лицензия, автор/атрибуция,
  тип сцены (`diagram` / `metaphor` / `kinetic typography` / `before-after`)
  и осторожная формулировка использования.
- Все ссылки в таблице проверены 2026-12-19 (HTTP 200). Визуальная проверка
  миниатюр выполнена в ту же дату; кадры с людьми, брендами и водяными
  знаками в шорт-лист не включены.

### Типы сцен (легенда)

| Тип | Как используется в этом кейсе |
|---|---|
| `diagram` | Изолированная иллюстрация/фон для схемы или графика; не является документальным доказательством по делу. |
| `metaphor` | Обобщённая сцена-метафора (лаборатория, коридор, суд, офисный парк), с обязательной подписью «обобщённый визуал / иллюстрация». |
| `kinetic typography` | Затемнённый фон-подложка под крупные титры, даты и цифры; сам кадр не несёт текста-обещания. |
| `before-after` | Материал для пары «до/после» или контраста «обещание → реальность», «старая лаборатория → современное оборудование», «контракт → суд». |

### Ограничения источников в этой проверке

- **Pexels, Pixabay, Library of Congress** на 2026-12-19 отдавали
  автоматическому клиенту HTTP 403; их материалы не включены, чтобы не
  добавлять непроверенные ссылки.
- **NARA Catalog API** на 2026-12-19 вернул HTML-заглушку вместо JSON;
  записи NARA не включены без ручной проверки.
- У Wikimedia Commons страницы файлов проверены (HTTP 200); хост прямых
  оригиналов `upload.wikimedia.org` после массовой проверки отдавал HTTP 429
  с `retry-after: 600`, поэтому в таблице стоит проверенная страница файла
  (на ней доступна кнопка Original file и указана лицензия). Для Internet
  Archive проверены и страница item’а, и прямой файл.

## 1. Шорт-лист материалов (16)

| # | Материал / файл | Источник | Ссылка | Лицензия | Автор / атрибуция | Тип сцены | Как использовать | Проверено |
|---:|---|---|---|---|---|---|---|---|
| F01 | Laboratory equipment — лабораторная посуда и микроскоп на столе | Wikimedia Commons | [File:Laboratory equipment.jpg](https://commons.wikimedia.org/wiki/File:Laboratory_equipment.jpg) | CC BY 4.0 | Belikov Maxim; при использовании: `Laboratory equipment` by Belikov Maxim, CC BY 4.0, Wikimedia Commons | `metaphor` | Общий план лаборатории для темы «обещание технологии»; подпись/контекст «иллюстрация, не прибор Theranos» | 2026-12-19, HTTP 200 |
| F02 | Laboratory equipment of modern chemistry classroom — микроскоп и стеклянная посуда | Wikimedia Commons | [File:Laboratory equipment of modern chemistry classroom.jpg](https://commons.wikimedia.org/wiki/File:Laboratory_equipment_of_modern_chemistry_classroom.jpg) | CC BY 4.0 | Belikov Maxim; `Laboratory equipment of modern chemistry classroom` by Belikov Maxim, CC BY 4.0, Wikimedia Commons | `kinetic typography` | Затемнить и использовать как фон под титры/даты; не утверждать, что это конкретная лаборатория Theranos | 2026-12-19, HTTP 200 |
| F03 | Test Tube Rack (NIH BioArt 516 - 636553) — иллюстрация пробирок в штативе | Wikimedia Commons | [File:Test Tube Rack (NIH BioArt 516 - 636553).png](https://commons.wikimedia.org/wiki/File:Test_Tube_Rack_%28NIH_BioArt_516_-_636553%29.png) | Public domain (US NIH/NIAID) | Courtesy of NIAID / Ryan Kissinger; атрибуция не требуется | `diagram` | Изолированная иллюстрация для схемы «капля → пробирка → тест»; не выдавать за устройство Theranos | 2026-12-19, HTTP 200 |
| F04 | Petri Dish (NIH BioArt 404) — иллюстрация чашки Петри | Wikimedia Commons | [File:Petri Dish (NIH BioArt 404).png](https://commons.wikimedia.org/wiki/File:Petri_Dish_%28NIH_BioArt_404%29.png) | Public domain (US NIH/NIAID) | Courtesy of NIAID / Ryan Kissinger; атрибуция не требуется | `diagram` | Векторная/плоская вставка в диаграмму о тестах; нейтральный научный визуал | 2026-12-19, HTTP 200 |
| F05 | Corridor on the second level — NÄL hospital 1 — пустой больничный коридор | Wikimedia Commons | [File:Corridor on the second level - NÄL hospital 1.jpg](https://commons.wikimedia.org/wiki/File:Corridor_on_the_second_level_-_N%C3%84L_hospital_1.jpg) | CC0 1.0 | W.carter; атрибуция не требуется | `metaphor` | Обобщённый медицинский коридор для темпа/масштаба; не подписывать как клинику Theranos | 2026-12-19, HTTP 200 |
| F06 | Corridor on the second level — NÄL hospital 2 — перспектива пустого коридора | Wikimedia Commons | [File:Corridor on the second level - NÄL hospital 2.jpg](https://commons.wikimedia.org/wiki/File:Corridor_on_the_second_level_-_N%C3%84L_hospital_2.jpg) | CC0 1.0 | W.carter; атрибуция не требуется | `kinetic typography` | Фон с перспективой под хронологию/титры; можно затемнить и добавить дату | 2026-12-19, HTTP 200 |
| F07 | CourtGavel — старый молоток и судебные заметки | Wikimedia Commons | [File:CourtGavel.JPG](https://commons.wikimedia.org/wiki/File:CourtGavel.JPG) | CC BY-SA 4.0 | Jonathunder; `CourtGavel` by Jonathunder, CC BY-SA 4.0, Wikimedia Commons; при адаптации учитывать ShareAlike | `metaphor` | Символ суда/решения; исторические заметки не показывать как документ по делу Theranos | 2026-12-19, HTTP 200 |
| F08 | Wooden gavel — деревянный судейский молоток на белом фоне | Wikimedia Commons | [File:Wooden gavel 20170417.jpg](https://commons.wikimedia.org/wiki/File:Wooden_gavel_20170417.jpg) | CC BY-SA 4.0 | Santeri Viinamäki; `Wooden gavel` by Santeri Viinamäki, CC BY-SA 4.0, Wikimedia Commons; учитывать ShareAlike | `metaphor` | Чистая вставка для перехода к судебной части; без привязки к конкретному залу | 2026-12-19, HTTP 200 |
| F09 | Legal Gavel — молоток на нейтральном фоне | Wikimedia Commons | [File:Legal Gavel (27571702173).jpg](https://commons.wikimedia.org/wiki/File:Legal_Gavel_%2827571702173%29.jpg) | CC BY 2.0 | Blogtrepreneur; `Legal Gavel` by Blogtrepreneur, CC BY 2.0, Wikimedia Commons | `metaphor` | Акцент на приговоре/суде; не использовать как «доказательство» по делу | 2026-12-19, HTTP 200 |
| F10 | Exterior of the Birch Bayh Federal Building & U.S. Courthouse — фасад суда | Wikimedia Commons | [File:Exterior of the Birch Bayh Federal Building & U.S. Courthouse - May 2016 - Artistmac.jpg](https://commons.wikimedia.org/wiki/File:Exterior_of_the_Birch_Bayh_Federal_Building_%26_U.S._Courthouse_-_May_2016_-_Artistmac.jpg) | CC BY-SA 2.0 | artistmac; `Exterior of the Birch Bayh Federal Building & U.S. Courthouse` by artistmac, CC BY-SA 2.0, Wikimedia Commons; учитывать ShareAlike | `metaphor` | Обобщённое здание суда для блока о правосудии; обязательно подписать, что это не суд по делу Theranos | 2026-12-19, HTTP 200 |
| F11 | Legal Contract & Signature — лист контракта и ручка | Wikimedia Commons | [File:Legal Contract & Signature - Warm Tones.jpg](https://commons.wikimedia.org/wiki/File:Legal_Contract_%26_Signature_-_Warm_Tones.jpg) | CC BY 2.0 | Blogtrepreneur; `Legal Contract & Signature - Warm Tones` by Blogtrepreneur, CC BY 2.0, Wikimedia Commons | `before-after` | Пара «контракт/обещание инвесторам → судебные документы»; текст на листе не выдавать за документ Theranos | 2026-12-19, HTTP 200 |
| F12 | Suburban office park in West Springfield — обобщённый офисный парк | Wikimedia Commons | [File:Suburban office park in West Springfield.jpg](https://commons.wikimedia.org/wiki/File:Suburban_office_park_in_West_Springfield.jpg) | CC0 1.0 | Ser Amantio di Nicolao; атрибуция не требуется | `metaphor` | Обобщённая Кремниевая долина/офисная среда для контекста; не называть зданием Theranos | 2026-12-19, HTTP 200 |
| F13 | Suburban office park in West Springfield 2 — дорога к офисному парку | Wikimedia Commons | [File:Suburban office park in West Springfield 2.jpg](https://commons.wikimedia.org/wiki/File:Suburban_office_park_in_West_Springfield_2.jpg) | CC0 1.0 | Ser Amantio di Nicolao; атрибуция не требуется | `kinetic typography` | Фон под названия глав/дат с затемнением; подчеркнуть «обобщённый визуал» | 2026-12-19, HTTP 200 |
| F14 | Santa Clara California Dwellings — жилой район Санта-Клары | Wikimedia Commons | [File:Santa Clara California Dwellings.jpg](https://commons.wikimedia.org/wiki/File:Santa_Clara_California_Dwellings.jpg) | CC0 1.0 | Tomwsulcer; атрибуция не требуется | `metaphor` | Географическая привязка к Кремниевой долине (Санта-Клара, Калифорния); без конкретных адресов/вывесок | 2026-12-19, HTTP 200 |
| F15 | Laboratory Bottles — исторические лабораторные склянки (Smithsonian) | Internet Archive | [item: propix.493883906](https://archive.org/details/propix.493883906) · [прямой JPG](https://archive.org/download/propix.493883906/laboratory-bottles_493883906_o.jpg) | CC0 1.0 | Richard Strauss (Smithsonian Institution); атрибуция не требуется | `before-after` | Контраст «историческая химическая лаборатория → современные анализаторы»; подпись «архивная иллюстрация, не Theranos» | 2026-12-19, HTTP 200 (item и JPG) |
| F16 | Control Room — пульт с приборами/шкалами (винтажный control room) | Internet Archive | [item: control-room-7fa46f1e9ea1af548cc3761468f6f726](https://archive.org/details/control-room-7fa46f1e9ea1af548cc3761468f6f726) · [прямой JPG](https://archive.org/download/control-room-7fa46f1e9ea1af548cc3761468f6f726/001-2026-02-10-11-51_0001.jpg) | CC0 1.0 | Anonymous; атрибуция не требуется | `diagram` | Фон для схемы «метрики/контроль процессов» или перехода к разбору данных; не утверждать, что это лаборатория Theranos | 2026-12-19, HTTP 200 (item и JPG) |

### 1.1. Дополнение 2026-12-19 — 21 новый материал (F17–F37)

Добавлено **6 новых `archival_video`** (F17–F22, Internet Archive / Prelinger, public domain; с чистыми таймкодами), **4** фото Wikimedia Commons (F23–F26) и **11** архивных фото NARA (F27–F37, public domain, `Unrestricted`). Итого с дополнением: **37 материалов** (16 + 21), в том числе **6 видео**; старые строки не изменялись. Все ссылки, лицензии и прямые файлы проверены **2026-12-19**; в новых кадрах нет узнаваемых лиц и логотипов Theranos/компаний, а материалы являются обобщёнными/архивными иллюстрациями, а не доказательствами по делу.

#### Видео (Internet Archive / Prelinger)

##### F17. «Precipitins» (1930), лабораторные тесты крови (video)
- **Прямая ссылка:** <https://archive.org/details/preciptins>
- **Прямой файл:** <https://archive.org/download/preciptins/preciptins_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** Herms Bio Cinema Sound Products, Inc. (титры фильма); Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** 1930 / 2026-12-19.
- **Что на кадре (без лиц):** ч/б учебный фильм о реакции преципитинов: крупные планы рук, пипеток, пробирок в штативе, микроскопа и сывороток. Чистые фрагменты: **1:00–1:25** (руки/микроскоп), **2:00–2:40** (пипетки/пробирки), **6:45–7:25** (штатив/пробирки), **8:00–8:10** (пробирки). Не брать план с женщиной/лицом (~0:30–0:45). Подписи `HUMAN`, `BOVINE`, `SHEEP`, `ANTI-SERUM`, `TEST FLUID` — общие термины, не бренды.
- **Тип:** видео (`archival_video`).
- **Тип сцены:** `metaphor` / `before-after` (историческая лаборатория и анализ крови; «архивный визуал, не Theranos»).
- **Примечание:** длительность ~8:27; проверить выбранные секунды покадрово.

##### F18. «Test Tube Tale» (1941), лабораторное/промышленное оборудование (video)
- **Прямая ссылка:** <https://archive.org/details/TestTube1941>
- **Прямой файл:** <https://archive.org/download/TestTube1941/TestTube1941_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** The Jam Handy Organization; Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** 1941 / 2026-12-19.
- **Что на кадре (без лиц):** ч/б фильм о промышленной химии; чистый фрагмент **7:15–7:38** — крупные планы лабораторного/промышленного аппарата с вращающимся барабаном (центрифужного типа), без лиц и читаемых логотипов. Не брать сцены с людьми (~0:30–3:00, 4:15–5:30, 8:00–8:45 и др.).
- **Тип:** видео (`archival_video`).
- **Тип сцены:** `metaphor` (оборудование как обещание технологии; подпись «обобщённый архивный кадр, не прибор Theranos»).
- **Примечание:** длительность ~9:26; проверить выбранные секунды покадрово.

##### F19. «Trichinosis» (1942), лаборатория и микроскопия (video)
- **Прямая ссылка:** <https://archive.org/details/Trichino1942>
- **Прямой файл:** <https://archive.org/download/Trichino1942/Trichino1942_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** University of Iowa; Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** 1942 / 2026-12-19.
- **Что на кадре (без лиц):** ч/б учебный медицинский фильм; чистые лабораторные фрагменты без людей: **4:45–6:45** (лабораторная посуда/аппараты и весы), **9:45–11:00** (чашки Петри/руки/микроскоп), **12:00–13:00** (микрофотографии препаратов). **CONTENT ADVISORY:** в фильме есть натуралистичные сцены свиней/мяса/паразитов — не использовать фрагменты ~0:15–3:00 и ~17:45–18:45; брать только лабораторные/микроскопические планы.
- **Тип:** видео (`archival_video`).
- **Тип сцены:** `metaphor` / `before-after` (историческая диагностика и микроскопия; не выдавать за Theranos).
- **Примечание:** длительность ~19:04; проверить выбранные секунды покадрово.

##### F20. «The Alchemist in Hollywood (Part I)» (1940), химия и стеклянная посуда (video)
- **Прямая ссылка:** <https://archive.org/details/Alchemis1940>
- **Прямой файл:** <https://archive.org/download/Alchemis1940/Alchemis1940_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** Ralph B. Atkinson & Sidney Paul Solow; photographer Shirley Burden; Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** 1940 / 2026-12-19.
- **Что на кадре (без лиц):** ч/б фильм о химических процессах фотолаборатории: схемы реакций и крупные планы рук со стеклянной посудой. Чистые фрагменты: **4:30–5:30** (схемы/формулы), **10:45–12:50** (руки, колбы, переливание растворов), **13:00–14:10** (колбы/стаканы). Не брать план сотрудника в лаборатории (~10:15) и титры/сцены с людьми (~0:15–1:30).
- **Тип:** видео (`archival_video`).
- **Тип сцены:** `diagram` / `metaphor` (лабораторная химия; подпись «архивный визуал, не лаборатория Theranos»).
- **Примечание:** длительность ~14:35; проверить выбранные секунды покадрово.

##### F21. «The Alchemist in Hollywood (Part II)» (1940), стеклянная посуда и оборудование (video)
- **Прямая ссылка:** <https://archive.org/details/Alchemis1940_2>
- **Прямой файл:** <https://archive.org/download/Alchemis1940_2/Alchemis1940_2_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** Ralph B. Atkinson & Sidney Paul Solow; photographer Shirley Burden; Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** 1940 / 2026-12-19.
- **Что на кадре (без лиц):** продолжение фильма: крупные планы рук, стаканов и колб; схемы/графики и оборудование обработки плёнки. Чистые фрагменты: **0:10–1:40** (руки/стаканы/колбы), **6:00–6:30** (графики плотность/экспозиция), **7:15–7:55** (валы/машины проявки), **9:15–9:45** (полосы киноплёнки). Не брать сцены с людьми (~2:00–5:45, 8:45–9:10, 10:00–11:00) и финальные титры (~13:15–13:45).
- **Тип:** видео (`archival_video`).
- **Тип сцены:** `metaphor` / `diagram` (лабораторная посуда и технологический процесс; не Theranos).
- **Примечание:** длительность ~13:47; проверить выбранные секунды покадрово.

##### F22. «[Dream Hospital]» (ок. 1950-х), экстерьер нового госпиталя (video)
- **Прямая ссылка:** <https://archive.org/details/DreamHos1950>
- **Прямой файл:** <https://archive.org/download/DreamHos1950/DreamHos1950_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** Universal-International Newsreel; Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** ок. 1950-х (в метаданных IA — `ca. 1950s`) / 2026-12-19.
- **Что на кадре (без лиц):** короткая кинохроника о новом госпитальном комплексе в Калифорнии (в описании IA — Kaiser Hospital); чистый фрагмент **1:12–1:25** — экстерьер длинного больничного корпуса, подъездная аллея и газон, без людей и читаемых вывесок/логотипов. Не брать остальные планы с людьми (~0:00–1:10).
- **Тип:** видео (`archival_video`).
- **Тип сцены:** `metaphor` / `kinetic typography` (обобщённый архивный экстерьер больницы под титры; не называть зданием Theranos).
- **Примечание:** длительность ~1:26; проверить выбранные секунды покадрово.

#### Фото Wikimedia Commons

##### F23. Laboratory apparatus 12 — штатив с пробирками (фото)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:Laboratory_apparatus_12.jpg>
- **Прямой файл:** <https://upload.wikimedia.org/wikipedia/commons/c/cf/Laboratory_apparatus_12.jpg>
- **Лицензия:** CC0 1.0 — <https://creativecommons.org/publicdomain/zero/1.0/> (атрибуция не требуется).
- **Автор/источник:** Goodymeraj, Wikimedia Commons.
- **Дата материала / проверки:** 2023-12-18 / 2026-12-19.
- **Что на кадре:** красный пластиковый штатив с прозрачными пробирками на лабораторном столе; на фоне раковина и таблица элементов; людей и читаемых брендов нет.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `metaphor` / `diagram` (пробирки для вставки о тестах; «обобщённый визуал, не Theranos»).

##### F24. Test tubes in rack — металлический штатив с пробирками (фото)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:Test_tubes_in_rack.jpg>
- **Прямой файл:** <https://upload.wikimedia.org/wikipedia/commons/3/3c/Test_tubes_in_rack.jpg>
- **Лицензия:** CC BY-SA 4.0 — <https://creativecommons.org/licenses/by-sa/4.0/> (атрибуция + ShareAlike).
- **Автор/источник:** J.N. Eskra (Jeskra1), Wikimedia Commons.
- **Дата материала / проверки:** 2016-01-18 / 2026-12-19.
- **Что на кадре:** металлический штатив с пронумерованными гнёздами (3–9) и прозрачными пробирками, крупный план; людей и логотипов нет.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `metaphor` / `before-after` (лабораторная посуда; подпись «обобщённый визуал»).
- **Атрибуция:** `Test tubes in rack` by J.N. Eskra, CC BY-SA 4.0, Wikimedia Commons; при адаптации — ShareAlike.

##### F25. Clean medical room with blue treatment chair — пустой процедурный кабинет (фото)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:Clean_medical_room_with_blue_treatment_chair_and_medical_equipment_in_a_quiet_clinic_setting.jpg>
- **Прямой файл:** <https://upload.wikimedia.org/wikipedia/commons/0/0f/Clean_medical_room_with_blue_treatment_chair_and_medical_equipment_in_a_quiet_clinic_setting.jpg>
- **Лицензия:** CC BY 2.0 — <https://creativecommons.org/licenses/by/2.0/>.
- **Автор/источник:** Shixart1985, Wikimedia Commons.
- **Дата материала / проверки:** 2025-12-21 / 2026-12-19.
- **Что на кадре:** пустой процедурный кабинет: синее медицинское кресло с лампой, тележка с приборами, раковина, зелёные кресла; людей нет. **Кроп/ретушь:** мелкие этикетки и надписи на медицинской тележке/аппаратах закрыть или обрезать (оставить кресло/лампу/интерьер), чтобы не читались марки и модели.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `metaphor` (обобщённый кабинет; обязательно подписать «иллюстрация, не клиника Theranos»).
- **Атрибуция:** `Clean medical room…` by Shixart1985, CC BY 2.0, Wikimedia Commons.

##### F26. Scott County Museum of History 004 — пустой зал бывшего суда (фото)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:Scott_County_Museum_of_History_004.jpg>
- **Прямой файл:** <https://upload.wikimedia.org/wikipedia/commons/7/74/Scott_County_Museum_of_History_004.jpg>
- **Лицензия:** CC0 1.0 — <https://creativecommons.org/publicdomain/zero/1.0/> (атрибуция не требуется).
- **Автор/источник:** Brandonrush, Wikimedia Commons.
- **Дата материала / проверки:** 2024-08-30 / 2026-12-19.
- **Что на кадре:** пустой зал бывшего здания суда (Scott County Courthouse, Waldron, Arkansas): высокие окна, кирпичные стены, деревянные ограждения и скамьи; людей и логотипов нет.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `metaphor` / `before-after` (пустой судебный зал; подписать, что это не зал по делу Theranos).

#### Фото NARA (National Archives Catalog)

##### F27. Chemical Bacteriology Laboratory, Base Hospital #216, Nantes (1919, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/313157474>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/111-sc/Batch0013/Box864/111-SC-156210_001.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. Army Signal Corps; NARA, Record Group 111 (Records of the Office of the Chief Signal Officer), серия «Photographs of American Military Activities».
- **Дата материала / проверки:** 1919-03-18 / 2026-12-19.
- **Что на кадре:** лаборатория химической бактериологии: интерьер с лабораторными столами, шкафами, приборами и посудой; людей нет, логотипов/вывесок нет. **Кроп:** использовать правую часть с фотографией, убрав поле альбомной карточки с рукописной подписью.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `before-after` / `metaphor` (историческая лаборатория; не Theranos).

##### F28. Chemical Bacteriology Laboratory, Base Hospital #216, Nantes — ракурс 2 (1919, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/313157478>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/111-sc/Batch0013/Box865/111-SC-156212_001.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. Army Signal Corps; NARA, Record Group 111, серия «Photographs of American Military Activities».
- **Дата материала / проверки:** 1919-03-18 / 2026-12-19.
- **Что на кадре:** интерьер той же лаборатории с другого ракурса: столы, шкафы, стеклянная посуда; людей и логотипов нет. **Кроп:** правая часть с фотографией, без поля карточки.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `before-after` / `metaphor`.

##### F29. Wound Bacteriology Laboratory, Base Hospital #216, Nantes (1919, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/313157476>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/111-sc/Batch0013/Box864/111-SC-156211_001.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. Army Signal Corps; NARA, Record Group 111, серия «Photographs of American Military Activities».
- **Дата материала / проверки:** 1919-03-18 / 2026-12-19.
- **Что на кадре:** лаборатория бактериологии ран: длинный деревянный стол с приборами и посудой, окна, шкафы; людей и логотипов нет. **Кроп:** правая часть с фотографией, без поля карточки.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `before-after` / `metaphor`.

##### F30. Laboratory, Base Hospital #100, Savenay (1919, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/313157428>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/111-sc/Batch0013/Box864/111-SC-156187_001.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. Army Signal Corps; NARA, Record Group 111, серия «Photographs of American Military Activities».
- **Дата материала / проверки:** 1919-03-17 / 2026-12-19.
- **Что на кадре:** деревянное одноэтажное здание лаборатории госпиталя снаружи; людей и логотипов нет. **Кроп:** правая часть с фотографией, без поля карточки.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `metaphor` / `before-after` (историческое лабораторное здание).

##### F31. Laboratory, Base Hospital #119, Savenay (1919, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/313157576>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/111-sc/Batch0013/Box865/111-SC-156270_001.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. Army Signal Corps; NARA, Record Group 111, серия «Photographs of American Military Activities».
- **Дата материала / проверки:** 1919-03-12 / 2026-12-19.
- **Что на кадре:** барак-лаборатория снаружи (деревянное здание на пустыре); людей и логотипов нет. **Кроп:** правая часть с фотографией, без поля карточки.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `metaphor` / `before-after`.

##### F32. Laboratory, The Rest, 1915 — лабораторный стол с приборами (фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/5664691>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/418-g/418-G-286_a.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** NARA, Record Group 418 (Records of St. Elizabeths Hospital), серия «Photographic Prints of Buildings, Grounds, and People».
- **Дата материала / проверки:** 1915 (указано в названии записи) / 2026-12-19.
- **Что на кадре:** интерьер лаборатории: стол у окна с приборами, стойками и стеклянной посудой; людей и читаемых логотипов нет. Исходник небольшой (600×486) — использовать как архивную вставку или с апскейлом/зерном.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `before-after` / `metaphor` (историческая лаборатория).

##### F33. Chemistry Laboratory Experimental Setup (1976, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/17450320>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/255-grc/255_GRC_1976_01316.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** NASA; NARA, Record Group 255 (Records of NASA), серия «Photographs Relating to Agency Activities, Facilities and Personnel»; фотограф Martin Brown.
- **Дата материала / проверки:** 1976-03-23 (Capture Date в примечании NARA) / 2026-12-19.
- **Что на кадре:** вертикальная установка из стеклянных трубок/сосудов на лабораторной стойке, крупный план; людей, логотипов и читаемых марок нет.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `diagram` / `metaphor` (лабораторная установка; «обобщённый визуал»).

##### F34. Electron Microscope, Electric Conversion Laboratory (1965, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/354879864>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/255-grc/Batch029/255-GRC-1965-C-00450.JPG>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** NASA; NARA, Record Group 255, серия «Photographs Relating to Agency Activities, Facilities and Personnel»; фотограф Paul Riedel.
- **Дата материала / проверки:** 1965-04-28 / 2026-12-19.
- **Что на кадре:** электронный микроскоп (колонна/камера) в лаборатории; видна общая техническая надпись `HIGH VOLTAGE` (не бренд); людей и логотипов компаний нет.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `metaphor` / `before-after` (высокоточный прибор; не утверждать, что это прибор Theranos).

##### F35. Farmville High School Chemistry Laboratory (1951, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/76043424>
- **Прямой файл:** <https://catalog.archives.gov/medialz/philadelphia/rg-021/279096/279096_2018-057.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** NARA, Record Group 21 (Records of District Courts of the United States), серия «Civil Case Files» (Defendant's Exhibit No. 24 по делу Dorothy E. Davis et al.).
- **Дата материала / проверки:** 1951-06-07 / 2026-12-19.
- **Что на кадре:** пустой класс-лаборатория химии: ряды деревянных столов с приборами/штативами, стулья, доска; людей и логотипов нет.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `before-after` / `metaphor` (школьная лаборатория как исторический фон).

##### F36. Blackburn Laboratory, 1925 (фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/5664474>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/418-g/418-G-58_a.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** NARA, Record Group 418 (Records of St. Elizabeths Hospital), серия «Photographic Prints of Buildings, Grounds, and People».
- **Дата материала / проверки:** 1925 (указано в названии записи) / 2026-12-19.
- **Что на кадре:** экстерьер длинного кирпичного корпуса лаборатории/госпиталя с газоном; людей, вывесок и логотипов нет. Исходник небольшой (600×483) — использовать как архивную вставку.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `metaphor` / `before-after` (историческое медицинское учреждение).

##### F37. Medical Research Laboratory (Old Building), Mineola, Long Island (1918, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/45497923>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/165-ww/Box263/FolderB/165-WW-263B-013.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. War Department; NARA, Record Group 165, серия «American Unofficial Collection of World War I Photographs»; photographer Pfalzer (Medical Research Laboratory, Mineola).
- **Дата материала / проверки:** 1918-03-18 (Date Taken в примечании NARA) / 2026-12-19.
- **Что на кадре:** альбомная карточка с ч/б фотографией длинного одноэтажного лабораторного корпуса; людей и логотипов нет. **Кроп:** правая часть с фотографией, без поля карточки с рукописной подписью.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `metaphor` / `before-after` (старое исследовательское здание; не Theranos).

## 2. Лицензии и обязательства

| Лицензия | Материалы | Что нужно сделать |
|---|---|---|
| CC0 1.0 | F05, F06, F12, F13, F14, F15, F16 | Атрибуция не требуется; сохранить provenance (ссылку/дату) в `asset_manifest`. |
| Public domain (US NIH/NIAID) | F03, F04 | Атрибуция не требуется; не использовать для ложного указания на Theranos; сохранить источник. |
| CC BY 4.0 | F01, F02 | Указать автора, название, ссылку на файл и лицензию; для изменённых кадров отметить изменения. |
| CC BY 2.0 | F09, F11 | Указать автора, название, ссылку и лицензию; для изменённых кадров отметить изменения. |
| CC BY-SA 4.0 / 2.0 | F07, F08, F10 | Указать автора/название/ссылку/лицензию и учитывать ShareAlike для производных; если ShareAlike неприменим к проекту — заменить на CC0/CC BY или использовать минимальный немодифицированный фрагмент после юридической проверки. |

Ссылки на тексты лицензий:
[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/),
[CC BY 2.0](https://creativecommons.org/licenses/by/2.0/),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),
[CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/).
Все пять страниц лицензий проверены 2026-12-19, HTTP 200.

## 3. Что исключено при визуальной проверке

При просмотре миниатюр 2026-12-19 исключены кандидаты:
- с видимыми брендами/водяными знаками на оборудовании (например, надписи
  производителей на центрифугах/анализаторах и водяной знак камеры);
- с людьми в кадре, включая человека в чистом помещении и прохожего у здания
  мэрии;
- с читаемыми логотипами/шапками изданий и вывесками на улицах;
- с видимым товарным знаком на лабораторной пробирке.

Отдельно проверено: в F01–F16 нет портретов, имён живых людей, логотипов
Theranos, узнаваемых зданий Theranos и кадров суда по делу Theranos. Это
**обобщённые иллюстрации и архивные сцены**, а не доказательства по делу.

## 4. Чек-лист перед возможным использованием

- [ ] Владелец утвердил тему `corporate-falls-topic-05`; без утверждения
      материал остаётся в архиве подготовки.
- [ ] Для каждого выбранного F01–F16 в `asset_manifest` записаны ссылка,
      лицензия, автор, дата проверки 2026-12-19 и локальный sha256.
- [ ] Для CC BY / CC BY-SA материалы подготовлены корректные кредиты; для
      CC BY-SA проверен режим ShareAlike.
- [ ] В кадре/субтитрах есть пометка «обобщённый визуал» там, где сцена может
      быть принята за реальный офис/лабораторию/суд Theranos.
- [ ] Нет узнаваемых людей, логотипов и ложных подписей «это Theranos».
- [ ] Ссылки перепроверены на дату финального использования (кроме 2026-12-19).
