# Knowledge-editing benchmark survey

Survey of existing knowledge-editing benchmarks behind the gap analysis in
Sid's Dataset paper. Snapshot of 2026-12-15.

| File | What it is |
|---|---|
| `gap_analysis.pdf` | Draft gap analysis (paper appendix, standalone build): coverage gaps (no DL/ABox–TBox–RBox framing, no belief set/base distinction, scattered reasoning types, no unified question set) and methodological gaps (pre-edit audits, scoring, question formats, tuning, models and methods), and record-level gaps (error rates per benchmark and dataset-level confounds; per-question details in `record_audit/`). |
| `gap_analysis_source/gaps_v2.tex` | LaTeX source of that appendix. It builds inside the paper (it uses the paper's preamble and bibliography). |
| `papers.csv` | All surveyed benchmark papers (214 rows; the analysis uses the 168 text benchmarks), with bibkey, year, venue, arXiv id, URL and first-pass coding of knowledge types, edit operations, metrics, portability types, evaluation format and size. |
| `papers_table.md` | The same list as a readable table. |
| `dataset_sources.csv` | The 73 code/data repositories where benchmarks released data (GitHub or Hugging Face), measured size, and the benchmark(s) each holds. |
| `dataset_inventory.json` | Per benchmark: status (`ok`, `partial`, `archive`, `lfs_pointer`, `no_data`), the evaluation files and record counts, schema (which keys hold the edit, questions and gold answers), and pointers for benchmarks whose repo has no data. Paths are relative to the download folder below. |
| `download_datasets.py` | Downloads every source in `dataset_sources.csv` into its own subfolder. |
| `record_audit/` | Record-level audit of 43 benchmarks: one JSON of flagged questions per benchmark (`problems/`), a dataset-level confound report per benchmark (`confounds/`), `summary.csv` with error rates, and the codebooks. See `record_audit/README.md`. |

## Downloading the datasets

```bash
python docs/benchmark_survey/download_datasets.py --list           # sources and sizes
python docs/benchmark_survey/download_datasets.py --only MQuAKE    # one benchmark (repeat --only for more)
python docs/benchmark_survey/download_datasets.py                  # all, about 9.4 GB
```

Data goes to `external/benchmark_survey/<github|huggingface>/<owner>__<repo>/`
(gitignored; change with `--dest`). GitHub sources are shallow clones;
Hugging Face datasets are fetched file by file over HTTPS with the standard
library only (set `HF_TOKEN` for gated ones). Re-running skips what is
already there.

After downloading, unpack the three archives into
`external/benchmark_survey/_unzipped/<same folder>/` (the paths
`dataset_inventory.json` expects) and convert the parquet files once, so the
dashboard can read them:

```bash
venvs/easyedit_venv/bin/python scripts/convert_survey_parquet.py
```

The dashboard's Datasets page shows them under "Other datasets", sorted into
type buckets (`dashboard/backend/survey_datasets.py`), with each benchmark's
record-audit rate.

Notes:
- The downloaded repositories are third-party: read their data, don't run
  their code.
- A few benchmarks ship their data as archives (CKEBench, RuleEdit-200,
  CHED) — unzip them yourself; TRACK only has Git LFS pointers; 17 benchmarks
  have no data in their repo at all (see `dataset_inventory.json`).
- CounterFact and ZsRE have no repository of their own; copies inside other
  sources are listed in the inventory.
