# Source Material Guide — легальные архивные материалы, B-roll, данные и фактчекинг

Дата сбора: 2026-12-17/18. Трек B из `GOAL_DOC_RESEARCH.md`.
Каждый пункт сопровождается ссылкой; это исследование, а не юридическое заключение. Для сложных
случаев нужна консультация юриста по юрисдикции публикации.

## 0. Краткая карта решений

| Нужно | Где брать безопасно | Ключевое условие | Главный риск |
|---|---|---|---|
| Историческое фото/кадр | Wikimedia Commons, Library of Congress (Free to Use), NARA, Internet Archive (только с явной лицензией item) | Проверить лицензию **конкретного файла**, атрибуция, share-alike | Archive.org/«госсайт» ≠ автоматически public domain |
| Документ/отчёт компании | SEC EDGAR, IR-страница компании | Ссылаться на форму и дату; не копировать чужие графики и логотипы | Третьи-сторонние вложения в filing могут быть защищены |
| Нейтральный атмосферный B-roll | Pexels, Pixabay, стоки с подходящей лицензией; NASA/ESA — с ограничениями | Нет узнаваемых людей, логотипов, брендов; лицензия позволяет коммерческое использование | Лицензия стока не гарантирует model/property release |
| Пресс-кит компании | Обычно **нельзя** для монетизируемого видео без разрешения | Только editorial/news use, часто запрещён commercial use | «Editorial only» и монетизация = конфликт; fair use — защита post factum |
| График/цифры | Собрать сырые данные и построить свой график | Факты не защищены копирайтом; дизайн графика — может быть | Копирование оригинального дизайна графика = derivative work |
| Спорный факт | ≥2 независимых источника + описание разногласия | Атрибуция и честная формулировка | Повторные пересказы одного релиза ≠ независимые источники |

## 1. Архивные кадры и фото

### Wikimedia Commons

- Принимает только свободные лицензии или public domain: лицензия должна разрешать **коммерческое
  использование** и **производные произведения**; NC-only и ND-only не допускаются, fair use не
  принимается: [Commons: Project scope](https://commons.wikimedia.org/wiki/Commons:Project_scope),
  [Commons: Licensing](https://commons.wikimedia.org/wiki/Commons:Licensing).
- Файл должен быть свободен в США **и** стране происхождения; лицензия может требовать атрибуцию
  и/или share-alike (CC BY / CC BY-SA); CC0 не требует атрибуции:
  [Commons: Licensing](https://commons.wikimedia.org/wiki/Commons:Licensing),
  [Commons: Choosing a license](https://commons.wikimedia.org/wiki/Commons:Choosing_a_license).
- При переиспользовании: у каждого файла свои требования (кредит автора, название лицензии/ссылка,
  пометка об изменениях при share-alike); публичный домен атрибуции не требует, но provenance
  рекомендуется сохранять:
  [Commons: Reusing content outside Wikimedia](https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia/en).
- **Практика для нас**: брать только файлы с явным тегом лицензии на странице файла; сохранять
  `original_url`, автора, название лицензии, дату скачивания; не считать, что «картинка из
  Википедии» = PD.

### Internet Archive (archive.org)

- Archive **не гарантирует** статус прав и не даёт разрешения на использование; права задаются
  конкретным item'ом (часто загрузчиком) — смотрите описание item'а и значок Creative Commons:
  [Internet Archive Help: Rights](https://help.archive.org/help/rights).
- Terms of Use: пользователь сам отвечает за неинфринжмент/fair use; если на material заявлена
  CC или иная лицензия, можно использовать по её условиям (с оговоркой, что заявитель обычно не
  сам Archive): [Internet Archive Terms of Use](https://archive.org/about/terms).
- Многие фильмы/записи после 1923 года всё ещё под копирайтом; опираться на список «проверенных PD»
  можно только с оговоркой, что Archive не даёт гарантий:
  [Internet Archive Help: Movies and Videos — A Basic Guide](https://help.archive.org/help/movies-and-videos-a-basic-guide).
- Наш внутренний `lib/license_policy.py` уже трактует «Public Domain / CC (archive.org — verify per
  item)» как **unknown** до подтверждения конкретного item'а — это соответствует правилам Archive.

### Library of Congress (LOC)

- **Free to Use and Reuse Sets** — кураторские подборки, про которые LOC считает, что это public
  domain, no known copyright restrictions или очищено правообладателем для публичного использования;
  можно использовать без известных ограничений копирайта:
  [LOC: Free to Use and Reuse Sets](https://loc.gov/free-to-use/),
  [LOC Blog: Free to Use and Reuse](https://blogs.loc.gov/loc/2018/02/free-to-use-and-reuse-making-public-domain-and-rights-clear-content-easier-to-find/).
- Остальные цифровые коллекции могут быть защищены; у каждой коллекции свой rights statement:
  [LOC: Using Items from the Library's Website — Understanding Copyright](https://www.loc.gov/legal/understanding-copyright).
- Работы федерального правительства США (созданные служащими при исполнении обязанностей) обычно не
  защищены копирайтом в США; LOC указывает, что при отсутствии иных пометок его U.S. Government
  works доступны под CC0 1.0: [LOC: Using Items](https://www.loc.gov/legal/understanding-copyright).
- LOC обычно **не является** правообладателем и не может выдать разрешение на copyrighted items;
  указывать LOC как автора/правообладателя не следует — это архив-источник:
  [LOC Duplication Services: Copyright Restrictions](https://lcweb.loc.gov/duplicationservices/copyright).

### National Archives (NARA, США)

- Большинство оцифрованных изображений и правительственных записей — public domain в США, но не все:
  проверять поле **Use Restriction(s)** в каталоге; часть материалов получена от третьих сторон и
  может быть защищена, NARA не выдаёт письменных гарантий PD:
  [NARA FAQ — Copyright](https://www.archives.gov/faqs),
  [NARA: Permissions / Rights for Use of Special Media Records](https://www.archives.gov/research/motion-pictures/permissions).
- NARA прямо предупреждает: special media (кино, фото, аудио) могут содержать copyrighted material,
  donated collections, presidential records с ограничениями; ответственность за проверку прав — на
  пользователе: [36 CFR § 1254.62](https://www.ecfr.gov/current/title-36/chapter-XII/subchapter-C/part-1254/subpart-C/subject-group-ECFR0020ea7f269e03c/section-1254.62),
  [NARA Permissions](https://www.archives.gov/research/motion-pictures/permissions).
- Права на изображение/публичность людей (publicity/privacy) могут существовать отдельно от
  копирайта; для коммерческого использования NARA советует связаться с изображёнными или их
  представителями: [NARA: Privacy and Use Policies](https://www.archives.gov/global-pages/privacy.html).
- Работы, созданные NARA как federal government works, доступны под CC0 1.0; атрибуция
  приветствуется, но не обязательна:
  [NARA: Privacy and Use Policies](https://www.archives.gov/global-pages/privacy.html).

### Национальные архивы вне США и государственные материалы

- Защита авторских прав на государственные работы **различается по странам**: американский
  принцип «federal works not copyrighted» не действует автоматически на местные/state government
  материалы и за пределами США; проверять локальное законодательство и права третьих лиц:
  [USAGov: Copyright and federal government materials](https://www.usa.gov/copyrighted-government-works).
- Для не-США архивов нужно проверять их собственные условия (многие европейские архивы используют
  CC BY / CC BY-SA, но не все; национальные архивы могут требовать лицензию/оплату). Архивный
  документ сам по себе не означает PD (например, Archive.org выше).

### Пресс-киты и медиа-материалы компаний

Реальные условия разных компаний:

| Компания | Условия (кратко) | Источник |
|---|---|---|
| Nasdaq | лицензия только для **editorial purposes**, атрибуция «courtesy of Nasdaq», без model/property releases, запрещено наносить ущерб/дискредитировать | [Nasdaq Press Kit Terms](https://www.nasdaq.com/nasdaq-press-kit-terms-and-conditions) |
| Optum | только editorial use прессой/журналистами в связи с материалом об Optum; любые personal/commercial uses запрещены; logo нельзя менять/анимировать/обрезать | [Optum Terms of Use for Images and Logos](https://www.optum.com/en/newsroom/media-resources/terms-of-use-images-logos.html) |
| Siemens | только editorial/scientific purposes; commercial use или продажа третьим лицам запрещены; обязательна атрибуция Siemens AG; изменённые изображения — с кредитом | [Siemens Press Pictures: Copyright](https://press.siemens.com/global/en/article/press-pictures-copyright) |
| Nordstrom | для студентов и news media в связи с историей/статьёй о Nordstrom; **не** для publication covers, advertising, promotion или commercial purposes; кредит обязателен | [Nordstrom Multimedia Press Kits Disclaimer](https://press.nordstrom.com/media-disclaimer) |
| Pokémon (TPCi) | только editorial/informational; non-commercial; нельзя создавать производные, менять или использовать как самый заметный элемент | [Pokémon Assets Use Terms](https://press.pokemon.com/en/Assets-Use-Terms) |
| Bird Buddy | editorial use only для аккредитованных медиа; commercial/advertising/promotional запрещены; атрибуция обязательна | [Bird Buddy Media Kit](https://mybirdbuddy.com/media-kit) |

- **Вывод для канала**: «editorial use only» в пресс-ките не равно «можно в монетизируемом
  YouTube-документарии»: реклама/монетизация/промо — это коммерческий контекст, который такие
  лицензии часто исключают (см. Optum, Siemens, Nordstrom, Bird Buddy). Надёжный путь — запросить
  письменное разрешение или не использовать пресс-фото/логотипы, а делать авторскую 2D-графику и
  брать только документы/факты. Это согласуется с правилом ниши «не копировать логотипы; люди —
  только текстом/силуэтом» (`docs/NICHE_corporate-falls.md`).
- **Fair use — не разрешение, а защита в суде**: четыре фактора (цель/характер, природа работы,
  объём/существенность, влияние на рынок); коммерческое использование и нетрансформативное
  копирование ослабляют позицию; кредит и дисклеймеры сами по себе не делают использование
  fair use: [YouTube Help: Fair use on YouTube](https://support.google.com/youtube/answer/9783148),
  [YouTube Help: Common copyright myths](https://support.google.com/youtube/answer/2797449),
  [U.S. Copyright Office: Fair Use Index](https://www.copyright.gov/fair-use/).
- **Documentary Filmmakers' Statement of Best Practices in Fair Use** (AIVF, IFP, IDA и др.,
  American University) выделяет 4 класса ситуаций, включая использование copyrighted material в
  историческом повествовании; условия: материал служит критической/иллюстративной функции, нет
  адекватной замены, лицензия недоступна или чрезмерна, использование не более необходимого, фильм
  не опирается преимущественно на один источник, правообладатель идентифицирован:
  [CMSI: Documentary Filmmakers' Statement](https://cmsimpact.org/code/documentary-filmmakers-statement-of-best-practices-in-fair-use/),
  [PDF](https://documentary.org/sites/default/files/images/articles/Documentary-Filmmakers.pdf).
  Это ориентир для исключительных случаев, а не основа для массового использования чужих
  пресс-кадров в регулярном шоу; для публикации на YouTube остаётся риск Content ID/claim.

### SEC EDGAR (документы и отчёты)

- SEC: «All Government-created content on sec.gov and EDGAR public filing content are free to access
  and reuse»; очень небольшие исключения (например, stock art на самом сайте); просьба цитировать
  SEC как источник: [SEC Webmaster FAQ](https://www.sec.gov/about/webmaster-frequently-asked-questions).
- Условия распространения: информацию с sec.gov можно копировать и распространять без разрешения
  SEC; просьба не использовать печать/логотипы SEC и не использовать товарные знаки SEC/EDGAR в
  названии бизнеса/домена; уважать rate limit (≤10 запросов/с) и User-Agent:
  [SEC Website Dissemination / Privacy Policy](https://www.sec.gov/privacy).
- **Осторожно с вложениями**: публичный доступ к filing не означает, что любые третьи-сторонние
  формы/документы внутри потеряли копирайт; суд в *ISDA v. Socratek* (S.D.N.Y. 2010) отказал в
  отклонении иска о копировании copyrighted форм, поданных в SEC и доступных через EDGAR:
  [Pattishall summary of ISDA v. Socratek](http://www.pattishall.com/pdf/8-17-10_Copyright_Infringement_in_Edgar_Docs_Blog_Post.pdf),
  [Altss: SEC and research reuse terms](https://altss.com/blog/public-investment-documents-access-reuse-terms).
- **Практика для нас**: использовать EDGAR для цифр/цитат/скриншотов собственных отчётов компании
  (10-K/10-Q/8-K), указывать форму, период и ссылку; не копировать чужие эксели/графики/формы
  целиком; логотип SEC не использовать; для скриншотов лучше брать таблицы самой компании с
  подписью «Source: Form 10-K FY2017, SEC EDGAR».

## 2. Бесплатный B-roll и стоковые видео

### Pexels

- Лицензия: бесплатно для личных и коммерческих целей, атрибуция не обязательна, можно изменять:
  [Pexels License](https://www.pexels.com/license/),
  [Pexels Help: What is the license?](https://help.pexels.com/hc/en-us/articles/360042295174).
- Ограничения: нельзя делать узнаваемых людей объектами «плохого света»/оскорбительного контекста;
  нельзя продавать неизменённые копии; нельзя подразумевать endorsement людьми/брендами; нельзя
  использовать как часть товарного знака/названия бизнеса:
  [Pexels License](https://www.pexels.com/license/),
  [Pexels Help: Rules](https://help.pexels.com/hc/en-us/articles/360042332714).
- **Важно**: изображённые торговые марки, логотипы и бренды могут быть защищены; для commercial
  project в связи с товарами/услугами их нельзя использовать; права третьих лиц (identifiable
  people, logos, brands, buildings) могут требовать consent:
  [Pexels Help: Commercial project](https://help.pexels.com/hc/en-us/articles/360042295214),
  [Pexels Terms of Service](https://www.pexels.com/terms-of-service).

### Pixabay

- Pixabay Content License: бесплатно, commercial + non-commercial, без обязательной атрибуции, можно
  изменять; нельзя продавать/распространять Standalone (включая просто фильтр/кроп/изменение
  цвета), нельзя использовать trademarks/logos/brands в commercial use, нельзя выдавать за
  endorsement:
  [Pixabay Content License](https://pixabay.com/service/license),
  [Pixabay Terms of Service](https://pixabay.com/service/terms).
- Контент, опубликованный до 9 января 2019, под CC0; после — Content License:
  [Pixabay Terms](https://pixabay.com/service/terms), разбор:
  [FrameOS: Free Stock Video Sites in 2026](https://frameos.studio/blog/free-stock-video-sites).
- Pixabay предупреждает: depicted content может быть защищён trademark/publicity/privacy правами;
  для узнаваемых людей лучше запросить model release у автора; платформа не гарантирует наличие
  релизов: [Pixabay FAQ](https://pixabay.com/service/faq/),
  [Pixabay Blog: Intellectual Property Explained](https://pixabay.com/blog/posts/intellectual-property-explained-441).

### Videvo → Magnific

- Исторически у Videvo были лицензии Royalty-Free / Videvo Attribution / CC-BY 3.0 и метки
  «Editorial Use Only»; редакционные клипы нельзя использовать в коммерческих проектах:
  [Videvo Help: License Types and Usage](https://help.videvo.net/article/27-license-types-and-usage),
  [Videvo Terms](https://www.videvo.net/a/terms-and-conditions).
- По состоянию на 2026 Videvo/Mazwai перенаправляют на библиотеку **Magnific** (Freepik купил
  Videvo в 2022, ребрендинг Freepik → Magnific в апреле 2026); бесплатное использование требует
  кредита, запрещён AI/ML training, лимиты скачиваний; старые скачанные клипы остаются под старой
  лицензией, если сохранить запись о скачивании:
  [FrameOS: Free Stock Video Sites in 2026](https://frameos.studio/blog/free-stock-video-sites),
  [Videvo Help](https://help.videvo.net/article/27-license-types-and-usage).
- **Практика**: фиксировать лицензию на дату скачивания (скриншот страницы/условий + файл), потому
  что условия сайтов меняются; для нас проще опираться на Pexels/Pixabay и собственные/архивные
  материалы с явной лицензией.

### NASA

- Контент NASA (изображения, аудио, видео) в целом **не защищён копирайтом в США**, но:
  - нельзя подразумевать endorsement NASA/её сотрудников;
  - эмблема Insignia (blue meatball), Logotype (worm), Seal защищены законом (14 CFR 1221) и не
    могут использоваться без разрешения;
  - для commercial use изображения с узнаваемыми людьми могут нарушать privacy/publicity — нужно
    разрешение;
  - некоторые материалы содержат стороннюю музыку/кадры под копирайтом;
  - NASA просит указывать источник:
  [NASA Images and Media Usage Guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media),
  [NASA Brand Guidelines](https://www.nasa.gov/nasa-brand-center/brand-guidelines).
- **Для нас**: нейтральные космические/атмосферные кадры без узнаваемых людей и без логотипов NASA
  можно использовать с кредитом «NASA», но не строить на них бренд-историю и не использовать лого.

### ESA

- По умолчанию изображения/видео на сайте ESA защищены копирайтом и разрешены для educational,
  editorial и/or informational use (включая документалки и новости) бесплатно **с обязательным
  кредитом ©ESA**; commercial use (реклама, развлечения, мерч) запрещён без письменной
  авторизации ESA:
  [ESA Terms for images and videos](https://www.esa.int/terms-and-conditions/terms-and-conditions-for-images-and-videos).
- Некоторые материалы явно выпущены под **CC BY-SA 3.0 IGO** — их можно использовать, включая
  коммерчески, при условии атрибуции, ссылки на лицензию, пометки об изменениях и распространения
  адаптаций под той же лицензией:
  [ESA Open Access — CC conditions](https://open.esa.int/image-usage-creative-commons),
  [ESA CC BY-SA 3.0 IGO page](https://www.esa.int/Services/Creative_Commons_Attribution-ShareAlike_3.0_IGO_CC_BY-SA_3.0_IGO_Licence).
- **Для нас**: ESA-кадры по умолчанию — editorial use; для монетизируемого канала проверять, не
  является ли конкретный кадр CC BY-SA 3.0 IGO; учитывать share-alike и не использовать ©ESA
  материалы в рекламных/промо-вставках без разрешения.

### Фильтр «нейтральный атмосферный B-roll» под правило ниши

Внутреннее правило ниши: никаких реальных фото/реалистичных изображений живых людей (лицо/фигура
крупно), никаких скопированных логотипов/вывесок крупным планом; каждый кандидат просматривается
вручную, решение фиксируется в `source_media_review`/`asset_manifest`
(`docs/NICHE_corporate-falls.md`, `lib/source_media_review.py`).

Источники подтверждают, что одной лицензии стока недостаточно:

- Pexels Terms: Content может содержать trademarks/logos/brands и identifiable people, и
  пользователь обязан сам решить, нужны ли consent/license:
  [Pexels Terms of Service](https://www.pexels.com/terms-of-service).
- Pixabay FAQ: изображённые trademark/publicity/privacy права не затрагиваются лицензией; для
  узнаваемых людей — model release:
  [Pixabay FAQ](https://pixabay.com/service/faq/),
  [Pixabay Intellectual Property Explained](https://pixabay.com/blog/posts/intellectual-property-explained-441).
- Videvo (и Magnific) отдельно маркируют «Editorial Use Only» — такие клипы нельзя в commercial
  проекты:
  [Videvo Help](https://help.videvo.net/article/27-license-types-and-usage),
  [FrameOS](https://frameos.studio/blog/free-stock-video-sites).

**Рабочий фильтр (синтез)**:
1. Только лицензия, явно разрешающая commercial use и modification (Pexels/Pixabay/CC BY/CC0/PD).
2. Никаких узнаваемых лиц/фигур крупным планом (порог из `docs/NICHE_corporate-falls.md`).
3. Никаких крупных логотипов/вывесок/упаковки брендов; сомнительный кадр — отклонять или
   кадрировать/закрывать собственной графикой, но не маскировать под оригинал.
4. Проверять, нет ли editorial-only пометки, и не использовать такие кадры в рекламных вставках.
5. Сохранять provenance: `provider`, `original_url`, `author`, `license`, `license_url`, дата
   скачивания, скриншот условий (особенно если сайт меняет лицензию, как Videvo → Magnific).
6. Кадр должен работать на тезис сцены, а не быть «атмосферной затычкой»: у каждого archive shot/
   B-roll должна быть работа (см. [Asendify](https://www.asendify.co/blog/how-to-improve-documentary-video-retention),
   [Onira](https://onira.studio/guides/documentary-storytelling-structure)).

## 3. Графики и данные из отчётов компаний

### Что защищено копирайтом, а что нет

- **Факты не защищены копирайтом**: «facts are not copyrightable» — Compendium of U.S. Copyright
  Office Practices §313.3(C), со ссылкой на *Feist v. Rural Telephone*, 499 U.S. 340 (1991):
  [Compendium Chapter 300 (PDF)](https://www.copyright.gov/comp3/chap300/ch300-copyrightable-authorship.pdf),
  [Feist v. Rural Telephone](https://law.cornell.edu/supremecourt/text/499/340).
- **Сырые данные/таблицы фактов** в США обычно не защищены; компиляция может получить «тонкую»
  защиту только за оригинальный отбор/расположение, но сами факты остаются свободными:
  [Emory Libraries: Copyright for Data](https://libraries.emory.edu/research/copyright/copyright-data),
  [University of Michigan: Copyrightability — Charts, Tables, and Graphs](https://guides.lib.umich.edu/copyrightbasics/copyrightability).
- **Дизайн графика/выбор оформления может быть защищён**, если есть творческое выражение:
  расположение, цвета, символы, пропорции, подписи; простые функциональные сетки (например,
  таблицы) — нет: [University of Michigan](https://guides.lib.umich.edu/copyrightbasics/copyrightability),
  [University of Illinois: Fair Use of Tables, Charts & Graphs](https://guides.library.illinois.edu/copyrightreferenceguide/fairuse),
  [Victor Lalli v. Big Red Apple (2d Cir. 1991)](https://www.courtlistener.com/opinion/563656/victor-lalli-enterprises-inc-by-change-of-name-to-val-publishing).
- **Практический вывод**: можно свободно взять числовые значения из отчёта/графика и построить
  **свой** график с другим дизайном, цветами, подписями и компоновкой; нельзя копировать сам
  график/его выразительные элементы (цвета, иконки, точную компоновку) как derivative work —
  см. обсуждение с ссылками на *Feist*:
  [Law Stack Exchange: limits of creative expression in graphical data displays](https://law.stackexchange.com/questions/77738/where-are-the-limits-of-creative-expression-in-graphical-data-displays).
  Это не юридическая консультация; для спорных случаев — юрист.
- **Вне США правила иные**: YouTube прямо отмечает, что за пределами США действуют другие нормы
  (например, EU quotation/criticism exceptions), поэтому нельзя механически переносить
  американский анализ на все юрисдикции:
  [YouTube Help: Fair use on YouTube](https://support.google.com/youtube/answer/9783148).

### SEC/EDGAR и отчёты компаний

- EDGAR public filing content — free to access and reuse по заявлению SEC; не использовать логотип/
  печать SEC, цитировать SEC как источник:
  [SEC Webmaster FAQ](https://www.sec.gov/about/webmaster-frequently-asked-questions),
  [SEC Privacy / Website Dissemination](https://www.sec.gov/privacy).
- Осторожно с третье-сторонними вложениями (формы, контракты, чужие графики/фото) — они могут
  сохранять копирайт, даже если filing публичный:
  [Altss: SEC reuse terms](https://altss.com/blog/public-investment-documents-access-reuse-terms),
  [ISDA v. Socratek summary](http://www.pattishall.com/pdf/8-17-10_Copyright_Infringement_in_Edgar_Docs_Blog_Post.pdf).
- **Рекомендуемый формат для нас**: взять цифры из XBRL/10-K/10-Q/годового отчёта → построить
  собственную 2D-анимацию/график в палитре канала → подпись на экране и в описании: «Источник:
  Form 10-K за FY2017, SEC EDGAR, URL, дата обращения». Если показываем скриншот документа —
  показывать только нужный фрагмент таблицы, с датой/периодом/ссылкой, не копируя фирменный
  дизайн отчёта целиком и не используя логотип как визуальный якорь.

## 4. Практики фактчекинга в документальном кино

### Сколько независимых источников требуют

- **PBS Standards**: как общее правило, для breaking news или спорных утверждений нужно **не менее
  двух авторитетных независимых источников on the record**; для каждого утверждаемого факта нужно
  уметь назвать источник и объяснить, почему он надёжен:
  [PBS Standards: Accuracy](https://www.pbs.org/standards/accuracy).
- **BBC Editorial Guidelines**: «due accuracy» — материал должен быть well sourced, основан на
  sound evidence и, где возможно, corroborated; про неподтверждённое нужно честно говорить, что
  оно не подтверждено, и атрибутировать; факты и статистику проверять, объяснять caveats:
  [BBC Section 3: Accuracy](https://www.bbc.co.uk/editorialguidelines/guidelines/accuracy),
  [BBC Accuracy Guidelines](https://www.bbc.co.uk/editorialguidelines/guidelines/accuracy/guidelines).
- **AFP Fact-Checking Stylebook**: как минимум **два независимых источника** в каждом фактчеке,
  плюс (при наличии) опровержения/позиция заинтересованных сторон:
  [AFP Fact-Checking Stylebook](https://factcheck.afp.com/afp-fact-checking-stylebook).
- **ABC (Australia)**: при сомнении может понадобиться второй/третий источник; предпочтение —
  официальным источникам, прямым свидетелям и признанным экспертам:
  [ABC Editorial Policies: Accuracy](https://www.abc.net.au/edpols/accuracy/13644272).
- **Документальная практика (IDA)**: фактчекер составляет master-документ, где каждый факт (даты,
  цитаты, числа, юридические документы) привязан к первичному источнику/ссылке/папке; минимум
  «две пары глаз» на сценарий; независимый фактчекер предпочтительнее самопроверки, потому что
  автор близок к материалу и подвержен confirmation bias:
  [IDA: The No-Spin Zone — How Journalistic Documentaries Check Their Facts](https://www.documentary.org/feature/no-spin-zone-how-journalistic-documentaries-check-their-facts).

### Как маркировать «по данным X, но Y оспаривает»

- BBC: если не удалось верифицировать — «обычно сказать об этом и атрибутировать информацию»;
  нельзя представлять неподтверждённое как установленный факт; статистику нужно объяснять,
  контекстуализировать, атрибутировать и, где уместно, оспаривать:
  [BBC Accuracy Guidelines 3.2.2, 3.4.6, 3.4.8](https://www.bbc.co.uk/editorialguidelines/guidelines/accuracy/guidelines).
- Если источники дают разные оценки/расходятся: не выбирать удобную версию молча, а показать
  диапазон/обе версии с атрибуцией (BBC: «report the range or go for the source which carries the
  greatest authority and attribute the estimate accordingly» — раздел 12.4.1 о конфликтующих
  данных): [BBC Editorial Guidelines 2025 (PDF)](https://www.bbc.co.uk/editorialguidelines/documents/bbc-editorial-guidelines-2025.pdf).
- Практический формат формулировки (синтез BBC/PBS/IDA, не дословная цитата):
  > «По данным [X] (год, документ), показатель составил N. [Y] оспаривает эту оценку: по его
  > данным/методике — M, потому что … . На сегодня однозначного консенсуса нет; мы используем
  > оценку X как основную, потому что она основана на первичной отчётности».
  В `evidence_ledger` это отражается как `verification.status: disputed` + `limitations` с обеими
  версиями; на экране — короткая подпись/двойной источник:
  [IDA](https://www.documentary.org/feature/no-spin-zone-how-journalistic-documentaries-check-their-facts),
  [skills/meta/claim-extraction.md](../skills/meta/claim-extraction.md) (внутренний процесс).
- **Если доступен только один источник**: не фабриковать второй; явно атрибутировать («по
  сообщению X»), сузить утверждение до того, что источник реально доказывает, и по возможности
  указать ограничение в сценарии/описании:
  [BBC Accuracy Guidelines](https://www.bbc.co.uk/editorialguidelines/guidelines/accuracy/guidelines),
  [PBS Standards](https://www.pbs.org/standards/accuracy).
- **Проверка визуала отдельно от текста**: аутентичность фото/кадра/аудио проверять независимо;
  подпись/архивная метка/монтаж не доказывают дату, место и контекст; не выдавать общий кадр за
  конкретное событие; при переиспользовании архива помечать его как архив, чтобы не вводить в
  заблуждение: [BBC Guidelines 13.4.10 (PDF)](https://www.bbc.co.uk/editorialguidelines/documents/bbc-editorial-guidelines-2025.pdf),
  [BBC Accuracy Guidelines 3.4.1/3.4.10–3.4.11](https://www.bbc.co.uk/editorialguidelines/guidelines/accuracy/guidelines),
  [DocumentaryTube: How to Fact-Check a Documentary](https://www.documentarytube.com/blog/how-to-fact-check-a-documentary-without-relying-on-social-media-summaries).
- **Проверять статистику по первоисточнику**: BBC рекомендует проверять цифры у первоисточника, а
  не по пересказу третьей стороны; спрашивать WHO/WHY/HOW/WHAT/WHERE (кто произвёл, зачем, как
  считали, что реально показывает, где исходные данные):
  [BBC Guidance Note: Reporting Statistics (PDF)](https://www.bbc.co.uk/editorialguidelines/documents/reporting-statistics.pdf).
- **Что фиксировать в claim ledger** (синтез IDA/PBS/BBC): точная формулировка и место в сценарии/
  таймкоде; тип claim (факт/цифра/цитата/причинность/интерпретация); первичный источник (название,
  автор/орган, URL, страница, дата); независимое подтверждение и почему оно независимо (не тот же
  пресс-релиз); контр-доказательства; статус (`verified`/`disputed`/`rejected`/`unverified`);
  ограничения; `on_screen_credit`. Внутренний формат уже частично есть:
  [skills/meta/claim-extraction.md](../skills/meta/claim-extraction.md),
  [lib/evidence_ledger.py](../lib/evidence_ledger.py).

## 5. Чек-лист перед добавлением ассета в проект

- [ ] Указан конкретный файл/клип, а не «сайт»; сохранён `original_url` и страница лицензии.
- [ ] Лицензия разрешает commercial use + modification; нет NC/ND/editorial-only (или есть
      письменное разрешение).
- [ ] Для archive.org проверен **item**, а не только сайт; для Wikimedia — тег лицензии файла; для
      NARA — поле Use Restriction(s); для LOC — rights statement/Free to Use set.
- [ ] Атрибуция составлена по требованиям (CC BY/BY-SA, «courtesy of …», ©ESA, NASA, SEC citation);
      для share-alike проверено, не заразят ли адаптации лицензию (особенно ESA CC BY-SA 3.0 IGO).
- [ ] Нет узнаваемых людей крупно, логотипов/вывесок крупно, политических символов; для стоков
      проверено отсутствие recognizable people/trademarks или они не используются в commercial
      контексте.
- [ ] Для графика: данные взяты из фактов/отчёта, визуализация нарисована своя; указаны источник,
      период, дата обращения; оригинальный дизайн графика не копируется.
- [ ] Для спорного утверждения: два независимых источника или явная атрибуция/оговорка; в
      `evidence_ledger` стоит `verified`/`disputed` с ограничениями.
- [ ] Для пресс-кита: проверены условия; по умолчанию — не использовать, заменить авторской
      графикой/документом.
