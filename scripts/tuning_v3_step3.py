#!/usr/bin/env python3
"""Tuning v3 step 3: one setting at a time, finer values, on all 120 dev records (docs/hparam_tuning_v3.md).

Each method x model starts from its step-2 pick (scripts/rank_methods.py, today's gates) plus the step-2 fixed
settings, and sweeps its settings in the order of ORDER (where -> strength -> signal). Each call of this script
looks at every method x model and, when the sweep of its current setting has finished:

  1. reruns failed runs once and waits for them;
  2. picks the value: among values passing every gate (rankings' GATES) the best objective; among passing
     values within 3 points of the best, the one closest to the current value; if nothing passes, the current
     value stays and the pick is flagged;
  3. if the pick is the lowest or highest value tried, sweeps once more with two values past that edge;
  4. records the pick (step3/state.json, step3/picks.md) and launches the next setting from the new values.

Idempotent: a lock stops overlapping calls, and an existing sweep with the same label is adopted, not
relaunched. The dashboard backend runs it every 10 minutes (dashboard/backend/periodic.py,
periodic.local.json). Run from the project root:

    python3 scripts/tuning_v3_step3.py --init      # write the start state and launch every first sweep
    python3 scripts/tuning_v3_step3.py             # one pass
    python3 scripts/tuning_v3_step3.py --dry-run   # report only
"""
import argparse
import fcntl
import glob
import json
import math
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import rank_methods as RM  # noqa: E402

OUT = ROOT / "docs" / "hparam_tuning_v3" / "step3"
STATE = OUT / "state.json"
PICKS_MD = OUT / "picks.md"
LOCK = ROOT / "dashboard" / "logs" / "tuning_v3_step3.lock"
STEP2 = ROOT / "docs" / "hparam_tuning_v3" / "step2"
MODELS = ["qwen3-4b", "smollm3-3b"]
NLAYERS = 36
TIE = 0.03
TERMINAL = {"COMPLETED", "FAILED", "CANCELLED", "TIMEOUT", "OUT_OF_MEMORY", "NODE_FAIL"}
INVESTIGATION = {"ft": "finetuning", "lora": "finetuning", "loco": "portability", "lti": "portability",
                 "alphaedit": "locate_edit"}


def band(start, width):
    return list(range(start, start + width))


BANDS = [band(s, 18) for s in (0, 3, 6, 9, 12, 15, 18)]          # adapter bands, 18 layers
WINDOWS = [band(s, 5) for s in (2, 3, 4, 5, 6, 7, 8)]             # MEMIT-style windows, 5 layers
ADAPTER_LR = [2e-4, 3e-4, 4e-4, 5e-4, 6e-4, 7e-4, 8e-4, 1e-3]

# Per method: the settings swept, in order; a value list may depend on the model.
ORDER = {
    "loco": [("layers", BANDS), ("lr", ADAPTER_LR)],
    "lora": [("layers", BANDS), ("lr", ADAPTER_LR)],
    "ft": [("layers", {"qwen3-4b": [[12], [14], [15], [16], [17], [18], [20]],
                       "smollm3-3b": [[4], [5], [6], [7], [8], [9], [10], [12]]}),
           ("norm_constraint", [1e-3, 2e-3, 3e-3, 5e-3, 1e-2, 2e-2, 3e-2, 5e-2])],
    "alphaedit": [("layers", WINDOWS), ("v_lr", [0.5, 1.0, 1.5, 2.0, 2.5, 3.5, 5.0, 7.5]),
                  ("clamp_norm_factor", [2, 3, 4, 5, 6, 8, 10, 12])],
    "lti": [("layers", WINDOWS), ("clamp_norm_factor", [3, 4, 5, 6, 8, 10, 12]),
            ("nll_factor", [2, 3.5, 5, 7.5, 10, 15, 20, 30])],
}


def values_for(method, model, idx):
    setting, vals = ORDER[method][idx]
    return setting, (vals[model] if isinstance(vals, dict) else vals)


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def log(msg):
    print(f"[{now()}] {msg}", flush=True)


# ---------------------------------------------------------------- dashboard

def dash(*args):
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "dash.py"), *args], cwd=ROOT,
                       capture_output=True, text=True, timeout=600)
    if r.returncode:
        raise RuntimeError(f"dash.py {' '.join(args)}: {r.stderr.strip() or r.stdout.strip()}")
    return r.stdout


_sweeps = {}


def sweeps(inv):
    if inv not in _sweeps:
        _sweeps[inv] = json.loads(dash("--json", "get", f"/api/hparams/sweeps?investigation={inv}"))
    return _sweeps[inv]


def sweep_by_label(inv, label):
    hits = [s for s in sweeps(inv) if s.get("label") == label and not s.get("hidden")]
    return max(hits, key=lambda s: s["id"]) if hits else None


def sweep_by_id(inv, sid):
    return next((s for s in sweeps(inv) if s["id"] == sid), None)


def finished(s):
    states = s.get("states") or {}
    return s.get("active", 0) == 0 and sum(states.values()) == s.get("runs", 0) and all(k in TERMINAL for k in states)


def launch(spec, name, dry):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "specs" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(spec, indent=1) + "\n")
    inv = spec["investigation"]
    existing = sweep_by_label(inv, spec["label"])
    if existing:
        log(f"adopt existing sweep {existing['id']}: {spec['label']}")
        return existing["id"]
    if dry:
        log(f"would launch: {spec['label']} ({path.relative_to(ROOT)})")
        return None
    out = dash("sweep", str(path.relative_to(ROOT)))
    m = re.search(r"launched sweep (\S+):", out)
    if not m:
        raise RuntimeError(f"could not launch {name}: {out}")
    _sweeps.pop(inv, None)
    log(f"launched {m.group(1)}: {spec['label']}")
    return m.group(1)


# ---------------------------------------------------------------- state

def step2_start():
    """{method: {model: settings}}: each step-2 pick's overrides on top of that spec's fixed settings."""
    runs, _ = RM.load_runs(f"{ROOT}/results/investigations", "Tuning v3 step 2")
    table = RM.rank(runs, MODELS)
    values = {}
    for method in ORDER:
        values[method] = {}
        for model in MODELS:
            spec = json.loads((STEP2 / f"{method}__{model}.json").read_text())
            run, flagged = table[method]["picks"][model]
            if run is None or flagged:
                raise RuntimeError(f"no passing step-2 run for {method} {model}")
            values[method][model] = {**spec["fixed"][method][model], **run["overrides"]}
    return values


def spec_for(state, method, model, idx, vals, ext):
    setting = ORDER[method][idx][0]
    cur = dict(state["values"][method][model])
    cur.pop(setting, None)
    label = f"Tuning v3 step 3: {RM.LABEL[method]}, {model}, {setting}" + (f" (extension {ext})" if ext else "") \
        + ", all 120 dev records"
    return {
        "investigation": INVESTIGATION[method], "design": "grid", "methods": {method: {setting: vals}},
        "fixed": {method: {model: cur}}, "models": [model], "data_paths": ["datasets/SidsDataset/dev"],
        "split": "dev", "ds_size": "full", "edit_mode": "single", "seed": 0, "step": 3, "label": label,
        "note": f"one setting at a time ({setting}: {len(vals)} values) from the current best; everything else held "
                "(docs/hparam_tuning_v3.md, step 3)",
    }


def start_setting(state, method, model, idx, dry, ext=0, vals=None):
    setting, default = values_for(method, model, idx)
    vals = vals or default
    spec = spec_for(state, method, model, idx, vals, ext)
    name = f"{method}__{model}__{idx + 1}_{setting}" + (f"_ext{ext}" if ext else "") + ".json"
    sid = launch(spec, name, dry)
    p = state["progress"][method][model]
    if ext == 0:
        p.update(idx=idx, setting=setting, sweeps=[], ext=0, retried=False)
    p["ext"] = ext
    if sid:
        p["sweeps"].append(sid)


def load():
    return json.loads(STATE.read_text())


def save(state):
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=1) + "\n")
    tmp.replace(STATE)
    write_picks_md(state)


def fmt(v):
    if isinstance(v, list):
        return f"L{v[0]}-{v[-1]}" if len(v) > 1 else f"L{v[0]}"
    return f"{v:g}" if isinstance(v, (int, float)) else str(v)


def write_picks_md(state):
    lines = ["# Tuning v3 step 3: picks", "",
             "One setting at a time from the step-2 picks, all 120 dev records. Rule: gates (rewrite >= 0.9, answer "
             "diversity >= 0.75, grammar >= 0.9, locality >= 0.7), then the objective (mean of paraphrase, "
             "portability, cross-lingual, propositional); within 3 points, the value closest to the current one.", "",
             "| When | Method | Model | Setting | Was | Now | Objective | Passing / tried | Note |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in state["picks"]:
        obj = "-" if r["obj"] is None else f"{100 * r['obj']:.1f}"
        lines.append(f"| {r['when']} | {RM.LABEL[r['method']]} | {r['model']} | {r['setting']} | {fmt(r['was'])} | "
                     f"{fmt(r['now'])} | {obj} | {r['npass']}/{r['ntried']} | {r['note']} |")
    lines += ["", "## Current values", ""]
    for method, by in state["values"].items():
        for model, v in by.items():
            done = " (done)" if state["progress"][method][model].get("done") else ""
            lines.append(f"- **{RM.LABEL[method]}, {model}**{done}: " + ", ".join(f"{k} {fmt(x)}" for k, x in v.items()))
    PICKS_MD.write_text("\n".join(lines) + "\n")


# ---------------------------------------------------------------- scoring

def cells(inv, sweep_ids, setting):
    out = {}
    for sid in sweep_ids:
        for d in glob.glob(f"{ROOT}/results/investigations/{inv}/sweeps/{sid}/runs/*"):
            try:
                summary = json.loads(Path(d, "summary.json").read_text())
                base = RM.first_row(f"{d}/checkpoints.jsonl")
            except (OSError, ValueError):
                continue
            ov = summary.get("hparam_overrides") or {}
            if setting not in ov:
                continue
            s = RM.run_scores(summary, base)
            if any(s[k] is None for k in ("rw", "div", "gram", "spec")) or RM.objective(s) is None:
                continue
            out[json.dumps(ov[setting])] = s
    return out


def distance(a, b):
    if isinstance(a, list):
        return abs(a[0] - b[0])
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and a > 0 and b > 0:
        return abs(math.log(a / b))
    return 0 if a == b else 1


def order_key(v):
    return v[0] if isinstance(v, list) else v


def pick(C, cur):
    scored = [dict(value=json.loads(k), obj=RM.objective(s), s=s,
                   fails=[g for g, t in RM.GATES.items() if s[g] < t]) for k, s in C.items()]
    ok = [c for c in scored if not c["fails"]]
    if not ok:
        return None, dict(scored=scored, npass=0)
    best = max(c["obj"] for c in ok)
    near = [c for c in ok if c["obj"] >= best - TIE]
    chosen = min(near, key=lambda c: (distance(c["value"], cur), -c["obj"]))
    return chosen["value"], dict(scored=scored, npass=len(ok), chosen=chosen, best=best)


def extension(chosen, tried):
    """Two values past the edge the pick sits on, continuing the last step; [] when not at an edge or no room."""
    tried = sorted(tried, key=order_key)
    if len(tried) < 3 or chosen not in (tried[0], tried[-1]):
        return []
    hi = chosen == tried[-1]
    a, b = (tried[-2], tried[-1]) if hi else (tried[1], tried[0])
    if isinstance(chosen, list):
        width, step = len(chosen), b[0] - a[0]
        starts = [b[0] + step, b[0] + 2 * step]
        return [band(s, width) for s in starts if 0 <= s and s + width <= NLAYERS]
    if isinstance(chosen, int) and isinstance(a, int):
        step = b - a
        return [v for v in (b + step, b + 2 * step) if 0 < v < NLAYERS]
    ratio = b / a
    return [float(f"{b * ratio:.3g}"), float(f"{b * ratio * ratio:.3g}")]


def step(state, method, model, dry):
    p = state["progress"][method][model]
    if p.get("done"):
        return False
    inv = INVESTIGATION[method]
    ss = [sweep_by_id(inv, sid) for sid in p["sweeps"]]
    if not ss or any(s is None or not finished(s) for s in ss):
        return False
    failed = sum((s.get("states") or {}).get("FAILED", 0) for s in ss)
    if failed and not p.get("retried"):
        if not dry:
            for s in ss:
                if (s.get("states") or {}).get("FAILED"):
                    dash("--json", "post", f"/api/hparams/sweeps/{inv}/{s['id']}/rerun-failed")
            p["retried"] = True
            _sweeps.pop(inv, None)
            log(f"rerun failed runs: {method} {model} {p['setting']} ({failed})")
        return True
    setting = p["setting"]
    cur = state["values"][method][model][setting]
    C = cells(inv, set(p["sweeps"]), setting)
    chosen, info = pick(C, cur)
    tried = [json.loads(k) for k in C]
    note = []
    if failed:
        note.append(f"{failed} runs failed twice")
    if chosen is not None and p["ext"] < 1:
        ext_vals = [v for v in extension(chosen, tried) if v not in tried]
        if ext_vals:
            log(f"{method} {model} {setting}: pick {fmt(chosen)} at the edge, extending with {[fmt(v) for v in ext_vals]}")
            if not dry:
                start_setting(state, method, model, p["idx"], dry, ext=1, vals=ext_vals)
            return True
    if chosen is None:
        note.append("nothing passed the gates: kept the current value")
        chosen = cur
    elif len(tried) >= 3 and chosen in (min(tried, key=order_key), max(tried, key=order_key)):
        note.append("still at the edge after the extension" if p["ext"] else "at the end of the usable range")
    ch = info.get("chosen")
    rec = dict(when=now(), method=method, model=model, setting=setting, round=p["idx"] + 1, was=cur, now=chosen,
               obj=ch["obj"] if ch else None, npass=info["npass"], ntried=len(C), best_obj=info.get("best"),
               sweeps=list(p["sweeps"]), note="; ".join(note),
               all={json.dumps(c["value"]): dict(obj=round(c["obj"], 4), fails=c["fails"]) for c in info["scored"]})
    log(f"pick {method} {model} {setting}: {fmt(cur)} -> {fmt(chosen)} ({info['npass']}/{len(C)} pass) {rec['note']}")
    if dry:
        return False
    state["values"][method][model][setting] = chosen
    state["picks"].append(rec)
    nxt = p["idx"] + 1
    if nxt >= len(ORDER[method]):
        p["done"] = True
        log(f"done: {RM.LABEL[method]} {model}")
    else:
        start_setting(state, method, model, nxt, dry)
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--init", action="store_true", help="write the start state and launch every first sweep")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    with open(LOCK, "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            log("another pass is running")
            return
        if args.init:
            if STATE.exists():
                sys.exit(f"{STATE.relative_to(ROOT)} exists: step 3 was already started")
            state = {"started": now(), "values": step2_start(), "picks": [],
                     "progress": {m: {mo: {} for mo in MODELS} for m in ORDER}}
            for method in ORDER:
                for model in MODELS:
                    start_setting(state, method, model, 0, args.dry_run)
            if not args.dry_run:
                OUT.mkdir(parents=True, exist_ok=True)
                save(state)
            else:
                print(json.dumps(state["values"], indent=1))
            return
        if not STATE.exists():
            log("no state yet: run with --init")
            return
        state = load()
        changed = False
        for method in ORDER:
            for model in MODELS:
                try:
                    changed |= step(state, method, model, args.dry_run)
                except Exception as exc:  # one pair failing must not stop the others
                    log(f"ERROR {method} {model}: {type(exc).__name__}: {exc}")
        if all(state["progress"][m][mo].get("done") for m in ORDER for mo in MODELS):
            if not state.get("all_done"):
                state["all_done"] = now()
                changed = True
                log("step 3 finished for every method and model")
        if changed and not args.dry_run:
            save(state)


if __name__ == "__main__":
    main()
