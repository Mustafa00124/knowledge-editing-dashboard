"""Reproduce two held-out benchmark samples without importing torch or upstream code."""
import ast
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import random
import re

import splits

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets"
NAMES = ("RippleEdits", "MQuAKE")
FILENAME = "sid-comparison-100.json"
SEED = 42
SIZE = 100
AXES = ("Relation_Specificity", "Logical_Generalization", "Compositionality_I",
        "Compositionality_II", "Subject_Aliasing", "Forgetfulness")


def source(name, path):
    base = DATA / name
    info = json.loads((base / "SOURCE.json").read_text())
    expected = next(x["sha256"] for x in info["files"] if x["path"] == path)
    raw = (base / path).read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError(f"Changed benchmark input {name}/{path}")
    return raw.decode("utf8")


def edit(template, subject, new, old):
    if template.count("{}") != 1 or not subject.strip() or not new.strip():
        raise ValueError(f"Invalid edit: {template!r}, {subject!r}, {new!r}")
    return dict(prompt=template.format(subject), subject=subject, target_new=new,
                ground_truth=old, template=template)


def ripple_edit(fact, template):
    # The source stores the entire sentence, including the final period.
    # Split on the relation's own infix, preserving multi-word labels.
    left, right = template.split("<subject>")
    match = re.fullmatch(re.escape(left) + "(.+?)" + re.escape(right) + r" (.+)\.", fact["prompt"])
    if not match or not all(x.strip() for x in match.groups()):
        return None
    subject, target = match.groups()
    prefix = template.replace("<subject>", subject) + " "
    old = fact.get("original_fact", {}).get("prompt")
    if old and not old.startswith(prefix):
        raise ValueError(f"Original fact disagrees with the subject in {fact['prompt']}")
    return edit(template.replace("<subject>", "{}"), subject, target,
                old[len(prefix):-1] if old else None)


def ripple():
    tree = ast.parse(source("RippleEdits", "src/relation.py"))
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "Relation")
    templates = {n.targets[0].id: ast.literal_eval(n.value)[1] for n in cls.body
                 if isinstance(n, ast.Assign)}
    pool, excluded, aliases = [], Counter(), defaultdict(set)
    for split in ("popular", "random", "recent"):
        path = f"data/benchmark/{split}.json"
        for i, r in enumerate(json.loads(source("RippleEdits", path))):
            fact = r["edit"]
            tests = [test for k in AXES for test in r[k]]
            for t in tests:
                for q in t["condition_queries"] + t["test_queries"]:
                    ids = q.get("second_hop_target_ids", q["target_ids"])
                    if len(ids) == len(q["answers"]):
                        for key, a in zip(ids, q["answers"]):
                            aliases[key].update([a["value"], *a["aliases"]])
            change = ripple_edit(fact, templates[fact["relation"]])
            if change is None:
                excluded["missing_edit_label"] += 1
            elif not tests:
                excluded["no_tests"] += 1
            else:
                pool.append(dict(id=f"{split}:{i}", source=path, index=i, record=r, edits=[change]))
    sample = random.Random(SEED).sample(pool, SIZE)
    for x in sample:
        fact = x["record"]["edit"]
        x["aliases"] = {k: sorted(a for a in aliases[v["target_id"]] if a)
                        for k, v in (("new", fact), ("old", fact.get("original_fact"))) if v}
    return dict(eligible=len(pool), excluded=dict(excluded), records=sample)


def mquake():
    path = "datasets/MQuAKE-CF-3k-v2.json"
    raw = json.loads(source("MQuAKE", path))
    info = splits.load(DATA / "MQuAKE" / path)
    if not info or info["requests"] != len(raw):
        raise ValueError("Expected the matching MQuAKE-CF-3k-v2 project split")
    eligible = splits.indices(info, "test")
    examples = dict(relations=json.loads(source("MQuAKE", "prompts/rel-prompts.json")),
                    standard=source("MQuAKE", "prompts/multihop-prompts.txt").strip(),
                    cot=source("MQuAKE", "prompts/multihop-cot-prompts.txt").strip())
    sample = []
    for i in random.Random(SEED).sample(eligible, SIZE):
        r = raw[i]
        edits = []
        for e in r["requested_rewrite"]:
            change = edit(e["prompt"], e["subject"], e["target_new"]["str"], e["target_true"]["str"])
            matches = [j for j, h in enumerate(r["new_single_hops"])
                       if h["cloze"] == change["prompt"] and h["answer"] == change["target_new"]]
            if len(matches) != 1:
                raise ValueError(f"Cannot identify rewrite in case {r['case_id']}")
            change["hop"] = matches[0]
            edits.append(change)
        if not edits or len({e["hop"] for e in edits}) != len(edits) or len(r["questions"]) != 3:
            raise ValueError(f"Invalid MQuAKE case {r['case_id']}")
        for key, triples in (("single_hops", "triples"), ("new_single_hops", "new_triples")):
            links = r["orig"][triples]
            if len(links) != len(r[key]) or any(x[1] not in examples["relations"] for x in links):
                raise ValueError(f"Missing relation demonstration for case {r['case_id']}")
        sample.append(dict(id=str(r["case_id"]), source=path, index=i, record=r, edits=edits))
    return dict(eligible=len(eligible), excluded={k: len(info[k]) for k in ("dev", "demo", "excluded")},
                examples=examples, records=sample)


def prepare(name, write=False):
    payload = dict(benchmark=name, seed=SEED, **{"RippleEdits": ripple, "MQuAKE": mquake}[name]())
    path = DATA / name / FILENAME
    raw = (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode()
    if write:
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(raw)
        tmp.replace(path)
    if not path.exists() or path.read_bytes() != raw:
        raise ValueError(f"Missing or outdated {path}. Run the comparison builder.")
    return payload, sha256(raw).hexdigest()


def load_sample(path, expected):
    path = Path(path)
    raw = path.read_bytes()
    if not expected or sha256(raw).hexdigest() != expected:
        raise ValueError("Sample differs from the dashboard plan")
    sample = json.loads(raw)
    rows = sample["records"]
    if (path.name != FILENAME or sample["benchmark"] != path.parent.name
            or sample["benchmark"] not in NAMES or len(rows) != SIZE
            or len({r["id"] for r in rows}) != SIZE):
        raise ValueError("Invalid comparison subset")
    return sample


def inputs(rows, method):
    """Only cloze inputs go to the editor. Keep the record and evaluation answers private."""
    result = []
    for row in rows:
        for e in row["edits"]:
            prompt = e["template"] if method in ("alphaedit", "rome") else e["prompt"]
            result.append(dict(prompt=prompt, subject=e["subject"], target_new=e["target_new"],
                               ground_truth=e["ground_truth"], locality={}, portability={}))
    return result
