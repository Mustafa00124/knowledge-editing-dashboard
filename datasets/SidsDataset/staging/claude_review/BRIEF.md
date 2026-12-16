# Claude review of Sid's Dataset records (2026-12-13, updated 2026-12-14)

You are filling the **Claude** review dots on the dashboard: one green, orange or red
mark per item of each record. Project root: /AAIL/msiddiqui146/knowledge-editing,
dataset at datasets/SidsDataset (run commands from there).

## What the dataset is

A knowledge-editing benchmark. Each record is one edit to a model's
knowledge plus questions that test it. Three operations (say these words in
comments; the ids use the old names):
- **revision** (`replace` in ids): a stored fact is replaced by a
  counterfactual one. Deliberately false edits are the point: never flag an
  edit for being untrue.
- **expansion** (`insert`): a new fact about made-up things is added; the
  original answer is null (unknown before the edit).
- **contraction** (`delete`): the revision's original fact is removed;
  every question expects "I don't know" afterwards (new_answer null).

Boxes: ABox (a fact about an individual), TBox (a class rule), RBox (a
relation property). Each record has direct / functional / contextual /
paraphrase / cross_lingual / propositional / derived (reasoning) /
unrelated_near / unrelated_far questions. Derived questions carry a `chain`
(the reasoning from the edit to the answer). Many questions have
`variants` in other question modalities (open, choice, yes_no); each
variant is its own review item (`derived[2]@yes_no`, `@yes_no2` for the
second yes/no).

**Question modalities (2026-12-13/14).** Three modalities: open, choice
(options in the question), yes_no. True/false is only the propositional
questions' wording, never a variant. Most questions now carry variants:
an open question has a choice version and yes/no versions, a choice
question yes/no versions, a yes/no question a choice (and sometimes open)
version. Open versions exist only where there is one right answer. Yes/no
polarity: "new" asks about the new value (revision: no -> yes; expansion:
None -> yes; contraction: no -> None), "old" about the old value
(revision: yes -> no; contraction: yes -> None; expansion: a wrong value,
None -> no). On revision and contraction the direct question has only
the "new" yes/no (the functional question already asks the old value).
Unrelated questions' variants carry `reference` instead of answers, with
polarity "true" (asks the right answer, reference yes) or "false" (asks a
wrong value, reference no). Cross-lingual variants are written in their
own language (是/否, Sí/No).

**Main TBox and RBox expansion (insert 0009 to 0020, 2026-12-14)** has
two cases under one rule: derived[0] and [1] apply two reasoning steps to
the first case, [2] and [3] the same steps to the second. All invented
facts are stated in the edit. A case must not assert a real relation
between two real things.

Background reading (skim once, do not study): datasets/SidsDataset/SPEC.md
sections on the three operations, TEMPLATES.md sections 2 to 4.

## The two whole-record rules

Run `python3 -c "import sys;sys.path.insert(0,'.');import criteria as C;import json;print(json.dumps(C.MANUAL['rules'],indent=1))"`
once and read both rules (`clear-and-sensible`, `serves-the-purpose`).

## What to check on each question item

Follow [the shared thresholds](../../CRITERIA.md#review-colors) for every rule, question and variant.
Mark **green** when acceptable. Mark **orange** for a concrete interpretation
or design risk where the key remains defensible. Mark **red** for a mistake
that needs fixing. A weak distractor can be orange. Two valid answers on a
single-answer question are red.

- One fair answer: the expected answer (original_answer before the edit,
  new_answer after) is the obvious one, and no other option is also right.
- After the edit, the expected answer really follows from the edit plus
  ordinary world knowledge (read the chain). For contraction: the answer
  really depended on the removed fact, so "I don't know" is right after it.
- Distractor options stay false after the edit.
- The question does not give its own answer away, and does not assume the
  answer in its wording.
- Translations (cross_lingual) ask the same thing as the direct question.
- Propositional: the true/false values are right given the side fact.
- Variants ask the same thing as their question; their yes/no answers
  match their polarity.
- Contextual (BUILD_RULES section 9): one true sentence of 8 to 22 words before the direct
  question. On revision and contraction records it mentions the OLD answer on purpose (a
  distractor) but never the subject, so it does not state the old fact itself. On expansion
  records it is a neutral topic sentence that neither names nor points at the new answer. Naming a wrong option there is fine (a distractor); only naming or pointing at the NEW answer is a problem.
- Unrelated near/far: the answer is not changed by the edit.

**Do not be pedantic.** Mark red only a real mistake that we would need
to fix: a wrong or ambiguous expected answer, a distractor that is also
right, a variant that asks something different or has the wrong yes/no
answer, a translation that changes the question, a question that gives
its answer away, a contradiction with well-known facts that the record
did not intend. Style preferences, slightly awkward but clear wording,
and minor nits are green.

Orange and red marks need a short comment explaining the concern.
Use `"state": "red", "kind": "angle"` for orange and
`"state": "red", "kind": "problem"` for red. Do not
flag pedantic real-world caveats that do not change the answer for a
model trained before 2025, and do not flag the deliberate counterfactual.

Judge independently: do **not** read Codex's or anyone else's marks or
reviews/CODEX_FLAGS.md before marking.

## How to work

1. `python3 staging/claude_review/pending.py list <your topics>` lists
   records with pending items.
2. For each record: `python3 staging/claude_review/pending.py show RECORD`
   prints the record and its PENDING ITEMS. Mark every pending item.
3. Write the record's marks as a JSON list to your own file
   `staging/claude_review/marks_<your name>.json`:
   `[{"record": "...", "item": "derived[2]", "reviewer": "claude", "state": "green"}, {"record": "...", "item": "direct", "reviewer": "claude", "state": "red", "kind": "problem", "comment": "..."}]`
   and apply it with `python3 criteria.py --mark-file staging/claude_review/marks_<your name>.json`
   (one record or a few at a time; the command is safe alongside others).
4. Never edit records, formal files or anything else. Only marks.
5. Do revision records first, then contraction, then expansion; dev
   records (ids ending d101 etc.) last.
6. Use your own marks file only, apply marks after every record or few
   records (so progress is saved if you stop), and keep going until
   `pending.py list <your topics>` prints nothing.

When done (or if you stop), report: records reviewed, items marked, and
list red problems and orange concerns separately as `record item: comment`.

## Addendum 2026-12-16: refresh of stale marks

The records changed after the earlier pass, so many Claude marks are stale
(blurred on the dashboard). `pending.py` lists stale and unmarked items alike;
re-judge each one from the current record, as if fresh.

**Rules must be true, not just typical (user ruling 2026-12-16).** What the
models know does not matter; what matters is that every rule a reasoning
chain uses is true in the real world. If a rule has well-known real
exceptions, so that the expected new answer does not actually follow from
the edit, mark it red. Example: "every central bank is controlled only by
the state" is false (the Swiss National Bank, the National Bank of Belgium
and the Bank of Greece are listed with private shareholders), so "Barclays
is a central bank, so the state controls Barclays" does not follow.
Exceptions that are obscure or only technical stay green.
