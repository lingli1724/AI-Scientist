# AI Scientist technical report

The standalone build contains the opening of Section 3 and the first draft of Section 3.1, *Motivation*. The bibliography is local to this excerpt.

## Build

Run `make` in this directory with a TeX Live installation that includes pdfLaTeX, BibTeX, New TX, microtype, geometry, multicol, fancyhdr, natbib and hyperref. The result is `build/main.pdf`. The Makefile sets a project-local TEXMFHOME by default to avoid conflicting user package versions. On Overleaf, select `main.tex` and pdfLaTeX.

- `sections/motivation.tex` contains the four paragraphs of the manuscript.
- `sections/red-blue.tex` supplies the Section 3 heading and column layout.
- `references.bib` contains the three papers cited in the text.
- `main.tex` supplies the standalone preamble, section numbering and the reference to Section 2.

When integrating the section into the full report, let the parent document number the section, bind `\BenchmarkSection` to the benchmark section label, and merge the BibTeX entries into the shared bibliography.

## Evidence note for reviewers

The numerical example comes from the project's air quality forecasting task, L1, rubric item D2.1. The evaluator recorded a diagnostic recomputation that excluded the entire test period from the station and pollutant percentile estimates. This changed 26 spike flags on earlier training observations, before the subsequent sensor checks. The count concerns intermediate preprocessing decisions. The audit did not quantify a change in forecasting accuracy.

The collaborator-supplied thresholds in the third paragraph are a hypothetical variation that illustrates why the red team should adapt. The corresponding blue-team revision illustrates a possible procedure. Neither is a reported experimental outcome.
