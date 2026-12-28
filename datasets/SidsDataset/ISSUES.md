# Open issues in Sid’s Dataset

Use [Common issues](COMMON_ISSUES.md) for review guidance and the [historical archive](ISSUES_ARCHIVE.md) for past flags, measurements and decisions. The archive’s counts and status labels describe earlier versions.

Keep this list for outstanding work. Record the scope, status, remaining action and how to verify completion. Move completed items to the change history with a commit or evidence link. Keep individual caveats on the records.

## Potential confounds

### 1. Paraphrase difficulty across ABox, TBox and RBox

**Open · Main revision and expansion · 2026-12-26.** Two questions can express the same rule and still differ in difficulty. RBox paraphrases more often change what the model must generate. For example, “Always” becomes “There are no exceptions.” Some ask what a rule implies for arbitrary A, B and C instead of asking for the property name. These differences can affect paraphrase accuracy and the invariance, generalization and overall scores that include it.

The table counts records where the direct and paraphrase MCQs have different target strings. It measures wording changes, including equivalent answers. It does not count incorrect gold labels.

| Reviewed snapshot | ABox | TBox | RBox |
|---|---:|---:|---:|
| Revision, all records | 2/80 | 3/60 | 60/60 |
| Expansion, all records | 0/80 | 3/60 | 40/60 |
| Revision, eligible for the Headlines paraphrase comparison | 2/60 | 3/58 | 53/53 |
| Expansion, eligible for the Headlines paraphrase comparison | 0/68 | 2/46 | 17/28 |

The issue extends beyond MCQ. Among the 60 RBox expansion records, 40 open targets change and 30 yes/no pairs reverse polarity. Revision has no paired open variants. All 50 comparable revision yes/no pairs retain the same answer.

**How to check.** Compare each original paraphrase with a version that changes only the question wording and preserves the direct question’s answer, polarity, options and required inference. Use the same edited weights and matched model–record pairs, split by operation and format. Report how the cross-box gaps change. Until then, the observed score difference cannot be attributed to wording alone. Keep logically equivalent paraphrases and label the additional demands separately.

### 2. Role chain coverage across ABox and RBox

**Open · Main revision and expansion.** Among the reviewed non-target MCQ questions, 249 of 260 ABox relational questions test chains, compared with 109 of 268 in RBox. A comparison across all relational questions therefore mixes the effect of the edit type with the difficulty of the reasoning steps.

Headlines compares chain derivations on both sides and separately checks the 94 RBox questions where the edit itself is a chain. Keep the full-box result labeled as unadjusted. Before generalizing beyond chains, check whether each box has enough questions with the same derivation across models, operations and topics. ABox currently has no eligible inverse or symmetry questions and only two subproperty questions.

### 3. Concept reasoning mix and depth across ABox and TBox

**Open · Main revision and expansion.** The full ABox has 60 subsumption, 120 existential and 60 universal conceptual questions. TBox has 62, 147 and 122 respectively, plus 80 equivalence questions. The two operations have almost identical type counts within each box, but non-target filtering changes the balance. In the reviewed sample, 201 of 202 eligible ABox questions have one recorded hop. All 287 TBox questions have at least two.

The Concept subtypes tab gives the three shared types equal weight as a sensitivity check. Compare the hop definitions and direction of inference before attributing residual differences to assertion versus axiom edits. Equivalence has no ABox comparison.

## Record quality

| Scope | Status | Remaining work and completion check |
|---|---|---|
| Main contraction, 200 records | Pending source and model review | [Pairing and exceptions](reviews/CONTRACTION_PAIRS.md). Resolve existing evidence warnings in 101 records and refresh model audits before analysis. |
| Main ABox expansion and revision, 160 records | Pending model audit | [Integration and checks](reviews/ABOX_COMPARISON.md) cover all 640 reasoning questions. Recheck current prompts, premises, pre-edit target hits and multilingual variants. Refresh stale marks and proof explanations. Keep slots 7–8 separate. |
| Main TBox expansion, 60 records | Pending model audit | The 140 case-dependent questions now include their premises in every format. All 100 exclusion choices display their options. Rerun pre-edit and post-edit probes using identical cases. Compare performance by premise source, direction and format. |
| Main RBox revision, choice and wording updates | Pending model audit | Refresh model results and human reviews for the [corrected prompts](reviews/RBOX_COMPARISON.md#revision-question-checks). Report six-option list probes separately from the three-option verdicts. Check pre-edit shortcuts and matched exclusion controls. |
| Main RBox expansion, 60 records | Pending model audit | [One rule per edit](reviews/RBOX_COMPARISON.md), case assertions supplied per question. Rerun model audits before interpreting scores. Separate contextual, mixed and memory-only premises. Check for matching shortcuts and the inverse shortcut in geography 0016. |
| Main RBox expansion, modalities | Pending model audit | All 240 reasoning items have open, choice and binary formats. Check pre-edit guesses by format. Direct and translated binary probes are affirmative and exclusion probes share a target. |
| Main RBox expansion, preservation | Open | The geography 0015 piano control shares its answer with a few-shot example. Exclude that control in the few-shot condition until the example or question changes. |
| Main RBox formal checks | Pending verification | All 480 pre-edit and 480 post-edit reasoning checks pass across both operations, including two world-dependent items. Refresh the separate proof matching report before interpreting its annotations. The legacy record validator rejects the revision field before checking expanded RBox metadata. |
| Main RBox yes/no bias | Open | Direct and contextual binary probes each have 60 yes and 0 no in both expansion and revision. Both translations are affirmative. Paraphrases have 30 yes and 30 no in expansion and 50 yes and 0 no in revision. Reasoning has 184 yes and 180 no in expansion and 240 of each in revision. Add matched pairs where valid and check model response rates by polarity. |
| Mathematics revision 0012 | Partial | Q3 and Q4 now use parity and a triangle bound in `.claude/worktrees/tbox-quantified` on branch `merge-quantified-tbox`. Local checks passed. Integrate the pending changes and verify the record, review and proof reports on main. |

## Evaluation and maintenance

| Scope | Status | Remaining work and completion check |
|---|---|---|
| Quantified TBox reasoning | Open | Every new MT conclusion excludes membership. Assess matched controls where membership remains possible and measure pre-edit responses before interpreting the MP–MT gap. |
| Belief-set revision | Open | Check whether conditional questions can be answered by copying the edit. Compare joint and individual premise responses to establish whether a premise actually changed. |
| Model audits and comparisons | Pending verification | Refresh affected audits. Report pre-edit target hits, missing prerequisites and non-target sample sizes by model, operation, box and format. Check whether the question mix could explain group differences. |
| Earlier belief-set follow-ups | Pending verification | Recheck expansion pairing under the current rules, prior audits, evidence exemptions, entity files and stale reviews for slots 0007–0008. The [December follow-up list](ISSUES_ARCHIVE.md#pressing) predates later changes. |
