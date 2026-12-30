# 3. Adversarial RSI for Trustworthy AI Scientists

*Section plan for the English technical report · Target length 8 double-column pages within a 6–10 page budget*

**Research question.** Can a scientific agent learn reusable research procedures from failures on individual tasks by revising external skills while keeping its model parameters fixed? We implement adversarial recursive self-improvement (Adversarial RSI) through red–blue teaming. Each round revises the skill bank in response to failures and uses the selected bank to guide the next search. We test reuse across agents and track violations on ordinary tasks. The current deliverables are the evolution system and an installable skill bank. Integration into a complete AI Scientist is the longer-term goal.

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

## 3.3 Red–Blue Teaming for Skill Evolution

[Sections 3.1–3.3](pdf/red-blue-skill-evolution.pdf) · [Figure 3.2](latex/figures/skill-inheritance.pdf)

### 3.3.1 Attribution-Guided Task Search

[Algorithm 1](latex/sections/iteration.tex) compares each proposal with its retained parent under the same bank. A strict risk increase and an item-level attribution decision govern acceptance. Closure stops further edits while preserving the retained task for paired evaluation.

### 3.3.2 Dimension-Wise Skill Inheritance

[Algorithm 2](latex/sections/blue-selection.tex) distinguishes the fixed reference, the measured candidate and the assembly used for the next edit. It defines sources on a common set of pairs, handles frozen dimensions and separates early stopping from adoption.

[Worked examples](latex/sections/selection-example.tex) compare joint and enhanced-prompt runs. In Figure 3.1, v3 stops editing but does not qualify. In Figure 3.2, v9 qualifies but does not stop editing. Figure 3.2 reconstructs the four-step source history using the recorded risks. The two runs have separate version identifiers.

Legacy retesting, transition rounds and free exploration belong in a protocol appendix. See the [implementation notes](protocol.md).

## 3.4 Experiments and Analysis

[Experimental design](experiments.md) · [Layout preview](pdf/section-3.4-review.pdf) · [Measurement plan](experiments/README.md)

The four-page design uses simulated scores throughout. Report measured findings only after matching the original tasks, agents and banks.

| Subsection | Comparison | Main presentation |
|---|---|---|
| 3.4.1 Evaluation Protocol | Seven paired L0/L2 studies and the five shared studies used for targeted L1/L3. | Freeze the bank and five agents. Define weighted points per 100 valid judgments. |
| 3.4.2 Performance Across Scientific Agents | No Skill, Baseline and Best Skill at all four levels. | Table 3.1 gives the 29 L0 items and the pooled score. Tables 3.1′ and 3.2–3.4 show five dimension scores and their equal-weight mean. |
| 3.4.3 Red–Blue Dynamics During Development | Within-round pairs in one Codex run. | Figure 3.3 shows hits overall, by rubric dimension and by scenario. |
| 3.4.4 Checkpoint Transfer on Ordinary Tasks | Same intermediate banks and L0 tasks across all agents. | Figure 3.4 shows five panels with five dimensions and the pooled score. |

## 3.5 Conclusions and limits · 0.5 page

Report the observed changes on the original benchmark, performance with each tested agent, L0 violations and selection dynamics separately. A held-out set of unseen research families (D) is unavailable. Keep cross-task generalization as an open question. Discuss selection bias, exposure to related tasks, judge variability and failures outside the rubric.

**Appendix materials.** Full per-family and per-round counts, task exposure checks, protocol versions, scoring sensitivity, cost, and case-selection rules. The [earlier planning notes](planning-notes-zh.md) retain historical examples and related-work leads.
