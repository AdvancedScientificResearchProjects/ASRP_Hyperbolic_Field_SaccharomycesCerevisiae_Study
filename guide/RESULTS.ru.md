**[English](RESULTS.md) | Русский**

[← Исследование влияния гиперболических полей на Saccharomyces cerevisiae](../README.ru.md) · [Указатель страниц](README.ru.md)

<div align="center">

# Результаты пока

</div>

## Ключевые результаты

**Что проанализировано.** Первый пакет снимков: <!--n:llm_fields-->920<!--/n--> полей оценены слепым LLM, <!--n:count_fields-->398<!--/n--> полей посчитаны cyto2 и <!--n:occupancy_fields-->972<!--/n--> полей оценены по занятости, циклы 001–003 (<!--n:images_total-->990<!--/n--> изображений всего). <!-- claim:s-saccharomyces-first-batch-density -->Плотность клеток дрожжей различается по каналам в двух циклах, где есть счёт: **CH17 самый плотный, CH21 ниже контроля, CH19 совпадает с контролем по счёту.**<!-- /claim:s-saccharomyces-first-batch-density --> <!-- claim:f-p2-density-results-combined-evidence-verdict -->Собственный вывод исследования: *направленный сигнал в циклах 2–3, пока не воспроизводимый эффект*: цикл 1 обращает порядок, счёт клеток опирается на два цикла, p-значения описательные.<!-- /claim:f-p2-density-results-combined-evidence-verdict -->

<div align="center">
<a href="assets/diagrams/density-results.ru.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/density-results-mobile.ru.svg"><img src="assets/diagrams/density-results.ru.svg" width="100%" alt="Слева: средний счёт клеток на поле 100× в циклах 2 и 3, контроль 112, CH17 205, CH19 118, CH21 88. Справа: занятость в цикле 1, контроль 0.141, CH17 0.189, CH19 0.134, CH21 0.246, обратный порядок"></picture></a>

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
| **Площадь клеток 100×** | *Контроль (CH0):* база<br><!-- claim:f-p2-density-results-area-all-channels-smaller -->*CH17:* −12.7% (p≈6e-11 = 0.00000000006, вероятность случайности)<br>*CH19:* −7.6% (p≈6e-5 = 0.00006)<br>*CH21:* −6.1% (p≈4e-3 = 0.004)<!-- /claim:f-p2-density-results-area-all-channels-smaller --> |
| **Форма (вытянутость)** | *Контроль (CH0):* база<br><!-- claim:f-p1-thesis-readme-cell-shape-ch17-ch21-ns -->*CH17:* незначимо<br>*CH19:* круглее, не тоньше<br>*CH21:* незначимо<!-- /claim:f-p1-thesis-readme-cell-shape-ch17-ch21-ns --> |

Полей со счётом по каналам: <!-- claim:s-saccharomyces-fields-per-channel --><!--n:n_ch0-->82<!--/n--> (контроль), <!--n:n_ch17-->112<!--/n--> (CH17), <!--n:n_ch19-->110<!--/n--> (CH19), <!--n:n_ch21-->94<!--/n--> (CH21)<!-- /claim:s-saccharomyces-fields-per-channel -->. Эти числа пересчитаны для этой страницы из `results/cv_analysis/white_counts.csv` и `data/photos/journal-mapping.csv`; <!-- claim:f-p1-thesis-readme-numbers-reproduce-report -->они воспроизводят отчёт. Это проверяет арифметику и сопоставление, но не сами снимки.<!-- /claim:f-p1-thesis-readme-numbers-reproduce-report -->

### Ключевые выводы

| Канал | Эффект · Интерпретация |
|---|---|
| **CH17** | *Эффект:* +83% к счёту, ≈1.6–1.8× контроля, <!-- claim:f-p2-density-results-order-all-methods -->самый плотный во всех методах (циклы 2–3, 100×)<!-- /claim:f-p2-density-results-order-all-methods --><br>*Интерпретация:* <!-- claim:f-p2-density-results-ch17-growth-enhancer -->Сильнейший стимулятор роста в этих двух циклах<!-- /claim:f-p2-density-results-ch17-growth-enhancer --> |
| **CH21** | *Эффект:* −21% к счёту, ниже контроля, самый разреженный во всех методах<br>*Интерпретация:* <!-- claim:f-p2-density-results-ch21-matches-prediction -->Замедление, как и предсказано, но цикл 1 это обращает<!-- /claim:f-p2-density-results-ch21-matches-prediction --> |
| **CH19** | *Эффект:* <!-- claim:f-p2-density-results-ch19-count-expected -->≈ контроль по счёту (ОЖИДАЕМО, не нулевой)<!-- /claim:f-p2-density-results-ch19-count-expected -->; клетки ~7.6% меньше по площади (p≈6e-5), но это у всех каналов поля, и <!-- claim:s-saccharomyces-ch19-budding-flat -->НЕ более вытянутые (скорее круглее); почкование без изменений<!-- /claim:s-saccharomyces-ch19-budding-flat --><br>*Интерпретация:* <!-- claim:f-p2-density-results-ch19-verdict-unsupported -->Гипотеза «тоньше / быстрее делятся» на этой конечной точке НЕ подтверждена<!-- /claim:f-p2-density-results-ch19-verdict-unsupported -->; нужны тайм-лапс и поклеточная морфометрия |

> **Оговорка:** предварительно. Два цикла из трёх согласуются; цикл 1 обращает порядок; данные псевдореплицированы, p-значения описательные; <!-- claim:f-p2-density-results-confirmation-needs-5 -->само исследование просит ≥5 циклов.<!-- /claim:f-p2-density-results-confirmation-needs-5 -->

## По циклам и по методам

| Цикл | CH0 | CH17 | CH19 | CH21 |
|---|:---:|:---:|:---:|:---:|
| <!-- claim:s-saccharomyces-cycle2-counts -->Цикл 2 (счёт 100×)<!-- /claim:s-saccharomyces-cycle2-counts --> | <!--n:cyc2_ch0-->95<!--/n--> | **<!--n:cyc2_ch17-->226<!--/n-->** | <!--n:cyc2_ch19-->94<!--/n--> | **<!--n:cyc2_ch21-->64<!--/n-->** |
| <!-- claim:f-p2-density-results-percycle-rank -->Цикл 3 (счёт 100×)<!-- /claim:f-p2-density-results-percycle-rank --> | <!--n:cyc3_ch0-->128<!--/n--> | **<!--n:cyc3_ch17-->191<!--/n-->** | <!--n:cyc3_ch19-->137<!--/n--> | **<!--n:cyc3_ch21-->109<!--/n-->** |
| Цикл 1 (только занятость) | <!--n:occ1_ch0-->0.141<!--/n--> | <!--n:occ1_ch17-->0.189<!--/n--> | <!--n:occ1_ch19-->0.134<!--/n--> | **<!--n:occ1_ch21-->0.246<!--/n-->** |

CH17 первый, а CH21 последний в обоих циклах со счётом. В цикле 1 нет разделения по увеличению и нет счёта; по занятости самый плотный CH21 (<!--n:occ1_pct_ch21-->+74<!--/n-->% к контролю), CH17 второй (<!--n:occ1_pct_ch17-->+34<!--/n-->%), что обращает оба главных утверждения. Это смена знака в данных, а не выброс.

## Предварительные результаты

**Статус:** проанализирован первый пакет снимков (990 изображений всего, циклы 001–003).

**Ключевой вывод:** <!-- claim:f-p3-design-prereg-triangulated-three-stacks-claim -->направленный эффект на плотность клеток по трём независимым методам анализа изображений<!-- /claim:f-p3-design-prereg-triangulated-three-stacks-claim --> (CV-счёт, CV-занятость, слепой LLM): **CH17 выше всех (~×1.6–1.8 к контролю), CH21 ниже контроля, CH19 ≈ контроль.** Направленно согласуется с предсказанием протокола (CH21 замедляет деление). Прежний README называл это «воспроизводимым»; отчёт говорит «пока не воспроизводимый эффект», и пользоваться надо этой формулировкой.

| Канал | Счёт 100× | к контролю |
|---|:---:|:---:|
| CH0 (контроль) | <!--n:mean_ch0-->112<!--/n--> | — |
| **CH17** | **<!--n:mean_ch17-->205<!--/n-->** | **+83 %** |
| CH19 | <!--n:mean_ch19-->118<!--/n--> | +5 % |
| **CH21** | **<!--n:mean_ch21-->88<!--/n-->** | **−21 %** |

<div align="center">
<a href="../reports/2026-06-09_density-analysis/charts/chart_counts_100x.png"><img src="../reports/2026-06-09_density-analysis/charts/chart_counts_100x.png" width="70%" alt="Столбчатая диаграмма счёта клеток по каналам при 100×: контроль, CH17, CH19, CH21"></a>
</div>

Согласие методов по кадрам (Спирмен): <!-- claim:f-p2-density-results-agreement-100x,f-p4-archive-fieldlit-cross-method-agreement-spearman -->счёт ↔ занятость ρ=0.88; занятость ↔ LLM ρ=0.89; счёт ↔ LLM ρ=0.81<!-- /claim:f-p2-density-results-agreement-100x,f-p4-archive-fieldlit-cross-method-agreement-spearman --> (при 100×).

> **Предварительно, не доказательство:** только 3 цикла, цикл 1 противоречит, нет масштабной линейки; доказательство — согласованность методов и циклов, а не p-значения. Нужно ≥5 циклов.

## Границы пакета

1. **Репликация.** Три цикла; сигнал держится в циклах 2–3, а <!-- claim:s-saccharomyces-cycle1-different-protocol -->цикл 1 ему противоречит (другой протокол съёмки, нет разделения по увеличению)<!-- /claim:s-saccharomyces-cycle1-different-protocol -->.
2. **Псевдорепликация.** <!-- claim:f-p2-density-results-pseudoreplication -->Поля внутри цикла не независимы, поэтому p-значения по кадрам только описательные.<!-- /claim:f-p2-density-results-pseudoreplication -->
3. **Нет масштабной линейки.** Плотности относительные (клеток на поле, доля занятости), а не клеток на мл.<!-- /claim:f-p2-density-results-no-scale-bar -->
4. **Систематический недосчёт.** <!-- claim:s-saccharomyces-cyto2-undercount -->cyto2 пропускает около 40% клеток в плотных полях; относительное сравнение каналов остаётся верным<!-- /claim:s-saccharomyces-cyto2-undercount -->, абсолютные счёты — нет.
5. **Возможные артефакты съёмки** (фокус, разведение, сессия) по каналам не исключены<!-- /claim:f-p2-density-results-confound-not-excluded -->; два CV-метода читают одни пиксели.
6. **Нет меры жизнеспособности.** Витального красителя в этом пакете нет.
7. **Кинетическая гипотеза CH19 не проверяема по статичным конечным точкам.**<!-- /claim:f-p2-density-results-ch19-kinetic-untestable --> Нужны время удвоения по OD600 и тайм-лапс.

Полный отчёт: [EN](../reports/2026-06-09_density-analysis/report_en.md) | [RU](../reports/2026-06-09_density-analysis/report_ru.md).

## Отчёты

| № | Отчёт · Дата · Статус · EN · RU |
|---|---|
| 1 | <!-- claim:s-saccharomyces-density-report-published -->*Отчёт:* Отклик плотности на воздействие поля (CV + LLM)<br>*Дата:* 2026-06-09<br>*Статус:* Завершено<!-- /claim:s-saccharomyces-density-report-published --><br>*EN:* [EN](../reports/2026-06-09_density-analysis/report_en.md)<br>*RU:* [RU](../reports/2026-06-09_density-analysis/report_ru.md) |

Протокол эксперимента — [`reports/experiment_protocol_ru.md`](../reports/experiment_protocol_ru.md) ([EN](../reports/experiment_protocol_en.md)).
