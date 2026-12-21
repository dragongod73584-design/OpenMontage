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


## 5. Добавленные archival_video материалы (восполнение по аудиту)

По `docs/research/footage-coverage-audit.md` в шортлисте было **0 `archival_video`**
(фото хватало). Дополнение от ветки `track/footage-video-gap-fill`: добавлено
**5 уникальных `archival_video`**; итого в шортлисте **5 `archival_video`** —
это ≥ минимума 3 по методике аудита (и с запасом на 2.5–3.5 мин).
Все материалы — Internet Archive / Prelinger, **Public domain** (атрибуция не
обязательна, provenance сохранить). В выбранных окнах нет узнаваемых лиц и
логотипов Theranos; руки/кисти в TV01/TV04 не читаются как конкретные люди,
кроп по стеклу/бумаге/оборудованию. Таймкод — рабочее окно; титры и соседние
планы с людьми не брать.
Проверка: 2026-12-19 (первичный подбор), контрольная перепроверка 2026-12-21 —
item-страницы HTTP 200, файлы скачаны полностью (HTTP 200; range 206).

| ID | Материал | Источник | Прямая ссылка на файл | Лицензия | Автор / дата материала | Кадр и таймкод | Проверено |
|---|---|---|---|---|---|---|---|
| TV01 | Precipitins | Internet Archive / Prelinger | [MP4](https://archive.org/download/preciptins/preciptins_512kb.mp4) · [item](https://archive.org/details/preciptins) | Public domain (Prelinger; CC Public Domain) | Prelinger Archives / Internet Archive (автор не указан); 1930 | Штатив с пробирками и лабораторная пипетка/жидкость; руки в кадре, лиц и логотипов нет; подписи «TEST FLUID» — технические, не бренд. **Таймкод: 00:03:44–00:04:08** | 2026-12-19, HTTP 200 (recheck 2026-12-21: 200/206) |
| TV02 | Health In Our Community | Internet Archive / Prelinger | [MP4](https://archive.org/download/HealthInOurCommunity/HealthInOurCommunity.mp4) · [item](https://archive.org/details/HealthInOurCommunity) | Public domain (CC Public Domain Mark 1.0) | Encyclopaedia Britannica; 1958 | Крупный план чашки Петри с колониями на тёмном фоне; без людей; кроп по чашке. **Таймкод: 00:03:20–00:03:28** | 2026-12-19, HTTP 200 (recheck 2026-12-21: 200/206) |
| TV03 | Atomic Research: Areas And Development | Internet Archive / Prelinger | [MP4](https://archive.org/download/AtomicResearchAreasAndDevelopment/AtomicResearchAreasAndDevelopment.mp4) · [item](https://archive.org/details/AtomicResearchAreasAndDevelopment) | Public domain (CC Public Domain Mark 1.0) | Coronet Instructional Films; 1953 | Лабораторный стол с колбами, трубками и приборами; без людей и логотипов. **Таймкод: 00:07:03–00:07:17** | 2026-12-19, HTTP 200 (recheck 2026-12-21: 200/206) |
| TV04 | New World Through Chemistry | Internet Archive / Prelinger | [MP4](https://archive.org/download/new_world_through_chemistry/new_world_through_chemistry_512kb.mp4) · [item](https://archive.org/details/new_world_through_chemistry) | Public domain (Prelinger; CC Public Domain) | Prelinger Archives / Internet Archive (автор не указан); без даты в метаданных (Prelinger) | Лабораторная колба с реактивом, ёмкости с жидкостью и волокноформующая машина; руки/кисти без лиц, логотипов нет. **Таймкод: 00:09:18–00:09:36** | 2026-12-19, HTTP 200 (recheck 2026-12-21: 200/206) |
| TV05 | Powers of Congress, The | Internet Archive / Prelinger | [MP4](https://archive.org/download/Powersof1947/Powersof1947_512kb.mp4) · [item](https://archive.org/details/Powersof1947) | Public domain (Prelinger; CC Public Domain) | Coronet Instructional Films; 1947 | Крупный план печатного текста Конституции/документа (Article I); без людей и логотипов. **Таймкод: 00:06:44–00:06:52 и 00:06:58–00:07:02** | 2026-12-19, HTTP 200 (recheck 2026-12-21: 200/206) |
