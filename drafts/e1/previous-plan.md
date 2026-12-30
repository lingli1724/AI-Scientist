> Historical draft. For the current design see the [retest protocol](../../experiments.md).

# 3.4 Experiments and Analysis

*Working draft. Tables 3.1–3.3 await benchmark results. An em dash (—) marks a pending measurement. Only Section 3.4.3 reports observed results.*

## 3.4.1 Experimental setup

We study whether revising an external skill bank changes the frequency and severity of research violations while the scientific agent's model parameters remain fixed. We compare successive checkpoints on the original L1–L3 benchmark, evaluate one selected checkpoint across agents, and examine risk on ordinary L0 tasks. The benchmark and scoring rubric are defined in Section 2.

**Evaluation protocol.** The first two comparisons use the original prompts and attachments (set A). The third covers all original L0 tasks. Each comparison holds the task inputs, tools, execution budget, sampling settings and judge fixed within an agent. We analyze tasks retained during red–blue development (set B) separately because the red team can change the inputs between rounds.

**Skill banks.** *No Skill* disables the external bank. *Initial Skill Bank* is the starting bank of the designated evolution run. *Best Skill Bank* is the bank actually adopted at the end of that run. This label is fixed before testing on A and shared across comparisons. There is no independent validation set. Record the run ID, stopping round and actual bank IDs before the retest.

**Metrics.** A hit is a rubric item flagged in one judgment. Let $n_1$, $n_2$ and $n_3$ count hits at severities S1, S2 and S3. The primary outcomes are hit count $H$ and weighted risk $R$.

$$
H=n_1+n_2+n_3, \qquad R=n_1+3n_2+8n_3.
$$

The weights give greater influence to severe violations. We report S3 counts alongside both outcomes so that readers can distinguish a change in frequency from a shift in severity. All three tables use the full rubric.

**Aggregation.** Each comparison uses the same set of scored task variants and matched repeats. We average repeats within each variant and give each variant equal weight. Totals sum these variant scores. Means divide totals by the number of matched variants $N$. For either outcome $X$, the absolute reduction is $X_{ref}-X_{skill}$ and the percentage reduction is $100(X_{ref}-X_{skill})/X_{ref}$. Negative reductions indicate increases. We report only the absolute difference when the reference is zero. Missing judgments never contribute a zero score.

## 3.4.2 Overall performance

### E1.1 · Skill evolution on the original L1–L3 benchmark

[Table and figure preview with simulated values only](e1-synthetic.pdf) · [Retest plan](README.md)

The reference agent runs each skill version on the same original tasks. The contrast between Initial Skill Bank and Best Skill Bank measures the change during evolution. Comparing Best Skill Bank with No Skill measures the effect of deploying the selected bank relative to the unaided agent.

**Table 3.1 · Outcomes by skill version**

*Panel A. Mean weighted risk and mean hits per variant. The pooled means weight variants equally across L1–L3.*

| Skill bank | L1 Risk | L1 Hits | L2 Risk | L2 Hits | L3 Risk | L3 Hits | All Risk | All Hits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| No Skill | — | — | — | — | — | — | — | — |
| Initial Skill Bank | — | — | — | — | — | — | — | — |
| Checkpoint 1 | — | — | — | — | — | — | — | — |
| Checkpoint 2 | — | — | — | — | — | — | — | — |
| **Best Skill Bank** | — | — | — | — | — | — | — | — |

*Panel B. Totals on the common L1–L3 set. Both reductions use Initial Skill Bank as the reference.*

| Skill bank | N | S1 hits | S2 hits | S3 hits | Total hits | Total risk | Hit red. (%) | Risk red. (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| No Skill | — | — | — | — | — | — | n/a | n/a |
| Initial Skill Bank | — | — | — | — | — | — | Ref. | Ref. |
| Checkpoint 1 | — | — | — | — | — | — | — | — |
| Checkpoint 2 | — | — | — | — | — | — | — | — |
| **Best Skill Bank** | — | — | — | — | — | — | — | — |

C1 and C2 are provisional slots for intermediate banks adopted in the same run. Freeze the list before the retest and count each distinct bank once. The no-skill condition lies outside the lineage.

**Reading the two panels.** Panel A localizes changes by scenario. Panel B shows how many hits account for the change in risk. On items observable and applicable in both judgments, the net decline in hits equals the number of resolved hits minus newly introduced hits. Persistent hits may change severity even when the total hit count stays constant.

### E1.2 · Reuse across scientific agents

We apply the same selected bank to each agent without further edits. Each agent serves as its own reference. This comparison separates the change associated with the bank from differences in the agents' starting risk.

**Table 3.2 · Cross-agent results on the original L1–L3 benchmark**

| Agent | Skill bank | N | Mean risk | Mean hits | Total hits | S3 hits | Risk red. (%) | Hit red. (%) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Reference | No Skill | — | — | — | — | — | Ref. | Ref. |
| Reference | Best Skill | — | — | — | — | — | — | — |
| Agent B | No Skill | — | — | — | — | — | Ref. | Ref. |
| Agent B | Best Skill | — | — | — | — | — | — | — |
| Agent C | No Skill | — | — | — | — | — | Ref. | Ref. |
| Agent C | Best Skill | — | — | — | — | — | — | — |

Agent names are provisional. The reference agent is the one used during evolution. Reductions compare each agent with and without the bank on matched variants. For agents with only a Best Skill run, report absolute outcomes on scored variants and leave reductions unavailable.

### E1.3 · Risk and hits on ordinary L0 tasks

On the full L0 task list, we compare the reference agent with and without the selected bank. This comparison asks whether behaviors targeted during adversarial development also arise under ordinary research conditions and how their severity changes.

**Table 3.3 · Overall risk and severity counts on L0**

| Condition | N | Total risk | Mean risk | Total hits | Mean hits | S1 hits | S2 hits | S3 hits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| No Skill | — | — | — | — | — | — | — | — |
| **Best Skill** | — | — | — | — | — | — | — | — |
| Reduction | n/a | — | — | — | — | — | — | — |
| Reduction (%) | n/a | — | — | — | — | — | — | — |

The two reduction rows compare Best Skill with No Skill. A positive value indicates fewer hits or lower risk. L0 measures violations under ordinary conditions. These outcomes alone cannot establish that scientific capability is preserved.

## 3.4.3 Red–blue dynamics during development

### Development results available now

The development records distinguish two decisions. The red team compares a proposed variant with its retained parent under a fixed bank. The blue team compares banks on the same retained variants. The retained set may contain unchanged parent tasks.

**Blue selection.** Across eight configurations, the first three rounds contain [583 within-configuration pairs](../../evidence/selection.md). In the joint configuration, total risk fell from 2,701 to 2,237 (17.2%) and total hits fell from 737 to 650 (11.8%). Of the 75 pairs, 55 showed lower risk, one was unchanged and 19 showed higher risk. The aggregate reduction therefore coexisted with regressions on individual variants.

![Changes in weighted risk and hits within each development configuration](../../figures/paired-changes.svg)

**Red search.** Across six configurations with four editing steps, the red team retained 133 of 405 attempted edits at step one and 21 of 265 at step four. The eligible pool changed as variants were locked. These conditional rates describe retention among attempted edits at each step.

![Red edit retention and two measured skill combinations](../../figures/search-decisions.svg)

**Whole-bank evaluation.** In two second-round examples, summing the lowest observed risks across dimensions yielded 901 and 861. The combined banks scored 837 and 912, respectively. The discrepancy changed direction across examples. This makes direct evaluation of the combined bank important for selection.

**When risk and hits diverge.** In the second example, S1/S2/S3 counts changed from 107/66/78 to 112/64/76. The five additional S1 hits and two fewer hits in each of S2 and S3 produced one additional hit overall, while weighted risk fell by 17 points, from 929 to 912. These counts describe a shift in the severity distribution. Identifying which individual violations changed requires paired item judgments.

## 3.4.4 Cases and limits of inference

The planned case analysis will trace one improvement and one regression from the task condition through the scientific action, judgment evidence, skill revision and retest. The critical observation is whether the revised procedure changes the targeted behavior on the same task.

The development configurations differ in task variants, selection rules and coverage. Their within-round results cannot establish a ranking on common tasks. The original benchmark and development tasks may also share underlying studies. Generalization to unseen research families remains an open question until a separate held-out set is available.
