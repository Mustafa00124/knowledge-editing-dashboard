#!/usr/bin/env python3
"""Rank editing methods from a tuning step's sweeps and say how sure the ranking is (tuning v3, step 1).

Per run, the scores the tuning rules use (docs/hparam_tuning_v3.md):
  gates     rewrite >= 0.9, answer diversity (fluency / unedited fluency) >= 0.75,
            grammar (well-formed / unedited well-formed) >= 0.9, locality >= 0.7
  objective equal-weight mean of paraphrase, portability (derived questions), cross-lingual and
            propositional consistency
A method's score per model is its best run that passes every gate (if none passes: its run passing the
most gates, best objective among those, flagged). Its overall score is the mean over the models.

Bootstrap: resample the records (with replacement, the same draw for every run of a model), recompute each
run's rewrite, locality and objective from the per-record results, re-pick each method's best run, rank
again; repeat 1,000 times. P(top k) is how often a method lands in the top k. Fluency and grammar are run
level and stay fixed.

    python scripts/rank_methods.py                         # sweeps labelled "Tuning v3 step 1"
    python scripts/rank_methods.py --label "Tuning v3 step 2" --top 5 --out docs/hparam_tuning_v3/step2_ranking.md
"""
import argparse
import glob
import json
import os
import random
import statistics as st
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
GATES = {"rw": 0.9, "div": 0.75, "gram": 0.9, "spec": 0.7}
OBJECTIVE = ("para", "gen", "xl", "prop")
GROUP = {"direct": "rw", "paraphrase": "para", "cross_lingual": "xl", "propositional": "prop", "derived": "gen",
         "unrelated_near": "spec", "unrelated_far": "spec"}
LABEL = {"ft": "FT-M", "lora": "LoRA", "loco": "LoCo", "fine": "FiNE", "rome": "ROME", "sadr": "SADR",
         "alphaedit": "AlphaEdit", "fidal": "FiDAL", "ifmet": "IFMET", "lti": "LTI"}


def first_row(path):
    with open(path) as f:
        return json.loads(f.readline())


def run_scores(summary, base):
    """Run-level scores (0-1) from summary.json and the unedited row of checkpoints.jsonl."""
    pct = lambda v: None if v is None else v / 100
    sid = summary["evaluations"]["sid"]["metrics"]
    sc = lambda k: pct((sid.get(k) or {}).get("score"))
    fl, bf = summary.get("fluency"), (base or {}).get("fluency")
    wf = (sid.get("well_formed") or {}).get("score")
    bwf = ((((base or {}).get("evaluations") or {}).get("sid") or {}).get("metrics") or {}).get("well_formed", {}).get("score")
    det = (sid.get("generalization") or {}).get("determinate") or {}
    gen = pct((det.get("known") or {}).get("score")) if "known" in det else pct(summary.get("portability"))
    return dict(rw=sc("rewrite"), para=sc("paraphrase"), gen=gen, xl=sc("cross_lingual"), prop=sc("logical_consistency"),
                spec=pct(summary.get("locality")), div=min(fl / bf, 1) if fl is not None and bf else None,
                gram=min(wf / bwf, 1) if wf is not None and bwf else None)


def per_record(run_dir):
    """{record_id: {group: mean score}} after editing, from every sample file but the unedited one
    (each file holds the records evaluated at that checkpoint)."""
    files = sorted(p for p in glob.glob(f"{run_dir}/samples/sid_step_*.json") if not p.endswith("000000.json"))
    out = {}
    for path in files:
        for rec in json.load(open(path))["records"]:
            acc = defaultdict(list)
            for key, q in rec["queries"].items():
                g = GROUP.get(key.split("[")[0])
                if g and q.get("score") is not None:
                    acc[g].append(q["score"])
            out[rec["record_id"]] = {g: st.mean(v) for g, v in acc.items()}
    return out


def objective(s):
    vals = [s.get(k) for k in OBJECTIVE]
    return None if any(v is None for v in vals) else sum(vals) / len(vals)


def gates_passed(s):
    return sum(1 for k, t in GATES.items() if s.get(k) is not None and s[k] >= t)


def best(runs):
    """(run, flagged) for one method and model: best objective among runs passing every gate."""
    ok = [r for r in runs if gates_passed(r["s"]) == len(GATES) and objective(r["s"]) is not None]
    if ok:
        return max(ok, key=lambda r: objective(r["s"])), False
    scored = [r for r in runs if objective(r["s"]) is not None]
    if not scored:
        return None, True
    return max(scored, key=lambda r: (gates_passed(r["s"]), objective(r["s"]))), True


def load_runs(root, label):
    sweeps = []
    for sj in glob.glob(f"{root}/*/sweeps/*/sweep.json"):
        info = json.load(open(sj))
        lab = info.get("label") or (info.get("request") or {}).get("label") or ""
        if lab.startswith(label):
            sweeps.append(os.path.dirname(sj))
    dirs = [d for sw in sweeps for d in glob.glob(f"{sw}/runs/*") if os.path.exists(f"{d}/summary.json")]

    def one(d):
        try:
            summary = json.load(open(f"{d}/summary.json"))
            base = first_row(f"{d}/checkpoints.jsonl")
            return dict(dir=d, run=os.path.basename(d), method=summary["method"], model=summary["model"],
                        overrides=summary.get("hparam_overrides") or {}, s=run_scores(summary, base),
                        recs=per_record(d))
        except Exception as e:
            print(f"skip {d}: {e}")
            return None
    with ThreadPoolExecutor(16) as ex:
        return [r for r in ex.map(one, dirs) if r], len(sweeps)


def rank(runs, models):
    by = defaultdict(list)
    for r in runs:
        by[(r["method"], r["model"])].append(r)
    table = {}
    for method in sorted({m for m, _ in by}):
        picks = {model: best(by.get((method, model), [])) for model in models}
        objs = [objective(p[0]["s"]) for p in picks.values() if p[0] is not None]
        table[method] = dict(picks=picks, score=sum(objs) / len(objs) if len(objs) == len(models) else None,
                             flagged=any(p[1] for p in picks.values()))
    return table


def resampled(run, draw):
    s = dict(run["s"])
    for g in ("rw", "spec") + OBJECTIVE:
        vals = [run["recs"][rid][g] for rid in draw if rid in run["recs"] and g in run["recs"][rid]]
        if vals:
            s[g] = sum(vals) / len(vals)
    return {**run, "s": s}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", default=f"{ROOT}/results/investigations")
    p.add_argument("--label", default="Tuning v3 step 1", help="use sweeps whose label starts with this")
    p.add_argument("--models", default="qwen3-4b,smollm3-3b")
    p.add_argument("--top", type=int, default=5)
    p.add_argument("--bootstrap", type=int, default=1000)
    p.add_argument("--out", default=f"{ROOT}/docs/hparam_tuning_v3/step1_ranking.md")
    args = p.parse_args()
    models = args.models.split(",")
    runs, n_sweeps = load_runs(args.root, args.label)
    runs = [r for r in runs if r["model"] in models]
    print(f"{len(runs)} runs from {n_sweeps} sweeps labelled {args.label!r}")
    if not runs:
        return
    table = rank(runs, models)
    order = sorted(table, key=lambda m: -(table[m]["score"] if table[m]["score"] is not None else -1))

    rng = random.Random(0)
    records = {model: sorted({rid for r in runs if r["model"] == model for rid in r["recs"]}) for model in models}
    hits = defaultdict(int)
    for _ in range(args.bootstrap):
        draws = {model: [rng.choice(ids) for _ in ids] for model, ids in records.items()}
        t = rank([resampled(r, draws[r["model"]]) for r in runs], models)
        top = sorted((m for m in t if t[m]["score"] is not None), key=lambda m: -t[m]["score"])[:args.top]
        for m in top:
            hits[m] += 1

    lines = [f"# Method ranking: {args.label}", "",
             f"{len(runs)} runs; records per model: " + ", ".join(f"{m} {len(v)}" for m, v in records.items()) + ".",
             f"Gates: rewrite >= {GATES['rw']}, answer diversity >= {GATES['div']}, grammar >= {GATES['gram']}, "
             f"locality >= {GATES['spec']}. Objective: mean of paraphrase, portability, cross-lingual, propositional.",
             f"P(top {args.top}): share of {args.bootstrap} record bootstraps in which the method ranks in the top {args.top}.", "",
             "| Rank | Method | Score | " + " | ".join(f"{m}: best run (objective)" for m in models) + f" | P(top {args.top}) | Flag |",
             "|---|---|---|" + "---|" * len(models) + "---|---|"]
    for i, m in enumerate(order, 1):
        t = table[m]
        cells = []
        for model in models:
            run, flag = t["picks"][model]
            cells.append("none" if run is None else f"{json.dumps(run['overrides'])} ({objective(run['s']):.3f})"
                         + (" *gated out*" if flag else ""))
        score = "n/a" if t["score"] is None else f"{t['score']:.3f}"
        lines.append(f"| {i} | {LABEL.get(m, m)} | {score} | " + " | ".join(cells)
                     + f" | {hits[m] / args.bootstrap:.2f} | {'no run passes every gate' if t['flagged'] else ''} |")
    text = "\n".join(lines) + "\n"
    print(text)
    if args.out:
        os.makedirs(os.path.dirname(args.out), exist_ok=True)
        open(args.out, "w").write(text)
        print(f"written {os.path.relpath(args.out, ROOT)}")


if __name__ == "__main__":
    main()
