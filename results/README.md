# Results

## DL Edit

| Dashboard tab | Main results | Dataset ID |
| --- | --- | --- |
| DL Edit Core 1 | `main/dl_edit_core_1/` | `SidReasoning1` |
| DL Edit Core 2 | `main/dl_edit_core_2/` | `SidReasoning2` |
| DL Edit General | `main/dl_edit_general/` (link to `main/run_experiment/`) | `SidsDataset` |

The [paired report](main/dl_edit_paired/README.md) includes [premise and rule misses](main/dl_edit_paired/prerequisites.md).
Each Core audit stores its raw files in `model_audit/runs/<run>/dl_edit_core_1/` or `dl_edit_core_2/`.
On the shared filesystem the old numbered paths are relative links. The unnumbered `main/sid_reasoning/` stores the earlier single-edition results.

## Directory layout

Experiment output is written here and is normally not tracked by git. Two
exceptions: `model_audit/`, whose four shared instruct-model audits include
the response-level evidence displayed on the Model audit dashboard page, and
the main runs under `main/run_experiment/shared/runs/` (each run's
`summary.json`, `hparams.yaml`, `checkpoints.jsonl` and
`samples/sid_step_*.json`), so the Datasets page's method answers and the
Results page work from a clone. Their post-run probes (`sid_main_step_*`) and
losses stay on the cluster, as do all tuning runs.
The generated output otherwise has two trees:

- `main/`: the reported experiments, run on test records.
  - `run_experiment/`: one directory per run under `runs/`, a `manifest.json`
    index the Results page reads, and `archive/` for retired runs.
  - `in_context/`: the In context experiment (SCR against a knowledge base
    of `kb_size` facts), laid out like `run_experiment/`.
  - `trial_runs/`: launches made with "Save to main Results" turned off, one
    timestamped folder each.
- `investigations/` contains auxiliary studies, including sweeps on dev records, causal tracing and diagnostic studies.
  - `question_modality/revision/abox/` indexes the ABox modality runs. The original dashboard run directories stay in `main/run_experiment/runs/`. The old index location on the cluster is a compatibility link.
  - `yes_bias/` holds the [Yes bias investigation](../docs/investigations/yes_bias/README.md), including response transitions from the modality runs.

  One folder per investigation (a method family such as `locate_edit/`),
  then by sweep. The earlier by-setting sweeps (`edit_layers/`,
  `value_optimisation/`, `adapter_placement/`) are in
  `archive/investigations-by-setting-2026-10-07/`. The first tuning pass
  (steps 0 to 3, on the earlier Sid's Dataset) is in
  `archive/tuning-steps0-3-2026-11-15/`; the step-1 rerun on the dev v2
  10-edit screen (15 to 19 November 2026, 3,828 runs) is in
  `archive/tuning-dev-v2-screen-2026-11-19/`. Tuning v3 (Qwen3-4B and
  SmolLM3-3B, the 180-record dev split, `docs/hparam_stage1_v3.md`) starts
  afresh here. The Sid smoke runs before 2026-11-27 are in
  `archive/sids-smoke-before-2026-11-27/`. Main runs and trial launches made before
  then are in `archive/main-before-2026-11-15/`. `causal_tracing/` holds the causal
  tracing runs (per model, no method), `traced_layers.json`, and
  `fact_sets/runs/<name>/` (shared fact lists from
  `experiments/fact_selection/select_facts.py`).
  `neuron_tracing/` and `circuit_tracing/` hold the neuron attribution and
  circuit tracing runs (per model, no method; `runs/<run>/neurons.json`,
  `circuit.json`).

Each run directory has the same files in both trees (`hparams.yaml`,
`checkpoints.jsonl`, `summary.json`, `samples/`), so the same readers work on
both.
