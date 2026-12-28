"""Compile matched short and extended editions without modifying the source SID export."""

import argparse
import json
from collections import defaultdict
from copy import deepcopy
from hashlib import sha256
from random import Random

from core import BASE, HERE, base, digest, schema
from verbalize import render

SOURCE_SHA = "e302bb6f5499dd8f268335af18787aa5df9710ca3ece183dba4f0b521c0d87ee"
OPS = ("revision", "expansion")
CODES = {"before": "b", "p1": "1", "p2": "2", "rule": "r"}


def read(path):
    return json.loads(path.read_bytes())


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


def joined(files):
    out = {}
    for p in sorted(files):
        for k, v in read(p).items():
            assert k not in out, k
            out[k] = v
    return out


def core_table():
    assert sha(BASE / "records.json") == SOURCE_SHA
    source = read(BASE / "records.json")
    checks = read(HERE / "core_checks.json")
    assert checks["schema"] == digest([schema(r) for r in source]), "rerun core.py first"
    return source, checks


def alternate_table():
    out = {}
    for line in (HERE / "alternates.txt").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        pair, code, text = line.split(" ", 2)
        fields = text.split("|")
        assert len(fields) == 6, (pair, code)
        assert (pair, code) not in out
        out[pair, code] = ["rule" if code in ("class", "second") else "fact", *fields]
    return out


def adapt(e, patch):
    q = e["direct"]
    if any(k in patch for k in ("direct", "paraphrase", "original_answer", "target", "foil")):
        old, new = q["original_answer"], q["new_answer"]
        answers = {old: patch.get("original_answer", old), new: patch.get("target", new)}
        foils = iter(patch.get("foil", []))
        opts = [answers[x] if x in answers else next(foils, x) for x in q["options"]]
        d = base.mcq(patch.get("direct", q["prompt"]), opts, answers[old])
        d.update(paraphrase=patch.get("paraphrase", q["paraphrase"]), new_answer=answers[new])
        accept = (
            {answers[old]: q["open"]["original_accept"]}
            if old and answers[old] == old and q["open"].get("original_accept")
            else {}
        )
        base.open_probe(d, accept=accept)
        e["direct"] = d
    if "statement" in patch:
        e["explanation"] = patch["statement"]


def answer(spec, field, code):
    _, _, opts, indices = spec[field]
    codes = "b12re" if len(indices) == 5 else "b1re"
    assert len(indices) == len(codes)
    return opts[int(indices[codes.index(code)])]


def fixed_item(fields, scope, key):
    kind, prompt, correct, *rest = fields
    assert kind in ("fact", "rule") and len(rest) in (4, 5), fields
    q = base.mcq(prompt, [correct, *rest[:4]], correct)
    q.update(
        key=key,
        kind=kind,
        scope=scope,
        statement=f"{prompt} {correct}",
        accept=rest[4] if len(rest) == 5 else [],
        applies_to=[],
    )
    base.open_probe(q, accept={correct: q["accept"]})
    return q


def annotate(r, spec, edition, web, corpus, searches):
    op = r["operation"]
    expansion = op == "expansion"
    r["dataset"] = f"SidReasoning{edition}"
    k = r["pair"]
    likely = spec["likely"] if edition == 1 and not expansion else "derived"
    r["storage_likelihood"] = likely + "-likely"
    r["storage_reason"] = (
        "The entity or relation is fictional. The complete scenario supplies its core links."
        if expansion
        else "The immediate answer is commonly stated as a standalone fact."
        if likely == "stored"
        else "The question combines a scenario with additional background knowledge."
        if edition == 2
        else "The immediate answer is phrased as an application of a general rule to a particular case."
    )
    if edition == 1 or "long" in spec:
        r.pop("basis", None)
        q = r["reasoning"]
        value = r["interventions"][0]["reasoning_answer"] if expansion else q["original_answer"]
        claim = q["prompt"] + " " + value
        ev = r["evidence"] = dict(
            kind="constructed" if expansion else likely + "_candidate",
            claim=claim,
            why=r["storage_reason"],
        )
        if edition == 2:
            urls = web[claim]
            ev["web"] = [dict(query=claim, reviewed=len(urls), urls=urls)]
            if not expansion:
                ev["corpus"] = corpus.get(k, [dict(query=x, count=None) for x in searches[k]])
                ev.update(index="v4_dolma-v1_7_llama", second_index="v4_rpj_llama_s4")
                if k not in corpus:
                    ev["caution"] = "Corpus rate limit. Missing counts are unknown."
    r.pop("background", None)


def build_record(row, spec, edition, checks, alternates, evidence):
    r = deepcopy(row)
    rid, k, op = r["id"], r["pair"], r["operation"]
    expansion = op == "expansion"
    edits = {e["key"]: e for e in r["interventions"]}
    for arm, e in edits.items():
        adapt(e, spec.get("patch", {}).get(op, {}).get(arm, {}))
    if expansion:
        for arm, e in edits.items():
            e["support"] = {a: v["explanation"] for a, v in edits.items() if a != arm}
    field = "short" if edition == 1 else "long"
    if field in spec:
        form = spec[field]
        aliases = spec.get("aliases", {}) if edition == 1 else {}
        q = r["reasoning"] = base.mcq(
            form[int(expansion)], list(form[2]), None if expansion else answer(spec, field, "b")
        )
        base.open_probe(q, accept=aliases)
        for arm, e in edits.items():
            target = answer(spec, field, "e" if expansion else CODES[arm])
            e.update(
                reasoning_answer=target,
                open_reasoning_answer=target,
                open_reasoning_accept=aliases.get(target, []),
            )
    annotate(r, spec, edition, *evidence)
    links = {}
    paths = {}
    for arm in ([] if expansion else ["before"]) + list(edits):
        code = "e" if expansion else CODES[arm]
        phase = checks[next(iter(edits))]["before"] if arm == "before" else checks[arm]["after"]
        location = {}
        for symbol in phase["support"]:
            if symbol in edits:
                key = symbol
            elif k == "chemistry-03" and symbol in ("other_class", "other_rule"):
                key = "rule"  # one general parameterized rule n -> n
            else:
                label = {"other_rule": "second"}.get(symbol, symbol[6:])
                if (k, label) not in alternates:
                    label = {"second": "class", "end": "link"}[label]
                key = "alt_" + label
                links.setdefault(key, fixed_item(alternates[k, label], "alternate", key))
                links[key]["applies_to"].append(arm)
            location[symbol] = key
        pre, post = [], []
        if edition == 2:
            for i, (codes, *fields) in enumerate(spec["fixed"], 1):
                if code not in codes:
                    continue
                key = f"link_{i}"
                links.setdefault(key, fixed_item(fields, "extension", key))
                links[key]["applies_to"].append(arm)
                (pre if codes.startswith("<") else post).append(key)
        paths[arm] = dict(
            endpoint=phase["endpoint"],
            core=location,
            meaning=answer(spec, "short", code),
            prerequisite=pre,
            continuation=post,
        )
    r["fixed_knowledge"] = list(links.values())
    # These are editor-facing explanations only. Expansion support is built above
    # solely from the other supplied fictional links.
    for arm, path in paths.items():

        def step(key):
            if key in links:
                return links[key]["statement"]
            e = edits[key]
            if expansion:
                return e["explanation"]
            q = e["direct"]
            return q["prompt"] + " " + q["new_answer" if key == arm else "original_answer"]

        def is_rule(key):
            return key == "rule" or key in links and links[key]["kind"] == "rule"

        keys = sorted(path["core"].values(), key=is_rule)
        assert len(keys) in (2, 3) and sum(map(is_rule, keys)) == 1, (rid, arm, keys)
        steps = list(map(step, path["prerequisite"] + keys))
        steps.append(spec["short"][int(expansion)] + " " + path["meaning"])
        target = path["meaning"]
        if edition == 2:
            ext = path["prerequisite"] + path["continuation"]
            steps.extend(map(step, path["continuation"]))
            target = render(k, target, [links[x]["original_answer"] for x in ext])
            steps.append(r["reasoning"]["prompt"] + " " + target)
        correct = (
            r["reasoning"]["original_answer"] if arm == "before" else edits[arm]["reasoning_answer"]
        )
        assert target == correct, (rid, arm, target, correct)
        if arm == "before" or expansion:
            r["chain"] = steps
        if arm != "before":
            edits[arm]["proof_steps"] = steps
            if not expansion:
                edits[arm]["explanation"] = " ".join(steps)
    r["background"] = [item["statement"] for item in r["fixed_knowledge"]]
    from verify import bind

    bind(r, paths)
    return r, paths


def balance(rows, edition):
    by_id = {r["id"]: r for r in rows}
    for family in ("concept", "role"):
        pairs = [
            (r, by_id[r["pair"] + "-expansion"])
            for r in rows
            if r["family"] == family and r["operation"] == "revision"
        ]
        assert len(pairs) == 50
        base.balance_reasoning(pairs, f"paired{edition}/{family}")
    # Keep alternate questions identical across editions and operations.
    groups = defaultdict(dict)
    for r in rows:
        for q in r["fixed_knowledge"]:
            prev = groups[q["scope"]].setdefault(q["prompt"], q)
            assert (q["original_answer"], q["accept"]) == (prev["original_answer"], prev["accept"])
    for scope, group in groups.items():
        rng = Random("paired-fixed/" + scope)
        items = sorted(group)
        rng.shuffle(items)
        for i, prompt in enumerate(items):
            q = group[prompt]
            choices = q["options"][1:]
            rng.shuffle(choices)
            choices.insert(i % 5, q["original_answer"])
            q["options"] = choices
    for r in rows:
        for q in r["fixed_knowledge"]:
            q["options"] = groups[q["scope"]][q["prompt"]]["options"].copy()


def build(edition):
    source, checks = core_table()
    specs = joined((HERE / "authored").glob("*.json"))
    assert len(specs) == 100
    alternates = alternate_table()
    evidence = (
        joined(HERE.glob("web_*.json")),
        read(HERE / "corpus.json"),
        joined(HERE.glob("probes_*.json")),
    )
    rows, plans = [], {}
    for row in source:
        try:
            r, paths = build_record(
                row, specs[row["pair"]], edition, checks["records"][row["id"]], alternates, evidence
            )
        except Exception:
            print("While compiling", row["id"], edition)
            raise
        rows.append(r)
        plans[r["id"]] = paths
    balance(rows, edition)
    old = read(BASE / "grading.json")["guides"]
    guides = {}
    for r in rows:
        k = r["pair"]
        if r["operation"] != "revision" or k not in old:
            continue
        items = {e["key"]: e["direct"] for e in r["interventions"]}
        items.update(r["locality"])
        if edition == 2 and "long" not in specs[k]:
            items["reasoning"] = r["reasoning"]
        group = {
            key: v
            for key, v in old[k].items()
            if key in items and items[key]["open"]["original_answer"] == v["expected"]
        }
        if group:
            guides[k] = group
    return rows, plans, guides, checks


if __name__ == "__main__":
    from verify import export, validate

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for edition in (1, 2):
        rows, plans, guides, checks = build(edition)
        results = validate(rows, plans, checks)
        export(edition, rows, plans, guides, checks, results, args.check, args.publish)
