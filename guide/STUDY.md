**English | [Русский](STUDY.ru.md)**

[← Hyperbolic Field Saccharomyces Cerevisiae Study](../README.md) · [Guide index](README.md)

<div align="center">

# The study

</div>

## What this study is

This research project investigates the effects of hyperbolic field modulation on biological process dynamics using *Saccharomyces cerevisiae* as a model system. <!-- claim:s-saccharomyces-chrono-regulatory-programme -->The study is part of a broader research program focused on chrono-regulatory and biochronal mechanisms in living systems.<!-- /claim:s-saccharomyces-chrono-regulatory-programme -->

The central objective is to determine whether controlled exposure to a structured physical field can induce measurable changes in fermentation kinetics, metabolic activity, and temporal organization of biochemical processes.<!-- /claim:f-p1-thesis-readme-central-objective-field-changes-fermentation --> Yeast fermentation provides a well-characterized and quantifiable system for assessing rate-based biological responses under controlled experimental conditions.

The study employs a controlled experimental design comparing exposed and non-exposed samples, with continuous and time-resolved measurements of fermentation dynamics. Primary outcome measures include fermentation rate, gas production, and temporal progression of metabolic activity.<!-- /claim:s-saccharomyces-design-continuous-measurements -->

This work aims to establish a reproducible experimental framework for investigating field-mediated modulation of biological systems<!-- /claim:s-saccharomyces-reproducible-framework-aim -->, with potential implications for broader applications in biophysics, systems biology, and non-pharmacological regulation of biological processes.

All experimental materials, protocols, and data will be made available via the associated OSF project and integrated GitHub repository to ensure transparency and reproducibility.<!-- /claim:s-saccharomyces-data-to-be-on-osf -->

**Where it stands.** Yeast cells were imaged under four conditions (a control and three emitter channels) in <!--n:cycles-->3<!--/n--> repeated experiments. <!-- claim:p-density-order -->In the two repeats that have cell counts, channel 17 shows more cells per field than control (<!--n:pct_ch17-->+83<!--/n-->%) and channel 21 fewer (<!--n:pct_ch21-->−21<!--/n-->%), and a blind AI scorer agrees on the ordering; the third repeat points the other way.<!-- /claim:p-density-order --> The study calls this a preliminary directional signal, not a confirmed effect. <!-- claim:f-p1-thesis-readme-fermentation-viability-untested -->Fermentation kinetics, viability and the channel 19 division-rate hypothesis have not been tested.<!-- /claim:f-p1-thesis-readme-fermentation-viability-untested --> A patent application is an IP claim, not validation of the field effect.

<div align="center">
<a href="assets/diagrams/programme-map.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/programme-map-mobile.en.svg"><img src="assets/diagrams/programme-map.en.svg" width="100%" alt="Three cards: fermentation kinetics (registered primary track, no data, not done), viability stain (registered, first batch used none, pending), density imaging (990 images in 3 cycles, preliminary); below, the registered design of 11 hypotheses and five groups, of which the data holds four"></picture></a>

<details><summary>Figure description</summary>

Three cards. Fermentation kinetics: the registered primary programme (gas production, turbidity and time to onset, indices FAI, FDI, FPI), no data in the repository, not done. Viability stain: methylene blue protocol registered; the first batch used no stain, pending. Density imaging: 990 microscopy images in 3 cycles, cell count and occupancy by channel, analysed and preliminary. Below, the registered design: 11 hypotheses, groups control, CH19, CH21, CH17 and CH17+CH19; the data holds four of the five groups.

</details>
</div>

## Registered versus analysed

The registered programme is fermentation kinetics: gas production, turbidity and time to onset, summarised in three indices (see [Hypotheses and design](DESIGN.md#outcome-variables)). The only data analysed so far is a single batch of static microscopy photographs (<!--n:images_total-->990<!--/n--> files, <!--n:cycles-->3<!--/n--> cycles) that yields **cell density**, not fermentation and not viability. The repository says so itself: the first batch used no viability stain, and staining, OD600 and fermentation outcomes remain pending. The headline comparison and its limits are on [Results so far](RESULTS.md); the claim-by-claim ledger is on [Evidence](EVIDENCE.md).

## Timeline

<div align="center">
<a href="assets/diagrams/timeline.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/timeline-mobile.en.svg"><img src="assets/diagrams/timeline.en.svg" width="100%" alt="Two lanes of eight events: the plan drawn in the earlier README (team assembled in March, OSF registration in April, irradiation in the second quarter of 2026, analysis and publication in the second half) and what the repository records (first commit 2026-03-28, photos from 2026-04-19, density report 2026-06-09, preregistration file first committed 2026-06-10, last change 2026-07-18)"></picture></a>

<details><summary>Figure description</summary>

Two lanes of eight events, in order, not to scale. Lane one, the plan drawn in the old README: Mar 28 Team assembled, protocol defined; Mar 29 Emitter upgrade 0.7 W to 60 W / 144 W; Mar 31 Microscopy and staining validated; Apr 4 OSF preregistration submitted; Apr 7 OSF registration accepted; Q2 2026 Irradiation experiments begin; Q3–Q4 2026 Data collection and CV analysis; Q3–Q4 2026 Publication preparation. Lane two, what the repository records: 2026-03-28 Repository created (first commit); 2026-04-04 OSF registration osf.io/vxkum submitted; 2026-04-19 First photos observed (198 dated, to 2026-04-22); 2026-05-06 Photo hub and manifest added to the repository; 2026-06-09 Density report v2: preliminary signal; 2026-06-10 Preregistration file first committed, results already in it; 2026-07-18 Last change: README aligned to the house template; 2026-11-19 Showcase restructuring (this change).

</details>
</div>

The upper lane is the plan as the earlier README drew it (`charts/mermaid/root_3.png`, still in the repository). The lower lane is what git history and the files record; each date was checked against its source when the picture was built. The plan places irradiation experiments in the second quarter of 2026 and data collection in the second half; <!-- claim:f-p1-thesis-readme-timeline-plan-vs-record -->the repository holds photographs dated <!--n:date_first-->2026-04-19<!--/n--> to <!--n:date_last-->2026-04-22<!--/n--> (<!--n:images_dated-->198<!--/n--> of <!--n:images_total-->990<!--/n--> carry a date) and no later experimental record.<!-- /claim:f-p1-thesis-readme-timeline-plan-vs-record -->

<div align="center">
<a href="assets/diagrams/plan-milestones.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/plan-milestones-mobile.en.svg"><img src="assets/diagrams/plan-milestones.en.svg" width="100%" alt="Earlier plan diagram: team assembled and protocol defined, emitter upgrade, microscopy and staining validated, OSF submission and acceptance, irradiation experiments, data collection, publication preparation"></picture></a><br>
<sub>Original figure: <a href="../charts/mermaid/root_3.png"><code>charts/mermaid/root_3.png</code></a></sub>

<details><summary>Figure description</summary>

Redrawn from the earlier diagram charts/mermaid/root\_3.png. Eight steps in order: Mar 28 team assembled and protocol defined; Mar 29 emitter upgrade 0.7 W to 60 W / 144 W; Mar 31 microscopy and staining validated; Apr 4 OSF preregistration submitted; Apr 7 OSF registration accepted; Q2 2026 irradiation experiments begin; Q3-Q4 2026 data collection and CV analysis; Q3-Q4 2026 publication preparation.

</details>
</div>

## Research team

*Name · Role · Responsibilities*

- **Valeria Ovseannicova**<br>*Role:* Director of Biomedical Research Department; Chief Researcher & Head of Experimental Work<br>*Responsibilities:* Author of the experimental program and methodology; research infrastructure and hardware development; full-cycle research; hyperbolic field physics
- **Denis Banchenko**<br>*Role:* Program Director, Author of Methodology & Technology<br>*Responsibilities:* Coordination, OSF registration, workflow
- **Alexandr Ovsyannikov**<br>*Role:* Head Hardware Engineer<br>*Responsibilities:* Electrical systems
- **Mykhailo Kapustin**<br>*Role:* CTO & Director of AI and IT<br>*Responsibilities:* Data infrastructure
- **Kyryl Zmiienko**<br>*Role:* Chief AI Engineer<br>*Responsibilities:* Hypothesis formulation, scientific analysis
- **Ivan Savelyev**<br>*Role:* Science Director & Editor-in-Chief ASRP.science<br>*Responsibilities:* Data logging protocols, methodology review
- **Two laboratory assistants (senior and junior)**<br>*Role:* Laboratory staff<br>*Responsibilities:* Sample preparation, probe separation, laboratory support

The earlier README lists eight researchers; the two laboratory assistants are not named here (private persons). No participant data exists in this study: the subject is yeast.

## Keywords

**Subjects:** Biomedical Engineering, Medical Microbiology, Biophysics, Systems Biology, Food Microbiology, Environmental Microbiology, Microbiology, Life Sciences, Medical Sciences, Biochemistry

**Tags:** biochronal processes, biological systems, biophysical fields, chrono-regulation, experimental biophysics, fermentation kinetics, field effects on biology, hyperbolic field, hyperbolic field modulation, non-classical interactions, saccharomyces cerevisiae, yeast fermentation

## Status

**Last updated** (earlier README): June 2026. **Status:** Preliminary results; <!-- claim:f-p1-thesis-readme-status-preliminary-ongoing -->the irradiation and fermentation track is stated as ongoing.<!-- /claim:f-p1-thesis-readme-status-preliminary-ongoing -->

### Roadmap

The density batch is the first analysed slice of a larger preregistered programme.<!-- /claim:f-p4-archive-fieldlit-density-batch-registered-programme --> The full protocol (<!--n:hypotheses-->11<!--/n--> OSF-registered hypotheses, RCT N=25–50, double-blind) covers the irradiation/fermentation track that is still ongoing. Pending: additional cycles (≥5), staining/viability, OD600 calibration, and the full CV pipeline scripts.
