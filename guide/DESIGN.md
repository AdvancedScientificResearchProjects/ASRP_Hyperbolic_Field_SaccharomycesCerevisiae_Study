**English | [Русский](DESIGN.ru.md)**

[← Hyperbolic Field Saccharomyces Cerevisiae Study](../README.md) · [Guide index](README.md)

<div align="center">

# Hypotheses and design

</div>

This page is the **registered plan**: what the study set out to test and how. It is not a record of what was measured<!-- /claim:s-saccharomyces-design-page-is-plan -->; for that see [Results so far](RESULTS.md) and [Evidence](EVIDENCE.md). <!-- claim:s-saccharomyces-prereg-copy-disputed -->The in-repository copy of the preregistration is itself disputed<!-- /claim:s-saccharomyces-prereg-copy-disputed --> (see [Open questions](OPEN.md)).

## Key metrics

| Parameter | Value |
|---|---|
| **Model organism** | <!-- claim:s-saccharomyces-organism-batch -->*Saccharomyces cerevisiae* (Dr. Oetker dry yeast, 7g, batch L329 M68)<!-- /claim:s-saccharomyces-organism-batch --> |
| **Study type** | <!-- claim:f-p1-thesis-readme-registered-design-rct -->Randomized Controlled Experiment, double-blind (as registered)<!-- /claim:f-p1-thesis-readme-registered-design-rct --> |
| **Irradiation duration** | <!-- claim:s-saccharomyces-irradiation-80min -->80 minutes (1h 20m) per session<!-- /claim:s-saccharomyces-irradiation-80min --> |
| **Channels** | <!-- claim:s-saccharomyces-channels-list -->CH17, CH19, CH21, CH17+CH19<!-- /claim:s-saccharomyces-channels-list --> |
| **Samples per condition** | 5-10 independent samples |
| **Total sample size** | <!-- claim:f-p3-design-prereg-sample-size -->N = 25-50<!-- /claim:f-p3-design-prereg-sample-size --> |
| **Blinding** | <!-- claim:s-saccharomyces-blinding-registered -->Double-blind: coded identifiers, researchers unaware of conditions during analysis (as registered; the repository shows blinding at scoring only and no randomisation record)<!-- /claim:s-saccharomyces-blinding-registered --> |
| **Randomization** | Simple random assignment via RNG |
| **Emitter power** | <!-- claim:s-saccharomyces-emitter-power -->60W avg / 144W peak (6 nodes, clean sine wave)<!-- /claim:s-saccharomyces-emitter-power --> |
| **Temperature** | <!-- claim:f-p3-design-prereg-temperature-two-sites -->10 C (basement) / 18 C (lab)<!-- /claim:f-p3-design-prereg-temperature-two-sites --> |
| **Viability assay** | <!-- claim:s-saccharomyces-viability-stain-method -->Methylene blue staining (0.1% MB + 0.01% sodium citrate)<!-- /claim:s-saccharomyces-viability-stain-method -->; see the note on the stain strength below |
| **Logging interval** | <!-- claim:s-saccharomyces-logging-interval -->1 measurement per minute (~80 per session)<!-- /claim:s-saccharomyces-logging-interval --> |
| **OSF registration** | <!-- claim:s-saccharomyces-osf-vxkum-date -->[osf.io/vxkum](https://osf.io/vxkum) (Apr 4, 2026)<!-- /claim:s-saccharomyces-osf-vxkum-date --> |
| **Patent** | Application KZ 2025/1095.1, Fractal Biomedical Hyperbolic Field System (an application, not a granted patent) |

## Hypotheses

*<!-- claim:f-p4-archive-fieldlit-all-hypotheses-prereg -->All hypotheses are stated as preregistered on OSF ([osf.io/vxkum](https://osf.io/vxkum)) prior to data collection.<!-- /claim:f-p4-archive-fieldlit-all-hypotheses-prereg --> The repository's own copy of the registration was first committed after the data; see [Open questions](OPEN.md).*

### H1: Primary Hypothesis

Exposure of *Saccharomyces cerevisiae* to hyperbolic field modulation will produce measurable differences in fermentation dynamics compared to non-exposed control samples.<!-- /claim:s-saccharomyces-h1-fermentation-differences -->

### H2: Channel-Specific Effects

Different hyperbolic field configurations (CH19, CH21, CH17) will produce distinct and measurable effects on fermentation dynamics<!-- /claim:s-saccharomyces-h2-channel-specific --> compared to control conditions.

### H3: Directional Channel Hypothesis

Based on prior observations in plasma systems (companion Blood Plasma Study, osf.io/8q42f, DOI 10.17605/OSF.IO/GWA9E), it is hypothesised that <!-- claim:s-saccharomyces-h3-directional-channels -->CH19 exposure will be associated with increased fermentation activity<!-- /claim:s-saccharomyces-h3-directional-channels --> (e.g., faster metabolic dynamics — i.e. accelerated division rate / dynamics, NOT an increase in biomass or cell count; count ≈ control is the expected outcome for CH19; the count increase belongs to CH17), while CH21 exposure will be associated with reduced or delayed activity relative to control samples.

### H4: Temporal Dynamics

If hyperbolic field effects persist beyond the exposure period, <!-- claim:s-saccharomyces-h4-temporal-dynamics -->differences between experimental conditions will increase over time, becoming more pronounced at later observation points<!-- /claim:s-saccharomyces-h4-temporal-dynamics --> (e.g., 12 hours post-exposure).

### H5: Transient Effect

If the effect is limited to the exposure period, <!-- claim:s-saccharomyces-h5-transient-effect -->differences between conditions will be observable during or immediately after exposure but will not significantly increase after the field is turned off<!-- /claim:s-saccharomyces-h5-transient-effect -->.

### H6: Immediate Morphological Effect

Hyperbolic field exposure may induce immediate observable changes in sample properties<!-- /claim:s-saccharomyces-h6-immediate-morphology --> (e.g., turbidity, texture, or visible morphology) during or immediately after exposure.

### H7: CH17 Uncertainty

The effect of CH17 is currently unknown.<!-- /claim:f-p3-design-prereg-prereg-ch17-unknown --> It may (a) produce a weaker directional effect similar to CH19, (b) induce qualitatively different changes (e.g., morphological alterations), or (c) produce no measurable effect compared to control.

### H8: Exploratory Variability

Exposure may alter the variability and consistency of fermentation dynamics across samples<!-- /claim:s-saccharomyces-h8-variability -->, reflecting potential non-linear or system-level responses.

### H9: Combined Channel Interaction

Simultaneous exposure to multiple hyperbolic field configurations (e.g., CH17 + CH19) <!-- claim:s-saccharomyces-h9-combined-interaction -->may produce interaction effects on fermentation dynamics that differ from the effects of individual channels<!-- /claim:s-saccharomyces-h9-combined-interaction -->.

### H10: Additive vs Non-Linear Effects

Combined exposure may result in (a) additive effects (sum of individual channel effects), (b) synergistic amplification, or (c) antagonistic interactions<!-- /claim:s-saccharomyces-h10-additive-nonlinear -->, leading to outcomes that are not predictable from single-channel conditions.

### H11: Directional Combination

If CH19 is associated with increased activity and CH17 exhibits a similar or intermediate effect, <!-- claim:s-saccharomyces-h11-directional-combination -->combined exposure (CH17 + CH19) may lead to enhanced fermentation dynamics compared to either channel alone<!-- /claim:s-saccharomyces-h11-directional-combination -->.


## Experimental design

### Design type

| Parameter | Value |
|---|---|
| **Type** | Randomized, double-blind, controlled (as registered) |
| **Groups** | Control, CH19, CH21, CH17, CH17+CH19 |
| **Samples per group** | 5-10 independent samples |
| **Total N** | 25-50 |
| **Blinding** | Coded sample identifiers; researchers unaware of conditions during analysis |
| **Randomization** | Simple random assignment via RNG at sample level |

### Sample groups

<div align="center">
<a href="assets/diagrams/design-groups.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/design-groups-mobile.en.svg"><img src="assets/diagrams/design-groups.en.svg" width="100%" alt="Earlier diagram: four treatment groups CH17, CH19, CH21 and CH17+CH19 and one control group, 5-10 samples each, flowing to measurements and results"></picture></a><br>
<sub>Original figure: <a href="../charts/mermaid/root_1.png"><code>charts/mermaid/root_1.png</code></a></sub>

<details><summary>Figure description</summary>

Redrawn from the earlier diagram charts/mermaid/root\_1.png. Four treatment groups, CH17, CH19, CH21 and CH17+CH19, and one control group, each stated as 5-10 samples, flow into measurements and then results.

</details>
</div>

The data holds four of these five groups: the combined group CH17+CH19 is not in the journal mapping or in the photographs ([Evidence](EVIDENCE.md)).

### Channel predictions

| Channel | Effect · Plasma Precedent |
|---|---|
| **CH19** | <!-- claim:s-saccharomyces-ch19-plasma-precedent -->*Effect:* Accelerated fermentation phases<br>*Plasma Precedent:* Most coagulated + lysis<!-- /claim:s-saccharomyces-ch19-plasma-precedent --> |
| **CH21** | <!-- claim:s-saccharomyces-ch21-plasma-precedent -->*Effect:* Delayed fermentation phases<br>*Plasma Precedent:* Lagged behind control<!-- /claim:s-saccharomyces-ch21-plasma-precedent --> |
| **CH17** | *Effect:* Unknown -- 3 scenarios (H7)<br>*Plasma Precedent:* Found in blue whale research |
| **CH17+CH19** | *Effect:* Interaction effects (H9, H10, H11)<br>*Plasma Precedent:* Not tested in plasma |

Precedents as stated in this study; the text of the plasma study's OSF registration contains no channel numbers or clot results.

### Environment

| Parameter | Value |
|---|---|
| **Location** | Basement (-1 floor) |
| **Lighting** | <!-- claim:s-saccharomyces-dark-irradiation -->Complete darkness during irradiation<!-- /claim:s-saccharomyces-dark-irradiation --> |
| **Temperature** | 10 C (basement); 18 C (3rd floor lab) |
| **Light monitoring** | Photoresistors |

### Observation schedule

| Timepoint | Action |
|---|---|
| Before irradiation | Photograph + microscopy |
| Immediately after | Photograph + microscopy |
| 3h post-exposure | Photograph |
| 6h | Photograph |
| 12h | Photograph + microscopy |
| 24h | Photograph + microscopy + staining |
| 48h | Photograph + microscopy + staining |

### Viability assay

**Methylene blue staining:**
- 100 uL cell suspension + 100 uL methylene blue (0.1 mg/mL in 2% sodium citrate dihydrate)<!-- /claim:f-p3-design-prereg-viability-assay-registered -->
- 5 min incubation at room temperature
- Dead cells stain blue (cannot reduce dye)
- Live cells remain unstained (reduce dye)
- Budding cells with slight staining count as live

> **Note:** This is the *registered* viability protocol. <!-- claim:f-p1-thesis-readme-first-batch-no-viability-stain,f-p2-density-results-no-viability -->The **first analysed microscopy batch (2026-06-09, 990 total images — 972 HEIC eyepiece microscopy fields + 18 PNG digital microscopy) used NO viability stain** (researcher-confirmed; the blue cast in those images is medium/illumination), so that batch reports cell **density only**, not live/dead viability.<!-- /claim:f-p1-thesis-readme-first-batch-no-viability-stain,f-p2-density-results-no-viability --> Staining / OD600 / fermentation outcomes remain pending.

The stain strength is written two ways in the earlier README: "0.1% MB + 0.01% sodium citrate" in the metrics table and "0.1 mg/mL in 2% sodium citrate dihydrate" in the protocol (see [Open questions](OPEN.md)).

## Outcome variables

### Primary outcomes

| Variable | Measurement |
|---|---|
| **Fermentation activity (rate)** | Observable gas production and turbidity changes over time |
| **Time to fermentation onset** | Time from start to visible signs of activity |
| **Fermentation progression dynamics** | Temporal evolution across predefined timepoints |
| **Qualitative morphology (exploratory)** | Turbidity patterns, texture, growth characteristics |

### Derived indices

| Index | Formula · Description |
|---|---|
| **FAI (Fermentation Activity Index)** | <!-- claim:s-saccharomyces-index-fai -->*Formula:* AUC_condition / AUC_control<br>*Description:* Relative fermentation activity<!-- /claim:s-saccharomyces-index-fai --> |
| **FDI (Fermentation Delay Index)** | <!-- claim:s-saccharomyces-index-fdi -->*Formula:* lag_condition - lag_control<br>*Description:* Lag phase difference<!-- /claim:s-saccharomyces-index-fdi --> |
| **FPI (Fermentation Progression Index)** | <!-- claim:s-saccharomyces-index-fpi -->*Formula:* umax_condition / umax_control<br>*Description:* Maximum growth rate ratio<!-- /claim:s-saccharomyces-index-fpi --> |

### Control variables

Temperature, medium composition, container type, time from preparation to exposure.

## Statistical analysis

### Primary analysis

Linear Mixed-Effects Model (LME) comparing fermentation dynamics across conditions<!-- /claim:f-p3-design-prereg-registered-stat-plan -->:

```
log(OD) ~ Condition * Timepoint + (1 | SampleID)
```

- **Between-subject factor:** Exposure condition (Control, CH19, CH21, CH17, CH17+CH19)
- **Within-subject factor:** Time (immediate, 3h, 6h, 12h, 24h, 48h)
- **Post-hoc:** Tukey-adjusted pairwise comparisons
- **Non-parametric alternative:** Kruskal-Wallis if ANOVA assumptions violated
- **Significance threshold:** p < 0.05 (two-tailed)
- **Effect sizes:** Cohen's d, partial eta squared
- **Multiple comparisons:** Tukey HSD for conditions, Bonferroni for timepoints

This analysis is **planned and not run**: there is no optical-density data in the repository.<!-- /claim:f-p2-density-results-lme-not-run --> The results on [Results so far](RESULTS.md) are descriptive.

### Success criteria

- p < 0.05 on primary outcome
- Moderate effect size (d >= 0.4)<!-- /claim:s-saccharomyces-success-criteria -->
- Transfer to at least one secondary outcome
- Subjective-only effects without quantitative confirmation = weak evidence

### Data exclusion

- Contamination, preparation failure, or recording failure only<!-- /claim:f-p3-design-prereg-exclusion-rules -->
- Outliers reported but not removed
- Missing observations not imputed

## Equipment

| Equipment | Specification |
|---|---|
| **Emitter system** | 6 nodes, 60W avg / 144W peak, clean sine wave |
| **Temperature sensors** | <!-- claim:s-saccharomyces-dht11-sensors -->DHT11 digital (temp + humidity), placed next to each sample<!-- /claim:s-saccharomyces-dht11-sensors --> |
| **Light sensors** | Photoresistors + ADC |
| **Microscope** | Light microscope with strong LED illumination |
| **Data center** | Linux-based microprocessor, 1 TB storage, auto-logging |
| **Containers** | Petri dishes |
| **Staining supplies** | Methylene blue 0.1 mg/mL, sodium citrate dihydrate 2%, glass slides |

The emitter control software is a separate repository ([ASRP ecosystem](ECOSYSTEM.md)); <!-- claim:s-saccharomyces-logs-channel-ids-only -->this study logs only channel identifiers<!-- /claim:s-saccharomyces-logs-channel-ids-only -->.
