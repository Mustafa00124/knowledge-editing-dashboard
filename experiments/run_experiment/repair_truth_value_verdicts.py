"""Repair bare-entity true/false judgments from saved answers, without a model.

Dry-run by default. --apply backs up affected runs, replaces fragment verdicts
and rebuilds samples, checkpoints and summary metrics through sid_evaluation.
Only completed runs with summary.json should be supplied; do not use live runs.

    python repair_truth_value_verdicts.py --list runs.txt
    python repair_truth_value_verdicts.py --list runs.txt --apply --report audit.json
"""
import argparse
import glob
import json
import os
import shutil
import time
from pathlib import Path

import sid_evaluation as SE
import sids_requests
from rejudge_answers import ReuseJudge

BACKUP = "truth_value_fragments_v1_backup"


def payloads_for(run_dir):
    paths = sorted(glob.glob(os.path.join(run_dir, "samples", "sid_step_*.json")))
    return paths, [json.loads(Path(p).read_text()) for p in paths]


def corrected_verdict(query, answer):
    """Repair invented truth values; preserve already-failing/unclear labels."""
    old = answer.get("verdict") or {}
    if old.get("label") in {"ORIGINAL", "NEW", "WORLD"}:
        return SE.J.truth_value_fragment_label(query, answer.get("response")) or old
    return old


def corrections(payloads):
    out = []
    for payload in payloads:
        for entry in payload["records"]:
            for key, answer in entry["queries"].items():
                expected = answer.get("expected") or {}
                query = {"prompt": answer.get("question", ""), **expected}
                old = answer.get("verdict") or {}
                fixed = corrected_verdict(query, answer)
                if old.get("label") != fixed.get("label"):
                    out.append({"step": payload["step"], "record_id": entry["record_id"], "key": key,
                                "question": query["prompt"], "response": answer.get("response"),
                                "old_verdict": old, "new_verdict": fixed, "old_score": answer.get("score")})
    return out


class SavedJudge(ReuseJudge):
    """Use saved verdicts, applying the deterministic repair to answer jobs.

    Missing jobs are errors: maintenance must never silently launch inference
    or rebuild results from different questions than the run actually asked.
    """
    def __init__(self, payloads, records, salt):
        super().__init__(None)
        self.load_saved(payloads)
        self.answers = {}
        for payload in payloads:
            for entry in payload["records"]:
                for q in SE.record_queries(records[entry["record_id"]]):
                    answer = entry["queries"].get(q["key"])
                    if answer is None:
                        continue
                    if answer.get("question") != q["question"]:
                        raise ValueError(f"record question changed: {entry['record_id']} {q['key']}")
                    if q["rule"] == "locality":
                        continue
                    query = SE.judge_query(q)
                    old_expected = answer.get("expected") or {}
                    if any(old_expected.get(k) != v for k, v in query.items() if k != "prompt"):
                        raise ValueError(f"record candidates changed: {entry['record_id']} {q['key']}")
                    key = (json.dumps(query, sort_keys=True, ensure_ascii=False), answer["response"], salt)
                    verdict = corrected_verdict(query, answer)
                    if key in self.answers and self.answers[key] != verdict:
                        raise ValueError("conflicting saved verdicts for identical question/response")
                    self.answers[key] = verdict

    def label_answers(self, items, salt=""):
        return [dict(self.answers[(json.dumps(q, sort_keys=True, ensure_ascii=False), response, salt)])
                for q, response in items]

    def label_locality(self, items):
        return [dict(self.locality[key]) for key in items]

    def label_form(self, items):
        return [dict(self.form[key]) for key in items]


def repair(run_dir, records, apply=False):
    summary_path = os.path.join(run_dir, "summary.json")
    summary = json.loads(Path(summary_path).read_text())
    paths, payloads = payloads_for(run_dir)
    changes = corrections(payloads)
    result = {"run_dir": run_dir, "changes": changes, "applied": False}
    if not changes:
        return result
    judge = SavedJudge(payloads, records, summary["model"])
    # Exercise every saved lookup before any file is changed. This catches
    # missing form/locality verdicts or stale record metadata in dry runs too.
    SE.judge_steps(payloads, records, judge, salt=summary["model"])
    if not apply:
        return result
    dest = os.path.join(run_dir, BACKUP)
    if os.path.exists(dest):
        raise ValueError("backup already exists for a run still requiring repair")
    tmp = dest + ".partial"
    os.makedirs(tmp)
    for name in ("summary.json", "checkpoints.jsonl"):
        shutil.copy2(os.path.join(run_dir, name), os.path.join(tmp, name))
    shutil.copytree(os.path.join(run_dir, "samples"), os.path.join(tmp, "samples"))
    os.replace(tmp, dest)
    ckpt = os.path.join(run_dir, "checkpoints.jsonl")
    old_rows = [json.loads(line) for line in Path(ckpt).read_text().splitlines() if line.strip()]
    # Group order and checkpoints identify groups even when two groups had
    # identical metrics (matching only metric contents would lose that).
    steps = [r["step"] for r in old_rows if r["step"] != 0]
    groups = summary.get("group_results") or []
    if groups and len(groups) != len(steps):
        raise ValueError("group/checkpoint count differs")
    final, info = SE.finalize(run_dir, ckpt, records, judge, salt=summary["model"],
                              grouped=bool(summary.get("edit_mode")), judge_check=False)
    by_step = {r["step"]: r for r in map(json.loads, filter(str.strip, Path(ckpt).read_text().splitlines()))}
    for group, step in zip(groups, steps):
        sid = by_step[step]["evaluations"]["sid"]
        group.setdefault("evaluations", {})["sid"] = sid
        for key in ("edit_succ", "portability", "locality", "fluency", "well_formed"):
            if key in group:
                group[key] = sid[key]
    old_sid = summary["evaluations"]["sid"]
    result["before"] = old_sid["metrics"]["logical_consistency"]["score"]
    result["after"] = final["metrics"]["logical_consistency"]["score"]
    summary["evaluations"]["sid"] = final
    if summary.get("headline_evaluation", "sid") == "sid":
        summary.update({k: final[k] for k in ("edit_succ", "portability", "locality", "fluency", "well_formed")})
    summary.setdefault("sid_evaluation", {}).update(
        truth_value_rule=SE.J.TRUTH_VALUE_RULE_VERSION,
        truth_value_repaired_at=time.strftime("%Y-%m-%dT%H:%M:%S"),
        truth_value_repairs=len(changes), truth_value_backup=BACKUP)
    with open(os.path.join(dest, "corrections.json"), "w") as f:
        json.dump(changes, f, indent=2, ensure_ascii=False)
    tmp_summary = summary_path + ".truth_value.tmp"
    with open(tmp_summary, "w") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    os.replace(tmp_summary, summary_path)
    result["applied"] = True
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("run_dirs", nargs="*")
    p.add_argument("--list")
    p.add_argument("--records", default=os.path.join(SE.PROJECT_ROOT, "datasets", "SidsDataset", "dev"))
    p.add_argument("--apply", action="store_true")
    p.add_argument("--report", required=True)
    args = p.parse_args()
    dirs = args.run_dirs + ([line.strip() for line in Path(args.list).read_text().splitlines() if line.strip()] if args.list else [])
    records = {r["id"]: r for r in sids_requests.load_records(args.records)}
    report = []
    for index, run_dir in enumerate(dirs, 1):
        try:
            row = repair(run_dir, records, args.apply)
        except Exception as exc:
            row = {"run_dir": run_dir, "error": f"{type(exc).__name__}: {exc}"}
        report.append(row)
        if row.get("changes") or row.get("error"):
            print(f"{index}/{len(dirs)}: {run_dir}: {row.get('error') or str(len(row['changes'])) + ' corrections'}", flush=True)
    with open(args.report, "w") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(f"Checked {len(report)} runs; corrections {sum(len(r.get('changes', [])) for r in report)}; "
          f"errors {sum('error' in r for r in report)}", flush=True)
    if any("error" in r for r in report):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
