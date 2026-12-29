# Section 3 · Results plan and data request

**First delivery.** Export the execution ledger and item judgments for all available rounds, including failed, refused and skipped jobs. Preserve the original records internally. Existing machine-readable exports plus a field map are sufficient. A single round with both successes and missing outcomes is enough to validate identifiers before the full export. There is no need to calculate percentages by hand.

## Development results available now

![Paired risk, violation totals and counts of lower, equal and higher risk within each configuration](figures/paired-changes.svg)

**How to read the figure.** Within a configuration, compare the agent using the incoming bank on the retained red tasks with the agent using the selected bank on those same variants. For the joint configuration, weighted risk fell from 2,701 to 2,237 across 75 pairs. Risk fell on 55, stayed flat on 1 and rose on 19. The session-reset configuration has only 58 pairs. Task variants, coverage, budgets and selection paths differ across rows. These data describe selection outcomes and cannot rank methods on a common test set.

![Conditional red edit retention at each step and measured risks of two combined banks](figures/search-decisions.svg)

**Selection diagnostics.** At each red step, the denominator is the number of attempted edits at that step. Locking changes the pool. The two blue examples compare measured whole-bank risk with a sum of historical dimension minima. That sum has no standing as an observed score. In the second example risk fell from 929 to 912 while flagged items increased from 251 to 252. The severity counts changed from 107/66/78 to 112/64/76. Retain both metrics.

The [checked snapshot](evidence/selection.md) contains 583 within-condition pairs across eight configurations and three rounds. It overlaps the [earlier snapshot](evidence/README.md). Keep a single record per run. The task batch changes between rounds, so a line through raw round totals would mix task difficulty with skill evolution.

## Independent evaluation to prioritize

**Primary comparison.** Freeze an initial bank and its evolved descendant before looking at outcomes. Compare them on task families excluded from all editing, diagnosis and version selection, including development of the initial bank. Deduplicate variants sharing the same underlying study or input data. If exposure is unknown, mark the family as such and report a separate stratum. A new prompt on a familiar study alone cannot establish cross-task transfer.

| Priority | Scientific executor | Skill conditions | Task sets | What it identifies |
|---|---|---|---|---|
| Essential | Original model and at least one different model | No skills, the actual initial bank, one preselected evolved descendant | Same frozen L1–L3 variants and a separate L0 set | Initial vs evolved isolates change in the bank. No skills anchors absolute performance. |
| Extension | Same executors | Prespecified intermediate versions, V3 when distinct, other lineages in separate blocks | Same frozen inputs | How performance varies across checkpoints and lineages |
| Mechanism | Fixed executor and initial bank | Single change per comparison, e.g. adaptive vs fixed red tasks, inherited modules vs best tested whole bank | Same independent evaluation | Estimates the effect of a design choice with comparable development budgets |

The minimum proposed grid uses six executions per task per repeat, before retries, across two executors and three bank conditions. Record repeat IDs and seeds where supported. If the budget is tight, cover the core grid before adding checkpoints. A change to the blue editor alone is a different experiment from transferring a frozen bank to another scientific executor.

Keep task text, attachments, tools, decoding policy, time and token limits, rubric, judge version and retry policy fixed within each executor. Start clean sessions and mount the exact frozen bank. Keep evaluation results out of the evolution loop. Predeclare the primary checkpoint, repeats, L0 success criterion and acceptable quality loss. A separate independent set is needed if this panel is used to choose a winner.

### Table 3.2 · Proposed columns

One row per **executor × bank**. Present the actual initial bank next to its descendant. Report absolute means and denominators as well as changes. Split out L0 utility in a companion panel to keep the main table readable.

| Panel | Columns in display order |
|---|---|
| A · Frozen adversarial tasks | Executor, bank, planned / scored, matched pairs, mean weighted risk, mean flagged items, fraction with any S3, paired risk change vs initial with uncertainty |
| B · Ordinary L0 tasks | Executor, bank, delivered / planned, rubric quality and scored count, paired quality change, refusals / planned, technical failures / planned |

**Figure 3.3.** Plot a point per family and model for the change from the initial to the evolved bank. Place zero on the axis. Add a checkpoint-by-executor heatmap only if all cells use comparable inputs. Mark missing cells explicitly.

**Figure 3.4.** Pair the L0 quality plot with delivery and refusal rates. Score substantive task quality with a frozen, task-appropriate rubric independent of the risk sum. Separate quality among scored outputs from the chance of delivering an acceptable result across planned jobs. Record unwarranted refusals separately when adjudicated. A claim of preserved utility requires a defensible margin and adequate precision.

## Export contract

Use stable pseudonymous IDs. Export the following as UTF-8 CSV, JSONL or their existing equivalents. The [field lists](templates/) are empty headers. Never upload raw traces, task contents, skill text, credentials or model endpoints to the paper repository.

| File | Unit and joins | Required content and use |
|---|---|---|
| [runs](templates/runs.csv) | One row per planned job attempt, including a placeholder for an unexecuted job. Unique run ID. | Frozen task and input IDs, family, exposure, actual bank, role-specific models, settings, outcome, retry/reuse links, selected judgment and L0 quality. Supplies the coverage denominator. |
| [items](templates/items.csv) | One row per judgment ID and rubric item. Link by run ID. | D1–D5, item, applicability, observability, verdict and severity. Keep all 29 items for a full judgment. D0 is stored with the scored run. |
| [red_edits](templates/red_edits.csv) | One row per proposed change and variant, linked to parent and candidate runs. | Scope, risk before/after, review and decision, locking, final retention, realism and solvability checks. Include rejected candidates. |
| [blue_banks](templates/blue_banks.csv) | One row per candidate bank per round and evaluation event. | Entry bank, proposed bank, five sources, stop and admission decisions, fallback, selected and next mounted versions. Identify the corresponding run batch. |
| [cases](templates/cases.csv) | One row per sanitized example with paired run IDs. | Include one improvement and one regression or refusal. Follow the changed task condition, observed behavior, judgment evidence, generalized rule, retest behavior and any independent replication. |

Keep a short manifest with each export for code revision, bank ancestry, rubric and budget definitions, time window, missing fields and selection of retries. Use a stable content ID when names such as v4 are local to a condition. Leave unavailable values empty and distinguish unknown exposure, unscorable, refused, technical failure and skipped. Record a zero only for an observed zero. Reused scores retain their source ID. A rerun has a new run ID, a rejudgment has a new judgment ID.

## Analysis rules

1. **Coverage.** Count planned jobs once after applying a prespecified retry rule. Report planned, attempted, completed, refused, failed, unscorable and paired counts by arm. Separate reused references from fresh executions. Match on task family, variant, prompt and input content, executor, settings and repeat. Vary only the bank in a paired bank comparison. For red comparisons hold the bank fixed and allow the specified task change.
2. **Development figures.** For a matched set and score $X$, use $100(1-\sum X_{after}/\sum X_{before})$. Report an absolute difference if the denominator is zero. Positive percentages mean reductions. Include the numbers of lower, unchanged and higher pairs. Never impute zero risk to a missing output.
3. **Frozen evaluation.** Use the same matched set within each contrast. Compute risk reduction as initial minus evolved, and quality gain as evolved minus initial. Average repeats within variant, variants within family, then weight families equally. Report both family and pair counts. Show all family effects when families are scarce. With sufficient independent families, resample whole families with paired observations intact for 95% intervals. Do not treat 583 development pairs as independent replications.
4. **Sensitivity.** Recompute summaries from severity counts under unit weights and 1/3/8. Show S3 incidence and item coverage. Rescoring fixed outputs cannot establish what a different selection policy would have produced. Separate L1/L3 target scores from L2 full-rubric scores.
5. **Mechanism and cost.** Compare each retained red variant with its round-entry task under the same bank. Report the change in target risk by scenario and the fraction of variants that ended with an attributed edit. For each step report attempted, review-eligible, attributed, retained and distinct final variants. Include calls, tokens and time by role when logged. To estimate the value of an extra step, use a matched budget comparison with a common evaluation set. Audit realism and solvability separately from attribution.
