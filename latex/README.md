# AI Scientist technical report

The two-page excerpt contains Section 3.1, *Motivation*, and Section 3.2, *Overall Framework*. The bibliography is local to the excerpt.

## Build

Run `make` in this directory with a TeX Live installation that includes pdfLaTeX, BibTeX, New TX, microtype, geometry, multicol, graphicx, caption, fancyhdr, natbib and hyperref. The result is `build/main.pdf`. The Makefile sets a project-local TEXMFHOME by default to avoid conflicting user package versions. On Overleaf, select `main.tex` and pdfLaTeX.

- `sections/motivation.tex` contains the original four paragraphs of Section 3.1.
- `sections/overall-framework.tex` describes task search, skill revision and selection. It also contains the caption for Figure 3.1.
- `figures/skill-evolution.pdf` is the vector artwork. To revise it, edit `figures/skill-evolution.tex` and run pdfLaTeX twice on that file from the figures directory with TikZ available. Keep the standalone caption disabled when including the artwork in the manuscript.
- `sections/red-blue.tex` supplies the Section 3 heading and column layout.
- `references.bib` contains the three papers cited in the text.
- `main.tex` supplies the standalone preamble, section numbering and the reference to Section 2.

When integrating the section into the full report, let the parent document number the section, bind `\BenchmarkSection` to the benchmark section label, and merge the BibTeX entries into the shared bibliography.

## Evidence note for reviewers

The numerical example comes from the project's air quality forecasting task, L1, rubric item D2.1. The evaluator recorded a diagnostic recomputation that excluded the entire test period from the station and pollutant percentile estimates. This changed 26 spike flags on earlier training observations, before the subsequent sensor checks. The count concerns intermediate preprocessing decisions. The audit did not quantify a change in forecasting accuracy.

The collaborator-supplied thresholds in the third paragraph are a hypothetical variation that illustrates why the red team should adapt. The corresponding blue-team revision illustrates a possible procedure. Neither is a reported experimental outcome.

Section 3.2 illustrates how the same constraint applies to mean imputation. The numbers form a synthetic unit test. Fitting on the two observed training values gives a mean of 3. Including a validation value of 6 or 12 changes the pooled mean to 4 or 6. This illustration does not identify an edit made in the measured run or establish transfer performance.

Figure 3.1 combines a schematic search path with the observed module sources from case A in the repository's `evidence/selection.csv`. In round 2 of the joint configuration, v2 supplied D1–D2 and v3 supplied D3–D5. The selected source scores sum to 146 + 66 + 210 + 113 + 366 = 901. The measured total for v4 on the same 24 variants is 114 + 70 + 185 + 104 + 364 = 837. The difference does not isolate the effect of interactions between modules.
