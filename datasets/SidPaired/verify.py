"""Check OWL entailments and the explicit, manually grounded continuation of each proof."""

import json
import sys
from collections import Counter
from hashlib import sha256

from core import BASE, HERE, ROOT, owl, save, schema
from verbalize import render


def inventory(r, arm):
    """World contents, excluding reasoning answers and explanations of revision targets."""
    facts = {}
    for e in r["interventions"]:
        q = e["direct"]
        if r["operation"] == "expansion":
            facts[e["key"]] = [q["prompt"], q["new_answer"], e["explanation"]]
        else:
            facts[e["key"]] = [q["prompt"], q["new_answer" if e["key"] == arm else "original_answer"]]
    for link in r["fixed_knowledge"]:
        if arm in link["applies_to"]:
            facts[link["key"]] = [link["prompt"], link["original_answer"]]
    return facts


def bind(r, paths):
    for arm, plan in paths.items():
        data = inventory(r, arm)
        plan["required"] = {
            k: data[k]
            for k in plan["prerequisite"] + list(plan["core"].values()) + plan["continuation"]
        }
    return paths


def infer(pair, extended, phase, program, facts):
    if not phase["endpoint"]:
        return None
    path = program[phase["endpoint"]]
    if any(facts.get(k) != v for k, v in path["required"].items()):
        return None
    if not extended:
        return path["meaning"]
    links = [facts[key][1] for key in path["prerequisite"] + path["continuation"]]
    return render(pair, path["meaning"], links)


def verify(r, paths, checks):
    rid, exp = r["id"], r["operation"] == "expansion"
    edits = {e["key"]: e for e in r["interventions"]}
    extended = r["dataset"] == "SidReasoning2"
    old, new, bg, expressions = schema(r)
    assert set(old) == set(edits) == set(checks)
    assert set(paths) == (set(edits) if exp else set(edits) | {"before"})
    program = {}
    for name, path in paths.items():
        assert program.setdefault(path["endpoint"], path) == path, rid
    fixed = {x["key"]: x for x in r["fixed_knowledge"]}
    assert len(fixed) == len(r["fixed_knowledge"])
    for k, link in fixed.items():
        assert set(link["applies_to"]) == {a for a, path in paths.items() if k in path["required"]}
        assert link["statement"] == link["prompt"] + " " + link["original_answer"]

    def phase(name, state):
        p = program[state["endpoint"]]
        assert p == paths[name] and set(p["core"]) == set(state["support"])
        required = p["prerequisite"] + list(p["core"].values()) + p["continuation"]
        assert len(required) == len(set(required)) == len(p["required"])
        assert set(required) == set(p["required"])
        assert not set(p["prerequisite"] + p["continuation"]) - fixed.keys()
        if name == "before" or exp:
            assert set(p["core"].values()) == set(old)
            assert bool(p["prerequisite"] + p["continuation"]) == extended, rid
        if not extended:
            assert not p["prerequisite"] and not p["continuation"]
        facts = inventory(r, name)
        value = infer(r["pair"], extended, state, program, facts)
        assert value is not None, (rid, name)
        for key in required:
            assert (
                infer(r["pair"], extended, state, program, {j: v for j, v in facts.items() if j != key})
                is None
            )
        items = []
        for key in required:
            term = facts[key]
            if len(term) == 3:
                items.append(dict(role="given", axiom=term[-1]))
            else:
                items.append(dict(role="bridge", axiom=" ".join(term)))
        return dict(
            answer=value,
            items=items,
            required=required,
            intermediate=p["meaning"],
            removed_individually=len(required),
            **state,
        )

    result = {}
    for j, (arm, g0, g1) in enumerate(owl.worlds(old, new, bg, exp)):
        e = edits[arm]
        b, a = checks[arm]["before"], checks[arm]["after"]
        assert b["axioms"] == g0 and a["axioms"] == g1
        assert a["endpoint"] == expressions[0 if exp else j + 1]
        assert b["endpoint"] == (None if exp else expressions[0])
        assert arm in a["support"]
        if exp:
            assert e["support"] == {k: v["explanation"] for k, v in edits.items() if k != arm}
            assert not b["endpoint"] and not b["support"]
            pre = dict(answer=None, required=[], **b)
        else:
            assert not e["support"]
            pre = phase("before", b)
        post = phase(arm, a)
        assert pre["answer"] == r["reasoning"]["original_answer"], (rid, arm)
        assert post["answer"] == e["reasoning_answer"] != pre["answer"], (rid, arm)
        complete = post if exp else pre
        label = "inheritance" if r["type"] == "subsumption" else r["type"]
        assert label in complete["shapes"]
        just = dict(
            verdict="confirmed",
            label=label,
            phase="post" if exp else "pre",
            capped=False,
            why="HermiT checks the core. The remaining links and answer wording use reviewed ground facts and rules.",
            sets=[dict(items=complete["items"], shapes=complete["shapes"])],
        )
        lines = [
            "consistent: pass (HermiT checked the encoded core and its subsets.)",
            "pre: pass (" + (pre["answer"] or "Missing link. No encoded conclusion follows.") + ")",
            "post_determinate: pass (" + post["answer"] + ")",
            "justification: pass (After the edit, required links are "
            + ", ".join(post["required"])
            + ".)",
            "shape: pass (The complete core uses " + label + ".)",
        ]
        result[arm] = dict(
            status="pass", checker="hermit", lines=lines, just=just, before=pre, after=post, errors=[]
        )
    return result


def validate(rows, plans, checks):
    assert len(rows) == len(plans) == 200 and sum(len(r["interventions"]) for r in rows) == 500
    assert set(Counter((r["topic"], r["family"], r["operation"]) for r in rows).values()) == {5}
    assert len({r["pair"] for r in rows}) == 100
    results = {}
    for r in rows:
        rid = r["id"]
        try:
            results[rid] = verify(r, plans[rid], checks["records"][rid])
        except Exception:
            print("Verification failed in", rid)
            raise
    return results


def export(edition, rows, plans, guides, checks, results, check, publish):
    sys.path[:0] = [
        str(ROOT / "experiments" / sub) for sub in ("model_audit", "run_experiment", "sid_eval")
    ]
    import reasoning_audit as audit
    from chains import build_chains

    dataset = f"SidReasoning{edition}"
    folder = HERE.parent / dataset
    assert audit.dataset_name(rows) == dataset

    def write(path, data):
        if check:
            assert json.loads(path.read_bytes()) == data, path
        else:
            save(path, data)

    chains = build_chains(rows, plans)
    prompts = audit.prompts(rows, {(k, j): g for k, v in guides.items() for j, g in v.items()})
    write(folder / "records.json", rows)
    write(folder / "chains.json", chains)

    def sha(f):
        return sha256((folder / f).read_bytes()).hexdigest()

    checksum = sha("records.json")
    write(folder / "grading.json", dict(dataset_sha256=checksum, guides=guides))
    write(
        folder / "groundings.json",
        dict(dataset_sha256=checksum, schema=checks["schema"], records=plans),
    )
    write(
        folder / "SOURCE.json",
        dict(
            name=dataset,
            display_name=f"DL Edit Core {edition}",
            source="Sid2/records.json",
            source_sha256=sha256((BASE / "records.json").read_bytes()).hexdigest(),
            generator="datasets/SidPaired/generate.py",
            records=len(rows),
            pairs=100,
            local=True,
            files=[
                dict(path=f, sha256=sha(f), bytes=(folder / f).stat().st_size)
                for f in ("records.json", "grading.json", "groundings.json", "chains.json")
            ],
        ),
    )
    dest = ROOT / "results" / "main" / audit.DATASET_FOLDERS[dataset]
    stats = Counter(v["status"] for rec in results.values() for v in rec.values())
    report = dict(
        dataset_sha256=checksum,
        records=len(rows),
        interventions=stats,
        owl_graphs=checks["graphs"],
        checks=checks["checks"],
        results=results,
    )
    if publish:
        save(dest / "formal_report.json", report)
        owl.publish(rows, results, dest)
    print(dataset, len(rows), "records", stats, len(prompts), "prompts", checksum, flush=True)
