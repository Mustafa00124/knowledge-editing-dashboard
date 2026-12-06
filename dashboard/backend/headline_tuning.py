"""The Headlines tab about hyperparameter tuning v3 (docs/hparam_tuning_v3.md).

Numbers come from the stage files and run summaries: sweep runs found by label
(results/investigations/*/sweeps/*/sweep.json, as scripts/rank_methods.py does),
step2_analysis.json (step-2 picks), step3/state.json (step-3 one-at-a-time
curves), step4_final.json (final configs on validation), the step-5 runs on
test, and the seed study. The objective everywhere is the tuning objective:
mean of paraphrase, portability on known determinate reasoning questions,
cross-lingual and propositional consistency.
"""
import glob
import json
import statistics
import time
from collections import defaultdict
from pathlib import Path

import config
import results_headlines as RH
import sigcache
from headline_cards import card, fmt, join, grid_chart, bars_chart, _D

DOCS = config.PROJECT_ROOT / "docs" / "hparam_tuning_v3"
STEP5 = config.RESULTS_DIR / "investigations" / "hparam_tuning_v3" / "step5_shared_vs_specific"

# What each stage asked and decided, from the tuning doc (fixed text).
STAGES = [
    ("Step 1", "Tuning v3 step 1:", "20 validation records",
     "Which of the 10 methods are worth tuning, and where are their good regions? A 3-level grid of each "
     "method's evidence-backed settings.",
     "Kept FT-M, LoRA, LoCo, AlphaEdit, IFMET and LTI; centred step 2 on each one's best region."),
    ("Step 2", "Tuning v3 step 2:", "120 validation records",
     "Two levels around each step-1 winner, every combination (2^k).",
     "One config per method and model; dropped IFMET; fixed which settings to refine."),
    ("Step 3", "Tuning v3 step 3:", "120 validation records",
     "One setting at a time from the step-2 picks, 7-8 finer values each.",
     "The best value per setting, kept only when it passed every gate."),
    ("Step 3b", "Tuning v3 step 3b:", "120 validation records",
     "Re-check of FT-M learning rate and LTI v_lr after step 3.", "Final learning rates for those two."),
    ("Step 4", "Tuning v3 step 4", "120 validation records",
     "The settings held fixed so far, swept once each, plus confirmation runs of the step-3 configs.",
     "The final configuration per method and model (step4_final.json)."),
    ("Step 5", None, "all 600 test records",
     "How much of the configuration can be shared within a method family? Shared vs specific sets on test.",
     "The main experiments use the shared set: edit location shared within a family, strength per method."),
]


def _objective(summary):
    m = summary["evaluations"]["sid"]["metrics"]
    known = ((m.get("generalization") or {}).get("determinate") or {}).get("known") or {}
    parts = [(m.get("paraphrase") or {}).get("score"), known.get("score"),
             (m.get("cross_lingual") or {}).get("score"), (m.get("logical_consistency") or {}).get("score")]
    return None if any(p is None for p in parts) else sum(parts) / 4


def _sweep_hours():
    """{stage label prefix: (runs, GPU hours)} over the sweep runs."""
    out = defaultdict(lambda: [0, 0.0])
    for path in glob.glob(str(config.RESULTS_DIR / "investigations" / "*" / "sweeps" / "*" / "sweep.json")):
        try:
            sweep = json.loads(Path(path).read_text())
        except (OSError, ValueError):
            continue
        label = sweep.get("label") or ""
        stage = next((s for s, prefix, *_ in STAGES if prefix and label.startswith(prefix)), None)
        if not stage:
            continue
        for run in sweep.get("runs") or []:
            summ = Path(path).parent / "runs" / run["run_name"] / "summary.json"
            try:
                sec = json.loads(summ.read_text()).get("total_sec") or 0
            except (OSError, ValueError):
                continue
            out[stage][0] += 1
            out[stage][1] += sec / 3600
    for name in ("shared", "specific"):
        for summ in glob.glob(str(STEP5 / name / "runs" / "*" / "summary.json")):
            s = json.loads(Path(summ).read_text())
            out["Step 5"][0] += 1
            out["Step 5"][1] += (s.get("total_sec") or 0) / 3600
    return out


def _step5():
    """{(method, model): {"shared": objective, "specific": objective}} on test."""
    out = defaultdict(dict)
    for name in ("shared", "specific"):
        for summ in glob.glob(str(STEP5 / name / "runs" / "*" / "summary.json")):
            s = json.loads(Path(summ).read_text())
            out[(s["method"], s["model"])][name] = _objective(s)
            out[(s["method"], s["model"])][name + "_loc"] = s.get("locality")
    return out


def _read(path):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return None


def tab_tuning(D=None, ctx=None):
    cards = []
    hours = _sweep_hours()
    rows = []
    for stage, _, records, question, decision in STAGES:
        n, h = hours.get(stage, (0, 0.0))
        rows.append([stage, question, records, f"{n:,}" if n else "–", fmt(h, 0) if n else "–", decision])
    total_runs = sum(v[0] for v in hours.values())
    total_h = sum(v[1] for v in hours.values())
    missing = [stage for stage, *_ in STAGES if not hours.get(stage, (0,))[0]]
    cards.append(card(
        "stages", "What did each tuning stage ask, run and decide?",
        (f"Five stages (with a 3b re-check) took {total_runs:,} runs and about {fmt(total_h, 0)} GPU-hours. "
         if not missing else
         f"The tuning runs of {join(missing)} are not in this copy of the project (results/ is not on git; only the "
         f"main runs are), so their runs and GPU-hours show as a dash. ")
        + "Each stage narrowed the search: step 1 chose the methods, steps 2-4 refined their settings on 120 "
          "validation records, and step 5 checked on test how much of the result can be shared.",
        "Runs and GPU-hours are summed from every sweep run's summary (wall time of the run on one GPU), by "
        "sweep label; step 5 from its 20 test runs. Questions and decisions summarise docs/hparam_tuning_v3.md.",
        {"type": "table", "columns": ["Stage", "Question", "Records", "Runs", "GPU-hours", "Decision"], "rows": rows}))

    final = _read(DOCS / "step4_final.json") or {}
    step2 = {(s["method"], s["model"]): s["objective_pct"] for s in (_read(DOCS / "step2_analysis.json") or {}).get("selected", [])}
    pairs = sorted(final, key=lambda k: (RH.METHOD_ORDER.index(k.split("|")[0]) if k.split("|")[0] in RH.METHOD_ORDER else 99, k))
    gain_rows, gains = [], []
    for key in pairs:
        me, mo = key.split("|")
        f = 100 * final[key]["objective"]
        s2 = step2.get((me, mo))
        if s2 is None:
            continue
        gains.append((f - s2, me, mo))
        gain_rows.append((f"{RH._label('method', me)} · {RH._label('model', mo)}", [_D(s2, s2, s2), _D(f, f, f)]))
    if gains:
        avg = statistics.mean(g for g, _, _ in gains)
        best = max(gains)
        worst = min(gains)
        cards.append(card(
            "gain", "How much did tuning gain after step 2?",
            f"Steps 3-4 moved the objective by {'+' if avg >= 0 else ''}{fmt(avg)} points on average over the step-2 "
            f"picks, from {'+' if worst[0] >= 0 else ''}{fmt(worst[0])} ({RH._label('method', worst[1])} on "
            f"{RH._label('model', worst[2])}) to +{fmt(best[0])} ({RH._label('method', best[1])} on "
            f"{RH._label('model', best[2])}).",
            "Objective on the same 120 validation records: the step-2 pick per method and model "
            "(step2_analysis.json) and the final configuration (step4_final.json). Step 1 ran on 20 different "
            "records, so it is not compared.",
            bars_chart(gain_rows, ["Step 2 pick", "Final (step 4)"]),
            verdict="Little" if avg < 1 else "A little" if avg < 3 else "A fair amount"))

    state = _read(DOCS / "step3" / "state.json") or {}
    last = {}
    for p in state.get("picks", []):
        last[(p["method"], p["model"], p["setting"])] = p
    sens = defaultdict(list)
    for (me, mo, setting), p in last.items():
        objs = [100 * v["obj"] for v in (p.get("all") or {}).values() if v.get("obj") is not None and not v.get("fails")]
        if len(objs) >= 2:
            sens[(me, setting)].append(max(objs) - min(objs))
    srows = sorted(((RH._label("method", me), setting, statistics.mean(v)) for (me, setting), v in sens.items()),
                   key=lambda t: -t[2])
    if srows:
        top = srows[:3]
        flat = [r for r in srows if r[2] < 1.5]
        cards.append(card(
            "sensitivity", "Which hyperparameters mattered most?",
            "Biggest swings in step 3: " + join(f"{m} {s} ({fmt(v)} points)" for m, s, v in top) + ". "
            + (f"{len(flat)} of {len(srows)} settings moved the objective by under 1.5 points across their range."
               if flat else ""),
            "Step 3 tried 7-8 values of one setting at a time. Swing: best minus worst objective among the values "
            "that passed every gate, averaged over the two models (step3/state.json, last pick per setting).",
            {"type": "table", "columns": ["Method", "Setting", "Swing (points)"],
             "rows": [[m, s, fmt(v)] for m, s, v in srows]},
            verdict=f"{top[0][0]} {top[0][1]} most"))

    noise = RH._seed_noise()
    nrows = []
    for g, me, mo in sorted(gains, key=lambda t: -t[0]):
        n = noise.get((me, mo))
        if n is not None:
            nrows.append([f"{RH._label('method', me)} · {RH._label('model', mo)}", fmt(g), fmt(n),
                          "yes" if abs(g) > n else "no"])
    if nrows:
        beyond = sum(r[3] == "yes" for r in nrows)
        cards.append(card(
            "noise", "Was tuning's gain bigger than seed noise?",
            f"For {beyond} of {len(nrows)} method-model pairs the step 3-4 gain is larger than the spread of the final "
            f"configuration over five seeds; for the rest, it is within what a different seed alone could give.",
            "Gain: final minus step-2 pick (validation). Seed noise: the final configuration's objective range over "
            "five seeds (seed sensitivity study, the same 120 records).",
            {"type": "table", "columns": ["Run", "Gain", "Seed range", "Beyond noise"], "rows": nrows},
            verdict="Yes" if beyond == len(nrows) else "Mostly" if beyond >= 0.75 * len(nrows) else
            "For some pairs" if beyond >= 0.4 * len(nrows) else "Mostly not"))

    if not gains:
        cards.append(_missing("gain", "How much did tuning gain after step 2?",
                              "docs/hparam_tuning_v3/step2_analysis.json and step4_final.json"))
    if not srows:
        cards.append(_missing("sensitivity", "Which hyperparameters mattered most?", "docs/hparam_tuning_v3/step3/state.json"))
    if gains and not nrows:
        cards.append(_missing("noise", "Was tuning's gain bigger than seed noise?",
                              "the seed sensitivity report (docs/seed_sensitivity/analysis/report.json)"))
    s5 = _step5()
    if not s5:
        cards.append(_missing("sharing", "How much can be shared, and at what cost?",
                              "the step 5 runs (results/investigations/hparam_tuning_v3/step5_shared_vs_specific)",
                              " docs/hparam_tuning_v3.md, step 5, has the table."))
    if s5:
        d = [(v["shared"] - v["specific"], me, mo) for (me, mo), v in s5.items() if v.get("shared") and v.get("specific")]
        locb = sum(1 for v in s5.values() if (v.get("shared_loc") or 0) > (v.get("specific_loc") or 0))
        avg = statistics.mean(x for x, _, _ in d)
        rows5 = [(f"{RH._label('method', me)} · {RH._label('model', mo)}",
                  [_D(s5[(me, mo)]["specific"], s5[(me, mo)]["specific"], s5[(me, mo)]["specific"]),
                   _D(s5[(me, mo)]["shared"], s5[(me, mo)]["shared"], s5[(me, mo)]["shared"])])
                 for _, me, mo in sorted(d, key=lambda t: (RH.METHOD_ORDER.index(t[1]), t[2]))]
        cards.append(card(
            "sharing", "How much can be shared, and at what cost?",
            f"Sharing the edit location within each family costs nothing on average ({'+' if avg >= 0 else ''}{fmt(avg)} "
            f"points, shared minus specific; per pair {fmt(min(d)[0])} to +{fmt(max(d)[0])}), and locality is higher "
            f"with the shared set in {locb} of {len(s5)} pairs. That is why the main experiments use it: a gap "
            f"between methods of a family is then about the method, not where it edited.",
            "Objective on all 600 test records for the shared and the specific configuration sets (step 5). "
            "Step 5 compares two fixed sets; it does not tune on test.",
            bars_chart(rows5, ["Specific", "Shared"]),
            verdict="Sharing costs nothing" if avg >= -1 else "Sharing costs a little" if avg >= -3 else "Sharing costs"))

        vrows = []
        gaps, fam_gap = [], defaultdict(list)
        for key in pairs:
            me, mo = key.split("|")
            if (me, mo) in s5 and s5[(me, mo)].get("specific") is not None:
                dev = 100 * final[key]["objective"]
                test = s5[(me, mo)]["specific"]
                gaps.append(test - dev)
                fam_gap["training" if me in ("ft", "lora", "loco") else "locate"].append(test - dev)
                vrows.append([f"{RH._label('method', me)} · {RH._label('model', mo)}", fmt(dev), fmt(test),
                              ("+" if test >= dev else "") + fmt(test - dev)])
        if vrows:
            cards.append(card(
                "val_test", "Did the choices made on validation hold on test?",
                f"Test objectives differ from validation by {fmt(min(gaps))} to +{fmt(max(gaps))} points "
                f"({'+' if statistics.mean(gaps) >= 0 else ''}{fmt(statistics.mean(gaps))} on average). "
                + ("The order of methods is the same on both." if _same_order(vrows) else
                   "The order of methods changes between validation and test.")
                + (f" The shift splits by family: finetuning methods score higher on test "
                   f"({fmt(min(fam_gap['training']))} to {fmt(max(fam_gap['training']))}), locate-and-edit methods "
                   f"lower ({fmt(min(fam_gap['locate']))} to {fmt(max(fam_gap['locate']))}), so the gap between the "
                   f"families is wider on test than tuning saw." if fam_gap["training"] and fam_gap["locate"]
                   and min(fam_gap["training"]) > 0 > max(fam_gap["locate"]) else
                   " Test has five times the records, all different from validation, so some shift is expected."),
                "The final (specific) configuration's objective on the 120 validation records (step4_final.json) and "
                "on the 600 test records (step 5, specific set).",
                {"type": "table", "columns": ["Run", "Validation", "Test", "Test - validation"], "rows": vrows},
                verdict="The method order did; scores shifted" if _same_order(vrows) else "Not fully"))
    return cards


def _missing(key, question, what, extra=""):
    return card(key, question, f"Not available in this copy of the project: it is computed from {what}, which is "
                f"not here (tuning outputs stay on the cluster).{extra}", "", None)


def _same_order(vrows):
    by_model = defaultdict(list)
    for run, dev, test, _ in vrows:
        me, mo = run.split(" · ")
        by_model[mo].append((me, float(dev), float(test)))
    for items in by_model.values():
        if [m for m, _, _ in sorted(items, key=lambda t: -t[1])] != [m for m, _, _ in sorted(items, key=lambda t: -t[2])]:
            return False
    return True


def inputs_sig():
    """The tuning runs' sweep files, the tuning docs, the step 5 runs and the
    seed study this tab is read from."""
    sweeps = sorted(glob.glob(str(config.RESULTS_DIR / "investigations" / "*" / "sweeps" / "*" / "sweep.json")))
    return (sigcache.file_sig(*sweeps), sigcache.glob_sig(DOCS, "*.json", "*/*.json"),
            sigcache.glob_sig(STEP5, "*/runs/*/summary.json"), sigcache.file_sig(RH.SEED_REPORT),
            sigcache.code_sig("headline_tuning", "headline_cards"))


def tuning_tab():
    return sigcache.cached("tuning", "tab", inputs_sig, _tuning_tab)


def _tuning_tab():
    try:
        cards = tab_tuning()
    except Exception as err:
        cards = [card("error", "This tab could not be computed", f"{type(err).__name__}: {err}", "")]
    return {"key": "tuning", "label": "Hyperparameter tuning", "cards": cards}
