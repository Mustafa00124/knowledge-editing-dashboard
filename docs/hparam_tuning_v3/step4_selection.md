# Tuning v3 step 4: final values

Rule (scripts/select_final_hparams.py): gates, then near-best (within 2 points of the best passing value) on as many of paraphrase, portability, cross-lingual and propositional as possible (rewrite, locality, diversity, grammar are gates); one value shared across models and methods when every member loses at most 1 near-best metric and 2 objective points.

## lr

| Method, model | Own best | Near-best (of 4) | Objective | Final | Near-best | Objective | Cost |
|---|---|---|---|---|---|---|---|
| LoRA, qwen3-4b | 0.0006 | 3 | 70.8 | **0.0005** (shared by 3) | 3 | 70.7 | -0 metrics, -0.1 obj |
| LoCo, qwen3-4b | 0.0005 | 4 | 77.0 | **0.0005** (shared by 3) | 4 | 77.0 | none |
| LoCo, smollm3-3b | 0.0005 | 3 | 78.0 | **0.0005** (shared by 3) | 3 | 78.0 | none |
| LoRA, smollm3-3b | 0.0003 | 3 | 77.4 | **0.0003** | 3 | 77.4 | none |

## layers/adapter band

| Method, model | Own best | Near-best (of 4) | Objective | Final | Near-best | Objective | Cost |
|---|---|---|---|---|---|---|---|
| LoRA, qwen3-4b | L3-20 | 3 | 71.0 | **L0-17** (shared by 2) | 3 | 70.7 | -0 metrics, -0.2 obj |
| LoCo, smollm3-3b | L0-17 | 2 | 78.9 | **L0-17** (shared by 2) | 2 | 78.9 | none |
| LoCo, qwen3-4b | L9-26 | 2 | 77.0 | **L9-26** | 2 | 77.0 | none |
| LoRA, smollm3-3b | no passing value | | | kept current | | | |

## layers/window

| Method, model | Own best | Near-best (of 4) | Objective | Final | Near-best | Objective | Cost |
|---|---|---|---|---|---|---|---|
| AlphaEdit, qwen3-4b | L2-6 | 2 | 57.7 | **L3-7** (shared by 3) | 1 | 57.5 | -1 metrics, -0.2 obj |
| AlphaEdit, smollm3-3b | L7-11 | 2 | 64.4 | **L3-7** (shared by 3) | 2 | 62.7 | -0 metrics, -1.7 obj |
| LTI, smollm3-3b | L3-7 | 4 | 63.9 | **L3-7** (shared by 3) | 4 | 63.9 | none |
| LTI, qwen3-4b | L8-12 | 4 | 58.5 | **L8-12** | 4 | 58.5 | none |

## clamp_norm_factor

| Method, model | Own best | Near-best (of 4) | Objective | Final | Near-best | Objective | Cost |
|---|---|---|---|---|---|---|---|
| AlphaEdit, qwen3-4b | 5 | 3 | 59.0 | **10** (shared by 3) | 2 | 58.0 | -1 metrics, -1.0 obj |
| LTI, qwen3-4b | 10 | 4 | 57.0 | **10** (shared by 3) | 4 | 57.0 | none |
| LTI, smollm3-3b | 10 | 4 | 65.8 | **10** (shared by 3) | 4 | 65.8 | none |
| AlphaEdit, smollm3-3b | 6 | 3 | 62.9 | **6** | 3 | 62.9 | none |

## layers/FT-M layer

| Method, model | Own best | Near-best (of 4) | Objective | Final | Near-best | Objective | Cost |
|---|---|---|---|---|---|---|---|
| FT-M, smollm3-3b | L8 | 3 | 74.9 | **L8** | 3 | 74.9 | none |
| FT-M, qwen3-4b | L17 | 2 | 67.1 | **L17** | 2 | 67.1 | none |

## norm_constraint

| Method, model | Own best | Near-best (of 4) | Objective | Final | Near-best | Objective | Cost |
|---|---|---|---|---|---|---|---|
| FT-M, qwen3-4b | 0.03 | 4 | 64.6 | **0.02** (shared by 2) | 4 | 64.6 | -0 metrics, +0.0 obj |
| FT-M, smollm3-3b | 0.02 | 4 | 74.4 | **0.02** (shared by 2) | 4 | 74.4 | none |

## v_lr

| Method, model | Own best | Near-best (of 4) | Objective | Final | Near-best | Objective | Cost |
|---|---|---|---|---|---|---|---|
| AlphaEdit, qwen3-4b | 2.0 | 4 | 59.9 | **2.0** (shared by 2) | 4 | 59.9 | none |
| AlphaEdit, smollm3-3b | 1.0 | 3 | 62.7 | **2.0** (shared by 2) | 2 | 62.2 | -1 metrics, -0.4 obj |

## nll_factor

| Method, model | Own best | Near-best (of 4) | Objective | Final | Near-best | Objective | Cost |
|---|---|---|---|---|---|---|---|
| LTI, qwen3-4b | 3.5 | 4 | 57.1 | **7.5** (shared by 2) | 3 | 57.4 | -1 metrics, +0.3 obj |
| LTI, smollm3-3b | 7.5 | 3 | 64.3 | **7.5** (shared by 2) | 3 | 64.3 | none |

## Final values per method and model

- **AlphaEdit, qwen3-4b**: clamp_norm_factor 10, layers L3-7, v_lr 2.0
- **AlphaEdit, smollm3-3b**: clamp_norm_factor 6, layers L3-7, v_lr 2.0
- **FT-M, qwen3-4b**: layers L17, norm_constraint 0.02
- **FT-M, smollm3-3b**: layers L8, norm_constraint 0.02
- **LoCo, qwen3-4b**: layers L9-26, lr 0.0005
- **LoCo, smollm3-3b**: layers L0-17, lr 0.0005
- **LoRA, qwen3-4b**: layers L0-17, lr 0.0005
- **LoRA, smollm3-3b**: lr 0.0003
- **LTI, qwen3-4b**: clamp_norm_factor 10, layers L8-12, nll_factor 7.5
- **LTI, smollm3-3b**: clamp_norm_factor 10, layers L3-7, nll_factor 7.5
