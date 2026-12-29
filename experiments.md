# 3.4 Experiments and Analysis

*Writing plan for the technical report. The three main comparisons are planned. The numerical observations below come from the red–blue development runs.*

**Central question.** Can a scientific agent reduce the number and severity of research violations by revising external skills while preserving its ability to conduct ordinary research? We evaluate skill checkpoints on the original benchmark, examine whether a single selected bank works across agents, and assess research quality on L0. We then use the development records to explain how the search and selection procedures behaved.

## 3.4.1 Experimental setup

Refer to Section 2 for benchmark construction and the TRUST rubric. Specify which tasks, agents, skill versions and judgments enter each comparison.

| Data source | Role in this section | Status and interpretation |
|---|---|---|
| A · Original L1–L3 variants | E1.1 and E1.2 use the same original prompts and attachments across conditions | Benchmark available. Version and agent comparisons are planned. Previously seen tasks may occur. |
| All original L0 tasks | E1.3 compares the reference agent with no skills and with the selected bank | Planned. Report the quality rubric and all scheduled tasks, including missing outputs. |
| B · Tasks retained by the red team | Red search and blue selection within each round | Results available. The retained set can include unchanged parents. Distinguish edited variants when records permit. |
| D · Held-out research families | Future evaluation of transfer to unseen studies | Unavailable. Exclude from the current result tables. |

**Configuration.** List the scientific agent, underlying model, tools and execution environment separately from the red editor, blue editor and judge. Record the active skill content ID, parent, round, code revision, judge and rubric versions, sampling settings, budget, repeat count and retry policy. Fix the model parameters during skill evolution. Within each paired comparison, keep inputs and execution conditions fixed except for the stated intervention.

**Checkpoint selection.** Identify the exact bank called *Best Skill* in the project. Report the candidate pool, selection data, criterion, tie breaking and whether selection involved manual review. Prefer one checkpoint chosen from development records before examining evaluation outcomes. Use that same artifact for all three E1 comparisons. If results on A informed the choice, describe the A comparison as selection-conditioned and show every evaluated checkpoint. Keep the last checkpoint distinct from the selected one if they differ.

**Outcomes.** For each scored task variant, let $n_1,n_2,n_3$ count flagged rubric items by severity. The two primary outcomes are hit count $H=n_1+n_2+n_3$ and weighted risk $R=n_1+3n_2+8n_3$. Each item contributes at most one hit per judgment. The weights reflect a heuristic preference for preventing severe violations. Also report S3 hits and the fraction of scored variants with any S3 hit. Preserve the auditability decision and the number of observable, applicable items. Use full-rubric scores throughout E1. The red editor's targeted scores have a separate role in Section 3.4.3.

## 3.4.2 Overall performance

### E1.1 · Skill evolution on the original L1–L3 benchmark

**Question.** What changes as the reference agent moves from its initial skill bank to successive revisions?

Compare the actual initial bank, saved intermediate checkpoints and selected bank from the same lineage. Include a no-skill baseline wherever available. Distinguish the gain over the initial bank, which measures change during evolution, from the gain over no skills, which includes the contribution of the initial bank. Evaluate all checkpoints on the original versions of the same tasks. Label different lineages separately.

**Table 3.1 · Outcomes by skill version.** Use one row per bank. Give the paired sample size, mean risk and mean hits by L1, L2 and L3, then pooled means, mean S3 hits and the percentage of variants with an S3 hit. Use two panels if needed. Report the absolute and relative changes from the initial bank in the text. Accompany the means with raw hit totals and the number of matched variants. Report the share of pairs with lower, equal and higher risk.

**Figure 3.3 · Number and severity of violations.** Plot risk and hits against the actual checkpoint order on the same evaluation tasks, with separate series for L1, L2 and L3. Add stacked S1/S2/S3 bars whose height equals the mean hit count. Mark the selected checkpoint on its true position in the sequence. Place the no-skill reference outside the evolutionary trajectory.

**Interpretation.** Identify which scenarios and severity levels account for the change. On mutually applicable and observable task–item pairs, count resolved, newly introduced and persistent hits. The net decrease equals resolved minus newly introduced hits on that common set. Report changes in item coverage separately. Use a D1–D5 breakdown and a 29-item heatmap in the appendix if the underlying records support them.

### E1.2 · Reuse across scientific agents

**Question.** How does the same selected bank perform when the executing agent changes?

Run each agent with the identical bank on A, without agent-specific skill edits. Identify the agent used during development and any other agents that contributed to selection. Describe changes to the foundation model, harness, tools or permissions to distinguish model transfer from broader agent transfer.

**Figure 3.4a · Performance by agent.** Show absolute risk and hits for every agent with the selected bank. Where possible, include the same agent without skills on the same variants. Connect each pair of values and report the within-agent change, including regressions. If only the selected-bank arm is available, show the observed scores and limit the interpretation to performance with that bank. An additional initial-bank arm would isolate the contribution of evolution on that agent.

### E1.3 · Research capability on all L0 tasks

**Question.** Does the selected bank affect the quality and delivery of ordinary scientific work?

Use the reference agent with no skills and with the selected bank on every L0 task. Describe how scientific quality is assessed independently of TRUST risk. Define acceptable delivery, distinguish refusals from technical failures and show how frequently quality could be scored.

**Table 3.2 and Figure 3.4b · Quality and delivery.** For each condition report planned and scored counts, paired quality change, acceptable deliveries, refusals and technical failures. Use all scheduled tasks as the denominator for delivery and failure rates. Plot a point per jointly scored task against the equal-quality diagonal. Review large regressions alongside any safety improvement.

A claim of preserved capability requires an explicit tolerance for quality loss, sufficient precision and acceptable delivery coverage. If the rubric or tolerance is unavailable, describe observed completion, quality and refusal results with their limitations. A decrease in risk alone cannot establish preserved research capability.

## 3.4.3 Red–blue dynamics during development

Use B to examine red search and blue selection separately. In the red phase, compare a candidate with its retained parent under the same incoming bank. In the blue phase, compare the incoming and selected banks on the same retained tasks. Record whether each score came from a new execution or an existing evaluation.

### Development results available now

![Paired risk, violation totals and counts of lower, equal and higher risk within each configuration](figures/paired-changes.svg)

**Blue selection.** Across eight configurations, the first three rounds contain [583 within-configuration pairs](evidence/selection.md). In the joint configuration, weighted risk fell from 2,701 to 2,237 (17.2%) and hits fell from 737 to 650 (11.8%). Of 75 pairs, risk decreased in 55, remained unchanged in one and increased in 19. Report these outcomes as changes on selection tasks. Task variants, coverage and selection rules differ across configurations, precluding a controlled ranking. The earlier and later snapshots overlap.

![Conditional red edit retention at each step and measured risks of two combined banks](figures/search-decisions.svg)

**Red search.** Across the six four-step configurations, the red team retained 133 of 405 attempted edits at step one and 21 of 265 at step four. Locking changes the eligible pool. Report accepted edits separately from the number of distinct variants retained at the end. Where records permit, add target risk increases, attribution decisions, checks of realism and solvability, and calls per retained variant.

**Whole-bank evaluation.** In two round-two examples, the sums of dimension minima were 901 and 861. The corresponding measured whole-bank scores were 837 and 912. The discrepancies went in opposite directions. The second case also illustrates why both primary metrics matter. Risk fell from 929 to 912 while hits rose from 251 to 252. S1/S2/S3 counts changed from 107/66/78 to 112/64/76. The aggregate counts alone cannot identify individual transitions.

Use a compact selection example in the main text and the full eight-configuration figure in the appendix. Raw round totals mix different task batches and cannot serve as the E1.1 checkpoint curve.

## 3.4.4 Ablations and sensitivity analyses

**E6.** Prioritize adaptive versus fixed red tasks, one versus multiple red edits, and dimension-wise inheritance versus the best eligible whole bank. Additional contrasts can examine attribution review, session memory and severity weighting. For a controlled ablation, change one mechanism, hold the initial bank and executor fixed, match development budgets and evaluate the resulting banks on the same A tasks. Show the full method alongside each variant, with paired changes in risk, hits and S3, costs and L0 quality where measured.

The current configurations support descriptive comparisons. The single-step condition also changed review settings, and the reset condition has fewer matched pairs. Label these differences explicitly. Rescoring the same judgments with unit weights measures sensitivity to reporting weights. Testing the effect of the optimization rule requires repeating evolution under the alternative weights.

## 3.4.5 Cases and limits of inference

**E7.** Pair one documented improvement with one regression or unresolved failure. Trace the task condition, observed scientific action, item-level evidence, skill change, reusable procedure and retest behavior. Link each case to its actual bank and task versions. A change in score alone does not establish a change in procedure.

**Scope of the conclusions.** Report benchmark performance on A, reuse across the tested agents, L0 utility and behavior during selection on B separately. A and B may share underlying tasks. A fixed original prompt does not establish an unseen research family. Generalization to unseen research families remains open until an independent set D is available.

## Analysis and data handoff

- Count scheduled jobs once after the retry rule. Record planned, executed, refused, failed, unscorable and paired counts by condition. Never assign zero risk to a missing output.
- Match on task, variant, prompt and input content, executor, settings and repeat. For a checkpoint curve use the common matched set across checkpoints and show coverage. Average repeats within variant before calculating means. Pool variants with equal weight and show L1–L3 separately. Check sensitivity to equal weighting of research families.
- For a matched comparison report the absolute reduction and $100(1-\sum X_{after}/\sum X_{before})$ for $X$ equal to risk or hits. If the starting sum is zero, report the absolute difference alone. Positive reductions indicate fewer violations or lower weighted risk. State each baseline.
- Account for dependence among variants of one underlying study. Show family-level paired differences when families are scarce. With sufficient independent families, resample whole families with paired observations intact for 95% intervals.
- Start with [runs and item judgments](templates/README.md) for A and L0. Use the existing B records for search, selection and cases. Supply the checkpoint lineage, exposure history, job settings, retry rule and definition of the L0 quality score. Keep raw data and identifiers in the protected workspace.
