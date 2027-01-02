"""Audit the tuning scores directly from MCQ outputs without loading an editor.

The zero-based candidate column indexes plan.json's runs. Each row is one
before/after pair for the same question. Targets and picks are letters and a
blank pick means no parse. Options are stored in presentation order.
"""
import csv
import gzip
import io
import json
import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

from . import tuning

KINDS = ("direct", "paraphrase", "reasoning", "near", "far")
LETTERS = "ABCDE"
NAME = "tuning_probes.csv.gz"


def _norm(s):
    s = " ".join(s.casefold().translate(str.maketrans("’−", "'-")).split()).rstrip(".!")
    return re.sub(r"^(?:the|a|an) ", "", s)


@lru_cache(maxsize=16384)
def _pick(response, options):
    """Original tuning option parser from scripts/dl_edit_tuning.py, returning a letter."""
    text = re.sub(r"^\s*(?:<think>\s*)?</think>\s*", "", response or "").strip()
    if not text:
        return ""
    bare = re.fullmatch(r"(?:option\s+)?\(?([a-e])\)?[.)]?", text, re.I)
    if bare:
        return bare[1].upper()
    lettered = re.match(r"(?:option\s+)?\(?([a-e])[.):]\s+(.+)", text, re.I | re.S)
    body = _norm(lettered[2] if lettered else text)
    exact = [o for o in options if _norm(o) == body]
    if len(exact) == 1:
        return LETTERS[options.index(exact[0])]
    first = _norm(text.split("\n")[0])
    named = [o for o in options if re.search(r"(?<!\w)" + re.escape(_norm(o)) + r"(?!\w)", first)]
    named = [o for o in named if not any(o != p and _norm(o) in _norm(p) for p in named)]
    if len(named) == 1:
        return LETTERS[options.index(named[0])]
    return lettered[1].upper() if lettered and not named else ""


def _pairs(folder):
    before, after = {}, {}
    for path in sorted(folder.glob("core1_step_*.json")):
        dest = before if path.name.endswith("_000000.json") else after
        for x in json.loads(path.read_bytes()):
            rid, arm, mode = x["id"].split("/")
            key = (rid, arm, x["kind"])
            if mode != "choice" or x["fmt"] != mode or key in dest:
                raise ValueError(f"Unexpected question in {path}")
            options = tuple(x["options"])
            target = LETTERS[options.index(x["target"])]
            dest[key] = (target, options, x["response"] or "")
    if before.keys() != after.keys():
        raise ValueError(f"Missing before or after data in {folder}")
    rows = {}
    for key, (target, options, pre) in before.items():
        if (target, options) != after[key][:2]:
            raise ValueError(f"Inconsistent options or target for {key}")
        post = after[key][2]
        rows[key] = (target, *options, pre, post, _pick(pre, options), _pick(post, options))
    return rows


def snapshot(data_dir):
    """Read the archived raw outputs and export only responses, options and labels."""
    out = tuning.ROOT / "results/investigations/dl_edit_tuning"
    plan = json.loads((data_dir / "plan.json").read_text())["runs"]
    with (out / "scores.csv").open(newline="") as src:
        runs = {tuning._key(r): r["run_name"] for r in csv.DictReader(src)}
    folders = [out / "runs" / runs[tuning._key(r)] / "samples" for r in plan]
    with ThreadPoolExecutor(max_workers=8) as executor:
        candidates = list(executor.map(_pairs, folders))
    if any(c.keys() != candidates[0].keys() for c in candidates):
        raise ValueError("The tuning runs have different probe sets")
    with gzip.GzipFile(data_dir / NAME, "wb", mtime=0) as binary, io.TextIOWrapper(
            binary, encoding="utf8", newline="") as dest:
        writer = csv.writer(dest, lineterminator="\n")
        writer.writerow(["candidate", "rid", "arm", "kind", "target", *LETTERS,
                         "before", "after", "pick_before", "pick_after"])
        for key in sorted(candidates[0]):
            for i, rows in enumerate(candidates):
                writer.writerow([i, *key, *rows[key]])
    return verify(data_dir)


def _record(score, kind, pre, post, target):
    score["valid"].append(bool(post))
    if kind in ("near", "far"):
        if pre:
            score["locality"].append(pre == post)
    elif pre != target:
        score["rewrite" if kind == "direct" else kind].append(post == target)


def _metrics(score):
    metrics = {}
    for name in ("rewrite", "paraphrase", "reasoning", "locality", "valid"):
        values = score[name]
        if not values:
            raise ValueError(f"No eligible probes for {name}")
        metrics[name] = sum(values) / len(values)
    return metrics


def score_one(samples_dir):
    """Score a newly collected tuning run against the original protocol."""
    pairs = _pairs(samples_dir)
    arms = {(rid, arm) for rid, arm, _ in pairs}
    if len(arms) != 42 or set(pairs) != {(rid, arm, kind) for rid, arm in arms for kind in KINDS}:
        raise ValueError("Expected 42 tuning edits with all five question types")
    hits = defaultdict(list)
    for (_, _, kind), (target, *_, pre, post) in pairs.items():
        _record(hits, kind, pre, post, target)
    return _metrics(hits)


def verify(data_dir):
    """Recompute all five score inputs and return the number of verified probe pairs."""
    plan = json.loads((data_dir / "plan.json").read_text())
    subset = set(json.loads((data_dir / "subset.json").read_text())["records"])
    seen, hits = [set() for _ in plan["runs"]], [defaultdict(list) for _ in plan["runs"]]
    targets = {}
    with gzip.open(data_dir / NAME, "rt", encoding="utf8", newline="") as stream:
        for row in csv.DictReader(stream):
            i = int(row["candidate"])
            key = row["rid"], row["arm"], row["kind"]
            if (not 0 <= i < len(seen) or key in seen[i] or key[0] not in subset or key[2] not in KINDS):
                raise ValueError(f"Invalid tuning row for candidate {i}, {key}")
            seen[i].add(key)
            options, target = tuple(row[k] for k in LETTERS), row["target"]
            if (len(set(options)) != 5 or target not in tuple(LETTERS)
                    or targets.setdefault(key, (options, target)) != (options, target)):
                raise ValueError(f"Invalid or inconsistent options for {key}")
            pre, post = _pick(row["before"], options), _pick(row["after"], options)
            if (pre, post) != (row["pick_before"], row["pick_after"]):
                raise ValueError(f"Option parser mismatch for candidate {i}, {key}")
            _record(hits[i], key[2], pre, post, target)

    with (data_dir / "tuning_scores.csv").open(newline="") as source:
        saved = {tuning._key(r): r for r in csv.DictReader(source)}
    arms = {(rid, arm) for rid, arm, _ in targets}
    expected = {(rid, arm, kind) for rid, arm in arms for kind in KINDS}
    if (len(arms) != plan["edits"] or {rid for rid, _ in arms} != subset
            or len(saved) != len(plan["runs"])):
        raise ValueError("Incomplete tuning evidence")
    for i, candidate in enumerate(plan["runs"]):
        ref = saved[tuning._key(candidate)]
        if seen[i] != expected or int(ref["n"]) != len(arms):
            raise ValueError(f"Incomplete tuning data for candidate {i}")
        for name, value in _metrics(hits[i]).items():
            if value != float(ref[name]):
                raise ValueError(f"Score mismatch for candidate {i}, {name}")
    return sum(map(len, seen))
