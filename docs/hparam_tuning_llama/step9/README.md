# Stage 9 · How much learning-rate sharing costs

Stage 7 sometimes changed clamping with the value learning rate. Stage 8 tested
layers. Here every cell uses the main configuration frozen in its JSON spec,
including layers, clamp, rank, step count and regularization. Only the rate changes.
Use 40 development ABox revision records, single edits, seed 0 and final evaluation.
This is a development study. Do not pool the scores with main-split ablations.

| Methods | Rate grid for each of Qwen3 4B, SmolLM3 3B and Llama 3.1 8B | Runs |
| --- | --- | ---: |
| LoRA, LoCo, FT | lr = 0.0001, 0.00015, 0.0002, 0.0003, 0.0005 | 45 |
| ROME, AlphaEdit | v_lr = 0.5, 1, 1.5, 2, 2.5, 3.5, 5 | 42 |

Each current rate is in the grid. The 0.00015 point tests a compromise between
Llama and SmolLM. Qwen LoRA at 0.0003 tests the previous locality tradeoff.
ROME at 1.5 and 2 tests the Llama gain at fixed clamp. Crossing all seven
rates lets us check whether AlphaEdit and ROME even have overlapping viable ranges.

## Comparisons

1. For each method and model, report the main rate and the best passing rate.
   Apply the existing gates from `scripts/rank_methods.py` per cell, including
   rewrite ≥90%, locality ≥70%, grammar ratio ≥90% and diversity ratio ≥75%.
   Flag cells without a passing rate. Never drop them to improve a shared score.
2. Score only eligible non-target questions using `scripts/abox_non_target.py`.
   Pair by record and question across rates within a cell. Report eligible counts
   and the mean of paraphrase, derived reasoning, cross-lingual and propositional
   scores with equal category weight. Report each component and locality separately.
3. Compare one rate per method across models, one per model across related methods,
   and one across a whole family. Test LoCo + LoRA first, then include FT.
   Compare ROME + AlphaEdit separately. Never combine lr and v_lr numerically.
4. For every sharing policy report the loss against the per-cell best and change
   against current main, giving each cell equal weight. Show the worst cell too.
   Proposed tolerance is at most 1 percentage point mean loss and 3 points worst
   loss, with all gates passing. Prefer fewer distinct rates within tolerance.
   Report paired record-bootstrap intervals and mark close calls uncertain.
   This is exploratory selection on one seed. Confirm close calls on fresh seeds
   before recommending a change. No automatic promotion.

## Running

The checked-in specs are the frozen inputs. Regenerating them with
`python scripts/tuning_abox_stage9.py` takes a new snapshot of main.
Use the dashboard from the project root. Estimate each spec before submitting.

```sh
python scripts/dash.py sweep docs/hparam_tuning_llama/step9/pilot.json --estimate
python scripts/dash.py sweep docs/hparam_tuning_llama/step9/pilot.json
```

The pilot contains the Qwen LoRA main rate and 0.0003. Its companion Qwen LoRA
spec contains only the other three rates. Include the pilot exactly once. The
16 estimates sum to about 32 GPU-hours before queue delays and startup costs.
