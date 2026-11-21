# Version 1 tuning, re-judged: what it says about each setting (2026-11-21)

Version 1 is the first tuning search: steps 0-1 on the old 10-edit screen, steps 2-3 on the old
40-record dev split (2026-11-02 to 11-12; results in
`results/archive/tuning-steps0-3-2026-11-15/`). Its answer verdicts came from `sid-judge-v3`,
which under-scored famous counterfactuals and truncated long replies (bug 20,
`docs/bug_log.md`). Every run of steps 1-3 was re-judged with `sid-judge-v4`
(`experiments/run_experiment/rejudge_answers.py`) and its scores rebuilt; each run keeps its
v3 files in `judge_v3_backup/`. Step 0 (the Latin hypercube screen) was not re-judged.

This document reads the corrected scores for what they say about the settings: which ones
matter, which direction is better, which layers, and how much of the variation comes from the
method, the model and the topic. The earlier reading of the same search, on v3 scores, is
`docs/hparam_analysis.md`.

Scores use the names in `datasets/SidsDataset/README.md`: Rewrite (reliability), Paraphrase,
Generalizability (portability on determinate derived questions), Cross-lingual, Propositional
consistency, Locality (specificity), Answer diversity (ROME's fluency) and Grammar. The
objective is the mean of Paraphrase, Generalizability, Cross-lingual and Propositional
consistency; the gates are Rewrite >= 0.9, Answer diversity >= 0.8, Grammar >= 0.9 and
Locality >= 0.7 (`docs/hparam_selection.md`).

## What was re-judged

| Part | Runs | Code used |
|---|---|---|
| Step 1, two-level factorial, 10-edit screen | 2,284 | `93daa10^` (the evaluation code of the time) |
| Steps 2-3, 40 dev records | 1,345 | `93daa10^` (also for the 282 runs started after 93daa10: their stored scores replay exactly with the older code, so the running jobs had loaded it) |

Before re-judging, the stored v3 verdicts were replayed through that code on sample runs from
every launch date: Rewrite, Paraphrase, Generalizability, Cross-lingual, Propositional
consistency, Locality and Grammar came out identical, so only the verdicts change. The
re-judge itself ran with 0 errors; the answer cache meant 11,664 judge calls instead of about
354,000 for step 1.

**How far the corrected scores can be trusted.** v4 still labels some sentence answers by
real-world truth (its self-check is 59/65; "Louis XVI's wife was Elizabeth I of England." is
still OTHER). On 300 sampled steps 2-3 runs, answers that are a sentence containing only the
new answer and are not scored NEW are 0.45% of direct answers, 0.54% of paraphrases and 0.05%
of derived answers, and many of those are right anyway (the model names the new answer only to
deny it: "Carl Philipp Emanuel Bach was not his father"). Small enough for everything below.

## 1. The judge changed 16 of 96 tuning decisions

Each step-3 decision (one setting swept with 8-10 values, everything else held) was replayed
with the step-3 rule (`scripts/step3_advance.py`, `pick`). With the v3 scores the replay
reproduces all 96 recorded decisions, so it is faithful. With the corrected scores 16 change:

| Method | Model | Round | Setting | Was | v3 pick | v4 pick |
|---|---|---|---|---|---|---|
| FT-M | Olmo | 1 | layers | 21 | 20 | 21 |
| FiDAL | Llama | 1 | candidate layers | 2-8 | 2-8 | 4-10 |
| FiDAL | Mistral | 1 | candidate layers | 2-8 | 1-7 | 3-9 |
| FiDAL | Qwen | 1 | candidate layers | 5-11 | 5-11 | 6-12 |
| AlphaEdit | Llama | 1 | layers | 2-6 | 3-7 | 2-6 |
| AlphaEdit | Mistral | 1 | layers | 2-6 | 2-6 | 3-7 |
| AlphaEdit | Qwen | 1 | layers | 6-10 | 5-9 | 8-12 |
| IFMET | Qwen | 1 | layers | 2-6 | 2-6 (nothing passed) | 7-11 |
| FiDAL | Llama | 2 | clamp_norm_factor | 2.19 | 3.29 | 2.19 |
| FiDAL | Qwen | 2 | clamp_norm_factor | 2.19 | 2.19 | 3.29 |
| AlphaEdit | Mistral | 2 | clamp_norm_factor | 1.2 | 1.2 | 1.8 |
| IFMET | Qwen | 2 | v_lr | 0.2 | 0.675 | 0.133 |
| LTI | Qwen | 2 | v_lr | 0.5 | 2.53 | 0.333 |
| FiDAL | Llama | 3 | v_lr | 0.866 | 0.866 | 0.257 |
| LTI | Qwen | 3 | nll_factor | 9 | 5 | 15 |
| AlphaEdit | Qwen | 3 | v_lr | 0.158 | 0.158 | 0.237 |

- The changes sit in the locate-then-edit methods, where Rewrite was the binding gate: their
  layer windows move one to five layers deeper once the judge stops failing correct answers
  there. Qwen accounts for 7 of the 16.
- The training methods are untouched apart from one FT-M layer (Olmo 21 vs 20, 0.7 points):
  their binding gate is Locality, which the judge does not decide.
- A round-1 change means the later rounds of that pair were swept around the old value, so for
  those pairs the final values in `docs/hparam_step3/state.json` are uncertain beyond what a
  replay can show. Section 6 says what to do about it.

## 2. Method or model?

Share of the variance across the 36 method x model cells (best gate-passing run of steps 2-3,
corrected scores):

| Score | Method | Model | Method x model |
|---|---|---|---|
| **Objective** | 25% | **42%** | 33% |
| Rewrite | **70%** | 3% | 27% |
| Paraphrase | **41%** | 21% | 38% |
| Generalizability | 28% | **39%** | 32% |
| Cross-lingual | **60%** | 16% | 24% |
| Propositional consistency | 19% | **60%** | 22% |
| Locality | **50%** | 10% | 41% |
| Answer diversity | **69%** | 22% | 8% |
| Grammar | 25% | 18% | 57% |

Best gate-passing objective per cell (v3 in brackets):

| Method | Llama | Mistral | Olmo | Qwen | Mean |
|---|---|---|---|---|---|
| LoRA | 72 (72) | 57 (60) | 61 (58) | 65 (62) | 63.8 |
| LoCo | 71 (72) | 53 (53) | 53 (52) | 69 (65) | 61.5 |
| FT-M | 61 (59) | 61 (64) | 57 (58) | 59 (57) | 59.5 |
| IFMET | 74 (73) | 52 (55) | 54 (53) | 57 (51) | 59.2 |
| FiDAL | 66 (65) | 60 (58) | 52 (50) | 57 (52) | 58.8 |
| FiNE | 59 (61) | 59 (61) | 61 (59) | 55 (54) | 58.5 |
| ROME | 64 (63) | 59 (60) | 42 (41) | 57 (49) | 55.5 |
| AlphaEdit | 60 (60) | 54 (50) | 47 (46) | 51 (45) | 53.0 |
| LTI | 57 (57) | 53 (55) | 40 (41) | 57 (56) | 51.8 |
| **Mean** | **64.9** | **56.4** | **51.9** | **58.6** | |

- **Whether the edit takes, and what it costs, is a method property.** Method explains most of
  Rewrite, Cross-lingual, Locality and Answer diversity.
- **Reasoning from the new fact is mostly a model property.** Propositional consistency (60%
  model) and Generalizability (39%) carry the objective, so the objective is 42% model and
  25% method. Llama leads on almost every method; Olmo trails.
- **The models are not a neutral control.** A third of the variance is the interaction:
  method rankings change from model to model (IFMET is first on Llama and last on Mistral;
  ROME is fifth on Llama and second to last on Olmo).
- This repeats the v3 finding (`docs/hparam_analysis.md`, section 5: model 45%, method 28%),
  so it is not caused by the judge.

## 3. Topic and record

Share of the variance in per-record scores (the 36 best configurations x 40 records):

| Score | Method | Model | Topic | Record within topic | Rest (interactions, per-record noise) |
|---|---|---|---|---|---|
| Objective | 4% | 3% | 4% | **30%** | 59% |
| Rewrite | 3% | 0% | 1% | 6% | 90% |
| Paraphrase | 3% | 1% | **15%** | 18% | 62% |
| Generalizability | 2% | 3% | 4% | 27% | 65% |
| Cross-lingual | 8% | 3% | **10%** | 14% | 65% |
| Propositional consistency | 1% | 4% | 3% | 25% | 67% |
| Locality | 2% | 0% | 3% | 25% | 69% |

Mean per topic (x100, sorted by objective):

| Topic | Rewrite | Paraphrase | Generalizability | Cross-lingual | Propositional | Locality | Objective |
|---|---|---|---|---|---|---|---|
| biology | 96 | 72 | 63 | 30 | 53 | 74 | 53 |
| finance | 93 | 88 | 63 | 45 | 37 | 80 | 56 |
| physics | 96 | 78 | 63 | 41 | 50 | 68 | 56 |
| history | 97 | 80 | 70 | 49 | 56 | 81 | 61 |
| geography | 97 | 86 | 67 | 54 | 51 | 82 | 62 |
| literature and arts | 94 | 92 | 70 | 48 | 53 | 82 | 63 |
| people | 97 | 95 | 59 | 61 | 50 | 71 | 63 |
| technology | 94 | 63 | 75 | 60 | 54 | 73 | 63 |
| grammar | 92 | 38 | 81 | 78 | 60 | 80 | 67 |
| mathematics | 100 | 89 | 60 | 70 | 60 | 75 | 68 |

- **Topic matters little; the individual record matters a lot.** Topic is 4% of the objective,
  the record within its topic 30%. With 4 records per topic, part of even the topic share is
  record noise.
- The two real topic effects: grammar paraphrases are hard (38; the paraphrase of a word-form
  question rarely carries the edit), and biology's cross-lingual questions rarely carry it
  (30).
- Hardest records for Rewrite: `grammar-replace-0004` (77) and `technology-replace-0004` (79).
- Within one setting most of the per-record variation is per-record noise (59-90%): each record
  is a handful of yes/no outcomes. This is why 40 records still leave a 2-4 point optimism in a
  pick (`docs/hparam_analysis.md`, section 6).

## 4. Which settings matter, and which way

### Globally: step 1 (two levels, every other setting crossed, 10 edits)

Main effect on the objective (high level minus low level, points) per model. `*` beyond
Lenth's margin, `**` beyond the simultaneous margin. **Call:** HIGH or LOW when that level wins
on 3-4 models and loses on none; model-dependent when significant effects disagree in sign;
inert when nothing is significant or every effect is under 1.5. The last three columns are
the mean effect on the gate pass rate, Rewrite and Locality (points), which say what the
setting costs.

| Method | Setting | Low / high | Call | Llama | Mistral | Olmo | Qwen | Gate pass | Rewrite | Locality |
|---|---|---|---|---|---|---|---|---|---|---|
| FT-M | norm_constraint | 1.5e-4 / 5e-4 | HIGH | +10** | +10** | +15** | +16** | -28 | +4 | -13 |
| | layers | L8 / L21 (Qwen L9 / L24) | model-dependent | -6** | -14** | +15** | +16** | +6 | +1 | +5 |
| | lr, weight_decay, num_steps | | inert or near (<= 2) | | | | | | | |
| LoRA | lr | 5e-5 / 5e-4 | HIGH | +17** | +15** | +19** | +23** | -21 | +22 | -23 |
| | lora_alpha | 8 / 64 | HIGH | +11** | +13** | +12** | +15** | -9 | +16 | -14 |
| | target modules | q,v / up,down,gate | HIGH (MLP) | +12** | +6* | +8** | +13** | -1 | +10 | -8 |
| | layers | first / second half | model-dependent | 0 | -7* | +11** | +9** | +2 | +5 | -5 |
| | weight_decay | 0.01 / 0.1 | LOW | -5* | -5* | -9** | -5* | +16 | -1 | +9 |
| | rank | 4 / 32 | LOW | -5* | -5* | -8** | -4 | +18 | -1 | +9 |
| | num_steps | 12 / 50 | higher on 2 models | +6* | +3 | +1 | +7* | +37 | +20 | -1 |
| LoCo | lr | 9e-5 / 9e-4 | HIGH | +18** | +5* | +28** | +30** | -23 | +18 | -45 |
| | num_steps | 6 / 50 | HIGH | +13** | +10** | +19** | +20** | 0 | +26 | -26 |
| | lora_alpha | 4.8 / 48 | HIGH | +5** | +1 | +15** | +14** | -19 | +9 | -23 |
| | constraint | implication / all | LOW (implication) | -5** | -6** | -4** | -4* | +3 | -2 | +6 |
| | target modules | attention / attention + MLP | HIGH | +1 | +4* | +5** | +6** | 0 | +4 | -6 |
| | rank, completion_weight, n_implications, implication tokens | | inert or near (<= 2) | | | | | | | |
| FiNE | lr | 3e-4 / 3e-3 | HIGH | +8** | +5** | +11** | +16** | +14 | +10 | -5 |
| | neuron_num | 2 / 10 | HIGH | +6** | +3** | +9** | +12** | +14 | +10 | -3 |
| | early_stop_prob | 0.7 / 0.99 | HIGH | +5** | +4** | +7** | +6** | -2 | +1 | -1 |
| | epochs | 25 / 200 | HIGH | +2** | 0 | +3** | +4** | +17 | +10 | 0 |
| | last_layer | 1 / 6 | model-dependent | +6** | +1** | -1* | +1** | -2 | +3 | -3 |
| | alpha, beta, gamma | | inert | | | | | | | |
| ROME | clamp_norm_factor | 1.2 / 12 | HIGH | +15** | +10** | +11** | +5** | -2 | +3 | -18 |
| | v_num_grad_steps | 12 / 50 | HIGH | +2* | 0 | +3** | +3* | +62 | +19 | -1 |
| | layers | L3 / L7 (Mistral L8) | model-dependent | +1 | -1 | -3** | +9** | +4 | +3 | -4 |
| | kl_factor, v_lr, v_weight_decay | | near inert (<= 3) | | | | | | | |
| AlphaEdit | v_lr | 0.05 / 0.5 | model-dependent | -14** | +2* | -2** | +5** | -20 | -16 | -13 |
| | clamp_norm_factor | 1.2 / 12 | model-dependent | -3** | +6** | +7** | +2 | -16 | -16 | -18 |
| | layers | L2-6 / L6-10 | model-dependent (late for Qwen) | -4** | -3* | -1** | +10** | +1 | +1 | -4 |
| | L2 | 0.1 / 10 | LOW | -3* | -2* | -4** | -4* | -13 | -8 | +4 |
| | nullspace_threshold | 0.002 / 0.2 | model-dependent (high for Qwen) | -2* | +1 | +1** | +8** | -2 | +2 | -6 |
| | v_num_grad_steps | 12 / 50 | higher for Qwen | -1 | +1 | +1* | +6** | +13 | +7 | -1 |
| | kl_factor, v_weight_decay, mom2_update_weight | | inert | | | | | | | |
| FiDAL | candidate layers | L2-8 / L7-13 | model-dependent (early, late for Qwen) | -8** | -5** | -5** | +6** | -9 | -2 | -4 |
| | clamp_norm_factor | 1.2 / 4 | HIGH | +6** | +9** | +7** | +2 | -31 | -5 | -13 |
| | v_lr | 0.15 / 5 | model-dependent | -1 | +1* | -4** | +4** | -12 | -4 | -1 |
| | mom2_update_weight | 1,500 / 15,000 | lower (3 models) | -4** | -2* | -1* | -1 | -12 | -4 | +3 |
| | top_k, kl_factor | | small (<= 4) | | | | | | | |
| | v_num_grad_steps | 25 / 100 | inert | | | | | | | |
| IFMET | nll_loss_factor | 0.3 / 10 | HIGH | +8** | +5* | +6** | +7** | +8 | +6 | -5 |
| | v_lr | 0.02 / 0.2 | HIGH | +5** | +1 | +4* | +13** | -6 | -3 | -10 |
| | mom2_update_weight | 1,500 / 15,000 | LOW | -3** | -4* | -2 | -4** | +16 | +2 | +5 |
| | kl_factor, grad steps, n_support, layers, clamp, deep layers | | small (<= 6, mostly <= 3) | | | | | | | |
| LTI | layers | L2-6 / L6-10 | model-dependent (early, late for Qwen) | -10** | -4** | -2 | +9** | -3 | -2 | -9 |
| | clamp_norm_factor | 1.2 / 12 | HIGH | +6** | +10** | +4* | +2* | -22 | -11 | -17 |
| | v_lr, v_num_grad_steps | | model-dependent (higher for Qwen) | | | | | | | |
| | KL weights, mom2, nll_factor, midlayers | | inert or near (<= 3) | | | | | | | |

Over all 70 method/setting pairs: 18 HIGH, 5 LOW, 12 inert, 35 model-dependent (many of those
only because one model, usually Qwen, goes the other way or one effect is tiny). The step-1
effects hardly moved with the judge correction: the mean absolute effect per setting under v3
is within 1-1.5 points of the corrected one for every setting. The step-1 reading
in `docs/hparam_analysis.md` stands, with one correction: LoCo's constraint. That document
says "all" is better; both judges say "implication" gives the higher objective (by 4-7 points)
and "all" the higher Locality (+5 to +8) and more gate passes on 3 of 4 models. The final values
use "all" on every model; with the Locality gate at 0.7 that can still be the right pick, but
it is a trade-off, not a win.

### Locally: step 3 (8-10 values around the pick, 40 records)

Spread of the objective across the values that pass the gates, and where the corrected pick
sits:

| Method | Setting | Objective spread (points) | Objective vs strength among passing values (rank correlation) | Passing values in the lower / upper half of the range | Pick |
|---|---|---|---|---|---|
| LoCo | lr | 19.6 | +1.00 | 6 / 7 | interior (4 models) |
| LoRA | lr | 18.9 | +0.98 | 13 / 8 | interior |
| FT-M | norm_constraint | 16.7 | +0.91 | 15 / 11 | interior |
| FiDAL | clamp_norm_factor | 15.2 | +0.93 | 14 / 9 | interior |
| LoCo | num_steps | 14.6 | +0.88 | 7 / 14 | interior |
| FiDAL | candidate layers | 10.3 | +0.44 | 13 / 13 | interior |
| ROME | clamp_norm_factor | 9.6 | +0.71 | 15 / 5 | interior |
| LTI | layers | 9.1 | -0.38 | 16 / 19 | interior |
| AlphaEdit | clamp_norm_factor | 8.8 | +0.78 | 10 / 9 | interior |
| ROME | layers | 8.7 | +0.46 | 14 / 11 | interior |
| LoRA | layers | 7.5 | +0.70 | 11 / 10 | edges on 3 models |
| FiDAL | v_lr | 7.6 | +0.41 | 14 / 13 | interior on 3 |
| IFMET | layers | 7.4 | +0.33 | 12 / 13 | interior |
| AlphaEdit | layers | 7.3 | +0.38 | 10 / 8 | interior |
| LTI | nll_factor | 6.9 | +0.64 | 16 / 16 | interior |
| FT-M | lr | 6.7 | +0.48 | 13 / 8 | interior |
| AlphaEdit | v_lr | 6.3 | +0.45 | 7 / 6 | interior |
| FT-M | layers | 5.4 | -0.68 | 12 / 16 | interior |
| FiNE | neuron_num | 5.1 | +0.76 | 15 / 9 | interior |
| ROME | v_lr | 4.7 | +0.44 | 12 / 14 | interior |
| IFMET | v_lr | 4.3 | +0.28 | 13 / 13 | interior |
| LTI | v_lr | 4.2 | +0.48 | 15 / 16 | interior |
| FiNE | lr | 4.2 | +0.90 | 15 / 2 | interior |
| IFMET | nll_loss_factor | 2.7 | +0.26 | 12 / 13 | interior |
| AlphaEdit | nullspace_threshold | 2.1 | -0.11 | 1 / 3 | interior (Qwen only) |

By family, mean spread: strength (lr, steps, clamp, norm_constraint, neuron count) 9.8 points,
where (layers) 8.0, training signal (nll weights) 4.8. A setting with no effect still shows
about 3.6 points across 8 values from seed noise alone.

### What this says, in short

- **Strength first.** The strength settings are where most of the objective is decided:
  lr for LoRA and LoCo, norm_constraint for FT-M, clamp for ROME, FiDAL and LTI, lr and neuron
  count for FiNE.
- **High, until a gate cuts it off.** Among passing values the objective rises with strength
  almost everywhere (rank correlation +0.7 to +1.0 for the main dials), while fewer of the high
  values pass. For the training methods the gate that cuts is Locality; for the locate-then-edit
  methods Rewrite drops or Locality falls at the top. The tuned value is therefore the strongest
  value that still passes, which makes it depend on the gate thresholds.
- **Settings that should be low:** LoRA's weight decay and rank, AlphaEdit's L2, IFMET's and
  FiDAL's mom2_update_weight, and the training signal in LoCo (implication, see above).
- **Inert for single edits:** the KL weights, v_weight_decay, FiNE's alpha/beta/gamma, LTI's
  midlayers, LoCo's implication count and length, AlphaEdit's mom2_update_weight. These were
  built for sequential or batch editing; they can be frozen.
- **The ranges were wide enough.** Every step-3 pick fell inside the tried range except LoRA's
  layer window, which sits at an edge on 3 of 4 models.

## 5. Layers

Corrected step-3 layer pick per method and model, as a share of the model's depth (Qwen has 36
layers, the others 32). Low is under a third of the depth, high over two thirds. Step 3 swept a
window around the step-2 pick (the "Tried" column), not the whole model; step 1 (section 4)
gives the global low-versus-high comparison.

| Method | Llama | Mistral | Olmo | Qwen |
|---|---|---|---|---|
| ROME | L5 (0.16, low) | L4 (0.12, low) | L2 (0.06, low) | L8 (0.22, low) |
| AlphaEdit | L2-6 (0.12, low) | L3-7 (0.16, low) | L8-12 (0.31, low) | L8-12 (0.28, low) |
| FiDAL (candidate band) | L4-10 (0.22, low) | L3-9 (0.19, low) | L4-10 (0.22, low) | L6-12 (0.25, low) |
| IFMET (first edit) | L2-6 (0.12, low) | L2-6 (0.12, low) | L4-8 (0.19, low) | L7-11 (0.25, low) |
| LTI | L3-7 (0.16, low) | L4-8 (0.19, low) | L4-8 (0.19, low) | L8-12 (0.28, low) |
| FT-M | L16 (0.50, middle) | L7 (0.22, low) | L21 (0.66, middle) | L24 (0.67, middle) |
| LoRA (window) | L0-15 (low half) | L0-15 (low half) | L16-31 (high half) | L9-26 (middle) |

Gate-passing layers out of those tried, and the objective spread among them:

| Method | Llama | Mistral | Olmo | Qwen |
|---|---|---|---|---|
| ROME | 8/9, 7 pts | 3/9, 7 | 9/9, 10 | 5/9, 11 |
| AlphaEdit | 5/9, 10 | 5/9, 7 | 2/9, 0 | 6/9, 11 |
| FiDAL | 6/9, 11 | 8/9, 7 | 9/9, 9 | 3/9, 14 |
| IFMET | 5/9, 8 | 9/9, 8 | 8/9, 8 | 3/9, 6 |
| LTI | 8/9, 7 | 9/9, 8 | 8/9, 11 | 10/13, 11 |
| FT-M | 6/10, 8 | 5/9, 6 | 9/9, 3 | 8/9, 4 |
| LoRA | 2/9, 1 | 1/9, - | 9/9, 16 | 9/9, 6 |

- **All five locate-then-edit methods edit early layers on every model** (6-31% of depth), in
  line with the causal-tracing picture of early-to-middle MLPs holding subject facts. Qwen sits
  2-4 layers deeper than the others (about a quarter of its depth against an eighth to a fifth),
  and step 1 agrees: the later window wins for Qwen and the earlier one for the other models
  (AlphaEdit, FiDAL, LTI; for ROME only Olmo against Qwen, Llama and Mistral are flat).
- **FT-M edits the middle to upper middle** (half to two thirds of the depth) on Llama, Olmo and
  Qwen; Mistral prefers layer 7. In step 1 the late layer wins by 15-16 points on Olmo and
  Qwen and the early layer by 6-14 on Llama and Mistral, so FT-M's layer needs a per-model value.
- **LoRA has no common answer:** the first half on Llama and Mistral (where only 1-2 of 9
  windows pass the gates at all), the second half on Olmo, the middle on Qwen.
- **The layer matters, but less than the strength:** 6-14 points across passing layers for most
  pairs, against 15-20 for the main strength dials.

## 6. What to carry into the re-tuning

1. **Freeze the inert settings** listed in section 4 at their centre values; do not sweep them.
2. **Sweep one strength dial per method, as high as the gates allow,** and report the
   objective-versus-Locality frontier as well as the gated pick: the pick moves with the gate
   threshold.
3. **Layers per model, early for locate-then-edit methods.** Start their windows at 12-25% of
   the depth (Qwen at the upper end); FT-M's layer is per model (middle for Llama, Olmo, Qwen;
   early for Mistral); LoRA's window needs a fresh sweep.
4. **Decide LoCo's constraint deliberately:** implication for the objective, all for Locality.
5. **Expect the model to dominate the reasoning scores.** If the paper compares methods, compare
   them within each model, or report method rankings per model; the method x model interaction
   is a third of the variance.
6. **Records, not topics.** Topic balance matters little; the spread between individual records
   is what limits precision. More records per topic will tighten picks more than more topics.
7. **The v1 final values** (`docs/hparam_step3/state.json`) are stale for the pairs in section 1,
   above all the locate-then-edit methods on Qwen. Since the dev split is being revamped and
   tuning relaunched, treat them as a starting region, not as final values.

## Reproducing

Scripts in `analysis/`, run from the project root with `HP_REJUDGE_DIR` set to a scratch folder
(intermediate tables) and `HP_REJUDGE_LISTS` to the folder holding the run lists
(`v1_runs_all.txt`: one archived steps 2-3 run directory per line):

| Script | Does | Section |
|---|---|---|
| `collect.py v1` | every re-judged v1 run: the 8 scores under v4 and, from `judge_v3_backup/`, under v3 -> `runs_v1.pkl` | data |
| `replay.py` | replays the 96 step-3 decisions with both score sets | 1 |
| `var.py` | best gate-passing run per method x model, variance shares | 2 |
| `perrec.py`, `topic.py` | per-record scores of steps 2-3, topic and record shares | 3 |
| `fact.py`, `fact_report.py` | step-1 main effects (Lenth), calls | 4 |
| `sens.py` | step-3 spread and direction per setting | 4 |
| `layers.py` | step-3 layer picks as a share of depth | 5 |
| `residual.py` | sentence answers the v4 judge still misses | trust |
