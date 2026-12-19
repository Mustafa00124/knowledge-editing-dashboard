"""Main results as tagged answers, and the headline questions answered from them.

Every judged answer of a main run, after its record's edit, becomes one row
tagged with the factors a reader might average over or split by: the run's
method and model, the record's edit operation, topic, edit kind, revision type
and derivability, the question's type, determinacy and language, and what the
unedited model answered (step 0 of the same run). Scores come from
sid_evaluation.scored_items, so they are the ones the run summaries pool.

A metric over a set of rows follows sid_evaluation.block: percent passed,
averaged within each record first and then over records, except the
objective's portability (known determinate reasoning questions), which the
summaries pool. The objective is the equal-weight mean of paraphrase,
portability, cross-lingual and propositional consistency
(docs/hparam_tuning_v3.md).

answers(source) serves the rows column-wise for the Table and Graph tabs; the
Headlines tab is headline_cards.py and headline_tuning.py, built on rows().
"""
import itertools
import json
import math
import statistics
import sys
import time
from collections import Counter, defaultdict

import config
import sigcache
import sid_responses as SR

sys.path.insert(0, str(config.EXPERIMENTS_DIR / "run_experiment"))
import sid_evaluation as SE  # noqa: E402

DEFAULT_SOURCE = "main_shared"
SEED_REPORT = config.PROJECT_ROOT / "docs" / "seed_sensitivity" / "analysis" / "report.json"

METHOD_LABEL = dict(SR.METHODS)
# Finetuning methods, then locate-and-edit; any other method after them.
METHOD_ORDER = ["ft", "lora", "loco", "alphaedit", "lti"] + [m for m in SR.METHOD_KEYS if m not in ("ft", "lora", "loco", "alphaedit", "lti")]
MODEL_LABEL = {"qwen3-4b": "Qwen3-4B", "smollm3-3b": "SmolLM3-3B", "llama-3.1-8b-instruct": "Llama-3.1-8B-Instruct"}
NA = "n/a"

# Factors in the order the Table offers them. Levels keep this order; values
# not listed (none expected) are appended.
FACTORS = [
    ("method", "Method", None),
    ("model", "Model", None),
    ("operation", "Edit operation", [("insert", "Expansion"), ("replace", "Revision"),
                                     ("delete", "Contraction")]),
    ("qtype", "Question type", [("direct", "Rewrite"), ("contextual", "Context robustness"),
                                ("paraphrase", "Paraphrase"), ("cross_lingual", "Cross-lingual"),
                                ("propositional", "Propositional"), ("derived", "Reasoning"),
                                ("related", "Related"), ("functional", "Answer retraction"),
                                ("unrelated_near", "Unrelated (near)"), ("unrelated_far", "Unrelated (far)")]),
    ("kind", "Edit kind", [("concept", "Concept fact (ABox)"), ("role", "Role fact (ABox)"),
                           ("tbox", "Class rule (TBox)"), ("rbox", "Relation rule (RBox)")]),
    ("topic", "Topic", [("people", "People"), ("geography", "Geography"), ("history", "History"),
                        ("literature", "Literature and arts"), ("finance", "Finance"),
                        ("technology", "Technology"), ("biology", "Biology"), ("chemistry", "Chemistry"),
                        ("physics", "Physics"), ("mathematics", "Mathematics")]),
    ("prior", "Before the edit", [("knew", "Knew the fact"), ("didnt", "Didn't know it"),
                                  ("already", "Already gave the edit's answer"), ("unclear", "Unclear"),
                                  (NA, "n/a (locality)")]),
    ("determinacy", "Determinacy", [("determinate", "Determinate"), ("indeterminate", "Indeterminate"),
                                    (NA, "n/a (not reasoning)")]),
    ("revision", "Revision type", [("base", "Belief base"), ("set", "Belief set")]),
    ("derivability", "Derivability", [("very_unlikely", "Stored"), ("very_likely", "Derived"), (NA, "n/a")]),
    ("q_derivability", "Stored or derived (question)", [("very_unlikely", "Stored"), ("very_likely", "Derived"),
                                                        (NA, "n/a")]),
    ("familiarity", "Familiarity of the edited fact", [("rare", "Rare (under 1k co-occurrences)"),
                                                       ("common", "Common (1k to 10k)"),
                                                       ("very_common", "Very common (10k or more)"),
                                                       (NA, "n/a (no corpus count)")]),
    ("format", "Question modality", [("open", "Open"), ("choice", "Multiple choice"), ("yes_no", "Yes/no"),
                                   ("true_false", "True/false"), (NA, "n/a")]),
    ("language", "Language", None),
]
FACTOR_KEYS = [k for k, _, _ in FACTORS]
# Kept on each row (the metrics use determinacy) but not offered as a Table axis.
HIDDEN_FACTORS = {"determinacy", "derivability", "language"}
# Sent with the rows but used as a filter, not a Table axis.
FILTER_FACTORS = {"prior"}

# Metrics: which rows count, and whether the summaries pool them. Results are
# read in levels (headline_cards.py): four first-level scores, each the mean of
# its second-level parts that have answers (PARTIAL), then the parts. The
# tuning objective and its portability follow, as tuning defined them.
METRICS = [
    ("lvl_rewrite", "Rewrite", "First level: the direct question."),
    ("lvl_invariance", "Invariance",
     "First level: mean of paraphrase, contextual, cross-lingual and answer retraction (where present)."),
    ("lvl_reasoning", "Reasoning",
     "First level: mean of propositional, concept, relational and premise revision (where present)."),
    ("lvl_preservation", "Preservation (locality)",
     "First level: locality. Fluency (answer diversity, grammar) is measured per record, not per answer, so the "
     "Table leaves it out; the Headlines include it."),
    ("rewrite", "Direct", "Rewrite: the direct question."),
    ("paraphrase", "Paraphrase", "Invariance: the direct question in other words."),
    ("context", "Contextual", "Invariance: the direct question behind a distracting sentence."),
    ("cross_lingual", "Cross-lingual", "Invariance: the direct question in other languages."),
    ("retraction", "Answer retraction",
     "Invariance: yes/no, does the old answer still hold (after a revision: no)."),
    ("consistency", "Propositional", "Reasoning: and / or / not combinations of the edit."),
    ("concept", "Concept", "Reasoning: determinate equivalence, inheritance, existential and universal questions."),
    ("relational", "Relational",
     "Reasoning: determinate inverse, symmetry, role chain, transitivity and subproperty questions."),
    ("premise", "Premise revision", "Reasoning: joint, conditional and forward questions (belief set records)."),
    ("locality", "Locality", "Preservation: unrelated questions pass if the answer stays as before the edit."),
    ("objective", "Tuning objective", "Equal-weight mean of paraphrase, portability, cross-lingual and propositional."),
    ("portability", "Portability (tuning)",
     "Determinate reasoning questions the unedited model answered with the original answer (pooled). None on "
     "expansion records: they add a fact the model never held."),
]
METRIC_KEYS = [k for k, _, _ in METRICS]
OBJECTIVE_PARTS = ("paraphrase", "portability", "cross_lingual", "consistency")
PARTS = {"objective": OBJECTIVE_PARTS, "lvl_rewrite": ("rewrite",),
         "lvl_invariance": ("paraphrase", "context", "cross_lingual", "retraction"),
         "lvl_reasoning": ("consistency", "concept", "relational", "premise"), "lvl_preservation": ("locality",)}
PARTIAL = {"lvl_rewrite", "lvl_invariance", "lvl_reasoning", "lvl_preservation"}
POOLED = {"portability"}
BIT = {k: 1 << i for i, k in enumerate(METRIC_KEYS)}
REASONED = ("related", "derived")
# Reasoning families of the derived questions (datasets/SidsDataset/TEMPLATES.md);
# propositional reasoning is its own question type.
FAMILY = {"equivalence": "concept", "inheritance": "concept", "existential": "concept", "universal": "concept",
          "inverse": "relational", "symmetry": "relational", "chain": "relational", "transitivity": "relational",
          "subproperty": "relational", "joint": "premise", "conditional": "premise", "forward": "premise"}


def _metric_bits(item):
    qt, bits = item["query_type"], 0
    simple = {"direct": "rewrite", "paraphrase": "paraphrase", "cross_lingual": "cross_lingual",
              "propositional": "consistency", "contextual": "context",
              "unrelated_near": "locality", "unrelated_far": "locality"}
    if qt in simple:
        bits |= BIT[simple[qt]]
    if qt == "functional":
        bits |= BIT["retraction"]
    if qt in REASONED and not item.get("indeterminate"):
        if item.get("known"):
            bits |= BIT["portability"]
        family = FAMILY.get(item.get("derivation"))
        if family in BIT:
            bits |= BIT[family]
    return bits


def _outcome(item):
    """How an answer ended: pass, or how it failed (as the answer window says)."""
    score, label = item["score"], item["label"]
    if item["query_type"] in SR.LOCALITY:
        return "kept" if score == 1 else "changed" if score == 0 else "unclear"
    if score is None:
        return "unclear"
    if score == 1:
        return "pass"
    return {"ORIGINAL": "original", "NONE": "none"}.get(label, "other")


def _kind(rec):
    if rec.get("box") == "abox":
        return rec.get("assertion") or "role"
    return rec.get("box") or NA


def _prior(before):
    if before is None:
        return 'unclear'
    if before.get("score") == 1:
        return "already"
    label = before.get("label")
    if label == "ORIGINAL":
        return "knew"
    if label in ("OTHER", "NONE"):
        return "didnt"
    return "unclear"


# How familiar the edited (original) fact is: the largest co-occurrence
# count in Dolma ("subject AND object") among its infini-gram evidence.
# RBox axioms are not corpus sentences and have no count.
FAMILIARITY = [(10000, "very_common"), (1000, "common"), (0, "rare")]


def _familiarity(rec):
    fact = (rec.get("edit") or {}).get("original")
    ev = (rec.get("evidence") or {}).get(fact) or {}
    counts = [s["count"] for s in ev.get("sources") or []
              if s.get("kind") == "infini-gram" and s.get("count") is not None and " AND " in (s.get("query") or "")]
    if not counts:
        return NA
    return next(label for floor, label in FAMILIARITY if max(counts) >= floor)


YES, NO = {"yes", "true"}, {"no", "false"}


def _polarity(rec, key):
    """"yes" or "no" when the question's expected answer is yes/true or
    no/false (to see whether a group of yes/no questions is balanced),
    else n/a."""
    name, _, index = key.partition("[")
    q = (rec.get("queries") or {}).get(name)
    if isinstance(q, list):
        try:
            q = q[int(index.rstrip("]"))]
        except (ValueError, IndexError):
            return NA
    answer = str((q or {}).get("new_answer")).strip().lower().rstrip(".")
    return "yes" if answer in YES else "no" if answer in NO else NA


def _run_rows(method, model, run_dir, records):
    steps = SR._load_steps(run_dir)
    base = steps.get(0)
    if not base:
        return []
    labels = SE.baseline_labels(base, records)
    before = {(i["record_id"], i["key"]): i for i in SE.scored_items(base, records)}
    leak_of = lambda rec, item: SR._leak(rec, (before.get((item["record_id"], item["key"])) or {}).get("response"),
                                         item.get("response"))
    last = {rid: held[-1] for rid, held in SR._record_steps(steps).items()}
    rows = []
    for step, payload in sorted(steps.items()):
        if step == 0:
            continue
        entries = [e for e in payload["records"] if last.get(e["record_id"]) == step and e["record_id"] in records]
        if not entries:
            continue
        for item in SE.scored_items({**payload, "records": entries}, records, labels):
            if item.get("variant"):
                continue  # a format variant (--sids_eval_formats): headlines read the questions as written
            rec = records[item["record_id"]]
            qt = item["query_type"]
            locality = qt in SR.LOCALITY
            rows.append({
                "method": method, "model": model, "record": item["record_id"], "query": item["key"],
                "operation": item["operation"], "qtype": qt, "kind": _kind(rec),
                "topic": rec.get("topic") or NA,
                "prior": NA if locality else _prior(before.get((item["record_id"], item["key"]))),
                "determinacy": ("indeterminate" if item.get("indeterminate") else "determinate") if qt in REASONED else NA,
                "revision": rec.get("revision") or NA, "derivability": rec.get("derivability") or NA,
                # The question's own: a reasoning question's conclusion, else the edited fact's.
                "q_derivability": (item.get("derivability") if qt in REASONED else rec.get("derivability")) or NA,
                "familiarity": NA if locality else _familiarity(rec),
                "language": item.get("language") or NA,
                "score": item["score"], "bits": _metric_bits(item), "outcome": _outcome(item),
                "derivation": item.get("derivation") or NA, "family": FAMILY.get(item.get("derivation"), NA),
                "hops": item.get("hops") or NA, "form": item.get("form") or NA,
                "polarity": _polarity(rec, item["key"]),
                "format": item.get("format") or NA,
                "leak": bool(leak_of(rec, item)) if locality and item["score"] == 0 else False,
            })
    return rows


def source_sig(source=DEFAULT_SOURCE):
    """What rows(source) is read from: each candidate run's summary and
    samples folder, every record, and the code that tags the answers."""
    runs = sorted(SR.SOURCES[source]["runs"]())
    return (tuple(sigcache.file_sig(p / "summary.json", p / "samples") for p in runs), sigcache.records_sig(),
            sigcache.code_sig("results_headlines", "sid_responses", config.EXPERIMENTS_DIR / "run_experiment" / "sid_evaluation.py"))


def fluency_rows(source=DEFAULT_SOURCE):
    """Per run and edited record, what fluency is computed from: the n-gram
    entropy of the record's English answers (sid_evaluation.ngram_entropy)
    and the judge's well-formed and judged counts, after its edit (e1, g1,
    n1) and from the unedited model at step 0 (e0, g0, n0), with the record's
    factors. Ratios over sums of these give answer diversity and grammar
    relative to the unedited model on the same records."""
    if source not in SR.SOURCES:
        raise KeyError(source)
    return sigcache.cached("fluency_rows", source, lambda: source_sig(source), lambda: _fluency_rows(source))


def _flu_counts(entry):
    answers = [a for key, a in (entry.get("queries") or {}).items()
               if a.get("query_type") in SE.ENGLISH and not SE.AQ.split_key(key)[1]]
    text = " ".join(a["response"] for a in answers if a.get("response"))
    labels = [(a.get("form") or {}).get("label") for a in answers]
    good, bad = labels.count("WELL_FORMED"), labels.count("MALFORMED")
    return SE.ngram_entropy(text), good, (good + bad) or None


def _fluency_rows(source):
    records = SR._records()
    out = []
    for method, by_model in SR.pick_runs(source).items():
        for model, info in by_model.items():
            out.extend(_run_fluency_rows(method, model, info["_dir"], records))
    return out


def _run_fluency_rows(method, model, run_dir, records):
    steps = SR._load_steps(run_dir)
    base = steps.get(0)
    if not base:
        return []
    before = {e["record_id"]: e for e in base.get("records") or []}
    by_step, out = {}, []
    for rid, held in SR._record_steps(steps).items():
        rec, step = records.get(rid), held[-1]
        if rec is None or rid not in before:
            continue
        if step not in by_step:
            by_step[step] = {e["record_id"]: e for e in steps[step].get("records") or []}
        after_entry, before_entry = by_step[step][rid], before[rid]
        current = {q['key']: q for q in SE.record_queries(rec) if not q['variant']}
        common = {key for key, q in current.items()
                  if SE.compatible_answer(q, after_entry['queries'].get(key))
                  and SE.compatible_answer(q, before_entry['queries'].get(key))}
        if not common:
            continue
        e1, g1, n1 = _flu_counts({**after_entry, 'queries': {k: after_entry['queries'][k] for k in common}})
        e0, g0, n0 = _flu_counts({**before_entry, 'queries': {k: before_entry['queries'][k] for k in common}})
        out.append({"method": method, "model": model, "record": rid, "operation": rec.get("edit_operation"),
                    "kind": _kind(rec), "topic": rec.get("topic") or NA, "revision": rec.get("revision") or NA,
                    "e1": e1, "e0": e0, "g1": g1, "n1": n1, "g0": g0, "n0": n0})
    return out


def rows(source=DEFAULT_SOURCE):
    if source not in SR.SOURCES:
        raise KeyError(source)
    return sigcache.cached("rows", source, lambda: source_sig(source), lambda: _rows(source))


def _rows(source):
    records = SR._records()
    out = []
    for method, by_model in SR.pick_runs(source).items():
        for model, info in by_model.items():
            out.extend(_run_rows(method, model, info["_dir"], records))
    return out


def compatibility(source=DEFAULT_SOURCE):
    """Excluded historical answers and unasked current queries, per run."""
    return sigcache.cached('answer_compatibility', source, lambda: source_sig(source),
                           lambda: _compatibility(source))


def _compatibility(source):
    records = SR._records()
    runs, totals = [], {'before': Counter(), 'after': Counter()}
    for method, models in SR.pick_runs(source).items():
        for model, info in models.items():
            steps = SR._load_steps(info['_dir'])
            last = SR._record_steps(steps)
            after = {'records': [e for step, p in steps.items() if step
                                 for e in p.get('records') or []
                                 if last.get(e['record_id'], [None])[-1] == step]}
            row = {'method': method, 'model': model, 'run': info['run']}
            for name, payload in (('before', steps.get(0)), ('after', after)):
                row[name] = SE.compatibility_coverage(payload, records)
                totals[name].update(row[name]['counts'])
            runs.append(row)
    return {'counts': {name: dict(c) for name, c in totals.items()}, 'runs': runs,
            'note': 'Scores exclude changed or unverifiable saved questions. Legacy format inference is counted separately; new questions without answers are not failures.'}


# ------------------------------------------------------------------ metrics

def metric_value(rs, metric):
    """Percent for one metric over rows, or None when no row counts."""
    if metric == "objective":
        parts = [metric_value(rs, p) for p in OBJECTIVE_PARTS]
        return None if any(p is None for p in parts) else sum(parts) / len(parts)
    bit = BIT[metric]
    use = [r for r in rs if r["bits"] & bit and r["score"] is not None]
    if not use:
        return None
    if metric in POOLED:
        return 100.0 * sum(r["score"] for r in use) / len(use)
    per = defaultdict(list)
    for r in use:
        per[r["record"]].append(r["score"])
    return 100.0 * sum(sum(v) / len(v) for v in per.values()) / len(per)


def _levels(key, rs):
    spec = next(levels for k, _, levels in FACTORS if k == key)
    seen = Counter(r[key] for r in rs)
    if key == "method":
        order = [m for m in METHOD_ORDER if m in seen]
        return [(m, METHOD_LABEL.get(m, m)) for m in order]
    if key == "model":
        return [(m, MODEL_LABEL.get(m, m)) for m in sorted(seen)]
    if key == "language":
        langs = sorted(v for v in seen if v != NA)
        return [(v, v) for v in langs] + ([(NA, "n/a")] if NA in seen else [])
    listed = [(v, label) for v, label in spec if v in seen]
    extra = [(v, v) for v in sorted(seen) if v not in dict(spec)]
    return listed + extra


def answers(source=DEFAULT_SOURCE):
    """The rows column-wise: each factor as level codes, plus scores and metric bits."""
    if source not in SR.SOURCES:
        raise KeyError(source)
    return sigcache.cached("answers", source, lambda: source_sig(source), lambda: _answers(source))


def answer_counts(rs):
    """Coverage of judged answer rows; a query is unique within its record,
    independent of how many methods or models answered it. UNCLEAR verdicts
    were judged too, even when they do not contribute a numerical score.
    """
    return {"records": len({r["record"] for r in rs}),
            "queries": len({(r["record"], r["query"]) for r in rs}),
            "judged_answers": len(rs),
            "runs": len({(r["method"], r["model"]) for r in rs})}


def _answers(source):
    rs = rows(source)
    factors, columns = [], {}
    for key, label, _ in FACTORS:
        if key in HIDDEN_FACTORS:
            continue
        levels = _levels(key, rs)
        code = {v: i for i, (v, _) in enumerate(levels)}
        factors.append({"key": key, "label": label, "axis": key not in FILTER_FACTORS,
                        "levels": [{"value": v, "label": l} for v, l in levels]})
        columns[key] = [code[r[key]] for r in rs]
    records = sorted({r["record"] for r in rs})
    rcode = {rid: i for i, rid in enumerate(records)}
    return {
        "source": source, "n": len(rs), "factors": factors, "compatibility": compatibility(source),
        "before_counts": {
            key: answer_counts([r for r in rs if keep is None or r["prior"] == NA or r["prior"] in keep])
            for key, keep in (("not_edit", {"knew", "didnt"}), ("knew", {"knew"}), ("all", None))},
        "metrics": [{"key": k, "label": l, "description": d, "bit": BIT.get(k), "pooled": k in POOLED,
                     "parts": list(PARTS[k]) if k in PARTS else None, "partial": k in PARTIAL}
                    for k, l, d in METRICS],
        "records": records,
        "columns": {**columns, "record": [rcode[r["record"]] for r in rs],
                    "score": [r["score"] for r in rs], "bits": [r["bits"] for r in rs]},
    }


# ------------------------------------------------------------------ headlines

def _label(key, value):
    if key == "method":
        return METHOD_LABEL.get(value, value)
    if key == "model":
        return MODEL_LABEL.get(value, value)
    spec = next(levels for k, _, levels in FACTORS if k == key) or []
    return dict(spec).get(value, value)


def _fmt(x, digits=1):
    return "n/a" if x is None else f"{x:.{digits}f}"


def _join(words):
    words = list(words)
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]


def _seed_noise():
    """{(method, model): objective range over seeds} from the seed study."""
    try:
        report = json.loads(SEED_REPORT.read_text())
    except (OSError, ValueError):
        return {}
    return {(g["method"], g["model"]): (g["metrics"].get("objective") or {}).get("range")
            for g in report.get("groups", [])}


def _pearson(xa, xb):
    n = len(xa)
    if n < 3:
        return None
    ma, mb = sum(xa) / n, sum(xb) / n
    sa = math.sqrt(sum((x - ma) ** 2 for x in xa))
    sb = math.sqrt(sum((x - mb) ** 2 for x in xb))
    if not sa or not sb:
        return None
    return sum((x - ma) * (y - mb) for x, y in zip(xa, xb)) / (sa * sb)


def _by(rs, *keys):
    groups = defaultdict(list)
    for r in rs:
        groups[tuple(r[k] for k in keys)].append(r)
    return groups


# Answers the objective is built from, every determinate reasoning question
# included (not just known ones) so prior knowledge can be a factor.
POOL_BITS = BIT["paraphrase"] | BIT["cross_lingual"] | BIT["consistency"]


def _pool(rs):
    return [r for r in rs if r["score"] is not None and
            (r["bits"] & POOL_BITS or (r["qtype"] in REASONED and r["determinacy"] == "determinate"))]


MIN_CELL = 30
SKIP_LEVELS = (NA, "unclear")  # no level to compare: left out of a factor's own analysis


def _interaction(pool, a, b):
    """Share of the variance in the (a, b) cell pass rates that adding the two
    factors' effects cannot explain (weighted two-way fit, no interaction term),
    over the total variance; plus the most surprising cell."""
    pool = [r for r in pool if r[a] not in SKIP_LEVELS and r[b] not in SKIP_LEVELS]
    cells = {k: g for k, g in _by(pool, a, b).items() if len(g) >= MIN_CELL}
    if len(cells) < 4:
        return None
    n = {k: len(g) for k, g in cells.items()}
    m = {k: sum(r["score"] for r in g) / len(g) for k, g in cells.items()}
    N = sum(n.values())
    mu = sum(n[k] * m[k] for k in cells) / N
    ea = defaultdict(float)
    eb = defaultdict(float)
    for _ in range(50):  # backfitting
        for lv in {k[0] for k in cells}:
            ks = [k for k in cells if k[0] == lv]
            ea[lv] = sum(n[k] * (m[k] - mu - eb[k[1]]) for k in ks) / sum(n[k] for k in ks)
        for lv in {k[1] for k in cells}:
            ks = [k for k in cells if k[1] == lv]
            eb[lv] = sum(n[k] * (m[k] - mu - ea[k[0]]) for k in ks) / sum(n[k] for k in ks)
    resid = {k: m[k] - (mu + ea[k[0]] + eb[k[1]]) for k in cells}
    scores = [r["score"] for g in cells.values() for r in g]
    total = sum((s - mu) ** 2 for s in scores)
    share = sum(n[k] * resid[k] ** 2 for k in cells) / total if total else 0.0
    top = max(cells, key=lambda k: abs(resid[k]) * math.sqrt(n[k]))
    return {"share": share, "cell": top, "resid": resid[top], "rate": m[top],
            "expected": m[top] - resid[top], "n": n[top]}


FAIL_WORDS = {"original": "Kept the original answer", "other": "Gave another wrong answer", "none": "Gave no answer"}
