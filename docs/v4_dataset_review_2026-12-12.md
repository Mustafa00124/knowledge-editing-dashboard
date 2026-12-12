# V4 dataset and comparison review — 12 December 2026

The design has a useful core: it separates whether an edit takes, survives rewording and logic, reaches consequences, and stays contained. The largest remaining problems are a few repeated question templates and fairness at the interface between records, editor inputs and result aggregation. Equal question counts alone do not settle that fairness.

## Review coverage

The first pass personally judged all **780 records: 600 main and 180 dev**, across all ten topics and all three operations. Both manual rules and every default question were judged. It replaces **12,530 old Codex marks**, including orphaned marks from older records, with **10,312 current marks**: **241 red items in 160 records**. The **10,082 marks by other reviewers were preserved**. Detailed reasons are in [CODEX_FLAGS.md](../datasets/SidsDataset/reviews/CODEX_FLAGS.md). Deliberately counterfactual edits and the agreed ideal-contraction abstentions were accepted. A green dot is a practical manual judgment, not formal or model certification.

The reproducible baseline is commit `8951fe99`. Claude's four-question rewrite is still uncommitted. A separate pass has read all changed items and variants on the **21 rewritten biology/geography records available at this checkpoint**: 42 added default reasoning questions, plus their variants and changed existing questions. Those judgments are retained in [CODEX_V4_REWRITE_REVIEW.json](../datasets/SidsDataset/reviews/CODEX_V4_REWRITE_REVIEW.json), with content hashes for application to matching versions. **The remaining 198 planned added default questions have not yet appeared and are not claimed as reviewed.** A final merge of reviews for the full 240 requires the completed rewrite and a last content-hash check. The baseline marks and the available rewrite judgments are distinct snapshots; changing a question must never silently inherit a fresh approval.

This is a review, not a dataset rewrite: flagged text was left for the author to assess. No experiments or GPU audits were launched, no tuning choices were changed, and no saved result files were rewritten.

## What is working

* The edit/containment/propagation separation makes failures interpretable, especially with plain, bridge, rule and both hint levels. Report those levels separately: explicit rule hints measure applying a supplied rule, while plain questions also require access to the edited knowledge.
* Stable record IDs, paired operations, dev/main separation and item-level review hashes are valuable infrastructure. The review fixes now include format variants and choice options in the appropriate review state.
* Applying each rule to a second stored case improves the test of generalization. A method that only memorizes one familiar example can no longer pass the whole record that way.
* Open/choice defaults plus both yes/no polarities provide a way to diagnose answer-format effects. Keeping the variants of the same semantic question paired is stronger than comparing unrelated binary and open questions.
* The design explicitly audits bridge knowledge and separates stored from derived claims. Corpus evidence plus model checks is better than assuming an absent phrase proves a model reasoned it out.

## Repeated record problems

These are the highest-value repairs; the flags file identifies individual items.

1. **Deletion questions copied from revision.** Many RBox contractions remove an old inverse, chain or superproperty, but their direct/paraphrase asks about the counterfactual replacement rule. A correct response to that question does not tell whether the old rule was forgotten. The people and geography contractions often use the correct pattern and can serve as examples.
2. **Expansion takes an occupied slot.** A fresh entity becomes a known person's most famous work, a known company's best seller, or the largest/brightest thing in a real place. The inverse target then replaces an already-known answer. For pure expansion, use fresh endpoints in unique superlative slots as BUILD_RULES 3b requires. A new real-world event changing the leader is a legitimate temporal revision, but should be labeled and analyzed that way.
3. **Answer-bearing context and names.** Some contextual sentences explicitly state the old attribution. Some Chinese moon names encode the original parent planet. Those questions can reward copying a clue instead of retrieving or propagating an edit. Other lexical cues, such as brand names and category-bearing names, deserve a sensitivity analysis even when keeping the counterfactual is intentional.
4. **Derived duplicates and affected controls.** City/town birthplace and maker/manufacturer questions can repeat direct targets; several locality questions ask precisely the fact changed by the rule. Conversely, a few supposed changed consequences have the same before/after answer. These can distort propagation and preservation in opposite directions.
5. **Unsound class laws or annotations.** Examples include all Windows descending from DOS, every white dwarf being white/hotter than the Sun, anatomy/treatment rules losing their scope, and contractions retaining the replacement class's derivation axioms. Ordinary non-symmetry also must not be confused with strict asymmetry: two people can teach each other. Fix the intended scope rather than treating an encoding that passes as proof of a true starting premise.

On the available new questions, two scope issues recur: aridity does not entail hot days/cold nights or exclude year-round warmth; and a rule about drugs acting on a pathogen does not classify every supportive/symptomatic treatment. A copied ribosome question still ends its chain with the previous host-cell reproduction conclusion. These findings are retained with the rewrite judgments.

## Fairness needed for the headline comparisons

The actual headline cards compare methods, models, operations, topics, knowledge forms, question types and reasoning families. They also condition on prior knowledge, familiarity, format and derivability. These are different comparisons with different matching requirements.

| Comparison | Hold fixed / report | Current concern |
|---|---|---|
| Methods on one model | Exact dataset version, edit information, eligible question IDs, prompt protocol, formats, edit order and evaluation checkpoint | Some methods receive extra fictional facts that others never see; saved step-zero baselines can also differ. |
| Knowledge forms | Operation and revision subtype, semantic question format, polarity, number of cases, reasoning family and chain depth; comparable prior-knowledge eligibility | Current headlines omit variants. Four ABox consequences and two rule types repeated on two cases still differ in reasoning diversity. |
| Operations | Common measurable parts and explicit meaning of success; shared entities/premises when claiming a paired contrast | Dev and many contractions have shorter layouts. Main belief-set revisions 0007/0008 now concern different facts from their nominal contraction pairs. An operation difference is not automatically a controlled causal contrast. |
| Models | Shared question intersection for matched claims; model-specific eligibility for conditional claims; prompt protocol | A model may know a different subset, and current Qwen/Smol runs use different prompting. Separate that from model ability. |
| Topics / familiarity | Operation, form, question mix and actual sample sizes within strata | Marginal or one-factor stratification can leave the other factors confounded. Small cells should remain descriptive. |
| Stored versus derived | Evidence for the conclusion itself, comparable question format and hop structure, current bridge checks | Corpus frequency is a proxy, not evidence of a model's internal retrieval/reasoning mechanism. Phrase conclusions as operational categories. |
| Preservation | Unaffected near/far targets and a common pre-edit answer baseline | A control entailed to change is not locality. Entropy/grammar and factual locality are different quantities. |

The major release gates are concrete:

* **Equal edit information.** The direct QA request drops `edit.states`, `edit.members` and extra statement clauses for FT/LoRA, standard locate-and-edit methods, SCR and IKE. LTI/LoCo read the full statement for their teacher/semantic generation. For example, identical capital QA training text can correspond to two fictional worlds with different currency targets. This blocks interpreting expansion method gaps as propagation differences. Decide whether all independent new facts are grouped edits, or whether fictional background is initialized equally before the focal edit. Whichever contract is chosen, verify every supplied component took. See the [code audit](v4_code_audit_2026-12-12.md) for production paths and a CPU reproduction.
* **Actually use matched variants in analysis.** `--sids_eval_formats all` produces by-format scores, but the current knowledge-form headline path intentionally excludes variants. The new variants alone therefore do not fix the headline comparison. Add an explicit matched-format analysis with common semantic question IDs; report unavailable formats/fallbacks. Count the two yes/no polarities as repeated probes of one fact, not two independent observations.
* **Freeze evaluation provenance.** Live records must not reinterpret historical saved scores. Freeze the dataset fingerprint, question/candidate signature, edit/eval formats, hint protocol, selected runs and judge configuration. Historical December 2–3 scores are not v4 scores. The compatibility-guard follow-up is tracked in the code audit.
* **Match eligibility and denominators.** In the selected historical runs, Smol LTI has 18 different default-filter eligibility decisions from FT-M despite sharing the same question IDs. Use a shared frozen baseline or the eligible intersection for a matched method claim. The new pre-edit gate is explicitly conditional on Qwen/Smol; freeze it before editor comparison and report the excluded/already-new fraction by form and format. It defines a selected benchmark population rather than all factual edits.
* **Respect dependence and missingness.** The existing record bootstrap is a good starting point. Keep all questions, variants and hint levels from one edit together in resampling; pair any contrast that truly uses the same edit/case. Do not treat 240 additional questions or thousands of variants as independent edits. Equal-weight means over available leaves can compare different composites: use common parts for a particular claim and show counts rather than interpreting a missing metric as zero.

One-factor “held fixed” views are useful diagnostics. They do not establish that a form caused the difference: form, reasoning family, lexical cues, answer type and evidence can still travel together. The strongest defensible claim is performance on this explicitly matched operational subset, with remaining differences reported.

## Verification and next pass

The review/dot/format/preservation changes pass **67 focused tests**: five standalone variant-review tests, ten backend review tests, one headline-preservation regression, 46 format/evaluation tests and five frontend tests. One initial invocation used the wrong module directory for `test_question_formats`; the corrected invocation passed all 46 tests. The full environment-dependent test suite was not claimed as passing.

Formal/model readiness is separate. At the audit checkpoint, the dated HermiT report had 620 stale entries and Z3 11; model audits also had stale or missing questions. Automatic schema/shape checks partly enforce older designs (including a 120-dev count in prose, whereas actual dev is 180). Reconcile validator/spec assumptions with the agreed design, regenerate formal inputs/reports and rerun the pre-edit audits only after the final question freeze. Do not label every obsolete validator complaint as a record defect, or a stored zero-failure report as current certification.

The remaining manual pass is over the not-yet-written questions and any edits to already-reviewed content. Apply only judgments whose item hashes still match, re-review changed record-level rules, refresh CODEX_FLAGS.md from the applied red marks, and then merge the completed dataset/review snapshots together so the author sees current dots.
