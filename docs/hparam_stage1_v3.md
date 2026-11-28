# Tuning stage 1 (version 3): wide screen with centre points, and the method cut (design, 2026-11-27)

Not launched. Replaces `hparam_dev120_stage1.md` for the new plan:

- **Models:** Qwen3-4B (hybrid, thinking off) and SmolLM3-3B (hybrid, thinking off).
- **Methods:** the 10 core methods (FT-M, LoRA, LoCo, FiNE, ROME, SADR, AlphaEdit, FiDAL, IFMET, LTI).
- **Records:** all 180 dev records (`datasets/SidsDataset/dev`: replace, delete, insert; d101 to d106 x 10 topics).
- **Purpose:** (1) find each method's good region; (2) choose the 5 methods for the main experiments. Stage 2
  then tunes only those 5.

## Design rules

- **Two factors per method, 2 levels each, plus one centre point: 5 runs per method per model.** Methods with
  three factors (AlphaEdit, FiDAL) use a half fraction (4 corners) plus the centre, so every method gets the same
  number of tries and no method gets a luckier best-of-N.
- **Wide spacing, for coverage.** Learning rates and loss weights: low and high at centre / 10 and x 10
  (100-fold span). Clamps and similar bounded strengths: centre / 4 and x 4 (16-fold). Neuron counts: / 5 and x 5.
  Layers: about a third of the depth apart (both models have 36 layers).
- **Centre point** = the geometric middle of the two levels for numeric settings, which is the 2026-11-12 tuned
  value for Qwen3-4B-Instruct-2507 (same architecture as the hybrid Qwen3-4B). For window or choice settings,
  which have no middle, the centre is the tuned choice. For the 5 methods kept, the centre run is stage 2's
  starting point, so it is not wasted.
- **SmolLM3-3B uses the same values.** It has never been tuned; it has 36 layers like Qwen and a similar size,
  so the same wide grid covers it. Stage 2 recentres on each model's own winner.

## Fixed for every method

| Setting | Value |
|---|---|
| Protocol | single edit with reset, chat format, bf16, seed 0 |
| Thinking | off (tuning and the method cut); the 5 chosen methods get a thinking-on check in stage 2 |
| Optimisation steps | 50, always run in full: **early stopping off for every method** (incl. SADR's `early_stop_loss`) |
| Covariance statistics | Wikipedia, 100k samples, fp32 (shared cache; SmolLM3-3B needs them built first) |
| kl_factor, v_weight_decay, mom2_update_weight | 0.0625, 1e-3, 5000 |
| Shared layer window (AlphaEdit, LTI, IFMET's first edit) | L5-9 on both models |
| LoRA and LoCo adapter | MLP gate/up/down, rank 8, alpha 16, dropout 0, weight decay 0.01 |

## Levels (low / centre / high)

| Method | Factor 1 | Factor 2 | Factor 3 (half fraction) | Fixed |
|---|---|---|---|---|
| FT-M | lr 7e-5 / 7e-4 / 7e-3 | layer L4 / L16 / L28 | | norm_constraint 1e-3, wd 0.005 |
| LoRA | lr 1.6e-5 / 1.6e-4 / 1.6e-3 | window L0-17 / L9-26 / L18-35 | | adapter above |
| LoCo | lr 2e-5 / 2e-4 / 2e-3 | window L0-17 / L9-26 / L18-35 | | adapter above; constraint all, 3 implications, 30 tokens, completion weight 1 |
| FiNE | lr 6e-4 / 6e-3 / 6e-2 | neuron_num 3 / 15 / 75 | | alpha 1, beta 9.5, gamma 0.03, last_layer 2 (authors 3), early_stop_prob off |
| ROME | layer L2 / L10 / L18 | clamp_norm_factor 1 / 4 / 16 | | v_lr 0.87 |
| SADR | layer L2 / L10 / L18 | sadr_weight 1e-3 / 1e-2 / 1e-1 | | clamp 4, v_lr 0.5, sadr_selective on |
| AlphaEdit | clamp_norm_factor 1 / 4 / 16 | L2 0.01 / 0.1 / 1 | v_lr 0.016 / 0.16 / 1.6 | shared window, nullspace_threshold 0.02 |
| FiDAL | clamp_norm_factor 0.55 / 2.2 / 8.8 | v_lr 0.087 / 0.87 / 8.7 | candidate layers L2-8 / L5-11 / L8-14 | top_k 1, probe 60 steps at lr 1e-4, base MEMIT |
| IFMET | v_lr 0.068 / 0.68 / 6.8 | nll_loss_factor 1 / 10 / 100 | | clamp 1.2, 5 supporting prompts, deep layers L20-24 |
| LTI | v_lr 0.25 / 2.5 / 25 | clamp_norm_factor 0.3 / 1.2 / 4.8 | | midlayer L16, nll 5, last_kl 0.00725, mid_kl 0.0134 |

## Choosing the 5 methods

Each method's score per model = its best of the 5 runs under the gates (rewrite >= 0.9, fluency >= 0.8 and
judge grammar >= 0.9 of the unedited model, locality >= 0.7), scored on the objective (equal-weight mean of
paraphrase, portability, cross-lingual and propositional consistency). A method with no passing run scores its best
gated-out run and is flagged. Rank by the mean over the two models. A bootstrap over the 180 records (1,000
resamples, re-picking each method's best run inside every resample) gives each method's probability of being in
the top 5, so a cut that falls inside the noise is visible. Report script: to write.

## Size and cost

10 methods x 5 runs x 2 models = 100 runs of 180 edits. From measured time per edit on Qwen3-4B (IFMET 41 s,
LoCo 26, FiDAL 24, LTI 19, LoRA 18, AlphaEdit 17, ROME 17, FiNE 12.5, FT-M 12; SADR assumed ~15, like ROME):
about 100 GPU hours, ~33 h of wall time on 3 GPUs; somewhat more with early stopping off. Evaluation is 50 to 85%
of each run's time, so moving edited-model evaluation to vLLM would cut this substantially (not built).

## Before launch

1. Merge local `main`'s judge fix (sid-judge-v4, bug 20; 4c743bcd, 9469c5ae) into `sid-revamp`.
2. Early stopping off behind a setting: EasyEdit `rome/compute_v.py`, `memit/compute_z.py`, `alphaedit/compute_z.py`,
   `pmet/compute_zs.py` (loss < 5e-2), `ft/ft_main.py` (loss_meter.avg < 1e-2), `portability/lti.py`, SADR
   `early_stop_loss: null`, FiNE `early_stop_prob: null`.
3. LoRA configs to alpha 16 (they say 32) for the shared adapter.
4. SmolLM3-3B covariance statistics (setup run), and AlphaEdit projection warm-ups for both models.
5. Sweep specs (`design: factorial2` + centre point) and a dry run to check the run count and commands.
