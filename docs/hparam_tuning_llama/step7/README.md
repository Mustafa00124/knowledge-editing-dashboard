# Stage 7 sharing ablation

The [frozen plan](plan.json) adds 40 configurations to the [Stage 6 comparison](../step6/three_way/comparison.json). The [launch log](launches.jsonl) maps each arm to a dashboard launch ID, SLURM job and result directory. The dashboard labels start with “Stage 7 ABox”.

| Group | Runs | Comparison |
|---|---:|---|
| 7A | 15 | LoCo and LoRA learning rate and layers on Qwen, rank and alpha on SmolLM, layer windows on Llama |
| 7B | 10 | AlphaEdit layer, value learning rate and clamp contrasts |
| 7C | 7 | ROME layer, value learning rate and clamp contrasts |
| 7D | 6 | AlphaEdit and ROME at value learning rate 1.5 and final layer 8 with separate clamps |
| 7E | 2 | FT-M on layer 8 for Qwen and SmolLM |

Use the same 60 main ABox base revisions, single edits, default question formats, seed 0 and 50 steps. Exclude premise revisions. Compare the non-target objective, individual question categories and quality gates against matching Stage 6 runs. Check question identity before comparing records. These contrasts were chosen after inspecting Stage 6 on the same examples. They provide exploratory evidence about sharing and do not independently validate a new profile. No settings are promoted automatically.
