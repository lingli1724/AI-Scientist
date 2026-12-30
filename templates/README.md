# Exporting the experiment records

The five header-only CSVs describe the data needed for [Section 3](../experiments.md). An existing export with equivalent fields and a short mapping is fine. Keep populated files in the protected research workspace. Only unfilled templates and approved aggregates belong in the paper repository.

## Current evaluation scope

Use the [current measurement plan](../experiments/README.md), [output grids](../experiments/forms/) and [schedule](../experiments/plan.xlsx). The CSV files in [results/](results/) are retained for the superseded E1 design. Fixed tasks, matched repeats and their source judgments should be tracked independently of development logs. The primary schedule has one repeat per combination.

The new score is the weighted sum of S1, S2 and S3 hits with weights 1, 1.5 and 2, multiplied by 100 and divided by the number of hits and misses. Inapplicable and unverifiable judgments do not count. Retain the denominator. Leave the score undefined for zero valid judgments. Use all 29 items on L0 and L2. On L1 and L3 include only the target dimension. Table 3.1 reports the pooled L0 score. The five-dimension tables report the arithmetic mean of the five unrounded dimension scores. Earlier development scores remain available under their original scoring rule.

## First delivery

1. **runs.csv** includes the full schedule, including unexecuted jobs. Assign a stable job ID to each intended execution and a new run ID to each attempt. Mark the attempt retained under the retry rule in `used_for_analysis`. Preserve the source run ID for reused results. Use a new job ID for a planned repeat. Group runs testing the same bank in a round and stage with `run_batch_id`.
2. **items.csv** links to an execution by `run_id`. Each `judgment_id` identifies a single scoring pass, with one row per in-scope item. Keep all passes. The judgment ID in the ledger identifies the pass used for reporting. For reuse, retain the source link even if the scores are copied. Never assign S1 to an unflagged or unobserved item.

| Field group | Interpretation |
|---|---|
| condition, round, phase, selection_rule | Distinguish initialization, red reference/candidate/final, blue trial/combination/final and independent tests. Record the actual round rule. |
| split, exposure_status | Use original_L123, development_red and ordinary_L0 to label A, B and L0. Mark family exposure to bank development as seen, unseen or unknown. |
| family_id, task_id, variant_id, prompt_id, inputs_id | Track the underlying study, task, scenario, exact text and all attachments independently using stable IDs. |
| executor_id, red_editor_id, blue_editor_id, judge_id | Record the model for each role separately. Use a controlled mapping for aliases. |
| settings_id, rubric_id | Resolve via the manifest to the execution limits, decoding policy, tool access and evaluation rubric. |
| bank_id, bank_parent_id, initial_bank_id | Actual mounted version, direct predecessor and origin of the lineage. Use an explicit value for no skills. Keep all source modules for combinations in blue_banks.csv. |
| status, reason, d0 | Separate completed, refused, technical failure, skipped and unscorable. Preserve the auditability decision and reason for exclusion. |
| calls, tokens, elapsed_s | Scientific execution cost for this attempt. Specify units, scope and treatment of cached or reused work. Log editor costs separately. |

## Optional development records

- **red_edits.csv** links the parent and candidate executions. Record the true target scope, decision and final retention. For more than one attributed item, align confidence values by item ID or supply the underlying review records. Leave unreviewed realism or solvability blank.
- **blue_banks.csv** links to the runs by batch. Include rejected trials, reused combinations, fallbacks and the actually mounted next bank when known. If a selected bank was never run again, leave its next mount empty.
- **cases.csv** links paired executions to a sanitized explanation of the failure, the rule introduced and the resulting behavior. Include at least one regression or unresolved case if available. Independent replication is optional.

## Manifest and checks

Record the export date, development run and code revision, anonymized versions, ancestry and settings, stage definitions, exclusions, retry policy, repeat counts and missing fields. State whether a blank means unknown or inapplicable. Avoid embedding credentials or raw paths.

Check uniqueness of run IDs and of judgment-item pairs, coverage of scheduled jobs, all source links, and whether each phase used the intended bank. For partial judgments, preserve the available rows and flag missing items. Never silently discard a scheduled job.
