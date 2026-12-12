# V4 code audit, 12 December 2026

Audit base: `8951fe99` on `revision-fairness`. The revised design was read
from the active worktree's uncommitted `datasets/SidsDataset/REVISION_FAIRNESS.md`:
four reasoning questions on each TBox/RBox base revision, choice/open defaults,
and format variants. This is a CPU code audit, not a new model experiment.
Claude's 240 new questions were still being written when this snapshot was taken.

## Fixed

1. **Format variants could not be reviewed.** `criteria.query_item` understood
   `direct@yes_no2`, but `query_keys` omitted it, and `set_mark` consequently
   rejected it. The checklist also omitted variant marks. `query_keys` now
   includes the same variant keys the evaluator uses, and the review state
   exports each record's keys. A missing variant mark keeps the record's
   checklist yellow; a red variant counts against both manual rules.
2. **The record header could show green while questions were red or unreviewed.**
   Its frontend aggregation included only the two whole-record marks. It now
   includes every question, including variants, and retains their comments
   and stale indicators. Header clicks continue to modify only the two rule
   marks; they cannot mark unread questions green. Expanded variant rows now
   show review dots.
3. **Changing choice options did not invalidate a review.** `options` was in
   `UNJUDGED_ITEM_FIELDS`. Removing a required answer from the options while
   retaining the prompt left its review current. Options now participate in
   default and variant question hashes. Variant changes still leave the
   independent default question's mark current.
4. **Valid abstentions in format variants were rejected.** Two functions
   named `_plain` in `audit_queries.py` served different purposes. The later
   hint normalizer replaced the format normalizer, turning `I don't know`
   into `i don t know`, which did not match the abstention vocabulary. The
   format normalizer now has the distinct name `format_answer_key`; inference
   and variant validation use it. Hint normalization is unchanged.

## Remaining release gates

### Old answers can be attributed to changed questions

`dashboard/backend/sid_responses.py::_records` loads live dataset records.
`results_headlines.py::_run_rows` passes those records into
`sid_evaluation.py::scored_items`, which scores saved labels against the
current query at the same key. Neither a query hash nor its saved question
and expected candidates are checked there. Cache invalidation reruns this
interpretation when records change; it does not establish compatibility.

Minimal CPU reproduction from the project root:

```python
import sys
sys.path.insert(0, 'experiments/run_experiment')
import sid_evaluation as S
r = {'id': 'r', 'box': 'abox', 'edit_operation': 'replace', 'queries': {
    'direct': {'prompt': 'Which country is Lyon in?',
               'original_answer': 'France', 'new_answer': 'Italy'}}}
p = {'step': 1, 'records': [{'record_id': 'r', 'queries': {'direct': {
    'question': 'Which country is Lyon in?', 'response': 'Italy',
    'verdict': {'label': 'NEW'}, 'score': 1}}}]}
assert S.scored_items(p, {'r': r})[0]['score'] == 1
r['queries']['direct'] = {'prompt': 'Which language is spoken in Lyon?',
                         'original_answer': 'French', 'new_answer': 'German'}
assert S.scored_items(p, {'r': r})[0]['score'] == 1  # the saved response is still Italy
```

Until query/version compatibility is enforced, old headline scores must not
be read as v4 results. Preserve a run's evaluated dataset snapshot or hash
and reject incompatible rows; retain its original question and candidates
for historical displays. Rerun evaluations against the final v4 questions.
This audit does not rewrite old results or alter their scores.

### Format variants do not enter the headline comparisons

`sid_evaluation.by_format` reports variants, but
`results_headlines._run_rows` explicitly drops every `item.variant`.
`sid_main_evaluation.compute_metrics` also leaves variants out by design.
Consequently, even `--sids_eval_formats all` cannot make the current
knowledge-form headline comparison use the matched format variants. It
continues to compare the default questions. This was the earlier documented
behavior; the new fairness plan needs an explicit additional analysis path.

The existing “held fixed” card stratifies default answers by one factor at
a time and pools question types; its own caption acknowledges the different
question mixes. That is a diagnostic, not a matched comparison of the same
reasoning questions in different formats. Format availability and fallback
also matter: `select_edit_versions` silently uses a record's default when
the requested edit format is absent, and records the fallback flag. Report
these counts and compare common questions/records before interpreting form
differences. Do not count two yes/no polarities as two independent facts.

### Rule hints sometimes give the edited rule

For TBox/RBox revision, `audit_queries.hint_facts(..., world='edited')`
can return the edited class/relation rule itself at the `rule` and `both`
hint levels. This is intentional and explicitly tested by
`RevampProbeTests.test_every_reasoning_question_is_asked_plain_and_hinted_at_each_level`.
The statement in `sid_main_evaluation.py` that the edit is never given is
therefore too broad for these levels. They measure application with an
explicit rule, not retrieval of that rule from edited weights. Keep plain,
bridge, rule and both results distinct; a rule-hint success by itself does
not demonstrate a successful weight edit. No hint behavior was changed.

## Read-only readiness snapshot

The following checks ran against the active original worktree, with bytecode
writes disabled and outputs saved only under `/tmp`. Records remained at
`8951fe99`; the new question-writing script was uncommitted and had not yet
rewritten the records. These counts will change as Claude finishes.

* `validate.py all`: 792 files including 12 examples; exit 1, reporting 830
  errors (the total includes global/pair/split problems, not only files).
  Most are stale validator assumptions: it rejects `revision` on all 780
  records and `assertion` on 336. There are also 26 people insert records
  missing `derivability` (20 main, 6 dev), ABox expansion/revision pairing
  relation mismatches for revised belief-set edits, and other catalog/example
  findings. This output is not evidence that every record is substantively
  wrong; schema and criteria need to catch up with the agreed design.
* `criteria.py --json`: 600 main records; 19 fail, 5 pending, 3 review,
  12 pass, 2 manual. Some shape checks still demand the superseded
  indeterminate-query design and use `literature_arts` while records use
  `literature`. Do not use these obsolete checks to reject otherwise valid
  v4 records. Evidence, locality, balance and pairing findings still require
  triage under the current spec.
* Actual `dlsyntax.input_fingerprint` comparisons: the HermiT report dated
  12 December has **160 current / 620 stale** entries over 780 records;
  its stored failing-check count is zero. The Z3 report has **2 current /
  11 stale** entries among its 13 records; the other 767 are not in that
  report. Encoding coverage alone exists for 2,219 HermiT and 13 Z3 derived
  questions; this does not make the stored reports current. Justifications
  remain dated 25 November. The criteria formal summary does not enforce
  these input fingerprints, although the dashboard's formal status helper
  does, so a formal-summary pass must not be treated as current certification.
* Audit query hashes through `sid_main_evaluation.load_audit`: Qwen3-4B,
  SmolLM3-3B and each of the Olmo/Llama/Mistral instruct audits contain
  **330 stale and 720 not-audited** default queries each. Qwen3-4B-Instruct-2507
  has no live response file. New variants are not asked by the default
  model-audit iterator. The revised pre-edit gate needs current responses
  for the questions and polarities actually used in the comparison.

## Verification

* Five standalone review/variant regression tests pass, including save and
  aggregation, isolated staleness, options changes and abstention validation.
* Ten existing backend `test_sids_reviews.MarkTest` tests pass using the
  dashboard's Python environment.
* Forty-six existing `test_question_formats` and `test_sid_main_evaluation`
  tests pass.
* Five frontend `sidsReview.test.js` tests pass using the project's dedicated
  Node environment. Both changed JSX components parse with installed esbuild.
* A broader initial 111-test invocation had two environment/sparse-checkout
  errors: the system Python lacks `transformers`, and the sparse audit
  worktree omits dev split data. It also skipped 17 tests. Those failures
  are not reported as product regressions or passing verification.
* `git diff --check` passes. No GPU jobs, new audits, formal solver runs,
  result rewrites, record edits or hyperparameter changes were performed.
