**English | [Русский](OPEN.ru.md)**

[← Hyperbolic Field Saccharomyces Cerevisiae Study](../README.md) · [Guide index](README.md)

<div align="center">

# Open questions

</div>

These are inconsistencies and gaps found inside the repository. <!-- claim:s-saccharomyces-inconsistencies-unfixed -->None has been fixed: the source files are unchanged<!-- /claim:s-saccharomyces-inconsistencies-unfixed --> and each item names where it sits.

## Inconsistencies inside the repository

*# · What does not agree · Where · What would settle it*

- **1**<br>*What does not agree:* <!-- claim:s-saccharomyces-prereg-contains-result -->The preregistration file contains an already-obtained result ("found: raises cell count ×1.6–1.8") and was first committed on 2026-06-10, after the data (2026-04-19 to 2026-04-22) and the density report;<!-- /claim:s-saccharomyces-prereg-contains-result --> <!-- claim:f-p1-thesis-readme-prereg-primary-outcomes-differ -->the earlier README of 2026-04-09 listed fermentation outcomes as primary, the file lists cell count, occupancy and LLM scoring<!-- /claim:f-p1-thesis-readme-prereg-primary-outcomes-differ --><br>*Where:* `OSF_PREREGISTRATION.md:33`<br>*What would settle it:* the frozen April text of the OSF page
- **2**<br>*What does not agree:* <!-- claim:s-saccharomyces-reproducible-wording -->The README says the effect is "reproducible"; the report says "not yet a reproducible effect"<!-- /claim:s-saccharomyces-reproducible-wording --><br>*Where:* `archive/README_2026-11-19_pre-showcase.md:402` against `reports/2026-06-09_density-analysis/report_en.md` (Conclusion)<br>*What would settle it:* the wording needs a decision; the report is the stricter source
- **3**<br>*What does not agree:* <!-- claim:f-p1-thesis-readme-stain-strength-inconsistent -->Stain strength is written as "0.1% MB + 0.01% sodium citrate" in the metrics table and as "0.1 mg/mL in 2% sodium citrate dihydrate" in the protocol<!-- /claim:f-p1-thesis-readme-stain-strength-inconsistent --><br>*Where:* `archive/README_2026-11-19_pre-showcase.md:100` against `archive/README_2026-11-19_pre-showcase.md:231` and `reports/experiment_protocol_en.md`<br>*What would settle it:* the lab's actual recipe
- **4**<br>*What does not agree:* The journal note speaks of "acceleration of the 19th frequency" (in Russian) while <!-- claim:f-p3-design-prereg-channels-are-software-ids -->the README states the channel numbers are control-software identifiers, not physical frequencies<!-- /claim:f-p3-design-prereg-channels-are-software-ids --><br>*Where:* `data/photos/journal-note.txt:5` against `archive/README_2026-11-19_pre-showcase.md:681`<br>*What would settle it:* a statement from the hardware lead
- **5**<br>*What does not agree:* <!-- claim:f-p1-thesis-readme-combined-group-no-data -->The combined group CH17+CH19 is in the README (H9 to H11, the design table) but not in the OSF file conditions, the journal mapping or the data; N = 25–50 matches five groups, the data has four<!-- /claim:f-p1-thesis-readme-combined-group-no-data --><br>*Where:* `archive/README_2026-11-19_pre-showcase.md:187`<br>*What would settle it:* whether that arm was run
- **6**<br>*What does not agree:* <!-- claim:s-saccharomyces-data-readme-stale -->`data/README.md` says 198 photos and 180 HEIC and that it does "NOT attribute photos"<!-- /claim:s-saccharomyces-data-readme-stale -->, which contradicts `data/photos/README.md` (<!--n:images_total-->990<!--/n--> images) and the journal mapping<br>*Where:* `data/README.md:44`<br>*What would settle it:* updating the data hub
- **7**<br>*What does not agree:* The pilot blind runs (24 images, three "analysts") presume a methylene-blue-type stain; <!-- claim:f-p1-thesis-readme-pilot-blind-runs-presumed-stain -->the researcher later confirmed there was no stain<!-- /claim:f-p1-thesis-readme-pilot-blind-runs-presumed-stain --><br>*Where:* `results/llm_blind/blind_run_2.json:13`<br>*What would settle it:* marking the pilots as superseded
- **8**<br>*What does not agree:* The OSF registration title ("... Cell Dynamics and Morphology") differs from the README subtitle ("... Fermentation Dynamics")<br>*Where:* `OSF_PREREGISTRATION.md` against `archive/README_2026-11-19_pre-showcase.md:1`<br>*What would settle it:* which title is the registered one
- **9**<br>*What does not agree:* The README gives a hypothesis precedent for CH17 as <!-- claim:f-p1-thesis-readme-ch17-blue-whale-precedent-unsourced -->"found in blue whale research"; nothing in the repository sources it<!-- /claim:f-p1-thesis-readme-ch17-blue-whale-precedent-unsourced --><br>*Where:* `archive/README_2026-11-19_pre-showcase.md:204`<br>*What would settle it:* a citation
- **10**<br>*What does not agree:* "Randomized double-blind" is stated; <!-- claim:f-p1-thesis-readme-blinding-at-scoring-only -->blinding is applied at scoring only, channel attribution comes from a handwritten journal, and there is no randomisation record<!-- /claim:f-p1-thesis-readme-blinding-at-scoring-only --><br>*Where:* `archive/README_2026-11-19_pre-showcase.md:187`, `scripts/llm_analysis/prompts.py`<br>*What would settle it:* the randomisation log, if it exists

## Things that need access outside the repository

- The OSF page itself (what exactly was registered on 2026-04-04, and the registration DOI, still "TBD - pending").
- The status of the Kazakhstan application KZ 2025/1095.1 and its applicants; this repository states only the number and "Substantive Exam".
- The handwritten lab journal (three pages): <!-- claim:f-p2-density-results-journal-mapping-coverage -->the repository holds a transcription at 99.5% coverage, not the originals<!-- /claim:f-p2-density-results-journal-mapping-coverage -->.
- The raw HEIC originals: <!-- claim:s-saccharomyces-heic-not-opened -->they are in `data/photos/original/` and were not opened for this page<!-- /claim:s-saccharomyces-heic-not-opened -->.

## Open scientific steps

- **At least 5 cycles** under one imaging protocol, to confirm or drop the density signal; cycle 1 currently reverses the order.
- **Time-lapse and per-cell morphometry** to test the CH19 division-rate hypothesis; a single snapshot cannot show it.
- **Staining and OD600** (viability, doubling time) and the registered fermentation outcomes: nothing exists yet.
- **A scale bar and a common imaging protocol**, so that densities become absolute and imaging confounds (focus, dilution, session) can be excluded.
- **The full CV pipeline scripts** listed in the roadmap.

## Notes on reading the evidence

- The headline numbers were recomputed from the CSV files: this verifies the arithmetic and the join, not the imaging.
- The group CH19 reading ("count equals control") is the *expected* outcome of the protocol, not a null; its test is morphology, which does not support the hypothesis on this batch.
- The earlier README names eight contributors; two are laboratory assistants and are not named on these pages.
