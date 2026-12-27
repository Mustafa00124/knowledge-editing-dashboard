# Main experiment analysis plan

Which kinds of questions do parameter edits solve, and where do they fail even when the same model can use the edit in context?

Start with the 400 main test records across revision and expansion, all three boxes, and native thinking off. Compare LoCo, LoRA, FT, ROME and AlphaEdit with the same model given the edited statement in its prompt. The dataset supplies the gold answers. In-context performance is a reference for what the model can do with explicit help. It can also fall below parameter editing.

## Eight scenarios for the same question

Each row describes one question under one parameter edit. **Pre** means the unedited model gave an accepted original answer. **Context** means the unedited model gave an accepted new answer with the edited statement supplied. **Parameter** means the edited model gave an accepted new answer without that statement. A minus means a judged incorrect response.

| ID | Pre | Context | Parameter | Interpretation to investigate |
|---|:---:|:---:|:---:|---|
| S1 | + | + | + | The model answered correctly before the edit and succeeds with either way of supplying the change. |
| **S2** | + | + | − | **Strongest evidence of a parameter-editing failure.** The model demonstrated both prior competence and the ability to apply the change in context. |
| S3 | + | − | − | Both approaches fail despite prior success. Check conflict with existing knowledge, instruction following and reasoning under the new rule. |
| S4 | − | + | − | Explicit context enables the new answer despite prior difficulty. Check missing background knowledge and whether the edit was acquired. |
| S5 | − | − | − | Persistent difficulty. Inspect side facts, reasoning, ambiguity and scoring before attributing this to model capacity. |
| S6 | + | − | + | Parameter editing succeeds where the explicit instruction fails. Inspect resistance to the contextual premise. |
| S7 | − | + | + | Both approaches give the new answer despite prior failure. Check whether the model already gave that answer. |
| S8 | − | − | + | Only parameter editing gives the new answer. Check prior target matches, answer bias and genuine improvement. |

Keep these IDs fixed across reports. A single record can contribute to several scenarios. A direct question can be S1 while a consequence of the same edit is S2.

## Construct matched observations

1. Match model, dataset version, record ID, question key including variant and language, evaluation format, hint condition and thinking mode. Attach method, edit format and seed. Verify the question and gold agree across runs after accounting for the supplied statement. Compare plain questions first. Match bridge, rule and combined hints separately, checking the actual premises supplied.
2. Use the parameter run's step 0 for Pre and its post-edit evaluation for Parameter. Use the in-context run's post-instruction evaluation for Context. Cross-check both unedited baselines and flag disagreements. Read original versus new verdicts explicitly. A step-0 success score against the **new** target does not establish prior correctness. Use the reviewed model audit for side facts and investigate judgment discrepancies.
3. Track **already target** separately whenever the pre-edit response matches any accepted new answer. Show the raw scenario distribution and repeat after removing those matches. Flag overlapping original and new gold for review. A correct response that was already present cannot demonstrate acquisition.
4. Require three scorable judgments for S1–S8. Count missing outputs, unmatched prompts and unclear judgments separately. Where expansion lacks a defined original gold, report the four Context × Parameter outcomes, split by prior target match. An explicit gold of “unknown” is scorable. A missing gold is not.
5. Keep questions with competing possible worlds in a separate change and world-consistency analysis. For determinate questions, respect accepted alternatives and required answer sets. Report unrelated near/far questions separately as preservation of the model's own pre-edit response.

## Separate acquisition from propagation

Use the **same record, model, method, edit format and edit checkpoint**. For each eligible consequence, pair its outcome with the plain direct question in the format used to edit. Prefer a direct probe with a changed target that the model did not already give. Also check transfer to the other direct formats and the paraphrase. Flag disagreement across formats.

| Direct edited fact | Consequence | Diagnosis |
|---|---|---|
| Correct | Correct | Acquisition and propagation observed |
| Incorrect | Incorrect | Acquisition failure on the direct probe. Propagation cannot be isolated. |
| Correct | Incorrect | Propagation failure despite direct recall |
| Incorrect | Correct | Consequence succeeds without demonstrated direct recall. Check shortcuts, guessing and format sensitivity. |

Apply this table first to S2 consequences, then to every eligible scenario. For example, if a model recalls a new role assertion but misses a role-chain consequence it answered correctly before editing and with the edit in context, count **S2 with propagation failure**. If direct recall also fails, count **S2 with acquisition failure**. Keep missing, unclear or already-target direct probes unclassified and report their counts.

Count acquisition once per record and edit, regardless of the number of consequences. Count propagation per eligible reasoning question conditional on successful direct recall. Report paraphrase, contextual distraction and cross-lingual failures as transfer problems separately from logical consequences. Compare failures with the audit's premise and rule checks, then measure which failures disappear with each hint.

## Map question families to scenarios

Build two linked tables, one for the **edited assertion or axiom** and one for the **question asked**. Cross them to find which consequences are difficult for each kind of edit. Use the dataset's [terminology](../datasets/SidsDataset/SPEC.md). Verify the edit subtype against the edited fact or rule, especially where the record lacks a subtype. The axiom used in a derivation can differ from the edited axiom.

| Grouping | Breakdowns |
|---|---|
| Edited knowledge | ABox concept vs role assertions, TBox subsumption, existential, universal and equivalence, RBox role chains and other role axioms by subtype |
| Question | Direct, functional, paraphrase, contextual, cross-lingual by language, propositional by connective, DL reasoning by derivation, inference direction and hops |
| Experimental condition | Revision vs expansion, model, method, edit format, evaluation format, hint level, topic and answer polarity |

For every group, show record and question counts, S1–S8 percentages, the most frequent scenario, and the acquisition/propagation split among S2 failures. Plot a heatmap with groups as rows and scenarios as columns. Show both **how often a group lands in S2** and **how much it contributes to all S2 failures**. Compare each group's share with its prevalence in the eligible sample. Role assertions concentrating in S1, concept assertions in S2 or role axioms in S3 are hypotheses to test.

## Headline metrics and checks

- **Raw success** is the fraction of judged parameter responses matching the new gold.
- **Non-target success** restricts that denominator to questions with a judged pre-edit response that did not match the new gold.
- **Conditional success** further requires correct Pre and Context. Compute S1 / (S1 + S2) within the non-target subset. Report the complementary S2 rate and the fraction of questions retained.
- **Acquisition failure rate** is the fraction of eligible direct probes missed. **Propagation failure rate** is the fraction of eligible consequences missed among edits with successful direct recall. Report both overall and for the conditional analysis, with explicit denominators.
- **Paired comparison** contrasts context-only wins (S2 + S4) with parameter-only wins (S6 + S8) on the same non-target questions. Inspect examples in both directions.

Report counts alongside rates. Use matched records for edit-format comparisons because open editing has narrower coverage. Show pooled question counts and record-weighted rates separately. For uncertainty, bootstrap whole records, keeping all paired observations together. Avoid counting one shared in-context response as independent evidence across methods. Review representative failures and counterexamples before assigning causes. Publish coverage and exclusions alongside the heatmaps.
