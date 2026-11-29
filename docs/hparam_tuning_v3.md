# Tuning v3: three steps (design, 2026-11-28)

Models: Qwen3-4B (hybrid) and SmolLM3-3B (hybrid), thinking off; both have 36 layers. Methods: the 10 core
methods (FT-M, LoRA, LoCo, FiNE, ROME, SADR, AlphaEdit, FiDAL, IFMET, LTI). Tuning edits revision and
expansion records only; contraction (delete) is not tuned on. Specs: `scripts/make_tuning_v3_specs.py` ->
`docs/hparam_tuning_v3/`.

| Step | Records (split) | Methods | Design | Runs |
|---|---|---|---|---|
| 1 | **20 revision records** (`dev_step1`: per topic the concept fact d101 and the role fact d103) | all 10 | 3 levels of each method's evidence-backed settings, full grid | 252 |
| 2 | **all 120 dev records** (`dev`: every revision and expansion record) | FT-M, LoCo, LoRA, AlphaEdit, IFMET, LTI | 2 levels around each method's step-1 winner, full 2^k | 72 |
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
