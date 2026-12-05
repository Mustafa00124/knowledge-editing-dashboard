# Tuning v3 step 3: picks

One setting at a time from the step-2 picks, all 120 dev records. Rule: gates (rewrite >= 0.9, answer diversity >= 0.75, grammar >= 0.9, locality >= 0.7), then the objective (mean of paraphrase, portability, cross-lingual, propositional); within 3 points, the value closest to the current one.

| When | Method | Model | Setting | Was | Now | Objective | Passing / tried | Note |
|---|---|---|---|---|---|---|---|---|
| 2026-11-30 00:21 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 00:21 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 00:21 | LoRA | qwen3-4b | layers | L0-17 | L0-17 | 70.7 | 2/7 | at the end of the usable range |
| 2026-11-30 00:51 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 00:51 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 00:51 | LoRA | smollm3-3b | layers | L0-17 | L0-17 | - | 0/7 | nothing passed the gates: kept the current value |
| 2026-11-30 01:11 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 01:11 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 01:11 | FT-M | qwen3-4b | layers | L16 | L16 | 64.6 | 7/7 |  |
| 2026-11-30 01:42 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 01:42 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 01:42 | FT-M | smollm3-3b | layers | L8 | L8 | 74.9 | 6/8 |  |
| 2026-11-30 02:42 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 02:42 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 02:42 | AlphaEdit | qwen3-4b | layers | L4-8 | L4-8 | 57.8 | 7/7 |  |
| 2026-11-30 04:03 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 04:03 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 04:03 | AlphaEdit | smollm3-3b | layers | L4-8 | L4-8 | 62.6 | 7/7 |  |
| 2026-11-30 04:33 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 04:33 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 04:33 | LTI | qwen3-4b | layers | L4-8 | L4-8 | 57.0 | 7/7 |  |
| 2026-11-30 05:23 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 05:23 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 05:23 | LTI | smollm3-3b | layers | L4-8 | L3-7 | 63.9 | 4/7 |  |
| 2026-11-30 06:34 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 06:34 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 06:34 | LoRA | qwen3-4b | lr | 0.0005 | 0.0005 | 70.7 | 6/8 |  |
| 2026-11-30 07:34 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 07:34 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 07:34 | LoRA | smollm3-3b | lr | 0.0005 | 0.0004 | 76.4 | 3/8 |  |
| 2026-11-30 07:44 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 07:44 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 07:44 | FT-M | qwen3-4b | norm_constraint | 0.02 | 0.02 | 64.6 | 8/8 |  |
| 2026-11-30 08:14 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 08:14 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 08:14 | FT-M | smollm3-3b | norm_constraint | 0.02 | 0.02 | 74.4 | 8/8 |  |
| 2026-11-30 08:54 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 08:54 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 08:54 | AlphaEdit | qwen3-4b | v_lr | 2.5 | 2.5 | 57.8 | 8/8 |  |
| 2026-11-30 09:55 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 09:55 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 09:55 | AlphaEdit | smollm3-3b | v_lr | 2.5 | 2.5 | 62.6 | 8/8 |  |
| 2026-11-30 10:35 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 10:35 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 10:35 | LTI | qwen3-4b | clamp_norm_factor | 8 | 8 | 57.0 | 7/7 |  |
| 2026-11-30 11:35 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 11:35 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 11:35 | LTI | smollm3-3b | clamp_norm_factor | 8 | 8 | 63.9 | 6/7 |  |
| 2026-11-30 12:15 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 12:15 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 12:15 | AlphaEdit | qwen3-4b | clamp_norm_factor | 8 | 8 | 57.8 | 7/8 |  |
| 2026-11-30 15:26 | LoCo | qwen3-4b | layers | L9-26 | L9-26 | 77.0 | 6/7 |  |
| 2026-11-30 15:26 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 78.9 | 7/7 | at the end of the usable range |
| 2026-11-30 15:26 | AlphaEdit | smollm3-3b | clamp_norm_factor | 4 | 4 | 62.6 | 5/8 |  |
| 2026-11-30 15:26 | LTI | qwen3-4b | nll_factor | 5 | 5 | 57.0 | 8/8 |  |
| 2026-11-30 15:26 | LTI | smollm3-3b | nll_factor | 15 | 15 | 63.9 | 8/8 |  |
| 2026-11-30 17:47 | LoCo | qwen3-4b | lr | 0.0005 | 0.0005 | 77.0 | 6/8 |  |
| 2026-11-30 19:27 | LoCo | smollm3-3b | lr | 0.0005 | 0.0005 | 78.0 | 6/8 |  |

## Current values

- **LoCo, qwen3-4b** (done): num_steps 50, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, constraint all, n_implications 3, implication_max_new_tokens 30, completion_weight 1, layers L9-26, lr 0.0005
- **LoCo, smollm3-3b** (done): num_steps 50, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, constraint all, n_implications 3, implication_max_new_tokens 30, completion_weight 1, layers L0-17, lr 0.0005
- **LoRA, qwen3-4b** (done): num_steps 50, weight_decay 0, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, layers L0-17, lr 0.0005
- **LoRA, smollm3-3b** (done): num_steps 50, weight_decay 0, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, layers L0-17, lr 0.0004
- **FT-M, qwen3-4b** (done): num_steps 50, lr 0.0005, weight_decay 0, layers L16, norm_constraint 0.02
- **FT-M, smollm3-3b** (done): num_steps 50, lr 0.0005, weight_decay 0, layers L8, norm_constraint 0.02
- **AlphaEdit, qwen3-4b** (done): v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, mom2_update_weight 15000, nullspace_threshold 0.02, clamp_norm_factor 8, layers L4-8, v_lr 2.5
- **AlphaEdit, smollm3-3b** (done): v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, mom2_update_weight 15000, nullspace_threshold 0.02, clamp_norm_factor 4, layers L4-8, v_lr 2.5
- **LTI, qwen3-4b** (done): v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, v_lr 0.5, midlayers L17, last_kl_factor 0.0725, mid_kl_factor 0.0425, mom2_update_weight 15000, clamp_norm_factor 8, layers L4-8, nll_factor 5
- **LTI, smollm3-3b** (done): v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, v_lr 0.5, midlayers L17, last_kl_factor 0.0725, mid_kl_factor 0.0425, mom2_update_weight 15000, clamp_norm_factor 8, layers L3-7, nll_factor 15
