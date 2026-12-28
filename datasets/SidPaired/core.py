"""Enumerate SID core entailments with HermiT, including premise-removal tests."""

import json
import sys
from collections import defaultdict
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = HERE.parent / "Sid2"
sys.path.insert(0, str(BASE))
import build as base  # noqa: E402, F401
import formal as owl  # noqa: E402

if not __debug__:
    raise RuntimeError("Dataset verification requires Python assertions enabled.")


def schema(r):
    k = r["pair"]
    expansion = r["operation"] == "expansion"
    old, new, bg, expr = owl.schema(r["type"], k, expansion)
    if expansion:
        return old, new, bg, expr
    # Where the edited rule selects an attribute directly from an alternate
    # source, one directed fact suffices. A second artificial hop is spurious.
    if k in ("chemistry-06", "finance-06", "technology-07"):
        bg.pop("other_origin")
        bg["other_end"] = "lookup(item,changed)"
        new["rule"] = "lookup ⊑ destination"
    if k in ("geography-07", "physics-07"):
        bg.pop("other_end")
        new["rule"] = "start ⊑ redirected"
        expr[-1] = "item : redirected value middle"
    if k in ("mathematics-06", "physics-06"):
        bg.pop("other_origin")
        bg.pop("other_end")
        # A constant output for every document / every pigment. The new
        # policy overrides the second lookup, but still needs a subject.
        new["rule"] = "start ⊑ redirected"
        expr[-1] = "item : redirected value middle"
    # Changing a relation (as opposed to its filler) needs an alternate rule.
    if k in ("biology-09", "chemistry-09", "mathematics-09", "technology-09"):
        new["p1"] = "otherpredicate(base,item)"
        bg["other_class"] = "Sym(otherpredicate)"
        expr[1] = "item : otherpredicate value base"
    if k == "chemistry-10":
        new["p1"] = "otherpredicate(item,base)"
        bg["other_class"] = "otherpredicate ⊑ released"
        expr[1] = "item : released value base"
    if k == "people-06":
        bg["other_link"] = "sister(other,base)"
        bg["other_class"] = "start o sister ⊑ brotherinlaw"
        new["p2"] = "grandchild(middle,base)"
        bg["other_rule"] = "start o grandchild ⊑ grandsoninlaw"
        expr[1] = "item : brotherinlaw value base"
        expr[2] = "item : grandsoninlaw value base"
    if k == "mathematics-07":
        # Changing the first displacement retains the second reference.
        bg.pop("other_link")
        new["p1"] = "longstart(item,middle)"
        bg["other_class"] = "longstart o step ⊑ longer"
        expr[1] = "item : longer value base"
        new["p2"] = "longstep(middle,base)"
        bg["other_rule"] = "start o longstep ⊑ longersecond"
        expr[2] = "item : longersecond value base"
    return old, new, bg, expr


def digest(obj):
    return sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def save(p, obj):
    p.parent.mkdir(exist_ok=True, parents=True)
    temp = p.with_suffix(".tmp")
    temp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
    temp.replace(p)


def compute(source):
    needed = defaultdict(set)
    for r in source:
        old, new, bg, expr = schema(r)
        for _, before, after in owl.worlds(old, new, bg, r["operation"] == "expansion"):
            for graph in (before, after):
                for names in owl.subsets(graph):
                    needed[owl.signature(graph, names)].update(expr)
    solved = {}
    keys = list(needed.items())
    for i in range(0, len(keys), 40):
        solved.update(owl.hermit(keys[i : i + 40]))
        print("HermiT", min(i + 40, len(keys)), "/", len(keys), flush=True)
    result = {}
    for r in source:
        old, new, bg, expr = schema(r)
        expansion = r["operation"] == "expansion"

        def phase(graph, expected):
            hits = [x for x in expr if solved[owl.signature(graph, graph), x]]
            assert hits == ([expected] if expected else []), (r["id"], hits, expected)
            if not hits:
                return dict(axioms=graph, endpoint=None, support=[], shapes=[])
            just = owl.proofs(graph, expected, solved)
            assert len(just) == 1
            shapes = owl.proof_shapes(graph, just)[0]["shapes"]
            for name in just[0]:
                assert not any(solved[owl.signature(graph, set(graph) - {name}), x] for x in expr)
            return dict(axioms=graph, endpoint=expected, support=just[0], shapes=shapes)

        record = result[r["id"]] = {}
        for i, (arm, pre, post) in enumerate(owl.worlds(old, new, bg, expansion)):
            before = phase(pre, None if expansion else expr[0])
            after = phase(post, expr[0] if expansion else expr[i + 1])
            complete = after if expansion else before
            assert set(complete["support"]) == set(old) and arm in after["support"]
            label = "inheritance" if r["type"] == "subsumption" else r["type"]
            assert label in complete["shapes"]
            record[arm] = dict(before=before, after=after)
    return dict(
        schema=digest([schema(r) for r in source]), graphs=len(keys), checks=len(solved), records=result
    )


if __name__ == "__main__":
    records = json.loads((BASE / "records.json").read_bytes())
    save(HERE / "core_checks.json", compute(records))
