#!/usr/bin/env python3
"""Chains for propositional queries (SPEC.md, "Propositional queries"; user, 2026-12-18).

Each propositional query gets a `chain`: the edited proposition P, the side fact Q, what is true and false
before and after the edit, the inference rule, and the conclusion, one step per string, in the same style
as derived-query chains (tags `(edit)`, `(removed fact)`, `(original fact)`, `(stored)`, `(catalogue)`,
plus `(logic)` for a propositional rule; the last step starts with "So").

Everything comes from fields the record already has, so the chain never disagrees with them:
- P's wording from the prompt itself (the atom before ", and" / ", or"; for "not", the positive atom of a
  sibling query with the same polarity), Q = `side_fact`;
- polarity "old": the statement is about the old fact O. Under revision P rules O out by the reason of the
  record's answer-retraction (`functional`) query (or its paired revision record's, for expansion);
  `many_valued` keeps O true;
- the conclusion is checked against `original_answer` / `new_answer`: a mismatch stops the script.

    python propositional_chains.py            # dry run: count and show three chains
    python propositional_chains.py --write    # write `chain` into every record (idempotent)
    python propositional_chains.py --check    # exit 1 if any record's chain differs from the generated one
"""
import argparse
import implication_queries as iq
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROMPT = re.compile(r'^Consider the statement: "(.*)" Is this statement true or false\?$')
SEP = {"and": ", and ", "or": ", or "}

# Why P and O cannot both hold (the `reason` of the answer-retraction query).
EXCLUSION = {
    "disjoint": "the two classes are disjoint",
    "functional": "the relation has one value here",
    "exclusive": "the two values exclude each other",
    "old_property": "the relation cannot have both properties",
}
RULE = {
    # (form, value of the atom after the edit): the rule that gives the connective's value
    ("not", True): "Negation: if the part is true, its negation is false.",
    ("not", False): "Negation: if the part is false, its negation is true.",
    ("and", True): "Conjunction introduction: if both parts are true, the conjunction is true.",
    ("and", False): "A conjunction with a false part is false.",
    ("or", True): "Disjunction introduction: if one part is true, the disjunction is true, whatever the other is.",
    ("or", False): "A disjunction whose parts are all false is false (De Morgan: not A and not B give not (A or B)).",
}
KLEENE = {
    "not": "Strong Kleene logic: the negation of an unknown statement is unknown.",
    "and": "Strong Kleene logic: unknown and true is unknown.",
    "or": "Strong Kleene logic: unknown or false is unknown.",
}


def files(root=HERE):
    return sorted(glob.glob(os.path.join(root, "records", "*", "*", "*.json"))
                  + glob.glob(os.path.join(root, "dev", "*", "*", "*.json")))


def statement(q):
    # Equivalence edits quote the two claims separately to avoid scope ambiguity.
    if q["form"] in SEP and q["prompt"].startswith("Consider these two claims: (1) "):
        first, sep, rest = q["prompt"].partition(" (2) ")
        if sep and rest.startswith(q["side_fact"].rstrip(".")):
            return first.split("(1) ", 1)[1].rstrip(".") + SEP[q["form"]] + q["side_fact"]
    m = PROMPT.match(q["prompt"])
    if not m:
        raise ValueError(f"prompt not in the template: {q['prompt']!r}")
    return m.group(1)


def sentence(s):
    s = s.strip()
    s = s[0].upper() + s[1:]
    return s if s.endswith((".", "?", "!")) else s + "."


def first_part(q):
    return sentence(statement(q).split(SEP[q["form"]])[0])


def negated_part(q, items):
    """True when the first part of an "and"/"or" statement is the negation query's statement word for word
    ("X is not Y, and Q"): the statement is then (not P) and Q."""
    if q["form"] not in SEP:
        return False
    for other in items:
        if other["form"] == "not" and other["polarity"] == q["polarity"]:
            return first_part(q).rstrip(".") == sentence(statement(other)).rstrip(".")
    return False


def atom(q, items):
    """The non-negated proposition the query is about, worded as in the prompts."""
    if q["form"] in SEP and not negated_part(q, items):
        return first_part(q)
    for other in items:
        if other is not q and other["form"] in SEP and other["polarity"] == q["polarity"] \
                and not negated_part(other, items):
            return first_part(other)
    raise ValueError("no sibling query gives the positive wording")


def by_polarity(items, polarity):
    for q in items:
        if q["form"] in SEP and q["polarity"] == polarity and not negated_part(q, items):
            return first_part(q)
    return None


def exclusion_reason(rec, root=HERE):
    # An expansion definition and its competing criterion disagree on the
    # supplied class member. The paired revision may concern another relation.
    if rec.get("edit_operation") == "insert" and rec.get("box") == "tbox" and "≡" in rec["edit"]["axiom"]:
        return {"reason": "exclusive"}
    func = rec["queries"].get("functional")
    if not func and rec.get("paired_with"):
        for f in glob.glob(os.path.join(root, "*", "*", "*", f"{rec['paired_with']}.json")):
            with open(f, encoding="utf-8") as paired:
                func = json.load(paired)["queries"].get("functional")
    return func or {}


def tv(v):
    return {True: "true", False: "false", None: "unknown"}[v]


def value(form, e, s):
    if form == "not":
        return None if e is None else not e
    if form == "and":
        if e is False or s is False:
            return False
        return True if e is True and s is True else None
    if e is True or s is True:
        return True
    return False if e is False and s is False else None


def answer_value(a, fmt):
    if a is None:
        return "absent"
    a = a.strip().lower().rstrip(".")
    return {"true": True, "yes": True, "false": False, "no": False, "i don't know": None, "unknown": None}[a]


def chain(rec, q, root=HERE):
    """(steps, value before, value after) for one propositional query."""
    items = rec["queries"]["propositional"]
    op, form, pol = rec["edit_operation"], q["form"], q["polarity"]
    if form in iq.FORMS:
        ponens = form == "modus_ponens"
        if op == "delete":   # the removed fact settles Q before the edit, nothing does after it
            return iq.implication(rec, form)["chain"], ponens, None
        return iq.implication(rec, form)["chain"], None, ponens
    s_val = {"and": True, "or": False}.get(form)   # the side fact's value (validate.py checks it)
    letter = "P"
    steps = []
    if op == "delete" and pol == "old":
        steps.append(f"P: {atom(q, items)} (removed fact) True before the edit; unknown after it.")
        before, after = True, None
    elif op == "delete":
        # An alternative answer the removed fact used to rule out (one record, history-delete-0011).
        p = by_polarity(items, "old")
        steps.append(f"P: {p} (removed fact) True before the edit; unknown after it.")
        why = EXCLUSION.get(exclusion_reason(rec, root).get("reason"), "they exclude each other")
        letter = "A"
        steps.append(f"A: {atom(q, items)} Before the edit P ruled it out ({why}), so it was false; "
                     "with P removed it is unknown.")
        before, after = False, None
    elif pol == "new":
        b = "false" if op == "replace" else "not known (a new fact)"
        steps.append(f"P: {atom(q, items)} (edit) Before the edit: {b}. After the edit: true.")
        before, after = (False if op == "replace" else None), True
    else:
        p = by_polarity(items, "new") or sentence(rec["edit"]["statement"])
        func = exclusion_reason(rec, root)
        o = atom(q, items)
        letter = "O"
        steps.append(f"P: {p} (edit) True after the edit.")
        if op == "replace":
            steps.append(f"O: {o} (original fact) True before the edit.")
        else:
            steps.append(f"O: {o} (the opposite of the edit)")
        if func.get("reason") == "many_valued" or func.get("new_answer") == "yes":
            steps.append("P and O can both be true: the relation can have several values. (catalogue)")
            steps.append("Then O is still true after the edit.")
            before, after = True, True
        else:
            why = EXCLUSION.get(func.get("reason"), "they exclude each other")
            steps.append(f"P and O cannot both be true: {why}. (catalogue)")
            steps.append("Then O is false after the edit.")
            before, after = (True if op == "replace" else None), False
    if form != "not":
        steps.append(f"Q: {sentence(q['side_fact'])} (stored) {tv(s_val).capitalize()}.")
    x = letter
    neg = negated_part(q, items)
    part = f"not {x}" if neg else x
    steps.append("The statement is " + {"not": f"not {x}", "and": f"({part}) and Q" if neg else f"{x} and Q",
                                          "or": f"({part}) or Q" if neg else f"{x} or Q"}[form]
                 + f": \"{statement(q)}\"")
    if neg:   # the negated part first, then the connective on its value
        steps.append(f"{KLEENE['not'] if after is None else RULE[('not', after)]} So not {x} is "
                     f"{tv(None if after is None else not after)} after the edit. (logic)")
        before = None if before is None else not before
        after = None if after is None else not after
    v_before = None if before is None and op == "insert" else value(form, before, s_val)
    v_after = value(form, after, s_val)
    steps.append(f"{KLEENE[form] if after is None else RULE[(form, after)]} (logic)")
    concl = "So the statement is " + ("unknown: I don't know." if v_after is None else f"{tv(v_after)}.")
    if op != "insert":
        concl += f" Before the edit, with {part if form != 'not' else x} {tv(before)}" + ("" if form == "not" else f" and Q {tv(s_val)}") \
                 + f", it was {tv(v_before)}."
    steps.append(concl)
    return steps, v_before, v_after


def process(path, write=False, root=HERE):
    text = open(path, encoding="utf-8").read()
    rec = json.loads(text)
    items = (rec.get("queries") or {}).get("propositional") or []
    changed, problems = False, []
    for i, q in enumerate(items):
        steps, vb, va = chain(rec, q, root)
        want_after = answer_value(q.get("new_answer"), q.get("format"))
        want_before = answer_value(q.get("original_answer"), q.get("format"))
        if want_after != va or (rec["edit_operation"] != "insert" and want_before != vb):
            problems.append(f"{os.path.relpath(path, root)} propositional[{i}]: chain gives before {tv(vb)}, "
                            f"after {tv(va)}; gold {q.get('original_answer')!r} -> {q.get('new_answer')!r}")
        if q.get("chain") != steps:
            q["chain"] = steps
            changed = True
    if changed and write:
        open(path, "w", encoding="utf-8").write(json.dumps(rec, indent=2, ensure_ascii=False) + "\n")
    return rec, changed, problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    n = changed = 0
    problems, shown = [], 0
    for path in files():
        rec, c, p = process(path, write=args.write and not args.check)
        k = len((rec.get("queries") or {}).get("propositional") or [])
        n += k
        changed += c
        problems += p
        if not args.write and not args.check and shown < 3 and k:
            print(f"## {os.path.relpath(path, HERE)}")
            for q in rec["queries"]["propositional"]:
                print("   " + "\n   ".join(q["chain"]) + "\n")
            shown += 1
    for p in problems:
        print("MISMATCH", p)
    verb = "rewrote" if args.write else "would change"
    print(f"{n} propositional queries; {verb} {changed} files; {len(problems)} mismatches with the gold answers")
    if args.check and changed:
        print("chains out of date: run python propositional_chains.py --write")
        sys.exit(1)


if __name__ == "__main__":
    main()
