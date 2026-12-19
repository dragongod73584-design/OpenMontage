# Footage-shortlist: corporate-falls-topic-04 — упадок печатной прессы США

Дата сбора и проверки ссылок: **2026-12-19**.
Ветка: `track/topic04-footage-shortlist` (от `origin/main`, worktree).
Объём: **24 материала** (17 фото/иллюстраций/сканов + 7 видео) из 6 легальных источников:
Wikimedia Commons, Internet Archive, Library of Congress, NARA, Pexels, Pixabay.

Задача: подобрать конкретные архивные и стоковые кадры для темы `corporate-falls-topic-04`
(кризис/упадок печатной прессы США) **без узнаваемых живых людей и без логотипов брендов**.
Общие сцены печати, газет, редакций, типографий, киосков и упадка торговых точек допускаются.
Конкретные лица, вывески/мастхеды газет и товарные знаки в полезный кадр не включаются; где они
попадают в исходный скан/фото, в карточке указан обязательный кроп.

## Как проверялись ссылки и лицензии

- **Wikimedia Commons:** страница файла и API `imageinfo`/`extmetadata` (лицензия, автор, дата,
  размер) — HTTP 200, проверено 2026-12-19.
- **Internet Archive:** страница item’а, metadata API (`licenseurl`, `date`, `creator`, коллекция
  Prelinger) и прямой MP4 (HTTP 200) — проверено 2026-12-19.
- **Library of Congress:** item JSON (`?fo=json`, поля `rights_advisory`, `date`, `reproduction_number`)
  и прямые JPEG на `tile.loc.gov` (HTTP 200). Прямой `curl` к `www.loc.gov` получает Cloudflare
  `403 Just a moment...`, поэтому страницы читались через `r.jina.ai` 2026-12-19; сами item’ы
  и изображения доступны.
- **NARA:** Catalog API (`catalog.archives.gov/proxy/records/search?naId=...`) и прямые файлы
  `catalog.archives.gov/medialz/...` (HTTP 200); поле `useRestriction` у всех выбранных —
  `Unrestricted`, проверено 2026-12-19.
- **Pexels / Pixabay:** страницы материалов и лицензии читались через `r.jina.ai` 2026-12-19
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
| Wikimedia Commons | 5 | 0 | 5 | Public domain, CC BY 2.0, CC BY-SA 2.0 |
| Internet Archive (Prelinger) | 3 | 3 | 0 | Public domain |
| Library of Congress | 4 | 0 | 4 | No known restrictions on publication (US Gov / HABS-HAER) |
| NARA | 4 | 0 | 4 | Public domain (US Government work, Unrestricted) |
| Pexels | 4 | 2 | 2 | Pexels License |
| Pixabay | 4 | 2 | 2 | Pixabay Content License |
| **Итого** | **24** | **7** | **17** | |

---

## 1. Wikimedia Commons — 5 материалов

### C1. Зал ротационных печатных машин, 1927 (фото)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:1927_anonym_Fotografie_Anzeiger-Hochhaus,_Rotation.webp>
- **Лицензия:** Public domain (страница Commons; анонимная фотография 1927 г.).
- **Автор/источник:** неизвестный автор (anonymous); описание со ссылкой на Historisches Museum Hannover, Wikimedia Commons.
- **Дата материала / проверки:** 1927 / 2026-12-19.
- **Что на кадре:** длинный зал ротационных печатных машин («Rotation»), металлические станины, бумажные рулоны, потолочные светильники; в глубине несколько мелких исторических фигур 1927 года (не современники, лица не читаются), читаемых логотипов нет. Для строгого варианта — кроп по оборудованию/дальняя затемнённая часть без фигур.
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (индустриальный зал печати как «исчезающая эпоха»).

### C2. Закрытый газетный киоск на станции Alewife, 2023 (фото)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:Closed_newsstand_at_Alewife_station,_May_2023.jpg>
- **Лицензия:** CC BY-SA 2.0 — <https://creativecommons.org/licenses/by-sa/2.0/>.
- **Автор/источник:** Todd Van Hoosear, Wikimedia Commons.
- **Дата материала / проверки:** 2023-05-07 / 2026-12-19.
- **Что на кадре:** закрытый газетный киоск в вестибюле станции: опущенная металлическая решётка, тёмно-серый/белый корпус, красная лента с общими словами «MAGAZINES · CIGARETTES · CANDY», пустая плитка. **Кроп:** убрать левый край с мелкой фигурой в глубине и верхнюю левую табличку «alewife news»; после кропа — только закрытый фасад/решётка без людей и названий.
- **Тип сцены:** `before/after`, `abstract metaphor` (закрытая точка продажи прессы).
- **Атрибуция:** `Todd Van Hoosear, CC BY-SA 2.0, Wikimedia Commons`; при адаптации — ShareAlike.

### C3. Техническая гравюра ротационной машины Hoe, 1911 (иллюстрация)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:EB1911_Printing_-_Hoe%27s_Double_Octuple_Rotary_Machine.jpg>
- **Лицензия:** Public domain (иллюстрация из Encyclopaedia Britannica, 1911; на странице Commons — Public domain).
- **Автор/источник:** художник не указан; Encyclopaedia Britannica (1911), Wikimedia Commons.
- **Дата материала / проверки:** 1911 / 2026-12-19.
- **Что на кадре:** чёрно-белая техническая гравюра «Hoe's Double Octuple Rotary Machine»: длинная линия печатных секций/цилиндров, схема механизма; людей и логотипов брендов нет, только технические подписи.
- **Тип сцены:** `diagram/chart` (как устроена ротационная печать / масштаб машины), `архивная вставка`.

### C4. Гравюра «Newspaper printing press in use», США, 1878 (иллюстрация)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:Etching_of_newspaper_printing_press_in_use_United_States_1878.jpg>
- **Лицензия:** Public domain (страница Commons; печать 1878 г.).
- **Автор/источник:** Newspapers.com (загрузка/источник), оригинальная гравюра 1878-11-28, Wikimedia Commons.
- **Дата материала / проверки:** 1878-11-28 / 2026-12-19.
- **Что на кадре:** гравюра с ранней газетной печатной машиной в работе: большое колесо/цилиндры, станина, листы; историческая иллюстрация без узнаваемых живых людей и без читаемых брендов.
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (механическая печать XIX века).

### C5. Стеллажи с микрофильмами газет, 2011 (фото)
- **Прямая ссылка:** <https://commons.wikimedia.org/wiki/File:HPNL_Microfilm_Stacks_%287407982868%29.jpg>
- **Лицензия:** CC BY 2.0 — <https://creativecommons.org/licenses/by/2.0/>.
- **Автор/источник:** History, Philosophy, and Newspaper Library, University of Illinois, Wikimedia Commons.
- **Дата материала / проверки:** 2011-04-01 / 2026-12-19.
- **Что на кадре:** ряды коробок с микрофильмами газет на библиотечных стеллажах; людей нет; подписи на корешках — библиотечные шифры/названия, не логотипы брендов.
- **Тип сцены:** `abstract metaphor`, `before/after` (бумажная пресса → архив на микрофильмах).

---

## 2. Internet Archive (Prelinger Archives) — 3 видео

### IA1. «Printing» (1947), учебный фильм о полиграфии
- **Прямая ссылка:** <https://archive.org/details/Printing1947>
- **Прямой файл:** <https://archive.org/download/Printing1947/Printing1947_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** Holmes (Burton) Films, Inc.; Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** 1947 / 2026-12-19.
- **Что на кадре (брать только фрагменты без лиц):** ч/б учебный фильм о печатном производстве: ротационные/офсетные машины, подача бумаги, печатные формы, наборная касса. Чистые фрагменты без лиц: около **0:50–1:00** (печатный пресс/валики), **6:35–6:45** (руки и печатная форма/камень), **8:45–9:05** (наборная касса/руки). Не брать планы с лицами (например, ~1:05–1:15, 3:05–3:55, 5:20, 6:20–6:30, 6:55, 10:20–10:40).
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (руки/бумага/механизмы печати).
- **Примечание:** длительность ~10:41; перед финальным монтажом покадрово проверить выбранные секунды.

### IA2. «Newspaper Story» (1950), как делается газета
- **Прямая ссылка:** <https://archive.org/details/NewspaperSto>
- **Прямой файл:** <https://archive.org/download/NewspaperSto/NewspaperSto_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** Encyclopedia Britannica Films, Inc. (при участии Kenneth E. Olson, Northwestern University); Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** 1950 / 2026-12-19.
- **Что на кадре (без лиц и без мастхеда):** путь газетной истории от репортажа до печати; для вставок подходят только производственные планы: около **14:05–14:15** (бумажное полотно/рулон на машине), **14:55–15:05** (газетное полотно идёт по валикам), **15:45–15:55** (печатный узел/цилиндры). Не использовать планы с людьми/лицами и крупный план газеты с мастхедом «Rockford Morning Star» (~15:55–16:05).
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (поток бумаги/тираж).
- **Примечание:** длительность ~16:28; проверить выбранные секунды покадрово.

### IA3. «Typesetting: Linotype (Part I)» (ок. 1960), механическая вёрстка
- **Прямая ссылка:** <https://archive.org/details/Typesett1960>
- **Прямой файл:** <https://archive.org/download/Typesett1960/Typesett1960_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** Salesian Vocational and Technical Schools, Italy; Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** ок. 1960 / 2026-12-19.
- **Что на кадре (без лиц):** ч/б фильм о работе строкоотливных машин Linotype/Intertype: анимированная схема-разрез с подписями `DISTRIBUTION`, `CASTING`, `COMPOSITION`, крупные планы матриц/клавиатуры/отливного механизма и наборной кассы. Чистые фрагменты: около **6:15–6:45** (анимационная схема), **7:20–7:40** (матрицы/литеры), **12:05–12:20** (таблица/образцы), **13:35–14:10** (механизмы машины). Не брать сцену с человеком у газетного киоска (~1:45–1:55) и планы с руками/лицами, если нужен строго безлюдный кадр.
- **Тип сцены:** `diagram/chart` (цикл работы машины/схема), `архивная вставка`.
- **Примечание:** длительность ~17:51; технические подписи на схеме — общие термины, не логотипы.

---

## 3. Library of Congress — 4 материала

### L1. «[Newspapers coming off press]», 1936 (фото)
- **Прямая ссылка:** <https://www.loc.gov/item/2016882201/>
- **Прямой файл:** <https://tile.loc.gov/storage-services/service/pnp/hec/40200/40220v.jpg>
- **Лицензия:** No known restrictions on publication (LoC, Harris & Ewing Photographs, права/ограничения: <https://www.loc.gov/rr/print/res/140_harr.html>).
- **Автор/источник:** Harris & Ewing, photographer; Harris & Ewing Collection, Prints & Photographs Division, Library of Congress (LC-DIG-hec-40220).
- **Дата материала / проверки:** март 1936 / 2026-12-19.
- **Что на кадре:** крупный план газетного полотна, идущего через валики ротационной машины; готовые листы веером выходят на транспортёр; людей нет, читаемых мастхедов/логотипов нет (только газетный текст).
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (бумажный поток/тираж).

### L2. «Newspaper publishing — N.Y. Herald: Corner of press room», 1902 (фото)
- **Прямая ссылка:** <https://www.loc.gov/item/2004670982/>
- **Прямой файл:** <https://tile.loc.gov/storage-services/service/pnp/ds/16000/16066v.jpg>
- **Лицензия:** No known restrictions on publication (George Grantham Bain Collection, Library of Congress).
- **Автор/источник:** George Grantham Bain Collection, Library of Congress (LC-DIG-ds-16066).
- **Дата материала / проверки:** 1902 / 2026-12-19.
- **Что на кадре:** угол печатного цеха газеты: большие ротационные машины, бумажные полотна, стопки бумаги; людей в самом снимке нет. **Кроп:** верхняя служебная карточка с подписью «N.Y. Herald» и номером LC — обрезать, использовать только фотографию цеха.
- **Тип сцены:** `архивная вставка`, `before/after` (старая типография как «до»).

### L3. «Old Newspaper Plant, Planters Street, Camden, Wilcox County, AL» (HABS, фото)
- **Прямая ссылка:** <https://www.loc.gov/item/al0811/>
- **Прямой файл:** <https://tile.loc.gov/storage-services/service/pnp/habshaer/al/al0800/al0811/photos/007371pv.jpg>
- **Лицензия:** No known restrictions on images made by the U.S. Government; images copied from other sources may be restricted (HABS, <https://www.loc.gov/rr/print/res/114_habs.html>).
- **Автор/источник:** Historic American Buildings Survey (HABS), survey AL-174, Library of Congress.
- **Дата материала / проверки:** документация HABS составлена после 1933 (дата конкретного кадра в записи не указана) / 2026-12-19.
- **Что на кадре:** небольшое старое деревянное здание бывшей газетной типографии с крыльцом и колоннами; людей, вывесок и логотипов нет.
- **Тип сцены:** `before/after`, `abstract metaphor`, `архивная вставка` (заброшенная/старая редакция).

### L4. «H. Goaziou Printshop», Charleroi, PA (HAER, фото)
- **Прямая ссылка:** <https://www.loc.gov/item/pa4097/>
- **Прямой файл:** <https://tile.loc.gov/storage-services/service/pnp/habshaer/pa/pa4000/pa4097/photos/579304pv.jpg>
- **Лицензия:** No known restrictions on images made by the U.S. Government; images copied from other sources may be restricted (HAER, <https://www.loc.gov/rr/print/res/114_habs.html>).
- **Автор/источник:** Historic American Engineering Record (HAER), survey PA-643, photographer Jet Lowe; Library of Congress.
- **Дата материала / проверки:** документация HAER после 1968 (дата конкретного кадра в записи не указана) / 2026-12-19.
- **Что на кадре:** пустой интерьер старой типографии: ряды ручных/плоскостных печатных станков, наборные кассы, бумагорезальное оборудование; людей и читаемых вывесок/логотипов нет.
- **Тип сцены:** `before/after`, `abstract metaphor`, `архивная вставка` (опустевший печатный цех).
