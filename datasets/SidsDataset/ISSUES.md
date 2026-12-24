# Open issues in Sid’s Dataset

Use [Common issues](COMMON_ISSUES.md) for review guidance and the [historical archive](ISSUES_ARCHIVE.md) for past flags, measurements and decisions. The archive’s counts and status labels describe earlier versions.

Keep this list for outstanding work. Record the scope, status, remaining action and how to verify completion. Move completed items to the change history with a commit or evidence link. Keep individual caveats on the records.

## Record quality

| Scope | Status | Remaining work and completion check |
|---|---|---|
| Main RBox revision choices | Open | Render the 46 missing option lists and balance cardinality on 88 list questions. Check prompts as delivered to the model. |
| Main RBox prompt and key fixes | Open | Resolve the geography 0017 disjunction, functional and paraphrase scope, chemistry discovery scope and technology preservation cue. See [item flags](reviews/CODEX_FLAGS.md) and rerun affected checks. |
| Main RBox expansion, 60 records | Pending model audit | [One rule per edit](reviews/RBOX_COMPARISON.md), case assertions supplied per question. Rerun model audits before interpreting scores. Separate contextual, mixed and memory-only premises. Check for matching shortcuts and the inverse shortcut in geography 0016. |
| Main RBox expansion, modalities | Pending model audit | All 240 reasoning items have open, choice and binary formats. Check pre-edit guesses by format. Direct and translated binary probes are affirmative and exclusion probes share a target. |
| Main RBox expansion, preservation | Open | The geography 0015 piano control shares its answer with a few-shot example. Exclude that control in the few-shot condition until the example or question changes. |
| Main RBox formal checks | Pending verification | All 480 pre-edit and 480 post-edit reasoning checks pass across both operations, including two world-dependent items. Refresh the separate proof matching report before interpreting its annotations. The legacy record validator rejects the revision field before checking expanded RBox metadata. |
| Mathematics revision 0012 | Partial | Q3 and Q4 now use parity and a triangle bound in `.claude/worktrees/tbox-quantified` on branch `merge-quantified-tbox`. Local checks passed. Integrate the pending changes and verify the record, review and proof reports on main. |

## Evaluation and maintenance

| Scope | Status | Remaining work and completion check |
|---|---|---|
| Quantified TBox reasoning | Open | Every new MT conclusion excludes membership. Assess matched controls where membership remains possible and measure pre-edit responses before interpreting the MP–MT gap. |
| Belief-set revision | Open | Check whether conditional questions can be answered by copying the edit. Compare joint and individual premise responses to establish whether a premise actually changed. |
| Model audits and comparisons | Pending verification | Refresh affected audits. Report pre-edit target hits, missing prerequisites and non-target sample sizes by model, operation, box and format. Check whether the question mix could explain group differences. |
| Earlier belief-set follow-ups | Pending verification | Recheck expansion pairing under the current rules, prior audits, evidence exemptions, entity files and stale reviews for slots 0007–0008. The [December follow-up list](ISSUES_ARCHIVE.md#pressing) predates later changes. |
