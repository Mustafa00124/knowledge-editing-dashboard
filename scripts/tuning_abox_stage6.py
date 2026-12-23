"""Three fixed Stage 6 arms on main ABox base revisions."""
import json
import shlex
import subprocess
import sys
from pathlib import Path
from statistics import mean

import abox_non_target as nt
import rank_methods as rm

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs/hparam_tuning_llama"
OUT = DOC / "step6" / "three_way"
RUNS = ROOT / "results/main/run_experiment/runs"
SPLIT = "test_abox_base"
N = 60

def read(path):
    return json.loads(path.read_text())


ARMS = ("specific", "mild", "aggressive")


def configurations():
    plan = {}
    for pair, row in read(DOC / "step5/winners.json").items():
        method, model = pair.split("/")
        llama = model == "llama-3.1-8b-instruct"
        qwen = model == "qwen3-4b"
        specific = row["config"]
        mild = specific.copy()
        if method in ("loco", "lora"):
            if llama:
                mild.update(rank=16, lora_alpha=32)
            aggressive = dict(mild, rank=16 if llama else 8, lora_alpha=32 if llama else 16,
                              lr=.0001 if llama else .0002, layers=list(range(16 if llama else 18)))
        elif method == "ft":
            if qwen:
                mild.update(norm_constraint=.005)
            aggressive = mild.copy()
        elif method == "alphaedit":
            mild.update(layers=list(range(4, 9)), v_lr=2.5 if llama else 3.5,
                        clamp_norm_factor=2 if llama or qwen else 2.5)
            aggressive = dict(mild, v_lr=2., clamp_norm_factor=2.5)
        elif method == "rome":
            if llama:
                mild.update(layers=[8])
            aggressive = dict(mild, layers=[8], v_lr=2., clamp_norm_factor=7)
        else:
            raise ValueError(pair)
        plan[pair] = dict(specific=specific, mild=mild, aggressive=aggressive)
    return plan


def unique(plan):
    for pair, arms in plan.items():
        for i, arm in enumerate(ARMS):
            if any(arms[arm] == arms[prior] for prior in ARMS[:i]):
                continue
            tag = "+".join(a for a in ARMS if arms[a] == arms[arm])
            yield pair, tag, arms[arm]


def dash(pair, arm, cfg, dry, stage=6):
    method, model = pair.split("/")
    extra = ["--split", SPLIT, "--final_only"]
    for k, v in sorted(cfg.items()):
        extra.extend(["--hparam", k + "=" + json.dumps(v, separators=(",", ":"))])
    if stage == 8:
        note = "Fixed layer ablation on 60 main ABox base revisions. Compare non-target, locality, DL and propositional reasoning."
    elif stage == 7:
        note = "Fixed Stage 7 HP sharing ablation on 60 main ABox base revisions, non-target scoring."
    else:
        note = "Fixed specific/mild/aggressive on 60 main ABox base revisions, non-target scoring."
    args = [sys.executable, "scripts/dash.py", "--json", "launch", "run_experiment",
            "--label", f"Stage {stage} ABox {arm} {pair}",
            "--note", note,
            "--extra=" + shlex.join(extra)]
    if dry:
        args.append("--dry-run")
    args.extend(["--", "--method", method, "--model", model, "--evaluation_modes", "sid",
                 "--edit_mode", "single", "--data_path", str(ROOT / "datasets/SidsDataset/records")])
    if method in ("ft", "lora"):
        args.extend(["--num_steps", "50", "--lr", str(cfg["lr"])])
    data = json.loads(subprocess.check_output(args, cwd=ROOT))
    if dry:
        run, = data["runs"]
        if run["blockers"] or shlex.split(run["command"])[-len(extra):] != extra:
            raise ValueError(run)
        return run["run_name"]
    return data


def launch(plan, submit):
    jobs = OUT / "launches.jsonl"
    done = {json.loads(line)["name"] for line in jobs.read_text().splitlines()} if jobs.exists() else set()
    pending = {}
    for pair, tag, cfg in unique(plan):
        args = (pair, tag, cfg)
        name = dash(*args, dry=True)
        print(pair, tag, name, flush=True)
        if name in done:
            continue
        if name in pending or (RUNS / name).exists():
            raise ValueError(name)
        pending[name] = args
    if submit:
        for name, args in pending.items():
            response = dash(*args, dry=False)
            with jobs.open("a") as f:
                f.write(json.dumps(dict(name=name, pair=args[0], arm=args[1], response=response)) + "\n")
            print(name, str(response)[:160], flush=True)


def report(plan):
    expected = {(p, a): cfg for p, a, cfg in unique(plan)}
    results = {p: {} for p in plan}
    ids = None
    for line in (OUT / "launches.jsonl").read_text().splitlines():
        job = json.loads(line)
        pair, arm = job["pair"], job["arm"]
        cfg = expected.pop((pair, arm))
        d = RUNS / job["name"]
        if not (d / "summary.json").exists():
            continue
        summary = read(d / "summary.json")
        method, model = pair.split("/")
        settings = dict(method=method, model=model, split=SPLIT, ds_size=N, edit_mode="single",
                        seed=0, hparam_overrides=cfg)
        if any(summary[k] != v for k, v in settings.items()):
            raise ValueError(f"Unexpected settings in {d}")
        pre = nt.questions(read(d / "samples/sid_step_000000.json")["records"])
        signatures = {key: value[:2] for key, value in pre.items()}
        if ids is not None and signatures != ids:
            raise ValueError(f"Different questions in {d}")
        ids = signatures
        metrics, counts = nt.run_scores(d, summary, rm.first_row(d / "checkpoints.jsonl"), split=SPLIT)
        fails = [k for k, t in rm.GATES.items() if metrics[k] is None or metrics[k] < t]
        for a in arm.split("+"):
            results[pair][a] = dict(run=job["name"], metrics=metrics, counts=counts, fails=fails,
                                    objective=rm.objective(metrics))
    if expected:
        raise ValueError(f"Missing launches {expected}")
    if any(len(v) != 3 for v in results.values()):
        print("Waiting on summaries")
        return
    aggregate = {}
    for arm in ARMS:
        scores = {p: r[arm]["objective"] for p, r in results.items()}
        def average(vals):
            return None if not vals or None in vals else 100 * mean(vals)
        ranks = {}
        for model in sorted({p.split("/")[1] for p in plan}):
            subset = {p.split("/")[0]: v for p, v in scores.items() if p.endswith("/"+model)}
            ranks[model] = sorted(subset, key=lambda m: -(subset[m] if subset[m] is not None else -1))
        changes = []
        for p, score in scores.items():
            if plan[p][arm] != plan[p]["specific"]:
                base = results[p]["specific"]["objective"]
                changes.append(None if None in (base, score) else score-base)
        aggregate[arm] = dict(mean_pct=average(list(scores.values())), changed_pairs=len(changes),
                              changed_mean_delta_pp=average(changes), rankings=ranks,
                              failed_gates={p:r[arm]["fails"] for p,r in results.items() if r[arm]["fails"]})
    print(json.dumps(aggregate, indent=1))
    (OUT / "comparison.json").write_text(json.dumps(dict(aggregate=aggregate, pairs=results), indent=1)+"\n")



def freeze():
    plan = configurations()
    if len(plan) != 15 or len(list(unique(plan))) != 32:
        raise ValueError("Unexpected plan")
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "plan.json").open("x") as f:
        json.dump(plan, f, indent=1)


if __name__ == "__main__":
    action, = sys.argv[1:]
    if action == "freeze":
        freeze()
    elif action == "watch":
        if not (OUT / "comparison.json").exists():
            jobs = (OUT / "launches.jsonl").read_text().splitlines()
            if all((RUNS / json.loads(j)["name"] / "summary.json").exists() for j in jobs):
                report(read(OUT / "plan.json"))
    elif action == "report":
        report(read(OUT / "plan.json"))
    elif action in ("preview", "launch"):
        launch(read(OUT / "plan.json"), action == "launch")
    else:
        raise SystemExit("Expected freeze, preview, launch, watch or report")
