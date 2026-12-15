"""Convert the survey benchmarks' parquet files to JSON Lines, once, so the
dashboard (whose backend has no pyarrow) can page them on the Datasets page.

Reads every .parquet file that docs/benchmark_survey/dataset_inventory.json
lists and writes external/benchmark_survey/_converted/<same path>.jsonl.
Existing outputs newer than their source are skipped.

Needs pyarrow, which venvs/easyedit_venv has:
    venvs/easyedit_venv/bin/python scripts/convert_survey_parquet.py
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(os.environ.get("KE_PROJECT_ROOT") or Path(__file__).resolve().parents[1])
INVENTORY = ROOT / "docs" / "benchmark_survey" / "dataset_inventory.json"
DOWNLOADS = ROOT / "external" / "benchmark_survey"
CONVERTED = DOWNLOADS / "_converted"


def _plain(value):
    """pyarrow hands back bytes, dates and numpy-free scalars; make them JSON."""
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(v) for v in value]
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return str(value)


def main():
    import pyarrow.parquet as pq

    paths = sorted({
        ROOT / f["path"]
        for entry in json.loads(INVENTORY.read_text())
        for f in entry.get("files") or []
        if f["path"].endswith(".parquet")
    })
    failed = 0
    for src in paths:
        rel = src.relative_to(DOWNLOADS)
        out = CONVERTED / (str(rel) + ".jsonl")
        if not src.is_file():
            print(f"missing (download it first): {rel}")
            failed += 1
            continue
        if out.is_file() and out.stat().st_mtime >= src.stat().st_mtime:
            print(f"up to date: {rel}")
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        tmp = out.with_suffix(".jsonl.part")
        n = 0
        with tmp.open("w") as f:
            for batch in pq.ParquetFile(src).iter_batches(batch_size=2048):
                for row in batch.to_pylist():
                    f.write(json.dumps(_plain(row), ensure_ascii=False) + "\n")
                    n += 1
        tmp.replace(out)
        print(f"{n:>8} rows  {rel}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
