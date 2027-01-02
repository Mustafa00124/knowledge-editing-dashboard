"""Maintainer utility to export matched, no-hint response data from the local archive.

Run from the project root with a fresh output directory. Reviewers use the shipped
snapshot instead. No prompts, model weights or dashboard credentials are needed.
"""
import csv
import gzip
import json
import sys
from itertools import zip_longest
from pathlib import Path

BASE = Path("results/main")
NEW = BASE / "dl_edit_best_settings"
OLD = BASE / "dl_edit_paired/core1_full_20261228"
REVIEW = NEW / "graded_matched/review"
RAW = Path("archive/core1_best_judge")
KINDS = dict(direct="D", paraphrase="P", reasoning="R", near="N", far="F")


def lines(path):
    with path.open() as source:
        yield from map(json.loads, source)


def key(run, row):
    rid, arm, mode = row["id"].split("/")
    k = KINDS[row["kind"]]
    if row["phase"] == "before":
        k = "p" + k
    return run["method"], run["model"], rid, arm, mode, k


def current():
    runs = {r["run"]: r for r in json.loads((NEW / "manifest.json").read_bytes())}
    with (REVIEW / "labels.csv").open() as src:
        labels = {(r["method"], r["model"], r["rid"], r["arm"], r["mode"], r["kind"]): r
                  for r in csv.DictReader(src)}
    for row, route in zip_longest(lines(RAW / "raw.jsonl"), lines(RAW / "routes.jsonl")):
        run = runs[row["run"]]
        ix = key(run, row)
        if ix[4] != row["fmt"] or ix[4] != run["dataset_subset"]:
            raise ValueError(ix)
        k = ix[-1]
        if k.startswith("p") and k != "pR":
            continue
        entry = labels.pop(ix)
        local = k in ("N", "F")
        review = route.get("locality" if local else "answer") or ""
        raw = entry["before_review"]
        if review != entry["key"] or (not review and raw != route["local" if local else "label"]):
            raise ValueError(ix)
        yield (*ix, raw, review, row["response"], row["target"])
    if labels:
        raise ValueError("Missing current responses")


def earlier():
    with (OLD / "launches.csv").open() as src:
        runs = {r["run"]: r for r in csv.DictReader(src)}
    with (OLD / "graded/scores.csv").open(newline="") as src:
        for row in csv.DictReader(src):
            run = runs[row["run"]]
            if run["method"] == "edit_context" or row["kind"] not in KINDS:
                continue
            ix = key(run, row)
            k = ix[-1]
            if ix[4] != row["fmt"] or (k.startswith("p") and k != "pR"):
                continue
            label = row["stability" if k in ("N", "F") else "label"]
            yield (*ix, label, "", row["response"], row["target"])


def baseline(name):
    """Pre-edit answers used to judge whether the locality probes stayed stable."""
    if name == "current":
        runs = {r["run"]: r for r in json.loads((NEW / "manifest.json").read_bytes())}
        rows = lines(RAW / "raw.jsonl")
    else:
        with (OLD / "launches.csv").open() as src:
            runs = {r["run"]: r for r in csv.DictReader(src)}
        rows = csv.DictReader((OLD / "graded/scores.csv").open(newline=""))
    for row in rows:
        run = runs[row["run"]]
        if (row["phase"] == "before" and row["kind"] in ("near", "far")
                and run["method"] != "edit_context"):
            ix = key(run, row)
            if ix[4] == row["fmt"]:
                yield (*ix, row["response"], row["target"])


def export_baselines(dest):
    for name in ("current", "earlier"):
        with gzip.open(dest / (name + "-locality.csv.gz"), "xt", newline="") as out:
            writer = csv.writer(out)
            writer.writerow("method model rid arm mode kind response target".split())
            writer.writerows(baseline(name))


def export_screen(dest):
    with (BASE / "dl_edit_paired/expansion_screen/confirmed.csv").open(newline="") as src:
        with gzip.open(dest / "screen.csv.gz", "xt", encoding="utf8", newline="") as out:
            fields = "record arm stage model kind target response state".split()
            writer = csv.DictWriter(out, fieldnames=fields, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(csv.DictReader(src))


def export(dest):
    from .tuning import snapshot
    from .tuning_audit import snapshot as snapshot_probes
    snapshot(dest)
    snapshot_probes(dest)
    export_baselines(dest)
    export_screen(dest)
    for name, source in [("current", current), ("earlier", earlier)]:
        with gzip.open(dest / (name + ".csv.gz"), "xt", newline="") as out:
            writer = csv.writer(out)
            writer.writerow("method model rid arm mode kind label key response target".split())
            writer.writerows(source())
    with gzip.open(dest / "review.jsonl.gz", "xb") as out:
        out.write((REVIEW / "audit.jsonl").read_bytes())


if __name__ == "__main__":
    export(Path(sys.argv[1]))
