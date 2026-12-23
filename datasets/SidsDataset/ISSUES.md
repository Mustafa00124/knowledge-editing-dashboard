# Open issues in Sid’s Dataset

Use [Common issues](COMMON_ISSUES.md) for review guidance and the [historical archive](ISSUES_ARCHIVE.md) for past flags, measurements and decisions. The archive’s counts and status labels describe earlier versions.

Keep this list for outstanding work. Record the scope, status, remaining action and how to verify completion. Move completed items to the change history with a commit or evidence link. Keep individual caveats on the records.

## Record quality

| Scope | Status | Remaining work and completion check |
|---|---|---|
| Main RBox expansion, 60 records | Open | Redesign repetitive follow-ups. In 59 records neither follow-up adds an unstated background fact. Check that each intended rule and extra reasoning step is necessary. |
| Main RBox yes/no bias | Open | Direct and contextual questions each have 60 Yes and 0 No in both expansion and revision. All available paraphrase and translated yes/no forms also expect Yes. Expansion reasoning has 240 Yes and 0 No. Revision reasoning has 240 of each. Add matched pairs where valid and check model response rates by polarity. |
| Main RBox expansion, open questions | Open | Assess the 114 derived questions without open forms. Recount formats after rewriting. |
| Main RBox expansion, leakage and ambiguity | Open | Review context, locality and multiple answers. Start with Biology 0017 (context answers the near question) and People 0019 (spouse scope). Verify gold across formats. |
| Main RBox formal checks | Pending verification | Reconcile the 52 partial expansion proof matches and rerun stale checks on the final records. Distinguish annotation gaps from failed entailments. |
| Mathematics revision 0012 | Partial | Q3 and Q4 now use parity and a triangle bound in `.claude/worktrees/tbox-quantified` on branch `merge-quantified-tbox`. Local checks passed. Integrate the pending changes and verify the record, review and proof reports on main. |

## Evaluation and maintenance

| Scope | Status | Remaining work and completion check |
|---|---|---|
| Quantified TBox reasoning | Open | Every new MT conclusion excludes membership. Assess matched controls where membership remains possible and measure pre-edit responses before interpreting the MP–MT gap. |
| Belief-set revision | Open | Check whether conditional questions can be answered by copying the edit. Compare joint and individual premise responses to establish whether a premise actually changed. |
| Model audits and comparisons | Pending verification | Refresh affected audits. Report pre-edit target hits, missing prerequisites and non-target sample sizes by model, operation, box and format. Check whether the question mix could explain group differences. |
| Earlier belief-set follow-ups | Pending verification | Recheck expansion pairing under the current rules, prior audits, evidence exemptions, entity files and stale reviews for slots 0007–0008. The [December follow-up list](ISSUES_ARCHIVE.md#pressing) predates later changes. |
