"""Fixed Qwen layer contrasts, with matched Stage 6 and 7 controls."""
import json
import sys

import tuning_abox_stage7 as previous

base = previous.base
OUT = base.DOC / "step8"


def plan():
    prior = base.read(base.OUT / "plan.json")
    earlier = base.read(previous.OUT / "plan.json")
    rows = []
    for method, width, ends in [
        ("loco", 18, [26, 35]),
        ("lora", 18, [26, 35]),
        ("ft", 1, [4, 18, 28]),
        ("rome", 1, [4, 18, 28]),
        ("alphaedit", 5, [4, 18, 28]),
    ]:
        pair = method + "/" + previous.Q
        arm = "specific" if method == "alphaedit" else "mild"
        control = prior[pair][arm]
        assert len(control["layers"]) == width
        for end in ends:
            layers = list(range(end + 1 - width, end + 1))
            cfg = dict(control, layers=layers)
            assert cfg not in prior[pair].values()
            assert not any(r["pair"] == pair and r["config"] == cfg for r in earlier)
            rows.append(dict(pair=pair, arm=f"8-L{end:02}", config=cfg, control=arm))
    return rows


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
        previous.submit(rows, action == "launch", stage=8, out=OUT)
    else:
        raise SystemExit("Expected freeze, preview or launch")
