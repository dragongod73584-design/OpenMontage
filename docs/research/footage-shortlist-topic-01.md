# Footage-shortlist: corporate-falls-topic-01 — падение Sears / кризис универмагов и торговых центров США

Дата сбора и проверки ссылок: **2026-12-19**.
Ветка: `track/topic01-footage-shortlist` (от `origin/main`, worktree).
Объём: **24 материала** (18 фото/иллюстраций/сканов + 6 видео) из 6 легальных источников:
Wikimedia Commons, Internet Archive (Prelinger), Library of Congress, NARA, Pexels, Pixabay.

Тема: `corporate-falls-topic-01` — падение Sears (кейс Sears Holdings / Sears + Kmart, США; см.
[`research/corporate-falls-topic-01.md`](../../../research/corporate-falls-topic-01.md)).
Нужны общие сцены универмагов, витрин, торговых центров, пустых залов и закрытых торговых точек
**без узнаваемых живых людей, без логотипа Sears и без брендовых вывесок**. Где вывеска/логотип
или фигура попадают в исходный кадр, в карточке указан обязательный кроп/ретайм или материал
отбракован (см. раздел 7).

## Как проверялись ссылки и лицензии

- **Wikimedia Commons:** страница файла + API `imageinfo`/`extmetadata` (лицензия, автор, дата,
  размер) — HTTP 200, проверено 2026-12-19.
- **Internet Archive:** страница item’а, metadata API (`licenseurl`, `date`, `creator`, коллекция
  Prelinger), прямой MP4 (HTTP 200) и покадровая проверка выбранных таймкодов — 2026-12-19.
- **Library of Congress:** item JSON (`?fo=json`, поля `rights_advisory`, `date`, `contributor_names`)
  и прямые JPEG на `tile.loc.gov` (HTTP 200). Прямой `curl` к `www.loc.gov` получает Cloudflare
  `403`, поэтому страницы читались через `r.jina.ai` 2026-12-19; item’ы и изображения доступны.
- **NARA:** Catalog API (`catalog.archives.gov/proxy/records/search?naId=...`) и прямые файлы
  `catalog.archives.gov/medialz/...` (HTTP 200); поле `useRestriction` у всех выбранных —
  `Unrestricted`, проверено 2026-12-19.
- **Pexels / Pixabay:** страницы материалов и лицензий читались через `r.jina.ai` 2026-12-19
  (прямой `curl` к сайтам получает Cloudflare `403`). Автор, лицензия и содержимое сверены по
  странице материала и превью/кадрам.

> **Дисклеймер.** Это редакционная шорт-лист-памятка, не юридическая консультация. Для каждого
> файла сохраняйте `source_url`, лицензию, автора, дату скачивания и строку атрибуции в
> `asset_manifest`. Для CC BY / CC BY-SA обязательны атрибуция и ссылка на лицензию; для
> BY-SA производные распространяются на тех же условиях. У Pexels/Pixabay лицензия покрывает
> авторское право, но не заменяет права на изображённых людей и товарные знаки — поэтому в
> шорт-лист взяты кадры без них (или с явным кропом).

## Сводка по источникам

| Источник | Кол-во | Видео | Фото/иллюстрации | Лицензии |
|---|---:|---:|---:|---|
| Wikimedia Commons | 5 | 0 | 5 | CC BY 2.0, CC BY-SA 2.0/3.0/4.0 |
| Internet Archive (Prelinger) | 3 | 3 | 0 | Public domain |
| Library of Congress | 4 | 0 | 4 | No known restrictions on publication (FSA/OWI, NPCC, Gottscho-Schleisner) |
| NARA | 4 | 0 | 4 | Public domain (US Government work, Unrestricted) |
| Pexels | 4 | 2 | 2 | Pexels License |
| Pixabay | 4 | 1 | 3 | Pixabay Content License |
| **Итого** | **24** | **6** | **18** | |

---

## 1. Wikimedia Commons — 5 материалов

### C1. Пустой торговый центр Staunton Mall, Вирджиния, 2020 (фото)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:Dead_mall_2020.jpg>
- **Лицензия:** CC BY-SA 2.0 — <https://creativecommons.org/licenses/by-sa/2.0/>.
- **Автор/источник:** Mike Kalasnik, Wikimedia Commons.
- **Дата материала / проверки:** 2020-06-28 / 2026-12-19.
- **Что на кадре:** пустой зал торгового центра: карусель/декоративный киоск, закрытые стойки, пустая плитка; людей и читаемых брендовых вывесок нет (мелкая жёлтая табличка — техническая, не логотип).
- **Тип сцены:** `abstract metaphor`, `before/after` (зал, из которого ушли покупатели), `архивная вставка`.

### C2. Пустой атриум торгового центра с пальмой, 2018 (фото)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:Dead_mall_643794.jpg>
- **Лицензия:** CC BY 2.0 — <https://creativecommons.org/licenses/by/2.0/>.
- **Автор/источник:** Jacob, Wikimedia Commons.
- **Дата материала / проверки:** 2018-12-08 / 2026-12-19.
- **Что на кадре:** пустой многоуровневый атриум: пальма в кадке, закрытые витрины, синие/зелёные панели; людей и читаемых логотипов нет.
- **Тип сцены:** `abstract metaphor`, `before/after`, `архивная вставка`.

### C3. Пустое помещение магазина в Cincinnati, 2019 (фото)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:Dead_mall_store.jpg>
- **Лицензия:** CC BY-SA 4.0 — <https://creativecommons.org/licenses/by-sa/4.0/>.
- **Автор/источник:** BornToZucc, Wikimedia Commons.
- **Дата материала / проверки:** 2019-08-02 / 2026-12-19.
- **Что на кадре:** полностью освобождённый магазин: белые стены, светлый пол, одинокие столы/стойка, тёмный проём в глубине; людей, вывесок и логотипов нет.
- **Тип сцены:** `abstract metaphor`, `before/after` (опустевшая торговая точка), `diagram/chart` (пустое пространство под подпись/цифру).

### C4. Пустой коридор Tallahassee Mall, Флорида, 2014 (фото)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:Empty_Hallway,_Tallahassee_Mall.JPG>
- **Лицензия:** CC BY-SA 3.0 — <https://creativecommons.org/licenses/by-sa/3.0/>.
- **Автор/источник:** Michael Rivera, Wikimedia Commons.
- **Дата материала / проверки:** 2014-03-29 / 2026-12-19.
- **Что на кадре:** длинный пустой коридор молла: деревянные лавочки, закрытые витрины, глянцевая плитка; людей нет; мелкие плакаты/таблички в глубине не читаются (при необходимости — кроп/размытие).
- **Тип сцены:** `before/after`, `abstract metaphor`, `архивная вставка`.

### C5. Закрытая витрина/фасад магазина в Lakeshore Mall, Висконсин, 2015 (фото)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:Empty_Storefront,_Lakeshore_Mall_-_Flickr_-_MichaelSteeber.jpg>
- **Лицензия:** CC BY-SA 2.0 — <https://creativecommons.org/licenses/by-sa/2.0/>.
- **Автор/источник:** Michael Steeber, Wikimedia Commons.
- **Дата материала / проверки:** 2015-09-01 / 2026-12-19.
- **Что на кадре:** тёмная закрытая витрина с бирюзовыми стёклами и деревянными рамами, пустой пол перед ней; людей и вывесок/логотипов нет (в описании упомянут бывший арендатор, но в кадре его бренд не виден).
- **Тип сцены:** `before/after`, `abstract metaphor`, `архивная вставка`.

---

## 2. Internet Archive (Prelinger Archives) — 3 видео

### IA1. «Shopping Can Be Fun: A New Concept in Merchandising» (1957)
- **Прямая ссылка:** <https://archive.org/details/Shopping1957>
- **Прямой файл:** <https://archive.org/download/Shopping1957/Shopping1957_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** George H. Kelley (producer/photographer); Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** 1957 / 2026-12-19.
- **Что на кадре (брать только безлюдный фрагмент):** цветной рекламно-учебный фильм о торговом центре Hillsdale (San Mateo, Калифорния) в эпоху расцвета моллов. Чистый фрагмент без лиц и брендовых вывесок: около **0:50–1:20** — вид сверху на огромную парковку, забитую автомобилями, и крыши торгового центра. В остальных частях есть покупатели и вывески (Macy's, GallenKamp Shoes и др.) — их не использовать.
- **Тип сцены:** `before/after` (пик эпохи торговых центров как «до»), `архивная вставка`, `abstract metaphor` (парковка/масштаб).

### IA2. «Dollar Store» (сырой сток-материал, без даты)
- **Прямая ссылка:** <https://archive.org/details/dollar_store>
- **Прямой файл:** <https://archive.org/download/dollar_store/dollar_store_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** автор/создатель в метаданных не указан; Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** дата съёмки в метаданных IA не указана (описание: «shopping scenes from a bygone era») / 2026-12-19.
- **Что на кадре (брать только безлюдный фрагмент):** цветное немое сток-кино о магазине низких цен: стеллажи с мелкими товарами, ценники, ряды полок. Безлюдные планы: около **1:50–2:55** (полки/ценники без покупателей и продавцов). Не использовать 0:10–1:40 — там в кадре женщина-покупательница (лицо). Если на упаковках проступают читаемые товарные знаки — кроп/размытие.
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (полки/товар как «прошлая розница»), `before/after`.

### IA3. «American Fashion and Department Stores: The Pro-Mass Production View (Part I)» (без даты)
- **Прямая ссылка:** <https://archive.org/details/american_fashion_dept_1>
- **Прямой файл:** <https://archive.org/download/american_fashion_dept_1/american_fashion_dept_1_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** создатель в метаданных не указан; по описанию Prelinger — предположительно спонсированный фильм Montgomery Ward; Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** дата в метаданных IA не указана (описание Prelinger; плёнка середины XX века) / 2026-12-19.
- **Что на кадре (брать только архивный фрагмент):** около **7:20–7:35** — историческая кинохроника/архивный кадр многолюдного универмага: ярусные галереи, люстры, прилавки и толпа маленьких фигур прошлого (лица неразличимы, это не современники). Читаемых логотипов/вывесок в выбранном фрагменте нет. Не использовать современные сцены совещаний с крупными лицами и кадры с вывеской Montgomery Ward.
- **Тип сцены:** `before/after` (универмаг «до» эпохи упадка), `архивная вставка`.

---

## 3. Library of Congress — 4 материала

### L1. Касса и пустые полки закрытого магазина, Babbitt, Minnesota, 1937 (фото)
- **Прямая ссылка:** <https://www.loc.gov/item/2017780390/>
- **Прямой файл:** <https://tile.loc.gov/storage-services/service/pnp/fsa/8b36000/8b36700/8b36791v.jpg>
- **Лицензия:** No known restrictions. For information, see U.S. Farm Security Administration/Office of War Information Black & White Photographs — <https://www.loc.gov/rr/print/res/071_fsab.html>.
- **Автор/источник:** Russell Lee, photographer; FSA/OWI Collection, Library of Congress (LC-DIG-fsa-8b36791).
- **Дата материала / проверки:** август 1937 / 2026-12-19.
- **Что на кадре:** опустевший магазин в шахтёрском городке: пустые деревянные полки, прилавок и старый кассовый аппарат. **Важно:** на аппарате читается логотип NCR / National Cash Register — обязательный кроп только по пустым полкам/прилавку или ретушь шильдика; в остальном людей и брендов нет.
- **Тип сцены:** `abstract metaphor` (пустая касса/полки — «конец торговли»), `before/after`, `архивная вставка`.

### L2. Витрина универмага с платками-головными уборами, 1910–1926 (фото)
- **Прямая ссылка:** <https://www.loc.gov/item/2016825647/>
- **Прямой файл:** <https://tile.loc.gov/storage-services/service/pnp/npcc/32200/32258v.jpg>
- **Лицензия:** No known restrictions on publication. For more information, see National Photo Company Collection — <https://www.loc.gov/rr/print/res/275_npco.html>.
- **Автор/источник:** National Photo Company Collection, Library of Congress (LC-DIG-npcc-32258).
- **Дата материала / проверки:** ок. 1910–1926 / 2026-12-19.
- **Что на кадре:** большая стеклянная витрина универмага: бумажные платки/салфетки, разложенные на подиумах и декоративных подставках, ценовые карточки; отражения улицы в стекле, людей в фокусе нет, брендовых вывесок нет.
- **Тип сцены:** `архивная вставка`, `before/after` (витрина эпохи расцвета универмагов).

### L3. Пустой интерьер универмага (Mangel's), Филадельфия, 1942 (фото)
- **Прямая ссылка:** <https://www.loc.gov/item/2018741502/>
- **Прямой файл:** <https://tile.loc.gov/storage-services/service/pnp/gsc/5a08000/5a08900/5a08934r.jpg>
- **Лицензия:** No known restrictions on publication. For information, see Gottscho-Schleisner Collection — <https://hdl.loc.gov/loc.pnp/res.104.gott>.
- **Автор/источник:** Gottscho-Schleisner, Inc., photographer; Gottscho-Schleisner Collection, Library of Congress (LC-G612-T-42747).
- **Дата материала / проверки:** 20 августа 1942 / 2026-12-19.
- **Что на кадре:** пустой зал универмага: витрина-аквариум из стеклянных рам, зеркальные колонны, узорчатый ковролин; людей и читаемых вывесок/логотипов нет (название магазина есть только в музейной записи, не в кадре).
- **Тип сцены:** `abstract metaphor` (пустой торговый зал), `before/after`, `архивная вставка`.

### L4. Интерьер торгового центра Cortez Plaza, Брейдентон, Флорида, 1959 (фото)
- **Прямая ссылка:** <https://www.loc.gov/item/2018731241/>
- **Прямой файл:** <https://tile.loc.gov/storage-services/service/pnp/gsc/5a27000/5a27100/5a27168r.jpg>
- **Лицензия:** No known restrictions on publication. For information, see Gottscho-Schleisner Collection — <https://hdl.loc.gov/loc.pnp/res.104.gott>.
- **Автор/источник:** Gottscho-Schleisner, Inc., photographer; Gottscho-Schleisner Collection, Library of Congress (LC-G613-74854).
- **Дата материала / проверки:** ноябрь 1959 / 2026-12-19.
- **Что на кадре:** пустая крытая галерея торгового центра: колонны, клумбы, скамейки, витрины по сторонам; людей нет; мелкие вывески магазинов в глубине не читаются (при необходимости — кроп по архитектуре/клумбам).
- **Тип сцены:** `before/after` (ранний молл как «до»), `архивная вставка`, `abstract metaphor`.
