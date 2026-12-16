"""Convert a benchmark's released parquet tables to JSON Lines beside them
(<file>.parquet -> <file>.parquet.jsonl), so the dashboard, whose backend has
no pyarrow, can page them. The "parquet" build step of a datasets/<Name>/
SOURCE.json runs this (dashboard/backend/sources.py), with a Python that has
pyarrow (venvs/easyedit_venv does). Outputs newer than their source are kept.

    venvs/easyedit_venv/bin/python scripts/convert_parquet.py datasets/WikiDYK [...]
"""
import json
import sys
from pathlib import Path


def _plain(value):
    """pyarrow hands back bytes, dates and decimals; make them JSON."""
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(v) for v in value]
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return str(value)


def convert(folder):
    import pyarrow.parquet as pq

    manifest = json.loads((folder / "SOURCE.json").read_text())
    for entry in manifest["files"]:
        if not entry["path"].endswith(".parquet"):
            continue
        src = folder / entry["path"]
        out = src.with_name(src.name + ".jsonl")
        if out.is_file() and out.stat().st_mtime >= src.stat().st_mtime:
            print(f"  up to date: {entry['path']}")
            continue
        tmp = out.with_name(out.name + ".part")
        n = 0
        with tmp.open("w") as f:
            for batch in pq.ParquetFile(src).iter_batches(batch_size=2048):
                for row in batch.to_pylist():
                    f.write(json.dumps(_plain(row), ensure_ascii=False) + "\n")
                    n += 1
        tmp.replace(out)
        print(f"  {n:>8} rows  {entry['path']}")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for arg in sys.argv[1:]:
        convert(Path(arg).resolve())


if __name__ == "__main__":
    main()
