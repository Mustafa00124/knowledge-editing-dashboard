# Tuning stage 1 (version 3): all records, two levels, only the settings that matter (design, 2026-11-27)

Not launched. Stage 1 finds each method's good region and cuts the 10 core methods to the 5 used in the main
experiments; stage 2 then tunes those 5 further.

- **Models:** Qwen3-4B (hybrid) and SmolLM3-3B (hybrid), thinking off. Both have 36 layers.
- **Methods:** the 10 core methods: FT-M, LoRA, LoCo, FiNE, ROME, SADR, AlphaEdit, FiDAL, IFMET, LTI.
- **Records: every run edits all 180 dev records** (`datasets/SidsDataset/dev`; replace, delete and insert;
  d101 to d106 x 10 topics). There is no subset or screen: the split file lists all 180, the dashboard's dataset
  size defaults to Full, and a tuning sweep on Sid's Dataset refuses anything else.

## Rules

1. **Vary only settings with evidence that they matter**: the strength and location settings that moved the
   objective in the earlier tuning (`docs/archive/tuning-2026-11/hparam_analysis.md`, section 3), plus SADR's own
   weight (the setting that defines SADR, which has never been tuned).
2. **Two levels per setting, far apart**, so the screen shows direction over a wide range; stage 2 searches
   between and around them. Full 2^k design per method (k = 2, or 3 for SADR and AlphaEdit): no fraction, no
   aliasing.
3. **Everything else is fixed, and nothing optional may confound:** generic regularisers that are not part of a
   method's definition are **0** (weight decay, value weight decay, dropout, FT-M's KL term). Terms that define a
   method keep the authors' values (EasyEdit's defaults where those come from the papers).
4. **Same budget for every method:** 50 optimisation steps always, early stopping off (`early_stop: false`,
   SADR `early_stop_loss: null`, FiNE `early_stop_prob: null`), so strength comes from the learning rate or clamp,
   not from when a method stops.

## Shared levels

| Setting | Low / high | Methods |
|---|---|---|
| Layer (single) | L4 / L32 | FT-M, ROME, SADR |
| Layer window (5 consecutive layers sharing one edit) | L2-6 / L30-34 | AlphaEdit, LTI |
| Adapter band | L0-17 / L18-35 | LoRA, LoCo |
| Learning rate | 1e-4 / 1e-2 | LoRA, LoCo, FiNE |
| v_lr (step size of the target-vector optimisation) | 0.1 / 2.5 | AlphaEdit, IFMET |
| Clamp (clamp_norm_factor) | 1 / 9 | ROME, SADR, AlphaEdit, FiDAL, LTI |

## Varied per method

| Method | Factors (low / high) | Runs per model | Evidence |
|---|---|---|---|
| FT-M | layer L4 / L32; norm_constraint 1e-4 / 1e-2 | 4 | layer 12.1, norm_constraint 11.9 |
| LoRA | lr 1e-4 / 1e-2; band L0-17 / L18-35 | 4 | lr 17.8 (alpha fixed: under Adam it scales the update like lr does, so varying both confounds) |
| LoCo | lr 1e-4 / 1e-2; band L0-17 / L18-35 | 4 | lr 20.8 (same adapter as LoRA) |
| FiNE | lr 1e-4 / 1e-2; neuron_num 5 / 80 | 4 | lr 9.7, neuron_num 7.8 |
| ROME | layer L4 / L32; clamp 1 / 9 | 4 | clamp 8.5 |
| SADR | layer L4 / L32; clamp 1 / 9; sadr_weight 1e-3 / 1e-1 | 8 | ROME's settings plus SADR's own weight |
| AlphaEdit | window L2-6 / L30-34; clamp 1 / 9; v_lr 0.1 / 2.5 | 8 | clamp 5.3, v_lr 5.1 |
| FiDAL | candidate pool L1-17 / L1-34; clamp 1 / 9 | 4 | candidate layers 5.7, clamp 5.6. FiDAL picks its own layer per fact from the pool (Fisher probing); the chosen layer is recorded |
| IFMET | nll_loss_factor 1 / 100; v_lr 0.1 / 2.5 | 4 | nll_loss_factor 6.2, v_lr 5.3 |
| LTI | window L2-6 / L30-34; clamp 1 / 9 | 4 | clamp 5.0 |

48 runs per model, **96 runs in all**, each on 180 records.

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

## Choosing the 5 methods

Each method's score per model is its best run under the gates (rewrite >= 0.9, fluency >= 0.8 and judge grammar
>= 0.9 of the unedited model, locality >= 0.7), scored on the objective (equal-weight mean of paraphrase,
portability, cross-lingual and propositional consistency); a method with no passing run is flagged and scored
on its best gated-out run. Rank by the mean over the two models. A bootstrap over the 180 records (1,000
resamples, re-picking each method's best run in each) gives each method's probability of being in the top 5.
Methods with 8 runs (SADR, AlphaEdit) have more tries than those with 4; the bootstrap and a note in the report
account for it. Report script: to write.

## Cost

From the measured time per edit on Qwen3-4B (IFMET 41 s, LoCo 26, FiDAL 24, LTI 19, LoRA 18, AlphaEdit 17,
ROME 17, FiNE 12.5, FT-M 12; SADR assumed like ROME; FiDAL's full-depth probing about doubles its time):
**about 105 GPU hours**, more with 50 steps and no early stopping (the locate-then-edit methods ran 25 to 30
steps before). On 4 GPUs, about 30 to 35 hours.

## Before launch

1. Done: judge v4 on main (50c075fe), early stopping off (3e20b2e3), screen and subsets removed (this commit).
2. SmolLM3-3B covariance statistics for every layer the screen touches (and all of L1-34 for FiDAL's pool);
   AlphaEdit projection warm-ups for both models.
3. Sweep specs (`design: factorial2`, no centre points) and a dry run checking 96 runs and every command.
4. The ranking report script.
