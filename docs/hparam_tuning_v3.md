# Tuning v3: three steps (design, 2026-11-28)

Models: Qwen3-4B (hybrid) and SmolLM3-3B (hybrid), thinking off; both have 36 layers. Methods: the 10 core
methods (FT-M, LoRA, LoCo, FiNE, ROME, SADR, AlphaEdit, FiDAL, IFMET, LTI). Tuning edits revision and
expansion records only; contraction (delete) is not tuned on. Specs: `scripts/make_tuning_v3_specs.py` ->
`docs/hparam_tuning_v3/`.

| Step | Records (split) | Methods | Design | Runs |
|---|---|---|---|---|
| 1 | **20 revision records** (`dev_step1`: per topic the concept fact d101 and the role fact d103) | all 10 | 3 levels of each method's evidence-backed settings, full grid | 252 |
| 2 | **all 120 dev records** (`dev`: every revision and expansion record) | FT-M, LoCo, AlphaEdit, IFMET, LTI | 2 levels around each method's step-1 winner, full 2^k | 64 |
| 3 | all 120 dev records | the 5 chosen | detailed sweeps of the settings that still matter | to plan |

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
tuning (it is LoCo without the logic loss); it may appear later as an ablation with LoCo's settings. Two levels
around each step-1 winner, full 2^k, shared across methods where their good regions line up:

| Method | Factors (low / high) | Runs per model | Why these levels |
|---|---|---|---|
| FT-M | layer L8 / L16; norm_constraint 5e-3 / 2e-2 | 4 | models disagree (Qwen L18, SmolLM3 L4): the untried middle; 1e-2 won |
| LoCo | lr 2e-4 / 5e-4; adapter band L0-17 / L9-26 | 4 | 1e-4 passes but is weak, 1e-3 breaks locality: the optimum lies between; each band holds one model's winner |
| AlphaEdit | window L1-5 / L4-8; clamp 4 / 8; v_lr 0.5 / 2.5 | 8 | L2-6 won at the grid's edge: one step lower and higher; clamp around 3 |
| IFMET | first-edit window L1-5 / L4-8; clamp 4 / 8; nll_loss_factor 10 / 30 | 8 | rewrite never passed on Qwen with clamp held at 4: a stronger clamp |
| LTI | window L1-5 / L4-8; clamp 4 / 8; nll_factor 5 / 15 | 8 | nll 5 needed (0.125 always failed); clamp 3 (SmolLM3) to 9 (Qwen) |

Shared: the window L1-5 / L4-8 and clamp 4 / 8 (AlphaEdit, IFMET, LTI). 32 runs per model, 64 in all, each on the
120 dev records (split `dev`). AlphaEdit's projections for L1-5 and L4-8 are warmed up first
(`setup/alphaedit_projections_step2__*.json`). About 48 GPU hours, 12 hours on 4 GPUs.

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

Each method's score per model is its best step-1 run under the gates (rewrite >= 0.9, fluency >= 0.8 and judge
grammar >= 0.9 of the unedited model, locality >= 0.7), scored on the objective (equal-weight mean of paraphrase,
portability, cross-lingual and propositional consistency); a method with no passing run is flagged and scored on
its best gated-out run. Rank by the mean over the two models. A bootstrap over the 20 records (1,000 resamples,
re-picking each method's best run in each) gives each method's probability of being in the top 5; if the cut
falls inside the noise, six methods go to step 2. SADR and AlphaEdit have 27 runs, the others 9, so they have
more tries; the report notes it. Script: `scripts/rank_methods.py`.

## Cost

Step 1: 252 runs x 20 records, about 40 GPU hours (much of it model loading), about 10 hours on 4 GPUs. Step 2:
about 50 runs x 120 records, roughly 40 GPU hours.

## Before launch

1. Done: judge v4, early stopping off, screen removed, dev = revision + expansion (120), dev_step1 (20), specs.
2. Running: covariance statistics for every layer L1-34 (29 missing on Qwen3-4B, all 34 on SmolLM3-3B).
3. AlphaEdit projection warm-ups for both models (after the statistics).
