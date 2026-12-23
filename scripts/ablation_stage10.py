"""Fixed Stage 10 revision transfer contrasts. Only launch via scripts/dash.py."""
import json
import shlex
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/hparam_tuning_llama/step10"
RUNS = ROOT / "results/main/run_experiment/runs"
Q, S, L = "qwen3-4b", "smollm3-3b", "llama-3.1-8b-instruct"


def plan():
    main = json.loads((ROOT / "docs/main_configs/shared.json").read_text())["configs"]
    rows = []

    def add(method, model, arm, **changes):
        config = main[method + "|" + model]["config"]
        for box in ("tbox", "rbox"):
            rows.append(dict(box=box, method=method, model=model, arm=arm, config=dict(config, **changes)))

    for model in (Q, L, S):
        for method in ("loco", "alphaedit", "rome", "lora", "ft"):
            add(method, model, "A-main")
    for method, start, end in [("loco", 0, 17), ("loco", 9, 26), ("lora", 9, 26),
                               ("ft", 18, 18), ("rome", 18, 18), ("rome", 28, 28),
                               ("alphaedit", 14, 18), ("alphaedit", 24, 28)]:
        add(method, Q, f"B-L{end}", layers=list(range(start, end+1)))
    for method, model, rate in [("loco", Q, .0002), ("lora", Q, .0005), ("rome", Q, 2.),
                                ("rome", L, 2.), ("alphaedit", Q, 3.5), ("alphaedit", S, 2.5)]:
        knob = "lr" if method in ("lora", "loco") else "v_lr"
        add(method, model, f"C-{knob}{rate}", **{knob: rate})
    add("alphaedit", Q, "D-clamp2", clamp_norm_factor=2)
    add("alphaedit", L, "D-clamp2.5", clamp_norm_factor=2.5)
    add("lora", S, "D-rank32", rank=32, lora_alpha=64)
    assert len(rows) == len({(r["box"], r["model"], r["method"], json.dumps(r["config"], sort_keys=True)) for r in rows}) == 64
    return rows


def request(row, dry=True):
    method, model, box, cfg = (row[k] for k in ("method", "model", "box", "config"))
    extra = ["--split", f"test_{box}_revision", "--final_only"]
    for k, v in sorted(cfg.items()):
        extra.extend(["--hparam", k+"="+json.dumps(v, separators=(",", ":"))])
    args = [sys.executable, "scripts/dash.py", "--json", "launch", "run_experiment",
            "--label", f"Stage 10 {box[0].upper()}Box {row['arm']} {method}/{model}",
            "--note", "Fixed transfer ablation on 60 main revisions. Paired non-target scoring, seed 0.",
            "--extra="+shlex.join(extra)]
    if dry:
        args.append("--dry-run")
    args.extend(["--", "--method", method, "--model", model, "--evaluation_modes", "sid",
                 "--edit_mode", "single", "--data_path", str(ROOT / "datasets/SidsDataset/records")])
    if method in ("ft", "lora"):
        args.extend(["--num_steps", str(cfg["num_steps"]), "--lr", str(cfg["lr"])])
    data = json.loads(subprocess.check_output(args, cwd=ROOT))
    if dry:
        run, = data["runs"]
        if run["blockers"] or shlex.split(run["command"])[-len(extra):] != extra:
            raise ValueError(run)
        return run["run_name"]
    return data


def main(action):
    rows = plan()
    path = OUT / "plan.json"
    if action == "freeze":
        OUT.mkdir(exist_ok=True)
        with path.open("x") as f:
            json.dump(rows, f, indent=1)
        return
    assert action in ("preview", "launch") and rows == json.loads(path.read_text())
    log = OUT / "launches.jsonl"
    done = {json.loads(line)["name"] for line in log.read_text().splitlines()} if log.exists() else set()
    with ThreadPoolExecutor(max_workers=4) as pool:
        names = list(pool.map(request, rows))
    assert len(set(names)) == 64 and done <= set(names)
    for name in names:
        if name not in done and (RUNS / name).exists():
            raise ValueError(name)
    print("Verified 64 dry runs", flush=True)
    if action == "launch":
        for name, row in zip(names, rows):
            if name in done:
                continue
            response = request(row, False)
            job, = response["jobs"]
            with log.open("a") as f:
                f.write(json.dumps(dict(name=name, launch=response["launch_id"], job=job["job_id"], **row))+"\n")
            print(job["job_id"], name, flush=True)
            assert job["run_name"] == name


if __name__ == "__main__":
    main(sys.argv[1])
