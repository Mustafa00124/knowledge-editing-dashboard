"""Model audit results (experiments/model_audit): for each model, whether it
already gives Sid's Dataset's original answers before any editing. Read from
<out_root>/runs/<run>/summary.json (counts) and responses.jsonl (every query,
response and judge label).

audit_status() turns the newest run per model into a status per Sid's Dataset
record and query (green, red, yellow) for the Datasets page; which queries
the audit asks, their keys and hashes come from
experiments/model_audit/audit_queries.py, the file the audit itself uses."""
import importlib.util
import json
import threading
from datetime import datetime, timezone
from pathlib import Path

import config
import results_reader

EXPERIMENT = "model_audit"
AUDIT_QUERIES = config.EXPERIMENTS_DIR / "model_audit" / "audit_queries.py"
SIDS_RECORDS = config.DATASETS_DIR / "SidsDataset" / "records"
# Every auditable model with its family, variant and size: the audit's own
# registry (experiments/model_audit/models.json). The status columns open on
# the four main instruct models (CRITERIA's AUDIT_MODELS), then the others in
# registry (family) order, then anything else.
REGISTRY_FILE = config.EXPERIMENTS_DIR / "model_audit" / "models.json"


def registry():
    try:
        return json.loads(REGISTRY_FILE.read_text())["models"]
    except (OSError, ValueError, KeyError):
        return []


# The models the main experiments edit (the Datasets page's default dots).
EDITED_MODELS = ["qwen3-4b", "smollm3-3b", "llama-3.1-8b-instruct"]
MAIN_MODELS = ["qwen3-4b-instruct-2507", "olmo-3-7b-instruct", "llama-3.1-8b-instruct", "mistral-7b-instruct-v0.1"]
OTHER_ORDER = [m["key"] for m in registry() if m["key"] not in MAIN_MODELS]
# Saved copies of earlier runs (a run tagged after its model, e.g. <model>_history_v1)
# live in runs/_archive/: listed on the Model audit page, never read as a model's live run.
ARCHIVE = "_archive"


def families(audited=()):
    """The registry grouped for the dashboard: one entry per family (tab) with
    its variants (subtabs) in registry order; `audited` marks models with a run."""
    out = {}
    for m in registry():
        f = out.setdefault(m["family"], {"family": m["family"], "label": m.get("family_label", m["family"]),
                                         "params_b": m.get("params_b"), "variants": []})
        f["variants"].append({"model": m["key"], "variant": m.get("variant"), "tab": m.get("tab", m["key"]),
                              "params_b": m.get("params_b"), "thinking": m.get("thinking"), "main": bool(m.get("main")),
                              "audited": m["key"] in audited})
    return list(out.values())
GREEN, RED, YELLOW, NOT_ASKED = "green", "red", "yellow", "na"


def _runs_dir():
    root = results_reader.out_root(EXPERIMENT)
    return Path(root) / "runs" if root else None


def runs():
    runs_dir = _runs_dir()
    out = []
    paths = sorted(runs_dir.glob("*/summary.json")) + sorted(runs_dir.glob(f"{ARCHIVE}/*/summary.json")) \
        if runs_dir and runs_dir.is_dir() else []
    for path in paths:
        try:
            summary = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        summary.pop("facts", None)
        tally = (summary.get("in_context") or {}).get("tally")
        if tally and "composition_gap" in tally:  # before the four levels: one bridge hint
            tally["retrieval_gap"] = tally.get("retrieval_gap", 0) + tally.pop("composition_gap")
        summary["run"] = path.parent.name
        summary["archived"] = path.parent.parent.name == ARCHIVE
        summary["finished_at"] = path.stat().st_mtime
        out.append(summary)
    return out


def run(name):
    runs_dir = _runs_dir()
    folder = runs_dir / name if runs_dir else None
    if folder and not (folder / "summary.json").exists():
        folder = runs_dir / ARCHIVE / name
    if not folder or folder.parent not in (runs_dir, runs_dir / ARCHIVE) or not (folder / "summary.json").exists():
        raise KeyError(name)
    summary = json.loads((folder / "summary.json").read_text())
    responses = [json.loads(line) for line in (folder / "responses.jsonl").read_text().splitlines() if line.strip()]
    _annotate(responses)
    readings = {(i["record_id"], i["key"]): GAP_LABEL_OLD.get(i["reading"], i["reading"])
                for i in (summary.get("in_context") or {}).get("items") or []}
    for r in responses:
        if r.get("query_type") == "in_context":
            r["reading"] = readings.get((r["record_id"], r.get("base_key")), r.get("reading"))
    return {"run": name, "summary": summary, "responses": responses}


# The audit's default chat prompt (experiments/model_audit/audit.py,
# --instruction short, --chat_shots 2: the runner's own prompt,
# sids_requests.render_prompt, since 2026-11-01). Runs with another
# instruction or shot count are prompt variants: the Model audit page lists
# them, but the Datasets page's status, checks and dot detail read only
# default runs. Chat runs from before the change (strict, few_words, 0 shots,
# or no instruction recorded at all) are variants now. Base models' prompts have
# no instruction or chat shots, so their runs count as default.
DEFAULT_INSTRUCTIONS = ("short", "Give only the answer, in as few words as possible. No sentence, no explanation.")
DEFAULT_CHAT_SHOTS = 2


def _is_chat(summary):
    chat = summary.get("chat")
    if chat is None:  # older summaries: tell from the model key
        model = str(summary.get("model", ""))
        chat = "instruct" in model or model == "smollm3-3b"
    return bool(chat)


def is_default_prompt(summary):
    """Whether a run's summary.json used the default prompt."""
    if not _is_chat(summary):
        return True
    return summary.get("instruction") in DEFAULT_INSTRUCTIONS and summary.get("chat_shots") == DEFAULT_CHAT_SHOTS


def _run_layers():
    """Default runs in increasing precedence. A scoped audit supersedes
    older results only for records it actually contains. Ignore saved copies
    such as model_dev_v5 when a live full run exists."""
    runs_dir = _runs_dir()
    candidates = {}
    for path in sorted(runs_dir.glob("*/summary.json")) if runs_dir and runs_dir.is_dir() else []:
        try:
            summary = json.loads(path.read_text())
            stamp = path.stat().st_mtime
        except (OSError, ValueError):
            continue
        model = summary.get("model")
        folder = path.parent
        if not model or not is_default_prompt(summary) or not (folder / "responses.jsonl").is_file():
            continue
        candidates.setdefault(model, []).append((stamp, folder))
    layers = {}
    for model, runs in candidates.items():
        full = next((r for r in runs if r[1].name == model), None)
        scoped = [r for r in runs if r[1].name.startswith((model + "_box-", model + "_op-"))
                  and (not full or r[0] > full[0])]
        layers[model] = ([full] if full else []) + sorted(scoped) or [max(runs)]
    return layers


def _newest_runs():
    """Keep the full-run cohort for the historical model-selection headlines."""
    return {model: next((r for r in runs if r[1].name == model), runs[-1])
            for model, runs in _run_layers().items()}


def check_results():
    """Use the same record precedence as the dots, including scoped audits."""
    out = []
    with _lock:
        for model, layers in sorted(_run_layers().items()):
            by_record, by_relation = {}, {}
            for mtime, folder in layers:
                records, checks = _run_detail_rows(folder)
                by_record.update(records)
                by_relation.update(checks)
            fields = ("score", "label", "response")
            facts = [{k: row[k] for k in ("record_id", "fact", *fields)}
                     for rows in by_record.values() for row in rows if row["query_type"] == "check_fact"]
            relations = [{k: row[k] for k in ("relation", "tag", *fields)} for row in by_relation.values()]
            out.append({"model": model, "run": folder.name, "finished_at": mtime, "has_checks": bool(facts or relations),
                        "facts": facts, "relations": relations})
    return out


# ---------------------------------------------------------------- per-query status
#
# Rules (one model, one query of the current record):
#   green   the newest run asked it and the judge's label passes (score 1)
#   red     it was asked and fails (score 0)
#   yellow  not asked (no run, record or query absent from the run), stale
#           (the stored hash of prompt and expected answer differs from the
#           current record's), or the judge could not label it (score None)
#   na      the audit never asks it (no pre-edit answer: a fictional insert's
#           own questions, a derived query without original_answer)
# A fact is na when none of its fact queries (direct and paraphrase; RBox:
# direct and the instance questions) is asked; otherwise yellow if any is
# yellow, green if every asked one is green, else red. The contextual query
# (the context control: the unedited model should still give the original
# answer with the distracting sentence) has its own dot and does not count
# toward the fact.

_lock = threading.Lock()
_cache = {}


def _audit_queries():
    """experiments/model_audit/audit_queries.py, reloaded when it changes."""
    mtime = AUDIT_QUERIES.stat().st_mtime
    hit = _cache.get("aq")
    if hit and hit[0] == mtime:
        return hit[1]
    spec = importlib.util.spec_from_file_location("audit_queries", AUDIT_QUERIES)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    _cache["aq"] = (mtime, module)
    return module


def _records():
    """Current Sid's Dataset records by id (main split and dev split),
    reread when any file changes."""
    paths = []
    for folder in (SIDS_RECORDS, SIDS_RECORDS.parent / "dev"):
        paths += sorted(folder.glob("*/*/*.json")) if folder.is_dir() else []
    stamps = []
    for p in paths:
        try:
            stamps.append((str(p), p.stat().st_mtime))
        except OSError:
            continue
    sig = tuple(stamps)
    hit = _cache.get("records")
    if hit and hit[0] == sig:
        return hit[1]
    out = {}
    for path, _ in stamps:
        try:
            rec = json.loads(Path(path).read_text())
        except (OSError, ValueError):
            continue
        if rec.get("id"):
            out[rec["id"]] = rec
    _cache["records"] = (sig, out)
    return out


def _row_hash(aq, row):
    """The hash a row was asked under: stored, or (older runs) recomputed from
    its prompt and the answer the judge was shown."""
    if row.get("query_hash"):
        return row["query_hash"]
    shown = row.get("original_answer") if row.get("original_answer") is not None else row.get("new_answer")
    return aq.audit_hash(row, shown, "original" if row.get("original_answer") is not None else "not_new")


def _run_rows(folder):
    """record_id -> [rows] of one run's dataset queries (checks left out),
    cached on responses.jsonl's mtime."""
    path = folder / "responses.jsonl"
    try:
        mtime = path.stat().st_mtime
    except OSError:
        return {}
    hit = _cache.get(("rows", str(path)))
    if hit and hit[0] == mtime:
        return hit[1]
    aq = _audit_queries()
    out = {}
    for line in path.read_text().splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if not r.get("record_id") or str(r.get("query_type", "")).startswith("check_") or r.get("query_type") == "in_context":
            continue
        out.setdefault(r["record_id"], []).append({
            "key": r.get("query_key"), "hash": _row_hash(aq, r), "query_type": r.get("query_type"),
            "language": r.get("language"), "score": r.get("score")})
    _cache[("rows", str(path))] = (mtime, out)
    return out


def record_status(aq, rec, rows):
    """{"fact": status, "queries": {key: status}} for one model on one
    current record, given that model's rows for it (the rules above)."""
    rows = rows or []
    keyed = {r["key"]: r for r in rows if r.get("key")}
    unkeyed = {(r["query_type"], r["language"], r["hash"]): r for r in rows if not r.get("key")}
    queries = {}
    for key, qtype, lang, item in aq.all_queries(rec, variants=True):
        answer, rule = aq.expected(rec, qtype, item)
        if answer is None:
            queries[key] = NOT_ASKED
            continue
        h = aq.audit_hash(item, answer, rule)
        row = keyed.get(key)
        if row is not None and row["hash"] != h:
            row = None  # stale: the record changed after the audit
        if row is None:
            row = unkeyed.get((qtype, lang, h))  # a run from before query keys
        score = None if row is None else row["score"]
        queries[key] = GREEN if score == 1 else RED if score == 0 else YELLOW
    got = [queries[k] for k in aq.fact_keys(rec) if queries.get(k, NOT_ASKED) != NOT_ASKED]
    fact = (NOT_ASKED if not got else YELLOW if YELLOW in got else GREEN if all(s == GREEN for s in got) else RED)
    return {"fact": fact, "queries": queries}


def _model_rank(model):
    if model in MAIN_MODELS:
        return (0, MAIN_MODELS.index(model), model)
    if model in OTHER_ORDER:
        return (1, OTHER_ORDER.index(model), model)
    return (2, 0, model)


def audit_status(only=None):
    """For the newest audit run per model, a status per current record: its
    fact and every query (green, red, yellow, na; rules above). `only`: a set
    of models to compute (the rest are never read); None computes every model.

    {"models": [ordered], "main_models": [...], "runs": {model: run},
     "audited_at": {model: iso}, "records": {id: {"fact": {model: status},
     "queries": {key: {model: status}}}}}, status green, red or yellow; a
    model left out of a map: the audit never asks that query (na).

    Cached on the records' and the newest runs' modification times."""
    with _lock:
        layers = _run_layers()
        newest = {m: runs[-1] for m, runs in layers.items()}
        audited = len(newest)
        if only is not None:
            newest = {m: v for m, v in newest.items() if m in only}
        records = _records()
        sig = (id(records), AUDIT_QUERIES.stat().st_mtime,
               tuple((m, mt, str(f), _mtime(f / "responses.jsonl")) for m in sorted(newest) for mt, f in layers[m]))
        slot = ("status", None if only is None else tuple(sorted(only)))
        hit = _cache.get(slot)
        if hit and hit[0] == sig:
            return hit[1]
        aq = _audit_queries()
        models = sorted(newest, key=_model_rank)
        rows = {m: {} for m in models}
        for m in models:
            for _, folder in layers[m]:
                rows[m].update(_run_rows(folder))
        out = {}
        for rid, rec in records.items():
            fact, queries = {}, {}
            for m in models:
                st = record_status(aq, rec, rows[m].get(rid))
                # "na" is left out to keep the payload small: a model missing
                # from a map means the audit never asks that query.
                if st["fact"] != NOT_ASKED:
                    fact[m] = st["fact"]
                for key, s in st["queries"].items():
                    if s != NOT_ASKED:
                        queries.setdefault(key, {})[m] = s
            out[rid] = {"fact": fact, "queries": queries}
        result = {
            "models": models,
            "families": families(set(models)),
            "main_models": [m for m in MAIN_MODELS],
            "runs": {m: newest[m][1].name for m in models},
            "audited_at": {m: datetime.fromtimestamp(newest[m][0], timezone.utc).isoformat(timespec="seconds")
                           for m in models},
            "records": out,
            "audited": audited,
        }
        _cache[slot] = (sig, result)
        return result


def record_status_all(rid):
    """One record's statuses for every audited model, with the family layout:
    what the audit detail modal needs for its family tabs and variant subtabs."""
    data = audit_status()
    rec = data["records"].get(rid)
    if rec is None:
        raise KeyError(rid)
    return {"models": data["models"], "families": data["families"], "audited_at": data["audited_at"], **rec}


def restrict(data, keep):
    """audit_status() reduced to the models in `keep` (a copy; the cache stays whole)."""
    models = [m for m in data["models"] if m in keep]
    pick = lambda d: {m: d[m] for m in models if m in d}  # noqa: E731
    return {**data, "models": models, "all_models": data["models"], "runs": pick(data["runs"]), "audited_at": pick(data["audited_at"]),
            "records": {rid: {"fact": pick(v["fact"]), "queries": {k: pick(q) for k, q in v["queries"].items()}}
                        for rid, v in data["records"].items()}}


def _mtime(path):
    try:
        return path.stat().st_mtime
    except OSError:
        return None


def _annotate(responses):
    """Give each dataset row of a run its query_key (resolved for runs from
    before keys) and status against the current record; checks get a status
    from their score."""
    aq = _audit_queries()
    records = _records()
    by_record = {}
    for r in responses:
        if r.get("query_type") == "in_context":
            r["query_key"] = _level_key(r.get("query_key"))
            r["level"] = r.get("level") or "bridge"
        if str(r.get("query_type", "")).startswith("check_") or r.get("query_type") == "in_context":
            r["status"] = _score_status(r.get("score"))
        elif r.get("record_id"):
            by_record.setdefault(r["record_id"], []).append(r)
    for rid, rows in by_record.items():
        _resolve_rows(aq, records.get(rid), rows)


def _score_status(score):
    return GREEN if score == 1 else RED if score == 0 else YELLOW


def _resolve_rows(aq, rec, rows):
    """Set query_key, stale and status on one record's dataset query rows
    (in place), against the current record `rec` (None: every row stale)."""
    current, items = {}, {}
    if rec is not None:
        for key, qtype, lang, item in aq.all_queries(rec, variants=True):
            answer, rule = aq.expected(rec, qtype, item)
            if answer is not None:
                current[key] = (qtype, lang, aq.audit_hash(item, answer, rule))
                items[key] = item
    lookup = {v: k for k, v in current.items()}
    for r in rows:
        h = _row_hash(aq, r)
        key = r.get("query_key") or lookup.get((r.get("query_type"), r.get("language"), h))
        fresh = key is not None and current.get(key, (None, None, None))[2] == h
        r["query_key"] = key
        r["stale"] = not fresh
        r["status"] = YELLOW if not fresh else _score_status(r.get("score"))
        # What the question's label shows (Propositional · and, Derived · 2 hops · binding).
        item = items.get(key) or {}
        for field in ("form", "hops", "derivation"):
            if item.get(field) is not None:
                r[field] = item[field]


# ---------------------------------------------------------------- one dot, explained
#
# audit_detail() backs the Datasets page's audit-dot modal: one model's
# newest-run rows for one record, and per query the knowledge parts its
# answer rests on, each with that model's check status. The parts follow
# validate.py and the audit (experiments/model_audit/audit.py):
#   the fact itself (direct, contextual, paraphrase, cross-lingual): edit.premises
#   a propositional query: the premises and its side fact (when it has a check)
#   a derived query: the original fact (its direct and paraphrase status;
#     not for insert or RBox), every bridge and revision fact
#     (validate.unstated_facts; ones stated in the prompt are listed as
#     "given" and not counted) and the relation property its derivation
#     relies on (validate.relation_property)
#   locality queries: none
# A check part is green or red by its score; yellow when not asked, unclear,
# or stale (the run asked a different prompt or answer than the record's
# check, or relation_checks.json, holds now).
#
# Verdict (diagnose()), for a red answer:
#   any red part        "missing"      Missing knowledge: <the red parts>
#   else a yellow part  "not_audited"  Some parts not audited: <those parts>
#   else all green      "not_combined" Knew every part but did not combine them
#   else (no parts)     "no_parts"     No parts listed: the model does not know this fact
# A green answer: "ok" (or "green_despite" when some part is red); a yellow
# answer: "answer_not_audited"; a query the audit never asks: "na".

SIDS_DIR = config.DATASETS_DIR / "SidsDataset"
COUNTED = (GREEN, RED, YELLOW)  # part statuses that count; "given" does not


def _sid():
    """(validate module, relations, relation_checks) from datasets/SidsDataset,
    reloaded when validate.py, RELATIONS.md or relation_checks.json changes."""
    paths = [SIDS_DIR / "validate.py", SIDS_DIR / "RELATIONS.md", SIDS_DIR / "relation_checks.json"]
    sig = tuple(_mtime(p) for p in paths)
    hit = _cache.get("sid")
    if hit and hit[0] == sig:
        return hit[1]
    spec = importlib.util.spec_from_file_location("sids_validate_audit", paths[0])
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    value = (module, module.load_relations()[0], module.load_relation_checks())
    _cache["sid"] = (sig, value)
    return value


_KEEP = ("record_id", "query_type", "language", "prompt", "query_key", "query_hash", "rule", "original_answer",
         "new_answer", "fact", "relation", "tag", "response", "label", "reason", "score", "level", "base_key",
         "overwritten_by_codex", "previous_judgment", "overwritten_at")


def _correction(row):
    row = row or {}
    changed = bool(row.get("overwritten_by_codex"))
    return {"overwritten_by_codex": changed,
            "previous_judgment": row.get("previous_judgment") if changed else None,
            "overwritten_at": row.get("overwritten_at") if changed else None}


def _run_detail_rows(folder):
    """(record_id -> [rows], (relation, tag) -> row) of one run, with the
    fields the modal shows, cached on responses.jsonl's mtime."""
    path = folder / "responses.jsonl"
    mtime = _mtime(path)
    if mtime is None:
        return {}, {}
    hit = _cache.get(("detail", str(path)))
    if hit and hit[0] == mtime:
        return hit[1]
    by_record, relations = {}, {}
    for line in path.read_text().splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        r = {k: r.get(k) for k in _KEEP}
        if r["query_type"] == "check_relation":
            relations[(r["relation"], r["tag"])] = r  # asked once per run; the last wins
        elif r["record_id"]:
            by_record.setdefault(r["record_id"], []).append(r)
    _cache[("detail", str(path))] = (mtime, (by_record, relations))
    return by_record, relations


def _check_part(kind, text, row, current):
    """One knowledge part with a check: its status from the run's row, yellow
    when not asked, unclear or asked differently than `current` (prompt, answer)."""
    part = {"kind": kind, "text": text, "prompt": current[0] if current else None,
            "expected": current[1] if current else None, "response": None, "label": None, "reason": None,
            "stale": False}
    if row is None:
        part["status"] = YELLOW
        return part
    stale = current is None or (row.get("prompt"), row.get("original_answer")) != tuple(current)
    part.update(**_correction(row), response=row.get("response"), label=row.get("label"), reason=row.get("reason"), stale=stale,
                status=YELLOW if stale else _score_status(row.get("score")))
    return part


def diagnose(status, parts, fact_like=True):
    """The verdict for one answer's status given its knowledge parts (rules above)."""
    counted = [p for p in parts if p["status"] in COUNTED]
    red = [p["text"] for p in counted if p["status"] == RED]
    yellow = [p["text"] for p in counted if p["status"] == YELLOW]
    if status == NOT_ASKED:
        return {"kind": "na", "text": "Not asked: the query has no pre-edit answer to check.", "parts": []}
    if status == YELLOW:
        return {"kind": "answer_not_audited",
                "text": "Answer not audited (or stale since the record changed, or the judge could not label it).",
                "parts": []}
    if status == GREEN:
        if red:
            return {"kind": "green_despite", "text": "Answered as expected, although these parts failed", "parts": red}
        return {"kind": "ok", "text": "Answered as expected.", "parts": []}
    if red:
        return {"kind": "missing", "text": "Missing knowledge", "parts": red}
    if yellow:
        return {"kind": "not_audited", "text": "Some parts not audited", "parts": yellow}
    if counted:
        return {"kind": "not_combined", "text": "Knew every part but did not combine them", "parts": []}
    if fact_like:
        return {"kind": "no_parts", "text": "No parts listed: the model does not know this fact", "parts": []}
    return {"kind": "no_parts",
            "text": "No parts to check: everything this answer uses is given in the prompt, so the model did not draw the inference",
            "parts": []}


def _level_key(key):
    """A hinted row's key with the old single "+context" suffix read as the
    bridge level ("<key>+bridge"), which is what it became."""
    key = key or ""
    return key[:-len("+context")] + "+bridge" if key.endswith("+context") else key


GAP_LABEL_OLD = {"composition_gap": "retrieval_gap"}  # summaries from before the four-level scheme


def _context_levels(rows, nows, status, parts, aq):
    """The hinted versions of one question: `rows` {level: the run's row},
    `nows` {level: the record's current hinted query}, `status` of the plain
    answer, `parts` its knowledge parts. {"levels": [{level, facts, rules,
    prompt, asked, response, label, reason, score, stale, status}], "reading"}
    with the gap reading (audit.py summarise_in_context: known, retrieval_gap,
    rule_gap, combination_gap, reasoning_gap, taught or unclear; None when the
    plain answer is not judged or no level was asked). None when the record has
    no hinted version of the question."""
    if not nows:
        return None
    out, scores = [], {}
    for level in ("bridge", "rule", "both"):
        now = nows.get(level)
        if now is None:
            continue
        row = rows.get(level)
        part = {"level": level, "facts": now["facts"], "rules": now.get("rules") or [], "prompt": now["prompt"],
                "asked": row is not None, "status": YELLOW}
        if row is not None:
            fresh = row.get("query_hash") == now["hash"]
            part.update(**_correction(row), response=row.get("response"), label=row.get("label"), reason=row.get("reason"),
                        score=row.get("score"), stale=not fresh,
                        status=_score_status(row.get("score")) if fresh else YELLOW)
            if fresh:
                scores[level] = row.get("score")
        out.append(part)
    reading = None
    if status == GREEN:
        reading = "known"
    elif status == RED and scores and all(not p["asked"] or p["status"] != YELLOW for p in out):
        if any(p["status"] == RED for p in parts if p.get("kind") != "fact"):
            reading = "taught"
        else:
            reading = aq.gap_reading(scores) if hasattr(aq, "gap_reading") else None
            reading = reading or "unclear"
    elif status in (RED, YELLOW) and scores:
        reading = "unclear"
    return {"levels": out, "reading": reading}


def record_detail(aq, sid, relations, relation_checks, rec, rows, relation_rows):
    """One model on one current record: every query with its row and status,
    and the knowledge parts and verdict behind it, plus the fact itself.
    `rows`: the model's rows for the record (queries and check_fact rows);
    `relation_rows`: (relation, tag) -> the model's check_relation row."""
    query_rows = [dict(r) for r in rows or [] if not str(r.get("query_type", "")).startswith("check_")
                  and r.get("query_type") != "in_context"]
    # The hint levels (REFINEMENTS.md section 8): the same question with the
    # facts it rests on given first, shown under the plain one.
    context_now = {}
    for a in aq.in_context_queries(rec, variants=True):
        context_now.setdefault(a["base_key"], {})[a["level"]] = a
    context_rows = {}
    for r in rows or []:
        if r.get("query_type") == "in_context":
            key = _level_key(r.get("query_key"))
            base, _, level = key.rpartition("+")
            if level in ("bridge", "rule", "both") and level in context_now.get(base, {}):
                context_rows.setdefault(base, {})[level] = r
    fact_rows = {r.get("fact"): r for r in rows or [] if r.get("query_type") == "check_fact"}
    _resolve_rows(aq, rec, query_rows)
    by_key = {}
    for r in query_rows:  # a fresh row beats a stale one; the last wins
        if r["query_key"] is not None and (r["query_key"] not in by_key or not r["stale"] or by_key[r["query_key"]]["stale"]):
            by_key[r["query_key"]] = r
    status = record_status(aq, rec, [{"key": r["query_key"], "hash": _row_hash(aq, r), "query_type": r.get("query_type"),
                                      "language": r.get("language"), "score": r.get("score")} for r in query_rows])
    checks = {c.get("fact"): (c.get("prompt"), c.get("answer")) for c in rec.get("checks") or []}

    def fact_part(kind, fact, stated=False):
        if stated:
            return {"kind": kind, "text": fact, "status": "given"}
        return _check_part(kind, fact, fact_rows.get(fact), checks.get(fact))

    premises = [fact_part("premise", p) for p in (rec.get("edit") or {}).get("premises") or []]
    insert, rbox = rec.get("edit_operation") == "insert", rec.get("box") == "rbox"
    fact_keys = aq.fact_keys(rec)
    e = rec.get("edit") or {}
    fact_text = e.get("original") or e.get("statement")
    queries = {}
    for key, qtype, lang, item in aq.all_queries(rec, variants=True):
        answer, rule = aq.expected(rec, qtype, item)
        if qtype in ("direct", "contextual", "paraphrase", "cross_lingual"):
            parts = list(premises)
        elif qtype == "propositional":
            side = item.get("side_fact")
            parts = list(premises) + ([fact_part("side_fact", side)] if side in checks else [])
        elif qtype == "derived":
            parts = []
            if not insert and not rbox and status["fact"] != NOT_ASKED:
                parts.append({"kind": "fact", "text": fact_text, "status": status["fact"],
                              "keys": [k for k in fact_keys if k in status["queries"]]})
            for b in item.get("bridge") or []:
                stated = bool(item.get("bridge_in_prompt")) or b in (item.get("premises") or [])
                parts.append(fact_part("bridge", b, stated=stated))
            for b in item.get("revision_facts") or []:
                parts.append(fact_part("revision", b, stated=sid.revision_in_prompt(item)))
            prop = sid.relation_property(rec, item, relations)
            if prop:
                entry = (relation_checks.get(prop[0]) or {}).get(prop[1])
                part = _check_part("relation", f"{prop[0]}: {prop[1]}", relation_rows.get(prop),
                                   entry and (entry.get("prompt"), entry.get("answer")))
                part.update(relation=prop[0], tag=prop[1])
                parts.append(part)
        else:
            parts = []
        st = status["queries"].get(key, NOT_ASKED)
        row = by_key.get(key)
        queries[key] = {
            "key": key, "query_type": qtype, "language": lang, "prompt": item.get("prompt"),
            "expected": answer, "rule": rule, "status": st,
            "response": row and row.get("response"), "label": row and row.get("label"),
            **_correction(row), "reason": row and row.get("reason"), "score": row and row.get("score"), "stale": bool(row and row["stale"]),
            "asked": row is not None, "parts": parts,
            "in_context": _context_levels(context_rows.get(key, {}), context_now.get(key), st, parts, aq),
            "verdict": diagnose(st, parts, fact_like=qtype != "derived"),
        }
    fact = {"text": fact_text, "status": status["fact"], "keys": fact_keys, "parts": premises,
            "verdict": diagnose(status["fact"], premises)}
    return {"fact": fact, "queries": queries}


class AuditRecordMissing(KeyError):
    """The requested record is absent from the dataset."""


def audit_detail(record_id, model):
    """audit_detail payload for one record and one model's newest run:
    {"record", "model", "run", "audited_at", "fact": {text, status, keys,
    parts, verdict}, "queries": {key: {prompt, expected, rule, status,
    response, label, reason, score, stale, asked, parts, verdict}}}.
    KeyError when the record does not exist."""
    with _lock:
        rec = _records().get(record_id)
        if rec is None:
            raise AuditRecordMissing(record_id)
        aq = _audit_queries()
        sid, relations, relation_checks = _sid()
        newest, rows, relation_rows = None, [], {}
        for run in reversed(_run_layers().get(model, [])):
            by_record, checks = _run_detail_rows(run[1])
            if record_id in by_record:
                newest, rows, relation_rows = run, by_record[record_id], checks
                break
    detail = record_detail(aq, sid, relations, relation_checks, rec, rows, relation_rows)
    return {"record": record_id, "model": model, "run": newest and newest[1].name,
            "audited_at": newest and datetime.fromtimestamp(newest[0], timezone.utc).isoformat(timespec="seconds"),
            **detail}
