"""Check the dashboard panel in launches.jsonl and export verified scores and timings."""
import argparse
from collections import Counter
from contextlib import redirect_stdout
import csv
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import time
import re
import traceback

import benchmark_comparison as panel
import benchmark_eval
import dash


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def replace(path, writer):
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", newline="") as f:
        writer(f)
    tmp.replace(path)


def load_entries(folder):
    latest = {}
    for entry in map(json.loads, (folder / "launches.jsonl").read_text().splitlines()):
        key = (entry["benchmark"], entry["method"], entry["model"])
        if (key[0] not in panel.data.NAMES or key[1] not in panel.METHODS or key[2] not in panel.MODELS
                or Path(entry["run"]).name != entry["run"]):
            raise ValueError(f"Unexpected manifest entry {key}")
        if key in latest and entry.get("retry_of") != latest[key]["launch"]:
            raise ValueError(f"Duplicate job {key}")
        latest[key] = entry
    if not latest:
        raise ValueError("Empty manifest")
    return list(latest.values())


def retry(folder, job):
    """One clean retry using the same SID profile. Never overwrite an earlier attempt."""
    spec = job["benchmark"], job["method"], job["model"], job["digest"]
    if panel.data.prepare(spec[0], False)[1] != spec[-1]:
        raise ValueError("Sample changed")
    def command(dry):
        cmd = panel.command(*spec, dry=dry)
        cmd.insert(cmd.index("--"), "--extra=--comparison_attempt 1")
        return cmd
    configs = json.loads(panel.PROFILE.read_text())["configs"]
    plan = panel.validate(panel.call(command(True)), *spec, configs)
    if plan.get("warning") or plan.get("blockers") or (panel.RESULTS / plan["run_name"]).exists():
        raise ValueError("Blocked retry or existing output")
    if plan["run_name"] == job["run"]:
        raise ValueError("Retry name collision")
    # An interrupted submit requires reconciliation, never a blind second POST.
    marker = folder / ("retry-" + job["launch"] + ".json")
    with marker.open("x") as f:
        json.dump({"planned": plan["run_name"], "at": now()}, f)
    submitted = now()
    result = panel.call(command(False))
    new, = result["jobs"]
    entry = dict(job, launch=result["launch_id"], job=new["job_id"], submitted=submitted,
                 run=new["run_name"], retry_of=job["launch"])
    with (folder / "launches.jsonl").open("a") as f:
        f.write(json.dumps(entry) + "\n")
    print(now(), "Retry", job["launch"], "as", entry["launch"], flush=True)
    return entry


def baseline(path, sample):
    trace = json.loads(path.read_bytes())
    cases = trace["cases"]
    ids = {r["id"] for r in sample["records"]}
    if (trace["step"] != 0 or trace["benchmark"] != sample["benchmark"] or len(cases) != 100
            or {c["id"] for c in cases} != ids):
        raise ValueError("Pre-edit trace differs from the pinned sample")
    if not all(c["trace"] for c in cases) or not any(
            t["continuation"].strip() for c in cases for t in c["trace"]):
        raise ValueError("Missing pre-edit completions")
    if benchmark_eval.aggregate(sample["benchmark"], cases) != trace["scores"]:
        raise ValueError("Pre-edit aggregates differ from the saved trace")
    return cases


def verify(job, sample):
    name = job["benchmark"]
    root = panel.RESULTS / job["run"]
    summary = json.loads((root / "summary.json").read_bytes())
    fields = dict(run=job["run"], model=job["model"], method=job["method"], seed=0,
                  native_comparison=name, dataset_identity=job["digest"],
                  num_steps=1 if job["method"] == "edit_context" else len(sample["records"]))
    for k, v in fields.items():
        if summary[k] != v:
            raise ValueError(f"Wrong {k} in {job['run']}")
    expected = {r["id"] for r in sample["records"]}
    before = baseline(root / "samples/benchmark_step_000000.json", sample)
    after = panel.cases(summary)
    if set(after) != expected:
        raise ValueError("Incomplete post-edit case coverage")
    if not all(row["trace"] for row in after.values()) or not any(
            t["continuation"].strip() for row in after.values() for t in row["trace"]):
        raise ValueError("Missing post-edit completions")
    check = benchmark_eval.Evaluator(sample, job["method"] == "edit_context", root / "samples")
    check.before = {c["id"]: c for c in before}
    check.after = after
    if check.summary() != summary["benchmark_scores"]:
        raise ValueError("Recomputed metrics differ from summary")
    for phase in ("before", "after"):
        scores = summary["benchmark_scores"][phase]
        expected_counts = (dict(edit_wise=190, instance_wise=100, standard=100, cot=100)
                           if name == "MQuAKE" else dict(edit_success=100))
        for k, v in expected_counts.items():
            if scores[k]["n"] != v:
                raise ValueError(f"Wrong denominator for {phase} {k}")
    return summary


def alias_tests(sample, before, after):
    """Re-score the same alias prompt with the old target where one exists."""
    result = {}
    for row in sample["records"]:
        rid = row["id"]
        original = row["edits"][0]["ground_truth"]
        references = [original, *row["aliases"]["old"]] if original else []
        tests = row["record"]["Subject_Aliasing"]
        comparisons = before[rid]["axes"]["Subject_Aliasing"]
        if len(tests) != len(comparisons):
            raise ValueError("Alias test count mismatch")
        for i, test in enumerate(tests):
            if test["condition_queries"] != test["test_queries"] or len(test["test_queries"]) != 1:
                raise ValueError("The alias diagnostic requires a single repeated query")
            current = comparisons[i]
            old_hit = benchmark_eval.score(current["checks"][0]["answer"], references, "ripple")
            passed = None
            if after is not None and after[rid]["direct"]["correct"]:
                passed = after[rid]["axes"]["Subject_Aliasing"][i]["passed"]
            result[rid, i] = (current["eligible"], old_hit, passed)
    return result


def alias_report(folder, entries, summaries):
    """Export a sensitivity check without changing the released eligibility gate."""
    completed = {s["run"]: s for s in summaries}
    controls, jobs = {}, []
    for job in entries:
        if job["benchmark"] != "RippleEdits":
            continue
        path = panel.RESULTS / job["run"] / "samples/benchmark_step_000000.json"
        if not path.is_file():
            continue
        sample = panel.data.load_sample(panel.data.DATA / "RippleEdits" / panel.data.FILENAME, job["digest"])
        try:
            before = {c["id"]: c for c in baseline(path, sample)}
        except (ValueError, KeyError, OSError):
            # Running jobs may still be writing the first trace.
            continue
        summary = completed.get(job["run"])
        tests = alias_tests(sample, before, panel.cases(summary) if summary else None)
        jobs.append((job, tests))
        if job["method"] == "edit_context" and summary:
            controls[job["model"]] = tests

    def macro(pairs):
        by_id = {}
        for (rid, i), value in pairs:
            by_id.setdefault(rid, []).append(value)
        pct = (round(100 * sum(sum(v)/len(v) for v in by_id.values()) / len(by_id), 4)
               if by_id else "")
        return len(by_id), pct

    def write(f):
        w = csv.writer(f)
        w.writerow(["run", "model", "method", "verified", "tests", "released_pre_pass", "old_key_available",
                    "old_pre_pass", "scored_tests", "scored_records", "alias_percent",
                    "paired_records", "paired_method_percent", "paired_context_percent", "context_minus_method_pp"])
        for job, tests in jobs:
            controller = controls.get(job["model"]) if job["method"] != "edit_context" else None
            usable = [(k, v[2]) for k, v in tests.items() if v[1] and v[2] is not None]
            paired = [(k, v) for k, v in usable if controller and controller[k][1] and controller[k][2] is not None]
            n, method = macro(paired)
            _, control = macro([(k, controller[k][2]) for k, _ in paired])
            complete = job["run"] in completed
            w.writerow([job["run"], job["model"], job["method"], complete, len(tests),
                        sum(x[0] for x in tests.values()), sum(x[1] is not None for x in tests.values()),
                        sum(x[1] is True for x in tests.values()),
                        *([len(usable), *macro(usable), n, method, control, round(control-method, 4) if n else ""]
                          if complete else [""] * 7)])
    replace(folder / "alias_original.csv", write)


def export(folder, entries, summaries):
    # Limit the existing reporting code to this panel's verified results.
    args = argparse.Namespace(model=None, method=None)
    digests = {j["benchmark"]: j["digest"] for j in entries}
    for action in ("report", "gaps"):
        args.action = action
        def write(f):
            with redirect_stdout(f):
                panel.report(digests, args, verified_runs=summaries)
        replace(folder / ("scores.csv" if action == "report" else "gaps.csv"), write)
    alias_report(folder, entries, summaries)


def check(folder, allow_retry):
    entries = load_entries(folder)
    active = {b["id"]: b for b in dash.call("GET", "/launches", query={"investigation":"main", "limit":250})}
    samples, rows, summaries = {}, [], []
    for j in entries:
        launch = active.get(j["launch"])
        if launch is None:
            launch = dash.call("GET", "/launches/" + j["launch"])["launch"]
        if launch["runs"] != 1 or launch["launched_by"] != "agent" or launch["experiment_type"] != "run_experiment":
            raise ValueError("Unexpected dashboard owner or launch type")
        state, = launch["states"]
        info = dict(benchmark=j["benchmark"], model=j["model"], method=j["method"], launch=j["launch"],
                    run=j["run"], state=state, submitted=j["submitted"], started="", finished="",
                    queue_s="", wall_s="", editing_s="", evaluation_s="", after_load_s="", running_s="", baseline_cases=0, steps_saved=0, issue="")
        root = panel.RESULTS / j["run"]
        try:
            if state in ("COMPLETED", "RUNNING") and j["benchmark"] not in samples:
                samples[j["benchmark"]] = panel.data.load_sample(
                    panel.data.DATA / j["benchmark"] / panel.data.FILENAME, j["digest"])
            if state == "COMPLETED":
                summary = verify(j, samples[j["benchmark"]])
                start, end = [datetime.fromisoformat(summary[k]) for k in ("started_at", "finished_at")]
                info.update(started=start.isoformat(), finished=end.isoformat(),
                            queue_s=round((start - datetime.fromisoformat(j["submitted"])).total_seconds(), 1),
                            wall_s=(end - start).total_seconds(), editing_s=summary["edit_sec"],
                            evaluation_s=summary["eval_sec"], after_load_s=summary["total_sec"],
                            baseline_cases=100, steps_saved=summary["num_steps"], state="VERIFIED")
                summaries.append(summary)
            elif state == "RUNNING":
                metadata = root / "hparams.yaml"
                if metadata.is_file():
                    stamp = re.search(r"^started_at: (.+)$", metadata.read_text(), re.MULTILINE)
                    if stamp:
                        start = datetime.fromisoformat(stamp[1].strip("'\""))
                        info.update(started=start.isoformat(),
                                    queue_s=round((start - datetime.fromisoformat(j["submitted"])).total_seconds(), 1),
                                    running_s=round((datetime.now(timezone.utc) - start).total_seconds()))
                trace = root / "samples/benchmark_step_000000.json"
                if trace.is_file():
                    info["baseline_cases"] = len(baseline(trace, samples[j["benchmark"]]))
                    info["steps_saved"] = len(list(trace.parent.glob("benchmark_step_*.json"))) - 1
            elif state in ("FAILED", "CANCELLED", "TIMEOUT", "NODE_FAIL", "BOOT_FAIL", "PREEMPTED", "OUT_OF_MEMORY"):
                details, = dash.call("GET", "/launches/" + j["launch"])["runs"]
                if details["run"] != j["run"] or details["job_id"] != j["job"] or details["state"] != state:
                    raise ValueError("Dashboard run changed")
                info["issue"] = (details.get("err_tail") or state)[-600:]
                if (allow_retry and state != "CANCELLED" and not j.get("retry_of")
                        and not (root / "summary.json").exists()):
                    replacement = retry(folder, j)
                    info.update(state="RETRIED", issue="New launch " + replacement["launch"])
        except Exception as exc:
            info.update(state="REVIEW", issue=str(exc))
            traceback.print_exc()
        rows.append(info)
    def timing(f):
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    replace(folder / "timings.csv", timing)
    status = {b: dict(Counter(r["state"] for r in rows if r["benchmark"] == b)) for b in sorted({j["benchmark"] for j in entries})}
    record = dict(at=now(), counts=status)
    for b in status:
        group = [r for r in rows if r["benchmark"] == b]
        done = [r for r in group if r["state"] == "VERIFIED"]
        if done:
            start = min(datetime.fromisoformat(r["started"]) for r in done)
            end = max(datetime.fromisoformat(r["finished"]) for r in done)
            record[b] = dict(verified=len(done), sum_wall_s=sum(r["wall_s"] for r in done),
                             first_start_to_last_finish_s=(end-start).total_seconds() if len(done)==len(group) else None)
    with (folder / "checks.jsonl").open("a") as f:
        f.write(json.dumps(record) + "\n")
    print(json.dumps(record), flush=True)
    export(folder, entries, summaries)
    return all(r["state"] in {"VERIFIED", "CANCELLED", "FAILED", "TIMEOUT", "NODE_FAIL", "BOOT_FAIL",
                               "PREEMPTED", "OUT_OF_MEMORY"} for r in rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--watch", action="store_true", help="Check every 30 minutes until terminal")
    parser.add_argument("--retry", action="store_true", help="Retry a failed job once without overwriting its output")
    args = parser.parse_args()
    with (args.folder / "poll.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        while True:
            t = time.monotonic()
            try:
                if check(args.folder, args.retry):
                    break
            except (Exception, SystemExit):
                if not args.watch:
                    raise
                traceback.print_exc()
            if not args.watch:
                break
            time.sleep(max(1, 1800 - (time.monotonic() - t)))
