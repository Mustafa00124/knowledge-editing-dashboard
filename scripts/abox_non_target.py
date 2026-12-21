"""Recompute ABox revision tuning scores from matched saved questions."""
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

import rank_methods as rm

METRIC = "non_target_record_mean_v1"
GROUP = dict(direct="rw", paraphrase="para", related="gen", derived="gen",
             cross_lingual="xl", propositional="prop")


def questions(records):
    out = {}
    for record in records:
        for key, q in record["queries"].items():
            kind = key.split("[")[0]
            if kind not in GROUP:
                continue
            if q["expected"]["rule"] != "new":
                raise ValueError(f"Expected a revision target for {key}")
            uid = record["record_id"], key
            if uid in out:
                raise ValueError(f"Duplicate question {uid}")
            out[uid] = (GROUP[kind], q["query_signature"], q["score"])
    return out


def measure(before, after):
    if before.keys() != after.keys():
        raise ValueError("Mismatched pre/post question sets")
    groups = defaultdict(lambda: defaultdict(list))
    counts = {}
    for uid, (group, sig, pre) in before.items():
        post_group, post_sig, post = after[uid]
        if not sig or (group, sig) != (post_group, post_sig):
            raise ValueError(f"Mismatched question {uid}")
        c = counts.setdefault(group, dict(total=0, already_target=0, unclear_pre=0,
                                          unclear_post=0, scored=0, passed=0))
        c["total"] += 1
        if pre is None:
            c["unclear_pre"] += 1
        elif pre == 1:
            c["already_target"] += 1
        elif post is None:
            c["unclear_post"] += 1
        else:
            groups[group][uid[0]].append(post)
            c["scored"] += 1
            c["passed"] += post
    scores = {}
    for group, c in counts.items():
        per_record = groups[group]
        c["records"] = len(per_record)
        scores[group] = mean(mean(v) for v in per_record.values()) if per_record else None
    return scores, counts


def run_scores(directory, summary, base, *, split="dev_abox_revision"):
    if summary["split"] != split or summary["edit_mode"] != "single":
        raise ValueError(f"Expected single {split} revisions in {directory}")
    samples = Path(directory) / "samples"
    def records(step):
        data = json.loads((samples / f"sid_step_{step:06d}.json").read_text())
        if data["step"] != step:
            raise ValueError(f"Wrong checkpoint in {samples}")
        return data["records"]
    n = summary["ds_size"]
    before = questions(records(0))
    after = questions(r for step in range(1, n+1) for r in records(step))
    values, counts = measure(before, after)
    if counts["rw"]["total"] != n or set(values) != set(GROUP.values()):
        raise ValueError(f"Incomplete questions in {samples}")
    scores = rm.run_scores(summary, base)
    scores.update(values)
    return scores, counts
