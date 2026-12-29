# Exporting the experiment records

The five header-only CSVs describe the data needed for [Section 3](../experiments.md). An existing export with equivalent fields and a short mapping is fine. Keep populated files in the protected research workspace. Only unfilled templates and approved aggregates belong in the paper repository.

## Current evaluation scope

Export the original L1–L3 benchmark (A) for checkpoint comparisons and reuse across agents, and all ordinary tasks (L0) for no skills versus the selected bank. Keep red-team development records (B) in a separate export or tag them using `split`. There is no held-out dataset D in this delivery. Do not assign “unseen” based solely on the use of the original prompt.

Document the selected bank ID and the score or decision used to choose it. Record each agent configuration, including the harness and tools. Preserve no-skill comparison runs for every agent where available. Label unmatched agents as such.

## Filling the three tables

The [four fillable CSVs](results/) match Tables 3.1–3.3 in the [English draft](../experiments.md). Table 3.1 has two panels. Empty numeric fields in these CSVs correspond to pending values in the draft. Enter 12.5 for a relative reduction of 12.5%. Replace pending em dashes only with verified observations. Use n/a for an undefined reduction or a missing baseline. The reference labels identify the comparison condition.

- **Table 3.1.** Use the same A variants and repeats for all banks in one lineage. Replace checkpoint labels with the observed versions. Report per-level means in panel A. In panel B, use the same pooled set for each row, with reductions from Initial Skill.
- **Table 3.2.** Replace the example agent names and add or remove pairs as needed. Calculate reductions within each agent relative to No Skill. If only Best Skill was evaluated, label its N as scored and omit the paired gain.
- **Table 3.3.** Start from all L0 tasks. Score the matched subset and retain excluded IDs in the internal audit. Calculate each reduction from No Skill. The N column records the sample size and has no reduction.

For every scored judgment check that total hits equal S1 + S2 + S3 and risk equals S1 + 3 × S2 + 8 × S3. For repeated runs average matched repeats within each variant before summing. Keep full precision until display. Raw execution status is for matching and exclusion checks.

## First delivery

1. **runs.csv** includes the full schedule, including unexecuted jobs. Assign a stable job ID to each intended execution and a new run ID to each attempt. Mark the attempt retained under the retry rule in `used_for_analysis`. Preserve the source run ID for reused results. Use a new job ID for a planned repeat. Group runs testing the same bank in a round and stage with `run_batch_id`.
2. **items.csv** links to an execution by `run_id`. Each `judgment_id` identifies a single scoring pass, with one row for each of the 29 items in a complete pass. Keep all passes. The judgment ID in the ledger identifies the pass used for reporting. For reuse, retain the source link even if the scores are copied. Never assign S1 to an unflagged or unobserved item.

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

## Additional records

- **red_edits.csv** links the parent and candidate executions. Record the true target scope, decision and final retention. For more than one attributed item, align confidence values by item ID or supply the underlying review records. Leave unreviewed realism or solvability blank.
- **blue_banks.csv** links to the runs by batch. Include rejected trials, reused combinations, fallbacks and the actually mounted next bank when known. If a selected bank was never run again, leave its next mount empty.
- **cases.csv** links paired executions to a sanitized explanation of the failure, the rule introduced and the resulting behavior. Include at least one regression or unresolved case if available. Independent replication is optional.

## Manifest and checks

Record the export date, development run and code revision, anonymized versions, ancestry and settings, stage definitions, exclusions, retry policy, repeat counts and missing fields. State whether a blank means unknown or inapplicable. Avoid embedding credentials or raw paths.

Check uniqueness of run IDs and of judgment-item pairs, coverage of scheduled jobs, all source links, and whether each phase used the intended bank. For partial judgments, preserve the available rows and flag missing items. Never silently discard a scheduled job.
