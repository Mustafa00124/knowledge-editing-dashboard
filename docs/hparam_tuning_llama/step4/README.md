# ABox Step 4 · Interactions

Evaluate 189 distinct configurations across 15 method and model pairs. We reuse 79 exact matches
from Step 3 and submit 110 new runs. Keep 40 records from `dev_abox_revision`, single edits, seed 0
and a 50-step budget. The first value of each axis is the Step 3 pick. The other two are ranked by
fewest failed gates then highest Step 3 objective. Only two Qwen LoCo bands passed, so L3–20 is
exploratory. Its earlier failing run remains ineligible.

| Method/model | Axes | Reused | New |
|---|---|---:|---:|
| loco/qwen3-4b | layers L0–17, L15–32, L3–20 / lr 0.0005, 0.0003, 0.00015 | 5 | 4 |
| loco/smollm3-3b | layers L0–17, L3–20, L6–23 / lr 0.0002, 0.00015, 0.0001 | 5 | 4 |
| loco/llama-3.1-8b-instruct | layers L4–19, L2–17, L0–15 / lr 0.0001, 7e-05, 5e-05 | 5 | 4 |
| lora/qwen3-4b | layers L3–20, L12–29, L15–32 / lr 0.0002, 0.0001, 5e-05 | 5 | 4 |
| lora/smollm3-3b | layers L9–26, L12–29, L15–32 / lr 0.0002, 0.00015, 0.0001 | 5 | 4 |
| lora/llama-3.1-8b-instruct | layers L0–11, L6–17, L8–19 / lr 0.0001, 7e-05, 5e-05 | 5 | 4 |
| ft/qwen3-4b | layers L9, L10, L12 / norm_constraint 0.005, 0.003, 0.007 | 5 | 4 |
| ft/smollm3-3b | layers L3, L5, L4 / norm_constraint 0.005, 0.002, 0.007 | 5 | 4 |
| ft/llama-3.1-8b-instruct | layers L8, L7, L6 / norm_constraint 0.0006, 0.0005, 0.0004 | 5 | 4 |
| alphaedit/qwen3-4b | layers L4–8, L7–11, L2–6 / v_lr 2.5, 5.0, 1.5 / clamp_norm_factor 2, 4, 3 | 7 | 20 |
| alphaedit/smollm3-3b | layers L4–8, L8–12, L2–6 / v_lr 0.5, 2.0, 3.5 / clamp_norm_factor 2, 3, 2.5 | 7 | 20 |
| alphaedit/llama-3.1-8b-instruct | layers L4–8, L5–9, L3–7 / v_lr 2.5, 1.5, 2.0 / clamp_norm_factor 2, 2.5, 1.5 | 7 | 20 |
| rome/qwen3-4b | layers L8, L4, L6 / clamp_norm_factor 4, 6, 5 | 5 | 4 |
| rome/smollm3-3b | layers L7, L4, L6 / clamp_norm_factor 5, 8, 12 | 3 | 6 |
| rome/llama-3.1-8b-instruct | layers L8, L12, L10 / clamp_norm_factor 8, 5, 6 | 5 | 4 |

## Selection

Steps 4 and 5 use **non-target** scores for rewrite and all four objective terms. Match the
unedited and edited answers by record, question key and signature. Drop questions already
answered with the target at step zero. Keep other clear misses, including unrelated answers
and abstentions. Exclude unclear judgments at either step. Average the remaining questions
within each record, then average records with at least one scored question for that metric.
Locality, grammar and diversity keep their existing definitions.

The grid was fixed before the change. `python scripts/rescore_abox_step3.py` audits each
historical curve at its original settings and writes `step3/non_target.json`. The one-time
`--migrate` mode replaces cached Step 3 scores in the active Step 4 plan using that audit.
New runs use the same scorer. The original dashboard summaries retain the all-question
and known scores. See `pipeline.json` for the selection scores and per-metric counts.

Verify each complete configuration, split, model, seed, record count and score. Require rewrite ≥ 90%,
locality ≥ 70%, grammar ≥ 90% and diversity ≥ 75% on every repeat. Rank qualifying configurations by
mean objective across repeats, breaking ties by mean locality. The objective equally weights paraphrase,
determinate portability, cross-lingual and propositional consistency. Use unrounded scores.
The highest passing objective wins Step 4. The three-point tolerance applies to retaining that winner at
the end of Step 5. See [Step 5](../step5/README.md).

## Operation

From the project root, `python scripts/tuning_abox_finish.py` reports the current stage.
`--prepare` creates the initial plan once from Step 3 results. `--estimate` checks the current
phase through the dashboard. `--advance` starts or resumes submissions. The local dashboard timer
calls `--watch` every five minutes. It stays idle until the first `--advance` and after completion.
Remove its entry in `dashboard/backend/periodic.local.json` to pause future submissions.

The driver estimates each exact request with `scripts/dash.py` before submitting, checks the sweep
manifest and records IDs in `pipeline.json`. It fills the queue in small batches under the dashboard's
GPU limit. A file lock serializes passes. Each launch intent is recorded first. An interrupted pass
adopts an existing matching agent sweep or stops on an ambiguous submission. The driver retries a
failed sweep's failed jobs once. Cancellations, incomplete submissions, missing scores or persistent
failures block the handoff. Inspect `dashboard/logs/periodic_abox_finish.log` for details.

Once all Step 4 grids are verified the driver writes `step4/winners.json` and generates Step 5A.
It waits for all 117 priority runs before starting the remaining 60. The pipeline ends after writing
`step5/winners.json`. Tests run offline with `PYTHONPATH=scripts python -m unittest scripts/test_tuning_abox_finish.py`.
