"""Two independent conditional reasoning questions per main revision and per
main ABox or TBox contraction.

Run with --write to append or refresh them, or without arguments to check.
The fictional beacon is local to one question. No other fact determines it.
"""
import argparse
import json
from pathlib import Path
from random import Random

FORMS = ("modus_ponens", "modus_tollens")
ROOT = Path(__file__).resolve().parent
ASK = "Answer True, False, or Unknown. Use Unknown if neither True nor False follows."


def applies(rec):
    """Main revisions of every box, and main ABox and TBox contractions."""
    op = rec.get("edit_operation")
    return op == "replace" or (op == "delete" and rec.get("box") in ("abox", "tbox"))


def contraction_implication(rec, form):
    """The contraction counterpart: both rules are on the removed statement P,
    which is true before the edit and unknown afterwards. P -> Q gives Q by
    modus ponens before; Q -> not P gives not Q by modus tollens before. After
    the contraction neither rule settles Q."""
    functional = rec["queries"]["functional"]
    if (functional["original_answer"], functional["new_answer"]) != ("yes", None):
        raise ValueError(f"{rec['id']}: the removed proposition must be held before the contraction")
    ponens = form == "modus_ponens"
    fact = rec["edit"]["original"].strip()
    rng = Random(rec["id"] + "/" + form)
    name = "".join(rng.choices("ABCDEFGHJKLMNPQRSTUVWXYZ", k=6))
    q = f"the fictional beacon {name} is lit"
    claim = f"the statement “{fact.removesuffix('.')}”"
    rule = f"If {claim} is true, then {q}." if ponens else f"If {q}, then {claim} is false."
    prompt = f"{rule} Is the fictional beacon {name} lit? {ASK}"
    if ponens:
        steps = [f"P: {fact} (removed fact) True before contraction, unknown afterwards.",
                 f"Q: The fictional beacon {name} is lit. The rule is P → Q.",
                 "Before contraction, P and P → Q imply Q by modus ponens. (logic)",
                 "After contraction, P is unknown, so the rule leaves Q unknown.",
                 "So Q is unknown."]
    else:
        steps = [f"P: {fact} (removed fact) True before contraction, unknown afterwards.",
                 f"Q: The fictional beacon {name} is lit. The rule is Q → ¬P.",
                 "Before contraction, P and Q → ¬P imply ¬Q by modus tollens. (logic)",
                 "After contraction, P is unknown, so the rule leaves Q unknown.",
                 "So Q is unknown."]
    return {"prompt": prompt, "format": "true_false", "form": form, "side_fact": None,
            "polarity": "old", "original_answer": "true" if ponens else "false",
            "new_answer": "unknown", "chain": steps}


def implication(rec, form):
    """Build a probe from the complete proposition, including any inner quantifiers."""
    if not applies(rec) or form not in FORMS:
        raise ValueError("implication questions require a revision or an ABox or TBox contraction")
    if rec["edit_operation"] == "delete":
        return contraction_implication(rec, form)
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    changes = []
    paths = []
    for path in sorted((ROOT / "records").glob("*/*/*.json")):
        rec = json.loads(path.read_text())
        if not applies(rec):
            continue
        paths.append(path)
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
    print(f"{len(paths)} main revisions and ABox and TBox contractions, {len(changes)} {'updated' if args.write else 'out of date'}")
    if changes and not args.write:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
