# Common issues in Sid’s Dataset

Use this checklist when writing or reviewing records. Track unfinished work in [ISSUES.md](ISSUES.md). The [archive](ISSUES_ARCHIVE.md) preserves earlier examples and measurements.

**When to fix and when to keep.** Fix errors that change the answer, expose it or bypass the intended reasoning. If an exception is remote and the intended reading is sound, keep the question and add a **Caveat** explaining the assumption and when another answer would be fair. Use judgment. A caveat cannot rescue a wrong gold answer. Follow the [review colors](CRITERIA.md#review-colors) and count orange concerns separately from red errors.

## Facts and reasoning

| Common issue | How to handle it |
|---|---|
| A factual claim is wrong | Check the original fact, premises and real-world background. Correct accidental errors and update the evidence. Preserve intentional counterfactual edits and fictional expansion facts. |
| A premise or rule has exceptions | Try a counterexample. If an ordinary case breaks the inference, narrow the scope or change the example. If only a technical exception remains, explain it in a Caveat. |
| A reasoning question repeats the direct, paraphrase or functional question | Replace it. Ask what **else** follows from the edit. Reversing the same pair or changing the wording does not suffice. |
| Reasoning questions are too similar | Compare the steps and conclusions side by side. Aim for distinct inferences. A little overlap between two questions is acceptable if each adds something. Changing names alone is insufficient. |
| The answer does not depend on the edit | Remove the edited fact or rule and try again. For an extended question, also remove the extra premise. If the same answer still follows, redesign the question or bridge. |
| Common sense or prior knowledge bypasses the intended reasoning | Try to answer using everyday knowledge, word associations or elimination. Even when the edit is necessary, a model may skip a step. For example, after learning that a fictional museum is in Paris, a model may know Paris is in Europe without going through France. Rewrite the question if a shortcut defeats the intended test. Check pre-edit answers too, but a pre-edit miss cannot rule out a shortcut after editing. |
| The displayed chain skips a step | Read the chain in the frontend. Include every necessary premise, the edited fact, the rule used, intermediate conclusions and the final answer. Check it against the formal proof. Keep unstated background facts in prior checks, outside the prompt. |

## Questions and gold answers

| Common issue | How to handle it |
|---|---|
| Context leaks the answer | Read the contextual sentence by itself. Replace it if it supplies a premise, names the answer or points to the correct choice. Keep the underlying question identical to the direct version. |
| Any question gives the answer away | Check the stem, names, examples, translations, options and distractors. Remove clues that let a model succeed without the intended knowledge. Check every variant separately. |
| A near-unrelated question is affected by the edit | Keep the topic close but choose an independent fact. Trace the edited relation, entities and premises. The answer should stay stable after the edit. Compare model responses with their own pre-edit responses. |
| Wording allows multiple readings | Specify scope, time, quantifiers and whether the question asks what is possible or what must follow. Rewrite if reasonable readings give different answers. |
| Gold answers are incomplete | Include every defensible answer under the stated scope. Distinguish alternatives where any one is enough from a list where **all** are required. Accept equivalent names and list orders. Narrow an unwieldy set. |
| The old answer still passes | For a question meant to change, test the original response against the new gold and aliases. If it can still earn full credit, redesign the question. For example, if a list grows from A to A and B, require both. A alone must fail. Do not delete a valid member to force a change. |

## Yes/no answer bias

- **One answer always wins.** Count Yes and No golds separately by operation, box, question type and language. Check canonical prompts and variants separately. Report how well always answering Yes or always answering No would score.
- **A model defaults to Yes or No.** Compare its Yes rate before and after editing, split by expected answer. Report accuracy on each polarity and the share of pairs answered correctly on both. A rise in Yes responses alone can look like successful editing.
- **Write matched pairs.** Where possible, ask two natural questions about the same inference with opposite golds. Verify both against the same facts. A missing fact is not enough to justify No. Avoid making negation or awkward wording a clue. Evaluate both forms and keep reverse yes/no forms out of edit training.

## Fair comparisons

- **Missing modalities.** Aim for open, MCQ and yes/no on every eligible question. Try a bounded list of up to three answers before dropping open. Keep fewer formats only when an open question cannot preserve the inference and a clear gold. Record the reason. Check equivalent meaning and correct polarity across variants.
- **Other answer shortcuts.** Check choice positions and whether the same semantic answer always wins even when wording is reversed. Include cases where the shortcut fails.
- **Uneven question mix.** Compare proportions by operation and box for axiom type, inference rule, depth, modality and polarity. Aim for comparable coverage. Exact matching is unnecessary. Explain material differences and compare matched subsets when the mix could drive the result.

## Model audits

1. **Check the prerequisites.** Audit each model on the unstated premises and reasoning rules the question requires. Aim for all three models to know them. Investigate widespread misses for factual, wording or difficulty problems. An occasional miss by one model need not disqualify the record.
2. **Check for the new answer before editing.** This is the main concern. Score each model’s pre-edit response against the full post-edit gold for that exact question and format. Check for leaks, guessing and independent routes to the answer. Rewrite systematic shortcuts.
3. **Keep the analysis interpretable.** For non-target results, exclude model–question–format cases that already earned post-edit credit. Separately flag missing prerequisites and report a breakdown restricted to models that knew them. Report the remaining sample sizes by group. Missing audit data stays unknown.
4. **Refresh after changes.** Recheck affected prompts, answers and premises. State which models and formats still need an audit.

## Repository and agent handoffs

- **Stale notes or evidence.** Update the record, variants, chains, checks, formal encoding and evidence together. Preserve superseded evidence with its record ID, date, source and reason for replacement. Link to the archived version or commit. Remove obsolete claims from current notes.
- **Stale verification.** Run the relevant validators and reasoner on the final files. Check the rendered record. Revisit stale review marks. Record any checks that failed or were skipped.
- **Work stranded in a worktree.** List the agent branches and worktrees. Inspect committed and uncommitted changes, reconcile overlaps and verify the intended files on the destination branch. When a push is requested, verify the remote commit. Record anything still awaiting integration.
- **Partial work reported as complete.** Mark it **Partial**, **Blocked** or **Pending verification** in [ISSUES.md](ISSUES.md) and the handoff. Give the affected IDs, completed scope, remaining work, reason and next check. Include the branch or path when work is outside the main checkout.
