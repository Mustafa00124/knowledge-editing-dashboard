# Revision fix: a fair comparison across concept, role, TBox and RBox edits

Branch `revision-fairness`, started 2026-12-06. Scope: the main split's base
revision records (`records/*/replace/`, `revision: base`): 30 concept, 30 role,
60 TBox and 60 RBox records. Belief set records (premise revision) and the dev
split (frozen, used for tuning) are out of scope. Expansion comes later.

## Why

The forms differ in how their reasoning questions are asked, not only in what
the edit's structure implies, so reasoning scores could not be compared across
forms (see ISSUES.md, "Revision rule records" and "To fix before the next
run"). Measured on the main split, revision, concept and relational questions:

| Form | Questions | Yes/no (yes) | Yes/no (no) | Choice, 2 | Choice, 3+ | Open |
|---|---|---|---|---|---|---|
| Concept | 120 (4 per record) | 0 | 0 | 42 | 70 | 8 |
| Role | 120 (4 per record) | 7 | 0 | 14 | 62 | 37 |
| TBox | 120 (2 per record) | 14 | 0 | 45 | 58 | 3 |
| RBox | 120 (2 per record) | 120 | 0 | 0 | 0 | 0 |

Before the edit, the unedited Qwen3-4B and SmolLM3-3B already give the new
answer on 23% of yes/no reasoning answers, 18% of choice and 5% of open ones.

## Design (agreed 2026-12-06, revised the same day)

1. **Groups.** *Description logic entailment* = concept and relational
   questions: where the forms differ, and what the form comparison uses.
   *Logical entailment* = propositional questions: ABox only, its own type,
   not part of the form comparison and not added to TBox or RBox. Premise
   revision stays its own type (belief set records only).
2. **A matched core on every form.** Every base revision record has three
   *derived* description logic entailment questions (stored premises,
   unstored conclusion): **1 yes/no, 1 choice (3 options), 1 open.** Yes/no
   answers are balanced: half the records of each form (and per topic, within
   1) expect "yes", half "no". The form comparison is made on this core.
3. **ABox keeps a stored question.** Concept and role records add a fourth
   question whose conclusion is stored (written often), in open format, so
   stored and derived compare open to open. Stored vs derived is studied
   within ABox; TBox and RBox have no stored question.
4. **Open questions need more than two plausible answers.** An edit on a
   binary property ("warm- or cold-blooded", "before or after") asks its open
   question about a further consequence with many values; if there is none,
   the record is replaced.
5. **RBox concessions** (its edits only add facts, so):
   - A "no" comes from a stored one-way property of the target relation
     ("Io orbits Jupiter" + orbits ⊑ more massive than → "Is Jupiter more
     massive than Io?" no) or, failing that, an "only" / "without" wording
     ("Is the adrenal gland the only organ that produces adrenaline?" no).
     Analysis reports yes/no with and without these.
   - Open answers may be a set ("Name an animal that zebras prey on": any
     predator of zebras), scored against the listed set: the evaluator gets
     a list of accepted answers.
   - A choice question's original answer may be "none of them"; its wrong
     options must not be right under the new rule.
6. **Pre-edit gate.** A question is kept only if the unedited edited models
   (Qwen3-4B, SmolLM3-3B) do not already give its new answer before the edit.
   Strictest for yes/no: both models must give the old answer. The audit
   models are reported as a warning. Two yes/no candidates are written per
   record so a failing one can be swapped.

## Work

| Form | Records | Questions | Kept as is | Rewrite | Write new |
|---|---|---|---|---|---|
| Concept | 30 | 120 (4 per record) | 51 | 69 | 0 |
| Role | 30 | 120 (4 per record) | 75 | 45 | 0 |
| TBox | 60 | 180 (3 per record) | 75 | 45 | 60 |
| RBox | 60 | 180 (3 per record) | 60 | 60 | 60 |
| Total | 180 | 600 | 261 | 219 | 120 |

Steps:

1. Spec: the slot rule, per-form examples and the gate in TEMPLATES.md; Rule 9
   in CRITERIA.md and criteria.py follow it.
2. Write a few records per form for review, then the rest (written by hand,
   not by subagents).
3. Formal encodings and derivation checks, validator, criteria.
4. Pre-edit audit of the new questions (GPU); replace what fails the gate.
5. Rename the groups in the dashboard and the results (Description logic
   entailment, Logical entailment).
6. Evaluator: accepted-answer sets for set-valued open answers.
7. Rerun the revision evaluation: every method, both models, every record.
