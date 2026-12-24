# Open issues in Sid’s Dataset

Use [Common issues](COMMON_ISSUES.md) for review guidance and the [historical archive](ISSUES_ARCHIVE.md) for past flags, measurements and decisions. The archive’s counts and status labels describe earlier versions.

Keep this list for outstanding work. Record the scope, status, remaining action and how to verify completion. Move completed items to the change history with a commit or evidence link. Keep individual caveats on the records.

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
