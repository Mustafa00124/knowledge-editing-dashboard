# Knowledge Editing

This project tests whether editing a language model changes the answers
that logically depend on the edit while preserving unrelated knowledge.
[Sid's Dataset](datasets/SidsDataset/README.md) covers expansion, revision
and contraction of facts, concepts and relations.

## Main study

The [approved profile](docs/main_configs/shared.json) defines 15 combinations.
Each of the five editors runs on each of the three models.

| Editors | Runner IDs |
| --- | --- |
| FT-M, LoRA | `ft`, `lora` |
| ROME, AlphaEdit | `rome`, `alphaedit` |
| LoCo | `loco` |

| Model | Runner ID |
| --- | --- |
| Qwen3-4B | `qwen3-4b` |
| SmolLM3-3B | `smollm3-3b` |
| Llama-3.1-8B-Instruct | `llama-3.1-8b-instruct` |

The dashboard also supports other experiments and historical results.
Its model groups and the runner's `core` flags cover a broader catalog.
Use [the approved settings](docs/main_configs/README.md) to reproduce the
main study. The [launch example](#running-an-experiment-from-a-shell)
shows how to apply them.

The repository includes Sid's Dataset, the dashboard and experiment code.
Download model weights, external benchmarks and experiment dependencies
through the dashboard or `scripts/setup.py`.

| You have | You can |
| --- | --- |
| Just the clone | Browse Sid's Dataset and choose model and benchmark downloads in the dashboard |
| + some datasets | Browse those benchmarks on the Datasets page |
| + EasyEdit, the experiment environment, a model, and an NVIDIA GPU | Launch experiments; the dashboard manages local GPU jobs |
| + SLURM | Launch sweeps as SLURM jobs, the way gaivi does |

Anything the machine lacks is greyed out in the dashboard, with the reason
and a way to get it.

## Quick start

Needs Python 3.10+ (3.11 is what the project uses), Node.js 18+, and git.

```bash
git clone <this repo> knowledge-editing
cd knowledge-editing

# Dashboard (two terminals). The backend makes its own small venv; the
# frontend runs npm install on first start.
DASHBOARD_HOST=127.0.0.1 dashboard/scripts/start_backend.sh
dashboard/scripts/start_frontend.sh
```

Open http://localhost:5173. The first load asks for the auth token, which the
backend prints on startup and saves in `dashboard/backend/.auth_token`.

Then open **Downloads** and tick what you want. It lists every dataset,
model and setup component with its size and your free disk space, has quick
picks ("Every dataset", "A first experiment", "Everything for the main
experiments"), and shows progress as items download one at a time. A
cancelled or interrupted download resumes from where it stopped.

The same from a terminal:

```bash
python scripts/setup.py --status                     # what is present, with sizes
python scripts/setup.py --datasets KnowEdit MQuAKE   # just these (no names = every dataset)
python scripts/setup.py --external --venv            # EasyEdit + the experiment environment
python scripts/setup.py --models Qwen3-4B SmolLM3-3B Llama-3.1-8B-Instruct
```

Use the explicit names above for the study. The `--models main` shortcut
uses the dashboard catalog, which includes OLMo and Mistral and omits
SmolLM3-3B. For Llama, accept the license on Hugging Face and run
`hf auth login` before downloading.

## What gets downloaded

| Piece | Size | Where it comes from |
| --- | --- | --- |
| External benchmarks | 1 MB to 1.3 GB each (UniEdit's optional train split adds 2.5 GB) | Each benchmark's original release at a pinned version, listed with sha256s in `datasets/<name>/SOURCE.json` and checked on download |
| EasyEdit | 200 MB | GitHub at a pinned commit, plus this project's AlphaEdit fix from `patches/` |
| Experiment environment (`venvs/easyedit_venv`) | about 6.5 GB | pip, from EasyEdit's requirements and `requirements-evaluation.txt` |
| Models | Varies by model | Hugging Face, skipping duplicate weight formats; MAP-Neo's custom-code tokenizer (not in the main set) is then converted to a stock one (`scripts/convert_neo_tokenizer.py`) |

Not downloaded, but produced locally:

| Piece | Notes |
| --- | --- |
| `results/*` | written by experiments |
| `experiments/run_experiment/data/stats` | covariance statistics, computed on the first locate-and-edit run per model and layer (up to ~20 GB) |
| `experiments/run_experiment/evaluation.local.json` | copy `evaluation.example.json` and add an API key, only for the LLM Judge evaluation mode |

## Dev and test records

Sid's Dataset includes 180 dev records and 600 main records. The
[ABox tuning study](docs/hparam_tuning_llama.md) uses 40 dev revisions.

For external benchmarks, each supported subset is split once, for good, into dev and test
records (`splits/`, built by `scripts/make_splits.py`). Hyperparameter
sweeps use only dev records (100 per subset, fewer for small ones); main
experiments use only test records. Records are grouped by subject, and a
subject that is dev anywhere is excluded from every test set, so
overlapping benchmarks cannot leak a tuned fact into a reported score.
Datasets without a train file also get a separate demo portion, IKE's
demonstration pool, so IKE never draws demonstrations from the records it
is scored on. `experiments/run_experiment/test_splits.py` checks all of it.

## Layout

| Path | What it is |
| --- | --- |
| `dashboard/` | FastAPI backend and React frontend. `dashboard/README.md` covers features, gaivi deployment and access. |
| `experiments/run_experiment/` | The unified runner (`run_experiment.py`), per-method, per-model `hparams/`, and evaluation code. |
| `experiments/causal_tracing/` | Causal tracing to locate where a model stores facts. |
| `experiments/neuron_tracing/`, `experiments/circuit_tracing/` | Neuron attribution and circuit tracing: which MLP neurons, and which heads and paths, carry a fact. |
| `datasets/` | One folder per benchmark. Sid's Dataset is tracked here. External downloads use `SOURCE.json` manifests. |
| `scripts/setup.py` | Command-line version of the Downloads page. |
| `splits/` | The fixed dev/test split, one file per dataset subset. |
| `experiments/run_experiment/investigations.json` | The investigations (mechanistic, hyperparameter sweeps per method family, input and context) on the dashboard's Experiments → Investigations page. |
| `experiments/in_context/dashboard.json` | The In context main experiment: SCR asked against `--kb_size` facts (its own plus distractors), on Experiments → In context. |
| `patches/` | Local fixes applied on top of pinned upstream repos. |

Paths in configs are relative to the repo root (`hparams/*.yaml`) or written
as `${PROJECT_ROOT}` (`dashboard.json`), so the checkout can live anywhere.

## Running an experiment from a shell

With the dashboard running, preview one approved pair from the repository root.

```bash
python scripts/dash.py launch run_experiment --main-config --dry-run \
  --label "ROME on Qwen3" -- --method rome --model qwen3-4b \
  --evaluation_modes sid --edit_mode single --data_path "$PWD/datasets/SidsDataset/records"
```

Remove `--dry-run` to submit through the dashboard. With `--main-config`,
choose exactly one editor and one model and omit manual hyperparameter
overrides. See [the dashboard guide](dashboard/AGENTS.md) for run tracking.

## Tests

```bash
cd dashboard/backend && .venv/bin/python -m unittest discover -p 'test_*.py'
```
