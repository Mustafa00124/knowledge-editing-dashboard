# ABox Step 5 · Remaining parameters

Run 117 priority evaluations, then 60 regularization and completion-loss checks across three models.
Both phases start from the same 15 [Step 4 winners](../step4/README.md). The driver applies the changes in
[grid.json](grid.json) to those winners. The [original preview](step3_preview.csv) records the earlier
proposal using Step 3 baselines for reference only. Actual requests are generated under `step5/specs/`.

Keep the 40 frozen `dev_abox_revision` records, single edits, seed 0, 50-step budget, layers, module choices and tuned parameters. Keep the same software and scoring as Step 3. The two new implication questions are main-only and cannot be used to select settings. No test scores enter this plan.

## A · Priority parameters

Each row changes one parameter independently, except the explicitly paired rank and alpha experiment. The current values are included in the comparison using verified Step 4 results. Run counts below exclude them.

| Method | Parameter | Current | New values | Runs per model |
|---|---|---|---|---:|
| FT-M | `lr` | 0.0005 | 0.0002, 0.0003, 0.0004, 0.0006, 0.0007, 0.001 | 6 |
| LoRA and LoCo, each | `rank` at alpha 16 | 8 | 4, 16, 32 | 3 |
| LoRA and LoCo, each | `lora_alpha` at rank 8 | 16 | 8, 32 | 2 |
| LoRA and LoCo, each | paired `(rank, lora_alpha)` | (8,16) | (4,8), (16,32), (32,64) | 3 |
| LoCo | `constraint` | all | implication, negation | 2 |
| LoCo | `n_implications` at constraint all | 3 | 1, 2 | 2 |
| AlphaEdit | `L2` | 1 | 0.1, 0.3, 3, 10 | 4 |
| AlphaEdit | `nullspace_threshold` | 0.02 | 0.005, 0.01, 0.05, 0.1 | 4 |
| ROME | `v_lr` | 0.5 | 0.1, 0.25, 0.866, 1.3, 2 | 5 |

The paired runs keep alpha/rank at 2. They control the explicit multiplier while rank changes. Do not cross the three ranks with all three alpha values. For AlphaEdit, prepare or verify the projection for the winning window for each model and threshold before running concurrently. Up to 12 new cache entries may be needed. The runner uses a separate projection cache per threshold and window. Each new threshold has one run per model.

## B · Additional checks

Keep the same Step 4 winners for both phases to isolate each change.

| Method | Parameter | Current | New values | Runs per model |
|---|---|---|---|---:|
| FT-M and LoRA, each | `weight_decay` | 0 | 0.001, 0.01 | 2 |
| LoRA and LoCo, each | `lora_dropout` | 0 | 0.1, 0.2 | 2 |
| LoCo | `completion_weight` | 1 | 0.5, 2, 4 | 3 |
| AlphaEdit and ROME, each | `kl_factor` | 0.0625 | 0, 0.25 | 2 |
| AlphaEdit | `v_weight_decay` | 0 | 0.1, 0.5 | 2 |
| ROME | `v_weight_decay` | 0 | 0.001, 0.1, 0.5 | 3 |

## Evidence and selection

The table shows objective / locality in points for the exact Step 3 picks, computed with [rank_methods.py](../../../scripts/rank_methods.py) from each selected run's summary and initial checkpoint.

| Method | Qwen | SmolLM3 | Llama |
|---|---:|---:|---:|
| FT-M | 62.1 / 71.2 | 64.3 / 70.0 | 68.0 / 75.0 |
| LoRA | 67.3 / 70.0 | 73.8 / 70.0 | 70.3 / 73.8 |
| LoCo | 73.3 / 70.0 | 70.4 / 70.0 | 73.9 / 83.8 |
| AlphaEdit | 65.1 / 70.0 | 60.3 / 71.2 | 64.7 / 72.5 |
| ROME | 61.2 / 75.0 | 59.1 / 71.2 | 59.2 / 71.2 |

Use the [same gates and ranking as Step 4](../step4/README.md). Keep the Step 4 winner unless a
fully evaluated alternative beats it by more than three objective points. Record the final recommendations
in `step5/winners.json`. No independently selected changes are combined, and nothing is promoted automatically.

The [v3 results](../../hparam_tuning_v3/step4_final.md) and [original grids](../../../scripts/make_step4_minor_specs.py) cover 120 dev records on two models. They suggest candidates, not transferable effect estimates. The numerical grids above are proposals for this benchmark.

- **FT-M.** V3 Qwen improved from 67.11 at 0.0005 to 67.90 at 0.0007. At 0.001 it scored 70.15 but failed a gate. SmolLM3 already failed at 0.0007. Keep the model-specific norm bounds and sample more densely around 0.0005. See [constrained fine-tuning](https://arxiv.org/abs/2012.00363).
- **Adapters.** V3 selected rank 32 for Qwen LoRA and LoCo. [LoRA scales the update by alpha/rank](https://github.com/microsoft/LoRA/blob/main/loralib/layers.py). Comparing rank alone changes both capacity and scale. Leave AdaLoRA out because it changes the algorithm and scored 48.49 and 56.48 in v3.
- **LoCo.** SmolLM3 scored 80.44 with negation against 76.77 with all in v3. The selected Step 3 runs saved three implications for 113 of 120 edits and two for seven. The [local adaptation](../../../experiments/run_experiment/portability/loco.py) truncates generated statements at the requested count. Test smaller caps first. Keep the 30-token generation budget fixed. The optimizer hardcodes zero weight decay. The [LoCo-LMs paper](https://arxiv.org/abs/2409.13724) motivates the constraint families. Training implications come from the model, independently of the evaluation probes.
- **AlphaEdit.** The [published Llama configuration](https://github.com/jianghoucheng/AlphaEdit/blob/main/hparams/AlphaEdit/Llama3-8B.json) uses threshold 0.02 and L2 10. Our YAML uses L2 1. The local EasyEdit solve uses L2 and a [null-space projection](https://arxiv.org/abs/2410.02355). It does not use mom2_update_weight. Changing that field across 1,500–50,000 yielded identical v3 objectives within each model. Leave it at 15,000.
- **ROME.** V3 used LTI in this slot. Use ROME's [reference GPT-J settings](https://github.com/kmeng01/rome/blob/main/hparams/ROME/EleutherAI_gpt-j-6B.json) for the 0.5 learning rate, 0.0625 KL and 0.5 decay anchors. The [earlier project sweep](../../archive/tuning-2026-11/hparam_analysis.md) selected 0.866 or 1.3 on four models. Keep the clamp selected in Step 4.
