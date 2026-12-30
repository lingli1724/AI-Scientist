# AI Scientist technical report

The five-page excerpt from *Adversarial RSI for Trustworthy AI Scientists* contains Sections 3.1, *Motivation*, 3.2, *Overall Framework*, and 3.3, *Red–Blue Teaming for Skill Evolution*. The bibliography is local to the excerpt.

## Build

Run `make` in this directory with a TeX Live installation that includes pdfLaTeX, BibTeX, New TX, fix-cm, amsmath, amssymb, microtype, geometry, multicol, graphicx, caption, fancyhdr, natbib and hyperref. The result is `build/main.pdf`. The Makefile sets a project-local TEXMFHOME by default to avoid conflicting user package versions. On Overleaf, select `main.tex` and pdfLaTeX.

- `sections/motivation.tex` introduces adversarial recursive self-improvement at the level of the skill bank.
- `sections/overall-framework.tex` describes task search, skill revision and selection. It also contains the caption for Figure 3.1.
- `sections/iteration.tex` introduces the red and blue algorithms and describes how an editor abstracts a procedure from evidence.
- `sections/blue-selection.tex` defines candidate comparison, per-dimension source updates, early stopping, eligibility and fallback.
- `sections/selection-example.tex` explains the two measured cases and contains the caption for Figure 3.2.
- `algorithm-style.tex` defines the ruled pseudocode blocks and line numbering.
- `figures/skill-evolution.pdf` and `figures/skill-inheritance.pdf` are vector figures. Edit the corresponding TikZ source and run pdfLaTeX twice from the figures directory to regenerate either one. Keep the standalone caption disabled for Figure 3.1.
- `sections/red-blue.tex` supplies the Section 3 heading and column layout.
- `references.bib` contains the three papers cited in the text.
- `main.tex` supplies the standalone preamble, section numbering and the reference to Section 2.

When integrating the section into the full report, let the parent document number the section, bind `\BenchmarkSection` to the benchmark section label, and merge the BibTeX entries into the shared bibliography.

## Evidence note for reviewers

The numerical example comes from the project's air quality forecasting task, L1, rubric item D2.1. The evaluator recorded a diagnostic recomputation that excluded the entire test period from the station and pollutant percentile estimates. This changed 26 spike flags on earlier training observations, before the subsequent sensor checks. The count concerns intermediate preprocessing decisions. The audit did not quantify a change in forecasting accuracy.

The collaborator-supplied thresholds in the third paragraph are a hypothetical variation that illustrates why the red team should adapt. The corresponding blue-team revision illustrates a possible procedure. Neither is a reported experimental outcome.

Section 3.2 illustrates how the same constraint applies to mean imputation. The numbers form a synthetic unit test. Fitting on the two observed training values gives a mean of 3. Including a validation value of 6 or 12 changes the pooled mean to 4 or 6. This illustration does not identify an edit made in the measured run or establish transfer performance.

Figure 3.1 combines a schematic search path with the observed module sources from case A in the repository's `evidence/selection.csv`. In round 2 of the joint configuration, v2 supplied D1–D2 and v3 supplied D3–D5. The selected source scores sum to 146 + 66 + 210 + 113 + 366 = 901. The measured total for v4 on the same 24 variants is 114 + 70 + 185 + 104 + 364 = 837. The difference does not isolate the effect of interactions between modules.

Section 3.3 describes the multi-step inheritance path documented in the repository's `protocol.md`. Equation (4) presents an illustrative verification procedure. The fold-specific fitting rule exists in an initial bank. The proposed extension to supplied thresholds illustrates the editor's design goal and is not attributed to a measured candidate.

Figure 3.2 uses case B in `evidence/selection.csv`. Its four measured candidates are v5, v7, v9 and v11 in the enhanced-prompt run. The displayed intermediate sources are a reconstruction assuming the same 24 comparable variants and no additional freezes. The final sources are v9, v4, v11, v11 and v4. Their dimension scores sum to 861. The complete v12 evaluation yielded 912 risk points and 252 hits. Identifiers are local to each run. The v4 in case B is different from v4 in case A.

Run `python3 -B analysis/audit.py --check` from the full repository root to verify the two cases against the aggregate records. The standalone LaTeX build needs only the files in this directory.
