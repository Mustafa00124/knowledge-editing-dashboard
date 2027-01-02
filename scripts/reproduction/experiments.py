"""Collect fresh DL-Edit answers through the project's dashboard.

Run `python scripts/reproduction/experiments.py --prepare` once in a clean
checkout before starting the dashboard. This materializes the four pinned
inputs and applies the Core 1 runner delta only to matching source versions.
The normal table-reproduction command never runs this step.

New collections are independent dashboard trials. They include diagnostic
questions just like the original runs. The paper only analyses the matched,
unhinted responses and uses reviewed labels. New generations need new grading.
"""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).resolve().parent / "data"
INPUTS = (
    "datasets/SidReasoning1/records.json",
    "results/main/dl_edit_paired/expansion_screen/core1_strict.json",
    "datasets/SidReasoning1/chains.json",
    "datasets/SidPaired/core1_subjects.json",
)
PREPARE = "python scripts/reproduction/experiments.py --prepare"


def _read(name):
    return json.loads((DATA / name).read_bytes())


def _digest(blobs):
    # Same byte stream as experiments/run_experiment/core1_smoke.sources.
    return hashlib.sha256(b"core1-hints-v1\0" + b"".join(blobs)).hexdigest()


def _check_files(prepare=False):
    pins = _read("launch_pins.json")
    need_patch = []
    for name, expected in pins["expected"].items():
        path = ROOT / name
        actual = hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None
        if actual == expected:
            continue
        if name not in pins["base"] or actual != pins["base"][name]:
            raise SystemExit(f"Unrecognized version of {name}. Use a clean checkout for experiments.")
        need_patch.append(name)
    if not prepare:
        if need_patch or any(not (ROOT / p).is_file() for p in INPUTS):
            raise SystemExit(f"Run `{PREPARE}` before starting the dashboard.")
        if _digest((ROOT / p).read_bytes() for p in INPUTS) != _read("plan.json")["dataset"]:
            raise SystemExit("Local Core 1 inputs differ from the paper. Use a clean checkout.")
        return

    with ZipFile(DATA / "core1-inputs.zip") as archive:
        inputs = {ROOT / name: archive.read(name) for name in INPUTS}
    if _digest(inputs.values()) != _read("plan.json")["dataset"]:
        raise SystemExit("Bundled inputs do not match the pinned dataset hash.")
    for path, content in inputs.items():
        if not path.resolve().is_relative_to(ROOT) or (path.exists() and path.read_bytes() != content):
            raise SystemExit(f"Refusing to overwrite {path}. Prepare a clean checkout instead.")
    if need_patch:
        patch = DATA / "core1-runner.patch"
        if hashlib.sha256(patch.read_bytes()).hexdigest() != pins["patch_sha256"]:
            raise SystemExit("Core 1 runner patch checksum mismatch.")
        subprocess.run(["git", "apply", *("--include=" + p for p in need_patch), str(patch)],
                       check=True, cwd=ROOT)
    for path, content in inputs.items():
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as out:
                out.write(content)
    _check_files()
    print("Verified the Core 1 runner, hyperparameters and four benchmark inputs.")


def _jobs(suite, plan):
    if suite == "tuning":
        if len(plan["runs"]) != 274 or plan["edits"] != 42:
            raise SystemExit("Incomplete tuning plan.")
        for row in plan["runs"]:
            yield suite, row["method"], row["model"], "choice", row["config"], row
        return

    current = {name: item["config"] for name, item in _read("best.json")["configs"].items()}
    # The search centres are the earlier run's approved configurations.
    earlier = {row["method"] + "|" + row["model"]: row["config"] for row in plan["runs"]
               if row["setting"] == "current" and row["method"] != "lti"}
    if len(current) != 18 or len(earlier) != 15:
        raise SystemExit("Incomplete DL-Edit configuration matrix.")
    for run, matrix in (("current", current), ("earlier", earlier)):
        if suite in (run, "both"):
            for name, cfg in sorted(matrix.items()):
                editor, lm = name.split("|")
                for fmt in ("choice", "open"):
                    yield run, editor, lm, fmt, cfg, None


def _commands(suite, method, model, edit_format):
    plan = _read("plan.json")
    if suite == "tuning" and edit_format == "open":
        raise SystemExit("Only multiple-choice edits were used in tuning.")
    for run, editor, lm, fmt, cfg, candidate in _jobs(suite, plan):
        if (method and method != editor) or (model and model != lm) or (edit_format and fmt != edit_format):
            continue
        label = f"DL-Edit reproduction {run} {editor} {lm} {fmt}"
        if candidate:
            label += f" {candidate['setting']} {candidate['value']}".rstrip()
            note = "Repeat 42 edits on the 18 pinned tuning records using a frozen candidate."
            experiment, flag = "dl_edit_tuning", "--core1_tune"
            key = (run, candidate)
        else:
            note = "Repeat 490 independent edits using the paper's frozen configuration."
            experiment, flag = "dl_edit_best", "--core1_best"
            key = (run, editor, lm, fmt)
        extra = ["--core1_collect", fmt, flag, "--expected_dataset_hash", plan["dataset"],
                 "--seed", "0", "--seed_policy", "legacy"]
        if editor in ("ft", "lora"):
            extra += ["--lr", str(cfg["lr"]), "--num_steps", str(cfg["num_steps"])]
        for param, value in sorted(cfg.items()):
            extra += ["--hparam", param + "=" + json.dumps(value, separators=(",", ":"))]
        # Each dashboard trial gets its own timestamped output root.
        cmd = [sys.executable, "scripts/dash.py", "--json", "launch", experiment, "--trial",
               "--label", label, "--note", note, "--dry-run", "--extra=" + shlex.join(extra),
               "--", "--method", editor, "--model", lm]
        yield cmd, extra, key


def _dashboard(cmd):
    result = subprocess.run(cmd, cwd=ROOT, stdout=subprocess.PIPE, text=True)
    if result.returncode:
        raise SystemExit("Dashboard request failed. See dashboard/README.md for setup.")
    return json.loads(result.stdout)


def compare_responses(folder, suite, editor, model, fmt):
    """Compare raw texts including whitespace, without reusing a previous judgment."""
    expected = {}
    for suffix in (".csv.gz", "-locality.csv.gz"):
        with gzip.open(DATA / (suite + suffix), "rt", newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                if (row["method"], row["model"], row["mode"]) == (editor, model, fmt):
                    key = row["rid"], row["arm"], row["kind"]
                    if key in expected:
                        raise ValueError(f"Duplicate reference output {key}")
                    expected[key] = row["response"], row["target"]
    total = len(expected)
    if total != 490 * 8:
        raise ValueError(f"Incomplete reference for {suite} {editor} {model} {fmt}")

    after = dict(direct="D", paraphrase="P", reasoning="R", near="N", far="F")
    mismatches = []
    for step in range(491):
        kinds = after if step else {"reasoning": "pR", "near": "pN", "far": "pF"}
        rows = json.loads((folder / f"core1_step_{step:06d}.json").read_bytes())
        for row in rows:
            if row["fmt"] != fmt or row["kind"] not in kinds:
                continue
            rid, arm, mode = row["id"].split("/")
            key = rid, arm, kinds[row["kind"]]
            if mode != fmt or key not in expected:
                raise ValueError(f"Unexpected or duplicate response {key} in step {step}")
            response, target = expected.pop(key)
            if row["target"] != target:
                raise ValueError(f"Reference target changed for {key} in step {step}")
            if row["response"] != response:
                mismatches.append("/".join(key))
    if expected:
        raise ValueError(f"Missing {len(expected)} responses in {folder}")
    print(f"{suite} {editor} {model} {fmt}  {total - len(mismatches)}/{total} exact response matches. "
          "This covers pre-edit reasoning and locality plus all five unhinted post-edit questions.", flush=True)
    if mismatches:
        print("Changed outputs require fresh grading before comparing scores. "
              f"Differences include {', '.join(mismatches[:5])}.", flush=True)
    return total - len(mismatches), total


def compare_tuning(folder, candidate):
    """Recompute the five tuning scores without picking a new main configuration."""
    from .tuning import _key
    from .tuning_audit import score_one

    with (DATA / "tuning_scores.csv").open(newline="") as source:
        reference, = (r for r in csv.DictReader(source) if _key(r) == _key(candidate))
    scores = score_one(folder)
    changes = [f"{name} {reference[name]} -> {v}" for name, v in scores.items()
               if float(reference[name]) != v]
    print("Tuning", *_key(candidate), " ".join(f"{k}={v:.6f}" for k, v in scores.items()))
    print("Changed scores: " + ", ".join(changes) if changes else "All five scores match.", flush=True)


def run_experiments(*, suite="current", method=None, model=None, edit_format=None,
                    submit=False, plan_only=False):
    """Validate the full request first, then submit and follow one trial at a time."""
    if submit and plan_only:
        raise SystemExit("Choose either an offline plan or submission.")
    if not plan_only:
        _check_files()
        if suite == "tuning":
            subset = json.loads((ROOT / "experiments/dl_edit_tuning/subset.json").read_bytes())
            if subset != _read("subset.json") or len(set(subset["records"])) != 18:
                raise SystemExit("Local tuning subset differs from the 18 paper records.")
    commands = list(_commands(suite, method, model, edit_format))
    if not commands:
        raise SystemExit("No matching experiments. The earlier run has no LTI results.")
    for cmd, extra, _ in commands:
        if plan_only:
            print(shlex.join(cmd))
            continue
        result = _dashboard(cmd)
        if not result.get("dry_run") or len(result.get("runs", [])) != 1:
            raise SystemExit("Expected one dashboard dry run per configuration.")
        run = result["runs"][0]
        print(run["run_name"], run["command"], flush=True)
        if result.get("blockers") or run.get("blockers") or run.get("warning"):
            raise SystemExit(result.get("blockers") or run.get("blockers") or run["warning"])
        resolved = shlex.split(run["command"])
        if resolved[-len(extra):] != extra or "--out_root" not in resolved:
            raise SystemExit("Unexpected dashboard trial arguments.")
        expected = dict(method=cmd[-3], model=cmd[-1], edit_mode="single", ds_size="full",
                        data_path=str(ROOT / INPUTS[0]), evaluation_modes="original")
        if any(run["params"].get(k) != v for k, v in expected.items()):
            raise SystemExit("Dashboard defaults differ from the paper's collection protocol.")
    if not submit:
        return
    for cmd, _, key in commands:
        cmd.remove("--dry-run")
        reply = _dashboard(cmd)
        launch = reply["launch_id"]
        print(f"Submitted {launch}  {reply['jobs'][0]['run_name']}", flush=True)
        status = [sys.executable, "scripts/dash.py", "status", launch]
        subprocess.run(status + ["--wait"], cwd=ROOT, check=True)
        detail = _dashboard(status[:2] + ["--json"] + status[2:])
        if detail["launch"]["states"] != {"COMPLETED": 1}:
            raise SystemExit(f"Check the status of launch {launch} before continuing.")
        job = next(j for j in detail["runs"] if j["state"] == "COMPLETED")
        folder = Path(job["out_root"]) / "runs" / job["run"] / "samples"
        print("Raw responses:", folder, flush=True)
        if key[0] == "tuning":
            compare_tuning(folder, key[1])
        else:
            compare_responses(folder, *key)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true", required=True)
    parser.parse_args()
    _check_files(prepare=True)
