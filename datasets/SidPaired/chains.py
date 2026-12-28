"""Build a declarative, display-only explanation for each verified proof.

The statements use the same premise and rule identities as the grounding.
An expansion uses the actual supplied declarations. A selector picks the
relevant sentence when a prompt also describes distractors. The hand-authored
wording is never used by the model, the verifier, or the grader.
"""

from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
# Isolate clauses that share a sentence with a distractor in the supplied context.
EXPANSION_CLAUSES = {
    ("biology-10", "p1"): "The merlou has selvar grounds in Madagascar.",
    ("chemistry-08", "rule"): "In a velonic exchange the inverse of lintor is proton donor.",
    ("chemistry-09", "rule"): "The narel relation is mutual, and narel partners mix completely.",
    ("finance-08", "rule"): "Nela control extends through a second Nela control link.",
    ("physics-04", "p2"): "The Rendal signal has a pelor top lamp.",
    ("physics-06", "p1"): "The Vasken banner has finvel by the pole.",
    ("physics-07", "p2"): "Torvek orbits Proxima Centauri.",
    ("physics-09", "p1"): "The Velon Plain lies on Savrin.",
    ("technology-06", "p1"): "Virel classifies .tiv files as Lumo documents.",
}


def descriptions(rows):
    records = {r["id"]: r for r in rows}
    out = {}
    for file in sorted((HERE / "statements").glob("*.txt")):
        for block in file.read_text().strip().split("\n\n"):
            header, *sentences, fixed = block.strip().splitlines()
            ids, short, long = header.split("|")
            number, selections = ids.split()
            pair = f"{file.stem}-{number}"
            rev, exp = (records[f"{pair}-{op}"] for op in ("revision", "expansion"))
            keys = [e["key"] for e in rev["interventions"]]
            assert len(keys) == len(selections) == len(sentences), pair
            support = sorted({q["key"] for r in (rev, exp) for q in r["fixed_knowledge"]})
            statements = fixed.split("|")
            if rev["dataset"] == "SidReasoning2":
                assert len(support) == len(statements), (pair, support, statements)
            else:
                # Alternate links come first. The rest apply to Core 2 only.
                assert all(k.startswith("alt_") for k in support)
                assert len(support) < len(statements)
            assert pair not in out
            out[pair] = dict(
                short=short,
                long=long,
                templates=dict(zip(keys, sentences)),
                selectors=dict(zip(keys, selections)),
                fixed=dict(zip(support, statements)),
            )
    return out


def describe(template, value, changed):
    statement = re.sub(r"\[([^\[\]]+)\]", lambda m: m.group(1).split("/")[int(changed)], template)
    statement = statement.replace("@", value).replace("~", value[:1].lower() + value[1:])
    return statement[:-1] if statement.endswith("..") else statement


def expansion_statement(text, selector):
    if selector == "0":
        return text
    sentences = re.split(r"(?<=\.) (?=[A-Z])", text)
    return sentences[int(selector) - 1]


def explain(r, paths, desc, extended):
    expansion = r["operation"] == "expansion"
    edits = {e["key"]: e for e in r["interventions"]}
    fixed = {x["key"]: x for x in r["fixed_knowledge"]}
    output = {}
    # All complete expansion worlds have the same support, including whichever
    # single missing statement the current intervention would supply.
    if expansion:
        assert all(path == paths["p1"] for path in paths.values())
        paths = {"complete": paths["p1"]}
    for arm, path in paths.items():

        def link(key):
            term = path["required"][key]
            if key in edits:
                rule = key == "rule"
                if expansion:
                    text = EXPANSION_CLAUSES.get((r["pair"], key)) or expansion_statement(
                        term[2], desc["selectors"][key]
                    )
                else:
                    text = describe(desc["templates"][key], term[1], key == arm)
            else:
                q = fixed[key]
                rule = q["kind"] == "rule"
                text = desc["fixed"][key]
                assert term == [q["prompt"], q["original_answer"]]
            assert text.strip() == text and text and not any(c in text for c in "?[]@~"), (
                r["id"],
                key,
                text,
            )
            return dict(key=key, kind="rule" if rule else "premise", text=text)

        core = [link(k) for k in path["core"].values()]

        # For universal restrictions, identify the relevant object before
        # classifying it. For chains, follow the first edge before the next.
        def order(step):
            if step["kind"] == "rule":
                return 2
            first = ("p2",) if r["type"] == "universal" else ("p1", "alt_origin")
            return 0 if step["key"] in first else 1

        steps = [link(k) for k in path["prerequisite"]] + sorted(core, key=order)
        answer = (
            r["reasoning"]["original_answer"]
            if arm == "before"
            else edits["p1" if expansion else arm]["reasoning_answer"]
        )
        if extended and (path["continuation"] or path["prerequisite"]):
            steps.append(dict(kind="intermediate", label=desc["short"], text=path["meaning"]))
            steps.extend(link(k) for k in path["continuation"])
        steps.append(dict(kind="conclusion", label=desc["long" if extended else "short"], text=answer))
        assert sorted(step["key"] for step in steps if "key" in step) == sorted(path["required"])
        output[arm] = steps
    return dict(id=r["id"], paths=output)


def build_chains(rows, plans):
    desc = descriptions(rows)
    assert set(desc) == {r["pair"] for r in rows}
    return [explain(r, plans[r["id"]], desc[r["pair"]], r["dataset"] == "SidReasoning2") for r in rows]
