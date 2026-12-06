"""Our result levels (Rewrite, Invariance, Reasoning, Preservation) for
every hyperparameter-tuning run, scored exactly as the main results score
them: the same answer rows (results_headlines._run_rows), the same per-part
and per-level estimates (headline_cards.Data), revision records only, and the
main results' default answer filter (answers that already gave the edit's
answer before editing are left out).

Tuning itself ranked runs on its own composites (scripts/rank_methods.py);
those still decide which runs passed its gates and which one it chose.
"""
import multiprocessing
import os

import config
import sigcache

LEVELS = ("rewrite", "invariance", "reasoning", "preservation")
PARTS = ("locality", "fluency")
_RECORDS = None  # set before the worker pool forks


def sig(runs):
    return (tuple(sorted(rel for rel, _, _ in runs)), sigcache.records_sig(),
            sigcache.code_sig("tuning_levels", "results_headlines", "sid_responses", "headline_cards",
                              config.EXPERIMENTS_DIR / "run_experiment" / "sid_evaluation.py"))


def levels(runs, run_sig):
    """{run path relative to the project: {level or part: percent or None}}.
    runs: (relative path, method code, model code). run_sig: what the runs'
    files are (the tuning sweep signature)."""
    return sigcache.cached("tuning_levels", "revision", lambda: (run_sig(), sig(runs)), lambda: _levels(runs))


def _levels(runs):
    global _RECORDS
    import sid_responses as SR
    _RECORDS = SR._records()
    workers = max(1, min(8, (os.cpu_count() or 2) - 1, len(runs)))
    if workers == 1:
        return dict(map(_one, runs))
    with multiprocessing.get_context("fork").Pool(workers) as pool:
        return dict(pool.map(_one, runs, chunksize=4))


def _one(run):
    rel, method, model = run
    return rel, score_run(method, model, config.PROJECT_ROOT / rel, _RECORDS)


def score_run(method, model, run_dir, records):
    import headline_cards as H
    import results_headlines as RH
    keep = H.BEFORE[H.DEFAULT_BEFORE][1]
    try:
        rows = [r for r in RH._run_rows(method, model, run_dir, records)
                if r["operation"] == "replace" and (r["prior"] == RH.NA or r["prior"] in keep)]
        flu = [f for f in RH._run_fluency_rows(method, model, run_dir, records) if f["operation"] == "replace"]
    except (OSError, ValueError, KeyError, TypeError):
        return None
    if not rows:
        return None
    D = H.Data(rows, flu)
    out = {}
    for k in LEVELS + PARTS:
        s = D.stat(k)
        out[k] = None if s is None else round(float(s.v), 2)
    out["records"] = len({r["record"] for r in rows})
    return out
