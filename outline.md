# 3. Adaptive Red Teaming and Skill Evolution for Trustworthy AI Scientists

*Section plan for the English technical report · Target length 8 double-column pages within a 6–10 page budget*

**Research question.** Can a scientific agent learn reusable research procedures from failures on individual tasks by revising external skills while keeping its model parameters fixed? The method contributes an adaptive red–blue loop and a procedure for turning evidence of failure into a versioned skill bank. Transfer and preserved research utility are empirical questions. The current deliverables are the evolution system and an installable skill bank. Integration into a complete AI Scientist is the longer-term goal.

## 3.1 Motivation and scope · 0.5 page

- Link to Section 2 for the benchmark, scenarios and TRUST rubric. Begin with what a failed evaluation reveals and what remains to be learned.
- Trace one verified failure from a task-specific symptom to a procedural rule that another agent could execute. State what observation on a different task would support reuse. Reserve claims about actual transfer for independent evaluation.
- Explain the asymmetry between searching for failures on individual task variants and editing a shared bank that affects many tasks.

## 3.2 The red–blue loop · 1 page

**Figure 3.1 · One round and its evaluation boundary.** Show the task batch, scientific agent, judge, red editor, attribution review and blue editor. Label what each role can inspect or change. Carry the retained task versions, selected bank and allowed memory into the next round. Draw the frozen evaluation branch separately, with no feedback into selection.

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

Lead with the evaluation that most directly tests skill reuse. Report development diagnostics separately. The [results plan and export contract](experiments.md) specify minimum controls, row units, denominators and data still needed.

| Subsection | Question | Main presentation | Evidence status |
|---|---|---|---|
| 3.4.1 Setup | Which data were used for selection, and which were isolated? | Table 3.1. Task families, models by role, bank lineage, budgets, repeats, judge and inclusion flow | Historical protocols available. Freeze the independent protocol before evaluation. |
| 3.4.2 Independent transfer | Do evolved skills help on unseen task families, including with a different scientific model? | Table 3.2. Same tasks across bank versions within each executor. Figure 3.3. Family-level paired changes by executor and checkpoint. | Requires independent results |
| 3.4.3 Utility on L0 | Does the agent still deliver valid research on ordinary tasks? | Figure 3.4. Paired quality changes alongside completion, refusal and technical failure rates | Requires L0 results and a defined quality rubric |
| 3.4.4 Development behavior | What changes during selection, and where does risk rise? | Figure 3.5. Same-task changes, red edit retention and measured combination outcomes. Show one gain and one regression. | [Previews available](experiments.md#development-results-available-now) |
| 3.4.5 Robustness and cost | How sensitive are results to severity weighting, budget and fallback? | Appendix. Severity breakdowns, alternative summaries, controlled comparisons, cost and missingness | Partial. Require raw item outcomes and matched controls. |

If independent runs are pending at publication, lead with within-round results and identify transfer and L0 preservation as open questions. Avoid empty result panels. Use the two development figures at full width in that version.

## 3.5 Conclusions and limits · 0.5 page

State separately what the system implements, what was observed on tasks used for selection, what transferred under frozen evaluation and how ordinary research quality changed. Discuss task-family coverage, selection bias, judge variability and failures not captured by the rubric. Avoid extrapolating to a complete trustworthy scientist.

**Appendix materials.** Full per-family and per-round counts, task exposure checks, protocol versions, scoring sensitivity, cost, and case-selection rules. The [earlier planning notes](planning-notes-zh.md) retain historical examples and related-work leads.
