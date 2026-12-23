# Stage 10 · Transfer to TBox and RBox revisions

The [frozen plan](plan.json) pairs each of 32 configurations across the 60 main TBox revisions and the 60 main RBox revisions. The 64 dashboard runs make 3,840 independent edits. Use seed 0, the default direct question and default evaluation modalities, and the same SID evaluation as Stages 6 to 8. Each pair starts from the [approved profile](../../main_configs/shared.json). No automatic selection or changes to that profile.

| Arm | Fixed comparison | Runs |
| --- | --- | ---: |
| A | All five methods on Qwen3 4B, SmolLM3 3B and Llama 3.1 8B | 30 |
| B | Qwen layers, zero-based and inclusive. LoCo 0–17 and 9–26, LoRA 9–26, FT 18, ROME 18 and 28, AlphaEdit 14–18 and 24–28 | 16 |
| C | LoCo Qwen LR 0.0002, LoRA Qwen LR 0.0005, ROME Qwen and Llama value LR 2, AlphaEdit Qwen value LR 3.5 and SmolLM value LR 2.5 | 12 |
| D | AlphaEdit clamp 2 on Qwen and 2.5 on Llama, SmolLM LoRA rank 32 with alpha 64 | 6 |

The [launch log](launches.jsonl) maps runs to dashboard launches and pool tasks. Outputs live in `results/main/run_experiment/runs`. The selectors `test_tbox_revision` and `test_rbox_revision` exclude development and excluded IDs before filtering the box and operation. Four records required updated edit spans for locate-and-edit methods, with prompts and answers unchanged.

Compare each B, C or D run with A for the same model, method and box. Pair question signatures, check pre-edit consistency, and report the number of eligible non-target questions per category. Average within records before averaging across records. Weight paraphrase, derived reasoning, cross-lingual and propositional equally. Report rewrite and locality separately, with the same gates as Stage 8. Use paired record bootstrap intervals for the within-box changes. When comparing with ABox, distinguish matched main ABox contrasts from Stage 9 development contrasts. Treat subtypes as exploratory.
