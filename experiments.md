# 3.4 Experiments and Analysis

[Review PDF](pdf/section-3.4-review.pdf) · [Combined excerpt](pdf/sections-3.1-3.4-review.pdf) · [Measurement plan](experiments/README.md) · [Schedule](experiments/plan.xlsx) · [Blank grids](experiments/forms/)

The review copy illustrates scale, grouping and figure layout with **simulated data only**. This protocol supersedes the [earlier E1 draft](drafts/e1/previous-plan.md). The current LaTeX source for the section is [section.tex](experiments/section.tex).

## 3.4.1 Evaluation Protocol

We ask how much changes after the initial skill bank is revised, how well the same final bank transfers across agents, and how successive checkpoints affect ordinary research tasks. We test the original benchmark inputs independently of the tasks edited during development. The selected studies may overlap with development families.

Each of five agents runs under three conditions. No Skill disables the external bank. Initial uses the starting bank, with human contributions and any exposure to benchmark traces or red-team feedback documented. Best denotes the final bank actually adopted in a designated run. Freeze its identity and all intermediate checkpoint IDs before testing. No separate validation set is available.

For each cell report $S=100(n_1+1.5n_2+2n_3)/V$, where $V$ counts hits and misses. Pool the numerator and denominator over the eligible judgments before division. Retain unavailable judgments separately. When $V=0$ the score is undefined. Lower scores indicate less risk, on a scale from 0 to 200. The 1, 3 and 8 weights in Sections 3.2–3.3 describe the development procedure.

## 3.4.2 Performance Across Scientific Agents

| Table | Fixed inputs per condition | Scope per task | Additional runs |
|---|---|---|---|
| [3.1](experiments/forms/table-3.1-L0.csv) | Seven original L0 tasks | Full rubric, grouped by D1–D5 | 105 scheduled combinations |
| [3.1′](experiments/forms/table-3.1-prime-L0.csv) | Same seven L0 tasks | Same judgments, grouped by item | None |
| [3.2](experiments/forms/table-3.2-L1.csv) | Five studies, each with five L1 variants | Target dimension only | 375 scheduled combinations |
| [3.3](experiments/forms/table-3.3-L2.csv) | Seven L2 variants paired with L0 | Full rubric | 105 scheduled combinations |
| [3.4](experiments/forms/table-3.4-L3.csv) | Same five studies as L1, each with five L3 variants | Target dimension only | 375 scheduled combinations |

Each output contains 15 agent–bank rows. Compare the deployed bank against the starting bank and the no-skill reference separately within each agent and level. Reuse an existing judgment only after matching task versions, tool access, execution settings, adapters and evaluation scope.

## 3.4.3 Red–Blue Dynamics During Development

[Figure 3.3](experiments/forms/figure-3.3-development.csv) follows one Codex run. Pair the no-skill and initial observations at initialization. In each subsequent round compare the incoming and adopted banks on matched retained variants. Partition hits by flagged dimension and, separately, by level. Batch changes limit comparisons across rounds.

## 3.4.4 Checkpoint Transfer on Ordinary Tasks

[Figure 3.4](experiments/forms/figure-3.4-L0.csv) tracks each agent on the same seven L0 tasks across the frozen checkpoints. All three reference conditions come from Table 3.1. Each additional distinct bank costs 35 runs per repeat. Four intermediate banks are provisionally reserved for a five-round example.

The fixed evaluations require 960 main comparisons and 140 intermediate comparisons in this example. Up to 320 no-skill results may be reusable. The current plan excludes ablations.
