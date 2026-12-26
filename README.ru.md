**[English](README.md) | Русский**

<div align="center">

<picture><source media="(max-width: 600px)" srcset="guide/assets/banner/hero-banner-mobile.ru.svg"><img src="guide/assets/banner/hero-banner.ru.svg" width="100%" alt="Гиперболическое поле × дрожжи: четыре столбца среднего счёта клеток на поле 100× в циклах 2 и 3 (контроль, CH17, CH19, CH21) и три посчитанных числа: снимки, циклы эксперимента, гипотезы (сгенерированная иллюстрация)"></picture>

<details><summary>Описание рисунка</summary>

Сгенерированная иллюстрация, не скриншот. Слева четыре столбца: средний счёт клеток на поле микроскопа 100× в циклах 2 и 3 (контроль 112, канал 17 205, канал 19 118, канал 21 88), предварительный результат по плотности. Справа заголовок, вопрос в одну строку и три числа, посчитанные по репозиторию: 990 снимков микроскопии, 3 цикла эксперимента, 11 зарегистрированных гипотез.

</details>

# ИССЛЕДОВАНИЕ ВЛИЯНИЯ ГИПЕРБОЛИЧЕСКИХ ПОЛЕЙ НА SACCHAROMYCES CEREVISIAE

**<!-- claim:s-saccharomyces-subtitle-fermentation-dynamics -->Хроно-регуляторные эффекты модуляции гиперболическим полем на динамику ферментации Saccharomyces cerevisiae<!-- /claim:s-saccharomyces-subtitle-fermentation-dynamics -->**

**Репозиторий:** `Hyperbolic_Field_SaccharomycesCerevisiae_Study`<br><!-- claim:s-saccharomyces-status-preliminary -->
**Статус:** ПРЕДВАРИТЕЛЬНЫЕ РЕЗУЛЬТАТЫ<!-- /claim:s-saccharomyces-status-preliminary -->

**Часть экосистемы Advanced Scientific Research Projects (ASRP)**

[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://github.com/AdvancedScientificResearchProjects)
![Language](https://img.shields.io/badge/Language-EN%2FRU-brightgreen)
![Status](https://img.shields.io/badge/Status-Preliminary%20Results-orange)
[![OSF](https://img.shields.io/badge/OSF-Registered-blue)](https://osf.io/vxkum)
[![License](https://img.shields.io/badge/License-CC--BY--NC--ND%204.0-lightgrey)](https://creativecommons.org/licenses/by-nc-nd/4.0/)
<!-- badges -->
![Images](https://img.shields.io/badge/%D1%81%D0%BD%D0%B8%D0%BC%D0%BA%D0%BE%D0%B2-990-1f6feb?style=flat-square)
![Cycles](https://img.shields.io/badge/%D1%86%D0%B8%D0%BA%D0%BB%D0%BE%D0%B2_%D1%8D%D0%BA%D1%81%D0%BF%D0%B5%D1%80%D0%B8%D0%BC%D0%B5%D0%BD%D1%82%D0%B0-3-8957e5?style=flat-square)
![CH17](https://img.shields.io/badge/CH17_%D1%81%D1%87%D1%91%D1%82_%D0%BA%D0%BB%D0%B5%D1%82%D0%BE%D0%BA-+83%_(prelim.)-f59e0b?style=flat-square)
<!-- /badges -->

[![💛 Поддержать](https://img.shields.io/badge/💛%20Support%20our%20work-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)

> **Если эта работа вам полезна — поддержите нас.** 7 уровней меценатства — от Главного Филантропа до Индивидуального Вкладчика.
>
> **Поддержать:** <https://asrp.tech/en/patrons><br>
> **Инвестиционные запросы:** _в ожидании — добавляется при предоставлении_

</div>

> Это публичный исследовательский репозиторий. Все выводы предварительные и подлежат проверке. Патентная заявка — это заявка на защиту, а не подтверждение эффекта поля.

## Коротко

- **Вопрос.** <!-- claim:s-saccharomyces-study-question -->Меняет ли контролируемое воздействие структурированного физического поля (излучатель «гиперболического поля» ASRP, каналы CH17, CH19, CH21 против контроля CH0) то, как делятся и бродят *Saccharomyces cerevisiae*?<!-- /claim:s-saccharomyces-study-question -->
- **Что зарегистрировано.** <!-- claim:s-saccharomyces-registered-programme -->Программа по кинетике ферментации: <!--n:hypotheses-->11<!--/n--> гипотез, пять групп, двойное слепое<!-- /claim:s-saccharomyces-registered-programme --> ([Гипотезы и дизайн](guide/DESIGN.ru.md)).
- **Что измерено.** <!-- claim:f-p1-thesis-readme-analysed-data-single-batch -->Один пакет статичных снимков микроскопии, <!--n:images_total-->990<!--/n--> файлов в <!--n:cycles-->3<!--/n--> циклах эксперимента. Он даёт **плотность клеток**, а не ферментацию и не жизнеспособность<!-- /claim:f-p1-thesis-readme-analysed-data-single-batch --> ([Данные и методы](guide/DATA.ru.md)).
- **Что показано.** <!-- claim:s-saccharomyces-result-ch17-ch21 -->В двух циклах со счётом у CH17 на <!--n:pct_ch17-->+83<!--/n-->% больше клеток на поле 100×, чем у контроля (среднее <!--n:mean_ch17-->205<!--/n--> против <!--n:mean_ch0-->112<!--/n-->), у CH21 на <!--n:pct_ch21-->−21<!--/n-->% меньше; слепой ИИ-оценщик согласен с порядком.<!-- /claim:s-saccharomyces-result-ch17-ch21 --> <!-- claim:s-saccharomyces-cycle1-reverses -->Цикл 1 его обращает. Само исследование называет это *пока не воспроизводимым эффектом*<!-- /claim:s-saccharomyces-cycle1-reverses --> ([Результаты пока](guide/RESULTS.ru.md)).
- **Чего не показано.** <!-- claim:f-p1-thesis-readme-fermentation-viability-untested -->Кинетики ферментации, жизнеспособности, гипотезы скорости деления для CH19, комбинированной группы CH17+CH19<!-- /claim:f-p1-thesis-readme-fermentation-viability-untested --> ([Доказательства](guide/EVIDENCE.ru.md)).
- **ИС.** <!-- claim:f-p1-thesis-readme-patent-application-not-validation -->Связанная подача KZ 2025/1095.1 — заявка на патент, а не выданный патент<!-- /claim:f-p1-thesis-readme-patent-application-not-validation --> ([Экосистема](guide/ECOSYSTEM.ru.md)).

| Что | Сколько |
|---|---:|
| Снимков | <!--n:images_total-->990<!--/n--> |
| Циклов | <!--n:cycles-->3<!--/n--> |
| Гипотез | <!--n:hypotheses-->11<!--/n--> |
| Строк сопоставления | <!--n:mapping_rows-->81<!--/n--> |
| Полей со счётом | <!--n:count_fields-->398<!--/n--> |
| Полей с оценкой LLM | <!--n:llm_fields-->920<!--/n--> |

---

## Быстрая навигация

| | Страница | Что внутри |
|---|---|---|
| <img src="guide/assets/icons/study.svg" width="44" alt="иконка: исследование"> | **[Исследование](guide/STUDY.ru.md)** | что спрашивает, зарегистрировано и проанализировано, хронология, команда |
| <img src="guide/assets/icons/design.svg" width="44" alt="иконка: дизайн"> | **[Гипотезы и дизайн](guide/DESIGN.ru.md)** | <!--n:hypotheses-->11<!--/n--> гипотез, дизайн, исходы, статистика, оборудование |
| <img src="guide/assets/icons/data.svg" width="44" alt="иконка: данные"> | **[Данные и методы](guide/DATA.ru.md)** | набор снимков, сопоставление по журналу, аналитический стек, роли AI/ML |
| <img src="guide/assets/icons/results.svg" width="44" alt="иконка: результаты"> | **[Результаты пока](guide/RESULTS.ru.md)** | плотность клеток по каналам, обратный цикл 1, границы |
| <img src="guide/assets/icons/evidence.svg" width="44" alt="иконка: доказательства"> | **[Доказательства](guide/EVIDENCE.ru.md)** | заявлено и показано, у каждой строки источник |
| <img src="guide/assets/icons/ecosystem.svg" width="44" alt="иконка: экосистема"> | **[Экосистема, регистрация, патент](guide/ECOSYSTEM.ru.md)** | сопутствующие исследования, запись OSF, патентная заявка и портфель |
| <img src="guide/assets/icons/navigation.svg" width="44" alt="иконка: навигация"> | **[Навигация и структура](guide/NAVIGATION.ru.md)** | где что лежит, дерево папок |
| <img src="guide/assets/icons/open.svg" width="44" alt="иконка: вопросы"> | **[Открытые вопросы](guide/OPEN.ru.md)** | несоответствия и что требует доступа извне |
| <img src="guide/assets/icons/ethics.svg" width="44" alt="иконка: этика"> | **[Этика, ИС и безопасность](guide/ETHICS.ru.md)** | классификация, статус ИС, контакты, лицензия |
| <img src="guide/assets/icons/glossary.svg" width="44" alt="иконка: глоссарий"> | **[Глоссарий](guide/GLOSSARY.ru.md)** | термины статистики, анализа изображений, AI и биологии |
| <img src="guide/assets/icons/figures.svg" width="44" alt="иконка: рисунки"> | **[Рисунки](guide/FIGURES.ru.md)** | все схемы, графики и фотографии репозитория |

Полный список: [указатель страниц](guide/README.ru.md).

**На этой странице:** [Что это за исследование](#что-это-за-исследование) · [Хронология](#хронология) · [Гипотезы и дизайн](#гипотезы-и-дизайн) · [Данные и методы](#данные-и-методы) · [Результаты пока](#результаты-пока) · [Заявлено и показано](#заявлено-и-показано) · [Экосистема](#экосистема-asrp) · [OSF](#предварительная-регистрация-osf) · [Патент](#связь-с-патентом) · [Команда](#команда) · [Навигация](#навигация-и-структура) · [Открытые вопросы](#открытые-вопросы) · [Этика](#этика-ис-и-безопасность) · [Контакты](#контакты) · [Глоссарий](#глоссарий) · [Лицензия](#лицензия) · [Статус](#статус-и-дорожная-карта)

---

## Что это за исследование

<!-- excerpt STUDY 0 -->
Данный исследовательский проект изучает влияние модуляции гиперболическим полем на динамику биологических процессов с использованием *Saccharomyces cerevisiae* в качестве модельной системы. <!-- claim:s-saccharomyces-chrono-regulatory-programme -->Исследование является частью более широкой программы, сфокусированной на хроно-регуляторных и биохронных механизмах в живых системах.<!-- /claim:s-saccharomyces-chrono-regulatory-programme -->

Центральная задача — определить, может ли контролируемое воздействие структурированного физического поля вызвать измеримые изменения в кинетике ферментации, метаболической активности и временной организации биохимических процессов.<!-- /claim:f-p1-thesis-readme-central-objective-field-changes-fermentation --> Дрожжевая ферментация обеспечивает хорошо охарактеризованную и количественно измеримую систему для оценки биологических ответов на основе скорости в контролируемых экспериментальных условиях.

Исследование использует контролируемый экспериментальный дизайн, сравнивающий облучённые и необлучённые образцы, с непрерывными и временно-разрешёнными измерениями динамики ферментации. Первичные исходные показатели включают скорость ферментации, газообразование и временную прогрессию метаболической активности.<!-- /claim:s-saccharomyces-design-continuous-measurements -->

Данная работа направлена на создание воспроизводимой экспериментальной основы для изучения полевой модуляции биологических систем<!-- /claim:s-saccharomyces-reproducible-framework-aim -->, с потенциальными применениями в биофизике, системной биологии и нефармакологической регуляции биологических процессов.

Все экспериментальные материалы, протоколы и данные будут доступны через проект OSF и интегрированный репозиторий GitHub для обеспечения прозрачности и воспроизводимости.<!-- /claim:s-saccharomyces-data-to-be-on-osf -->

**Где всё сейчас.** Клетки дрожжей снимали в четырёх условиях (контроль и три канала излучателя) в <!--n:cycles-->3<!--/n--> повторных экспериментах. <!-- claim:p-density-order -->В двух повторах, где есть счёт клеток, канал 17 даёт больше клеток на поле, чем контроль (<!--n:pct_ch17-->+83<!--/n-->%), а канал 21 меньше (<!--n:pct_ch21-->−21<!--/n-->%); слепой ИИ-оценщик согласен с порядком; третий повтор показывает обратное.<!-- /claim:p-density-order --> Исследование называет это предварительным направленным сигналом, а не подтверждённым эффектом. <!-- claim:f-p1-thesis-readme-fermentation-viability-untested -->Кинетика ферментации, жизнеспособность и гипотеза скорости деления для канала 19 не проверялись.<!-- /claim:f-p1-thesis-readme-fermentation-viability-untested --> Патентная заявка — это заявка на защиту, а не подтверждение эффекта поля.

<div align="center">
<a href="guide/assets/diagrams/programme-map.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/programme-map-mobile.ru.svg"><img src="guide/assets/diagrams/programme-map.ru.svg" width="100%" alt="Три карточки: кинетика ферментации (зарегистрированный первичный трек, данных нет, не сделано), окрашивание жизнеспособности (зарегистрировано, первый пакет без него, в ожидании), плотность по снимкам (990 снимков в 3 циклах, предварительно); ниже зарегистрированный дизайн из 11 гипотез и пяти групп, из которых в данных четыре"></picture></a>

<details><summary>Описание рисунка</summary>

Три карточки. Кинетика ферментации: зарегистрированный первичный трек (газообразование, мутность и время до начала, индексы FAI, FDI, FPI), данных в репозитории нет, не сделано. Окрашивание: протокол метиленового синего зарегистрирован; первый пакет без окрашивания, в ожидании. Плотность по снимкам: 990 снимков микроскопии в 3 циклах, счёт клеток и занятость по каналам, проанализировано, предварительно. Ниже зарегистрированный дизайн: 11 гипотез, группы контроль, CH19, CH21, CH17 и CH17+CH19; в данных четыре группы из пяти.

</details>
</div>
<!-- /excerpt -->

Полная страница: [Исследование](guide/STUDY.ru.md)

---

## Хронология

<!-- excerpt STUDY 2 -->
<div align="center">
<a href="guide/assets/diagrams/timeline.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/timeline-mobile.ru.svg"><img src="guide/assets/diagrams/timeline.ru.svg" width="100%" alt="Две дорожки по восемь событий: план со схемы прежнего README (команда в марте, регистрация OSF в апреле, облучение во втором квартале 2026, анализ и публикация во втором полугодии) и то, что записано в репозитории (первый коммит 2026-03-28, снимки с 2026-04-19, отчёт по плотности 2026-06-09, файл предрегистрации впервые закоммичен 2026-06-10, последнее изменение 2026-07-18)"></picture></a>

<details><summary>Описание рисунка</summary>

Две дорожки по восемь событий, по порядку, без масштаба. Первая, план со схемы прежнего README: Mar 28 Команда собрана, протокол определён; Mar 29 Модернизация излучателя 0,7 Вт до 60 / 144 Вт; Mar 31 Микроскопия и окрашивание валидированы; Apr 4 OSF: предрегистрация подана; Apr 7 Регистрация OSF принята; Q2 2026 Начало экспериментов по облучению; Q3–Q4 2026 Сбор данных и CV-анализ; Q3–Q4 2026 Подготовка публикации. Вторая, что записано в репозитории: 2026-03-28 Репозиторий создан (первый коммит); 2026-04-04 OSF: регистрация osf.io/vxkum подана; 2026-04-19 Первые снимки (198 с датой, до 2026-04-22); 2026-05-06 В репозиторий добавлен хаб фото и манифест; 2026-06-09 Отчёт v2 по плотности: предв. сигнал; 2026-06-10 Файл предрегистрации впервые закоммичен, результаты уже в нём; 2026-07-18 Последнее изменение: README по шаблону дома; 2026-11-19 Новая структура README (это изменение).

</details>
</div>

Верхняя дорожка — план в том виде, как его рисовал прежний README (`charts/mermaid/root_3.png`, файл остаётся в репозитории). Нижняя — то, что записано в истории git и файлах; каждая дата сверена с источником при сборке картинки. План ставит эксперименты по облучению на второй квартал 2026 и сбор данных на второе полугодие; <!-- claim:f-p1-thesis-readme-timeline-plan-vs-record -->в репозитории лежат снимки с <!--n:date_first-->2026-04-19<!--/n--> по <!--n:date_last-->2026-04-22<!--/n--> (дата есть у <!--n:images_dated-->198<!--/n--> из <!--n:images_total-->990<!--/n-->) и никакой более поздней экспериментальной записи.<!-- /claim:f-p1-thesis-readme-timeline-plan-vs-record -->

<div align="center">
<a href="guide/assets/diagrams/plan-milestones.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/plan-milestones-mobile.ru.svg"><img src="guide/assets/diagrams/plan-milestones.ru.svg" width="100%" alt="Прежняя схема плана: команда и протокол, модернизация излучателя, валидация микроскопии и окрашивания, подача и принятие OSF, эксперименты по облучению, сбор данных, подготовка публикации"></picture></a><br>
<sub>Исходная схема: <a href="charts/mermaid/root_3.png"><code>charts/mermaid/root_3.png</code></a></sub>

<details><summary>Описание рисунка</summary>

Перерисовано с прежней схемы charts/mermaid/root\_3.png. Восемь шагов по порядку: 28 марта команда и протокол; 29 марта модернизация излучателя 0,7 Вт до 60 Вт / 144 Вт; 31 марта валидация микроскопии и окрашивания; 4 апреля подана предрегистрация OSF; 7 апреля регистрация OSF принята; 2 кв. 2026 начало экспериментов по облучению; 3-4 кв. 2026 сбор данных и CV-анализ; 3-4 кв. 2026 подготовка публикации.

</details>
</div>
<!-- /excerpt -->

Полная страница: [Исследование](guide/STUDY.ru.md#хронология)

---

## Гипотезы и дизайн

<!-- excerpt DESIGN 0 -->
| Параметр | Значение |
|---|---|
| **Модельный организм** | <!-- claim:s-saccharomyces-organism-batch -->*Saccharomyces cerevisiae* (сухие дрожжи Dr. Oetker, 7 г, партия L329 M68)<!-- /claim:s-saccharomyces-organism-batch --> |
| **Тип исследования** | <!-- claim:f-p1-thesis-readme-registered-design-rct -->Рандомизированный контролируемый эксперимент, двойное слепое (как зарегистрировано)<!-- /claim:f-p1-thesis-readme-registered-design-rct --> |
| **Длительность облучения** | <!-- claim:s-saccharomyces-irradiation-80min -->80 минут (1ч 20мин) за сессию<!-- /claim:s-saccharomyces-irradiation-80min --> |
| **Каналы** | <!-- claim:s-saccharomyces-channels-list -->CH17, CH19, CH21, CH17+CH19<!-- /claim:s-saccharomyces-channels-list --> |
| **Образцов на условие** | 5-10 независимых образцов |
| **Общий размер выборки** | <!-- claim:f-p3-design-prereg-sample-size -->N = 25-50<!-- /claim:f-p3-design-prereg-sample-size --> |
| **Ослепление** | <!-- claim:s-saccharomyces-blinding-registered -->Двойное слепое: кодированные идентификаторы, исследователи не знают условий во время анализа (как зарегистрировано; в репозитории показано ослепление только при оценке, записи о рандомизации нет)<!-- /claim:s-saccharomyces-blinding-registered --> |
| **Рандомизация** | Простая рандомизация через ГСЧ |
| **Мощность излучателя** | <!-- claim:s-saccharomyces-emitter-power -->60Вт средн. / 144Вт пик (6 узлов, чистая синусоида)<!-- /claim:s-saccharomyces-emitter-power --> |
| **Температура** | <!-- claim:f-p3-design-prereg-temperature-two-sites -->10 C (подвал) / 18 C (лаборатория)<!-- /claim:f-p3-design-prereg-temperature-two-sites --> |
| **Анализ жизнеспособности** | <!-- claim:s-saccharomyces-viability-stain-method -->Окрашивание метиленовым синим (0.1% МС + 0.01% цитрат натрия)<!-- /claim:s-saccharomyces-viability-stain-method -->; о концентрации красителя см. примечание ниже |
| **Интервал логирования** | <!-- claim:s-saccharomyces-logging-interval -->1 измерение в минуту (~80 за сессию)<!-- /claim:s-saccharomyces-logging-interval --> |
| **Регистрация OSF** | <!-- claim:s-saccharomyces-osf-vxkum-date -->[osf.io/vxkum](https://osf.io/vxkum) (4 апреля 2026; Apr 4, 2026)<!-- /claim:s-saccharomyces-osf-vxkum-date --> |
| **Патент** | Заявка KZ 2025/1095.1, Фрактальная биомедицинская система гиперболического поля (заявка, а не выданный патент) |
<!-- /excerpt -->

Полная страница: [Гипотезы и дизайн](guide/DESIGN.ru.md)

---

## Данные и методы

<!-- excerpt DATA 0 -->
В репозитории один набор наблюдательных снимков. Числа ниже посчитаны из `data/photos/manifest.json`, `data/photos/journal-mapping.csv` и таблиц результатов скриптом `tools/facts.py`. Дата наблюдения — это поле `date_observed` в манифесте. Она не совпадает с данными камеры: EXIF всех 972 JPEG-превью даёт 8 апреля 2026 года у 182 снимков, в том числе у всех 180 превью с датой наблюдения, и 9 апреля 2026 года у 790. Причина расхождения в репозитории не указана.

| Что | Число |
|---|---|
| Файлов снимков в манифесте | <!-- claim:f-p2-density-results-dataset-size --><!--n:images_total-->990<!--/n--> (<!--n:images_heic-->972<!--/n--> полей окуляра HEIC + <!--n:images_png-->18<!--/n--> PNG цифровой микроскопии)<!-- /claim:f-p2-density-results-dataset-size --> |
| <!-- claim:s-saccharomyces-jpg-previews -->JPEG-превью<!-- /claim:s-saccharomyces-jpg-previews --> | <!--n:jpg_previews-->972<!--/n--> |
| Снимков с датой наблюдения | <!-- claim:f-p3-design-prereg-images-dated-subset --><!--n:images_dated-->198<!--/n--> (<!--n:date_first-->2026-04-19<!--/n--> — <!--n:date_last-->2026-04-22<!--/n-->); без даты <!--n:images_undated-->792<!--/n--><!-- /claim:f-p3-design-prereg-images-dated-subset --> |
| Сопоставление по журналу | <!-- claim:f-p3-design-prereg-journal-mapping-coverage --><!--n:mapping_rows-->81<!--/n--> строк на <!--n:mapping_images-->967<!--/n--> снимков в <!--n:cycles-->3<!--/n--> циклах (набор 1: <!--n:set1_rows-->17<!--/n--> строк, набор 2: <!--n:set2_rows-->32<!--/n-->, набор 3: <!--n:set3_rows-->32<!--/n-->)<!-- /claim:f-p3-design-prereg-journal-mapping-coverage --> |
| Уверенность сопоставления | <!--n:conf_high-->72<!--/n--> высокая, <!--n:conf_med-->6<!--/n--> средняя, <!--n:conf_low-->3<!--/n--> низкая; <!--n:mapping_blank_rows-->2<!--/n--> пустых строки (один сорвавшийся образец) |
| Счёт клеток cyto2 | <!-- claim:s-saccharomyces-cyto2-398 --><!--n:count_fields-->398<!--/n--> полей при 100×<!-- /claim:s-saccharomyces-cyto2-398 --> |
| Оценки занятости | <!-- claim:s-saccharomyces-occupancy-972 --><!--n:occupancy_fields-->972<!--/n--> полей<!-- /claim:s-saccharomyces-occupancy-972 --> |
| Слепые оценки LLM | <!-- claim:s-saccharomyces-llm-920 --><!--n:llm_fields-->920<!--/n--> полей (итоговый одиночный проход); <!--n:blind_runs-->2<!--/n--> более ранних пилотных прогона по 24 снимка<!-- /claim:s-saccharomyces-llm-920 --> |
| Пустые аналитические корзины | <!-- claim:f-p3-design-prereg-placeholder-analysis-bins --><!--n:placeholder_bins-->7<!--/n--> папок (`control-NN`, `sample-chXX`), в каждой один файл-заглушка<!-- /claim:f-p3-design-prereg-placeholder-analysis-bins --> |

**Откуда известен канал.** <!-- claim:f-p1-thesis-readme-channel-label-from-journal,f-p2-density-results-journal-mapping-coverage -->Снимок не несёт своего экспериментального условия. Канал, среда, повтор и увеличение каждого снимка взяты из рукописного лабораторного журнала на три страницы, переписанного в `data/photos/journal-mapping.csv` (покрытие 99.5 % по отчёту).<!-- /claim:f-p1-thesis-readme-channel-label-from-journal,f-p2-density-results-journal-mapping-coverage --> Поэтому любое сравнение каналов опирается на эту перепись; заметка о журнале лежит в `data/photos/journal-note.txt`.

<div align="center">
<a href="guide/assets/diagrams/analysis-flow.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/analysis-flow-mobile.ru.svg"><img src="guide/assets/diagrams/analysis-flow.ru.svg" width="100%" alt="Рукописный журнал, затем CSV-сопоставление, затем 990 снимков; три метода без метки канала (счёт cyto2 на 398 полях, занятость на 972 полях, слепая оценка LLM 920 полей); канал присоединяется при агрегации; один отчёт"></picture></a>

<details><summary>Описание рисунка</summary>

Слева направо: рукописный лабораторный журнал, переписанный в journal-mapping.csv (81 строк, 967 снимков, 3 цикла); набор фото (990 файлов, 972 HEIC и 18 PNG); затем три метода без метки канала: счёт клеток cyto2 на 398 полях, занятость текстуры на 972 полях и слепая оценка LLM 920 полей; канал присоединяется только при агрегации; на выходе один отчёт.

</details>
</div>

**Единица репликации.** <!-- claim:f-p2-density-results-pseudoreplication -->Репликат — цикл эксперимента (набор 001, 002, 003), а не снимок.<!-- /claim:f-p2-density-results-pseudoreplication --> Много полей одного цикла — технические подвыборки; считать их независимыми — псевдорепликация (см. [глоссарий](guide/GLOSSARY.ru.md)). <!-- claim:f-p2-density-results-methods-not-independent -->Три метода — независимые алгоритмы, но не независимые наблюдения: два метода компьютерного зрения читают одни и те же пиксели.<!-- /claim:f-p2-density-results-methods-not-independent -->
<!-- /excerpt -->

Полная страница: [Данные и методы](guide/DATA.ru.md)

---

## Результаты пока

<!-- excerpt RESULTS 0 -->
**Что проанализировано.** Первый пакет снимков: <!--n:llm_fields-->920<!--/n--> полей оценены слепым LLM, <!--n:count_fields-->398<!--/n--> полей посчитаны cyto2 и <!--n:occupancy_fields-->972<!--/n--> полей оценены по занятости, циклы 001–003 (<!--n:images_total-->990<!--/n--> изображений всего). <!-- claim:s-saccharomyces-first-batch-density -->Плотность клеток дрожжей различается по каналам в двух циклах, где есть счёт: **CH17 самый плотный, CH21 ниже контроля, CH19 совпадает с контролем по счёту.**<!-- /claim:s-saccharomyces-first-batch-density --> <!-- claim:f-p2-density-results-combined-evidence-verdict -->Собственный вывод исследования: *направленный сигнал в циклах 2–3, пока не воспроизводимый эффект*: цикл 1 обращает порядок, счёт клеток опирается на два цикла, p-значения описательные.<!-- /claim:f-p2-density-results-combined-evidence-verdict -->

<div align="center">
<a href="guide/assets/diagrams/density-results.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/density-results-mobile.ru.svg"><img src="guide/assets/diagrams/density-results.ru.svg" width="100%" alt="Слева: средний счёт клеток на поле 100× в циклах 2 и 3, контроль 112, CH17 205, CH19 118, CH21 88. Справа: занятость в цикле 1, контроль 0.141, CH17 0.189, CH19 0.134, CH21 0.246, обратный порядок"></picture></a>

<details><summary>Описание рисунка</summary>

Слева: средний счёт клеток на поле 100×, циклы 2 и 3 вместе, сегментация cyto2: контроль 112 (n 82), CH17 205 (+83 процентов, n 112), CH19 118 (+5 процентов, n 110), CH21 88 (−21 процентов, n 94). Справа: цикл 1, только занятость, доля снимка, занятая клетками: контроль 0.141, CH17 0.189, CH19 0.134, CH21 0.246; CH21 самый плотный (+74 процентов), обратно циклам 2 и 3. CH17 первый, CH21 последний в обоих циклах со счётом.

</details>
</div>

### Сравнительные результаты

| Параметр | Контроль (CH0) · CH17 · CH19 · CH21 |
|---|---|
| **Счёт клеток 100×** | *Контроль (CH0):* <!--n:mean_ch0-->112<!--/n--><br>*CH17:* **<!--n:mean_ch17-->205<!--/n--> (<!--n:pct_ch17-->+83<!--/n-->%)**<br>*CH19:* <!--n:mean_ch19-->118<!--/n--> (<!--n:pct_ch19-->+5<!--/n-->%)<br>*CH21:* **<!--n:mean_ch21-->88<!--/n--> (<!--n:pct_ch21-->−21<!--/n-->%)** |
| **к контролю (×)** | *Контроль (CH0):* 1.0×<br>*CH17:* **≈1.6–1.8×**<br>*CH19:* ≈1.05×<br>*CH21:* ≈0.79× |
| **Ранг занятости (циклы 2–3)** | *Контроль (CH0):* средн.<br><!-- claim:f-p1-thesis-readme-occupancy-rank-cycles-2-3 -->*CH17:* **1-й**<br>*CH19:* 2-й<br>*CH21:* **4-й (самый низкий)**<!-- /claim:f-p1-thesis-readme-occupancy-rank-cycles-2-3 --> |
| **Площадь клеток 100×** | *Контроль (CH0):* база<br><!-- claim:f-p2-density-results-area-all-channels-smaller -->*CH17:* −12.7% (p≈6e-11 = 0.00000000006; как редко такая разница появлялась бы, если бы канал не действовал, а снятые поля были независимы; они не независимы, поэтому значение только описательное)<br>*CH19:* −7.6% (p≈6e-5 = 0.00006)<br>*CH21:* −6.1% (p≈4e-3 = 0.004)<!-- /claim:f-p2-density-results-area-all-channels-smaller --> |
| **Форма (вытянутость)** | *Контроль (CH0):* база<br><!-- claim:f-p1-thesis-readme-cell-shape-ch17-ch21-ns -->*CH17:* незначимо<br>*CH19:* круглее, не тоньше<br>*CH21:* незначимо<!-- /claim:f-p1-thesis-readme-cell-shape-ch17-ch21-ns --> |

Полей со счётом по каналам: <!-- claim:s-saccharomyces-fields-per-channel --><!--n:n_ch0-->82<!--/n--> (контроль), <!--n:n_ch17-->112<!--/n--> (CH17), <!--n:n_ch19-->110<!--/n--> (CH19), <!--n:n_ch21-->94<!--/n--> (CH21)<!-- /claim:s-saccharomyces-fields-per-channel -->. Эти числа пересчитаны для этой страницы из `results/cv_analysis/white_counts.csv` и `data/photos/journal-mapping.csv`; <!-- claim:f-p1-thesis-readme-numbers-reproduce-report -->они воспроизводят отчёт. Это проверяет арифметику и сопоставление, но не сами снимки.<!-- /claim:f-p1-thesis-readme-numbers-reproduce-report -->

### Ключевые выводы

| Канал | Эффект · Интерпретация |
|---|---|
| **CH17** | *Эффект:* +83% к счёту, ≈1.6–1.8× контроля, <!-- claim:f-p2-density-results-order-all-methods -->самый плотный во всех методах (циклы 2–3, 100×)<!-- /claim:f-p2-density-results-order-all-methods --><br>*Интерпретация:* <!-- claim:f-p2-density-results-ch17-growth-enhancer -->Сильнейший стимулятор роста в этих двух циклах<!-- /claim:f-p2-density-results-ch17-growth-enhancer --> |
| **CH21** | *Эффект:* −21% к счёту, ниже контроля, самый разреженный во всех методах<br>*Интерпретация:* <!-- claim:f-p2-density-results-ch21-matches-prediction -->Замедление, как и предсказано, но цикл 1 это обращает<!-- /claim:f-p2-density-results-ch21-matches-prediction --> |
| **CH19** | *Эффект:* <!-- claim:f-p2-density-results-ch19-count-expected -->≈ контроль по счёту (ОЖИДАЕМО, не нулевой)<!-- /claim:f-p2-density-results-ch19-count-expected -->; клетки ~7.6% меньше по площади (p≈6e-5), но это у всех каналов поля, и <!-- claim:s-saccharomyces-ch19-budding-flat -->НЕ более вытянутые (скорее круглее); почкование без изменений<!-- /claim:s-saccharomyces-ch19-budding-flat --><br>*Интерпретация:* <!-- claim:f-p2-density-results-ch19-verdict-unsupported -->Гипотеза «тоньше / быстрее делятся» на этой конечной точке НЕ подтверждена<!-- /claim:f-p2-density-results-ch19-verdict-unsupported -->; нужны тайм-лапс и поклеточная морфометрия |

> **Оговорка:** предварительно. Два цикла из трёх согласуются; цикл 1 обращает порядок; данные псевдореплицированы, p-значения описательные; <!-- claim:f-p2-density-results-confirmation-needs-5 -->само исследование просит ≥5 циклов.<!-- /claim:f-p2-density-results-confirmation-needs-5 -->
<!-- /excerpt -->

Полная страница: [Результаты пока](guide/RESULTS.ru.md)

---

## Заявлено и показано

<!-- excerpt EVIDENCE 0 stop=^Каждая\sстрока -->
<div align="center">
<a href="guide/assets/diagrams/claimed-vs-shown.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/claimed-vs-shown-mobile.ru.svg"><img src="guide/assets/diagrams/claimed-vs-shown.ru.svg" width="100%" alt="Семь строк: первичный исход (заявлена ферментация, таких данных нет, не сделано), сигнал плотности (CH17 выше и CH21 ниже в циклах 2–3, цикл 1 обратный, предварительно), репликация (README говорит воспроизводимо, отчёт говорит пока нет, предварительно), предрегистрация (файл добавлен после данных, спорно), скорость деления CH19 (не подтверждено, не сделано), дизайн (ослепление только при оценке, частично), патент (только номер заявки)"></picture></a>

<details><summary>Описание рисунка</summary>

Семь строк: тема, что говорят README или протокол, что показывают файлы, и слово-состояние. Кинетика ферментации заявлена как первичная; таких данных нет (не сделано). Направление эффекта плотности: CH17 больше клеток, CH21 меньше; показано в двух циклах, цикл 1 обратный (предварительно). Репликация: README говорит воспроизводимо; отчёт говорит пока нет (предварительно). Предрегистрация до данных: файл в репозитории добавлен 2026-06-10, после данных (спорно). Ускорение деления CH19: на этом пакете не подтверждено (не показано). Рандомизированный слепой дизайн: ослепление только при оценке (частично). Патент: только номер заявки (заявка).

</details>
</div>

Утверждение помечено **показано**, только если его несёт файл репозитория. Исследование спрашивает, меняет ли структурированное поле деление дрожжей; <!-- claim:f-p1-thesis-readme-only-density-signal-shown -->файлы поддерживают один предварительный сигнал плотности. Всё остальное, включая зарегистрированную программу ферментации, — план.<!-- /claim:f-p1-thesis-readme-only-density-signal-shown -->
<!-- /excerpt -->

Полная страница: [Доказательства](guide/EVIDENCE.ru.md)

---

## Экосистема ASRP

<!-- excerpt ECOSYSTEM 0 -->
**Часть экосистемы Advanced Scientific Research Projects (ASRP).** <!-- claim:f-p1-thesis-readme-channels-19-21-depend-on-plasma -->Это исследование зависит от сопутствующего исследования плазмы крови в смысле каналов 19 и 21<!-- /claim:f-p1-thesis-readme-channels-19-21-depend-on-plasma --> и от репозитория программ излучателей в части управления аппаратурой. Остальные репозитории только перечислены.

<div align="center">
<a href="guide/assets/diagrams/ecosystem-flow.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/ecosystem-flow-mobile.ru.svg"><img src="guide/assets/diagrams/ecosystem-flow.ru.svg" width="100%" alt="Исследование дрожжей в центре; стрелки к нему от исследования плазмы крови (смысл каналов) и программ излучателей (аппаратура); патентная заявка KZ 2025/1095.1 как источник аппаратного семейства; смежные исследования только перечислены"></picture></a>

<details><summary>Описание рисунка</summary>

В центре исследование дрожжей. Оно зависит от исследования плазмы крови в смысле каналов 19 и 21, от репозитория программ излучателей в части управления аппаратурой и от патентной заявки KZ 2025/1095.1 по аппаратному семейству. Смежные исследования того же поля, растения и кристаллы, только перечислены. В таблице портфеля прежнего README 6 патентных заявок; ни одна не названа выданной.

</details>
</div>

### Связанные исследовательские репозитории

*Репозиторий · Направление · Ссылка*

- **Исследование плазмы крови**<br>*Направление:* Свёртываемость плазмы крови — <!-- claim:f-p4-archive-fieldlit-plasma-precedent-for-channel-predictions -->**сопутствующее исследование, разделяющее каналы CH17/CH19/CH21**; названо здесь источником прецедентов плазменных систем для направленных канальных гипотез настоящего репозитория<!-- /claim:f-p4-archive-fieldlit-plasma-precedent-for-channel-predictions -->; в тексте его регистрации OSF нет номеров каналов и результатов по сгусткам. OSF: [osf.io/8q42f](https://osf.io/8q42f) · DOI: [10.17605/OSF.IO/GWA9E](https://doi.org/10.17605/OSF.IO/GWA9E)<br>*Ссылка:* [Просмотр](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study)
- **Программы излучателей**<br>*Направление:* ПО управления излучателями<br>*Ссылка:* ещё не опубликовано, открытой страницы нет
- **Сельскохозяйственное исследование**<br>*Направление:* Рост растений и семян<br>*Ссылка:* [Просмотр](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Agricultural_Study)
- **Исследование кристаллов DAAT**<br>*Направление:* Взаимодействие кристалл-человек<br>*Ссылка:* ещё не опубликовано, открытой страницы нет
- **ASRP.art**<br>*Направление:* Искусство и сознание<br>*Ссылка:* ещё не опубликовано, открытой страницы нет
- **UAP Reverse Engineering**<br>*Направление:* Анализ НЛО<br>*Ссылка:* [Просмотр](https://github.com/AdvancedScientificResearchProjects/UAP_Reverse_Engineering_Study)

Исследование плазмы — источник *гипотез*, а не свидетельство для этого исследования: направленные предсказания (CH19 ускоряет, CH21 замедляет) перенесены из плазмы, а CH17 поисковый.<!-- /claim:f-p1-thesis-readme-plasma-study-hypothesis-source-only --> <!-- claim:f-p1-thesis-readme-no-published-article-cited -->Этот репозиторий не ссылается на опубликованные статьи.<!-- /claim:f-p1-thesis-readme-no-published-article-cited -->
<!-- /excerpt -->

Полная страница: [Экосистема ASRP, регистрация и патент](guide/ECOSYSTEM.ru.md)

---

## Предварительная регистрация OSF

<!-- excerpt ECOSYSTEM 1 -->
| Поле | Значение |
|---|---|
| **Статус** | <!-- claim:f-p2-density-results-osf-registration-readme-only -->Зарегистрировано (по README); DOI регистрации в ожидании, не архивировано<!-- /claim:f-p2-density-results-osf-registration-readme-only --> |
| **Проект** | [osf.io/jgt3h](https://osf.io/jgt3h) (открыт) |
| **Регистрация** | [osf.io/vxkum](https://osf.io/vxkum) (при проверке в декабре 2026 года не открыта) |
| **Шаблон** | OSF Preregistration |
| **Реестр** | OSF Registries |
| **Дата подачи** | <!-- claim:s-saccharomyces-osf-submitted -->4 апреля 2026 (Apr 4, 2026)<!-- /claim:s-saccharomyces-osf-submitted --> |
| **Дата принятия** | <!-- claim:s-saccharomyces-osf-accepted -->7 апреля 2026 (Apr 7, 2026)<!-- /claim:s-saccharomyces-osf-accepted --> |
| **Лицензия** | CC-BY-NC-ND 4.0 International |
| **Контрибьюторы** | <!-- claim:s-saccharomyces-osf-contributors-eight -->Восемь: шесть исследователей со страницы [Исследование](guide/STUDY.ru.md#команда) и два лаборанта (здесь не называются)<!-- /claim:s-saccharomyces-osf-contributors-eight --> |

Зарегистрированное название («... Cell Dynamics and Morphology») отличается от подзаголовка README («... Fermentation Dynamics»).<!-- /claim:f-p3-design-prereg-registered-title-differs --> О времени написания копии в репозитории см. [Доказательства](guide/EVIDENCE.ru.md#вопрос-о-предрегистрации).
<!-- /excerpt -->

Полная страница: [Экосистема ASRP, регистрация и патент](guide/ECOSYSTEM.ru.md#предварительная-регистрация-osf)

---

## Связь с патентом

<!-- excerpt ECOSYSTEM 2 -->
Исследование опирается на **заявку** на Фрактальную Биомедицинскую Систему Гиперболического Поля (см. Ключевые метрики на странице [Гипотезы и дизайн](guide/DESIGN.ru.md#ключевые-метрики)): <!-- claim:f-p1-thesis-readme-patent-same-hardware-family -->аппаратные излучатели и конфигурации каналов (CH17/CH19/CH21), используемые здесь, относятся к той же аппаратной линейке, что покрыта этой подачей.<!-- /claim:f-p1-thesis-readme-patent-same-hardware-family -->

| Патент | Заявка · Статус · Ссылка |
|---|---|
| **Фрактальная Биомедицинская Система Гиперболического Поля** | *Заявка:* KZ 2025/1095.1<br>*Статус:* <!-- claim:f-p4-archive-fieldlit-patent-application-kz-2025-1095 -->Substantive Exam (как записано в прежнем README; заявка, а не выданный патент)<!-- /claim:f-p4-archive-fieldlit-patent-application-kz-2025-1095 --><br>*Ссылка:* [Просмотр](https://github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent) |

**Кто правообладатель.** <!-- claim:s-saccharomyces-applicants-not-named -->Этот репозиторий не называет заявителей казахстанских подач.<!-- /claim:s-saccharomyces-applicants-not-named --> Заявка — это не выданный патент. Прежний README заявителя не называет; текста подачи в этом репозитории нет.

<div align="center">
<a href="guide/assets/diagrams/patent-connection.ru.svg"><picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/patent-connection-mobile.ru.svg"><img src="guide/assets/diagrams/patent-connection.ru.svg" width="100%" alt="Прежняя схема связи с патентом"></picture></a><br>
<sub>Исходная схема: <a href="charts/mermaid/retry_1.png"><code>charts/mermaid/retry_1.png</code></a></sub>

<details><summary>Описание рисунка</summary>

Перерисовано с прежней схемы charts/mermaid/retry\_1.png. Заявка KZ 2025/1095.1, Fractal Biomedical Hyperbolic Field System, статус Substantive Exam, ведёт к технологии излучателей гиперболического поля, а она к четырём исследованиям: это исследование (Saccharomyces cerevisiae), исследование плазмы, сельскохозяйственное и исследование кристаллов DAAT.

</details>
</div>
<!-- /excerpt -->

Полная страница: [Экосистема ASRP, регистрация и патент](guide/ECOSYSTEM.ru.md#связь-с-патентом)

---

## Команда

<!-- excerpt STUDY 3 -->
*ФИО · Роль · Обязанности*

- **Валерия Овсянникова**<br>*Роль:* Директор департамента биомедицинских исследований; главный исследователь и руководитель экспериментальных работ<br>*Обязанности:* Автор экспериментальной программы и методологии; разработчик исследовательской инфраструктуры и аппаратных установок; проведение исследований полного цикла; физика гиперболических полей
- **Денис Банченко**<br>*Роль:* Директор программы, автор методологии и технологии<br>*Обязанности:* Координация, OSF, рабочий процесс
- **Александр Овсянников**<br>*Роль:* Главный инженер по аппаратному обеспечению<br>*Обязанности:* Электрические системы
- **Михайло Капустин**<br>*Роль:* Технический директор, директор ИИ и ИТ<br>*Обязанности:* Инфраструктура данных
- **Кирилл Змиенко**<br>*Роль:* Главный ИИ-инженер<br>*Обязанности:* Формулировка гипотез, научный анализ
- **Иван Савельев**<br>*Роль:* Директор по науке, главный редактор ASRP.science<br>*Обязанности:* Протоколы логирования, обзор методологии
- **Два лаборанта (старший и младший)**<br>*Роль:* Лабораторный персонал<br>*Обязанности:* Подготовка образцов, разделение проб, лабораторная поддержка

В прежнем README перечислены восемь исследователей; двух лаборантов здесь не называем (частные лица). Данных участников в исследовании нет: объект исследования — дрожжи.
<!-- /excerpt -->

### Ключевые слова

<!-- excerpt STUDY 4 -->
**Области:** биомедицинская инженерия, медицинская микробиология, биофизика, системная биология, пищевая микробиология, экологическая микробиология, микробиология, науки о жизни, медицинские науки, биохимия

**Теги:** биохронные процессы, биологические системы, биофизические поля, хроно-регуляция, экспериментальная биофизика, кинетика ферментации, полевые эффекты на биологию, гиперболическое поле, модуляция гиперболическим полем, неклассические взаимодействия, saccharomyces cerevisiae, ферментация дрожжей
<!-- /excerpt -->

Полная страница: [Исследование](guide/STUDY.ru.md#команда)

---

## Навигация и структура

<!-- excerpt NAVIGATION 0 -->
Это репозиторий исследования, а не программный проект: большая часть объёма — фотографии. Начните с вашего вопроса.

*Если нужно · Куда идти*

- **что исследование спрашивает и где оно сейчас**<br>*Куда идти:* [Исследование](guide/STUDY.ru.md), затем [Доказательства](guide/EVIDENCE.ru.md)
- **зарегистрированные гипотезы, дизайн и статистика**<br>*Куда идти:* [Гипотезы и дизайн](guide/DESIGN.ru.md); протокол: [`reports/experiment_protocol_ru.md`](reports/experiment_protocol_ru.md)
- **единственный проанализированный пакет и его границы**<br>*Куда идти:* [Результаты пока](guide/RESULTS.ru.md); полный отчёт: [`report_ru.md`](reports/2026-06-09_density-analysis/report_ru.md)
- **как фото соотносятся с каналами**<br>*Куда идти:* [Данные и методы](guide/DATA.ru.md); [`journal-mapping.csv`](data/photos/journal-mapping.csv), [`journal-note.txt`](data/photos/journal-note.txt)
- **числа за отчётом**<br>*Куда идти:* [`results/cv_analysis/`](results/cv_analysis/white_counts.csv), [`results/llm_full/`](results/llm_full/llm_full.json)
- **код анализа**<br>*Куда идти:* [`scripts/cv_analysis/`](scripts/cv_analysis/occupancy.py), [`scripts/llm_analysis/`](scripts/llm_analysis/run_single.py)
- **регистрация и патентная заявка**<br>*Куда идти:* [Экосистема, регистрация и патент](guide/ECOSYSTEM.ru.md); [`OSF_PREREGISTRATION.md`](OSF_PREREGISTRATION.md)
- **термины: псевдорепликация, занятость, конечная точка**<br>*Куда идти:* [Глоссарий](guide/GLOSSARY.ru.md)
- **все схемы, графики и фотографии**<br>*Куда идти:* [Рисунки](guide/FIGURES.ru.md)
- **что пока не сходится**<br>*Куда идти:* [Открытые вопросы](guide/OPEN.ru.md)
- **хаб данных прежнего README**<br>*Куда идти:* [`data/README.md`](data/README.md) (частично устарел)
- **прежние англоязычный и русскоязычный README**<br>*Куда идти:* [`en/README.md`](en/README.md), [`ru/README.md`](ru/README.md)
- **прежний README без изменений**<br>*Куда идти:* [`archive/README_2026-11-19_pre-showcase.md`](archive/README_2026-11-19_pre-showcase.md)
<!-- /excerpt -->

Полная страница: [Навигация и структура](guide/NAVIGATION.ru.md)

---

## Открытые вопросы

<!-- excerpt OPEN 0 -->
*№ · Что не сходится · Где · Что это разрешит*

- **1**<br>*Что не сходится:* <!-- claim:s-saccharomyces-prereg-contains-result -->Файл предрегистрации содержит уже полученный результат («found: raises cell count ×1.6–1.8») и впервые закоммичен 2026-06-10, после данных (2026-04-19 — 2026-04-22) и отчёта по плотности;<!-- /claim:s-saccharomyces-prereg-contains-result --> <!-- claim:f-p1-thesis-readme-prereg-primary-outcomes-differ -->README от 2026-04-09 называл первичными исходами ферментацию, файл — счёт клеток, занятость и оценку LLM<!-- /claim:f-p1-thesis-readme-prereg-primary-outcomes-differ --><br>*Где:* `OSF_PREREGISTRATION.md:33`<br>*Что это разрешит:* замороженный апрельский текст страницы OSF
- **2**<br>*Что не сходится:* <!-- claim:s-saccharomyces-reproducible-wording -->README говорит, что эффект «воспроизводим»; отчёт говорит «пока не воспроизводимый эффект»<!-- /claim:s-saccharomyces-reproducible-wording --><br>*Где:* `archive/README_2026-11-19_pre-showcase.md:402` против `reports/2026-06-09_density-analysis/report_en.md` (Conclusion)<br>*Что это разрешит:* формулировку нужно решить; отчёт строже
- **3**<br>*Что не сходится:* <!-- claim:f-p1-thesis-readme-stain-strength-inconsistent -->Концентрация красителя записана как «0.1% MB + 0.01% sodium citrate» в таблице метрик и как «0.1 mg/mL in 2% sodium citrate dihydrate» в протоколе<!-- /claim:f-p1-thesis-readme-stain-strength-inconsistent --><br>*Где:* `archive/README_2026-11-19_pre-showcase.md:100` против `archive/README_2026-11-19_pre-showcase.md:231` и `reports/experiment_protocol_en.md`<br>*Что это разрешит:* реальный рецепт лаборатории
- **4**<br>*Что не сходится:* В заметке журнала сказано «ускорение 19-й частоты», а <!-- claim:f-p3-design-prereg-channels-are-software-ids -->README утверждает, что номера каналов — идентификаторы ПО управления, а не физические частоты<!-- /claim:f-p3-design-prereg-channels-are-software-ids --><br>*Где:* `data/photos/journal-note.txt:5` против `archive/README_2026-11-19_pre-showcase.md:681`<br>*Что это разрешит:* заявление руководителя по аппаратуре
- **5**<br>*Что не сходится:* <!-- claim:f-p1-thesis-readme-combined-group-no-data -->Комбинированная группа CH17+CH19 есть в README (H9 — H11, таблица дизайна), но не в условиях файла OSF, не в сопоставлении журнала и не в данных; N = 25–50 соответствует пяти группам, в данных четыре<!-- /claim:f-p1-thesis-readme-combined-group-no-data --><br>*Где:* `archive/README_2026-11-19_pre-showcase.md:187`<br>*Что это разрешит:* проводилась ли эта группа
- **6**<br>*Что не сходится:* <!-- claim:s-saccharomyces-data-readme-stale -->`data/README.md` говорит о 198 фото и 180 HEIC и что он «NOT attribute photos»<!-- /claim:s-saccharomyces-data-readme-stale -->, что противоречит `data/photos/README.md` (<!--n:images_total-->990<!--/n--> снимков) и сопоставлению журнала<br>*Где:* `data/README.md:44`<br>*Что это разрешит:* обновление хаба данных
- **7**<br>*Что не сходится:* Пилотные слепые прогоны (24 снимка, три «аналитика») предполагают краситель типа метиленового синего; <!-- claim:f-p1-thesis-readme-pilot-blind-runs-presumed-stain -->позже исследователь подтвердил отсутствие красителя<!-- /claim:f-p1-thesis-readme-pilot-blind-runs-presumed-stain --><br>*Где:* `results/llm_blind/blind_run_2.json:13`<br>*Что это разрешит:* пометить пилоты как замещённые
- **8**<br>*Что не сходится:* Название регистрации OSF («... Cell Dynamics and Morphology») отличается от подзаголовка README («... Fermentation Dynamics»)<br>*Где:* `OSF_PREREGISTRATION.md` против `archive/README_2026-11-19_pre-showcase.md:1`<br>*Что это разрешит:* какое название зарегистрировано
- **9**<br>*Что не сходится:* README приводит прецедент для CH17 как <!-- claim:f-p1-thesis-readme-ch17-blue-whale-precedent-unsourced -->«найден в исследовании голубых китов»; в репозитории ничто его не обосновывает<!-- /claim:f-p1-thesis-readme-ch17-blue-whale-precedent-unsourced --><br>*Где:* `archive/README_2026-11-19_pre-showcase.md:204`<br>*Что это разрешит:* ссылка на источник
- **10**<br>*Что не сходится:* Заявлено «рандомизированное двойное слепое»; <!-- claim:f-p1-thesis-readme-blinding-at-scoring-only -->ослепление применено только при оценке, канал берётся из рукописного журнала, записи о рандомизации нет<!-- /claim:f-p1-thesis-readme-blinding-at-scoring-only --><br>*Где:* `archive/README_2026-11-19_pre-showcase.md:187`, `scripts/llm_analysis/prompts.py`<br>*Что это разрешит:* журнал рандомизации, если он есть
<!-- /excerpt -->

Полная страница: [Открытые вопросы](guide/OPEN.ru.md)

---

## Этика, ИС и безопасность

<!-- excerpt ETHICS 0 -->
### Классификация данных

*Уровень · Доступ · Маркировка · Описание*

- **ПУБЛИЧНЫЙ**<br>*Доступ:* Открытый<br>*Маркировка:* ЗЕЛЁНЫЙ<br>*Описание:* Общая информация
- **ИССЛЕДОВАТЕЛЬСКИЙ**<br>*Доступ:* Только команда<br>*Маркировка:* ЖЁЛТЫЙ<br>*Описание:* Исследовательские данные
- **ОГРАНИЧЕННЫЙ**<br>*Доступ:* Основная команда<br>*Маркировка:* КРАСНЫЙ<br>*Описание:* Конфиденциальный анализ
- **ВНУТРЕННИЙ**<br>*Доступ:* Только директор<br>*Маркировка:* ЧЁРНЫЙ<br>*Описание:* Только обзор уровня директора

### Чего в репозитории нет

Объект исследования — дрожжи, поэтому данных участников нет.<!-- /claim:s-saccharomyces-no-participant-data --> Фотографии — это снимки микроскопии и оборудования. <!-- claim:s-saccharomyces-no-credentials-records -->В репозитории нет учётных данных и персональных записей<!-- /claim:s-saccharomyces-no-credentials-records -->; двух лаборантов команды на этих страницах не называем.

### Статус ИС

- Связанная подача KZ 2025/1095.1 — **заявка** на патент <!-- claim:f-p1-thesis-readme-patent-application-not-validation -->(заявленный статус: экспертиза по существу)<!-- /claim:f-p1-thesis-readme-patent-application-not-validation -->. Это не выданный патент, и она не подтверждает эффект поля.
- Этот репозиторий не называет заявителей казахстанских подач; заявка — не выданный патент ([Экосистема](guide/ECOSYSTEM.ru.md#связь-с-патентом)).
- Текст исследования лицензирован по CC-BY-NC-ND 4.0 (ниже).

### Что решить (репозиторий публичный)

Репозиторий публичный. Что рецензенту стоит решить в первую очередь, из [Открытых вопросов](guide/OPEN.ru.md): можно ли называть файл предрегистрации регистрацией, формулировки README о результатах против отчёта, а также адрес в жилом стиле и личные данные прежнего README (остаются только в архивной копии).
<!-- /excerpt -->

Полная страница: [Этика, ИС и безопасность](guide/ETHICS.ru.md)

---

## Контакты

<!-- excerpt ETHICS 1 -->
<div align="center">

[![💛 Поддержать](https://img.shields.io/badge/💛%20Support%20our%20work-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)

> **Если эта работа вам полезна — поддержите нас.** 7 уровней меценатства — от Главного Филантропа до Индивидуального Вкладчика.
>
> **Поддержать:** <https://asrp.tech/en/patrons>
> **Инвестиционные запросы:** _в ожидании — добавляется при предоставлении_

</div>

### Контактная информация

| Поле | Значение |
|---|---|
| **Организация** | ТОО "Перспективные Научно-Исследовательские Разработки" |
| **Страна** | Республика Казахстан |
| **Веб-сайт** | [asrp.tech](https://asrp.tech) |
| **Email** | info@asrp.tech |

Прежний README приводит ещё и почтовый адрес; здесь он опущен и остаётся в `archive/README_2026-11-19_pre-showcase.md`.
<!-- /excerpt -->

Полная страница: [Этика, ИС и безопасность](guide/ETHICS.ru.md#поддержка-и-контакты)

---

## Глоссарий

<!-- excerpt GLOSSARY 0 -->
*Краткий разбор терминов из результатов.*

- **n.s.** — незначимо: различие слишком мало, чтобы считать его реальным.
- **p-значение** — как редко такая разница появлялась бы без настоящего эффекта; p < 0,05 = реже 5 раз из 100 (например, 6e-5 = 0,00006). Это не вероятность того, что результат случаен.
- **ρ (rho)** — показатель согласия методов от 0 до 1; ρ = 0,88 = очень высокое согласие.
- **псевдорепликация** — снимки одной чашки считаются 1 репликатом, а не многими; поэтому p-значения только описательные.
- **N=2 цикла** — результат по счёту опирается лишь на 2 независимых запуска эксперимента.
- **описательно** — p-значения даны только для масштаба и направления, не как формальное доказательство.
- **смена знака** — цикл 1 показал порядок, обратный циклам 2–3.
- **конечная точка (эндпойнт)** — снимок одного момента, а не съёмка клеток во времени.
- **CH0/CH17/CH19/CH21** — настройки излучателя; CH0 = выключен (контроль), CH17/19/21 = три конфигурации поля.
- **занятость** — доля площади снимка, занятая клетками (0 = пусто, 1 = полностью).
<!-- /excerpt -->

Полная страница: [Глоссарий](guide/GLOSSARY.ru.md)

---

## Лицензия

<!-- excerpt ETHICS 2 -->
CC-BY-NC-ND 4.0 International

Данная работа лицензирована по международной лицензии Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 (С указанием авторства — Некоммерческая — Без производных произведений) ([текст](https://creativecommons.org/licenses/by-nc-nd/4.0/)).
<!-- /excerpt -->

<!-- asrp:hubs-and-memory -->
## ASRP: хабы и память

- [Общая память ASRP](https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/main/README.ru.md): факты с источником и статусом; для ИИ-агентов — [`llms.txt`](https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/main/llms.txt)
- [Это исследование в научном хабе ASRP](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub/blob/main/docs/studies/hyperbolic-saccharomyces.ru.md)
- [Научный хаб](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub/blob/main/README.ru.md): реестр исследований и публикаций
- [Патентный хаб](https://github.com/AdvancedScientificResearchProjects/ASRP_Patents_Hub/blob/main/README.ru.md): патентные заявки (патенты по ним не выданы)
- Как цитировать: [`CITATION.cff`](CITATION.cff)

---

## Отказ от ответственности

<!-- excerpt ETHICS 3 -->
Все выводы предварительные и подлежат проверке. Ничего здесь не является медицинским, сельскохозяйственным или иным прикладным советом. Патентная заявка — это заявка на защиту, а не подтверждение эффекта поля. <!-- claim:f-p1-thesis-readme-results-do-not-establish-effect -->Результаты получены на одном пакете снимков и не устанавливают воспроизводимого эффекта.<!-- /claim:f-p1-thesis-readme-results-do-not-establish-effect -->
<!-- /excerpt -->

---

## Статус и дорожная карта

<div align="center">

**Последнее обновление:** июнь 2026 (прежний README)<!-- /claim:s-saccharomyces-last-updated-june-2026 -->

**Статус:** предварительные результаты — трек облучения/ферментации продолжается

</div>

<!-- excerpt STUDY 5 -->
**Последнее обновление** (прежний README): июнь 2026. **Статус:** предварительные результаты; <!-- claim:f-p1-thesis-readme-status-preliminary-ongoing -->трек облучения и ферментации заявлен как продолжающийся.<!-- /claim:f-p1-thesis-readme-status-preliminary-ongoing -->

### Дорожная карта

Пакет плотности — первый проанализированный срез более широкой предзарегистрированной программы.<!-- /claim:f-p4-archive-fieldlit-density-batch-registered-programme --> Полный протокол (<!--n:hypotheses-->11<!--/n--> гипотез на OSF, РКИ N=25–50, двойное слепое) охватывает трек облучения/ферментации, который ещё продолжается. В работе: дополнительные циклы (≥5), окрашивание/жизнеспособность, калибровка OD600 и полные скрипты CV-пайплайна.
<!-- /excerpt -->

Полная страница: [Исследование](guide/STUDY.ru.md#статус)
