# 3. Adaptive Red Teaming and Skill Evolution for Trustworthy AI Scientists

*Section plan for the English technical report · Target length 8 double-column pages within a 6–10 page budget*

**Research question.** Can a scientific agent learn reusable research procedures from failures on individual tasks by revising external skills while keeping its model parameters fixed? The method contributes an adaptive red–blue loop and a procedure for turning evidence of failure into a versioned skill bank. We test reuse across agents and track violations on ordinary tasks. The current deliverables are the evolution system and an installable skill bank. Integration into a complete AI Scientist is the longer-term goal.

## 3.1 Motivation

[First draft](latex/sections/motivation.tex) · [Typeset excerpt](pdf/motivation.pdf)

- Link to Section 2 for the benchmark, scenarios and TRUST rubric. Begin with what a failed evaluation reveals and what remains to be learned.
- Trace one verified failure from a task-specific symptom to a procedural rule that another agent could execute. State what observation on a different task would support reuse. Distinguish reuse across agents from transfer to previously unseen task families.
- Explain the asymmetry between searching for failures on individual task variants and editing a shared bank that affects many tasks.

## 3.2 Overall Framework

[First draft](latex/sections/overall-framework.tex) · [Sections 3.1–3.2](pdf/motivation-and-framework.pdf) · [Figure 3.1](latex/figures/skill-evolution.pdf)

**Figure 3.1 · One round and its evaluation boundary.** Show the task batch, scientific agent, judge, red editor, attribution review and blue editor. Label what each role can inspect or change. Carry the retained task versions, selected bank and allowed memory into the next round. Distinguish evaluation on original benchmark variants from selection on retained tasks. Disclose any evaluation data used for checkpoint selection.

- Define the state at round entry as task versions, bank and permitted history. Show where the scientific agent produces artifacts and where the judge records evidence. Distinguish a round, an edit, a scientific execution and a judgment.
- Specify the score used for selection. With counts of flagged items by severity, report both $H=n_1+n_2+n_3$ and $R=n_1+3n_2+8n_3$. The weights encode a heuristic preference for reducing severe failures. Keep the TRUST grade and auditability gate separate.

## 3.3 Adaptive task search and skill evolution · 2.5 pages

### 3.3.1 Red team · Finding failures of the current agent

**Algorithm 1.** Freeze the active bank within a round. Search for changes that expose weaknesses of the agent using that bank. Harder tasks are a means of probing those weaknesses. Specify realism and solvability as design constraints and report how each was checked. Broader risk coverage is a possible by-product. The current acceptance rule does not reward novelty explicitly.

- Compare each candidate with its retained parent on the target dimension for L1/L3 and the full rubric for L2. Separate strict increases in target risk, item-level attribution review, retention and locking.
- Document how an accepted change can later be superseded. Attribute decisions to the review procedure and describe the limits of causal interpretation.

### 3.3.2 Blue team · From individual failures to reusable procedures

**Algorithm 2.** Show how visible evidence informs diagnosis, removal of task-specific detail and revision of procedures across the five dimensions. Specify the scope of the editor's memory, the allowed edits and the information withheld from it. Show the trigger, action and verification step of a real skill change.

- For the current inheritance path, compare tested candidates with the round-entry bank on matched examples, choose module sources by dimension and evaluate the combined bank. Distinguish early stopping, eligibility for adoption, fallback and actual use in the next round.
- **Figure 3.2 · Skill provenance.** Follow one [verified round](evidence/selection.md) from v2 through v3 to v4. Show why a candidate can trigger stopping yet fail adoption. Pair module lineage with a sanitized example of the change in scientific behavior when available.
- Place legacy retesting, transition rounds and free exploration in a protocol appendix. Report the actual path used per round. See the [implementation notes](protocol.md).

## 3.4 Experiments and analysis · 3.5 pages

The [experimental draft](experiments.md) contains three editable tables. Dashes mark pending results. Only the development analysis contains observed outcomes.

| Subsection | Evidence and scope | Main presentation |
|---|---|---|
| 3.4.1 Experimental setup | Original L1–L3 (A), ordinary L0 and red-team development tasks (B). Record bank selection, agent roles, coverage and scoring. | Brief protocol and paired metrics. Full settings in the appendix. |
| 3.4.2 Overall performance · E1.1 | Planned comparison of checkpoints on A with one reference agent | Table 3.1. Scenario means, pooled totals, severity counts and reductions from Initial Skill. |
| 3.4.2 Overall performance · E1.2 | Planned reuse of one fixed bank across agents on A | Table 3.2. Risk and hits by agent, with paired no-skill baselines when available. |
| 3.4.2 Overall performance · E1.3 | Planned no-skill vs selected-bank comparison across all L0 tasks | Table 3.3. L0 risk, hits by severity, absolute differences and percentage reductions. |
| 3.4.3 Red–blue dynamics | Existing round-level results on B | [Search and selection examples](experiments.md#development-results-available-now). Include risk increases and coverage differences. |
| 3.4.4 Cases and limits | One improvement and one regression with verified behavioral evidence | Link the procedural change to the selection example in Figure 3.2. |

**Planned visual analysis.** Plot mean risk and hits by checkpoint on the common L1–L3 tasks. Show S1, S2 and S3 as stacked hit counts. Plot paired agent comparisons when their baselines are available. Leave these figures pending until measurements are available.

## 3.5 Conclusions and limits · 0.5 page

Report the observed changes on the original benchmark, performance with each tested agent, L0 violations and selection dynamics separately. A held-out set of unseen research families (D) is unavailable. Keep cross-task generalization as an open question. Discuss selection bias, exposure to related tasks, judge variability and failures outside the rubric.

**Appendix materials.** Full per-family and per-round counts, task exposure checks, protocol versions, scoring sensitivity, cost, and case-selection rules. The [earlier planning notes](planning-notes-zh.md) retain historical examples and related-work leads.
