"""Benchmarks from the literature survey (docs/benchmark_survey/), browsable
on the Datasets page under "Other datasets", sorted into buckets by what they
test.

The survey's dataset_inventory.json says, per benchmark, which released files
hold its evaluation data (paths relative to the project root, under
external/benchmark_survey/, which download_datasets.py fills). This module
only serves files the inventory names, so nothing else in that folder of
third-party repositories is readable through the dashboard.

Benchmarks we already curate under datasets/ (MQuAKE, UniEdit, ...) keep
their curated view; the bucket list links the two, and their survey release
files are offered beside it.

Formats: .json and .jsonl page like datasets/ (datasets_reader.preview_path);
.csv pages by row; .txt by line; .parquet only once converted to .jsonl under
external/benchmark_survey/_converted/ (scripts/convert_survey_parquet.py, the
backend has no pyarrow); .pkl is never opened (unpickling third-party data
runs code).
"""
import csv
import glob
import json
import sys
from pathlib import Path

import config
import datasets_reader

SURVEY_DOCS = config.PROJECT_ROOT / "docs" / "benchmark_survey"
INVENTORY = SURVEY_DOCS / "dataset_inventory.json"
AUDIT_SUMMARY = SURVEY_DOCS / "record_audit" / "summary.csv"
DOWNLOAD_ROOT = config.PROJECT_ROOT / "external" / "benchmark_survey"
CONVERTED_ROOT = DOWNLOAD_ROOT / "_converted"

BUCKETS = [
    {"id": "single", "label": "Single facts",
     "description": "One fact rewritten and asked directly, reworded and next to unrelated neighbours."},
    {"id": "multihop", "label": "Multi-hop & ripple effects",
     "description": "Whether an edit carries over to facts that follow from it: multi-hop questions, ripple effects, compositions."},
    {"id": "logic", "label": "Rules, logic & conflicts",
     "description": "Edits of rules, taxonomies and relations, their logical consequences, and edits that conflict with each other."},
    {"id": "multilingual", "label": "Multilingual",
     "description": "An edit made in one language and asked in others."},
    {"id": "temporal", "label": "Time & real-world updates",
     "description": "Real changes in the world, time-stamped facts and newly emerging knowledge."},
    {"id": "context", "label": "Context & robustness",
     "description": "Edited knowledge under distracting or conflicting context, attacks and long editing sequences."},
    {"id": "domain", "label": "Long-form & domain text",
     "description": "Documents, unstructured text and specialist domains (medicine, law, finance, scripts)."},
    {"id": "commonsense", "label": "Commonsense & puzzles",
     "description": "Commonsense judgements and riddles rather than encyclopaedic facts."},
]

# Inventory benchmark name prefix -> (key, short label, bucket, curated key).
# The key is the record audit's slug where the benchmark was audited, so the
# audit summary joins on it. The curated key names the datasets/ benchmark
# (datasetCatalog.js) holding the same data, if any.
SURVEY = [
    ("DocMEdit", "docmedit", "DocMEdit", "domain", None),
    ("FAME", "fame", "FAME", "single", None),
    ("TimeConflict", "timeconflict", "TimeConflict", "temporal", None),
    ("CounterFact-dagger", "counterfact_dagger", "CounterFact†", "temporal", None),
    ("WikiBigEdit", "wikibigedit", "WikiBigEdit", "temporal", None),
    ("MLaKE", "mlake", "MLaKE", "multilingual", None),
    ("CKEBench", "ckebench", "CKEBench", "commonsense", None),
    ("CRAFT", "craft", "CRAFT", "temporal", None),
    ("DepEdit", "depedit", "DepEdit", "logic", None),
    ("RippleEdits-Popular", "ripple_popular_chainedit", "RippleEdits-Popular", "multihop", None),
    ("RuleEdit-200", "ruleedit200", "RuleEdit-200", "logic", None),
    ("RippleBench", "ripplebench", "RippleBench", "multihop", None),
    ("UnKEBench", "unkebench", "UnKEBench", "domain", "UnKEBench"),
    ("MzsRE", "mzsre", "MzsRE", "multilingual", None),
    ("TRACK", "track", "TRACK", "context", None),
    ("S2RKE", "s2rke", "S2RKE", "multihop", None),
    ("Probe Set", "probe_csk", "MEMIT-CSK probes", "commonsense", None),
    ("ScEdit", "scedit", "ScEdit", "domain", None),
    ("LeKUBE", "lekube", "LeKUBE", "domain", None),
    ("clark", "clark", "clark", "temporal", None),
    ("UnFine", "unfine", "UnFine", "domain", None),
    ("Cross-format", "crossformat", "Cross-format", "single", None),
    ("TAXI", "taxi", "TAXI", "logic", "TAXI"),
    ("English-Catalan", "memat", "English-Catalan CF", "multilingual", None),
    ("RippleEdits", "rippleedits", "RippleEdits", "multihop", "RippleEdits"),
    ("BMIKE-53", "bmike53", "BMIKE-53", "multilingual", None),
    ("Cross-lingual editing", "lime", "LiME", "multilingual", None),
    ("Unnamed dynamic-event", "chronos", "Chronos events", "temporal", None),
    ("CHED", "ched", "CHED", "context", "CHED"),
    ("Kamel-derived", "mdmke", "Kamel multi-token", "single", None),
    ("FineTuneBench", "finetunebench", "FineTuneBench", "single", None),
    ("CompKE", "compke", "CompKE", "multihop", None),
    ("Controlled RippleEdit", "propmend", "Controlled RippleEdit", "multihop", None),
    ("XME", "xme", "XME", "multilingual", None),
    ("EditAttack", "editattack", "EditAttack", "context", None),
    ("KnowGIC", "knowgic", "KnowGIC", "multihop", None),
    ("PEAK", "peak", "PEAK", "multihop", None),
    ("MedVersa", "medversa", "MedVersa", "domain", None),
    ("MQD", "mqd", "MQD", "single", None),
    ("Semi-synthetic Wikidata", "belief_revision", "Belief-revision testbed", "logic", None),
    ("Compositional Model Editing", "cme", "CME", "multihop", None),
    ("MQuAKE", "mquake", "MQuAKE", "multihop", "MQuAKE"),
    ("EREN", "eren", "EREN sets", "single", None),
    ("MULFE", "mulfe", "MULFE", "multilingual", None),
    ("AlphaSet", "alphaset", "AlphaSet", "single", None),
    ("OneEdit", "oneedit", "OneEdit", "single", None),
    ("ConflictEdit", "conflictedit", "ConflictEdit / RoundEdit", "logic", "ConflictEdit"),
    ("Memory Consolidation", "cortex", "Cortex testbed", "context", None),
    ("UltraEditBench", "ultraeditbench", "UltraEditBench", "single", None),
    ("WikiDYK", "wikidyk", "WikiDYK", "temporal", None),
    ("UniEdit", "uniedit", "UniEdit", "multihop", "UniEdit"),
    ("BabelEdits", "babeledits", "BabelEdits", "multilingual", None),
    ("FACTPROP", "factprop", "FACTPROP", "multihop", None),
    ("EasyEdit benchmark", "easyedit", "EasyEdit ZsRE/CF", "single", None),
    ("KnowEdit", "knowedit", "KnowEdit", "single", "KnowEdit"),
    ("CKnowEdit", "cknowedit", "CKnowEdit", "multilingual", None),
    ("Behemoth", "behemoth", "Behemoth", "single", None),
    ("KnowledgeSmith", "knowledgesmith", "KnowledgeSmith", "multihop", None),
    ("FictBio", "fictbio", "FictBio", "single", None),
    ("MRLF-Bench", "mrlf", "MRLF-Bench", "domain", None),
    ("CounterFact (copies", "counterfact", "CounterFact", "single", None),
    ("ZsRE (copies", "zsre", "ZsRE", "single", None),
]

# Curated benchmarks under datasets/ that the survey has no release files for.
CURATED_ONLY = [
    ("AlteredRiddles", "Altered Riddles", "commonsense"),
    ("Bi-ZsRE", "Bi-ZsRE", "multilingual"),
    ("DUnE", "DUnE", "domain"),
    ("EditEverything", "AnyEdit", "domain"),
    ("ReCoE", "ReCoE", "multihop"),
    ("RelEdit", "RelEdit", "logic"),
    ("RealTimeQA", "RealTimeQA", "temporal"),
]

# Some released CSVs hold whole documents in one cell (FineTuneBench coding).
csv.field_size_limit(min(sys.maxsize, 2**31 - 1))

_SKIPPED_SUFFIXES = {".pkl": "pickle files are not opened (unpickling third-party data runs code)"}


def _match(name):
    # Longest prefix wins, so "CKnowEdit" never lands on "KnowEdit" and
    # "RippleEdits-Popular" never on "RippleEdits".
    hits = [row for row in SURVEY if name.startswith(row[0])]
    return max(hits, key=lambda row: len(row[0])) if hits else None


def _inventory():
    return json.loads(INVENTORY.read_text())


def _audit_summary():
    if not AUDIT_SUMMARY.exists():
        return {}
    with AUDIT_SUMMARY.open(newline="") as f:
        return {row["slug"]: row for row in csv.DictReader(f)}


def _rel(path):
    return str(path.relative_to(DOWNLOAD_ROOT))


def _expand(entry):
    """The inventory's files for one benchmark, globs expanded, each with
    whether it is on disk and how it would be read."""
    out = []
    for f in entry.get("files") or []:
        pattern = config.PROJECT_ROOT / f["path"]
        if not str(pattern.resolve()).startswith(str(DOWNLOAD_ROOT.resolve())):
            continue
        paths = sorted(Path(p) for p in glob.glob(str(pattern))) if any(c in f["path"] for c in "*?[") else [pattern]
        if not paths:
            paths = [pattern]
        for path in paths:
            item = {"path": _rel(path) if path.is_relative_to(DOWNLOAD_ROOT) else f["path"],
                    "split": f.get("split") or "", "n_records": f.get("n_records") if len(paths) == 1 else None,
                    "exists": path.is_file(), "readable": True, "reason": ""}
            if path.suffix in _SKIPPED_SUFFIXES:
                item.update(readable=False, reason=_SKIPPED_SUFFIXES[path.suffix])
            elif path.suffix == ".parquet":
                converted = CONVERTED_ROOT / (_rel(path) + ".jsonl")
                item["exists"] = converted.is_file()
                if not converted.is_file():
                    item.update(readable=False, reason="parquet: run scripts/convert_survey_parquet.py once after downloading")
            out.append(item)
    return out


def catalog():
    """Buckets and every benchmark in them, survey and curated alike."""
    audit = _audit_summary()
    benchmarks = []
    for entry in _inventory():
        row = _match(entry["benchmark"])
        if row is None:
            continue
        _, key, label, bucket, curated = row
        files = _expand(entry)
        summary = audit.get(key)
        benchmarks.append({
            "key": key, "label": label, "bucket": bucket, "name": entry["benchmark"],
            "status": entry["status"], "folder": entry.get("folder"),
            "curated": curated,
            "n_files": len(files), "n_files_on_disk": sum(f["exists"] for f in files),
            "n_readable": sum(f["exists"] and f["readable"] for f in files),
            "notes": entry.get("notes") or "", "schema": entry.get("schema") or {},
            "question_types": entry.get("question_types") or [],
            "audit": None if summary is None else {
                "records_audited": int(summary["records_audited"]),
                "records_invalid": int(summary["records_invalid"]),
                "pct_records_invalid": float(summary["pct_records_invalid"]),
                "ci95": [float(summary["ci95_low"]), float(summary["ci95_high"])],
                "top_patterns": summary.get("top_patterns", ""),
            },
        })
    for curated, label, bucket in CURATED_ONLY:
        benchmarks.append({
            "key": curated, "label": label, "bucket": bucket, "name": label, "status": "curated",
            "curated": curated,
            "n_files": 0, "n_files_on_disk": 0, "n_readable": 0, "notes": "", "schema": {},
            "question_types": [], "audit": None,
        })
    benchmarks.sort(key=lambda b: b["label"].lower())
    return {"buckets": BUCKETS, "benchmarks": benchmarks}


def _entry(key):
    for entry in _inventory():
        row = _match(entry["benchmark"])
        if row and row[1] == key:
            return entry
    raise KeyError(key)


def list_files(key):
    return _expand(_entry(key))


def _allowed(key, rel_path):
    for f in list_files(key):
        if f["path"] == rel_path:
            if not f["readable"]:
                raise ValueError(f["reason"])
            path = (DOWNLOAD_ROOT / rel_path).resolve()
            if path.suffix == ".parquet":
                path = (CONVERTED_ROOT / (rel_path + ".jsonl")).resolve()
            if not str(path).startswith(str(DOWNLOAD_ROOT.resolve()) + "/"):
                raise ValueError("bad path")
            return path
    raise ValueError("not one of this benchmark's files")


def preview(key, rel_path, offset=0, limit=20):
    path = _allowed(key, rel_path)
    if not path.is_file():
        return {"error": "not downloaded", "total": 0, "offset": offset, "limit": limit, "records": []}
    if path.suffix == ".jsonl":
        return datasets_reader.preview_path(path, offset, limit)
    if path.suffix == ".json":
        try:
            data = datasets_reader._load_json(path)
        except json.JSONDecodeError as exc:
            if not exc.msg.startswith("Extra data"):
                return {"error": f"This file is not valid JSON as released ({exc}).",
                        "total": 0, "offset": offset, "limit": limit, "records": []}
            # JSON Lines saved as .json (RippleBench).
            return _page_lines(path, offset, limit)
        return datasets_reader.page_data(_reshape(data), offset, limit)
    if path.suffix in (".csv", ".tsv"):
        records, total = [], 0
        with path.open(newline="", errors="replace") as f:
            for i, row in enumerate(csv.DictReader(f, delimiter="\t" if path.suffix == ".tsv" else ",")):
                total += 1
                if offset <= i < offset + limit:
                    records.append(row)
        return {"total": total, "offset": offset, "limit": limit, "records": records}
    return _page_lines(path, offset, limit)


def _reshape(data):
    """Two release shapes that would otherwise page as a handful of huge
    records: pandas' column-oriented to_json (TAXI: column -> {row: value})
    becomes one record per row, and a mapping of keys to lists of unequal
    length (clark: timestamp -> questions, LeKUBE: law article -> items)
    becomes one record per item, carrying its key as "_key"."""
    if not isinstance(data, dict) or not data:
        return data
    values = list(data.values())
    if all(isinstance(v, dict) for v in values):
        rows = list(values[0])
        if rows and all(str(r).isdigit() for r in rows) and all(list(v) == rows for v in values):
            return [{column: data[column][row] for column in data} for row in rows]
        return data
    # Parallel columns (DUnE: {"edits": [...], "test_inputs": [...]}) have a
    # few field names of one length; more than 20 keys are groups (LeKUBE's
    # LawAdd: 180 law articles of exactly 5 items each).
    if all(isinstance(v, list) for v in values) and (len({len(v) for v in values}) > 1 or len(values) > 20):
        return [{"_key": key, **item} if isinstance(item, dict) else {"_key": key, "value": item}
                for key, items in data.items() for item in items]
    return data


def _page_lines(path, offset, limit):
    records, total = [], 0
    with path.open(errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            if offset <= total < offset + limit:
                try:
                    records.append(json.loads(line))
                except ValueError:
                    records.append({"line": line})
            total += 1
    return {"total": total, "offset": offset, "limit": limit, "records": records}
