# Method ranking: Llama tuning step 1

135 runs; records per model: llama-3.1-8b-instruct 40.
Gates: rewrite >= 0.9, answer diversity >= 0.75, grammar >= 0.9, locality >= 0.7. Objective: mean of paraphrase, portability, cross-lingual, propositional.
P(top 5): share of 1000 record bootstraps in which the method ranks in the top 5.

| Rank | Method | Score | llama-3.1-8b-instruct: best run (objective) | P(top 5) | Flag |
|---|---|---|---|---|---|
| 1 | LoCo | 0.692 | {"num_steps": 50, "lora_dropout": 0.0, "rank": 8, "lora_alpha": 16, "target_modules": ["gate_proj", "up_proj", "down_proj"], "constraint": "all", "n_implications": 3, "implication_max_new_tokens": 30, "completion_weight": 1.0, "layers": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "lr": 5e-05} (0.692) | 1.00 |  |
| 2 | LoRA | 0.683 | {"num_steps": 50, "weight_decay": 0.0, "lora_dropout": 0.0, "rank": 8, "lora_alpha": 16, "target_modules": ["gate_proj", "up_proj", "down_proj"], "layers": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "lr": 5e-05} (0.683) | 1.00 |  |
| 3 | AlphaEdit | 0.642 | {"v_num_grad_steps": 50, "v_weight_decay": 0.0, "kl_factor": 0.0625, "mom2_update_weight": 15000, "nullspace_threshold": 0.02, "clamp_norm_factor": 1.5, "layers": [3, 4, 5, 6, 7], "v_lr": 0.5} (0.642) | 0.71 |  |
| 4 | IFMET | 0.636 | {"v_num_grad_steps": 50, "n_support": 3, "deep_layers": [18, 19, 20, 21, 22], "mom2_update_weight": 15000, "clamp_norm_factor": 4, "layers": [4, 5, 6, 7, 8], "nll_loss_factor": 100, "v_lr": 0.05} (0.636) *gated out* | 0.58 | no run passes every gate |
| 5 | ROME | 0.607 | {"v_num_grad_steps": 50, "v_weight_decay": 0.0, "kl_factor": 0.0625, "v_lr": 0.5, "clamp_norm_factor": 6, "layers": [5]} (0.607) | 0.37 |  |
| 6 | FiNE | 0.598 | {"epochs": 50, "alpha": 1.0, "beta": 10.0, "gamma": 0.1, "last_layer": 3, "lr": 0.003, "neuron_num": 15} (0.598) | 0.38 |  |
| 7 | FT-M | 0.591 | {"num_steps": 50, "lr": 0.0005, "weight_decay": 0.0, "layers": [24], "norm_constraint": 0.003} (0.591) | 0.32 |  |
| 8 | SADR | 0.589 | {"v_num_grad_steps": 50, "v_weight_decay": 0.0, "kl_factor": 0.0625, "v_lr": 0.5, "sadr_selective": true, "clamp_norm_factor": 6, "layers": [5], "sadr_weight": 0.001} (0.589) | 0.30 |  |
| 9 | LTI | 0.493 | {"v_num_grad_steps": 50, "v_weight_decay": 0.0, "kl_factor": 0.0625, "v_lr": 0.5, "midlayers": [15], "last_kl_factor": 0.0725, "mid_kl_factor": 0.0425, "mom2_update_weight": 15000, "clamp_norm_factor": 1.2, "layers": [3, 4, 5, 6, 7], "nll_factor": 9} (0.493) | 0.35 |  |
| 10 | FiDAL | 0.420 | {"v_num_grad_steps": 50, "kl_factor": 0.0625, "v_lr": 0.5, "top_k": 1, "probe_steps": 60, "probe_lr": 0.0001, "mom2_update_weight": 15000, "candidate_layers": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], "clamp_norm_factor": 4} (0.420) | 0.00 |  |
