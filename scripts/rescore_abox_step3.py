"""Audit the original Step 3 curves without changing the running Step 4 grid."""
import json
import fcntl
import argparse
from concurrent.futures import ThreadPoolExecutor

import tuning_abox_finish as t
import abox_non_target as nt


def audit(p):
    scores = {}
    runs = []
    for sid in p["sweeps"]:
        folder = t.RESULTS / t.INVESTIGATION[p["method"]] / "sweeps" / sid
        for r in t.read(folder / "sweep.json")["runs"]:
            cfg = {**r["fixed"], **r["overrides"]}
            row = t.score(folder, r, cfg)
            scores[json.dumps(cfg[p["setting"]])] = row["metrics"]
            runs.append(row)
    choice, details = t.prev.pick(scores, p["was"])
    return dict(pair=p["method"]+"/"+p["model"], setting=p["setting"],
                original=p["now"], selected=choice if choice is not None else p["was"],
                passing=details["npass"], runs=runs)


def migrate(report):
    """Replace cached scores under the watcher lock. Keep all submissions intact."""
    t.require(report["metric"] == nt.METRIC, "wrong metric")
    index = {(r["sweep"], r["run"]): r for c in report["curves"] for r in c["runs"]}
    with t.LOCK.open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        plan = t.read(t.STATE)
        t.require(plan["phase"] == "4", "can only migrate during Step 4")
        for pair, data in plan["pairs"].items():
            for i, old in enumerate(data["rows"]):
                if old.get("metric") == nt.METRIC:
                    continue
                row = index[old["sweep"], old["run"]]
                t.require(row["config"] == old["config"] and row["metric"] == nt.METRIC, pair)
                data["rows"][i] = row
        plan["metric"] = nt.METRIC
        t.write(t.STATE, plan)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--migrate", action="store_true", help="apply saved audit to Step 4")
    if parser.parse_args().migrate:
        migrate(t.read(t.DOC / "step3/non_target.json"))
        raise SystemExit
    with ThreadPoolExecutor(max_workers=6) as pool:
        curves = list(pool.map(audit, t.prev.load()["picks"]))
    t.write(t.DOC / "step3/non_target.json", dict(metric=nt.METRIC, curves=curves))
    print(sum(len(c["runs"]) for c in curves), "runs across", len(curves), "curves")
    for c in curves:
        if c["selected"] != c["original"] or not c["passing"]:
            print(c["pair"], c["setting"], c["passing"], c["original"], c["selected"])
