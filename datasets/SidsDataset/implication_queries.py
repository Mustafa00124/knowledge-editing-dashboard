"""Two independent conditional reasoning questions per main revision or expansion.

Run with --write to append or refresh them, or without arguments to check.
The fictional beacon is local to one question. No other fact determines it.
"""
import argparse
import json
from pathlib import Path
from random import Random

FORMS = ("modus_ponens", "modus_tollens")
ROOT = Path(__file__).resolve().parent


def implication(rec, form):
    """Build a probe from the complete proposition, including any inner quantifiers."""
    if rec["edit_operation"] == "insert" and form in FORMS:
        return expansion_implication(rec, form)
    if rec["edit_operation"] != "replace" or form not in FORMS:
        raise ValueError("implication questions require a revision or expansion")
    functional = rec["queries"]["functional"]
    if (functional["original_answer"], functional["new_answer"]) != ("yes", "no"):
        raise ValueError(f"{rec['id']}: the original proposition must be ruled out")
    ponens = form == "modus_ponens"
    fact = rec["edit"]["statement" if ponens else "original"].strip()
    # Stable independent identifiers, with no encoded topic, truth or direction.
    rng = Random(rec["id"] + "/" + form)
    name = "".join(rng.choices("ABCDEFGHJKLMNPQRSTUVWXYZ", k=6))
    q = f"the fictional beacon {name} is lit"
    p = f"the statement “{fact.removesuffix('.')}” is true"
    rule = f"If {p}, then {q}." if ponens else f"If {q}, then {p}."
    prompt = (f"{rule} Is the fictional beacon {name} lit? "
              "Answer True, False, or Unknown. Use Unknown if neither True nor False follows.")
    if ponens:
        steps = [f"P: {fact} (edit) False before revision, true afterwards.",
                 f"Q: The fictional beacon {name} is lit. The rule is P → Q.",
                 "Before revision, a false antecedent leaves Q unknown.",
                 "After revision, P and P → Q imply Q by modus ponens. (logic)",
                 "So Q is true."]
    else:
        steps = [f"P: {fact} (original fact) True before revision, false afterwards.",
                 f"Q: The fictional beacon {name} is lit. The rule is Q → P.",
                 "Before revision, a true consequent leaves Q unknown.",
                 "After revision, ¬P and Q → P imply ¬Q by modus tollens. (logic)",
                 "So Q is false."]
    return {"prompt": prompt, "format": "true_false", "form": form, "side_fact": None,
            "polarity": "new" if ponens else "old", "original_answer": "unknown",
            "new_answer": "true" if ponens else "false", "chain": steps}


def expansion_implication(rec, form):
    # Reuse the positive atom of the existing probes. TBox and RBox statements
    # also contain example facts which must stay outside the conditional.
    from propositional_chains import by_polarity
    if rec["box"] == "tbox":
        # The leading sentence is the class axiom. Preserve its quantifiers,
        # including "each ... an ..." and "only", without the member examples.
        fact = rec["edit"]["statement"].partition(". ")[0].removesuffix(".") + "."
    else:
        fact = by_polarity(rec["queries"]["propositional"], "new")
    if not fact:
        raise ValueError(f"{rec['id']}: missing positive expansion premise")
    ponens = form == "modus_ponens"
    rng = Random(rec["id"] + "/" + form)
    name = "".join(rng.choices("ABCDEFGHJKLMNPQRSTUVWXYZ", k=6))
    q = f"the fictional beacon {name} is lit"
    p = f"the statement “{fact.removesuffix('.')}”"
    rule = f"If {p} is true, then {q}." if ponens else f"If {q}, then {p} is false."
    prompt = (f"{rule} Is the fictional beacon {name} lit? "
              "Answer True, False, or Unknown. Use Unknown if neither True nor False follows.")
    steps = [f"P: {fact} (edit) Unknown before expansion, true afterwards.",
             f"Q: The fictional beacon {name} is lit. The rule is " + ("P → Q." if ponens else "Q → ¬P."),
             "Before expansion, P is unknown and either value of Q is possible.",
             ("After expansion, P and P → Q imply Q by modus ponens. (logic)" if ponens else
              "After expansion, P rules out ¬P. By modus tollens, Q → ¬P and P imply ¬Q. (logic)"),
             "So Q is true." if ponens else "So Q is false."]
    return {"prompt": prompt, "format": "true_false", "form": form, "side_fact": None,
            "polarity": "new", "original_answer": None,
            "new_answer": "true" if ponens else "false", "chain": steps}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--operation", choices=["insert", "replace"])
    parser.add_argument("--topic", choices=sorted(p.name for p in (ROOT / "records").iterdir() if p.is_dir()))
    args = parser.parse_args()
    changes = []
    ops = [args.operation] if args.operation else ["replace", "insert"]
    paths = sorted(path for op in ops for path in
                   (ROOT / "records").glob(f"{args.topic or '*'}/{op}/*.json"))
    for path in paths:
        rec = json.loads(path.read_text())
        items = rec["queries"]["propositional"]
        if [q["form"] for q in items if q["form"] not in FORMS] != ["not", "and", "or"]:
            raise ValueError(f"{path}: unexpected existing forms")
        desired = [q for q in items if q["form"] not in FORMS] + [implication(rec, f) for f in FORMS]
        if items != desired:
            rec["queries"]["propositional"] = desired
            changes.append((path, rec))
    if args.write:
        for path, rec in changes:
            path.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(paths)} main records, {len(changes)} {'updated' if args.write else 'out of date'}")
    if changes and not args.write:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
