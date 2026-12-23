"""Fixed Stage 7 sharing contrasts. No selection or promotion."""
import json
import sys
from concurrent.futures import ThreadPoolExecutor

import tuning_abox_stage6 as base

OUT = base.DOC / "step7"
Q, S, L = "qwen3-4b", "smollm3-3b", "llama-3.1-8b-instruct"


def plan():
    prior = base.read(base.OUT / "plan.json")
    rows = []

    def add(stage, method, model, **changes):
        pair = method + "/" + model
        cfg = dict(prior[pair]["mild"], **changes)
        assert cfg not in prior[pair].values()
        assert not any(r["pair"] == pair and r["config"] == cfg for r in rows)
        rows.append(dict(pair=pair, arm=f"7{stage}-{len(rows)+1:02}", config=cfg))

    for method in ("loco", "lora"):
        for start, lr in [(0, .0005), (3, .0002), (3, .0005), (3, .0003)]:
            if (method, start, lr) in [("loco", 0, .0005), ("lora", 3, .0002)]:
                continue
            add("A", method, Q, layers=list(range(start, start+18)), lr=lr)
        for start, rank in [(0, 16), (0, 32), (9, 32)]:
            if (method, start, rank) == ("loco", 0, 32):
                continue
            add("A", method, S, layers=list(range(start, start+18)), rank=rank, lora_alpha=2*rank)
        for start, end in [(0, 12) if method == "loco" else (2, 18), (0, 14)]:
            add("A", method, L, layers=list(range(start, end)))

    for model, settings in [
        (Q, [(4, 5., 3), (7, 3.5, 3), (7, 5., 2), (7, 3.5, 2.5), (4, 3.5, 3), (4, 5., 2)]),
        (L, [(4, 3.5, 2.5), (4, 2.5, 2.5)]),
        (S, [(4, 2.5, 2.5), (4, 2.5, 2)])]:
        for start, lr, clamp in settings:
            add("B", "alphaedit", model, layers=list(range(start, start+5)), v_lr=lr, clamp_norm_factor=clamp)
    for model, layer, lr, clamp in [(L,8,.5,7), (Q,8,.5,7), (S,8,.5,7), (S,8,.5,8),
                                    (S,7,.5,7), (L,8,2.,8), (Q,8,2.,6)]:
        add("C", "rome", model, layers=[layer], v_lr=lr, clamp_norm_factor=clamp)
    for model in (Q, S, L):
        add("D", "alphaedit", model, layers=list(range(4,9)), v_lr=1.5, clamp_norm_factor=2.5)
        add("D", "rome", model, layers=[8], v_lr=1.5, clamp_norm_factor=7)
    for model in (Q, S):
        add("E", "ft", model, layers=[8])
    assert len(rows) == 40
    return rows


def submit(rows, live, *, stage=7, out=OUT):
    log = out / "launches.jsonl"
    done = {json.loads(l)["name"] for l in log.read_text().splitlines()} if log.exists() else set()

    def request(row, dry=True):
        return base.dash(row["pair"], row["arm"], row["config"], dry, stage=stage)

    with ThreadPoolExecutor(max_workers=4) as pool:
        names = list(pool.map(request, rows))
    assert len(set(names)) == len(rows) and done <= set(names)
    for name in names:
        if name not in done and (base.RUNS / name).exists():
            raise ValueError(name)
    print("Verified", len(names), "dry runs", flush=True)
    if live:
        for name, row in zip(names, rows):
            if name in done:
                continue
            response = request(row, False)
            response = json.loads(json.dumps(response).replace(str(base.ROOT), "${PROJECT_ROOT}"))
            with log.open("a") as f:
                f.write(json.dumps(dict(name=name, pair=row["pair"], arm=row["arm"], response=response))+"\n")
            print(row["arm"], response["launch_id"], name, flush=True)


if __name__ == "__main__":
    action, = sys.argv[1:]
    path = OUT / "plan.json"
    if action == "freeze":
        OUT.mkdir(exist_ok=True)
        with path.open("x") as f:
            json.dump(plan(), f, indent=1)
    elif action in {"preview", "launch"}:
        rows = base.read(path)
        assert rows == plan()
        submit(rows, action == "launch")
    else:
        raise SystemExit("Expected freeze, preview or launch")
