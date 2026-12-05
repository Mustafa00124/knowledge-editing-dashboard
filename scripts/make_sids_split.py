#!/usr/bin/env python3
"""Build Sid's Dataset dev/test split: splits/SidsDataset/records.json.

Since 2026-11-11 the two splits are separate folders of separate records
(datasets/SidsDataset/SPEC.md, Shape per topic):
  - dev: every revision (replace) and expansion (insert) record under
    datasets/SidsDataset/dev/ (120 records, 12 per topic, ids
    <topic>-<operation>-d1NN), only for hyperparameter tuning. Contraction
    (delete) records are not tuned on (user decision 2026-11-28);
  - dev_step1: tuning step 1 only (the wide first look at all ten methods): 20 revision
    records of dev, per topic the concept-assertion fact (slot d101) and the role-assertion
    fact (slot d103). A named split, chosen explicitly; steps 2 and 3 use dev.
  - test: every record under datasets/SidsDataset/records/ (the main split).
Every run uses every record of the split it names.
They share no edited fact or subject (validate.py dev checks), so nothing is
held out of test any more.

The file lists record ids, so editing a record does not invalidate it:
    python scripts/make_sids_split.py
Tuning runs use --data_path datasets/SidsDataset/dev --split dev; main runs
--data_path datasets/SidsDataset/records --split test.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "SidsDataset"
OUT = ROOT / "splits" / "SidsDataset" / "records.json"
VERSION = 5  # 5 (2026-11-28): dev_step1 named split; 4: dev = revision and expansion only (120); 3: no screen
DEV_OPERATIONS = ("replace", "insert")  # revision and expansion; contraction (delete) is not tuned on
STEP1_SLOTS = ("d101", "d103")            # per topic: the concept-assertion and the role-assertion revision


def load(folder):
    return [json.loads(p.read_text()) for p in sorted((DATASET / folder).glob("*/*/*.json"))]


def build():
    dev = load("dev")
    test = load("records")
    return {
        "version": VERSION, "kind": "ids",
        "note": "Sid's Dataset: dev = every revision (replace) and expansion (insert) record in dev/ (tuning only; "
                "contraction is not tuned on), test = every record in records/ (scripts/make_sids_split.py)",
        "dev_operations": list(DEV_OPERATIONS),
        "dev": sorted(r["id"] for r in dev if r["edit_operation"] in DEV_OPERATIONS),
        "dev_step1": sorted(r["id"] for r in dev
                            if r["edit_operation"] == "replace" and r["id"].rsplit("-", 1)[1] in STEP1_SLOTS),
        "excluded": [],
        "test_count": len(test),
    }


if __name__ == "__main__":
    info = build()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(info, indent=1, ensure_ascii=False) + "\n")
    print(f"{OUT.relative_to(ROOT)}: {len(info['dev'])} dev, {len(info['dev_step1'])} dev_step1, {info['test_count']} test")
