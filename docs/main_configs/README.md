# Main configuration

Use [shared.json](shared.json) for the five methods and three models. The baseline in [specific.json](specific.json) contains the Stage 5 dev winners. The [previous v3 profiles](../hparam_tuning_v3/main_configs/) remain available for reproducing older experiments.

The profile uses mild sharing with specific settings for AlphaEdit on Qwen3-4B (layers 7–11, value LR 5, clamp 3) and four approved changes from the [Stage 7 and 8 review](stage7_8_review.md). The table shows every difference from the Stage 5 specific configurations.

| Pair | Source | Main settings that differ from specific |
|---|---|---|
| LoCo on Llama | Mild | Rank 16 and alpha 32, matching LoRA |
| FT-M on Qwen3 | Mild | Norm constraint 0.005, matching SmolLM3 |
| AlphaEdit on Llama | Mild | Layers 4–8, value LR 2.5 and clamp 2 |
| ROME on Llama | Mild | Layer 8 |
| LoCo on Qwen3 | 7A-02 | Layers 3–20 |
| LoRA on SmolLM3 | 7A-11 | Layers 0–17, rank 16 and alpha 32 |
| LoRA on Llama | 7A-15 | Layers 0–13 |
| ROME on SmolLM3 | 7C-29 | Layer 8 |

## Using the profile

Regenerate both files with `python scripts/make_main_configs.py`. The generator verifies that the frozen specific arm matches Stage 5. It does not read test scores. The dashboard client resolves the main profile for one pair at a time with `--main-config`. It sends explicit settings, including FT and LoRA learning rates and step counts. Other launches retain their existing defaults.

```sh
python scripts/dash.py launch run_experiment --main-config --dry-run \
  --label "Check Qwen AlphaEdit settings" -- --method alphaedit --model qwen3-4b \
  --evaluation_modes sid --edit_mode single --data_path "$PWD/datasets/SidsDataset/records"
```

## Interpretation

The [dev tuning](../hparam_tuning_llama.md) covered Stages 1–5. Stages 6–8 compared fixed alternatives on the same 60 main ABox base revisions. The 61.63% mean objective reuses those results and is exploratory. The previous profile scored 60.61%. The updated ROME setting on SmolLM3 improves direct rewrite from 89.8% to 94.9%, bringing all 15 pairs above the quality thresholds.
