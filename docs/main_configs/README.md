# Provisional main configuration

Use [shared.json](shared.json) for the five methods and three models. The baseline in [specific.json](specific.json) contains the Stage 5 dev winners. The [previous v3 profiles](../hparam_tuning_v3/main_configs/) remain available for reproducing older experiments.

Start from the mild arm for every pair. The one exception is **AlphaEdit on Qwen3-4B**, which uses its specific settings (layers 7–11, value LR 5, clamp 3). Ten pairs have identical mild and specific settings. The remaining four differences from specific are below.

| Pair | Main settings that differ from specific |
|---|---|
| LoCo on Llama | Rank 16 and alpha 32, matching LoRA |
| FT-M on Qwen3 | Norm constraint 0.005, matching SmolLM3 |
| AlphaEdit on Llama | Layers 4–8, value LR 2.5 and clamp 2 |
| ROME on Llama | Layer 8, matching Qwen3 |

## Using the profile

Regenerate both files with `python scripts/make_main_configs.py`. The generator verifies that the frozen specific arm matches Stage 5. It does not read test scores. The dashboard client resolves the main profile for one pair at a time with `--main-config`. It sends explicit settings, including FT and LoRA learning rates and step counts. Other launches retain their existing defaults.

```sh
python scripts/dash.py launch run_experiment --main-config --dry-run \
  --label "Check Qwen AlphaEdit settings" -- --method alphaedit --model qwen3-4b \
  --evaluation_modes sid --edit_mode single --data_path "$PWD/datasets/SidsDataset/records"
```

## Interpretation and follow-up

[Stages 1–5](../hparam_tuning_llama.md) were dev tuning. [Stage 6](../hparam_tuning_llama/step6/three_way/README.md) compared sharing on main. The provisional choice reflects a decision after seeing those results. Its reconstructed mean of 60.61% reuses the ablation runs and is not an independent test estimate.

- ROME on SmolLM3 has identical specific and mild settings. Both missed the main rewrite gate at 89.83% against 90%.
- Aggressive LoRA on SmolLM3 would align its layer band with LoCo. It gained 2.38 points on main but scored 68.75% specificity against the 70% gate in the [dev sweep](../hparam_tuning_llama/step3/non_target.json). A follow-up could test the shared layer band with dev-only regularization changes.
- Aggressive LoRA on Llama missed the main specificity gate at 68.33%. Aggressive ROME on Llama gained 0.61 points over mild, but would break the value LR of 0.5 shared across the three ROME models.
