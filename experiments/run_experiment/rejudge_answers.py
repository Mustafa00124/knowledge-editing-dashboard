"""Re-run the judge's answer pass on finished Sid's Dataset runs, from the
answers they saved, and rebuild every score that comes from it. Used when the
answer rubric changes (sid-judge-v3 -> v4, bug 20). Nothing is generated again
and no edit is redone.

    python rejudge_answers.py --records <dataset dir> <run_dir> [<run_dir> ...]
    python rejudge_answers.py --records <dataset dir> --list runs.txt

--records is the record folder the runs were made with (it must still hold
the same records: query keys, operations and question metadata are read from
it, as at run time). By default datasets/SidsDataset/dev of this checkout.

Per run:
- the original files are first copied to <run_dir>/judge_v3_backup/
  (summary.json, checkpoints.jsonl, samples/), once; restore by copying back;
- every answer verdict is redone with the current rubric. Locality and form
  verdicts are reused from the saved files (their rubrics did not change); a
  missing one is judged;
- scores are rebuilt by sid_evaluation.finalize, the code a normal run uses
  (samples' metrics, checkpoints.jsonl, summary.json's evaluations.sid and
  headline fields, group_results);
- a run already judged with the current rubric is skipped.

Answer verdicts are cached across the runs of one call (the judge is greedy,
so the same question, candidates, order and response give the same verdict),
which makes re-judging a whole sweep much cheaper than judging it was.
"""
import argparse
import json
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import sid_evaluation as SE  # noqa: E402
import sids_requests  # noqa: E402

J = SE.J
BACKUP = "judge_v3_backup"
DEFAULT_RECORDS = os.path.join(SE.PROJECT_ROOT, "datasets", "SidsDataset", "dev")


class ReuseJudge:
    """Answers go to the real judge (cached across runs); locality and form
    verdicts come from the run's saved files when present."""

    def __init__(self, judge):
        self.judge = judge
        self.answer_cache = {}
        self.locality, self.form = {}, {}
        self.calls = {"answer_model": 0, "answer_cached": 0, "locality_judged": 0, "form_judged": 0}

    def load_saved(self, payloads):
        self.locality, self.form = {}, {}
        base = {}
        for p in payloads:
            if p["step"] == 0:
                for e in p["records"]:
                    for k, a in e["queries"].items():
                        base[(e["record_id"], k)] = a.get("response")
        for p in payloads:
            for e in p["records"]:
                for k, a in e["queries"].items():
                    v, f = a.get("verdict"), a.get("form")
                    if f and isinstance(a.get("response"), str):
                        self.form[(a.get("question"), a["response"])] = f
                    if v and a.get("query_type") in SE.AQ.LOCALITY and p["step"] != 0:
                        before = a.get("before", base.get((e["record_id"], k)))
                        self.locality[(a.get("question"), before, a.get("response"))] = v

    def label_answers(self, items, salt=""):
        keys = [(json.dumps(q, sort_keys=True, ensure_ascii=False), r, salt) for q, r in items]
        first = {}
        for i, k in enumerate(keys):
            if k not in self.answer_cache:
                first.setdefault(k, i)
        todo_unique = list(first)
        if todo_unique:
            by_key = {k: items[i] for k, i in first.items()}
            got = self.judge.label_answers([by_key[k] for k in todo_unique], salt=salt)
            self.answer_cache.update(zip(todo_unique, got))
        self.calls["answer_model"] += len(todo_unique)
        self.calls["answer_cached"] += len(items) - len(todo_unique)
        return [dict(self.answer_cache[k]) for k in keys]

    def label_locality(self, items):
        out, missing = [None] * len(items), []
        for i, key in enumerate(items):
            if key in self.locality:
                out[i] = dict(self.locality[key])
            else:
                missing.append(i)
        if missing:
            for i, v in zip(missing, self.judge.label_locality([items[i] for i in missing])):
                out[i] = v
        self.calls["locality_judged"] += len(missing)
        return out

    def label_form(self, items):
        out, missing = [None] * len(items), []
        for i, key in enumerate(items):
            if key in self.form:
                out[i] = dict(self.form[key])
            else:
                missing.append(i)
        if missing:
            for i, v in zip(missing, self.judge.label_form([items[i] for i in missing])):
                out[i] = v
        self.calls["form_judged"] += len(missing)
        return out


def backup(run_dir):
    dest = os.path.join(run_dir, BACKUP)
    if os.path.exists(os.path.join(dest, "summary.json")):
        return
    tmp = dest + ".partial"
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(tmp)
    for name in ("summary.json", "checkpoints.jsonl"):
        shutil.copy2(os.path.join(run_dir, name), os.path.join(tmp, name))
    shutil.copytree(os.path.join(run_dir, "samples"), os.path.join(tmp, "samples"))
    os.replace(tmp, dest)


def rejudge(run_dir, judge, records):
    summary_path = os.path.join(run_dir, "summary.json")
    with open(summary_path) as f:
        summary = json.load(f)
    info = summary.get("sid_evaluation") or {}
    if info.get("rubric") == J.RUBRIC_VERSION:
        return "already current"
    if not (summary.get("evaluations") or {}).get("sid"):
        return "no sid evaluation"
    samples = os.path.join(run_dir, "samples")
    paths = sorted(os.path.join(samples, f) for f in os.listdir(samples)
                   if f.startswith(SE.SAMPLE_PREFIX) and f.endswith(".json"))
    payloads = []
    for p in paths:
        with open(p) as f:
            payloads.append(json.load(f))
    ids = {e["record_id"] for p in payloads for e in p["records"]}
    missing = ids - set(records)
    if missing:
        return f"ERROR records not found in --records: {sorted(missing)[:3]}"
    old = summary["evaluations"]["sid"]
    backup(run_dir)
    judge.load_saved(payloads)
    before_calls = dict(judge.calls)
    ckpt_path = os.path.join(run_dir, "checkpoints.jsonl")
    with open(ckpt_path) as f:
        old_rows = [json.loads(line) for line in f if line.strip()]
    # group_results hold copies of checkpoint rows' sid blocks: match them by content, before finalize rewrites them.
    step_of = {json.dumps(r.get("evaluations", {}).get("sid"), sort_keys=True): r["step"]
               for r in old_rows if r.get("evaluations", {}).get("sid")}
    final, new_info = SE.finalize(run_dir, ckpt_path, {i: records[i] for i in ids}, judge,
                                  salt=summary["model"], grouped=bool(summary.get("edit_mode")), judge_check=False)
    with open(ckpt_path) as f:
        by_step = {r["step"]: r for r in map(json.loads, filter(str.strip, f))}
    for group in summary.get("group_results") or []:
        sid = group.get("evaluations", {}).get("sid")
        step = step_of.get(json.dumps(sid, sort_keys=True)) if sid else None
        if step in by_step:
            group["evaluations"]["sid"] = by_step[step]["evaluations"]["sid"]
    summary.setdefault("evaluations", {})["sid"] = final
    if summary.get("headline_evaluation", "sid") == "sid":
        summary.update({k: final[k] for k in ("edit_succ", "portability", "locality", "fluency")})
    calls = {k: judge.calls[k] - before_calls[k] for k in judge.calls}
    summary["sid_evaluation"] = {**info, **new_info, "judge_sec": info.get("judge_sec"),
                                 "answer_rejudged_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
                                 "rejudge_calls": calls, "previous_rubric": info.get("rubric")}
    tmp = summary_path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(summary, f, indent=2)
    os.replace(tmp, summary_path)
    rw = lambda e: ((e.get("metrics") or {}).get("rewrite") or {}).get("score")
    return f"rewrite {rw(old)} -> {rw(final)}, calls {calls}"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("run_dirs", nargs="*")
    ap.add_argument("--list", help="file with one run directory per line")
    ap.add_argument("--records", default=DEFAULT_RECORDS)
    ap.add_argument("--judge_path", default=SE.JUDGE_PATH)
    ap.add_argument("--batch_size", type=int, default=SE.JUDGE_BATCH_SIZE)
    args = ap.parse_args()
    run_dirs = list(args.run_dirs)
    if args.list:
        with open(args.list) as f:
            run_dirs += [line.strip() for line in f if line.strip()]
    records = {r["id"]: r for r in sids_requests.load_records(args.records)}
    import torch
    device = "cuda" if torch.cuda.is_available() else "cpu"
    judge = ReuseJudge(J.LocalJudge(args.judge_path, device=device, batch_size=args.batch_size))
    check = J.self_check(judge.judge)
    print(f"judge {J.RUBRIC_VERSION} on {device}: self-check {check['agree']}/{check['total']}", flush=True)
    for m in check["misses"]:
        print("  miss:", json.dumps(m, ensure_ascii=False)[:300], flush=True)
    t0 = time.time()
    for i, run_dir in enumerate(run_dirs, 1):
        try:
            result = rejudge(run_dir, judge, records)
        except Exception as exc:  # keep going; report at the end of the line
            result = f"ERROR {type(exc).__name__}: {exc}"
        print(f"[{i}/{len(run_dirs)} {time.time() - t0:.0f}s] {run_dir}: {result}", flush=True)
    print(f"done in {time.time() - t0:.0f}s; answer verdicts from the model {judge.calls['answer_model']}, "
          f"from the cache {judge.calls['answer_cached']}", flush=True)


if __name__ == "__main__":
    main()
