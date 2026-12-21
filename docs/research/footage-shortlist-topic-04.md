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

### IA4. «Learning to Set Type» (1959), ручной набор и наборные кассы (video)
- **Прямая ссылка:** <https://archive.org/details/Learning1959>
- **Прямой файл:** <https://archive.org/download/Learning1959/Learning1959_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** Whitten-Appleton, Inc. (при поддержке California Vocational Foundation); Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** 1959 / 2026-12-19.
- **Что на кадре (только без лиц):** ч/б учебный фильм о ручном наборе: наборные кассы с ячейками литер, руки наборщика, верстатка и отдельные литеры. Чистые фрагменты без лиц: **1:15–1:35** (ячейки наборной кассы), **2:45–3:10** (руки и литеры), **5:00–5:55** (касса и руки), **8:15–9:40** (верстатка/литеры). Не брать планы с человеком у кассы (~0:45, 4:45, 6:15, 7:00).
- **Тип:** видео (`archival_video`).
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (ручной набор как уходящая технология).
- **Примечание:** длительность ~10:21; перед финальным монтажом проверить выбранные секунды покадрово.

### IA5. «Typesetting: Linotype (Part II)» (ок. 1960), механизмы Linotype/Intertype (video)
- **Прямая ссылка:** <https://archive.org/details/Typesett1960_2>
- **Прямой файл:** <https://archive.org/download/Typesett1960_2/Typesett1960_2_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** Salesian Vocational and Technical Schools, Italy; Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** ок. 1960 / 2026-12-19.
- **Что на кадре (без лиц):** ч/б продолжение фильма о строкоотливных машинах: крупные планы отливного/наборного механизма, матриц, шестерён, схемы-разрезы и перфолента. Чистые фрагменты: **0:45–1:45** (механизмы), **2:00–3:45** (схемы/разрез машины), **6:00–7:45** (механизмы), **8:30–11:45** (матрицы/механизмы), **13:15–14:15** (перфолента/механизмы), **15:30–16:30** (машина). Не использовать финальные титры с благодарностями компаниям (~16:45–17:11).
- **Тип:** видео (`archival_video`).
- **Тип сцены:** `diagram/chart` (схемы работы машины), `архивная вставка`.
- **Примечание:** длительность ~17:11; технические подписи — общие термины, не бренды; проверить выбранные секунды покадрово.

### IA6. «Industry on Parade: Paperman's Paper…» (ок. 1950-х), бумагоделательное производство (video)
- **Прямая ссылка:** <https://archive.org/details/papermans_paper>
- **Прямой файл:** <https://archive.org/download/papermans_paper/papermans_paper_512kb.mp4>
- **Лицензия:** Public domain (Prelinger Archives; `licenseurl: creativecommons.org/licenses/publicdomain/`).
- **Автор/источник:** National Association of Manufacturers (серия «Industry on Parade», PA8190); Prelinger Archives / Internet Archive.
- **Дата материала / проверки:** ок. 1950-х (точная дата в метаданных IA не указана) / 2026-12-19.
- **Что на кадре (без лиц и мастхедов):** ч/б выпуск о бумажном производстве: аэросъёмка бумажного комбината и бумагоделательная машина с рулонами. Чистые фрагменты: **2:40–2:55** (аэроплан комбината, без людей), **6:20–6:55** (машина и рулоны бумаги, без лиц). Не использовать планы с людьми, а также мастхеды «THE LOG» (~1:20) и «Ingalls News» (~4:20).
- **Тип:** видео (`archival_video`).
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (поток бумаги и промышленный масштаб).
- **Примечание:** длительность ~9:36; проверить выбранные секунды покадрово.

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

---

## 4. NARA (National Archives Catalog) — 4 материала

### N1. Linotype room, Adjutant General Printing Department, GHQ (1919, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/313163178>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/111-sc/Batch0013/Box885/111-SC-159065_001.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`, `accessRestriction: Unrestricted`).
- **Автор/источник:** U.S. Army Signal Corps (на карточке: фотограф Pvt. J. W. Morse, S.C.); NARA, Record Group 440, серия «Photographs of American Military Activities».
- **Дата материала / проверки:** 1919-05-28 / 2026-12-19.
- **Что на кадре:** зал с рядами строкоотливных машин Linotype в военном типографском отделе; в самой фотографии людей нет, читаемых логотипов нет. Скан — на монтажном листе слева с машинописной подписью; для кадра **кропить правую часть с фотографией** (или оставить карточку как архивный документ — это не бренд).
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (механическая наборная эпоха).

### N2. Патентный чертёж C. Kahler, ротационная печатная машина (1875)
- **Прямая ссылка:** <https://catalog.archives.gov/id/283060842>
- **Прямой файл:** <https://catalog.archives.gov/medialz/cartographic/rg-241/305888/Patent_302/305888-302-331.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. Patent Office; изобретатель C. Kahler; NARA, Record Group 241, «Utility Patent Drawings».
- **Дата материала / проверки:** 1875-07-20 / 2026-12-19.
- **Что на кадре:** лист 1 из 2 патента № 165,838: чертёж ротационной печатной машины в разрезе — цилиндры, шестерни, валы; надписи «C. KAHLER. Rotary Printing-Press. Patented July 20, 1875»; людей и логотипов брендов нет (по краям возможны библиотечные штампы/подписи — при желании кроп).
- **Тип сцены:** `diagram/chart`, `архивная вставка`.

### N3. Патентный чертёж J. Worms, ротационный пресс (1851)
- **Прямая ссылка:** <https://catalog.archives.gov/id/580668966>
- **Прямой файл:** <https://catalog.archives.gov/medialz/cartographic/rg-241/305888/Batch0047/rg-241_305888_8386_01.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. Patent Office; изобретатель J. Worms; NARA, Record Group 241, «Utility Patent Drawings».
- **Дата материала / проверки:** 1851-09-23 / 2026-12-19.
- **Что на кадре:** лист патентного чертежа ротационного пресса: схема цилиндров/прижимных механизмов, фигуры и подписи; людей и логотипов брендов нет.
- **Тип сцены:** `diagram/chart`, `архивная вставка`.

### N4. Патентный чертёж R. M. Hoe, печатная машина (1844)
- **Прямая ссылка:** <https://catalog.archives.gov/id/281093569>
- **Прямой файл:** <https://catalog.archives.gov/medialz/cartographic/rg-241/305888/Batch0007/rg-241_305888_3687_01.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. Patent Office; изобретатель R. M. Hoe; NARA, Record Group 241, «Utility Patent Drawings».
- **Дата материала / проверки:** 1844-07-30 / 2026-12-19.
- **Что на кадре:** патентный чертёж № 3687 большой печатной машины с зубчатым колесом и цилиндром; черно-белая техническая графика, без людей и логотипов брендов; по краям — архивные пометы, которые можно обрезать.
- **Тип сцены:** `diagram/chart`, `архивная вставка`.

### N5. «Press Used for Printing the Copies» (1976, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/6922207>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/064/518163/6922201/64_pf_4-11-76-a_005_a.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** National Archives and Records Administration; NARA, Record Group 64, серия «Photographs Documenting National Archives Program Activities, Ceremonies, and Observances».
- **Дата материала / проверки:** 1976-04-13 / 2026-12-19.
- **Что на кадре:** ч/б снимок небольшого ручного/плоскостного печатного станка в помещении (печать копий с медной пластины); людей, вывесок и логотипов нет.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (старый печатный станок).

### N6. «Exterior of Printing Plant, Mount Hope» (фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/100997056>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/185-G/99290311/185-G-1238.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** NARA, Record Group 185 (Records of the Panama Canal), серия «Photographs of the Construction of the Panama Canal».
- **Дата материала / проверки:** дата съёмки в метаданных NARA не указана (архивная запись Mount Hope) / 2026-12-19.
- **Что на кадре:** длинное деревянное промышленное здание типографии у железнодорожных путей; людей, читаемых вывесок и логотипов нет.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `before/after`, `архивная вставка` (печатное производство как объект).

### N7. «Printing and Bookbinding Shop», La Boca Occupational High School (1948, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/202800641>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/185-cz/185-cz-12-13-n-52-004h.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** NARA, Record Group 185 (Records of the Panama Canal), серия «Photographs Related to the Operation and Development of the Panama Canal Zone».
- **Дата материала / проверки:** 1948-07-20 / 2026-12-19.
- **Что на кадре:** пустой цех печати и переплёта: печатные станки, столы, стулья, оборудование; людей и логотипов нет.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (пустеющий/учебный печатный цех).

### N8. «View of the Printing Shop at Washington-Lee High School» (фото, ракурс 1)
- **Прямая ссылка:** <https://catalog.archives.gov/id/159139084>
- **Прямой файл:** <https://catalog.archives.gov/medialz/philadelphia/rg-021/279096/567892_2018-060.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** NARA, Record Group 21 (Records of District Courts of the United States), серия «Civil Case Files» (судебный exhibit по делу Constance Carter et al.).
- **Дата материала / проверки:** дата съёмки в метаданных NARA не указана / 2026-12-19.
- **Что на кадре:** пустая школьная типографская мастерская: наборные кассы, столы, печатное/переплётное оборудование; людей и читаемых брендов нет.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `архивная вставка`, `before/after` (учебная типография).

### N9. «View of the Printing Shop at Washington-Lee High School» (фото, ракурс 2)
- **Прямая ссылка:** <https://catalog.archives.gov/id/159139082>
- **Прямой файл:** <https://catalog.archives.gov/medialz/philadelphia/rg-021/279096/567892_2018-059.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** NARA, Record Group 21 (Records of District Courts of the United States), серия «Civil Case Files» (судебный exhibit по делу Constance Carter et al.).
- **Дата материала / проверки:** дата съёмки в метаданных NARA не указана / 2026-12-19.
- **Что на кадре:** тот же пустой печатный класс с другого ракурса: печатные станки, столы, инструменты; людей и логотипов нет.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (мастерская без учеников).

### N10. «Photograph of a Paper Mill» (фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/162123774>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/242-hf/242-HF-1029_001.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** NARA, Record Group 242 (National Archives Collection of Foreign Records Seized), серия «Miscellaneous Photographs».
- **Дата материала / проверки:** дата съёмки в метаданных NARA не указана / 2026-12-19.
- **Что на кадре:** крупный план бумагоделательной машины: валы, ролики, металлические конструкции и бумажное полотно; людей и читаемых логотипов нет.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (производство бумаги).

### N11. «Polluted Androscoggin River above Paper Mill at Cascade» (1973, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/550694>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/412-da/Batch0001/Box_21/412-DA-8209.tif>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** DOCUMERICA / U.S. Environmental Protection Agency; NARA, Record Group 412, серия DOCUMERICA.
- **Дата материала / проверки:** 1973-06-01 / 2026-12-19.
- **Что на кадре:** цветной пейзаж реки с бумажным комбинатом и трубой на берегу, пенистые стоки на воде; людей и логотипов нет (TIFF большого размера — для монтажа сделать рабочий JPEG-прокси).
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `before/after`, `abstract metaphor` (экологическая цена бумажной промышленности).

### N12. «Pulp & Paper Mills — Abandoned Pulp/Paper Mill» (карточка 130, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/7059210>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/095-gp/1001-1100/Box1021/5869/95-GP-5869-Box1021_130_001_AC.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. Forest Service; NARA, Record Group 95, серия «Photographs Relating to National Forests, Resource Management Practices, Personnel, and Cultural and Economic History».
- **Дата материала / проверки:** дата съёмки в метаданных NARA не указана (архивная карточка Forest Service) / 2026-12-19.
- **Что на кадре:** карточка USDA с ч/б фотографией заброшенной бумажной фабрики (деревянное здание в траве); людей и коммерческих логотипов нет. **Кроп:** использовать правую часть с фотографией, убрав поле карточки с печатью USDA и рукописными подписями (или оставить карточку как архивный документ).
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `before/after`, `abstract metaphor` (заброшенное производство).

### N13. «Pulp & Paper Mills — Abandoned Pulp/Paper Mill» (карточка 120, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/7059200>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/095-gp/1001-1100/Box1021/5869/95-GP-5869-Box1021_120_001_AC.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. Forest Service; NARA, Record Group 95, серия «Photographs Relating to National Forests, Resource Management Practices, Personnel, and Cultural and Economic History».
- **Дата материала / проверки:** дата съёмки в метаданных NARA не указана (архивная карточка Forest Service) / 2026-12-19.
- **Что на кадре:** карточка USDA с фотографией заброшенного участка бумажной фабрики/заводи; людей и коммерческих логотипов нет. **Кроп:** правая часть с фотографией, без поля карточки.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `before/after`, `abstract metaphor` (опустевшая промышленная площадка).

### N14. «Pulp & Paper Mills — Abandoned Pulp/Paper Mill» (карточка 118, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/7059198>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/095-gp/1001-1100/Box1021/5869/95-GP-5869-Box1021_118_001_AC.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. Forest Service; NARA, Record Group 95, серия «Photographs Relating to National Forests, Resource Management Practices, Personnel, and Cultural and Economic History».
- **Дата материала / проверки:** дата съёмки в метаданных NARA не указана (архивная карточка Forest Service) / 2026-12-19.
- **Что на кадре:** заброшенные деревянные постройки старой бумажной фабрики на пустыре; людей и коммерческих логотипов нет. **Кроп:** правая часть с фотографией, без поля карточки.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `before/after`, `abstract metaphor` (упадок бумажной промышленности).

### N15. «Pulp & Paper Mills — Abandoned Pulp/Paper Mill» (карточка 117, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/7059197>
- **Прямой файл:** <https://catalog.archives.gov/medialz/stillpix/095-gp/1001-1100/Box1021/5869/95-GP-5869-Box1021_117_001_AC.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** U.S. Forest Service; NARA, Record Group 95, серия «Photographs Relating to National Forests, Resource Management Practices, Personnel, and Cultural and Economic History».
- **Дата материала / проверки:** дата съёмки в метаданных NARA не указана (архивная карточка Forest Service) / 2026-12-19.
- **Что на кадре:** ч/б вид реки с остатками старой плотины/лесосплава и промышленными постройками вдали; людей и коммерческих логотипов нет. **Кроп:** правая часть с фотографией, без поля карточки.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `before/after`, `abstract metaphor` (остатки бумажного производства).

### N16. «Unloading Crane at Bowaters Paper Mill» (1954, фото)
- **Прямая ссылка:** <https://catalog.archives.gov/id/214442256>
- **Прямой файл:** <https://catalog.archives.gov/medialz/atlanta/rg-142/7130538/213234574/213234574-K-3236.jpg>
- **Лицензия:** Public domain (работа Правительства США; `useRestriction: Unrestricted`).
- **Автор/источник:** Tennessee Valley Authority; NARA, Record Group 142 (Records of the Tennessee Valley Authority), серия «Historic Photographs».
- **Дата материала / проверки:** 1954-06-30 / 2026-12-19.
- **Что на кадре:** грейферный кран разгружает древесину/щепу с баржи на реке; на барже внизу видна мелкая фигура рабочего (лицо не читается). **Кроп:** оставить верхнюю часть с краном/грейфером и рекой либо правый план баржи, исключив фигуру и регистрационные надписи на борту.
- **Тип:** фото (`archival_photo`).
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (сырьё для бумаги).

---

## 5. Pexels — 4 материала

### P1. Стопка сложенных газет, крупный план (фото)
- **Прямая ссылка:** <https://www.pexels.com/photo/close-up-of-stack-of-newspapers-5505718/>
- **Лицензия:** Pexels License — <https://www.pexels.com/license/> (бесплатно, включая коммерческое использование; атрибуция не обязательна, можно изменять).
- **Автор/источник:** Mike van Schoonderwalt, Pexels.
- **Дата материала / проверки:** дата публикации на странице не указана / 2026-12-19.
- **Что на кадре:** макро-стопка сложенных газет: слои бумаги, загибы, серо-белая гамма; читаемых мастхедов/логотипов и людей нет.
- **Тип сцены:** `abstract metaphor`, `before/after` (стопка бумаги как уходящий носитель).

### P2. Линия промышленных печатных машин в цеху (фото)
- **Прямая ссылка:** <https://www.pexels.com/photo/industrial-printing-machines-on-factory-floor-41088462/>
- **Лицензия:** Pexels License — <https://www.pexels.com/license/>.
- **Автор/источник:** Anastasia Samborskaya, Pexels.
- **Дата материала / проверки:** дата публикации не указана / 2026-12-19.
- **Что на кадре:** ряд современных листовых/офсетных печатных секций в производственном помещении, тёмно-зелёный и серый металл, пустой проход; людей нет, читаемых логотипов брендов нет (мелкие технические наклейки не читаются; при желании кроп по красочным аппаратам).
- **Тип сцены:** `архивная вставка` (современная печать как контраст), `abstract metaphor`.

### P3. Видео: печать газеты крупным планом (video)
- **Прямая ссылка:** <https://www.pexels.com/video/high-speed-newspaper-printing-process-close-up-38826405/>
- **Лицензия:** Pexels License — <https://www.pexels.com/license/>.
- **Автор/источник:** Somogro Bangladesh, Pexels.
- **Дата материала / проверки:** дата публикации не указана / 2026-12-19.
- **Что на кадре:** крупный план работающей ротационной печати: валики, бумажное полотно, металлические направляющие; людей и логотипов брендов нет.
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (механический ритм печати).

### P4. Видео: печатная машина и захваты листов (video)
- **Прямая ссылка:** <https://www.pexels.com/video/high-speed-paper-printing-press-in-action-29975893/>
- **Лицензия:** Pexels License — <https://www.pexels.com/license/>.
- **Автор/источник:** Everett Bumstead, Pexels.
- **Дата материала / проверки:** дата публикации не указана / 2026-12-19.
- **Что на кадре:** крупный план печатного пресса: металлические захваты/лапы прижимают лист, видна печатная секция; людей и логотипов брендов нет.
- **Тип сцены:** `архивная вставка`, `abstract metaphor` (машина как метафора индустрии).

---

## 6. Pixabay — 4 материала

### B1. Стопка газет на тёмном фоне (фото)
- **Прямая ссылка:** <https://pixabay.com/photos/article-journalism-3170210/>
- **Лицензия:** Pixabay Content License — <https://pixabay.com/service/license-summary/> (бесплатно, атрибуция не обязательна, можно изменять; нельзя продавать/раздавать файл как standalone).
- **Автор/источник:** moritz320, Pixabay.
- **Дата материала / проверки:** дата публикации не указана / 2026-12-19.
- **Что на кадре:** крупный план стопки сложенных газет на тёмном фоне; видны только края полос и обрывки газетного текста, без мастхедов/логотипов и людей.
- **Тип сцены:** `abstract metaphor`, `before/after`.

### B2. Наборная касса с литерами и верстатка (фото)
- **Прямая ссылка:** <https://pixabay.com/photos/case-angle-hook-letterpress-brief-705674/>
- **Лицензия:** Pixabay Content License — <https://pixabay.com/service/license-summary/>.
- **Автор/источник:** wilhei, Pixabay.
- **Дата материала / проверки:** дата публикации не указана / 2026-12-19.
- **Что на кадре:** деревянная наборная касса с ячейками свинцовых литер и верстаткой; в наборе — общая фраза-панграмма, читаемых логотипов и людей нет.
- **Тип сцены:** `kinetic typography`, `архивная вставка` (типографика/литеры).

### B3. Видео: газетная печатная машина (video)
- **Прямая ссылка:** <https://pixabay.com/videos/newspaper-printing-printing-press-390572/>
- **Лицензия:** Pixabay Content License — <https://pixabay.com/service/license-summary/>.
- **Автор/источник:** cozzene, Pixabay.
- **Дата материала / проверки:** дата публикации не указана / 2026-12-19.
- **Что на кадре:** работающая газетная ротационная машина: бумажное полотно, валики и печатные секции; людей и логотипов брендов нет.
- **Тип сцены:** `архивная вставка`, `abstract metaphor`.

### B4. Видео: абстрактная типографика NEWS (video)
- **Прямая ссылка:** <https://pixabay.com/videos/abstract-typography-news-98303/>
- **Лицензия:** Pixabay Content License — <https://pixabay.com/service/license-summary/>.
- **Автор/источник:** Gam-Ol, Pixabay.
- **Дата материала / проверки:** дата публикации не указана / 2026-12-19.
- **Что на кадре:** чёрно-белая анимированная типографика из повторяющегося слова «NEWS», вращающегося/складывающегося в текстурный паттерн; людей и логотипов брендов нет.
- **Тип сцены:** `kinetic typography`, `abstract metaphor`.

---

## 7. Что отбраковано и почему

- **NARA/IA `gov.archives.arc.54759` «ADVANCED NEWSPAPER TECHNOLOGY» (1979):** в описании IA заявлена печатная технология, но в реальном видео — пустынный/сельскохозяйственный сюжет (несоответствие метаданных). Исключён.
- **LoC `2016652541` «Rows of empty city desks… newspaper strike 1962–1963»:** идеальный визуал опустевшей редакции, но `rights_advisory` — «Publication may be restricted» (U.S. News & World Report Magazine Collection). В шорт-лист легальных ассетов не включён; можно использовать только как референс/цитату после отдельной правовой проверки.
- **NARA `536016` (newsstand, 1942):** читаемые мастхеды San Francisco Examiner / Oakland Tribune и портрет в газете — отклонено из-за брендов/лица.
- **NARA `355186487` «Typesetting Department» (1990):** узнаваемые люди и логотипы техники (Gateway/IBM) — отклонено.
- **NARA `209293676` «Printing Plant» (2002):** сотрудники в кадре и логотип IBM на оборудовании — отклонено.
- **Commons `CSH LIRR newsstand closed`:** вывеска «NEWS STATION INC.» — отклонено; **Alewife** взято с кропом вывески/фигуры.
- **Commons `A stack of newspapers.jpg` / `Stack of Newspapers DPLA`:** мастхед LA Times / Calvert Tribune — отклонено.
- **Pixabay `3262336`:** шильдик «ORIGINAL HEIDELBERG CYLINDER» — отклонено; **Pexels `6620991/6620993`:** шильдики и банки краски с брендами — отклонено.
- **Pixabay `122265/99856` и Pexels `12345283`:** газетные стойки с читаемыми немецкими мастхедами (Frankfurter Allgemeine, Süddeutsche Zeitung и др.) — отклонено.
- **Pixabay `5398`:** мелькает мастхед «Times» — отклонено.
- **Pexels/Commons кадры с людьми:** современные лица и крупные планы сотрудников не включались; в IA-фильмах оставлены только безлюдные/безликие фрагменты (см. таймкоды).

---

## 8. Итог

- **Найдено материалов:** **24** (17 фото/иллюстраций/сканов + 7 видео).
- **Проверка:** все страницы и лицензии сверены **2026-12-19**; прямые медиафайлы (Commons/IA/LoC/NARA) — HTTP 200, страницы LoC/Pexels/Pixabay проверены через reader из-за Cloudflare-блокировки автоматического curl.
- **Секреты:** API-ключи и приватные токены в документе не используются и не печатаются; ссылки только публичные.
- **Изменённый файл:** только `docs/research/footage-shortlist-topic-04.md`.

## 9. Дополнение 2026-12-19 — расширение шорт-листа до 39 материалов

- **Добавлено 15 материалов:** **3** новых `archival_video` (IA4–IA6, Internet Archive/Prelinger, public domain) и **12** архивных фото (N5–N16, NARA, public domain, `Unrestricted`). Итого в шорт-листе **39 материалов** (24 + 15), из них **10 видео** (IA1–IA6, P3–P4, B3; B4 — анимированная типографика, не реальное видео) и **29 фото/иллюстраций/сканов**.
- **Проверка:** все новые страницы, лицензии и прямые файлы проверены **2026-12-19**; прямые MP4/JPEG/TIFF отдавали HTTP 200.
- **Ограничения:** в новых материалах нет узнаваемых лиц и логотипов компаний; для видео указаны чистые таймкоды, для карточек NARA и фото с фигурой — обязательный кроп. Перед финальным монтажом проверить выбранные фрагменты покадрово.
- **Append-only:** старые строки не изменялись и не удалялись; новые записи добавлены в конец разделов 2 и 4 и в конец файла.
