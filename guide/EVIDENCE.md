**English | [Русский](EVIDENCE.ru.md)**

[← Hyperbolic Field Saccharomyces Cerevisiae Study](../README.md) · [Guide index](README.md)

<div align="center">

# Evidence: claimed versus shown

</div>

## Claimed versus shown

<div align="center">
<a href="assets/diagrams/claimed-vs-shown.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/claimed-vs-shown-mobile.en.svg"><img src="assets/diagrams/claimed-vs-shown.en.svg" width="100%" alt="Seven rows: primary outcome (fermentation claimed, no such data, not done), density signal (CH17 up and CH21 down in cycles 2-3, cycle 1 reverses, preliminary), replication (README says reproducible, the report says not yet, preliminary), preregistration (file added after the data, disputed), CH19 division rate (not supported, not done), design (blinding at scoring only, partly), patent (application number only)"></picture></a>

<details><summary>Figure description</summary>

Seven rows: topic, what the README or protocol says, what the files show, and a state word. Fermentation kinetics claimed as primary; no such data (not done). Direction of the density effect: CH17 more cells, CH21 fewer; shown in two cycles, cycle 1 reverses (preliminary). Replication: README says reproducible; the report says not yet (preliminary). Preregistered before data: the in-repository file was added on 2026-06-10, after the data (disputed). CH19 faster division: not supported on this batch (not shown). Blinded randomised design: blinding at scoring only (partly). Patent: an application number only (application).

</details>
</div>

A claim is marked **shown** only when a file in the repository carries it. The study asks whether a structured field changes yeast division; <!-- claim:f-p1-thesis-readme-only-density-signal-shown -->what the files support is one preliminary density signal. Everything else, including the registered fermentation programme, is a plan.<!-- /claim:f-p1-thesis-readme-only-density-signal-shown -->

Every row below names its source (`path:line`, at the repository's commit `5942aa8`).

*Topic · Claimed · Shown · State · Source*

- **Primary outcome**<br>*Claimed:* Fermentation rate, gas production, onset; indices FAI, FDI, FPI<br>*Shown:* <!-- claim:f-p2-density-results-no-fermentation-data -->No fermentation, gas, OD600 or kinetic data exist in the repository<!-- /claim:f-p2-density-results-no-fermentation-data --><br>*State:* not done<br>*Source:* `README.md:66` (archived copy `archive/README_2026-11-19_pre-showcase.md`)
- **Statistics plan**<br>*Claimed:* LME on optical density over timepoints<br>*Shown:* Not run: no OD data; results are descriptive only<br>*State:* not done<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:311`
- **Density signal**<br>*Claimed:* CH17 raises and CH21 lowers cell count<br>*Shown:* Cell count per 100× field, cycles 2–3: CH0 <!--n:mean_ch0-->112<!--/n-->, CH17 <!--n:mean_ch17-->205<!--/n--> (<!--n:pct_ch17-->+83<!--/n-->%), CH19 <!--n:mean_ch19-->118<!--/n-->, CH21 <!--n:mean_ch21-->88<!--/n--> (<!--n:pct_ch21-->−21<!--/n-->%); recomputed here from the CSV files and equal to the report<br>*State:* preliminary<br>*Source:* `reports/2026-06-09_density-analysis/report_en.md:79`
- **Order in each cycle**<br>*Claimed:* Same order in the cycles<br>*Shown:* CH17 rank 1 and CH21 rank 4 in both cycles with 100× data<br>*State:* preliminary<br>*Source:* `reports/2026-06-09_density-analysis/report_en.md:106`
- **Cycle 1**<br>*Claimed:* (not claimed)<br>*Shown:* On occupancy cycle 1 reverses the order: CH21 <!--n:occ1_ch21-->0.246<!--/n--> against control <!--n:occ1_ch0-->0.141<!--/n-->; the report documents the flip itself<br>*State:* shown<br>*Source:* `reports/2026-06-09_density-analysis/report_en.md:113`
- **Replication**<br>*Claimed:* README: "reproducible directional effect"<br>*Shown:* Report: "not yet a reproducible effect"; confirmation needs ≥5 cycles under one imaging protocol<br>*State:* preliminary<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:402`, `reports/2026-06-09_density-analysis/report_en.md:165`
- **Method agreement**<br>*Claimed:* Three independent methods<br>*Shown:* Strong per field (rho 0.81–0.89 at 100×), reported in the report, not recomputed here; the two CV methods read the same pixels<br>*State:* preliminary<br>*Source:* `reports/2026-06-09_density-analysis/report_en.md:138`
- **CH19 division rate**<br>*Claimed:* CH19 accelerates division, thinner cells<br>*Shown:* Not supported on this endpoint batch: cell area −7.6% but all field channels are smaller, cells not more elongated, budding flat<br>*State:* not shown<br>*Source:* `reports/2026-06-09_density-analysis/report_en.md:201`
- **Preregistration**<br>*Claimed:* 11 hypotheses preregistered before data collection<br>*Shown:* The in-repository `OSF_PREREGISTRATION.md` was first committed on 2026-06-10, after the data (2026-04-19 to 2026-04-22) and the 2026-06-09 report, and contains results; the OSF page text itself is not in the repository; the registration DOI is "TBD - pending"<br>*State:* disputed<br>*Source:* `OSF_PREREGISTRATION.md:13`, `OSF_PREREGISTRATION.md:33`
- **Design**<br>*Claimed:* RCT, double-blind, simple RNG randomisation, N = 25–50, five groups<br>*Shown:* Blinding at scoring only; channel comes from a handwritten journal; no randomisation log; the CH17+CH19 group is absent from the data<br>*State:* partly<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:187`
- **CH17 precedent**<br>*Claimed:* CH17 "found in blue whale research"<br>*Shown:* Not sourced anywhere in the repository<br>*State:* not shown<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:204`
- **Failed sample**<br>*Claimed:* (not claimed)<br>*Shown:* <!-- claim:f-p2-density-results-failed-sample -->One sample (cycle 2, control, nutrient medium, replicate 1) failed or spilled and is excluded<!-- /claim:f-p2-density-results-failed-sample -->; the mapping has two blank rows for it; it is one sample, not a failed group<br>*State:* shown<br>*Source:* `reports/experiment_protocol_en.md:106`
- **Viability**<br>*Claimed:* Methylene blue protocol registered<br>*Shown:* The analysed batch used no stain (researcher-confirmed): density only, not live/dead<br>*State:* shown<br>*Source:* `reports/experiment_protocol_en.md:81`
- **Image set**<br>*Claimed:* <!--n:images_total-->990<!--/n--> files<br>*Shown:* <!--n:images_heic-->972<!--/n--> HEIC + <!--n:images_png-->18<!--/n--> PNG; only <!--n:images_dated-->198<!--/n--> carry a date (<!--n:date_first-->2026-04-19<!--/n--> and <!--n:date_last-->2026-04-22<!--/n-->), <!--n:images_undated-->792<!--/n--> are undated<br>*State:* shown<br>*Source:* `reports/2026-06-09_density-analysis/report_en.md:6`
- **Patent**<br>*Claimed:* KZ 2025/1095.1, substantive exam<br>*Shown:* An application number only; the applicant is not stated in this repository; not a granted patent<br>*State:* application<br>*Source:* `archive/README_2026-11-19_pre-showcase.md:469`
- **OSF**<br>*Claimed:* osf.io/vxkum registered 2026-04-04, accepted 2026-04-07<br>*Shown:* The README states it; the registration DOI is still pending and it is not archived<br>*State:* shown (README only)<br>*Source:* `OSF_PREREGISTRATION.md:13`

## Reading the table

- **Documented here** means a recomputation from the repository's own files reproduces the stated number. For the headline counts this was done (counts, per-cycle means, cycle-1 occupancy, mapping totals). It verifies the arithmetic and the join, not the imaging: there is no scale bar, the two CV methods share pixels and cyto2 undercounts by about 40% in dense fields.
- **Claimed, not proven**: the whole fermentation programme, the LME analysis, the "blue whale" precedent, the combined CH17+CH19 group, confirmation at five cycles, the OD600 doubling-time curve, the budding-index time course, viability staining and time-lapse. All are plans or proposed follow-ups.
- **Patents.** The earlier README names only an application number and the status "Substantive Exam". An application is an IP claim, not validation of the field effect and not a granted patent. This repository does not name the applicants of these filings; an application is not a granted patent (see [Ecosystem](ECOSYSTEM.md)).

## The preregistration question

The README says all hypotheses were registered on OSF before data collection (registered 2026-04-04). The file `OSF_PREREGISTRATION.md` in this repository was added on 2026-06-10, after the photographs (observed 2026-04-19 to 2026-04-22) and after the 2026-06-09 density report. It lists cell-count, occupancy and LLM scoring as primary outcomes and carries an observed result inside its "key preregistered elements" ("found: raises cell count ×1.6–1.8"), whereas the README of 2026-04-09 listed fermentation outcomes as primary. <!-- claim:s-saccharomyces-prereg-later-mirror -->So the in-repository file is a later authored mirror, not the frozen April registration text.<!-- /claim:s-saccharomyces-prereg-later-mirror --> The April OSF page itself is not in the repository, so <!-- claim:f-p2-density-results-prereg-timing-unsettled -->whether the channel hypotheses were on OSF before the data cannot be settled from here<!-- /claim:f-p2-density-results-prereg-timing-unsettled -->. See [Open questions](OPEN.md).

## How this page was checked

The numbers marked "recomputed" come from `tools/facts.py`, which joins `results/cv_analysis/white_counts.csv` and `occupancy_full.csv` to `data/photos/journal-mapping.csv` and <!-- claim:s-saccharomyces-facts-recomputed-each-build -->recomputes them on every build<!-- /claim:s-saccharomyces-facts-recomputed-each-build -->. The quoted sentences were located in the named files and lines. Nothing on this page comes from outside the repository.
