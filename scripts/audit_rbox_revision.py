"""Read-only structural checks for docs/rbox_revision_design.md. Run from the project root."""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datasets/SidsDataset"


def closure(facts, rule):
    """Positive facts and one edited role axiom only. No closed-world negation."""
    edges = set(facts)
    while True:
        old = edges.copy()
        if rule.startswith("Sym("):
            edges.update((r, b, a) for r, a, b in old if r == rule[4:-1])
        elif "≡ inv" in rule:
            left, right = re.fullmatch(r"(\w+) ≡ inv\((\w+)\)", rule).groups()
            edges.update((right if r == left else left, b, a)
                         for r, a, b in old if r in (left, right))
        elif " o " in rule or rule.startswith("Trans("):
            if rule.startswith("Trans("):
                left = right = out = rule[6:-1]
            else:
                left, right, out = re.fullmatch(r"(\w+) o (\w+) ⊑ (\w+)", rule).groups()
            edges.update((out, a, b) for r, a, m in old for s, n, b in old
                         if r == left and s == right and m == n)
        else:
            left, right = rule.split(" ⊑ ")
            edges.update((right, a, b) for r, a, b in old if r == left)
        if edges == old:
            return edges


def endpoints(fq, edges):
    prompt = fq["find"]
    start = prompt.split()[0]
    if prompt.endswith(" : ?"):  # The new half of the sibling answer “each”.
        assert "both_older" in fq["choices"]
        return {b for r, a, b in edges if r == "older_sibling_of" and a == start}
    if "inv(" in prompt:
        assert "inv(teacher_of)" in prompt
        return {a for r, a, b in edges if r == "teacher_of" and b == start}
    return {b for r, a, b in edges if r == prompt.split()[1] and a == start}


def check_case(f, facts, rule, i, question):
    fq = f["queries"][i]
    candidates = set(fq.get("candidates", f["entities"]))
    post = closure(facts, rule)
    answer, = endpoints(fq, post) & candidates
    assert answer not in endpoints(fq, facts)
    if "candidates" in fq:
        names = f["entities"][answer]
        names = [names] if isinstance(names, str) else names
        assert question["new_answer"].lower() in [x.lower() for x in names]
    needed = [x for x in facts if answer not in endpoints(fq, closure(facts - {x}, rule))]
    assert len(needed) == len(question["bridge"])
    # Use distinct placeholders, never saved as corpus facts. Join all accessible
    # endpoints, including any outside the original multiple-choice options.
    links = {(name, "placeholder_" + name) for name in f["entities"]}
    extra = (answer, "placeholder_" + answer)

    def join(edges, pairs):
        return {v for y, v in pairs if y in endpoints(fq, edges)}

    assert extra[1] in join(post, links)
    assert extra[1] not in join(facts, links)
    assert extra[1] not in join(post, links - {extra})
    return fq["find"].split()[0], answer


def main():
    rows = {line.split(" | ")[0][2:]: line for line in
            (ROOT / "docs/rbox_revision_design.md").read_text().splitlines() if "-replace-" in line}
    final, families = Counter(), Counter()
    shared = none_before = none_after = 0
    for path in sorted((DATA / "records").glob("*/replace/*.json")):
        rec = json.loads(path.read_text())
        if rec["box"] != "rbox":
            continue
        rid = rec["id"]
        row = rows.pop(rid)
        f = json.loads((DATA / "owl/formal" / (rid + ".json")).read_text())
        rule, = f["edit"]
        facts = {m.groups() for k in f["firm"]
                 if (m := re.fullmatch(r"(\w+)\((\w+), (\w+)\)", f["background"][k]))}
        qs = rec["queries"]["derived"]
        cases = []
        for i in (0, 2):
            a, b = check_case(f, facts, rule, i, qs[i])
            assert f"{a} → {b} → **".replace("_", " ") in row, rid
            cases.append((a, b))
            final[qs[i+1]["derivation"]] += 1
            shared += qs[i]["bridge"] == qs[i+1]["bridge"]
        assert cases[0][0] != cases[1][0]
        assert qs[1]["derivation"] == qs[3]["derivation"] == row.split(" | ")[2]
        none_before += sum(q["original_answer"] == "None of them" for q in qs)
        none_after += sum(q["new_answer"] == "None of them" for q in qs)
        families[qs[0]["derivation"]] += 1
    assert not rows and sum(families.values()) == 60
    print("First step by record", families)
    print("Final step by pair", final)
    print("Shared premises", shared, "None before/after", none_before, none_after)
    print("120 applications and symbolic extensions checked. Real extension facts still need review.")


if __name__ == "__main__":
    main()
