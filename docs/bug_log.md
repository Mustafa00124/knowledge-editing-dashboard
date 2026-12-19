# Bug log: hyperparameter tuning runs

Errors found in the editing runs, where each came from, and what was done.
Started 2026-11-04 during the Latin hypercube screen (9 core methods x 4
instruct models, Sid's dev "screen" split). Add new entries at the end of
the table and give each its own section.

**Origin** says where the faulty logic was written:

- **Ours:** written in this project.
- **EasyEdit:** in EasyEdit's code (`external/EasyEdit`), which we forked or
  call.
- **EasyEdit + ours:** EasyEdit's logic, which only broke because of a
  change we made.
- **Copied config:** a settings file we adapted from somewhere else that did
  not fit our model.

Each bug's **Status** says whether it is fixed and whether the affected
results were rerun.

## Summary

| # | Bug | Methods / models | Origin | Status |
|---|---|---|---|---|
| 1 | Learning rates like `5e-05` read as text, run crashed | any run with such a value | Ours | Fixed, rerun |
| 2 | IFMET read the output layer from the input layer | IFMET (and PMET configs) on Llama, Olmo, Mistral | Copied config (EasyEdit's Llama-3.2-3B PMET file) | Fixed, rerun, old runs removed |
| 3 | LoCo never learned to stop answering | LoCo, all models | Ours | Fixed, rerun |
| 4 | LoRA never learned to stop answering | LoRA, all models | EasyEdit | Fixed, rerun |
| 5 | FT-M never learned to stop answering | FT-M, all models | EasyEdit | Fixed, rerun |
| 6 | Mistral trained a word without its leading space | FT-M, LoRA, LoCo on Mistral | Ours (introduced by the fix for 3-5) | Fixed, rerun |
| 7 | End-of-reply token mistaken for padding | FT-M, LoRA on Llama, Mistral | EasyEdit + ours | Fixed, rerun |
| 8 | Derived questions scored right before any edit | generalizability metric, all methods | Ours | Fixed (metric changed, no rerun needed) |
| 9 | Grammar judge too strict | grammar check, all runs | Ours | Fixed (rubric v2), all 690 runs re-judged |
| 10 | FiDAL's default layer band breaks Qwen | FiDAL on Qwen (default and 4 screen runs) | Ours (config) | Fixed: default configs and step-1 specs start at layer 2 |
| 11 | Fluency score blind to word salad | fluency metric, all methods | ROME/MEMIT metric (borrowed) | No fix needed: the judge gate catches it |
| 12 | Indeterminate derived questions passed on any world, including the original answer | indeterminate generalization (sid evaluation), all methods | Ours (the metric's design) | New main evaluation `sid_main`; sweeps' generalizability was already determinate-only (bug 8) |
| 20 | Answer judge refused famous counterfactuals and cut long replies | every Sid's Dataset score from the answer judge (rewrite, paraphrase, cross-lingual, propositional, generalizability), all methods; worst on the dev v2 screen | Ours (judge rubric and reply limit) | Fixed (sid-judge-v4); runs re-judged from saved answers, no edits redone |
| 21 | Infini-gram refused our counts for a while (evidence) | Sid's Dataset evidence counts, all topics | Ours (scheduling) | Fixed: `ig_count.py` caps volume (6 s apart, 400 an hour, 60-minute stop on a refusal) |
| 22 | LTI and LoCo stated the edit as a question glued to its answer; LTI put its context outside the chat turn | LTI and LoCo, every Sid's Dataset run in chat format | Ours | Fixed 2026-11-28: the records' own statements; LTI's context goes inside the user turn before the question |
| 23 | Answer judge invented true/false judgments from bare entity fragments | Propositional evaluation, several methods in tuning v3 step 1 | Ours (semantic judge lacked an answer-type guard) | Fixed with a deterministic fragment guard; completed active-tree runs repaired from saved answers with backups |
| 25 | LoCo learning-rate sweeps rejected their held layer bands | LoCo, tuning v3 step 3, Qwen3-4B and SmolLM3-3B | Ours (omitted configuration default) | Fixed 2026-11-30: explicit all-layer defaults; missing sweeps resumed through the dashboard |

## 1. Learning rates like `5e-05` read as text

- **What happened:** settings passed on the command line are read with
  PyYAML. PyYAML follows YAML 1.1, where a number written in scientific
  notation without a dot (`5e-05`) is a string, not a number. The run then
  crashed doing arithmetic with it. 36 runs failed.
- **Origin:** ours. `apply_overrides` in `run_experiment.py` trusted
  `yaml.safe_load` to return numbers.
- **Fix:** `_number_if_numeric` turns such strings into floats, and the
  failed runs were rerun.

## 2. IFMET read the output layer from the input layer

- **What happened:** IFMET (built on PMET) reads the model's output layer
  (`lm_head_module`) to compute how likely the new answer is. Our configs
  pointed it at `model.embed_tokens`, the input layer. On Qwen and SmolLM3
  the two are the same matrix ("tied"), so it worked. On Llama-3.1-8B, Olmo
  and Mistral they are different matrices, so every probability IFMET
  optimised was wrong and it barely edited (median rewrite 0.0-0.1).
- **Origin:** copied config. EasyEdit's `hparams/PMET/llama3.2-3b.yaml`
  uses `model.embed_tokens`, which is right for Llama 3.2-3B (tied). We used
  the same setting for models that are not tied.
- **History:** the setting was first chosen on purpose, for Qwen. PMET looks
  the output layer up by its parameter name (`lm_head.weight`). On a tied
  model PyTorch lists the shared matrix only under its input name, so
  `lm_head` crashed with `LookupError` and Qwen's config was pointed at
  `model.embed_tokens`. That is correct for Qwen, because it is the same
  matrix under another name. The Qwen config was then used as the template
  for the Llama, Olmo and Mistral configs, where the two names mean different
  matrices. Nothing crashed, so the wrong matrix went unnoticed.
- **Checked elsewhere (2026-11-04):** every config was compared with its
  model's `tie_word_embeddings`. No untied model points at the input layer
  any more. Tied models (Qwen, SmolLM3) still use `lm_head` in ROME,
  AlphaEdit, FiNE, FT and LTI configs. That is harmless, because those
  methods look the layer up as a module (`get_module`), which finds the
  shared matrix, and their Qwen runs ran normally.
- **Fix:** `lm_head_module: lm_head` in 13 IFMET/PMET configs. IFMET was
  rerun, and median rewrite is now 0.56-0.67. The 51 old runs were moved to
  `results/investigations/portability/deleted/...--ifmet-deleted-...`.

## 3-5. FT-M, LoRA and LoCo never learned to stop answering

- **What happened:** these methods train the model on "question -> new
  answer". A chat model ends every reply with an end-of-reply token (Llama
  `<|eot_id|>`, Qwen `<|im_end|>`, Mistral `</s>`, Olmo `<|endoftext|>`),
  and that is how it knows to stop. The training text had no such token
  after the answer. The model learned to say the answer but not to stop,
  and repeated it into every reply, related or not ("liver liver liver
  ...").
- **Origin:**
  - LoRA: EasyEdit. In `lora_main.py` the line that adds the end token is
    commented out (`# eos_token = tok.decode(tok.eos_token_id)`). Our fork
    `checkpointed_lora.py` kept that.
  - FT-M: EasyEdit. `ft_main.py` never adds an end token. Our fork
    `checkpointed_ft.py` kept that.
  - LoCo: ours. The completion loss in `portability/loco.py` was our own
    addition and made the same mistake.
- **Fix:** all three now train "answer + the chat template's end-of-reply
  token", from one shared helper, `training_targets.py`. FiNE already did
  this, which is why it stayed fluent.

## 6. Mistral trained a word without its leading space

- **What happened:** models read tokens, not letters, and `" Vermont"`
  (with a space) is a different token from `"Vermont"`. Mistral's chat
  format puts a space after `[/INST]`, so Mistral writes the with-space
  version. The fix for 3-5 trained the no-space version, a token Mistral
  never produces there. Mistral LoRA output became garbage ("Q bekan bekan
  ...").
- **Origin:** ours. It was introduced by our own fix for 3-5.
- **Fix:** `training_targets.turn_start` reads the spacing from each
  model's own chat template. Only Mistral has a space there.

## 7. End-of-reply token mistaken for padding

- **What happened:** examples trained together are padded to the same
  length with a filler token, and the training code must skip the filler
  and the question and train only on the answer. EasyEdit's FT and LoRA
  code finds the filler by its token id. Llama and Mistral have no filler
  token of their own, so `run_experiment.py` sets it to the end-of-reply
  token, which is common practice. Once the fix for 3-5 put that token
  after every answer, the code counted it as filler. The trained span
  shifted by one and the first token of the answer was never trained.
  Training loss looked fine (0.018) while the model answered the wrong
  thing.
- **Origin:** EasyEdit + ours. EasyEdit's masking logic (counting the pad
  id), combined with our pad-equals-end-token setting, broke once our end
  token fix was in place.
- **Fix:** the filler is now found from the attention mask (which marks real
  text versus filler), not by token id, in `checkpointed_ft.py` and
  `checkpointed_lora.py`. Best rewrite went from 0.1-0.4 to 1.0 on Llama and
  Mistral.

## 8. Derived questions scored right before any edit

- **What happened:** the unedited models got about 15% of derived questions
  "right" with the new answer. Those were mostly yes/no or binary questions
  a model can get right by guessing, or by a reasoning slip. That inflated
  generalizability for every method.
- **Origin:** ours (the metric's design).
- **Fix:** generalizability on Sid's Dataset now counts only determinate
  derived questions the unedited model answered with the original answer
  (`generalization.determinate.known`). Computed from saved answers, so no
  rerun was needed. How to treat the same effect on other question types
  (propositional yes-bias, RBox) is still open.

## 9. Grammar judge too strict

- **What happened:** the first grammar rubric (`sid-form-v1`) marked
  ungrammatical sentences and misspelled words as malformed. The goal is
  only to catch a damaged ability to write, not imperfect writing.
- **Origin:** ours (rubric design).
- **Fix:** `sid-form-v2` passes slips a fluent person could make, and flags
  only garbled, looping, word-salad or nonsense text. Every saved run is
  being re-judged from its stored answers with `rejudge_form.py` (started
  2026-11-04). Done: all 690 screen runs re-judged with no errors
  (2026-11-04). Spot checks: every run the judge now fails is really broken
  (word salad, the new answer repeated in a loop, empty replies).

## 10. FiDAL's default layer band breaks Qwen

- **What happened:** FiDAL tries each layer in `candidate_layers` and edits
  the best 5. Our default band is layers 1-11 on every model. On Qwen, any
  run that picked layer 1 (or 0) with a normal-strength update turned the
  model into word salad ("tant Co tant tant ..."). That includes the default
  settings: rewrite 0, well-formed 0. 5 of 17 Qwen FiDAL screen runs broke;
  runs whose band started at layer 2 or 3 never did. The other three models
  survive layer 1.
- **Origin:** ours. The config widened MEMIT's band [4-8] by three layers on
  each side, which reaches layer 1. Editing Qwen's first layers is not
  safe.
- **Fix:** stage 1 starts FiDAL's band at layer 2 or later on every model
  (`docs/hparam_step1/specs/fidal__*.json`: layers 2-8 or 7-13). The
  default `candidate_layers` in every instruct FiDAL config (Qwen3-4B,
  Olmo-3-7B, Llama-3.1-8B, Mistral-7B and MAP-Neo-7B Instruct) is now
  layers 2-11 instead of 1-11 (2026-11-04). The base, thinking and other
  FiDAL configs still start at layer 1. Step-0 runs are not rerun: their
  results are the evidence for the bug.

## 11. Fluency score blind to word salad

- **What happened:** the fluency score (n-gram entropy, from ROME/MEMIT)
  only drops when text repeats itself. Word salad uses many different words,
  so it scores higher than normal text and gets the full 1.0. The broken
  FiDAL Qwen runs above had fluency 1.0.
- **Origin:** the ROME/MEMIT metric (borrowed project). It was designed to
  catch repetition only.
- **Fix:** none needed for tuning. A run must also pass the grammar judge
  (well-formed >= 0.9), and the judge fails word salad. Worth stating in
  the paper that fluency alone is not enough.

## 12. Indeterminate derived questions passed on any world

- **What happened:** under the `sid` evaluation an indeterminate derived
  question passes when the answer matches any world's answer. In 503 of the
  572 indeterminate questions some world's answer is the original answer,
  and 77 of 123 replace and 92 of 129 delete records with worlds have a
  world that keeps every original answer. A model that never applied the
  edit passes them, which inflates `generalization` and
  `generalization.indeterminate`.
- **Origin:** ours (the metric's design).
- **Fix:** found 2026-11-05. Hyperparameter selection was not affected: it
  already reads generalizability as determinate, known questions only
  (bug 8). The main experiments get evaluation mode `sid_main`
  (`sid_main_evaluation.py`): portability over known determinate questions,
  and for indeterminate ones the share of answers that changed from the
  original (to a world's answer or to another), with a diagnosis of the
  unchanged ones, plus hinted and reasoning probes. Not run yet. Sweeps move
  to it in a later stage.

## 13. Step 2 on the 40 dev edits: subject-locating methods failed on 6 records

- **What happened:** the step-2 tuning sweeps (launched 2026-11-07) were the
  first to edit all 40 dev records with the subject-locating methods. Every
  ROME, FiDAL, LTI, IFMET and FiNE run failed (288 runs) on records whose
  subject is not verbatim, exactly once, in the direct question (Rule 13):
  finance-replace-0008 ("CAC 40 company" vs "the companies in the CAC 40
  index"), grammar-replace-0007, the RBox records finance-replace-0017,
  history-replace-0018 and people-replace-0017 (their question does not
  quote the relation's wording), and literature_arts-replace-0012 (the first
  quoted wording, 'illustrated', appears twice). `check_request` in
  `sids_requests.py` finds 39 such records among the 200 replace records.
  FT-M, LoRA and LoCo do not need the subject and completed.
- **Origin:** ours (records that break Rule 13). Steps 0 and 1 used the
  10-edit screen split, ABox only, so they never met these records.
- **Fix (2026-11-07):** every TBox and RBox record (360 of 600) now names
  its edit span in `edit.prompt_subject` (`{"text", "occurrence"}`): the
  question's own wording of the record's `subject`, at its first mention.
  `sids_requests` uses it and hands the methods "{}" at that occurrence;
  `validate.py` requires it on TBox and RBox records and checks it occurs;
  review hashes leave it out, so earlier review marks stay current. The same
  pass found 12 passing RBox records whose first quoted wording was the
  other relation of an inverse or subproperty rule (biology-replace-0011
  edited 'is a parasite of' instead of 'preys on'; grammar-replace-0011 and
  its delete twin edited the broken span `s morphemes, that is, is ` after
  an apostrophe); they now edit their own relation. No run had used them
  (steps 0-1 were ABox only). All 600 records pass `check_request` for ROME,
  FiNE and IFMET; KN, not a core method, still needs the span once and
  fails 26. The 288 failed step-2 runs were resubmitted.

## 14. FiDAL and FiNE tuned on stacked edits, not single edits

- **What happened:** every tuning sweep asks for `edit_mode: single` (one
  fact, then restore the weights). In `experiments/run_experiment/dashboard.json`
  the `edit_mode` field is shown only for ft, ft_l, lora, rome, memit, pmet,
  alphaedit, ifmet, lti and loco, so for FiDAL and FiNE (and WilKE, NMKE, KN,
  CaKE) the dashboard dropped it and the runner fell back to its old default:
  each fact edited on top of the previous ones, never restored, scored once
  after the last. FiDAL and FiNE steps 0 and 1 (10 edits) and step 2 (40
  edits) all ran that way (run rows show "no protocol (older runs)"); the
  other seven methods ran single edits. `edit_protocol.py` does support
  single edits for them (`WEIGHT_EDIT_METHODS`).
- **Origin:** ours (the dashboard field's method list).
- **Effect:** FiDAL's and FiNE's tuning results measure sequential editing
  of 10 or 40 facts, so they are not comparable with the other methods and
  their chosen settings may not hold for single edits.
- **Fix (2026-11-09):** `edit_mode` and `reset_every` now apply to WilKE,
  FiNE, NMKE, FiDAL, KN and CaKE too (default single: they cannot batch).
  FiDAL's and FiNE's step 0-2 sweeps were moved to `deleted/` in their
  investigations and rerun with single edits (step 0 and step 1 with the same
  requests; step 2 after the new step 1).

## 15. AlphaEdit step 2 crashed on prompts that name the subject twice

- **What happened:** all 72 AlphaEdit step-2 runs (40 dev edits) failed with
  `IndexError: Replacement index 1 out of range` in `compute_z`. Since bug 13
  the runner puts "{}" at the right occurrence of `prompt_subject` itself.
  AlphaEdit then ran `prompt.replace(subject, "{}")` without checking for an
  existing "{}" (ROME and MEMIT check), so a prompt that names the subject
  twice (for example `finance-*-0017`, "incorporated in" twice) got two
  slots and `prompt.format(subject)` failed. The run stops at that edit.
  Step 1 used 10 screen edits, none of which repeats its subject.
- **Origin:** EasyEdit (unguarded replace in `AlphaEdit_main.py`), exposed by
  our bug 13 fix. R-ROME and SPHERE have the same pattern but are not used.
- **Effect:** no AlphaEdit step-2 results; no wrong results (each run failed
  outright). Other methods guard the replace or completed normally.
- **Fix (2026-11-09):** AlphaEdit replaces the subject only when the prompt
  has no "{}" yet (`patches/EasyEdit-alphaedit-fixes.patch`). The 72 runs
  were rerun with rerun-failed.

## 16. Method smoke runs used each method's default config, not the tuned settings

- **What happened:** the first smoke run on the new dev split (2026-11-13, 4
  models) ran FT with its default config: `num_steps: 10000`, `lr: 1e-4`.
  Each record took about 13 minutes (593,764 training steps logged for Qwen
  after 59 records) and the loss rose to about 13.7, so the edits diverged.
  After 12.5 hours every model was still on its first method. Records passed
  the smoke checks, but the run tested settings nobody uses.
- **Origin:** ours. `experiments/sids_smoke/run_all.py` called
  `run_experiment.py --smoke` with no `--hparam` overrides.
- **Fix:** `run_all.py` now passes each method's step-3 tuned values for the
  model (`docs/hparam_step3/state.json`) as `--hparam` overrides;
  `--default_hparams` restores the old behaviour. The four runs were
  cancelled and relaunched.

## 17. Tuned FiDAL edits every candidate layer: top_k exceeds the window

- **What happened:** FiDAL's `top_k` (how many of the probed matrices it
  edits) was frozen at 10 after step 1, where 5 vs 20 moved the objective by
  only 1.4 points. Every model's candidate window has 7 layers (Qwen 5-11,
  Olmo 4-10, Llama 2-8, Mistral 1-7), so with top_k 10 every candidate is
  edited and the Fisher locating step chooses nothing. All step-2 and step-3
  FiDAL runs, and the tuned FiDAL config, are MEMIT on a fixed 7-layer window.
  The paper edits the top 1 or 2 matrices (and probes for 60 steps at lr
  1e-4, which `dynamic/fidal.py` says the paper does not state).
- **Origin:** ours (the step-1 range and the step-2 freezing rule; found
  2026-11-13 while comparing our values with the published ones,
  `docs/hparam_reference_comparison.md`).
- **Fix (2026-11-13):** top_k 1 (the paper's ablation setting), probe_steps
  60 and probe_lr 1e-4 (checked in the paper's Section 4: "we therefore set
  T = 60 in all experiments", "eta set to 0.0001") in every FiDAL hparams file,
  in `dynamic/fidal.py`'s defaults and docstring, and in the four tuned FiDAL
  entries of `docs/hparam_step3/state.json` (which the smoke runs read). The
  other tuned FiDAL values (clamp, v_lr, mom2, window) were found with every
  window layer edited and need re-tuning at top_k 1. The paper's main editing
  step uses UnKE's solver; ours uses MEMIT. FiDAL's step 2-3 results stay as
  they are but describe MEMIT on a fixed window, not FiDAL.

## 17. Tuned FiDAL edits every candidate layer: top_k exceeds the window

- **What happened:** FiDAL's `top_k` (how many of the probed matrices it
  edits) was frozen at 10 after step 1, where 5 vs 20 moved the objective by
  only 1.4 points. Every model's candidate window has 7 layers (Qwen 5-11,
  Olmo 4-10, Llama 2-8, Mistral 1-7), so with top_k 10 every candidate is
  edited and the Fisher locating step chooses nothing. All step-2 and step-3
  FiDAL runs, and the tuned FiDAL config, are MEMIT on a fixed 7-layer window.
  The paper edits the top 1 or 2 matrices (and probes for 60 steps at lr
  1e-4, which `dynamic/fidal.py` says the paper does not state).
- **Origin:** ours (the step-1 range and the step-2 freezing rule; found
  2026-11-13 while comparing our values with the published ones,
  `docs/hparam_reference_comparison.md`).
- **Fix (2026-11-13):** top_k 1 (the paper's ablation setting), probe_steps
  60 and probe_lr 1e-4 (checked in the paper's Section 4: "we therefore set
  T = 60 in all experiments", "eta set to 0.0001") in every FiDAL hparams file,
  in `dynamic/fidal.py`'s defaults and docstring, and in the four tuned FiDAL
  entries of `docs/hparam_step3/state.json` (which the smoke runs read). The
  other tuned FiDAL values (clamp, v_lr, mom2, window) were found with every
  window layer edited and need re-tuning at top_k 1. The paper's main editing
  step uses UnKE's solver; ours uses MEMIT. FiDAL's step 2-3 results stay as
  they are but describe MEMIT on a fixed window, not FiDAL.

## 18. Sweep launches failed half-way: "database is locked"; step-1 FiDAL ranges predated bug 17

- **What happened (2026-11-15):** launching the 36 step-1 sweeps, 31 failed
  with HTTP 500 (`sqlite3.OperationalError: database is locked` in
  `db.next_gpu_lane`) after submitting part of their runs, so about 190 SLURM
  jobs were queued with no sweep.json to record them (their results would not
  reach the effects analysis). Separately, the step-1 FiDAL specs still swept
  top_k 5 vs 20 and held probes at 10 steps / 0.01, the values bug 17 had
  replaced, so the one FiDAL sweep that launched (Llama, 99 runs) uses them.
- **Origin:** ours. The dashboard database sits on the shared lab
  filesystem; sqlite's default 5 s lock wait ran out while a large copy
  loaded the filesystem and a second (preview) backend used the same file.
  `scripts/make_step1_specs.py` was written before bug 17's fix and not updated.
- **Fix (2026-11-15):** `db._conn` waits 60 s for the lock; the preview
  backend is stopped; step-1 FiDAL sweeps top_k 1 vs 2 and leaves the probes to
  the hparams files (60 steps at 1e-4). The orphan jobs and the FiDAL Llama
  sweep are to be cancelled and the sweeps relaunched.

## 19. A run fails after finishing: another run's half-written summary.json

- **What happened (2026-11-15):** step-1 run
  `fidal_qwen3-4b-instruct-2507_dev_f2m007-MLHHLLL` (job 612810) was marked
  FAILED with `JSONDecodeError` after it had written its own results. At the
  end of every run, `_rebuild_manifest` reads every `runs/*/summary.json` of the
  sweep; a summary was written in place (`open(..., "w")` empties the file
  first), so a run finishing at the same moment read an empty file. The four
  GPU lanes usually run the same sweep, so finishes cluster: 1 in the first
  1,472 step-1 runs. The failed run's results were intact; it was rerun
  (job 619932).
- **Origin:** ours (`experiments/run_experiment/run_experiment.py`).
- **Fix (2026-11-16):** `summary.json` and `manifest.json` are written to a
  temporary file and renamed into place (atomic on one filesystem), and the
  manifest rebuild skips a summary it cannot parse instead of failing. Runs
  already running keep the old code, so a few more such failures are possible
  until they finish; rerun them from the Failures view.

## 20. Answer judge refused famous counterfactuals and cut long replies

- **What happened (found 2026-11-19):** the local answer judge (Qwen3-4B,
  `sid-judge-v3`) labelled responses that are word for word the new answer as
  OTHER when the edit moves a famous fact to a famous wrong answer, reasoning
  from real-world truth despite the rubric ("Jimmy Carter" to "Who was George
  W. Bush's father?": "Incorrect real-world fact ... does not match A or B").
  Its 64-token reply limit also cut long replies into unparseable JSON, scored
  UNCLEAR and dropped from the denominator, so one miss then failed the 0.9
  rewrite gate on 10 edits. On the step-1 rerun on the dev v2 screen (3,820
  runs): `people-replace-d001` direct exact matches mislabelled 89% of the
  time, `finance-replace-d001` paraphrase 100%, history and technology direct
  often; correcting exact matches alone raised mean rewrite 0.73 -> 0.81 and
  gate-passing runs 642 -> 1,432. The old 40-record tuning (steps 0-3) had it
  too but rarely: 1% of direct and 12% of paraphrase exact matches (the
  Elements by Archimedes, C. P. E. Bach, Ciudad Juarez).
- **Origin:** ours (`experiments/sid_eval/judge.py`: no exact-match check,
  64-token answer replies; the small judge ignores rule 1 on famous facts).
- **Fix (2026-11-21, `sid-judge-v4`):** a response that is exactly one
  candidate (case, punctuation, spacing and a leading article aside) gets
  that label without a model call; answer replies may run to 160 tokens and
  the reason is asked to stay under 20 words; one more counterfactual worked
  example; the failing cases join `judge_cases.json`. Finished runs are
  re-judged from their saved answers with
  `experiments/run_experiment/rejudge_answers.py` (locality and grammar
  verdicts reused, originals kept in each run's `judge_v3_backup/`).
- **Re-judged (2026-11-21):** the dev v2 step-1 rerun (3,820 runs) with the current code, and
  version 1 steps 1-3 (3,629 runs: 2,284 step 1, 1,345 steps 2-3) with the evaluation code of
  their time (`93daa10^`; stored v3 verdicts replay to identical scores through it), 0 errors.
  Version 1 step 0 was not re-judged. With the corrected scores 16 of the 96 step-3 decisions
  change, mostly layer windows of the locate-then-edit methods and mostly on Qwen; the step-1
  effects barely move. Analysis: `docs/hparam_rejudge_v1/README.md`.
- **Side note:** every run's `summary.json` says
  `evaluation_config.judge_model: deepseek-chat`. That block is the unused
  EasyEdit-style evaluator's metadata, written for every run
  (`run_experiment.py`, `semantic.metadata()`); the Sid judge's own metadata is
  `sid_evaluation`. No DeepSeek call was ever made for these runs.

## 21. Infini-gram refused our counts (evidence)

**What happened.** On 2026-11-25 three agents counted at once for about two
hours (DCLM notes for five topics, Physics and Literature evidence, Technology,
Mathematics and Chemistry evidence). `ig_count.py` kept them to one request at
a time, 2 seconds apart, so there was no burst, but the API saw about 30
requests a minute without a break and refused us (HTTP 403/429) until 05:12.
Every agent stopped as the rule says; nothing was retried.

**Origin.** Ours: the script limited bursts but not sustained volume, and I
ran three counting jobs in parallel.

**Fix.** `ig_count.py` now waits at least 6 seconds between requests, keeps a
shared log of the last hour (`staging/count_times.json`) and holds every
caller once 400 requests were made in the hour, and stops everyone for 60
minutes after a refusal. Counting jobs also run one at a time.

**Effect on results.** None on counts already cached; about 1,550 queries were
left uncounted and are resumed under the new limits.

## Not bugs (checked, caused by settings or by the method)

These looked wrong but come from the setting ranges or from how the method
works. Stage 1 of the new plan handles them through its ranges.

- **LoRA and LoCo collapse at high learning rates** (0.0015-0.005): the
  training loss goes up instead of down, and the output turns to nonsense.
  The top of the range is too high.
- **FiDAL learns the edit but does not write it in:** controlled by
  `mom2_update_weight`. At 1,500 almost every run rewrites; at 150,000 most
  do not, even with high training probability.
- **LTI often misses the target:** a high final-token KL weight or a low NLL
  weight pulls the model back toward its original.
- **ROME (7 runs) and FiNE (3 runs):** low probability or fluency drops at
  extreme learning rates and step counts.
- **IFMET skips its second edit for many facts:** 294 of 510 times the model
  cannot confirm a supporting fact about an abstract subject. This is a
  limit of the method on Sid's Dataset.

## Analysis mistakes (no effect on code or results)

- `docs/hparam_analysis.md` (section 3) says LoCo's constraint "all" beats "implication" on
  the objective. Step 1 says the opposite under both judges (implication +4 to +7); "all" gives
  higher Locality (+5 to +8) and passes the gates more often. The final values use "all"
  (`docs/hparam_rejudge_v1/README.md`, section 4).
- I first said LoCo's fluency loss was a settings problem. It was bug 3.
- I said the unedited models "know" only 16-20 of 40 dev facts, with RBox at
  0. That misread the "known" definition. The model audit shows the models
  get most direct questions right (ABox 57-65/80, TBox 45-56/60, RBox
  32-41/60).

## 22. LTI and LoCo stated the edit wrongly; LTI's context sat outside the chat turn

**What happened (found 2026-11-28, tuning v3 step 1).** `portability/base.py` `fact_sentence` built the
"plain statement" of an edit as the bare question plus the answer, so the fact read "In which city was Louis XVI
executed? Tokyo." LTI's in-context prompt was "Imagine that <that>" placed in front of the whole chat-format
prompt: before the system message and the two worked examples, outside the conversation. LoCo used the same
sentence for its beliefs, its model-written implications and the old fact.

**Effect.** LTI fits the edit to imitate the unedited model with the fact in context. With the malformed context
that model gave the new answer with mean probability 0.08 (Qwen3-4B) and 0.06 (SmolLM3-3B) on the 20 step-1
records; LTI's own optimisation reached the target with mean probability 0.70 and 0.32 (other locate-then-edit
methods 0.82 to 0.99), and it never passed the rewrite gate. With the statement inside the user turn the in-context
probability rises to 0.40 and 0.14.

**Origin.** Ours (`portability/base.py`, `portability/lti.py`): written for completion-style prompts, not
updated for the chat format.

**Fix.** Sid's Dataset requests carry the record's `statement` and `original_statement`; `fact_sentence` uses
them (`old=True` for the replaced fact); LTI inserts "Imagine that <statement>" right before the question inside
the user turn. Regression tests in `test_portability_methods.py`. LTI's and LoCo's step-1 runs are rerun.

## 23. Answer judge supplied missing truth-value judgments

**What happened (found 2026-11-28).** For a true/false question the judge sometimes inferred an answer that
the response never stated. For example, bare `Houston` or `Tokyo` was interpreted as `false` for a negated
statement. The broad v4 semantic rubric asked the judge to work out the response's answer, but did not
require a truth-value judgment for this answer type. Single letters and other entity fragments were also
affected. This was judging overinterpretation, not a scoring-label swap.

**Fix.** `judge.py` now rejects recognizable short entity/value fragments as `OTHER` on explicit true/false
questions with Boolean candidates, before calling the model. Valid judgment paraphrases, clauses,
uncertainty and non-Boolean questions retain semantic judging. A question-specific prompt instruction
also forbids supplying a missing truth value. The guard is independently versioned as
`sid-truth-value-fragments-v1`; the general answer rubric and form rubric are unchanged. A readable place
name can remain WELL_FORMED: grammatical readability and answering the question are separate checks.

`experiments/run_experiment/repair_truth_value_verdicts.py` repairs completed runs offline (dry-run by
default). It verifies the saved questions/candidates against the records, preserves existing failing and
unclear labels, backs up affected runs to `truth_value_fragments_v1_backup/`, and rebuilds sample,
checkpoint, grouped and summary scores with the normal evaluator. It makes no model calls and does not
repeat editing. The original verdicts and the change list are retained in the backup.

**Scope.** The first audit covered the 216 completed step-1 runs remaining in the active results tree:
79 invented Boolean labels in 16 runs, including 54 false passes. All were post-edit propositional
questions; derived conceptual/relational scores and direct-edit scores did not change. The 36 old LoCo/LTI
runs were already archived for bug 22 and are excluded; their replacement sweeps are in progress.
Audit: `docs/hparam_tuning_v3/truth_value_repairs.json`. CPU regression checks cover fragment rejection,
valid paraphrases, non-Boolean questions, backup preservation, metric rebuilding and idempotence.

## 24. Dev subject spans were missing from the expanded tuning split

**What happened (2026-11-29, tuning v3 step 2).** IFMET crashed at `biology-insert-d106`:
the ontology subject `fen_ranges_in` did not occur verbatim in the question, which says
"fen-ranges in". Its PMET base editor requires a literal subject span. Checking all 120
revision/expansion dev records found 20 missing or ambiguous spans, including a plural
category and repeated relation wording. Step 1's 20 revision records did not expose them.

**Fix.** The 20 dev records now specify `edit.prompt_subject` with the question's exact
wording and an explicit occurrence. Ontology identifiers, questions, answers and split
membership are unchanged. The runner calls the existing method-specific `check_request`
on every selected Sid's Dataset request before loading a model, so an invalid record
fails immediately with its id. `DevSubjectSpanTests` checks all 120 tuning records for
IFMET, AlphaEdit and LTI, including subject placement and prompt reconstruction after
few-shot formatting. All 120 also pass preflight for FT, LoRA and LoCo.

**Retries.** Failed IFMET runs require a dashboard retry with the same sweep settings.
Two additional jobs (`643880`, `643881`) encountered a JSON read while the data files
were being updated and must be retried too. Final data files validate successfully.

## 25. LoCo learning-rate sweeps rejected their held layer bands

**What happened (2026-11-30, tuning v3 step 3).** The controller completed the
LoCo layer sweeps but could not start either model's eight-value learning-rate
sweep. The dashboard rejected the held `layers` setting as unadjustable because
`effective_settings()` reads the YAML keys, and LoCo's files omitted this key.
The runner already supported it with an empty-list default (all layers).

**Fix.** Every LoCo YAML now explicitly includes `layers: []`, preserving the
runner's previous default while exposing the setting to dashboard validation.
Regression checks cover all LoCo configs and planning both eight-run learning-rate
sweeps with their selected layer bands held fixed. Existing completed runs are
unaffected; the missing sweeps are submitted through `scripts/dash.py` after
estimates, with the step-3 controller retaining their progress.


## 26. Test subject spans were missing for 63 records (bug 24 never carried to test)

**What happened (2026-12-02, first main-experiment launch on all 600 test records).** The
AlphaEdit runs failed within seconds at `biology-delete-0018`: the subject
`produced_by_organ` does not occur in the question "Is a hormone produced by an organ also
produced by every organ next to it?". Checking all 600 test records found 63 that every
locate-and-edit method (AlphaEdit, LTI, ROME) refused: 30 role chains, 20 class axioms
(mostly plurals such as "fiat currencies"), 13 relation axioms. Bug 24 fixed the same gap on
the 120 dev records only, so tuning and the seed runs never met it. FT-M, LoRA and LoCo do
not use a subject position and passed. Origin: ours (data).

**Fix.** The 63 test records now carry `edit.prompt_subject` with the question's own wording
at its first mention (the SPEC.md convention dev follows), e.g. `produced by`,
`drift-bred in`, `fiat currencies`, `father` for `has_father`. Only the span is added; it
is excluded from review hashes, and questions, answers and split membership are unchanged.
All 600 test records now pass `check_request` for FT, LoRA, LoCo, AlphaEdit, LTI and ROME
(dev still 0 failures); `test_sids_requests` passes (42 tests). Commit 386d5f3d.

**Runs affected.** Main runs 653376 and 653377 (AlphaEdit, shared set) failed; the six
queued AlphaEdit/LTI main runs were cancelled before starting. All are relaunched with the
other main-run fixes after the smoke pass.

## 27. reviews.json wiped by a failed read during concurrent review (2026-12-17)

**What happened.** Three Claude reviewers and Codex marked records at the same time. At
05:20 `datasets/SidsDataset/reviews.json` dropped from 9.9 MB to 150 KB, holding only the
last reviewer's batch. `criteria.load_reviews` returned an empty review set on any
`OSError` or `ValueError`. On the shared NFS disk a read can fail (stale handle, or a
half-written copy from a writer that does not use the lock) while another process
replaces the file, so the next locked write saved only its own marks. Origin: ours
(criteria.py).

**Fix.** `load_reviews` now treats only a missing file as empty. An unreadable file is
retried five times and then raises, so nothing is written. Codex restored the file from
its own copy (commit 9b5f39b4); the Claude RBox revision marks lost in between were
reapplied from `staging/claude_review/marks_rbox_{a,c}.json`, and all 2,150 are present.

**Runs affected.** None (review data only).
