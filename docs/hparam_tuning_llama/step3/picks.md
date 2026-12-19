# ABox step 3: picks

One setting at a time from the ABox step-2 picks, 40 ABox revision records (dev_abox_revision). Started from a pick with no passing step-2 run: lora smollm3-3b. Rule: gates (rewrite >= 0.9, answer diversity >= 0.75, grammar >= 0.9, locality >= 0.7), then the objective (mean of paraphrase, portability, cross-lingual, propositional); within 3 points, the value closest to the current one.

| When | Method | Model | Setting | Was | Now | Objective | Passing / tried | Note |
|---|---|---|---|---|---|---|---|---|

## Current values

- **LoCo, qwen3-4b**: num_steps 50, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, constraint all, n_implications 3, implication_max_new_tokens 30, completion_weight 1, layers L0-17, lr 0.0005
- **LoCo, smollm3-3b**: num_steps 50, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, constraint all, n_implications 3, implication_max_new_tokens 30, completion_weight 1, layers L0-17, lr 0.0002
- **LoCo, llama-3.1-8b-instruct**: num_steps 50, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, constraint all, n_implications 3, implication_max_new_tokens 30, completion_weight 1, layers L4-19, lr 0.0001
- **LoRA, qwen3-4b**: num_steps 50, weight_decay 0, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, layers L0-17, lr 0.0002
- **LoRA, smollm3-3b**: num_steps 50, weight_decay 0, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, layers L0-17, lr 0.0002
- **LoRA, llama-3.1-8b-instruct**: num_steps 50, weight_decay 0, lora_dropout 0, rank 8, lora_alpha 16, target_modules Lgate_proj-down_proj, layers L0-11, lr 0.0001
- **FT-M, qwen3-4b**: num_steps 50, lr 0.0005, weight_decay 0, layers L8, norm_constraint 0.005
- **FT-M, smollm3-3b**: num_steps 50, lr 0.0005, weight_decay 0, layers L3, norm_constraint 0.005
- **FT-M, llama-3.1-8b-instruct**: num_steps 50, lr 0.0005, weight_decay 0, layers L8, norm_constraint 0.0006
- **AlphaEdit, qwen3-4b**: v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, mom2_update_weight 15000, nullspace_threshold 0.02, clamp_norm_factor 2, layers L4-8, v_lr 2.5
- **AlphaEdit, smollm3-3b**: v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, mom2_update_weight 15000, nullspace_threshold 0.02, clamp_norm_factor 2, layers L4-8, v_lr 0.5
- **AlphaEdit, llama-3.1-8b-instruct**: v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, mom2_update_weight 15000, nullspace_threshold 0.02, clamp_norm_factor 2, layers L4-8, v_lr 2.5
- **ROME, qwen3-4b**: v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, v_lr 0.5, clamp_norm_factor 4, layers L8
- **ROME, smollm3-3b**: v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, v_lr 0.5, clamp_norm_factor 4, layers L8
- **ROME, llama-3.1-8b-instruct**: v_num_grad_steps 50, v_weight_decay 0, kl_factor 0.0625, v_lr 0.5, clamp_norm_factor 8, layers L8
