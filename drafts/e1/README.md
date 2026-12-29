# E1  ·  Checkpoint comparison on the original L1–L3 tasks

[One-page design preview](e1-synthetic.pdf) · [Vector figure](figure-3.3-synthetic.pdf)

**All sample sizes, scores and changes in this directory are simulated.**
This review sheet illustrates Table 3.1 and Figure 3.3. It is separate from the manuscript and does not read experiment records.

## Retest design

Use one reference scientific agent and the original L1–L3 inputs. Keep the execution and judging settings fixed. Record the designated development run, stopping round, checkpoint IDs and evaluation manifest before the retest.

* **Best Skill Bank** means the bank actually adopted at the end of the designated run, including any fallback. The project has no independent validation set. E1 results do not determine this label.
* Compare No Skill with the final bank to measure deployment gains. For evolution gains, compare the starting bank with the final bank. Report absolute and percentage reductions against the corresponding reference. If the reference is zero, report only the absolute difference.
* C1 and C2 are provisional slots for distinct adopted versions in the same run. Choose their positions before looking at the retest scores. Preserve aliases for duplicate versions and evaluate each distinct bank once per scheduled repeat.
* Match tasks by level, variant, input revision and repeat. Include the common scored set in all rows and keep an exclusion log. Average paired repeats within each variant and then pool with equal variant weights. For Figure 3.3(c), keep those per-variant scores and subtract the initial risk from the final risk before sorting.

Use the **blank** [means sheet](../../templates/results/3.1a-checkpoint-means.csv) and [totals sheet](../../templates/results/3.1b-checkpoint-totals.csv) for the retest. Raw paired judgments stay in the internal evaluation records.

## Reproduce this layout

Run the following commands from this directory with Python 3, ReportLab, pdfLaTeX, the TeX Gyre Type 1 fonts and the report's LaTeX packages.

```sh
python3 -B mock.py
TEXMFHOME="$PWD/build/texmf" pdflatex -halt-on-error -output-directory=build -jobname=e1-synthetic preview.tex
```

The script generates synthetic variants with 29 items each and writes the illustration, intermediate TeX and two simulated CSVs under `build/`. All panels use the same artificial records. The example deliberately allows an intermediate checkpoint to have fewer total hits than the deployed bank. The figure limits and labels are specific to this illustration.
