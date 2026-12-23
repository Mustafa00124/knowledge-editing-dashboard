# ABox hyperparameter studies

| Category | Stages | Split | Purpose |
|---|---|---|---|
| Dev split HP tuning | 1–5, including 5A and 5B | 40 ABox revisions on `dev_abox_revision` | Screen methods, refine settings and freeze [specific configurations](hparam_tuning_llama/step5/winners.json). |
| HP ablation | [6 · Parameter sharing](hparam_tuning_llama/step6/three_way/README.md) | 60 main ABox base revisions on `test_abox_base` | Compare specific, mild and aggressive sharing. Exclude the 20 premise revisions. |

The [main profile](main_configs/README.md) incorporates four approved Stage 7 changes following the [Stage 7 and 8 review](main_configs/stage7_8_review.md).
The Stage 6 comparison remains frozen. Record future ablations as separate stages, with their own split, plan and results.

## Dev split HP tuning · Stages 1–5

Llama-3.1-8B-Instruct joins Qwen3-4B and SmolLM3-3B as the third main model.
The tuning stages use the same 40 dev records (four per topic, slots d101–d104).
The earlier [v3 study](hparam_tuning_v3.md) used a different design.

Methods: all ten in step 1 (user, 2026-12-16). The ten-to-five cut in tuning v3 came from Qwen3-4B and
SmolLM3-3B only, so step 1 makes it again for Llama.

## Step 1: wide screen

Three levels of each method's evidence-backed settings, full grid, as in v3 step 1. The levels are centred on
the **archived Llama picks** (old tuning step 3, `docs/archive/tuning-2026-11/hparam_step3/state.json`, run on
the old 40-record dev before the dataset revamp) and reach to where tuning v3 ended for Qwen3-4B and SmolLM3-3B
(`docs/hparam_tuning_v3/step4_final.json`). Llama has 32 layers (0-31).

| Method | Levels | Archived Llama pick | v3 finals (Qwen / SmolLM3, 36 layers) | Runs |
|---|---|---|---|---|
| FT-M | layer 8 / 16 / 24; norm_constraint 3e-4 / 3e-3 / 3e-2 | layer 16, norm 2.7e-4 (24 steps) | layer 17 / 8, norm 0.03 / 0.02 | 9 |
| LoRA | lr 5e-5 / 3e-4 / 2e-3; band L0-15 / L8-23 / L16-31 | lr 5e-5, L0-15 | lr 6e-4 / 3e-4, L3-20 / L0-17 | 9 |
| LoCo | lr 5e-5 / 3e-4 / 2e-3; band L0-15 / L8-23 / L16-31 | lr 6e-5 (attention adapter) | lr 5e-4, L9-26 / L0-17 | 9 |
| AlphaEdit | window L3-7 / L10-14 / L17-21; clamp 1.5 / 4 / 10; v_lr 0.05 / 0.5 / 2.5 | L3-7, clamp 3.8, v_lr 0.05 | L2-6 / L7-11, clamp 8 / 4, v_lr 2.5 | 27 |
| LTI | window L3-7 / L10-14 / L17-21; clamp 1.2 / 4 / 10; nll_factor 0.125 / 9 | L3-7, clamp 1.2, nll 9 | L8-12 / L3-7, clamp 10, nll 3.5 / 7.5 | 18 |
| FiNE | lr 3e-4 / 3e-3 / 3e-2; neurons 5 / 15 / 45 | lr 3e-3, 15 neurons | cut in v3 step 1 | 9 |
| ROME | layer 5 / 13 / 21; clamp 2 / 6 / 12 | layer 5, clamp 5.7 | cut | 9 |
| SADR | ROME's levels; sadr_weight 1e-3 / 1e-2 / 1e-1 | never tuned | cut | 27 |
| FiDAL | pool L1-10 / L1-20 / L1-30; clamp 1.5 / 4 / 10 | pool L2-8, clamp 3.3 | cut | 9 |
| IFMET | nll 3 / 30 / 100; v_lr 0.05 / 0.2 / 1.0 (L4-8, deep L18-22, clamp 4) | nll 30, v_lr 0.2 | cut | 9 |

135 runs, each on all 40 records. Setup runs (`docs/hparam_tuning_llama/setup/`, launched first): AlphaEdit's
null-space projections for its three windows, and covariance statistics for layers 15 and 25-30, which Llama
lacked (FiDAL's runs wait on them).

## Fixed

Everything not varied is held at tuning v3's fixed values (`make_tuning_v3_specs.FIXED`): 50 steps, early
stopping off (on 2026-12-16 `early_stop: false` was added to the Llama FT, AlphaEdit, LTI, ROME, SADR, FiDAL
and IFMET hparams files, and SADR `early_stop_loss` and FiNE `early_stop_prob` set to null as on Qwen; LoRA and
LoCo have no early stopping), generic regularisers 0, FT-M lr 5e-4, LoRA/LoCo MLP adapter rank 8 alpha
16, ROME-family KL 0.0625, mom2 update weight 15,000, AlphaEdit nullspace threshold 0.02. Llama's own values
where v3's depend on depth: LTI's mid layer 15 (the Llama hparams file; v3 used 17 of 36), loss layer 31.

## Step 1 rerun for Qwen3-4B and SmolLM3-3B

On 2026-12-17, v3 step 1's grids ran again for Qwen3-4B and SmolLM3-3B on `dev_abox_revision`, so all three
models' step-1 rankings compare on the same 40 records (`scripts/make_step1_rerun_specs.py`, labels "Step 1
rerun"). Ranked over the three models (best gate-passing run per method and model):
- On the v3 objective: LoCo, LoRA, FT-M, FiNE, AlphaEdit, ROME, IFMET, SADR, LTI, FiDAL.
- On concept + relational reasoning: LoCo, LoRA, IFMET, AlphaEdit, FT-M.

## Step 2 (2026-12-18): five methods, three models, two levels

Methods (user, 2026-12-18, chosen for DL reasoning): **LoCo, LoRA, FT-M, AlphaEdit, IFMET**, i.e. the concept +
relational top five. IFMET's rewrite fails on every model in step 1 (0.67-0.89), so its grid tests a stronger
edit. The design is v3 step 2's: two levels per setting, full 2^k, placed by the same two rules (winner at the
grid's edge: straddle it; optimum between a weak and a failing level: both levels in the gap). Specs:
`scripts/make_step2_abox_specs.py` -> `docs/hparam_tuning_llama/step2/` (labels "ABox step 2").

| Method | Qwen3-4B and SmolLM3-3B | Llama-3.1-8B | Why |
|---|---|---|---|
| FT-M | layer L3 / L8; norm 5e-3 / 2e-2 | layer L3 / L8; norm 6e-4 / 1.5e-3 | L4 (L8 on Llama) won at the grid's lower edge; norm 1e-2 won at the top edge; Llama passes at 3e-4 and breaks locality at 3e-3 |
| LoRA, LoCo | lr 2e-4 / 5e-4; band L0-17 / L9-26 | lr 1e-4 / 2e-4; band L0-11 / L4-19 | lr: the lower level passes, the next fails locality; Llama's L0-15 won and is the earliest band possible. LoRA keeps LoCo's levels |
| AlphaEdit | window L1-5 / L4-8; clamp 2 / 5; v_lr 0.5 / 2.5 | window L1-5 / L4-8; clamp 2 / 3; v_lr 0.5 / 2.5 | L2-6 / L3-7 won at the lower edge; clamp 3 won and 9 fails (Llama: 1.5 won, 4 fails) |
| IFMET | window L1-5 / L4-8; clamp 8 / 16; nll 10 / 100; v_lr 2.5 fixed | same, v_lr 0.05 fixed | rewrite fails at clamp 4, and v3's clamp 8 got Qwen to 0.86-0.88; v_lr is now set in the spec |
| ROME (added) | layer L2 / L8; clamp 4 / 8 | same | the earliest layer won everywhere at the edge and is the only one that retracts; clamp between each model's winner and the level that fails locality |

84 runs (28 per model), each on all 40 records.

**IFMET replaced by ROME (2026-12-18).** IFMET failed rewrite in all 24 step-2 runs (best 0.79-0.85). Most misses
were other, none or unclear answers rather than the original, and the stronger clamp hurt locality (0.30-0.68) and
grammar (0.22-0.86). The user chose ROME instead, as a standard method that retracts well (0.65 in step 1; LTI,
the other portability editor, keeps little reasoning or retraction at high locality). ROME adds 12 runs (96 in all). AlphaEdit's projections for L1-5 and L4-8 are warmed up first
(`setup/alphaedit_projections_step2__*.json`). Selection as in step 1 (below).

## Step 3 (launched 2026-12-19): one setting at a time, finer values

Same design and pick rule as tuning v3 step 3 (docs/hparam_tuning_v3.md), on the same 40 records, for LoCo, LoRA,
FT-M, AlphaEdit and ROME on all three models. Picks use the v3 objective (the user's choice, 2026-12-19; picking
on concept + relational reasoning would have moved 8 of the 15 starts, mostly to earlier layers). Each method x
model starts from its step-2 pick plus the step-2 fixed settings and sweeps its settings in order; the winner of
each sweep (gates, then objective, within 3 points the value closest to the current one) is held for the next. A
pick at the lowest or highest value tried gets one extension of two values past that edge.

| Method | Order: setting | Start (Qwen3-4B / SmolLM3-3B / Llama-3.1-8B) | Values |
|---|---|---|---|
| LoCo | 1 band | L0-17 / L0-17 / L4-19 | bands as wide as the start, every 3 layers (every 2 on Llama), 7 values |
| | 2 lr | 5e-4 / 2e-4 / 1e-4 | 5e-5 to 7e-4 (Llama 3e-5 to 4e-4), 8 values |
| LoRA | 1 band | L0-17 / L0-17\* / L0-11 | as LoCo |
| | 2 lr | 2e-4 / 2e-4\* / 1e-4 | as LoCo |
| FT-M | 1 layer | L8 / L3 / L8 | 4, 6, 7, 8, 9, 10, 12, 14 (SmolLM3 1, 2, 3, 4, 5, 6, 8, 10) |
| | 2 norm_constraint | 5e-3 / 5e-3 / 6e-4 | 1e-3 to 1.5e-2 (Llama 2e-4 to 1.5e-3), 8 values |
| AlphaEdit | 1 window (5 layers) | L4-8 for all | L1-5 to L8-12 |
| | 2 v_lr | 2.5 / 0.5 / 2.5 | 0.25, 0.5, 1, 1.5, 2, 2.5, 3.5, 5 |
| | 3 clamp_norm_factor | 2 for all | 1, 1.5, 2, 2.5, 3, 4, 5, 6 |
| ROME | 1 layer | L8 for all | 3, 4, 5, 6, 7, 8, 10, 12 |
| | 2 clamp_norm_factor | 4 / 4 / 8 | 2, 3, 4, 5, 6, 8, 10, 12 |

\* No step-2 run passes every gate (locality 0.69 at the lowest lr): it starts from that run, flagged; lr goes
down to 5e-5.

About 86 runs per model, 258 in all (more with extensions); the first sweeps are 113 runs. **Running it:**
`scripts/tuning_abox_step3.py` (`--init` wrote the start state and launched every first sweep; each later call
picks finished settings and launches the next). The dashboard backend calls it every 10 minutes
(`dashboard/backend/periodic.local.json`, log `dashboard/logs/periodic_abox_step3.log`). State and the log of
picks: `docs/hparam_tuning_llama/step3/state.json`, `picks.md`; specs in `step3/specs/`.

## Step 4 · Interactions

The [interaction grid](hparam_tuning_llama/step4/README.md) crosses three values of every Step 3 parameter.
All 15 method and model pairs must have complete results and a passing winner before Step 5 starts.

## Step 5 · Remaining parameters

The [Step 5 plan](hparam_tuning_llama/step5/README.md) uses each Step 4 winner as a fixed baseline for 5A
and 5B. The dashboard timer runs `scripts/tuning_abox_finish.py --watch`. The automation ends with the
dev selections. Main configurations and test evaluation are separate decisions.

## Dev selection

From Step 4 onward, [non-target scoring](hparam_tuning_llama/step4/README.md#selection)
applies to rewrite and all four objective terms, including reused runs. Each question
already answered with its edited target before editing is excluded independently.

As tuning v3: gates rewrite >= 0.9, fluency (answer diversity) >= 0.75 and judge grammar >= 0.9 of the unedited
model, locality >= 0.7; objective the equal-weight mean of paraphrase, portability, cross-lingual and
propositional consistency.


## HP ablation · Stage 6

The [three-way plan](hparam_tuning_llama/step6/three_way/plan.json) contains 15 method/model pairs
and 45 comparisons. Identical settings share runs, so the [report](hparam_tuning_llama/step6/three_way/comparison.json)
covers 32 distinct jobs. The original 80-record plan was cancelled. The ablation uses the same non-target
objective as Stage 5. Its scores describe the comparison on these records and do not feed the tuning scripts.
