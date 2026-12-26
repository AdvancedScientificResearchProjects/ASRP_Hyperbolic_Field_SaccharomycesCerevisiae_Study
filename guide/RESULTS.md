**English | [Русский](RESULTS.ru.md)**

[← Hyperbolic Field Saccharomyces Cerevisiae Study](../README.md) · [Guide index](README.md)

<div align="center">

# Results so far

</div>

## Key results

**What was analysed.** The first imaging batch: <!--n:llm_fields-->920<!--/n--> fields scored by a blind LLM, <!--n:count_fields-->398<!--/n--> fields counted by cyto2 and <!--n:occupancy_fields-->972<!--/n--> fields scored for occupancy, from cycles 001–003 (<!--n:images_total-->990<!--/n--> images in all). <!-- claim:s-saccharomyces-first-batch-density -->The density of yeast cells differs by channel in the two cycles that have counts: **CH17 is the densest, CH21 falls below control, CH19 matches control by count.**<!-- /claim:s-saccharomyces-first-batch-density --> <!-- claim:f-p2-density-results-combined-evidence-verdict -->The study's own verdict is *a directional signal in cycles 2–3, not yet a reproducible effect*: cycle 1 reverses the order, the cell counts rest on two cycles, and the p-values are descriptive.<!-- /claim:f-p2-density-results-combined-evidence-verdict -->

<div align="center">
<a href="assets/diagrams/density-results.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/density-results-mobile.en.svg"><img src="assets/diagrams/density-results.en.svg" width="100%" alt="Left: mean cells per 100x field in cycles 2 and 3, control 112, CH17 205, CH19 118, CH21 88. Right: cycle 1 occupancy, control 0.141, CH17 0.189, CH19 0.134, CH21 0.246, the reverse order"></picture></a>

<details><summary>Figure description</summary>

Left: mean cell count per 100x field, cycles 2 and 3 pooled, cyto2 segmentation: control 112 (n 82), CH17 205 (+83 percent, n 112), CH19 118 (+5 percent, n 110), CH21 88 (−21 percent, n 94). Right: cycle 1, occupancy only, the fraction of the image covered by cells: control 0.141, CH17 0.189, CH19 0.134, CH21 0.246; CH21 is the densest (+74 percent), the opposite of cycles 2 and 3. CH17 ranks first and CH21 last in both cycles that have counts.

</details>
</div>

### Comparative results

| Parameter | Control (CH0) · CH17 · CH19 · CH21 |
|---|---|
| **Cell count 100×** | *Control (CH0):* <!--n:mean_ch0-->112<!--/n--><br>*CH17:* **<!--n:mean_ch17-->205<!--/n--> (<!--n:pct_ch17-->+83<!--/n-->%)**<br>*CH19:* <!--n:mean_ch19-->118<!--/n--> (<!--n:pct_ch19-->+5<!--/n-->%)<br>*CH21:* **<!--n:mean_ch21-->88<!--/n--> (<!--n:pct_ch21-->−21<!--/n-->%)** |
| **vs control (×)** | *Control (CH0):* 1.0×<br>*CH17:* **≈1.6–1.8×**<br>*CH19:* ≈1.05×<br>*CH21:* ≈0.79× |
| **Occupancy rank (cycles 2–3)** | *Control (CH0):* mid<br><!-- claim:f-p1-thesis-readme-occupancy-rank-cycles-2-3 -->*CH17:* **1st**<br>*CH19:* 2nd<br>*CH21:* **4th (lowest)**<!-- /claim:f-p1-thesis-readme-occupancy-rank-cycles-2-3 --> |
| **Cell area 100×** | *Control (CH0):* baseline<br><!-- claim:f-p2-density-results-area-all-channels-smaller -->*CH17:* −12.7% (p≈6e-11 = 0.00000000006; how rarely a difference this large would appear if the channel had no effect and the photographed fields were independent; they are not, so the value is descriptive only)<br>*CH19:* −7.6% (p≈6e-5 = 0.00006)<br>*CH21:* −6.1% (p≈4e-3 = 0.004)<!-- /claim:f-p2-density-results-area-all-channels-smaller --> |
| **Cell shape (elongation)** | *Control (CH0):* baseline<br><!-- claim:f-p1-thesis-readme-cell-shape-ch17-ch21-ns -->*CH17:* n.s. (not significant)<br>*CH19:* rounder, not thinner<br>*CH21:* n.s. (not significant)<!-- /claim:f-p1-thesis-readme-cell-shape-ch17-ch21-ns --> |

Fields counted per channel: <!-- claim:s-saccharomyces-fields-per-channel --><!--n:n_ch0-->82<!--/n--> (control), <!--n:n_ch17-->112<!--/n--> (CH17), <!--n:n_ch19-->110<!--/n--> (CH19), <!--n:n_ch21-->94<!--/n--> (CH21)<!-- /claim:s-saccharomyces-fields-per-channel -->. These numbers were recomputed for this page from `results/cv_analysis/white_counts.csv` joined to `data/photos/journal-mapping.csv`; <!-- claim:f-p1-thesis-readme-numbers-reproduce-report -->they reproduce the report. That checks the arithmetic and the join, not the imaging itself.<!-- /claim:f-p1-thesis-readme-numbers-reproduce-report -->

### Key findings

| Channel | Effect · Interpretation |
|---|---|
| **CH17** | *Effect:* +83% cell count, ≈1.6–1.8× control, <!-- claim:f-p2-density-results-order-all-methods -->densest in every method (cycles 2–3, 100×)<!-- /claim:f-p2-density-results-order-all-methods --><br>*Interpretation:* <!-- claim:f-p2-density-results-ch17-growth-enhancer -->Strongest growth enhancer in these two cycles<!-- /claim:f-p2-density-results-ch17-growth-enhancer --> |
| **CH21** | *Effect:* −21% cell count, below control, sparsest in every method<br>*Interpretation:* <!-- claim:f-p2-density-results-ch21-matches-prediction -->Deceleration, as predicted, but cycle 1 reverses this<!-- /claim:f-p2-density-results-ch21-matches-prediction --> |
| **CH19** | *Effect:* <!-- claim:f-p2-density-results-ch19-count-expected -->≈ control by count (EXPECTED, not a null)<!-- /claim:f-p2-density-results-ch19-count-expected -->; cells ~7.6% smaller in area (p≈6e-5) but so are all field channels, and <!-- claim:s-saccharomyces-ch19-budding-flat -->NOT more elongated (rounder if anything); budding flat<!-- /claim:s-saccharomyces-ch19-budding-flat --><br>*Interpretation:* <!-- claim:f-p2-density-results-ch19-verdict-unsupported -->The thinner or faster-division hypothesis is NOT supported on this endpoint batch<!-- /claim:f-p2-density-results-ch19-verdict-unsupported -->; it needs time-lapse and per-cell morphometry |

> **Caveat:** Preliminary. Two of three cycles agree; cycle 1 reverses the ordering; the data are pseudoreplicated and the p-values descriptive; <!-- claim:f-p2-density-results-confirmation-needs-5 -->the study itself asks for ≥5 cycles.<!-- /claim:f-p2-density-results-confirmation-needs-5 -->

## Per cycle and per method

| Cycle | CH0 | CH17 | CH19 | CH21 |
|---|:---:|:---:|:---:|:---:|
| Cycle 2 (100× count) | <!--n:cyc2_ch0-->95<!--/n--> | **<!--n:cyc2_ch17-->226<!--/n-->** | <!--n:cyc2_ch19-->94<!--/n--> | **<!--n:cyc2_ch21-->64<!--/n-->** |
| Cycle 3 (100× count) | <!--n:cyc3_ch0-->128<!--/n--> | **<!--n:cyc3_ch17-->191<!--/n-->** | <!--n:cyc3_ch19-->137<!--/n--> | **<!--n:cyc3_ch21-->109<!--/n-->** |
| Cycle 1 (occupancy only) | <!--n:occ1_ch0-->0.141<!--/n--> | <!--n:occ1_ch17-->0.189<!--/n--> | <!--n:occ1_ch19-->0.134<!--/n--> | **<!--n:occ1_ch21-->0.246<!--/n-->** |

CH17 ranks first and CH21 last in both cycles that have counts. In cycle 1 there is no magnification split and no count<!-- /claim:f-p2-density-results-percycle-rank -->; on occupancy CH21 is the densest (<!--n:occ1_pct_ch21-->+74<!--/n-->% against control) and CH17 is second (<!--n:occ1_pct_ch17-->+34<!--/n-->%), which inverts both headline claims. This is a sign flip in the data, not an outlier.

## Preliminary results

**Status:** first imaging batch analysed (990 total images, cycles 001–003).

**Key finding:** <!-- claim:f-p3-design-prereg-triangulated-three-stacks-claim -->a directional effect on cell density across three independent image-analysis methods<!-- /claim:f-p3-design-prereg-triangulated-three-stacks-claim --> (CV cell count, CV occupancy, blind LLM): **CH17 highest (~×1.6–1.8 vs control), CH21 below control, CH19 ≈ control.** Directionally consistent with the protocol prediction that CH21 decelerates division. The earlier README called this "reproducible"; the report says "not yet a reproducible effect", and that is the wording to use.

| Channel | Cell count 100× | vs control |
|---|:---:|:---:|
| CH0 (control) | <!--n:mean_ch0-->112<!--/n--> | — |
| **CH17** | **<!--n:mean_ch17-->205<!--/n-->** | **+83 %** |
| CH19 | <!--n:mean_ch19-->118<!--/n--> | +5 % |
| **CH21** | **<!--n:mean_ch21-->88<!--/n-->** | **−21 %** |

<div align="center">
<a href="../reports/2026-06-09_density-analysis/charts/chart_counts_100x.png"><img src="../reports/2026-06-09_density-analysis/charts/chart_counts_100x.png" width="70%" alt="Bar chart of cell count by channel at 100x: control, CH17, CH19, CH21"></a>
</div>

Per-field method agreement (Spearman): <!-- claim:f-p2-density-results-agreement-100x,f-p4-archive-fieldlit-cross-method-agreement-spearman -->CV-count ↔ occupancy ρ=0.88; occupancy ↔ LLM ρ=0.89; CV-count ↔ LLM ρ=0.81<!-- /claim:f-p2-density-results-agreement-100x,f-p4-archive-fieldlit-cross-method-agreement-spearman --> (at 100×).

> **Preliminary, not confirmatory:** 3 cycles only, cycle 1 disagrees, no scale bar; the evidence is cross-method and cross-cycle consistency, not p-values. Needs ≥5 cycles.

## Limits of the batch

1. **Replication.** Three cycles; the signal holds in cycles 2–3 and <!-- claim:s-saccharomyces-cycle1-different-protocol -->cycle 1 contradicts it (a different imaging protocol, no magnification split)<!-- /claim:s-saccharomyces-cycle1-different-protocol -->.
2. **Pseudoreplication.** <!-- claim:f-p2-density-results-pseudoreplication -->Fields within a cycle are not independent, so per-field p-values are descriptive only.<!-- /claim:f-p2-density-results-pseudoreplication -->
3. **No scale bar.** Densities are relative (cells per field, occupancy fraction), not cells per mL.<!-- /claim:f-p2-density-results-no-scale-bar -->
4. **Systematic undercount.** <!-- claim:s-saccharomyces-cyto2-undercount -->cyto2 misses about 40% of cells in dense fields; relative channel comparison stays valid<!-- /claim:s-saccharomyces-cyto2-undercount -->, absolute counts do not.
5. **Possible imaging confounds** (focus, dilution, session) per channel are not excluded<!-- /claim:f-p2-density-results-confound-not-excluded -->; the two CV methods read the same pixels.
6. **No viability measure.** There is no vital stain in this batch.
7. **CH19's kinetic hypothesis is untestable from static endpoints.**<!-- /claim:f-p2-density-results-ch19-kinetic-untestable --> It needs OD600 doubling time and time-lapse.

Full report: [EN](../reports/2026-06-09_density-analysis/report_en.md) | [RU](../reports/2026-06-09_density-analysis/report_ru.md).

## Reports

| # | Report · Date · Status · EN · RU |
|---|---|
| 1 | <!-- claim:s-saccharomyces-density-report-published -->*Report:* Density response to field exposure (triangulated CV + LLM)<br>*Date:* 2026-06-09<br>*Status:* Complete<!-- /claim:s-saccharomyces-density-report-published --><br>*EN:* [EN](../reports/2026-06-09_density-analysis/report_en.md)<br>*RU:* [RU](../reports/2026-06-09_density-analysis/report_ru.md) |

The experiment protocol is in [`reports/experiment_protocol_en.md`](../reports/experiment_protocol_en.md) ([RU](../reports/experiment_protocol_ru.md)).
