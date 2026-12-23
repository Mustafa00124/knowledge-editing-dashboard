"""Compare fixed Qwen windows with Stage 6 and 7 controls on identical questions."""
import json
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
from statistics import mean

import numpy as np

import tuning_abox_stage8 as stage

base = stage.base
out = stage.OUT


def matched_runs():
    plans = {6: base.read(base.OUT / "plan.json")}
    target = {r["pair"]: plans[6][r["pair"]][r["control"]] for r in base.read(out / "plan.json")}
    for n, folder in [(6, base.OUT), (7, stage.previous.OUT), (8, out)]:
        if n > 6:
            plans[n] = {(r["pair"], r["arm"]): r["config"] for r in base.read(folder / "plan.json")}
        for job in map(json.loads, (folder / "launches.jsonl").read_text().splitlines()):
            pair, arm = job["pair"], job["arm"]
            if pair not in target:
                continue
            cfg = plans[6][pair][arm.split("+")[0]] if n == 6 else plans[n][pair, arm]
            if cfg == dict(target[pair], layers=cfg["layers"]):
                yield n, job, cfg, cfg == target[pair]


def read_run(args):
    n, job, cfg, control = args
    d = base.RUNS / job["name"]
    summary = base.read(d / "summary.json")
    method, model = job["pair"].split("/")
    expected = dict(method=method, model=model, seed=0, ds_size=60, split=base.SPLIT,
                    edit_mode="single", hparam_overrides=cfg)
    if any(summary[k] != v for k, v in expected.items()):
        raise ValueError(d)

    def records(step):
        data = base.read(d / "samples" / f"sid_step_{step:06d}.json")
        if data["step"] != step:
            raise ValueError(d)
        return data["records"]

    before = records(0)
    after = [r for i in range(1, 61) for r in records(i)]
    def signatures(records):
        return {(r["record_id"], k): v["query_signature"] for r in records for k,v in r["queries"].items()}
    sig = signatures(before)
    if sig != signatures(after) or len(before) != 60 or len(after) != 60:
        raise ValueError(d)
    pre, post = map(base.nt.questions, (before, after))
    values, counts = base.nt.measure(pre, post)
    metrics = base.rm.run_scores(summary, base.rm.first_row(d / "checkpoints.jsonl"))
    metrics.update(values)
    metrics["objective"] = base.rm.objective(metrics)
    fails = [k for k, threshold in base.rm.GATES.items() if metrics[k] is None or metrics[k] < threshold]
    original = {r["record_id"]: r["queries"] for r in before}
    prop = defaultdict(list)
    for r in after:
        for key, answer in r["queries"].items():
            old = original[r["record_id"]][key]
            if key.startswith("propositional") and old["score"] == 0:
                prop[key].append((old["response"].strip() == answer["response"].strip(), answer["score"]))
    prop_stats = {k: dict(eligible=len(v), identical=sum(x for x,y in v), passed=sum(y==1 for x,y in v))
                  for k,v in prop.items()}
    row = dict(propositional=prop_stats, stage=n, name=job["name"], method=method, layers=cfg["layers"], control=control,
               metrics=metrics, counts=counts, failed_gates=fails)
    return row, sig, pre, post


def paired_intervals(data):
    # Reuse the same sampled record IDs across runs and groups within a bootstrap draw.
    ids = sorted({u[0] for u in data[0][2]})
    rng = np.random.default_rng(8)
    draws = rng.integers(len(ids), size=(5000, len(ids)))

    def distribution(pre, post):
        group = defaultdict(list)
        for u, (g, _, v) in pre.items():
            if v == 0 and post[u][2] is not None:
                group[u[0], g].append(post[u][2])
        scores = np.array([[mean(group[i,g]) if group[i,g] else np.nan
                            for g in base.rm.OBJECTIVE] for i in ids])
        return np.nanmean(scores[draws], axis=1).mean(axis=1)

    controls = {r["method"]: distribution(pre,post) for r,_,pre,post in data if r["control"]}
    for row,_,pre,post in data:
        delta = distribution(pre, post) - controls[row["method"]]
        row["objective_delta_pp_95_interval"] = np.percentile(100*delta, [2.5,97.5]).tolist()


def report():
    with ThreadPoolExecutor(8) as pool:
        data = list(pool.map(read_run, matched_runs()))
    if sum(row["stage"] == 8 for row, *_ in data) != 13:
        raise ValueError("Missing Stage 8 runs")
    _, reference, baseline, _ = data[0]
    dl = set()
    for rid in {r for r,k in reference}:
        topic = rid.split("-")[0]
        rec = base.read(base.ROOT / "datasets/SidsDataset/records" / topic / "replace" / (rid + ".json"))
        for i, q in enumerate(rec["queries"]["derived"]):
            if q["inference"] in ("conceptual", "relational"):
                dl.add((rid, f"derived[{i}]"))
    for row, sig, pre, post in data:
        if sig != reference:
            raise ValueError(row["name"])
        row["different_pre_scores"] = sum(pre[u] != baseline[u] for u in pre)
        scores, counts = base.nt.measure(*({u: v for u,v in scores.items() if u in dl} for scores in (pre,post)))
        row["metrics"]["dl"] = scores["gen"]
        row["counts"]["dl"] = counts["gen"]
    paired_intervals(data)
    rows = sorted((r for r,*_ in data), key=lambda r:(r["method"],r["layers"]))
    (out / "comparison.json").write_text(json.dumps(rows, indent=1) + "\n")
    keys = ("objective","rw","para","gen","dl","prop","xl","spec","div","gram")
    print("method layers stage", *keys, "pre_changes failed_gates")
    for r in rows:
        print(r["method"], f'{r["layers"][0]}-{r["layers"][-1]}', r["stage"],
              *(round(100*r["metrics"][k],1) for k in keys), r["different_pre_scores"], r["failed_gates"])


if __name__ == "__main__":
    report()
