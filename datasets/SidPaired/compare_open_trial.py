"""Compare a targeted Core 1 open trial with the original audit, including regressions."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from report import MODELS, ROOT, load, read


def rows_for(model, suffix):
    folder = ROOT / "results/model_audit/runs" / f"{model}_x{suffix}" / "dl_edit_core_1"
    summary = read(folder / "summary.json")
    rows = [json.loads(line) for line in (folder / "responses.jsonl").read_text().splitlines()]
    assert len(rows) == summary["unique_prompts"]
    return summary, {tuple(u): r for r in rows if r["format"] == "open" for u in r["uses"]}


def compare(batch, suffix, baseline):
    folder = Path(__file__).resolve().parent / "open_trials" / batch
    meta = read(folder / "SOURCE.json")
    _, _, scores = load(1, baseline)
    keys = [(p + "-revision", k, t) for p, k in meta["links"] for t in ("direct", "paraphrase")]
    details, summary = [], []
    for m in MODELS:
        old, before = rows_for(m, baseline)
        new, after = rows_for(m, suffix)
        assert new["open_trial_from"] == old["dataset_sha256"] == meta["source_sha256"]
        assert new["dataset_sha256"] == meta["files"][0]["sha256"]
        assert new["grading_sha256"] == meta["files"][1]["sha256"]
        assert all(
            new[k] == old[k]
            for k in ("model", "backend", "instruction", "chat_shots", "judge", "rubric")
        )
        assert set(after) == set(keys) and new["unique_prompts"] == len(keys)
        for pair, arm in meta["links"]:
            rid = pair + "-revision"
            marks = []
            for kind in ("direct", "paraphrase"):
                key = rid, arm, kind
                a, b = before[key], after[key]
                for field in ("original_answer", "original_accept", "grading_hint", "insufficient"):
                    assert a.get(field) == b.get(field)
                x, y = scores[m, "open", rid, arm, kind], b["score"]
                assert x is not None and y is not None, (m, key)
                marks.append((x, y))
                details.append(
                    dict(
                        pair=pair,
                        arm=arm,
                        model=m,
                        kind=kind,
                        expected=b["original_answer"],
                        old_prompt=a["prompt"],
                        old_response=a["response"],
                        old_score=x,
                        old_reason=a["reason"],
                        new_prompt=b["prompt"],
                        new_response=b["response"],
                        new_score=y,
                        new_reason=b["reason"],
                    )
                )
            x, y = map(max, zip(*marks))
            summary.append(dict(pair=pair, arm=arm, model=m, old_known=x, new_known=y))
    for name, rows in [("links", summary), ("prompts", details)]:
        with (folder / f"{suffix}_{name}.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        for model in (*MODELS, "all"):
            print(
                name,
                model,
                Counter(
                    (r.get("old_known", r.get("old_score")), r.get("new_known", r.get("new_score")))
                    for r in rows
                    if model in (r["model"], "all")
                ),
            )
    for pair, arm in meta["links"]:
        group = [r for r in summary if (r["pair"], r["arm"]) == (pair, arm)]
        print(pair, arm, *[str(r["old_known"]) + "→" + str(r["new_known"]) for r in group])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch")
    parser.add_argument("suffix")
    parser.add_argument("--baseline", default="8f1d7a")
    args = parser.parse_args()
    compare(args.batch, args.suffix, args.baseline)
