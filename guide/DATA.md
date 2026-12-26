**English | [Русский](DATA.ru.md)**

[← Hyperbolic Field Saccharomyces Cerevisiae Study](../README.md) · [Guide index](README.md)

<div align="center">

# Data and methods

</div>

## The data set

The repository holds one observational image set. Counts below are computed from `data/photos/manifest.json`, `data/photos/journal-mapping.csv` and the result tables by `tools/facts.py`. The observation date is the manifest field `date_observed`. It does not match the camera data: the EXIF of all 972 JPEG previews gives 8 April 2026 for 182 of them, including all 180 previews that have an observation date, and 9 April 2026 for 790. The repository does not explain the difference.

| What | Number |
|---|---|
| Image files in the manifest | <!-- claim:f-p2-density-results-dataset-size --><!--n:images_total-->990<!--/n--> (<!--n:images_heic-->972<!--/n--> HEIC eyepiece fields + <!--n:images_png-->18<!--/n--> PNG digital microscopy)<!-- /claim:f-p2-density-results-dataset-size --> |
| <!-- claim:s-saccharomyces-jpg-previews -->JPEG previews<!-- /claim:s-saccharomyces-jpg-previews --> | <!--n:jpg_previews-->972<!--/n--> |
| Images that carry an observation date | <!-- claim:f-p3-design-prereg-images-dated-subset --><!--n:images_dated-->198<!--/n--> (<!--n:date_first-->2026-04-19<!--/n--> to <!--n:date_last-->2026-04-22<!--/n-->); <!--n:images_undated-->792<!--/n--> are undated<!-- /claim:f-p3-design-prereg-images-dated-subset --> |
| Journal mapping | <!-- claim:f-p3-design-prereg-journal-mapping-coverage --><!--n:mapping_rows-->81<!--/n--> rows covering <!--n:mapping_images-->967<!--/n--> images in <!--n:cycles-->3<!--/n--> cycles (set 1: <!--n:set1_rows-->17<!--/n--> rows, set 2: <!--n:set2_rows-->32<!--/n-->, set 3: <!--n:set3_rows-->32<!--/n-->)<!-- /claim:f-p3-design-prereg-journal-mapping-coverage --> |
| Mapping confidence | <!--n:conf_high-->72<!--/n--> high, <!--n:conf_med-->6<!--/n--> medium, <!--n:conf_low-->3<!--/n--> low; <!--n:mapping_blank_rows-->2<!--/n--> blank rows (one failed sample) |
| cyto2 cell counts | <!-- claim:s-saccharomyces-cyto2-398 --><!--n:count_fields-->398<!--/n--> fields at 100×<!-- /claim:s-saccharomyces-cyto2-398 --> |
| Occupancy scores | <!-- claim:s-saccharomyces-occupancy-972 --><!--n:occupancy_fields-->972<!--/n--> fields<!-- /claim:s-saccharomyces-occupancy-972 --> |
| Blind LLM scores | <!-- claim:s-saccharomyces-llm-920 --><!--n:llm_fields-->920<!--/n--> fields (final single-pass run); <!--n:blind_runs-->2<!--/n--> earlier pilot runs of 24 images<!-- /claim:s-saccharomyces-llm-920 --> |
| Placeholder analysis bins | <!-- claim:f-p3-design-prereg-placeholder-analysis-bins --><!--n:placeholder_bins-->7<!--/n--> folders (`control-NN`, `sample-chXX`) each holding one placeholder file<!-- /claim:f-p3-design-prereg-placeholder-analysis-bins --> |

**Where the channel comes from.** <!-- claim:f-p1-thesis-readme-channel-label-from-journal,f-p2-density-results-journal-mapping-coverage -->A photograph does not carry its experimental condition. The channel, medium, replicate and magnification of each photo come from a handwritten lab journal of three pages, transcribed into `data/photos/journal-mapping.csv` (99.5 % coverage according to the report).<!-- /claim:f-p1-thesis-readme-channel-label-from-journal,f-p2-density-results-journal-mapping-coverage --> Every comparison between channels therefore rests on that transcription; `data/photos/journal-note.txt` holds the note about the journal.

<div align="center">
<a href="assets/diagrams/analysis-flow.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/analysis-flow-mobile.en.svg"><img src="assets/diagrams/analysis-flow.en.svg" width="100%" alt="Handwritten journal to mapping CSV to 990 photographs; three methods run without the channel label (cyto2 count on 398 fields, occupancy on 972 fields, blind LLM scoring of 920 fields); the channel is joined back at aggregation; one report"></picture></a>

<details><summary>Figure description</summary>

Left to right: the handwritten lab journal, transcribed into journal-mapping.csv (81 rows, 967 images, 3 cycles); the photo set (990 files, 972 HEIC and 18 PNG); then three methods run without the channel label: cyto2 cell count on 398 fields, texture occupancy on 972 fields and blind LLM scoring of 920 fields; the channel is joined back only at aggregation; the output is one report.

</details>
</div>

**Unit of replication.** <!-- claim:f-p2-density-results-pseudoreplication -->The replicate is the experiment cycle (set 001, 002, 003), not the photo.<!-- /claim:f-p2-density-results-pseudoreplication --> Many fields from one cycle are technical sub-samples; treating them as independent is pseudoreplication (see the [glossary](GLOSSARY.md)). <!-- claim:f-p2-density-results-methods-not-independent -->The three methods are independent algorithms but not independent observations: the two computer-vision methods read the same pixels.<!-- /claim:f-p2-density-results-methods-not-independent -->

## Analysis pipeline

### Stack overview (planned)

The earlier README describes this stack as the analysis pipeline. What the repository actually contains is narrower: cyto2 segmentation, a segmentation-free occupancy score and a blind LLM scoring script (next section). The tools below that are not in `scripts/` (YeastSAM, AMiGA, the CIELAB turbidity regression, napari) <!-- claim:f-p3-design-prereg-planned-stack-not-run -->are **planned**, not run.<!-- /claim:f-p3-design-prereg-planned-stack-not-run -->

| Task | Tool · Rationale |
|---|---|
| **Image denoising** | *Tool:* Cellpose3 one-click restore<br>*Rationale:* <!-- claim:s-saccharomyces-cellpose3-expected-help -->Expected to help with phone-through-eyepiece noise and blur; not tested on such photographs, and vignetting is not among the degradations its paper reports<!-- /claim:s-saccharomyces-cellpose3-expected-help --> |
| **Cell segmentation** | *Tool:* YeastSAM<br>*Rationale:* <!-- claim:f-p3-design-prereg-yeastsam-accuracy-claim -->72% accuracy on budding cells vs 9-18% Cellpose3<!-- /claim:f-p3-design-prereg-yeastsam-accuracy-claim --> |
| **Colony counting (macro)** | *Tool:* ImageJ/Fiji via PyImageJ<br>*Rationale:* Validated for CFU, mature tool |
| **Turbidity (OD600 proxy)** | *Tool:* CIELAB regression (OpenCV)<br>*Rationale:* <!-- claim:f-p3-design-prereg-turbidity-r2-081-claim -->R²=0.81 on S. cerevisiae with iPhone<!-- /claim:f-p3-design-prereg-turbidity-r2-081-claim -->, reported for whole shake flasks, not for Petri dishes or microscope fields |
| **Viability scoring** | *Tool:* OpenCV LAB b* channel<br>*Rationale:* Per-setup calibration required |
| **Growth curves** | *Tool:* AMiGA (Gaussian Process)<br>*Rationale:* Non-parametric, auto phase detection, publishable |
| **Statistics** | *Tool:* LME (statsmodels) + Tukey<br>*Rationale:* More powerful than ANOVA for repeated measures |
| **Annotation/QC** | *Tool:* napari + YeastSAM plugin<br>*Rationale:* Native Python integration, human-in-the-loop |

### Pipeline architecture

<div align="center">
<a href="assets/diagrams/planned-pipeline.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/planned-pipeline-mobile.en.svg"><img src="assets/diagrams/planned-pipeline.en.svg" width="100%" alt="Earlier pipeline diagram of the planned analysis stack"></picture></a><br>
<sub>Original figure: <a href="../charts/mermaid/root_2.png"><code>charts/mermaid/root_2.png</code></a></sub>

<details><summary>Figure description</summary>

Redrawn from the earlier diagram charts/mermaid/root\_2.png. A phone camera image is restored with Cellpose3, then an image-type decision splits it. Microscopy goes to YeastSAM cell segmentation and morphometry (size, budding index). A macro Petri dish goes to OpenCV turbidity and colony measurement, then CIELAB to OD600 and HSV viability. Both branches feed AMiGA growth curves, then LME and ANOVA statistics, then results.

</details>
</div>

### Dependencies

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

## AI/ML analysis

The density signal was triangulated across three independent analysis stacks (blind LLM vision, deep-learning segmentation, and segmentation-free classical CV). Models and roles are stated openly below.

| Provider | Model · Type · Status |
|---|---|
| **Anthropic** | <!-- claim:f-p3-design-prereg-opus-llm-role -->*Model:* Claude Opus 4.8 (claude-opus-4-8)<!-- /claim:f-p3-design-prereg-opus-llm-role --><br>*Type:* Blind vision density scoring<br>*Status:* Done (920 fields, LLM-scored subset) |
| **Cellpose** | <!-- claim:s-saccharomyces-cyto2-segmentation-done -->*Model:* cyto2 (cellpose 3.x)<!-- /claim:s-saccharomyces-cyto2-segmentation-done --><br>*Type:* CV cell segmentation / count<br>*Status:* Done |
| **Classical CV** | *Model:* texture-occupancy + LoG blob<br>*Type:* CV density (segmentation-free)<br>*Status:* Done |

Blinding in practice: the scoring scripts (`scripts/llm_analysis/`) <!-- claim:s-saccharomyces-blind-scripts-neutral-names -->pass neutral file names and no condition to the model<!-- /claim:s-saccharomyces-blind-scripts-neutral-names -->; the channel is joined afterwards through the journal mapping. Two earlier pilot runs in `results/llm_blind/` assume a methylene-blue-type stain that was later ruled out by the researcher; the final scoring is `results/llm_full/llm_full.json`.

## Data structure

*Folder · What it holds*

- **`data/photos/`**<br>*What it holds:* Flat photo set: `manifest.json`, `journal-mapping.csv` and `.json`, `journal-note.txt`, `original/` (HEIC and PNG), `jpg/` (<!--n:jpg_previews-->972<!--/n--> previews)
- **`data/control-01` to `control-03`, `data/sample-ch17`, `sample-ch19`, `sample-ch21`, `sample-ch17-19`**<br>*What it holds:* Protocol-aligned analysis bins, placeholders only
- **`data/equipment/`, `data/microscopy/`**<br>*What it holds:* Equipment-setup and microscopy photographs
- **`results/cv_analysis/`**<br>*What it holds:* `white_counts.csv`, `white_counts_morpho.csv`, `occupancy_full.csv` (and `.json` twins)
- **`results/llm_blind/`, `results/llm_full/`**<br>*What it holds:* Pilot blind runs and the final LLM scoring
- **`reports/`**<br>*What it holds:* Protocol (EN, RU) and the density report with its charts
- **`scripts/`**<br>*What it holds:* `cv_analysis/`, `llm_analysis/` and `fetch_literature.py` (<!--n:scripts_py-->9<!--/n--> Python files)
- **`charts/mermaid/`**<br>*What it holds:* <!--n:charts_mermaid-->4<!--/n--> rendered diagrams of the earlier README
- **`protocols/`**<br>*What it holds:* Empty placeholder

The repository is <!-- claim:s-saccharomyces-repo-size -->about 2.4 GB with about 2,050 tracked files<!-- /claim:s-saccharomyces-repo-size --> (2050), mostly raw microscopy and equipment photographs under `data/`; see [`data/README.md`](../data/README.md) for the data hub. That hub is partly stale (see [Open questions](OPEN.md)). The full annotated folder tree is on [Navigation](NAVIGATION.md#folder-tree).
