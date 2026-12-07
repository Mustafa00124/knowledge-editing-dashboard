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

## Design (agreed 2026-12-06)

1. **Groups.** *Description logic entailment* = concept and relational
   questions: where the forms differ, and what the form comparison uses.
   *Logical entailment* = propositional questions: ABox only, its own type,
   not part of the form comparison (it applies sentence logic the same way to
   every form, so it says nothing about their structural differences). Premise
   revision stays its own type (belief set records only).
2. **Same count and format on every form.** Every base revision record has 4
   description logic entailment questions: **1 yes/no, 1 choice (3 options), 2
   open.** Yes/no answers are balanced: half the records of each form (and
   per topic, within 1) expect "yes", half "no".
3. **Open questions have one determinate answer.** No question that a binary
   property turns into a two-way choice without options ("Is it warm-blooded or
   cold-blooded?" stays binary); RBox open questions must pin down a single
   answer or be scored against a known set.
4. **Pre-edit gate.** A question is kept only if the unedited edited models
   (Qwen3-4B, SmolLM3-3B) do not already give its new answer before the edit.
   Strictest for yes/no: both models must give the old answer. The audit
   models are reported as a warning. Two yes/no candidates are written per
   record so a failing one can be swapped.
5. **No propositional questions on TBox or RBox records.**

## Work

| Form | Records | Kept as is | Rewrite (format) | Write new |
|---|---|---|---|---|
| Concept | 30 | 36 | 84 | 0 |
| Role | 30 | 61 | 59 | 0 |
| TBox | 60 | 76 | 44 | 120 |
| RBox | 60 | 60 | 60 | 120 |
| Total | 180 | 233 | 247 | 240 |

Steps:

1. Spec: the slot rule, per-form examples and the gate in TEMPLATES.md; Rule 9
   in CRITERIA.md and criteria.py follow it.
2. Write a few records per form for review, then the rest (written by hand,
   not by subagents).
3. Formal encodings and derivation checks, validator, criteria.
4. Pre-edit audit of the new questions (GPU); replace what fails the gate.
5. Rename the groups in the dashboard and the results (Description logic
   entailment, Logical entailment).
6. Rerun the revision evaluation: every method, both models, every record.
