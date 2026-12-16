# Knowledge-editing benchmark survey

Survey of existing knowledge-editing benchmarks behind the gap analysis in
Sid's Dataset paper. Snapshot of 2026-12-15.

| File | What it is |
|---|---|
| `gap_analysis.pdf` | Draft gap analysis (paper appendix, standalone build): coverage gaps (no DL/ABox–TBox–RBox framing, no belief set/base distinction, scattered reasoning types, no unified question set) and methodological gaps (pre-edit audits, scoring, question formats, tuning, models and methods), and record-level gaps (error rates per benchmark and dataset-level confounds; per-question details in `record_audit/`). |
| `gap_analysis_source/gaps_v2.tex` | LaTeX source of that appendix. It builds inside the paper (it uses the paper's preamble and bibliography). |
| `papers.csv` | All surveyed benchmark papers (214 rows; the analysis uses the 168 text benchmarks), with bibkey, year, venue, arXiv id, URL and first-pass coding of knowledge types, edit operations, metrics, portability types, evaluation format and size. |
| `papers_table.md` | The same list as a readable table. |
| `dataset_sources.csv` | The 73 code/data repositories the surveyed benchmarks point to (GitHub or Hugging Face), measured size, and the benchmark(s) each holds. A record of where the data came from; downloading goes through `datasets/` (below). |
| `dataset_inventory.json` | Per benchmark: status (`ok`, `partial`, `archive`, `lfs_pointer`, `no_data`), its `datasets/` folder (`dataset`), the evaluation files and record counts (paths relative to the project root), schema (which keys hold the edit, questions and gold answers), and pointers for benchmarks whose repo has no data. |
| `STATS_ISSUES.md` | Issues found in the gap analysis numbers and in the released data, for the authors to fix in the PDF. |
| `record_audit/` | Record-level audit of 43 benchmarks: one JSON of flagged questions per benchmark (`problems/`), a dataset-level confound report per benchmark (`confounds/`), `summary.csv` with error rates, and the codebooks. See `record_audit/README.md`. |
| `BENCHMARK_MODELS.md`, `benchmark_models.json` | For 44 benchmarks, the models each introducing paper edits (main text vs appendix, base vs instruct), mapped to HF repos and to `models/`: on disk, open download, gated, or API. Includes which downloads would let us audit each benchmark on its own paper's models. Built by `benchmark_models_src/build.py`. |

## Downloading the datasets

Every benchmark with released data lives in one place, `datasets/<Name>/`,
like the ones the experiments use: 44 survey benchmarks, 9 of which
(CHED, ConflictEdit, KnowEdit, MQuAKE, RippleEdits, RuleEdit-200, TAXI,
UniEdit, UnKEBench) are the same folders the runner already reads. Each
folder's `SOURCE.json` (the only file git tracks there) pins every file to a
commit with its sha256, so a fresh clone fetches exactly the audited bytes:

```bash
python scripts/setup.py --status                        # what is present
python scripts/setup.py --datasets MzsRE CounterFact    # some
python scripts/setup.py --datasets                      # all 51 folders, about 4.4 GB
                                                        # (--parts train adds train splits)
```

or the download button where a benchmark is shown on the dashboard's
Datasets page ("Other datasets", sorted into type buckets by
`dashboard/backend/survey_datasets.py`, with each benchmark's record-audit
rate). Zipped releases (CKEBench, RuleEdit-200, CHED) are unpacked and
parquet tables (WikiDYK, FACTPROP) converted to JSON Lines beside them as
part of the download; the conversion needs pyarrow, which
`venvs/easyedit_venv` has (`python scripts/setup.py --venv`).

Each folder holds a benchmark's evaluation files (those the inventory names)
plus its README and LICENSE, not the whole repository: the code in these
repositories is third-party and is not needed to read the data.

Notes:
- CounterFact and ZsRE have no repository of their own; their folders hold
  the official releases from ROME's data host (rome.baulab.info). The copies
  and subsets inside other benchmarks' repositories stay with those
  benchmarks.
- KnowEdit is the official Hugging Face release (zjunlp/KnowEdit), not the
  copies inside ChainEdit and mf-memit the record audit read
  (STATS_ISSUES.md).
- TRACK releases only Git LFS pointers, and 17 benchmarks have no data in
  their repository at all, so none of them has a folder
  (see `dataset_inventory.json`).
