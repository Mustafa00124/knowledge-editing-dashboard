#!/usr/bin/env python3
"""Download the released data of the surveyed knowledge-editing benchmarks.

Reads dataset_sources.csv (one row per source repository) and puts each source
in its own subfolder of the destination, named as in the csv's `folder`
column (github/<owner>__<repo> or huggingface/<owner>__<name>).

- GitHub sources: shallow `git clone --depth 1`.
- Hugging Face datasets: every file of the dataset repository, fetched over
  HTTPS with the public Hub API (no extra packages; set HF_TOKEN for gated
  datasets).

The default destination, external/benchmark_survey/ at the project root, is
gitignored. Sizes are in the csv's measured_size_gb column (about 9.4 GB in all,
UniEdit and BabelEdits being the largest).

Downloaded repositories are third-party code and data: read the data files,
but do not run their scripts.

Examples:
  python docs/benchmark_survey/download_datasets.py --list
  python docs/benchmark_survey/download_datasets.py --only MQuAKE --only RippleEdits
  python docs/benchmark_survey/download_datasets.py --dry-run
  python docs/benchmark_survey/download_datasets.py          # everything
"""
import argparse
import csv
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DEFAULT_DEST = os.path.join(PROJECT_ROOT, "external", "benchmark_survey")
SOURCES = os.path.join(HERE, "dataset_sources.csv")


def load_sources():
    with open(SOURCES, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def matches(row, patterns):
    if not patterns:
        return True
    hay = (row["folder"] + " " + row["benchmarks"]).lower()
    return any(p.lower() in hay for p in patterns)


def clone_github(url, dest, dry):
    cmd = ["git", "clone", "--depth", "1", "--quiet", url, dest]
    print("  " + " ".join(cmd))
    if not dry:
        subprocess.run(cmd, check=True)


def hf_request(url):
    req = urllib.request.Request(url, headers={"User-Agent": "benchmark-survey-downloader"})
    token = os.environ.get("HF_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    return urllib.request.urlopen(req)


def download_hf(url, dest, dry):
    repo = url.split("huggingface.co/datasets/", 1)[1].strip("/")
    with hf_request(f"https://huggingface.co/api/datasets/{repo}") as r:
        files = [s["rfilename"] for s in json.load(r).get("siblings", [])]
    print(f"  {len(files)} files from huggingface.co/datasets/{repo}")
    if dry:
        return
    for name in files:
        target = os.path.join(dest, *name.split("/"))
        if os.path.exists(target):
            continue
        os.makedirs(os.path.dirname(target), exist_ok=True)
        quoted = urllib.parse.quote(name)
        src = f"https://huggingface.co/datasets/{repo}/resolve/main/{quoted}"
        print("    " + name)
        tmp = target + ".part"
        with hf_request(src) as r, open(tmp, "wb") as out:
            while True:
                chunk = r.read(1 << 20)
                if not chunk:
                    break
                out.write(chunk)
        os.replace(tmp, target)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dest", default=DEFAULT_DEST, help="destination folder (default: external/benchmark_survey)")
    ap.add_argument("--only", action="append", default=[], help="substring of the folder or benchmark name; repeatable")
    ap.add_argument("--list", action="store_true", help="list the sources and exit")
    ap.add_argument("--dry-run", action="store_true", help="show what would be downloaded")
    args = ap.parse_args()

    rows = [r for r in load_sources() if matches(r, args.only)]
    if args.list:
        for r in rows:
            print(f"{r['measured_size_gb']:>7} GB  {r['folder']:45s} {r['benchmarks']}")
        print(f"{len(rows)} sources")
        return 0

    failed = []
    for r in rows:
        dest = os.path.join(args.dest, *r["folder"].split("/"))
        print(f"{r['folder']}  ({r['measured_size_gb']} GB)")
        if os.path.isdir(dest) and os.listdir(dest) and r["source_url"].startswith("https://github.com/"):
            print("  already present, skipped")
            continue
        try:
            if r["source_url"].startswith("https://github.com/"):
                if not args.dry_run:
                    os.makedirs(os.path.dirname(dest), exist_ok=True)
                clone_github(r["source_url"], dest, args.dry_run)
            elif r["source_url"].startswith("https://huggingface.co/datasets/"):
                download_hf(r["source_url"], dest, args.dry_run)
            else:
                print("  unsupported source, skipped: " + r["source_url"])
        except Exception as e:  # keep going; report at the end
            print(f"  FAILED: {e}")
            failed.append(r["folder"])
    if failed:
        print("\nFailed: " + ", ".join(failed))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
