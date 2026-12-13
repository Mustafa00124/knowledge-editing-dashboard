# V4 code audit, 12 December 2026

Audit base: `8951fe99` on `revision-fairness`. The revised design was read
from the active worktree's uncommitted `datasets/SidsDataset/REVISION_FAIRNESS.md`:
four reasoning questions on each TBox/RBox base revision, choice/open defaults,
and format variants. This is a CPU code audit, not a new model experiment.
Claude's 240 new questions were still being written when the initial snapshot was taken. The completed manual pass, including those questions and subsequent option fixes, is documented in the companion dataset review.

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

## Saved-answer compatibility correction

### Fixed: old answers could be attributed to changed questions

`dashboard/backend/sid_responses.py::_records` loads live dataset records.
`results_headlines.py::_run_rows` passes those records into
`sid_evaluation.py::scored_items`, which scores saved labels against the
current query at the same key. Before this correction, neither a query hash nor its saved question
and expected candidates were checked there. Cache invalidation reran this
interpretation when records changed; it did not establish compatibility.

Minimal CPU reproduction of the pre-fix behavior from the project root (these assertions deliberately describe the old bug, not the corrected API):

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

The correction records a signature of the question and scoring contract before generation in both evaluation paths. Scoring, baseline eligibility, fluency comparisons and current response dots check wording, targets and format, and check the signature when present. Changed or unverifiable saved questions are excluded. Removed records are skipped. Historical re-finalization cannot replace an already judged incompatible answer's original candidates with live ones. The dashboard retains the historical text/verdict, explains exclusions, reports coverage per run and distinguishes unasked new questions from failures. Missing/incompatible baselines are unclear rather than silently passing the prior-knowledge filter.

Legacy rows can still be used when their saved wording, targets and format match; missing format tags are inferred only where candidate metadata supports it, and that status is disclosed. Locality rows without a format tag remain unverified. Locality reference text is intentionally not a scoring target: preservation compares with the model's pre-edit answer.

**Remaining provenance limit:** this is a question/scoring-contract guard, not a full experiment fingerprint. An edit statement, bridge, analysis tag, prompt protocol or judge can change while the checked question fields stay the same. Legacy matching cannot recover the original experiment's missing provenance. Freeze each evaluated dataset and protocol, validate selected-run compatibility and rerun against final v4 questions. The audit does not rewrite historical result files; their eligibility in current displays changes.

## Remaining release gates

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

## Follow-up: expansion inputs and comparison denominators

### Critical: several methods never receive the added expansion facts

`sids_requests.build_request` makes one direct-question/answer request per
record. It preserves the full `edit.statement` as `sids.statement`, but does
not turn `edit.states` or `edit.members` into additional edit requests.
`run_experiment.edit_set` expands only direct-question format variants;
`edit_inputs` then substitutes the subject placeholder. Neither step adds
the ancillary fictional facts. Evaluation still asks the questions that
require those facts.

The actual training/context paths have different access to this information:

| Methods | Actual input path | Ancillary expansion facts |
|---|---|---|
| FT-M, LoRA | `checkpointed_ft` uses `prompt`, `target_new`, `training_targets.answer_text`; `checkpointed_lora` uses `prompt` and `answer_text` | Not trained by these objectives |
| ROME, SADR, MEMIT, PMET, AlphaEdit; WilKE, FiNE, NMKE, FiDAL | Their target/vector computations consume the question, subject and target answer | No automatic expansion of `states` or `members` |
| IFMET | Applies its base editor to the same request and to generated subject-description prompts with the same target | Extra stated fictional facts are not supplied |
| SCR | `scr.build_kb` concatenates `prompt` and `target_new` | Full `sids.statement` is ignored |
| IKE | Runner `answer` and `ike.build_demo_sentences` form `New Fact` from `prompt` plus `target_new` | Full `sids.statement` is ignored |
| LTI | `portability/lti.compute_z` calls `base.fact_sentence` to construct its teacher context | Reads the full statement, although its rewrite target remains the direct answer |
| LoCo | `portability/loco.implications` and `statements_for` call `base.fact_sentence` | Reads the full statement for implication generation and semantic constraints, in addition to direct-answer completion loss |

The shared main experiment compares FT-M, LoRA, AlphaEdit, LTI and LoCo.
Thus it compares methods given different amounts of information on these
records. This is not simply a question of whether one method propagates
better. Giving extra facts to a teacher or semantic loss also does not
guarantee they are all learned; that needs explicit component checks.

Concrete current records:

* `geography-insert-0004` says Dravessa is Taldoria's capital **and** that
  Taldoria is in Asia, uses the yen and drives on the left. FT/LoRA's raw
  training text and SCR's KB entry are only
  `Of which country is Dravessa the capital? Taldoria`.
  The currency, driving-side and continent questions need omitted anchors.
  LTI and LoCo instead read the complete sentence through `fact_sentence`.
* `biology-insert-0015` says the made-up relation is symmetric **and** a
  subproperty of mutualism, and supplies a made-up finch/ox instance. The
  direct QA is only `Is the relation 'is vell-bonded with' symmetric? yes`.
  That does not provide the instance or the mutualism implication used by
  the two derived questions. LTI/LoCo receive those clauses as well.
* `biology-insert-0013` supplies both a class rule and the fact that Orran
  fever is a member. The direct QA is only
  `What kind of drug are pellish diseases treated with? Antibiotics`.
  The fictional fever's membership and the statement's explicit `only`
  restriction are absent from that input.

There are 200 main expansion records; **124 have explicit `members` or
`states`** (60 TBox members, 59 RBox states, 5 ABox states). This is a
structural exposure count, not a claim that every query of those 124 is
unanswerable. Other clauses can also live only in `edit.statement`.

The information loss can be demonstrated without a model or solver. From
the project root:

```python
import copy, json, sys
from pathlib import Path
sys.path.insert(0, 'experiments/run_experiment')
import sids_requests as S
from training_targets import answer_text
r = json.loads(Path('datasets/SidsDataset/records/geography/insert/'
                    'geography-insert-0004.json').read_text())
other = copy.deepcopy(r)
other['edit']['statement'] = other['edit']['statement'].replace('yen', 'euro')
other['edit']['states'][1]['sentence'] = other['edit']['states'][1]['sentence'].replace('yen', 'euro')
other['queries']['derived'][1]['new_answer'] = 'The euro'
a, b = S.build_request(r), S.build_request(other)
assert all(a[k] == b[k] for k in ('prompt', 'subject', 'target_new'))
assert a['prompt'] + answer_text(None, a) == b['prompt'] + answer_text(None, b)
assert a['sids']['statement'] != b['sids']['statement']
```

With the same model, settings and randomness, QA-only objectives cannot
distinguish these two intended worlds. The expected currency differs.
The actual pure production functions `scr.build_kb` and
`portability.base.fact_sentence` were also exercised without importing
model dependencies: the former returned identical text for the two
worlds, and the latter returned different statements. Chat/fewshot
rendering and direct format variants do not supply the missing anchors.

**This blocks interpreting expansion method gaps as propagation differences.**
A common edit-information contract is needed before rerunning. Possibilities
include supplying all independent new facts as a grouped edit, or separately
initializing the shared fictional background and then editing the focal
fact/rule. The choice changes what the experiment measures and how a
single-fact editor is applied. It should be made explicitly, with equal
information for all methods and checks that each supplied fact took. No
method interface or record was changed in this audit.

### Narrow correction: variant probes contaminated preservation headlines

Although `sid_evaluation.fluency` and `well_formed` exclude format variants,
`results_headlines._flu_counts` included every English response. Adding
variants could therefore change entropy and grammar preservation headlines
even though the answer-based headlines deliberately excluded those probes.
It now excludes `@format` query keys as well. A focused test confirms that
adding both a well-formed and a malformed variant changes neither entropy
nor grammar counts. This is the only scoring change in this follow-up; it
does not add variants to the answer-based headline comparisons.

### Same test records do not automatically imply matched filtered answers

The ten currently selected `main_shared` runs all report 600 test records,
single-edit mode, 600 steps and `sid`/`sid_main` evaluation. Within each
model the prompt format matches across all five methods: Qwen3-4B uses
fewshot and SmolLM3-3B uses chat. These historical runs finished on
2–3 December. They predate the new edit/evaluation format flags: both are
absent/null, and they have no dataset hash under the legacy seed policy.

The saved step-zero payloads contain the same 600 record IDs and the same
4,689 non-locality query keys per model across the methods. Comparing them
to FT-M's baseline:

| Model / method | Different baseline responses | Different saved judge labels | Different eligibility under the default before-edit filter |
|---|---:|---:|---:|
| Qwen3-4B / LoRA | 1 | 0 | 0 |
| SmolLM3-3B / LTI | 130 | 31 | 18 |
| Every other model/method comparison | 0 | 0 | 0 |

These are observed saved-data differences; this audit does not attribute a
cause. The default headline filter (`not_edit`) includes answers tagged
`knew` or `didnt` from each method's own step-zero payload, and leaves
`already` and unclear answers out. Thus LTI/SmolLM3's default denominators
can differ even with identical record/query IDs. Match the eligible query
intersection, or use a shared frozen baseline, for method comparisons that
claim identical prior-knowledge subsets. Report model-specific eligibility
when comparing models; “known” need not refer to the same facts across them.

The run picker chooses the latest finished run per method/model. It does
not enforce matching dataset fingerprints, edit/evaluation format flags,
prompt protocols or edited record sets across the selected runs. New
format-only runs can therefore replace a method's default run while other
methods keep different protocols. Keep comparison provenance explicit and
validate these fields before interpreting a mixed collection. The current
matching key counts are reassuring about historical coverage, but do not
establish current v4 compatibility.

## Final focused validation

The compatibility correction passes 78 tests across `test_saved_query_compatibility`, `test_sid_evaluation`, `test_sid_main_evaluation` and `test_question_formats` using the configured EasyEdit environment. These include a mocked runner, not a model experiment. The dashboard environment passes 15 backend tests covering saved-result exclusion, baseline eligibility, preservation format filtering and review marks. Modern Node passes seven response-dot/review tests, and both changed JSX components parse with the installed esbuild. An initial attempt at the evaluation suite with the dashboard-only environment lacked `torch`; the configured environment passed all 78. The earlier review/normalizer fixes also passed five standalone variant-review tests. This is focused validation, not certification of the entire environment-dependent suite.
