#!/usr/bin/env python3
"""Tuning v3, step 4 selection: pick each setting's final value from the step-3 curves, preferring values that
are good on many metrics and shared across models and methods (docs/hparam_tuning_v3.md, Step 4).

Step 3 swept each setting one at a time (7-8 values, all 120 dev records, every other setting at its current
value), so every candidate value has all eight metrics measured on the same records.

1. Gates: rewrite >= 0.9, answer diversity >= 0.75, grammar >= 0.9, locality >= 0.7.
2. Good on many things: on each of the four things an edit should achieve (paraphrase, portability,
   cross-lingual, propositional) a value is near-best if it is within TOL (2 points, the seed-to-seed noise
   measured earlier) of the best passing value on that metric. A value's score is the number of these on which
   it is near-best; ties go to the higher mean of the four, then to locality. No single metric decides.
   Rewrite, locality, diversity and grammar stay gates (minimum standards), not things to maximise: they are
   easiest to max out with an edit that barely changes the model, so counting them favoured timid edits
   (first version of this script, 2026-11-30).
3. Sharing: settings shared by a group (the same setting on the same grid across models and methods) take one
   value if it is acceptable to every member: it passes the gates, is near-best on at most SLACK fewer metrics
   than the member's own best value, and loses at most BUDGET objective points (mean of paraphrase,
   portability, cross-lingual, propositional) against it. Failing that, a value shared across the models of
   one method; failing that, each pair's own best.

    python scripts/select_final_hparams.py            # writes docs/hparam_tuning_v3/step4_selection.md
"""
import json
import os
import sys
from collections import defaultdict
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rank_methods as R  # noqa: E402

ROOT = R.ROOT
TOL = 0.02        # near-best tolerance per metric (seed noise ~2 points)
SLACK = 1         # a shared value may be near-best on at most this many fewer metrics
BUDGET = 0.02     # ... and lose at most this much objective
# Sharing is off by default (2026-11-30, user): every method and model gets its own best value, so no reviewer
# can say a method was held back for the sake of a shared setting. --share turns the group rule back on.
SHARE = "--share" in sys.argv
GATES = {"rw": 0.9, "div": 0.75, "gram": 0.9, "spec": 0.7}
METRICS = ("para", "gen", "xl", "prop")   # counted for near-best; rewrite, locality, diversity, grammar are gates
NAMES = {"rw": "rewrite", "para": "paraphrase", "gen": "portability", "xl": "cross-lingual",
         "prop": "propositional", "spec": "locality", "div": "diversity", "gram": "grammar"}
# Settings that can share a value: same meaning and the same grid in every member.
GROUPS = {
    "lr": [("lora", m) for m in ("qwen3-4b", "smollm3-3b")] + [("loco", m) for m in ("qwen3-4b", "smollm3-3b")],
    "layers/adapter band": [("lora", m) for m in ("qwen3-4b", "smollm3-3b")] + [("loco", m) for m in ("qwen3-4b", "smollm3-3b")],
    "layers/window": [("alphaedit", m) for m in ("qwen3-4b", "smollm3-3b")] + [("lti", m) for m in ("qwen3-4b", "smollm3-3b")],
    "clamp_norm_factor": [("alphaedit", m) for m in ("qwen3-4b", "smollm3-3b")] + [("lti", m) for m in ("qwen3-4b", "smollm3-3b")],
    "layers/FT-M layer": [("ft", m) for m in ("qwen3-4b", "smollm3-3b")],
    "norm_constraint": [("ft", m) for m in ("qwen3-4b", "smollm3-3b")],
    "v_lr": [("alphaedit", m) for m in ("qwen3-4b", "smollm3-3b")],
    "nll_factor": [("lti", m) for m in ("qwen3-4b", "smollm3-3b")],
}


def key(v):
    return json.dumps(v)


def show(v):
    if isinstance(v, list):
        return f"L{v[0]}-{v[-1]}" if len(v) > 1 else f"L{v[0]}"
    return str(v)


def passes(s):
    return all(s.get(k) is not None and s[k] >= t for k, t in GATES.items())


def curves():
    """{(setting, method, model): {value key: scores}} from the step-3 sweeps."""
    R.GATES.update(GATES)
    runs, _ = R.load_runs(f"{ROOT}/results/investigations", "Tuning v3 step 3")
    out = defaultdict(dict)
    for r in runs:
        info = json.load(open(r["dir"].split("/runs/")[0] + "/sweep.json"))
        setting = (info.get("label") or info["request"]["label"]).split(", ")[2]
        v = r["overrides"].get(setting)
        if v is not None:
            out[(setting, r["method"], r["model"])][key(v)] = r["s"]
    return out


def scored(curve):
    """{value: (near-best count, mean of metrics, objective, near-best metric names)} for passing values."""
    ok = {v: s for v, s in curve.items() if passes(s)}
    if not ok:
        return {}
    best = {k: max(s[k] for s in ok.values()) for k in METRICS}
    out = {}
    for v, s in ok.items():
        near = [k for k in METRICS if s[k] >= best[k] - TOL]
        out[v] = (len(near), sum(s[k] for k in METRICS) / len(METRICS) + 1e-3 * s["spec"], R.objective(s), near)
    return out


def own_best(sc):
    return max(sc, key=lambda v: (sc[v][0], sc[v][1])) if sc else None


def acceptable(sc, v):
    b = own_best(sc)
    return v in sc and sc[v][0] >= sc[b][0] - SLACK and sc[v][2] >= sc[b][2] - BUDGET


def choose(members, scs):
    """Largest set of members sharing one value (all, then smaller), best by min near-best count then mean.
    Without SHARE: one member at a time, its own best."""
    if not SHARE:
        m = members[0]
        return (scs[m][own_best(scs[m])][0], 0, own_best(scs[m]), (m,))
    for size in range(len(members), 0, -1):
        options = []
        for subset in combinations(members, size):
            common = set.intersection(*[set(scs[m]) for m in subset]) if subset else set()
            for v in common:
                if all(acceptable(scs[m], v) for m in subset):
                    options.append((min(scs[m][v][0] for m in subset),
                                    sum(scs[m][v][1] for m in subset) / size, v, subset))
        if options:
            return max(options)
    return None


def main():
    cv = curves()
    lines = ["# Tuning v3 step 4: final values", "",
             f"Rule (scripts/select_final_hparams.py): gates, then near-best (within {TOL * 100:.0f} points of the best "
             f"passing value) on as many of paraphrase, portability, cross-lingual and propositional as possible (rewrite, locality, diversity, grammar are gates); "
             + ("own best per method and model (no sharing)." if not SHARE else
                f"one value shared across models and methods when every member loses at most {SLACK} near-best "
                f"metric and {BUDGET * 100:.0f} objective points."), ""]
    final = defaultdict(dict)
    for group, members in GROUPS.items():
        setting = group.split("/")[0]
        scs = {m: scored(cv.get((setting, *m), {})) for m in members}
        members = [m for m in members if scs[m]]
        lines += [f"## {group}", "", "| Method, model | Own best | Near-best (of 4) | Objective | Final | Near-best | Objective | Cost |",
                  "|---|---|---|---|---|---|---|---|"]
        remaining = list(members)
        while remaining:
            pick = choose(remaining, scs)
            if pick is None:
                break
            _, _, v, subset = pick
            for m in subset:
                b = own_best(scs[m])
                final[m][setting] = v
                cost = f"-{scs[m][b][0] - scs[m][v][0]} metrics, {100 * (scs[m][v][2] - scs[m][b][2]):+.1f} obj" if v != b else "none"
                lines.append(f"| {R.LABEL[m[0]]}, {m[1]} | {show(json.loads(b))} | {scs[m][b][0]} | {100 * scs[m][b][2]:.1f} | "
                             f"**{show(json.loads(v))}**" + (f" (shared by {len(subset)})" if len(subset) > 1 else "") +
                             f" | {scs[m][v][0]} | {100 * scs[m][v][2]:.1f} | {cost} |")
            remaining = [m for m in remaining if m not in subset]
        for m in [m for m in GROUPS[group] if not scs.get(m)]:
            lines.append(f"| {R.LABEL[m[0]]}, {m[1]} | no passing value | | | kept current | | | |")
        lines.append("")
    lines += ["## Final values per method and model", ""]
    for m in sorted(final):
        lines.append(f"- **{R.LABEL[m[0]]}, {m[1]}**: " + ", ".join(f"{k} {show(json.loads(v))}" for k, v in sorted(final[m].items())))
    out = f"{ROOT}/docs/hparam_tuning_v3/step4_selection.md"
    open(out, "w").write("\n".join(lines) + "\n")
    json.dump({f"{a}|{b}": {k: json.loads(v) for k, v in d.items()} for (a, b), d in final.items()},
              open(f"{ROOT}/docs/hparam_tuning_v3/step4_selection.json", "w"), indent=1)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
