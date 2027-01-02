# Reproducing DL-Edit

Run from the directory containing `repreoduce`. The spelling `reproduce` is also available. The table workflow is offline once NumPy and pandas are installed. It uses the supplied data and requires no GPU, dashboard, cloud account or model download.

**Why a fresh evaluation can give different scores.** Qwen made recurring errors when judging whether model responses were semantically correct. During evaluation, we used Codex or Claude to review and correct these judgments. In the current run, the review changed 1,231 judgments covering 1,586 response instances. The table script reuses the archived judgments, including those corrections. Rerunning the full experiment and evaluation can yield different scores even if the model generates identical answers, because a fresh judging and review pass may make different decisions.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/reproduction/requirements.txt
python repreoduce --audit
python repreoduce --paper --strict
```

Use Python 3.9–3.12 with the pinned packages. For a PDF, run `pdflatex results.tex` or `tectonic results.tex`. The standalone document needs geometry, graphicx and booktabs. The manuscript is `draft/DL Edit.pdf`, SHA-256 `d8881f756eeb5f5fd7c60fe70e2464e6c94e04646bf57ae5620503c7b6855b6d`.

| Command | Output and checks |
| --- | --- |
| `./repreoduce` | Writes `results.tex` with the executed search grid. Exits successfully only for the two documented Table 13 differences and no others. |
| `./repreoduce --audit` | Also re-parses 57,540 tuning pairs, checks target texts and screening, reports eligibility, alternative weighting, answer overlap and robustness. |
| `./repreoduce --paper --strict` | Writes `results-paper.tex` with Table 13's nominal quarter steps, derived from the grid centers. Fails on any numeric discrepancy. |
| `./repreoduce --strict` | Checks actual values without exceptions. Expected exit code 1 for this PDF because of Table 13. |
| `./repreoduce --sensitivity` | Writes `results-sensitivity.tex` using 16 proposed alternative judgments for the current run. Prints changed values. The original ledger is unchanged. |
| `python -m unittest scripts.reproduction.test_reproduction` | Tests eligibility, pairing, dashboard plans, tuning and the entire numeric comparison. |

Use `--output path.tex` to redirect any table run. Tables 1–3 are definitions and examples. Tables 4–19 cover the study design, results and appendix. The table numbers, ordering and numeric precision follow the PDF. Captions and layout are adapted for a standalone document.

## How the numbers are calculated

* The CLI checks `data/SHA256SUMS`. The two run snapshots contain one row per matched, unhinted probe with generated text and categorical grades. The current grades start before the review pass. The script reconciles the content keys, starting labels and usage counts with `review.jsonl.gz`, then applies the saved adjudications. The earlier grades come from the original scored export. Locality uses response stability, including initially wrong answers. The two locality files contain the corresponding pre-edit texts.
* In `analysis.py`, D, P, R, N and F denote direct, paraphrase, reasoning, near and far locality. pR is pre-edit reasoning. A excludes pre-edit target hits and unclear baselines. C also requires correct direct and paraphrased recall and, for revisions, correct original reasoning. UNCLEAR is omitted. EMPTY counts as a miss. Grading open responses calls for semantic judgment. This workflow reproduces those recorded decisions and does not independently certify each one.
* Tables 5, 7 and 18 average eligible arms inside model and record, then models, records and matched formats. The family means give equal weight to the methods. Tables 6 and 19 average eligible assertion arms, pair with an eligible axiom at the same record, method, model and format, then average paired differences within records and across records. This can give formats different effective weights. Overall locality in Table 18 averages unrounded near and far percentages.
* Tables 7–9 merge transitivity into role chains before averaging. MAPD averages six absolute pairwise differences within each group of four. Spearman correlations use unrounded scores. Tables 10, 11 and 17 keep transitivity separate. The variance regressions in `variance.py` give equal weight to each question type × operation × editor family and to each eligible record × edit side within those groups. Both operations of each scenario leave the training set together. Held-out R-squared uses the pooled weighted error relative to the overall weighted mean.
* Tables 12–16 use the executed candidates, fixed settings and scores. The ranked objective is 60% reasoning and 40% paraphrase after direct, locality and validity gates. The script checks every winner against the archived selection. In Table 13 the nominal NLL minima of 1.875 were rounded to 1.88 at launch. Table 17 compares both runs. It cannot separate changes from retuning, the additional editor and the grading review.
* `paper.txt` is an independent numeric transcription for comparison after computation. It expands repeated grid entries, includes ranks, and skips identifiers such as model names. No manuscript score is substituted into a result. The comparison checks 789 numeric entries including repeated settings. The PDF itself is unnecessary at runtime.

## Collect fresh outputs

This optional path needs a full project checkout based on `f466744e`, a configured dashboard, the three models, EasyEdit, GPU resources and the project's runner environment (Python 3.10 or later). See `dashboard/README.md` and `dashboard/AGENTS.md`. The standalone reviewer archive supports offline table generation and planning. For fresh jobs, place its files at the project root in a clean checkout.

```sh
python repreoduce --run-experiments --suite both --plan-only
python scripts/reproduction/experiments.py --prepare
```

Preparation materializes four pinned inputs and applies the bundled runner and dashboard changes to matching source versions. It refuses conflicting files. Start the dashboard after preparation. Use the following commands in the prepared checkout.

```sh
# Dashboard dry run for a single configuration
python repreoduce --run-experiments --model qwen3-4b --method ft --edit-format choice

# Submit the 36 current runs after checking them through the dashboard
python repreoduce --run-experiments --suite current --submit
```

`--suite earlier` selects the 30 earlier runs. `--suite both` selects all 66. `--suite tuning` separately repeats the 274 frozen candidates on 18 tuning records. All suites support filters. Only `--submit` launches jobs. It dry-runs the selection first, uses labeled dashboard trials, waits for each job and prints the output folder. It does not promote configurations or overwrite the snapshots. The archived protocol uses a single edit per reset, greedy decoding, seed 0 and the legacy seed policy.

The script re-scores fresh tuning runs and compares their five metrics. For each full run it compares 3,920 matched responses and targets, including pre-edit reasoning and locality. Different hardware or software can change generations. Changed answers require fresh semantic grading. Table generation always uses the frozen snapshot so that fresh trials and reviewed results remain distinct.

## Provenance

For maintainers with the original project archives, `python -m scripts.reproduction.snapshot NEW_DIRECTORY` exports the analysis evidence from `results/main/dl_edit_best_settings/graded_matched/review`, `archive/core1_best_judge`, `results/main/dl_edit_paired/core1_full_20261228`, `results/main/dl_edit_paired/expansion_screen` and `results/investigations/dl_edit_tuning`. The launch patch, pinned inputs and checksums are separate. The table workflow never reads those machine-local result paths.
