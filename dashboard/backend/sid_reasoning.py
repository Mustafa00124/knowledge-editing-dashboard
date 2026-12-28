"""Read DL Edit Core responses per independent intervention, separately from DL Edit General."""
import hashlib
import json
import sys

import config
import datasets_reader
import sid_responses

_protocol = str(config.EXPERIMENTS_DIR / "run_experiment")
if _protocol not in sys.path:
    sys.path.insert(0, _protocol)
from sid_reasoning_protocol import (  # noqa: E402
    DATASET_FOLDERS as DATASETS, FORMATS, completed_probe, fixed_probe, probe, result_folder,
)

QUERY_TYPES = {"direct": "direct", "paraphrase": "paraphrase", "reasoning": "reasoning",
               "near": "unrelated_near", "far": "unrelated_far"}


def record_hash(record):
    return hashlib.sha256(json.dumps(record, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _audit(saved, models, prompt, original):
    audit = {}
    for model, row in saved.get("audit", {}).items():
        if model not in models:
            continue
        # An expansion with no pre-edit gold can have a saved answer but no correctness score.
        status = "unscored" if original is None else {1: "green", 0: "red"}.get(row.get("score"), "yellow")
        audit[model] = {**row, "status": status, "asked": True, "expected": original, "prompt": prompt}
    return audit


def _fixed_questions(rec, saved, models, fmt):
    """Fixed links have a baseline audit but no corresponding edit or method results."""
    results = {}
    for link in rec.get("fixed_knowledge", []):
        key = link["key"]
        stored = saved.get("fixed_knowledge", {}).get(key, {}).get("formats", {}).get(fmt, {})
        q = fixed_probe(link, fmt)
        results[key] = {"audit": _audit(stored, models, q["prompt"], q["original_answer"])}
    return results


def _query(record, edit, key, saved, models, methods, edit_format, eval_format):
    """Render exactly the question used by this evaluation."""
    q = probe(record, edit, key, eval_format)
    prompt, original = q["prompt"], q["original_answer"]
    expected = {"rule": "new", **{k: q[k] for k in ("original_answer", "new_answer",
                "original_accept", "new_accept") if k in q}}
    audit = _audit(saved, models, prompt, original)
    responses = {}
    # An audit only depends on the probe. A post-edit response depends on both formats.
    legacy = saved.get("methods", {}) if edit_format == eval_format == "choice" else {}
    for method, per_model in saved.get("methods_by_edit", {}).get(edit_format, legacy).items():
        if method not in methods:
            continue
        for model, result in per_model.items():
            if model not in models or not result.get("after"):
                continue
            before = result.get("before")
            if original is None and before:
                before = {**before, "unscored": True, "score": None}
            after = {**result["after"], "expected": expected}
            qtype = QUERY_TYPES[key]
            if key in record["locality"]:
                after["before"] = (before or {}).get("response")
            dot = sid_responses.classify(after, qtype, before, {"edit": {"object": edit["direct"]["new_answer"]}}, key)
            responses.setdefault(method, {})[model] = {
                "run": {"run": result.get("run")}, "edited": True, "question": prompt, "query_type": qtype,
                "edit_context": result.get("edit_context"), "expected": expected,
                "before": before, "after": {**after, "dot": dot},
            }
    return {"audit": audit, "methods": responses}


def status(topic, operation, family, edit_format="choice", eval_format="choice", dataset="Sid2"):
    if dataset not in DATASETS:
        raise ValueError("Unknown DL Edit Core dataset")
    if edit_format not in FORMATS or eval_format not in FORMATS:
        raise ValueError("Unknown DL Edit Core format")
    source = sid_responses.DEFAULT_SOURCE
    models = sid_responses.source_models(source)
    methods = dict(sid_responses.source_methods(source))
    records = {}
    root = result_folder(config.MAIN_RESULTS_DIR, dataset) / "records"
    page = datasets_reader.preview(dataset, "records.json", limit=1000)
    for rec in page["records"]:
        if (rec["topic"], rec["operation"], rec["family"]) != (topic, operation, family):
            continue
        rid = rec["id"]
        try:
            saved = json.loads((root / f"{rid}.json").read_bytes())
        except FileNotFoundError:
            continue
        # The previous two-question dataset reused IDs. Edits, support, and option
        # order are all part of the identity of a current result.
        if saved.get("record_sha256") != record_hash(rec):
            records[rid] = {"stale": True}
            continue
        arms = {}
        for edit in rec["interventions"]:
            arm = saved.get("interventions", {}).get(edit["key"], {})
            current = arm.get("formats", {}).get(eval_format, arm if eval_format == "choice" else {})
            queries = {k: _query(rec, edit, k, v, models, methods, edit_format, eval_format)
                       for k, v in current.get("queries", {}).items() if k in QUERY_TYPES}
            arms[edit["key"]] = {"formal": arm.get("formal"), "queries": queries}
        records[rid] = {"interventions": arms,
                        "fixed_knowledge": _fixed_questions(rec, saved, models, eval_format)}
        completed = saved.get("complete_expansion", {}).get(eval_format)
        if rec["operation"] == "expansion" and completed:
            q = completed_probe(rec, eval_format)
            records[rid]["complete_expansion"] = {
                "audit": _audit(completed, models, q["prompt"], q["original_answer"])
            }
    return {"dataset": dataset, "edit_format": edit_format, "eval_format": eval_format,
            "models": models, "methods": [{"key": k, "label": v} for k, v in methods.items()],
            "records": records}
