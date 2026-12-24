# Revision fix: a fair comparison across concept, role, TBox and RBox edits

Branch `revision-fairness`, started 2026-12-06. Scope: the main split's base
revision records (`records/*/replace/`, `revision: base`): 30 concept, 30 role,
60 TBox and 60 RBox records. Belief set records (premise revision) and the dev
split (frozen, used for tuning) are out of scope. Expansion comes later.

## Why

The forms differ in how their reasoning questions are asked, not only in what
the edit's structure implies, so reasoning scores could not be compared across
forms (see [the archived findings](../../../ISSUES_ARCHIVE.md), "Revision rule records" and "To fix before the next
run"). Measured on the main split, revision, concept and relational questions:

| Form | Questions | Yes/no (yes) | Yes/no (no) | Choice, 2 | Choice, 3+ | Open |
|---|---|---|---|---|---|---|
| Concept | 120 (4 per record) | 0 | 0 | 42 | 70 | 8 |
| Role | 120 (4 per record) | 7 | 0 | 14 | 62 | 37 |
| TBox | 120 (2 per record) | 14 | 0 | 45 | 58 | 3 |
| RBox | 120 (2 per record) | 120 | 0 | 0 | 0 | 0 |

Before the edit, the unedited Qwen3-4B and SmolLM3-3B already give the new
answer on 23% of yes/no reasoning answers, 18% of choice and 5% of open ones.

## Design, revised 2026-12-12 (replaces the core below)

Question formats are now tagged on every question, and any question can carry
variants in other formats (README, Question formats), so format is held
fixed by asking every question in every format it allows rather than by a
mixed core. Decisions (user, 2026-12-12):

1. **ABox records are not changed** (reversed 2026-12-13 for variants: see below).
2. **Four reasoning questions on every TBox and RBox base revision record**,
   matching ABox: the two each record had, and the same two reasoning types
   applied to a second stored case (a second member of the edited class, a
   second pair of the edited relation). The four ask whether the edited rule
   reaches more than one case.
3. **Open by default, multiple choice where open has no single answer** (a
   relation with many values, a binary property). A choice question lists its
   options in the prompt and in `options`; one whose pre-edit answer is none
   of the options offers "None of them".
4. **Variants in the other formats** on every reasoning question: a choice
   version of an open question, and yes/no in both polarities (new: no before,
   yes after; old: yes before, no after; RBox's old one asks with "never" or
   "only"). This replaces the all-"yes" RBox yes/no questions: yes/no is now
   only a variant, balanced by construction.
5. **The RBox paraphrase is multiple choice**, its open wording kept as a
   variant.
6. The pre-edit gate (item 6 below) still applies to the new questions.

Written by `staging/rule_reasoning.py` (hand-written text per record).

**As built (2026-12-12).** All 120 TBox and RBox base revision records
(`replace`, 0009 to 0020 per topic) have four reasoning questions, encoded in
`owl/formal` with HermiT agreeing on every pre and post answer. Notes:
- The script rebuilds each record from its committed version, so reruns
  are safe; `--draft` writes records whose only gap is unfetched counts.
- RBox defaults are mostly choice with "None of them" (the old answer):
  open would have no single answer for a relation with several values.
- Distractors are checked against the edited rule plus real facts
  (transitivity, symmetry), e.g. no ancestor offered as a non-father.
- Total orders (physics 0017, 0019: mass comparisons) use order-style
  choices ("Each is more massive than the other").
- Second cases were changed where the edit clashed with a firm fact:
  people 0017 uses John Paul II / John Paul I (the Francis pair shares a
  functional slot), physics 0015 uses Phobos / Mars.
- Second-case conclusions are unwritten: the script stops on any new fact
  whose exact phrase has 5 or more Dolma hits. Swapped for that: neon to
  radon, sodium to caesium to francium (chemistry 0009, 0010), Germany to
  Hungary (history 0009, "on the losing side of the Second World War"),
  Japan to Slovakia (history 0011), Lagos to Almaty (geography 0020). One
  written exception, said in the record notes: "Slovakia signed the
  Tripartite Pact" (6 hits; every Axis signatory's signing is written, and
  Slovakia acceded in Berlin, so the city question stays unambiguous).
  Stored tags are not an option here: R6 wants derived questions tagged
  derived.
- Technology 0011's path answers are labelled ("docs/notes.txt (with a
  forward slash)"): `norm()` strips slashes, so the bare paths graded as the
  same answer (R6 flagged q1 at HEAD too); the formal file now has two path
  entities.
- Review flags on the new text were fixed: biology 0014 keeps "against the
  pathogen" in q1/q3, biology 0010 q1's chain and fact now match its
  ribosome question, biology 0018's paraphrase no longer implies one
  producing organ per hormone. Left: geography 0010 q1/q3 (the catalogue's
  "arid places have hot days and cold nights", hot deserts only by
  CONCEPTS.md; a spec question) and pre-existing locality flags.
- Not done: the TBox paraphrase is left as it was; the direct question has
  no format variants yet; the pre-edit audit has not been run on the new
  questions (needs the GPU).

## ABox variants (2026-12-13)

The user asked for the same modality variants on the ABox base revision
records, and to call the answer type the question **modality** in prose and
the dashboard (the data keeps `format`). `staging/abox_variants.py` writes
them from hand-written `staging/abox_variants/<topic>.py`, by the TBox/RBox
rule: 319 of the 320 ABox reasoning questions, 695 variants. Belief set
records' joint question ("is it true both that A and that B?") gets a
two-way choice version (both true / at least one false), built from its
wording; a yes/no question elsewhere gets a choice version with "None of
them" for the pre-edit answer (geography 0006, history 0004 q0, physics
0004 q3, 0006 q3), and an open one where it has a single answer (geography
0006 q2).

- history 0006 q3 has no variants: its answer is the same before and after
  the edit (Saint Helena and Tahiti are both in the Western Hemisphere), so
  there is no polarity to vary. The question itself is worth a look.
- finance 0002 and 0003 q2 are tagged open but list their three options in
  the prompt; they get yes/no variants only. Retagging them as choice is a
  spec question.
- Not run: the pre-edit audit on the new variants (GPU).

## Design (agreed 2026-12-06, revised the same day; superseded 2026-12-12)

1. **Groups.** *Description logic entailment* = concept and relational
   questions: where the forms differ, and what the form comparison uses.
   *Logical entailment* = propositional questions: its own type, not part of
   the form comparison. Premise revision stays its own type (belief set
   records only).
2. **A matched core on every form.** Every base revision record has three
   *derived* description logic entailment questions (stored premises,
   unstored conclusion): **1 yes/no, 1 choice (3 options), 1 open.** Yes/no
   answers need not be balanced: RBox ones mostly expect "yes" (each edit is
   evaluated on its own, so a dataset-level bias is invisible to the model;
   what matters is that the models have no yes/no bias of their own). The
   form comparison is made on this core.
3. **ABox keeps a stored question.** Concept and role records add a fourth
   question whose conclusion is stored (written often), in open format, so
   stored and derived compare open to open. Stored vs derived is studied
   within ABox. TBox may get one where it is easy; RBox has none for now
   (only 18 of 60 RBox edits allow one; to be decided later).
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

## Same question types on every form (done 2026-12-06)

Before the DL entailment work, every TBox and RBox base revision record
(60 + 60) got the question types ABox records already had, written by the
ABox rules (staging/add_rule_queries.py, text in staging/rule_queries/):

- **Contextual**: one sentence, 8 to 22 words, before the direct question.
  TBox: mentions the direct question's original answer, not the subject or
  the new answer (`old_answer`; `topic` when the answer is yes/no). RBox: an
  ordinary instance of the relation (`relation`).
- **Cross-lingual**: the direct question in Chinese and Spanish.
- **Propositional** (logical entailment): not, and, or over the edit, with a
  true and a false side fact, polarity by record number (BUILD_RULES 3g).
- **RBox paraphrase is open**, not yes/no: "In terms of direction, what kind
  of relation is 'orbits'?" (symmetry), "Which relation is 'X' the inverse
  of?", "'X' is a subproperty of which broader relation?", and a written
  question for chains.

Not yet done for these: side-fact checks, and the pre-edit audit.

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
