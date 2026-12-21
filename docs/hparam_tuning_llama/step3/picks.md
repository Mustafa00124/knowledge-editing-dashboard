# ABox step 3: picks

One setting at a time from the ABox step-2 picks, 40 ABox revision records (dev_abox_revision). Started from a pick with no passing step-2 run: lora smollm3-3b. Rule: gates (rewrite >= 0.9, answer diversity >= 0.75, grammar >= 0.9, locality >= 0.7), then the objective (mean of paraphrase, portability, cross-lingual, propositional); within 3 points, the value closest to the current one.

| When | Method | Model | Setting | Was | Now | Objective | Passing / tried | Note |
|---|---|---|---|---|---|---|---|---|
| 2026-12-19 03:31 | LoCo | qwen3-4b | layers | L0-17 | L0-17 | 73.3 | 2/7 | at the end of the usable range |
| 2026-12-19 04:02 | LoCo | smollm3-3b | layers | L0-17 | L0-17 | 71.6 | 7/7 | at the end of the usable range |
| 2026-12-19 04:32 | LoCo | llama-3.1-8b-instruct | layers | L4-19 | L4-19 | 72.5 | 7/7 |  |
| 2026-12-19 04:42 | LoRA | qwen3-4b | layers | L0-17 | L3-20 | 67.3 | 5/7 |  |
| 2026-12-19 05:03 | LoRA | smollm3-3b | layers | L0-17 | L9-26 | 73.0 | 3/7 |  |
| 2026-12-19 05:13 | LoRA | llama-3.1-8b-instruct | layers | L0-11 | L0-11 | 71.2 | 5/7 | at the end of the usable range |
| 2026-12-19 05:33 | FT-M | qwen3-4b | layers | L8 | L9 | 62.1 | 7/8 |  |
| 2026-12-19 05:33 | FT-M | smollm3-3b | layers | L3 | L3 | 66.9 | 3/8 |  |
| 2026-12-19 05:44 | FT-M | llama-3.1-8b-instruct | layers | L8 | L8 | 67.5 | 5/8 |  |
| 2026-12-19 05:54 | AlphaEdit | qwen3-4b | layers | L4-8 | L4-8 | 65.1 | 8/8 |  |
| 2026-12-19 06:24 | AlphaEdit | smollm3-3b | layers | L4-8 | L4-8 | 59.7 | 8/8 |  |
| 2026-12-19 08:15 | AlphaEdit | llama-3.1-8b-instruct | layers | L4-8 | L4-8 | 64.7 | 7/8 |  |
| 2026-12-19 08:26 | ROME | qwen3-4b | layers | L8 | L8 | 61.2 | 7/8 |  |
| 2026-12-19 08:56 | ROME | smollm3-3b | layers | L8 | L7 | 56.1 | 7/8 |  |
| 2026-12-19 09:27 | ROME | llama-3.1-8b-instruct | layers | L8 | L8 | 59.2 | 3/8 |  |
| 2026-12-19 09:57 | LoCo | qwen3-4b | lr | 0.0005 | 0.0005 | 73.3 | 6/8 |  |
| 2026-12-19 10:28 | LoCo | smollm3-3b | lr | 0.0002 | 0.0002 | 70.4 | 4/8 |  |
| 2026-12-19 10:48 | LoCo | llama-3.1-8b-instruct | lr | 0.0001 | 0.0001 | 73.9 | 4/8 |  |
| 2026-12-19 11:18 | LoRA | qwen3-4b | lr | 0.0002 | 0.0002 | 67.3 | 3/8 |  |
| 2026-12-19 11:39 | LoRA | smollm3-3b | lr | 0.0002 | 0.0002 | 73.8 | 4/8 |  |
| 2026-12-19 11:49 | LoRA | llama-3.1-8b-instruct | lr | 0.0001 | 0.0001 | 70.3 | 4/8 |  |
| 2026-12-19 22:00 | FT-M | qwen3-4b | norm_constraint | 0.005 | 0.005 | 62.1 | 8/8 |  |
| 2026-12-19 22:00 | FT-M | smollm3-3b | norm_constraint | 0.005 | 0.005 | 64.3 | 7/8 |  |
| 2026-12-19 22:21 | FT-M | llama-3.1-8b-instruct | norm_constraint | 0.0006 | 0.0006 | 68.0 | 5/8 |  |
| 2026-12-19 22:41 | AlphaEdit | qwen3-4b | v_lr | 2.5 | 2.5 | 65.1 | 7/8 |  |
| 2026-12-19 22:52 | AlphaEdit | smollm3-3b | v_lr | 0.5 | 0.5 | 59.7 | 6/8 |  |
| 2026-12-19 23:22 | AlphaEdit | llama-3.1-8b-instruct | v_lr | 2.5 | 2.5 | 64.7 | 8/8 |  |
| 2026-12-19 23:33 | ROME | qwen3-4b | clamp_norm_factor | 4 | 4 | 61.2 | 8/8 |  |
| 2026-12-20 00:03 | ROME | smollm3-3b | clamp_norm_factor | 4 | 5 | 59.1 | 7/8 |  |
| 2026-12-20 00:43 | ROME | llama-3.1-8b-instruct | clamp_norm_factor | 8 | 8 | 59.2 | 6/8 |  |
| 2026-12-20 00:53 | AlphaEdit | qwen3-4b | clamp_norm_factor | 2 | 2 | 65.1 | 6/8 |  |
| 2026-12-20 01:13 | AlphaEdit | smollm3-3b | clamp_norm_factor | 2 | 2 | 60.3 | 5/8 |  |
| 2026-12-20 01:23 | AlphaEdit | llama-3.1-8b-instruct | clamp_norm_factor | 2 | 2 | 64.7 | 4/8 |  |

## Current values

- **LoCo, qwen3-4b** (done): num_steps 50, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, constraint all, n_implications 3, implication_max_new_tokens 30, completion_weight 1, layers L0-17, lr 0.0005
- **LoCo, smollm3-3b** (done): num_steps 50, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, constraint all, n_implications 3, implication_max_new_tokens 30, completion_weight 1, layers L0-17, lr 0.0002
- **LoCo, llama-3.1-8b-instruct** (done): num_steps 50, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, constraint all, n_implications 3, implication_max_new_tokens 30, completion_weight 1, layers L4-19, lr 0.0001
- **LoRA, qwen3-4b** (done): num_steps 50, weight_decay 0, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, layers L3-20, lr 0.0002
- **LoRA, smollm3-3b** (done): num_steps 50, weight_decay 0, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, layers L9-26, lr 0.0002
- **LoRA, llama-3.1-8b-instruct** (done): num_steps 50, weight_decay 0, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, layers L0-11, lr 0.0001
- **FT-M, qwen3-4b** (done): num_steps 50, lr 0.0005, weight_decay 0, layers L9, norm_constraint 0.005
- **FT-M, smollm3-3b** (done): num_steps 50, lr 0.0005, weight_decay 0, layers L3, norm_constraint 0.005
- **FT-M, llama-3.1-8b-instruct** (done): num_steps 50, lr 0.0005, weight_decay 0, layers L8, norm_constraint 0.0006
- **AlphaEdit, qwen3-4b** (done): v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, mom2_update_weight 15000, nullspace_threshold 0.02, clamp_norm_factor 2, layers L4-8, v_lr 2.5
- **AlphaEdit, smollm3-3b** (done): v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, mom2_update_weight 15000, nullspace_threshold 0.02, clamp_norm_factor 2, layers L4-8, v_lr 0.5
- **AlphaEdit, llama-3.1-8b-instruct** (done): v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, mom2_update_weight 15000, nullspace_threshold 0.02, clamp_norm_factor 2, layers L4-8, v_lr 2.5
- **ROME, qwen3-4b** (done): v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, v_lr 0.5, clamp_norm_factor 4, layers L8
- **ROME, smollm3-3b** (done): v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, v_lr 0.5, clamp_norm_factor 5, layers L7
- **ROME, llama-3.1-8b-instruct** (done): v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, v_lr 0.5, clamp_norm_factor 8, layers L8
