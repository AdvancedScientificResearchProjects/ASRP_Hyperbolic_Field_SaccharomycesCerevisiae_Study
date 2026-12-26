**[English](DATA.md) | Русский**

[← Исследование влияния гиперболических полей на Saccharomyces cerevisiae](../README.ru.md) · [Указатель страниц](README.ru.md)

<div align="center">

# Данные и методы

</div>

## Набор данных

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
<a href="assets/diagrams/analysis-flow.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/analysis-flow-mobile.ru.svg"><img src="assets/diagrams/analysis-flow.ru.svg" width="100%" alt="Рукописный журнал, затем CSV-сопоставление, затем 990 снимков; три метода без метки канала (счёт cyto2 на 398 полях, занятость на 972 полях, слепая оценка LLM 920 полей); канал присоединяется при агрегации; один отчёт"></picture></a>

<details><summary>Описание рисунка</summary>

Слева направо: рукописный лабораторный журнал, переписанный в journal-mapping.csv (81 строк, 967 снимков, 3 цикла); набор фото (990 файлов, 972 HEIC и 18 PNG); затем три метода без метки канала: счёт клеток cyto2 на 398 полях, занятость текстуры на 972 полях и слепая оценка LLM 920 полей; канал присоединяется только при агрегации; на выходе один отчёт.

</details>
</div>

**Единица репликации.** <!-- claim:f-p2-density-results-pseudoreplication -->Репликат — цикл эксперимента (набор 001, 002, 003), а не снимок.<!-- /claim:f-p2-density-results-pseudoreplication --> Много полей одного цикла — технические подвыборки; считать их независимыми — псевдорепликация (см. [глоссарий](GLOSSARY.ru.md)). <!-- claim:f-p2-density-results-methods-not-independent -->Три метода — независимые алгоритмы, но не независимые наблюдения: два метода компьютерного зрения читают одни и те же пиксели.<!-- /claim:f-p2-density-results-methods-not-independent -->

## Аналитический пайплайн

### Обзор стека (план)

Прежний README описывает этот стек как аналитический пайплайн. В репозитории на деле уже: сегментация cyto2, оценка занятости без сегментации и скрипт слепой оценки LLM (следующий раздел). Инструменты ниже, которых нет в `scripts/` (YeastSAM, AMiGA, регрессия мутности CIELAB, napari), <!-- claim:f-p3-design-prereg-planned-stack-not-run -->**запланированы**, не запускались.<!-- /claim:f-p3-design-prereg-planned-stack-not-run -->

| Задача | Инструмент · Обоснование |
|---|---|
| **Подавление шума** | *Инструмент:* Cellpose3 восстановление в один клик<br>*Обоснование:* <!-- claim:s-saccharomyces-cellpose3-expected-help -->Ожидается помощь с шумом и размытием при съёмке через окуляр телефоном; на таких снимках не проверялось, а виньетирования нет среди искажений, о которых сообщает статья<!-- /claim:s-saccharomyces-cellpose3-expected-help --> |
| **Сегментация клеток** | *Инструмент:* YeastSAM<br>*Обоснование:* <!-- claim:f-p3-design-prereg-yeastsam-accuracy-claim -->72% точность на почкующихся клетках vs 9-18% Cellpose3<!-- /claim:f-p3-design-prereg-yeastsam-accuracy-claim --> |
| **Подсчёт колоний (макро)** | *Инструмент:* ImageJ/Fiji через PyImageJ<br>*Обоснование:* Валидирован для КОЕ, зрелый инструмент |
| **Мутность (OD600 прокси)** | *Инструмент:* CIELAB регрессия (OpenCV)<br>*Обоснование:* <!-- claim:f-p3-design-prereg-turbidity-r2-081-claim -->R²=0.81 на S. cerevisiae с iPhone<!-- /claim:f-p3-design-prereg-turbidity-r2-081-claim -->, получено для целых колб, а не для чашек Петри или полей микроскопа |
| **Оценка жизнеспособности** | *Инструмент:* Канал b* LAB в OpenCV<br>*Обоснование:* Требуется калибровка для каждой установки |
| **Кривые роста** | *Инструмент:* AMiGA (Гауссовский процесс)<br>*Обоснование:* Непараметрический, автодетекция фаз, пригоден для публикации |
| **Статистика** | *Инструмент:* LME (statsmodels) + Тьюки<br>*Обоснование:* Мощнее ANOVA для повторных измерений |
| **Аннотация/КК** | *Инструмент:* napari + плагин YeastSAM<br>*Обоснование:* Нативная интеграция Python, человек-в-цикле |

### Архитектура пайплайна

<div align="center">
<a href="assets/diagrams/planned-pipeline.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/planned-pipeline-mobile.ru.svg"><img src="assets/diagrams/planned-pipeline.ru.svg" width="100%" alt="Прежняя схема планируемого аналитического стека"></picture></a><br>
<sub>Исходная схема: <a href="../charts/mermaid/root_2.png"><code>charts/mermaid/root_2.png</code></a></sub>

<details><summary>Описание рисунка</summary>

Перерисовано с прежней схемы charts/mermaid/root\_2.png. Снимок с камеры телефона восстанавливается Cellpose3, затем выбор типа изображения разводит потоки. Микроскопия идёт в сегментацию клеток YeastSAM и морфометрию (размер, индекс почкования). Макро чашки Петри идёт в мутность и колонии OpenCV, затем CIELAB в OD600 и жизнеспособность HSV. Обе ветви ведут к кривым роста AMiGA, затем к статистике LME и ANOVA и к результатам.

</details>
</div>

### Зависимости

```
cellpose>=3.0.0          # image restoration + yeast models
yeastsam                 # budding cell segmentation
opencv-python>=4.9.0     # preprocessing, turbidity, viability
scikit-image>=0.22.0     # morphometry
napari>=0.4.19           # interactive QC
amiga                    # growth curve fitting (GP regression)
scipy>=1.12.0            # curve fitting
statsmodels>=0.14.0      # LME models
pingouin>=0.5.4          # ANOVA + effect sizes
matplotlib>=3.8.0        # visualization
seaborn>=0.13.0          # statistical plots
pandas>=2.1.0            # data management
```

## AI-анализ

Сигнал плотности перепроверен тремя независимыми аналитическими стеками (слепой LLM-визион, сегментация на основе глубокого обучения и классический CV без сегментации). Модели и их роли указаны открыто ниже.

| Провайдер | Модель · Тип · Статус |
|---|---|
| **Anthropic** | <!-- claim:f-p3-design-prereg-opus-llm-role -->*Модель:* Claude Opus 4.8 (claude-opus-4-8)<!-- /claim:f-p3-design-prereg-opus-llm-role --><br>*Тип:* Слепая визуальная оценка плотности<br>*Статус:* Готово (920 полей, подмножество, оценённое LLM) |
| **Cellpose** | <!-- claim:s-saccharomyces-cyto2-segmentation-done -->*Модель:* cyto2 (cellpose 3.x)<!-- /claim:s-saccharomyces-cyto2-segmentation-done --><br>*Тип:* CV: сегментация и подсчёт клеток<br>*Статус:* Готово |
| **Classical CV** | *Модель:* texture-occupancy + LoG blob<br>*Тип:* Плотность CV (без сегментации)<br>*Статус:* Готово |

Ослепление на практике: скрипты оценки (`scripts/llm_analysis/`) <!-- claim:s-saccharomyces-blind-scripts-neutral-names -->передают модели нейтральные имена файлов и не передают условие<!-- /claim:s-saccharomyces-blind-scripts-neutral-names -->; канал присоединяется позже через сопоставление журнала. Два более ранних пилотных прогона в `results/llm_blind/` предполагают краситель типа метиленового синего, позже исключённый руководителем; итоговая оценка — `results/llm_full/llm_full.json`.

## Структура данных

*Папка · Что в ней*

- **`data/photos/`**<br>*Что в ней:* Плоский набор фото: `manifest.json`, `journal-mapping.csv` и `.json`, `journal-note.txt`, `original/` (HEIC и PNG), `jpg/` (<!--n:jpg_previews-->972<!--/n--> превью)
- **`data/control-01` — `control-03`, `data/sample-ch17`, `sample-ch19`, `sample-ch21`, `sample-ch17-19`**<br>*Что в ней:* Аналитические корзины по протоколу, только заглушки
- **`data/equipment/`, `data/microscopy/`**<br>*Что в ней:* Фото установки и микроскопии
- **`results/cv_analysis/`**<br>*Что в ней:* `white_counts.csv`, `white_counts_morpho.csv`, `occupancy_full.csv` (и близнецы `.json`)
- **`results/llm_blind/`, `results/llm_full/`**<br>*Что в ней:* Пилотные слепые прогоны и итоговая оценка LLM
- **`reports/`**<br>*Что в ней:* Протокол (EN, RU) и отчёт по плотности с графиками
- **`scripts/`**<br>*Что в ней:* `cv_analysis/`, `llm_analysis/` и `fetch_literature.py` (<!--n:scripts_py-->9<!--/n--> файлов Python)
- **`charts/mermaid/`**<br>*Что в ней:* <!--n:charts_mermaid-->4<!--/n--> отрисованные схемы прежнего README
- **`protocols/`**<br>*Что в ней:* Пустая заглушка

Репозиторий занимает <!-- claim:s-saccharomyces-repo-size -->около 2,4 ГБ (≈2.4 GB), около 2050 отслеживаемых файлов<!-- /claim:s-saccharomyces-repo-size --> (2,050), в основном сырые фото микроскопии и оборудования в `data/`; хаб данных — [`data/README.md`](../data/README.md). Этот хаб частично устарел (см. [Открытые вопросы](OPEN.ru.md)). Полное дерево папок — на странице [Навигация](NAVIGATION.ru.md#дерево-папок).
