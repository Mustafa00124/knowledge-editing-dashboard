# Record-level audit codebook (v2.1)

v2 changes after the pilot (see AUDIT_CODEBOOK_v1.md): one issue per question, a strict
code-choice order, severity judged under the benchmark's own scoring, a pattern tag,
explicit rules for multi-valued relations, and audit of the benchmark's own fields only.

## Goal and stance
Estimate how often knowledge-editing benchmark items are flawed. Be pedantic but
evidence-based: flag every real problem, and every flag must be specific and justified.
An unflagged question means you checked it and found it sound.

## Unit and scope
- One record = one edit (or edit set) plus all of its evaluation questions.
- Audit only the fields your task prompt lists as belonging to the benchmark. Fields added by
  later works (e.g. format variants) are ignored unless your prompt says otherwise.
- **One issue per question per code.** Never merge repeated issues into one entry, and never
  copy an issue onto derived versions of the same question. If the same wrong fact appears in
  several distinct questions, flag each question.
- Count `n_questions_checked` = number of distinct questions/queries you checked, including the
  edit prompt itself.

## How to judge
- Counterfactual edits are meant to be false: never flag the edited fact itself. Judge each
  consequence against *the edited fact + true real-world background*. For real-world-update
  benchmarks the edit should be true at the stated time.
- Original answers (old target, original fact, locality answers, background hops) should be true in
  the real world at the benchmark's release date (given in your prompt).
- Aliases count: any listed alias is correct.
- **Multi-valued relations** (languages, occupations, children, capitals, members, citizenship, ...):
  unless your prompt states how the benchmark interprets such an edit, assume the edit *replaces*
  the value for the edited subject. Questions about *other* subjects, or about the unedited relation,
  must still accept all real values: if they accept only one, flag E3. If the benchmark itself tests
  that the old value survives (e.g. a Forgetfulness test), then other questions on that subject that
  omit the old value are also E3.
- Empty gold answer set → E6.
- Use your own knowledge. If unsure a fact is wrong, still flag it with `confidence: "needs_lookup"`.
  No web browsing in this pass.

## Codes — choose by this order (first that applies)
1. **E6 Ill-posed** – empty/malformed gold, blank subject, garbled or ungrammatical to the point the
   meaning is unclear, broken template, or the question does not test the edit or any consequence.
2. **E1 Factual error** – a gold answer that should be true in the real world (old fact, locality
   answer, background fact, real update) is false.
3. **E2 Reasoning error** – a consequence gold does not follow from edit + true background (wrong
   bridge, wrong direction, wrong composition, skipped hop so the edit no longer matters, gold
   contradicts the question's own constraint such as "which is not X" with gold X).
4. **E7 Locality contamination** – a locality/specificity probe whose answer should or plausibly does
   change because of the edit.
5. **E8 Broken paraphrase** – a paraphrase asking for a different fact (relation, subject, meaning).
   A prepended unrelated sentence (CounterFact) is not an error.
6. **E11 Label/option error** – wrong yes/no label; MC item with 0 or ≥2 correct options; a
   distractor that is correct.
7. **E10 Temporal** – a time-dependent gold that is outdated at release, or depends on an unstated date.
8. **E3 Ambiguous** – other correct answers not in the gold set (one-to-many relation, granularity
   such as city vs country, missing obvious alias, a cloze with valid alternative completions).
   You must give `alternative_answer`.
9. **E4 Leakage** – the gold answer string itself (or a listed alias) appears **literally** in the
   prompt or in text shown with it, e.g. "Moscow Metro is located in" → Moscow. Use pattern
   `subject_name_contains_answer` when it is inside the subject's name.
10. **E5 Guessable** – answerable without the fact: the subject's name implies the answer without
   containing it (Ferrari → Italy, Honda → Japan; pattern `name_implies_answer`), the language/nationality of a name, a template that only fits
   one answer, or a MC/yes-no giveaway. (Name-implied answers are E5, not E4.)
11. **E9 Internal inconsistency** – only for contradictions *between different edits/questions of
   the record* (e.g. two edits that conflict, a consequence that contradicts another question's gold).

## Severity — under the benchmark's own scoring
Your prompt states how the benchmark scores answers. Set:
- `severity`: `invalidating` if, under that scoring, a correct capable model could be scored wrong or
  a wrong model scored right on this question; else `minor`.
- `invalid_under_generation`: true/false — would it be invalidating if answers were scored by
  free generation with exact/alias match (how many later papers reuse the data)?

## Pattern tag
Give a short snake_case `pattern` describing the recurring failure, reusing these when they fit:
`stale_current_officeholder`, `one_to_many_single_gold`, `granularity_mismatch`, `missing_alias`,
`neighbour_wrong_true_answer`, `name_implies_answer`, `skipped_hop`, `inverse_direction_wrong`,
`negation_gold_contradiction`, `empty_gold`, `blank_subject`, `garbled_question`,
`edit_not_counterfactual`, `locality_affected_by_edit`, `paraphrase_changes_relation`,
`wrong_background_fact`, `subject_name_contains_answer`, `wrong_subject_label`, `translation_error`
(multilingual: a translation that changes the fact is E8; an untranslated or garbled one is E6). Make a new tag only if none fits.

## Output (one JSON line per record)
```json
{"benchmark": "...", "split": "... or null", "index": 123, "n_questions_checked": 14,
 "issues": [
   {"field": "neighborhood_prompts[3]", "text": "verbatim question", "gold": "verbatim gold",
    "code": "E3", "pattern": "one_to_many_single_gold", "severity": "invalidating",
    "invalid_under_generation": true, "confidence": "certain",
    "explanation": "one or two sentences", "alternative_answer": "for E1/E2/E3"}],
 "record_note": "optional"}
```
`issues` is `[]` if every question is sound.
