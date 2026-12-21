"""ABox 4 → 5A → 5B. Prepare with --prepare, inspect with --estimate,
start with --advance. The dashboard uses --watch to resume started work only.
"""
import argparse
import fcntl
import itertools
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

import abox_non_target as nt
import tuning_abox_step3 as prev
from tuning_abox_step3 import ROOT, INVESTIGATION, SPLIT, RM, log, dash

DOC = prev.OUT.parent
STATE = DOC / "step4" / "pipeline.json"
LOCK = ROOT / "dashboard/logs/tuning_abox_finish.lock"
RESULTS = ROOT / "results/investigations"
RETRY = {"FAILED", "TIMEOUT", "NODE_FAIL", "OUT_OF_MEMORY", "PREEMPTED", "BOOT_FAIL"}
SETTINGS = dict(data_paths=["datasets/SidsDataset/dev"], split=SPLIT, ds_size="full",
                edit_mode="single", seed=0, design="grid")


def read(path):
    return json.loads(path.read_text())


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=1, allow_nan=False) + "\n")
    tmp.replace(path)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def configs(grid):
    for vals in itertools.product(*grid.values()):
        yield dict(zip(grid, vals))


def levels(p):
    # Only one curve (Qwen LoCo layers) lacks three passing values.
    ranked = sorted(p["all"], key=lambda x: (len(p["all"][x]["fails"]), -p["all"][x]["obj"]))
    values = [p["now"]]
    for key in ranked:
        if json.loads(key) not in values:
            values.append(json.loads(key))
        if len(values) == 3:
            break
    require(len(values) == 3, "incomplete Step 3 curve")
    return values


def score(folder, run, cfg):
    d = folder / "runs" / run["run_name"]
    j = read(d / "summary.json")
    require(all(j[k] == v for k, v in dict(method=run["method"], model=run["model"],
            edit_mode="single", seed=0, ds_size=40, split=SPLIT, hparam_overrides=cfg).items()),
            f"unexpected run settings in {d}")
    s, counts = nt.run_scores(d, j, RM.first_row(str(d / "checkpoints.jsonl")))
    require(all(math.isfinite(s[k]) for k in (*RM.GATES, *RM.OBJECTIVE)), f"incomplete metrics {d}")
    return dict(config=cfg, sweep=folder.name, run=run["run_name"], metrics=s, metric=nt.METRIC, counts=counts,
                objective=RM.objective(s), fails=[k for k, t in RM.GATES.items() if s[k] < t])


def previous(m, model, picks, wanted):
    rows = []
    for p in picks:
        for sid in p["sweeps"]:
            folder = RESULTS / INVESTIGATION[m] / "sweeps" / sid
            for r in read(folder / "sweep.json")["runs"]:
                cfg = {**r["fixed"], **r["overrides"]}
                if cfg in wanted:
                    require((r["method"], r["model"]) == (m, model), sid)
                    rows.append(score(folder, r, cfg))
    return rows


def rectangles(points):
    """Pack only the unmeasured points into disjoint dashboard grids."""
    groups = [{k: [v] for k, v in point.items()} for point in points]
    for key in reversed(list(points[0]) if points else []):
        merged = defaultdict(list)
        for g in groups:
            sig = json.dumps({k: vs for k, vs in g.items() if k != key}, sort_keys=True)
            bucket = merged[sig]
            size = math.prod(len(vs) for k, vs in g.items() if k != key)
            if bucket and (len(bucket[-1][key]) + len(g[key])) * size <= 12:
                bucket[-1][key].extend(g[key])
            else:
                bucket.append(g)
        groups = [g for bucket in merged.values() for g in bucket]
    return groups


def specs(phase, pair, base, points):
    m, model = pair.split("/")
    batches = defaultdict(list)
    for change in points:
        batches[tuple(sorted(change))].append(change)
    out = []
    for keys, changes in batches.items():
        for grid in rectangles(changes):
            fixed = {k: v for k, v in base.items() if k not in keys}
            label = f"ABox step {phase}: {m}, {model}, {','.join(keys)}, grid {len(out)+1}"
            req = dict(SETTINGS, investigation=INVESTIGATION[m], step=int(phase[0]), label=label,
                       models=[model], methods={m: grid}, fixed={m: {model: fixed}},
                       note="40 dev ABox revisions. " + ("Step 3 interaction check." if phase == "4"
                            else "Remaining settings around the verified Step 4 winner."))
            out.append(dict(spec=req, count=math.prod(map(len, grid.values()))))
    return out


def expected(req):
    m, = req["methods"]
    model, = req["models"]
    return [{**req["fixed"][m][model], **c} for c in configs(req["methods"][m])]


def prepare():
    s = prev.load()
    require(s.get("all_done"), "Step 3 incomplete")
    plan = dict(phase="4", metric=nt.METRIC, pairs={}, batches=[], grid=read(DOC / "step5/grid.json"))
    for m, models in s["values"].items():
        for model, base in models.items():
            key = f"{m}/{model}"
            picks = [p for p in s["picks"] if (p["method"], p["model"]) == (m, model)]
            grid = {p["setting"]: levels(p) for p in picks}
            points = list(configs(grid))
            rows = previous(m, model, picks, [{**base, **c} for c in points])
            used = [r["config"] for r in rows]
            require(base in used, f"no baseline for {key}")
            pending = [c for c in points if {**base, **c} not in used]
            plan["pairs"][key] = dict(levels=grid, rows=rows, reused=len(points)-len(pending))
            plan["batches"].extend(specs("4", key, base, pending))
            log(f"{key}: {len(points)-len(pending)} reused, {len(pending)} new")
    require(len(plan["pairs"]) == 15 and sum(3**len(p["levels"]) for p in plan["pairs"].values()) == 189,
            "unexpected grid")
    return plan


def winner(rows):
    """Rank complete configurations. Repeated runs share one vote."""
    groups = defaultdict(list)
    for r in rows:
        require(r.get("metric") == nt.METRIC, "Run has stale tuning scores")
        groups[json.dumps(r["config"], sort_keys=True)].append(r)
    eligible = []
    for reps in groups.values():
        if any(r["fails"] for r in reps):
            continue
        eligible.append(dict(metric=nt.METRIC, config=reps[0]["config"],
                             objective=statistics.mean(r["objective"] for r in reps),
                             locality=statistics.mean(r["metrics"]["spec"] for r in reps),
                             sources=[dict(sweep=r["sweep"], run=r["run"]) for r in reps]))
    require(eligible, "No configuration passed all gates")
    return max(eligible, key=lambda r: (r["objective"], r["locality"]))


def step5(plan, winners, phase):
    batches = []
    for pair, w in winners.items():
        m = pair.split("/")[0]
        base = w["config"].copy()
        if m == "alphaedit":
            base.setdefault("L2", 1)
        changes = plan["grid"][phase[-1]][m]
        for change in changes:
            require(all(k in base and base[k] != v and k not in plan["pairs"][pair]["levels"]
                        for k, v in change.items()), f"invalid Step 5 change {change}")
        batches.extend(specs(phase, pair, base, changes))
    require(sum(b["count"] for b in batches) == {"5A": 117, "5B": 60}[phase], phase)
    return batches


def finish_phase(plan):
    phase = plan["phase"]
    require(all(b.get("done") for b in plan["batches"]), "unfinished sweeps")
    if phase == "4":
        for pair, item in plan["pairs"].items():
            seen = {json.dumps(r["config"], sort_keys=True) for r in item["rows"]}
            require(len(seen) == 3**len(item["levels"]), f"incomplete grid: {pair}")
        winners = {k: winner(v["rows"]) for k, v in plan["pairs"].items()}
        require(len(winners) == 15, "expected 15 Step 4 winners")
        plan["anchors"] = winners
        write(DOC / "step4/winners.json", winners)
    if phase == "5B":
        final = {}
        for pair, item in plan["pairs"].items():
            anchor = plan["anchors"][pair]
            best = winner(item["rows"])
            final[pair] = best if best["objective"] > anchor["objective"] + prev.TIE else anchor
        write(DOC / "step5/winners.json", final)
        plan.update(phase="done", finished=prev.now())
    else:
        nxt = "5A" if phase == "4" else "5B"
        plan.update(phase=nxt, batches=step5(plan, plan["anchors"], nxt))
    write(STATE, plan)
    log(f"finished {phase}, next: {plan['phase']}")


def spec_path(batch):
    req = batch["spec"]
    filename = req["label"].replace(", ", "_").replace(" ", "_").replace(":", "").replace(",", "-")
    return DOC / f"step{req['step']}" / "specs" / (filename + ".json")


def estimate(batch):
    path = spec_path(batch)
    write(path, batch["spec"])
    est = json.loads(dash("--json", "sweep", str(path), "--estimate"))
    require(est["runs"] == batch["count"] and not est["skipped"], f"{path}: {est}")
    return est


def verify_sweep(batch, sid):
    req = batch["spec"]
    folder = RESULTS / req["investigation"] / "sweeps" / sid
    sw = read(folder / "sweep.json")
    require(sw["label"] == req["label"] and sw["launched_by"] == "agent" and not sw.get("hidden"),
            f"wrong or hidden sweep {sid}")
    require(all(sw["request"][k] == req[k] for k in req if k not in ("label", "note", "data_paths"))
            and [Path(x).resolve() for x in sw["request"]["data_paths"]] == [ROOT / SETTINGS["data_paths"][0]],
            f"different request for {sid}")
    wanted = expected(req)
    for r in sw["runs"]:
        require(r["model"] in req["models"] and r["method"] in req["methods"], sid)
        wanted.remove({**r["fixed"], **r["overrides"]})
    require(not wanted and not sw["errors"] and not sw["skipped"], f"partial sweep {sid}: {sw['errors']}")
    return folder, sw


def poll(plan, batch, status):
    sid = batch["id"]
    folder, sw = verify_sweep(batch, sid)
    counts = status["states"]
    require(not counts.get("CANCELLED"), f"cancelled sweep {sid}, paused")
    require(sum(counts.values()) == batch["count"], f"missing states for {sid}")
    require(not counts.get("UNKNOWN"), f"unknown scheduler status for {sid}")
    if set(counts) - (RETRY | {"COMPLETED"}):
        return batch["count"] - counts.get("COMPLETED", 0)
    if set(counts) & RETRY:
        require(not batch.get("retried"), f"{sid} failed twice, paused")
        estimate(batch)
        batch["retried"] = True
        write(STATE, plan)
        inv = batch["spec"]["investigation"]
        log(dash("--json", "post", f"/api/hparams/sweeps/{inv}/{sid}/rerun-failed"))
        return batch["count"]
    rows = [score(folder, r, {**r["fixed"], **r["overrides"]}) for r in sw["runs"]]
    pair = sw["runs"][0]["method"] + "/" + sw["runs"][0]["model"]
    plan["pairs"][pair]["rows"].extend(rows)
    batch["done"] = True
    write(STATE, plan)
    log(f"verified {sid}: {len(rows)} results")
    return 0


def advance(plan):
    prev._sweeps.clear()
    outstanding = 0
    for batch in plan["batches"]:
        if batch.get("done"):
            continue
        req = batch["spec"]
        inv = req["investigation"]
        if not batch.get("id"):
            if outstanding >= 12:
                break
            hit = prev.sweep_by_label(inv, req["label"])
            if hit:
                verify_sweep(batch, hit["id"])
                batch["id"] = hit["id"]
                write(STATE, plan)
            else:
                require(not batch.get("submitting"), f"unconfirmed launch: {req['label']}")
                estimate(batch)
                batch["submitting"] = prev.now()
                write(STATE, plan)
                reply = json.loads(dash("--json", "sweep", str(spec_path(batch))))
                batch["id"] = reply["sweep_id"]
                write(STATE, plan)
                verify_sweep(batch, batch["id"])
                log(f"launched {batch['id']}: {req['label']} ({batch['count']})")
                outstanding += batch["count"]
                continue
        status = prev.sweep_by_id(inv, batch["id"])
        require(status is not None, f"missing sweep {batch['id']}")
        outstanding += poll(plan, batch, status)
    if all(b.get("done") for b in plan["batches"]):
        finish_phase(plan)
        if plan["phase"] != "done":
            advance(plan)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    modes = ap.add_mutually_exclusive_group()
    for flag in ("prepare", "estimate", "advance", "watch"):
        modes.add_argument("--" + flag, action="store_true")
    args = ap.parse_args()
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    with LOCK.open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if args.prepare:
            require(not STATE.exists(), "pipeline already prepared")
            write(STATE, prepare())
        plan = read(STATE)
        if plan["phase"] == "done":
            return
        if args.watch and not plan.get("started"):
            return
        if args.advance or args.watch:
            if not plan.get("started"):
                plan["started"] = prev.now()
                write(STATE, plan)
            advance(plan)
        elif args.estimate:
            for b in plan["batches"]:
                log(f"{b['spec']['label']}: {estimate(b)['runs']} runs")
        else:
            log(f"Step {plan['phase']}: " + str({k: sum(b["count"] for b in plan["batches"]
                if b.get(k)) for k in ("id", "done")}) + " submitted / verified")


if __name__ == "__main__":
    main()
