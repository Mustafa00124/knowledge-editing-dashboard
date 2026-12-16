# Llama 3.1 8B Instruct tuning (design, 2026-12-16)

Llama-3.1-8B-Instruct joins Qwen3-4B and SmolLM3-3B as the third main model. It is tuned with the same stages
as tuning v3 (`docs/hparam_tuning_v3.md`), with one difference: **every stage runs on the 40 ABox revision
records of dev** (named split `dev_abox_revision`, four per topic, slots d101-d104), not on revision plus
expansion. Specs: `scripts/make_llama_tuning_specs.py` -> `docs/hparam_tuning_llama/`.

Methods: the five main methods (FT-M, LoRA, LoCo, AlphaEdit, LTI). The ten-to-five method cut was made in
tuning v3 step 1 and is not repeated.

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

72 runs, each on all 40 records. Every window avoids layer 15, the one layer without Llama covariance
statistics, so only AlphaEdit's null-space projections need a setup run
(`docs/hparam_tuning_llama/setup/`, launched first).

## Fixed

Everything not varied is held at tuning v3's fixed values (`make_tuning_v3_specs.FIXED`): 50 steps, early
stopping off (`early_stop: false` added to the Llama FT, AlphaEdit and LTI hparams files on 2026-12-16; LoRA
and LoCo have no early stopping), generic regularisers 0, FT-M lr 5e-4, LoRA/LoCo MLP adapter rank 8 alpha
16, ROME-family KL 0.0625, mom2 update weight 15,000, AlphaEdit nullspace threshold 0.02. Llama's own values
where v3's depend on depth: LTI's mid layer 15 (the Llama hparams file; v3 used 17 of 36), loss layer 31.

## Later stages

Steps 2 to 5 follow tuning v3 on the same 40 records (steps 2-4) and on test (step 5); their levels are chosen
from step 1's results and are not planned yet.

## Selection

As tuning v3: gates rewrite >= 0.9, fluency (answer diversity) >= 0.75 and judge grammar >= 0.9 of the unedited
model, locality >= 0.7; objective the equal-weight mean of paraphrase, portability, cross-lingual and
propositional consistency.
