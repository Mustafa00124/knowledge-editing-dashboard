# HP ablation · Stage 6 on main ABox base revisions

The frozen plan compares Step 5 specific settings, mild sharing and aggressive sharing (option A). This is a held-out evaluation with no tuning or adaptive selection. The 60 base revisions include three role and three concept edits per topic. All 20 premise revisions are excluded. Results from the cancelled 80-record launches are separate.

The 45 cells use 32 distinct configurations, reusing identical arms within each method and model. All runs use single edits, 50 optimization steps, seed 0 and default question formats. Aggressive LoRA and LoCo share the first half of layers, rank, alpha and LR within each model. Aggressive AlphaEdit and ROME use value LR 2 and target layer 8, with clamps 2.5 and 7 respectively. FT retains model-specific layers and the Llama norm exception.

Run `python scripts/tuning_abox_stage6.py report` from the project root. The report compares the non-target objective across all pairs and separately for changed pairs. It lists rankings per model, and flags quality failures without dropping those scores. Unscorable objectives remain missing. No configuration is promoted automatically.


## Completed comparison

All 32 jobs completed. The [report](comparison.json) includes all 15 pairs, including failed gates.

| Arm | Mean objective | Pairs changed from specific | Mean change on changed pairs | Gate failures |
|---|---:|---:|---:|---|
| Specific | 60.46% | 0 | — | ROME on SmolLM3, rewrite |
| Mild | 60.19% | 5 | −0.82 pp | ROME on SmolLM3, rewrite |
| Aggressive | 58.75% | 13 | −1.98 pp | LoRA and AlphaEdit on Llama, specificity |

The [main settings](../../../main_configs/README.md) are a separate decision. Keep the three original arms intact.
