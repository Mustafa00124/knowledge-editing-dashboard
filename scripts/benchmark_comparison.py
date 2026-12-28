"""Prepare, dry-run, launch or summarize native RippleEdits and MQuAKE comparisons."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import shlex
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments/run_experiment"))
import benchmark_data as data

PROFILE = ROOT / "docs/main_configs/shared.json"
RESULTS = ROOT / "results/main/run_experiment/runs"
MODELS = ("qwen3-4b", "smollm3-3b", "llama-3.1-8b-instruct")
METHODS = ("ft", "lora", "rome", "alphaedit", "loco", "edit_context")


def command(name, method, model, digest, dry=True):
    path = data.DATA / name / data.FILENAME
    context = method == "edit_context"
    cmd = [sys.executable, str(ROOT / "scripts/dash.py"), "--json", "launch", "run_experiment",
           "--label", f"SID comparison | {name} | {method} {model}",
           "--note", f"100 fixed records, seed {data.SEED}. Native cloze prompts and benchmark scoring.",
           f"--extra=--native_comparison {name}", f"--extra=--expected_dataset_hash {digest}"]
    if dry:
        cmd.append("--dry-run")
    if not context:
        cmd.append("--main-config")
    cmd += ["--", "--method", method, "--model", model, "--data_path", str(path),
            "--ds_size", "full", "--evaluation_modes", "original", "--seed", "0"]
    if not context:
        cmd += ["--edit_mode", "single"]
    return cmd


def call(cmd):
    result = subprocess.run(cmd, cwd=ROOT, check=True, text=True, stdout=subprocess.PIPE)
    return json.loads(result.stdout)


def validate(plan, name, method, model, digest, configs):
    if not plan.get("dry_run") or len(plan["runs"]) != 1:
        raise ValueError(f"Expected one dashboard dry run for {name}/{method}/{model}")
    run, = plan["runs"]
    tokens = shlex.split(run["command"])
    for flag, expected in [("--native_comparison", name), ("--expected_dataset_hash", digest),
                           ("--model", model), ("--method", method), ("--ds_size", "full"),
                           ("--data_path", str(data.DATA / name / data.FILENAME))]:
        if tokens[tokens.index(flag) + 1] != expected:
            raise ValueError(f"Incorrect planned {flag}")
    actual = dict(tokens[i + 1].split("=", 1) for i, t in enumerate(tokens) if t == "--hparam")
    if method == "edit_context":
        if actual or "--edit_mode" in tokens:
            raise ValueError("Context controls must leave weights unchanged")
    else:
        config = configs[method + "|" + model]["config"]
        if {k: json.loads(v) for k, v in actual.items()} != config:
            raise ValueError("Planned hyperparameters differ from the SID main profile")
        if tokens[tokens.index("--edit_mode") + 1] != "single":
            raise ValueError("One independent case per reset is required")
    return run


def summaries(digests, models):
    # Avoid reading large SID summaries and the full main manifest.
    for trace in sorted(RESULTS.glob("*/samples/benchmark_step_000000.json")):
        path = trace.parents[1] / "summary.json"
        if not path.exists():
            continue
        row = json.loads(path.read_text())
        name = row.get("native_comparison")
        if name in digests and row["model"] in models and row["dataset_identity"] == digests[name]:
            yield row


def cases(run):
    root = RESULTS / run["run"] / "samples"
    result = {}
    for step in range(1, run["num_steps"] + 1):
        for case in json.loads((root / f"benchmark_step_{step:06d}.json").read_text())["cases"]:
            if case["id"] in result:
                raise ValueError("Duplicate case in " + run["run"])
            result[case["id"]] = case
    if len(result) != data.SIZE:
        raise ValueError("Incomplete run " + run["run"])
    return result


def report(digests, args, verified_runs=None):
    out = csv.writer(sys.stdout)
    runs = list(summaries(digests, args.model or MODELS)) if verified_runs is None else verified_runs
    selected = [r for r in runs if r["method"] in (args.method or METHODS)]
    if args.action == "gaps":
        from benchmark_eval import paired_gaps
        out.writerow(["benchmark", "method", "model", "run", "control", "metric", "matched_n",
                      "method_percent", "context_percent", "context_minus_method_pp"])
        for ctrl in runs:
            if ctrl["method"] != "edit_context":
                continue
            name = ctrl["native_comparison"]
            baseline = cases(ctrl)
            for r in selected:
                if (r["method"] == "edit_context" or r["model"] != ctrl["model"]
                        or r["native_comparison"] != name or r["seed"] != ctrl["seed"]):
                    continue
                for key, n, *rates in paired_gaps(name, cases(r), baseline):
                    out.writerow([name, r["method"], r["model"], r["run"], ctrl["run"], key, n,
                                  *("" if x is None else round(x, 4) for x in rates)])
        return
    out.writerow(["benchmark", "method", "model", "run", "group", "phase", "metric",
                  "accuracy_percent", "denominator", "eligible_tests", "scored_tests", "total_tests"])
    for row in selected:
        scores = row["benchmark_scores"]
        for group, block in [("all", scores), *scores["groups"].items()]:
            for phase in ("before", "after"):
                for key, v in block[phase].items():
                    rate = v["accuracy"]
                    out.writerow([row["native_comparison"], row["method"], row["model"], row["run"],
                                  group, phase, key, "" if rate is None else round(rate * 100, 4), v["n"],
                                  v.get("eligible_tests"), v.get("scored_tests"), v.get("total_tests")])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("build", "check", "plan", "launch", "report", "gaps"))
    parser.add_argument("--benchmark", action="append", choices=data.NAMES)
    parser.add_argument("--method", action="append", choices=METHODS)
    parser.add_argument("--model", action="append", choices=MODELS)
    args = parser.parse_args()
    digests = {}
    for name in args.benchmark or data.NAMES:
        sample, digest = data.prepare(name, args.action == "build")
        rows = sample["records"]
        digests[name] = digest
        if args.action not in ("report", "gaps"):
            groups = Counter(x["record"]["example_type"] if name == "RippleEdits"
                             else len(x["record"]["single_hops"]) for x in rows)
            print(name, f"{len(rows)}/{sample['eligible']} records", dict(groups),
                  sum(len(x["edits"]) for x in rows), "edits", digest, flush=True)
    if args.action in ("report", "gaps"):
        return report(digests, args)
    if args.action in ("build", "check"):
        return
    configs = json.loads(PROFILE.read_text())["configs"]
    jobs, blocked = {}, []
    for name, digest in digests.items():
        for method in args.method or METHODS:
            for model in args.model or MODELS:
                spec = name, method, model, digest
                run = validate(call(command(*spec)), *spec, configs)
                key = run["run_name"]
                if key in jobs:
                    raise SystemExit(f"Duplicate run name {key}")
                jobs[key] = spec
                problems = list(run.get("blockers") or [])
                if run.get("warning") or (RESULTS / key).exists():
                    problems.append(run.get("warning") or "Output directory already exists")
                print(name, key, " ".join(map(str, problems)) or "ready", flush=True)
                if problems:
                    blocked.append(key)
    print(len(jobs), "dashboard dry runs,", len(blocked), "blocked", flush=True)
    if blocked:
        raise SystemExit("Resolve the flagged runs or select a smaller set of new runs.")
    if args.action == "launch":
        for key, spec in jobs.items():
            result = call(command(*spec, dry=False))
            print(key, result["launch_id"], flush=True)


if __name__ == "__main__":
    main()
