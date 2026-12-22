# Tuning v3: four steps (design, 2026-11-28; steps 3 and 4 added 2026-11-29)

Models: Qwen3-4B (hybrid) and SmolLM3-3B (hybrid), thinking off; both have 36 layers. Methods: the 10 core
methods (FT-M, LoRA, LoCo, FiNE, ROME, SADR, AlphaEdit, FiDAL, IFMET, LTI). Tuning edits revision and
expansion records only; contraction (delete) is not tuned on. Specs: `scripts/make_tuning_v3_specs.py` ->
`docs/hparam_tuning_v3/`.

| Step | Records (split) | Methods | Design | Runs |
|---|---|---|---|---|
| 1 | **20 revision records** (`dev_step1`: per topic the concept fact d101 and the role fact d103) | all 10 | 3 levels of each method's evidence-backed settings, full grid | 252 |
| 2 | **all 120 dev records** (`dev`: every revision and expansion record) | FT-M, LoCo, LoRA, AlphaEdit, IFMET, LTI | 2 levels around each method's step-1 winner, full 2^k | 72 |
| 3 | all 120 dev records | LoCo, LoRA, FT-M, AlphaEdit, LTI (IFMET dropped) | the settings that matter, one at a time, 7-8 finer values each, from the step-2 picks | about 160 |
| 4 | all 120 dev records | the same 5 | the settings held fixed so far (regularisers, KL terms, adapter shape, method-defining terms), one at a time, from the step-3 values | to plan |
| 5 | **all 600 test records** | the same 5 | the step-4 configs per method and model (specific) vs. one shared value per family where it works (shared); comparison, not tuning | 20 |

Every run edits every record of the split it names. `dev_step1` is a named, listed split (in
`splits/SidsDataset/records.json` and in every step-1 run label); there is no hidden subset, and a sweep on
Sid's Dataset refuses a ds_size other than full (setup sweeps aside, which only build caches).

## Rules

1. **Vary only settings with evidence that they matter** (the strength and location settings that moved the
   objective in the earlier tuning, `docs/archive/tuning-2026-11/hparam_analysis.md`, section 3), plus SADR's own
   weight (SADR has never been tuned).
2. **Wide, shared levels**, so methods are compared on the same grid.
3. **Everything else fixed; nothing optional may confound:** generic regularisers that are not part of a
   method's definition are 0 (weight decay, value weight decay, dropout, FT-M's KL term); method-defining terms
   keep the authors' values.
4. **Same budget for every method:** 50 optimisation steps, early stopping off.

## Step 1 levels (low / middle / high)

| Method | Factors | Runs per model |
|---|---|---|
| FT-M | layer L4 / L18 / L32; norm_constraint 1e-4 / 1e-3 / 1e-2 | 9 |
| LoRA | lr 1e-4 / 1e-3 / 1e-2; adapter band L0-11 / L12-23 / L24-35 | 9 |
| LoCo | lr 1e-4 / 1e-3 / 1e-2; adapter band L0-11 / L12-23 / L24-35 | 9 |
| FiNE | lr 1e-4 / 1e-3 / 1e-2; neuron_num 5 / 20 / 80 | 9 |
| ROME | layer L4 / L18 / L32; clamp 1 / 3 / 9 | 9 |
| SADR | layer L4 / L18 / L32; clamp 1 / 3 / 9; sadr_weight 1e-3 / 1e-2 / 1e-1 | 27 |
| AlphaEdit | window L2-6 / L16-20 / L30-34; clamp 1 / 3 / 9; v_lr 0.1 / 0.5 / 2.5 | 27 |
| FiDAL | candidate pool L1-11 / L1-22 / L1-34 (it picks its own layer per fact; recorded); clamp 1 / 3 / 9 | 9 |
| IFMET | nll_loss_factor 1 / 10 / 100; v_lr 0.1 / 0.5 / 2.5 | 9 |
| LTI | window L2-6 / L16-20 / L30-34; clamp 1 / 3 / 9 | 9 |

A "window" is 5 consecutive layers that share one MEMIT-style edit; an adapter band is the layers LoRA/LoCo
attach adapters to. 126 runs per model, 252 in all, each on 20 records.

## Step 2 (2026-11-29): five methods, two levels, all 120 records

Kept after step 1 (`docs/hparam_tuning_v3/step1_ranking.md`, after bug 22): **FT-M, LoCo, AlphaEdit, IFMET,
LTI**: the three portability editors plus FT-M and the best-known locate-then-edit method. LoRA is dropped from
tuning at first (it is LoCo without the logic loss), then added back on LoCo's exact levels so the effect of the
logic loss can be read off directly. Two levels
around each step-1 winner, full 2^k, shared across methods where their good regions line up:

| Method | Factors (low / high) | Runs per model | Why these levels |
|---|---|---|---|
| FT-M | layer L8 / L16; norm_constraint 5e-3 / 2e-2 | 4 | models disagree (Qwen L18, SmolLM3 L4): the untried middle; 1e-2 won |
| LoCo | lr 2e-4 / 5e-4; adapter band L0-17 / L9-26 | 4 | 1e-4 passes but is weak, 1e-3 breaks locality: the optimum lies between; each band holds one model's winner |
| LoRA | lr 2e-4 / 5e-4; adapter band L0-17 / L9-26 | 4 | added 2026-11-29 as LoCo's counterpart without the logic loss: LoCo's levels exactly, so the two compare directly (its step-1 pattern matched LoCo's) |
| AlphaEdit | window L1-5 / L4-8; clamp 4 / 8; v_lr 0.5 / 2.5 | 8 | L2-6 won at the grid's edge: one step lower and higher; clamp around 3 |
| IFMET | first-edit window L1-5 / L4-8; clamp 4 / 8; nll_loss_factor 10 / 30 | 8 | rewrite never passed on Qwen with clamp held at 4: a stronger clamp |
| LTI | window L1-5 / L4-8; clamp 4 / 8; nll_factor 5 / 15 | 8 | nll 5 needed (0.125 always failed); clamp 3 (SmolLM3) to 9 (Qwen) |

Shared: the window L1-5 / L4-8 and clamp 4 / 8 (AlphaEdit, IFMET, LTI). 36 runs per model, 72 in all, each on the
120 dev records (split `dev`). AlphaEdit's projections for L1-5 and L4-8 are warmed up first
(`setup/alphaedit_projections_step2__*.json`). About 56 GPU hours (IFMET about 23 of them), 14 hours on 4 GPUs.

## How the step-2 levels were chosen (for the paper)

Step 2 places two levels per setting from the step-1 evidence (`docs/hparam_tuning_v3/step1_ranking.md`; 20
revision records, 3 levels per setting, full grid, after bug 22). Two rules decide most choices:

1. **Winner at the edge of the grid: straddle the edge.** If the best step-1 value was the lowest or highest
   tested, the optimum may lie beyond it, so step 2 tests one level just inside the winner and one beyond it.
2. **Optimum between two tested levels: place both levels in the gap.** If one tested value was too weak (it
   passes the gates but scores low) and the next too strong (it scores high but fails a gate), both step-2
   levels go between them.

Where the two models disagree, each model gets a level near its own winner. Where several methods share a good
region, they share levels, so a single value that wins across methods and models is a direct finding.

**FT-M.**
- norm_constraint **5e-3 / 2e-2**: 1e-2 won on both models (objective 0.679 Qwen3-4B, 0.724 SmolLM3-3B), 1e-3 was
  second and 1e-4 worst. 1e-2 was the highest value tested (rule 1).
- layer **L8 / L16**: the models disagree (Qwen3-4B best at L18 with L4 second; SmolLM3-3B best at L4 with L18
  second) and L32 was worst for both. L16 sits near Qwen's winner and L8 near SmolLM3's, and both probe the
  untested middle between L4 and L18.

**LoCo.**
- learning rate **2e-4 / 5e-4**: 1e-3 scored highest but failed grammar and locality on Qwen3-4B; 1e-4 passed every
  gate but scored lower (0.61, 0.63); 1e-2 destroyed locality (0.04). The optimum lies between 1e-4 and 1e-3
  (rule 2), and the two levels are log-spaced inside that gap.
- adapter band **L0-17 / L9-26**: the best bands were L12-23 (Qwen3-4B) and L0-11 (SmolLM3-3B); the late band
  L24-35 failed the gates on both. L0-17 contains SmolLM3's winner and L9-26 is centred on Qwen's, so each model
  keeps its winner, slightly widened; the late band is dropped.

**AlphaEdit.**
- layer window **L1-5 / L4-8**: the early window L2-6 won clearly on both models (L16-20 well behind, L30-34
  worse), and it was the earliest window tested (rule 1): one step earlier and one later.
- clamp **4 / 8**: clamp 3 was the best value passing every gate on both models; 9 scored higher on Qwen3-4B but
  failed locality. 4 sits just above the winner; 8 tests whether a stronger edit pays off on 120 records and is
  shared with IFMET and LTI.
- v_lr **0.5 / 2.5**: Qwen3-4B's best used 0.5 and SmolLM3-3B's 2.5, so both winners are kept.

**IFMET.**
- first-edit window **L1-5 / L4-8**: held at L4-8 in step 1; L4-8 is its known setting and L1-5 the early window
  that won for the other locate-then-edit methods.
- clamp **4 / 8**: held at 4 in step 1, where the edit never held on Qwen3-4B (rewrite 0.60 to 0.80 whatever the
  NLL weight or v_lr), the pattern of a strength cap. 4 repeats step 1; 8 doubles the allowed edit size.
- NLL weight **10 / 30**: on SmolLM3-3B 10 won and passed every gate, 100 was second but failed grammar, 1 was
  weaker (rule 2 between 10 and 100).

**LTI.**
- layer window **L1-5 / L4-8**: as for AlphaEdit, L2-6 won on both models at the edge of the grid (rule 1).
- clamp **4 / 8**: Qwen3-4B's best was 9 (0.644) with 3 close behind (0.635); SmolLM3-3B's best passing run used 3
  (its 9 scored higher but failed rewrite). The good range runs from about 3 to 9 depending on the model, and 4
  and 8 cover it.
- NLL weight **5 / 15**: every passing run used 5 and 0.125 always failed; 5 was the highest value tested (rule 1).

**Shared levels.** The window L1-5 / L4-8 and clamp 4 / 8 serve all three locate-then-edit methods (AlphaEdit,
IFMET, LTI), because their good regions coincide: early layers and a moderate clamp.

## Step 3 (launched 2026-11-29): one setting at a time, finer values, all 120 records

Methods: LoCo, LoRA, FT-M, AlphaEdit, LTI. IFMET is dropped: rewrite never passed on Qwen3-4B in 17 settings
(steps 1-2), and its step-2 runs on SmolLM3-3B ran at the file's v_lr 0.2 because the step-2 spec left v_lr out.

**Design.** Each method x model starts from its step-2 pick (best gate-passing run, `scripts/rank_methods.py`,
diversity floor 0.75) with the step-2 fixed settings. Its settings are swept one at a time, in the order below
(where to edit, then strength, then the training signal, because the location shifts the best strength). Each
sweep holds every other setting at the current value; its winner becomes the current value for the next sweep.

**Pick rule per sweep.** Values passing every gate (rewrite >= 0.9, diversity >= 0.75, grammar >= 0.9, locality
>= 0.7), ranked by the objective; among passing values within 3 points of the best, the one closest to the
current value (so noise does not move a setting). Nothing passing: the current value stays and the pick is
flagged. A pick at the lowest or highest value tried gets one extension of two more values past that edge.

| Method | Order | Setting | Start (Qwen3-4B / SmolLM3-3B) | Values |
|---|---|---|---|---|
| LoCo | 1 | adapter band (18 layers) | L9-26 / L0-17 | L0-17, L3-20, L6-23, L9-26, L12-29, L15-32, L18-35 |
| | 2 | lr | 5e-4 / 5e-4 | 2e-4, 3e-4, 4e-4, 5e-4, 6e-4, 7e-4, 8e-4, 1e-3 |
| LoRA | 1 | adapter band | L0-17 / L0-17 | as LoCo (same grids, so the logic loss can be read off directly) |
| | 2 | lr | 5e-4 / 5e-4 | as LoCo |
| FT-M | 1 | layer | L16 / L8 | Qwen3-4B 12, 14, 15, 16, 17, 18, 20; SmolLM3-3B 4, 5, 6, 7, 8, 9, 10, 12 |
| | 2 | norm_constraint | 0.02 / 0.02 | 1e-3, 2e-3, 3e-3, 5e-3, 1e-2, 2e-2, 3e-2, 5e-2 |
| AlphaEdit | 1 | window (5 layers) | L4-8 / L4-8 | L2-6, L3-7, L4-8, L5-9, L6-10, L7-11, L8-12 |
| | 2 | v_lr | 2.5 / 2.5 | 0.5, 1, 1.5, 2, 2.5, 3.5, 5, 7.5 |
| | 3 | clamp_norm_factor | 8 / 4 | 2, 3, 4, 5, 6, 8, 10, 12 |
| LTI | 1 | window (5 layers) | L4-8 / L4-8 | L2-6, L3-7, L4-8, L5-9, L6-10, L7-11, L8-12 |
| | 2 | clamp_norm_factor | 8 / 8 | 3, 4, 5, 6, 8, 10, 12 |
| | 3 | nll_factor | 5 / 15 | 2, 3.5, 5, 7.5, 10, 15, 20, 30 |

Why these values: the adapter bands fill the gap between the two models' step-2 bands and go past both; adapter
lr 5e-4 beat 2e-4 by 6-9 points for LoCo while step 1's 1e-3 broke locality; FT-M's layer is per model (Qwen3-4B
won at L18 then L16, SmolLM3-3B at L4 then L8, and L16 fails its gates) and norm_constraint was flat between 5e-3
and 2e-2; AlphaEdit's and LTI's L4-8 was the deepest early window tried and AlphaEdit's v_lr 2.5 the highest
value tried; LTI's nll weight was flat between 5 and 15.

Everything not in the table stays as in the Fixed section and step 2's fixed settings. About 80 runs per model,
160 in all (more with extensions), about a day. AlphaEdit's projections for new windows are built inside the
window sweep's runs (one window per run, cached for the later sweeps).

**Running it.** `scripts/tuning_v3_step3.py` (`--init` wrote the start state and launched every first sweep;
each later call picks finished settings and launches the next). The dashboard backend calls it every 10
minutes (`dashboard/backend/periodic.local.json`, log `dashboard/logs/periodic_tuning_v3_step3.log`). State and
the log of picks: `docs/hparam_tuning_v3/step3/state.json`, `picks.md`; specs in `step3/specs/`.

## Step 4 (after step 3): the settings held fixed so far

Same design and pick rule as step 3, starting from the step-3 values: one setting at a time, the settings
steps 1-3 held fixed. The earlier tuning found most of them inert for single edits
(`docs/archive/tuning-2026-11/hparam_analysis.md`, section 3; `docs/hparam_rejudge_v1/README.md`, section 4),
so step 4 checks them on these models and records them for the paper rather than expecting large gains.

| Group | Settings | Fixed at | Earlier evidence |
|---|---|---|---|
| Generic regularisers | weight decay (FT-M, LoRA, LoCo), v_weight_decay (AlphaEdit, LTI), lora_dropout | 0 | inert, or lower better |
| KL terms | kl_factor (AlphaEdit, LTI), LTI last_kl and mid_kl | authors' | inert for single edits |
| FT-M lr | lr | 5e-4 | small once norm_constraint is set |
| Adapter shape (LoRA, LoCo) | rank, lora_alpha | 8, 16 | alpha large (it scales the step with lr), rank lower better |
| AlphaEdit projection | nullspace_threshold | 0.02 | model-dependent (helped Qwen) |
| Covariance weight | mom2_update_weight (AlphaEdit, LTI) | 15,000 | AlphaEdit inert; LTI lower slightly better |
| LoCo logic loss | constraint, n_implications, completion_weight | all, 3, 1 | constraint a trade-off (implication: objective; all: locality); others inert |
| LTI | midlayer | L17 | inert |

Values per setting are chosen when step 3 finishes; steps stay at 50 (fixed budget, not tuned). AlphaEdit's
threshold values need their projections warmed up first, one per threshold and model.

## Step 5 (2026-12-03): how much of the configuration can be shared

Steps 1-4 pick each method's best configuration per model ("specific", `docs/hparam_tuning_v3/main_configs/specific.json`).
Step 5 asks how much of that can be one shared value instead: a "shared" set
(`docs/hparam_tuning_v3/main_configs/shared.json`) uses one value per method family wherever a
single value worked for both methods or both models on the step-3/4 curves (estimated cost at most about 2.5
points, gates still passed), and keeps a setting model-specific only where the curves disagree. Both sets ran
on **all 600 test records**, 5 methods x 2 models, 50 steps (20 runs). The main experiments report the
shared set; these 20 runs are kept as step 5 under
`results/investigations/hparam_tuning_v3/step5_shared_vs_specific/{shared,specific}/` (the shared runs are also
the main results, `results/main/run_experiment/shared/`).

What sharing fixes:

| Family | Shared across | Shared values | Still per model |
|---|---|---|---|
| Locate-and-edit (AlphaEdit, LTI) | methods and models | edit layers L5-9; LTI clamp 10, NLL 7.5, midlayer L14; AlphaEdit clamp 6 | LTI v_lr (Qwen 5, SmolLM3 0.5) |
| Adapters (LoRA, LoCo) | methods | adapter band (Qwen L3-20, SmolLM3 L0-17), rank 32, alpha 16; LoCo constraint negation | band, lr |
| FT-M | models | lr 5e-4, norm constraint 0.02 | layer (Qwen L17, SmolLM3 L8) |

Result (objective = mean of paraphrase, portability on known determinate reasoning questions, cross-lingual and
propositional consistency, as in tuning; test set). Corrected 2026-12-04: the first version of this table averaged the
summaries' generalization score (paraphrase plus every determinate reasoning question) instead of portability.

| Method | Model | Specific -> shared changes | Objective specific | Objective shared | Shared - specific | Locality specific | Locality shared |
|---|---|---|---|---|---|---|---|
| AlphaEdit | Qwen3-4B | layers L2-6 -> L5-9, clamp 8 -> 6 | 53.2 | 53.0 | -0.2 | 87.0 | 89.2 |
| AlphaEdit | SmolLM3-3B | layers L7-11 -> L5-9, clamp 4 -> 6 | 60.9 | 66.6 | +5.7 | 86.5 | 83.7 |
| LTI | Qwen3-4B | layers L8-12 -> L5-9, midlayer L17 -> L14, NLL 3.5 -> 7.5 | 60.9 | 58.0 | -2.9 | 83.6 | 87.3 |
| LTI | SmolLM3-3B | layers L3-7 -> L5-9 | 64.2 | 67.9 | +3.7 | 81.7 | 82.1 |
| LoRA | Qwen3-4B | lr 6e-4 -> 4e-4 | 84.3 | 82.5 | -1.8 | 47.1 | 54.8 |
| LoRA | SmolLM3-3B | lr 3e-4 -> 4e-4, rank 8 -> 32 | 84.2 | 84.6 | +0.4 | 57.0 | 53.4 |
| LoCo | Qwen3-4B | band L9-26 -> L3-20, constraint all -> negation | 84.5 | 81.4 | -3.1 | 57.6 | 60.1 |
| LoCo | SmolLM3-3B | rank 8 -> 32 | 85.5 | 85.0 | -0.5 | 57.4 | 58.1 |
| FT-M | Qwen3-4B | lr 7e-4 -> 5e-4, norm 0.03 -> 0.02 | 82.3 | 81.8 | -0.5 | 59.9 | 65.9 |
| FT-M | SmolLM3-3B | none | 83.4 | 83.6 | +0.2 | 55.2 | 55.8 |

Sharing costs nothing on average: shared minus specific is +0.1 points (mean absolute difference 1.9, range
-3.1 to +5.7). The ranking of the families is unchanged (adapters and FT-M about 81-86, LTI 58-68, AlphaEdit
53-67). Within the training methods the order moves on Qwen3-4B (specific LoCo > LoRA > FT-M, shared LoRA > FT-M >
LoCo), but there all three are within 1.1 points of each other in the shared set and 2.2 in the specific one. Locality is
higher with the shared set in 8 of 10 pairs. Rewrite stays at 93-100
in both sets. The training-based methods (FT-M, LoRA, LoCo) miss the 0.7 locality gate on test in both sets
(47-66), so that is a property of the methods on the test records, not of the configuration.

Caveat: step 5 compares two fixed sets on the test records; it does not tune on them. The choice of the shared
set for the main experiments rests on the fairness argument below, and the two sets give the same conclusions.

### Why step 5 matters (for the paper)

Per-method, per-model tuning is the usual way to give every editor its best shot, but it lets the *location*
of the edit drift between methods of the same family, and then a difference between methods can be a
difference in where they edited rather than in how. Step 5 separates the two kinds of setting:

- **Location (which layers, which adapter band) is shared within a family.** AlphaEdit and LTI edit the same
  layers (L5-9) on both models; LoRA and LoCo train the same band on each model. A gap between AlphaEdit and
  LTI, or between LoRA and LoCo, is then the method's mechanism (null-space projection vs. latent-target
  editing; plain fine-tuning vs. the logic-consistency loss), not a different layer choice. Location is
  what tuning showed matters most (steps 1-3), so it is the setting that would most easily confound a
  comparison if left free.
- **Strength (learning rate, clamp, v_lr) may differ per method and model.** These calibrate how hard an
  edit pushes, on scales that are not comparable across methods (an LTI v_lr is not an AlphaEdit clamp) or
  models (different weight and activation norms). Forcing one value would handicap some editor without making
  the comparison any fairer.
- **The evidence that this costs nothing:** across all 10 method-model pairs the shared set scores within
  +0.1 points of each pair's own best on average (largest loss 2.9, on LoCo Qwen), the family ranking does
  not change, and locality is higher in 8 of 10 pairs.
  So the main results compare methods at a common edit location without giving up performance, and the
  per-pair optimum is reported alongside as a robustness check.

## Fixed

| Setting | Value | Why |
|---|---|---|
| Protocol | single edit with reset, chat format, bf16, seed 0, thinking off | design |
| Steps | 50 for every method (FT-M and LoRA/LoCo num_steps, FiNE epochs, every v_num_grad_steps, both IFMET edits) | same budget |
| Early stopping | off | same budget |
| Weight decay (FT-M, LoRA, LoCo), v_weight_decay (locate-then-edit), lora_dropout | 0 | generic regulariser |
| FT-M kl_factor | 0 | optional regulariser |
| FT-M lr | 5e-4 | EasyEdit FT-M default; strength is set by norm_constraint |
| v_lr where not varied (ROME, SADR, FiDAL, LTI) | 0.5 | EasyEdit default |
| Clamp where not varied (IFMET) | 4 | EasyEdit PMET default |
| LoRA / LoCo adapter | MLP gate/up/down, rank 8, alpha 16 (2 x rank) | convention; alpha fixed (see above) |
| LoCo | constraint all, 3 implications, 30 tokens, completion weight 1 | authors'; inert earlier |
| ROME-family KL (kl_factor), loss layer | 0.0625, last layer (35) | ROME paper's essence-drift term |
| Covariance (mom2) | Wikipedia, 100k samples, fp32, adjustment on, update weight 15,000 | MEMIT paper |
| AlphaEdit | nullspace_threshold 0.02, L2 as EasyEdit | AlphaEdit paper |
| FiNE | alpha 1, beta 10, gamma 0.1, last_layer 3 | authors' |
| FiDAL | top_k 1, probe 60 steps at lr 1e-4, base MEMIT | authors' (bug 17) |
| IFMET | first edit L4-8, deep layers L21-25, 3 supporting prompts, temperature 0.7 | authors' / EasyEdit |
| LTI | midlayer L17, nll 0.125, last_kl 0.0725, mid_kl 0.0425 | authors' |
| SADR | selective on | authors' |
| Subject token, context templates | EasyEdit defaults, the same for all | literature default |

## Choosing the 5 methods (after step 1)

Each method's score per model is its best step-1 run under the gates (rewrite >= 0.9, fluency >= 0.75 and judge
grammar >= 0.9 of the unedited model, locality >= 0.7), scored on the objective (equal-weight mean of paraphrase,
portability, cross-lingual and propositional consistency); a method with no passing run is flagged and scored on
its best gated-out run. Rank by the mean over the two models. A bootstrap over the 20 records (1,000 resamples,
re-picking each method's best run in each) gives each method's probability of being in the top 5; if the cut
falls inside the noise, six methods go to step 2. SADR and AlphaEdit have 27 runs, the others 9, so they have
more tries; the report notes it. Script: `scripts/rank_methods.py`.

On 2026-11-29, the user lowered the answer-diversity floor to 0.75 of the unedited
model for both tuning steps, while retaining the independent grammar gate at 0.9,
rewrite at 0.9 and locality at 0.7. This replaces the ranking script's 0.8 and the
dashboard's 0.85 diversity thresholds. Rescoring the saved answers leaves step 1's
selected settings unchanged and admits step 2's Qwen LoCo setting at layers 9-26,
lr 5e-4 (objective 0.7704, rewrite 1.0, locality 0.75, diversity 0.7878 and
well-formed-answer ratio 0.9359). No experiments need to be repeated for this change.

## Cost

Step 1: 252 runs x 20 records, about 40 GPU hours (much of it model loading), about 10 hours on 4 GPUs. Step 2:
about 50 runs x 120 records, roughly 40 GPU hours.

## Before launch

1. Done: judge v4, early stopping off, screen removed, dev = revision + expansion (120), dev_step1 (20), specs.
2. Running: covariance statistics for every layer L1-34 (29 missing on Qwen3-4B, all 34 on SmolLM3-3B).
3. AlphaEdit projection warm-ups for both models (after the statistics).
