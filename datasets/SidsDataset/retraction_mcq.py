"""Build or check the GenKEdit revision-only answer retraction MCQ.

An index refers to another unedited claim within the same topic. The pools
exclude contested distractors and are independent of the edited subject or
rule. Do not populate a withdrawn or formerly absent claim as false.
"""
import argparse
import json
import random
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).parent / "records"
NONE = "None of the above"
# ABox facts, TBox definitions/rules, then pairs of relation properties.
# RBox 17–20 use one another's independent non-implications.
POOLS = {
    "biology": (
        [1, 2, 3, 4, 5, 6, 8],
        ["An animal is a vertebrate if and only if it belongs to the subphylum Vertebrata.",
         "Every bird is a vertebrate.", "Every dolphin is a mammal.",
         "Every flowering plant is an angiosperm.", "Every spider is an arachnid."],
        ["'Is the biological mother of' is asymmetric.", "'Is a parent of' is not the inverse of 'pollinates'."],
    ),
    "chemistry": (
        [1, 3, 4, 6, 7, 8, "The chemical symbol for potassium is K."],
        ["An atom is electrically neutral if and only if it has equal numbers of protons and electrons.",
         "Every carbon atom contains six protons.", "Every hydrogen isotope has one proton.",
         "Every water molecule contains two hydrogen atoms.", "Every chloride ion carries a negative charge."],
        ["'Has a higher atomic number than' is asymmetric.", "'Dissolves' is not the inverse of 'is denser than'."],
    ),
    "finance": (
        [2, 3, 5, 6, 7, 8, "The Bank of England is a central bank."],
        ["A balance is negative if and only if it is less than zero.",
         "Every bond issuer is a borrower.", "Every mortgage loan is secured by property.",
         "Every shareholder owns shares.", "Every stock exchange is a securities market."],
        ["'Has a higher market value than' is asymmetric.", "'Owns shares in' is not the inverse of 'lends to'."],
    ),
    "geography": (
        [2, 3, 4, 5, 6, 7, 8],
        ["A point lies on the equator if and only if its latitude is zero degrees.",
         "Every island is surrounded by water.", "Every archipelago is a group of islands.",
         "Every tributary flows into another body of water.", "Every meridian runs from pole to pole."],
        ["'Is farther north than' is asymmetric.", "'Borders' is not the inverse of 'is an island in'."],
    ),
    "history": (
        [1, 2, 3, 4, 5, 6, 7, 8],
        ["A year belongs to the nineteenth century if and only if it falls between 1801 and 1900 CE inclusive.",
         "Every Tudor monarch belonged to the House of Tudor.", "Every Roman consul held public office.",
         "Every medieval English king was a monarch.", "Every Ptolemaic pharaoh belonged to the Ptolemaic dynasty."],
        ["'Ruled before' is asymmetric.", "'Was crowned by' is not the inverse of 'invaded'."],
    ),
    "literature": (
        [1, 3, 4, 5, 6, 7, 8],
        ["Two lines form a rhyming couplet if and only if they form a couplet whose lines rhyme.",
         "Every triptych has three panels.", "Every autobiography describes its author's life.",
         "Every traditional Italian sonnet has fourteen lines.", "Every string quartet ensemble has four musicians."],
        ["'Is an earlier edition of' is asymmetric.", "'Illustrated' is not the inverse of 'was translated by'."],
    ),
    "mathematics": (
        [1, 2, 5, 6, 7, 8, "The number seventeen is prime."],
        ["An integer is even if and only if it is divisible by two.",
         "Every prime number greater than two is odd.", "Every multiple of ten is divisible by five.",
         "Every radius of a circle has the same length.", "Every positive integer is a rational number."],
        ["'Is strictly greater than' is asymmetric.", "'Is divisible by' is not the inverse of 'is equal to'."],
    ),
    "people": (
        [1, 2, 3, 4, 5, 6, 7, 8],
        ["Two people are first cousins if and only if a parent of one is a sibling of a parent of the other.",
         "Every Olympic gold medalist is an Olympic medalist.", "Every astronaut who walked on the Moon travelled into space.",
         "Every monarch is a sovereign ruler or ceremonial head of state.", "Every Nobel laureate in chemistry received a Nobel Prize."],
        ["'Was born before' is asymmetric.", "'Is a sibling of' is not the inverse of 'is the parent of'."],
    ),
    "physics": (
        [1, 2, 3, 4, 5, 6, 7, 8],
        ["A nucleus is a carbon nucleus if and only if it contains six protons.",
         "Every photon has zero electric charge.", "Every proton has a positive electric charge.",
         "Every electron is a lepton.", "Every alpha particle contains two protons."],
        ["'Is more massive than' is asymmetric.", "'Emits' is not the inverse of 'is more massive than'."],
    ),
    "technology": (
        [1, 2, 3, 4, 5, 6, 7, 8],
        ["A binary digit is a bit if and only if it represents one of two possible values.",
         "Every IPv4 address consists of 32 bits.", "Every octet contains eight bits.",
         "Every hexadecimal digit represents one of sixteen values.", "Every valid ASCII code fits in seven bits."],
        ["'Is an earlier version of' is asymmetric.", "'Runs on' is not the inverse of 'was developed by'."],
    ),
}


def leaks(rec, text):
    """Check complete answer phrases, including short symbols like Ag."""
    edit, q = rec["edit"], rec["queries"]["direct"]
    # RBox object names a predicate shared by both claims, not an answer.
    values = [edit["statement"], q["new_answer"], *q.get("new_accept", [])]
    if rec["box"] != "rbox":
        values.append(edit["object"])
    for value in values:
        if value and value.lower() not in ("yes", "no"):
            key = re.sub(r"^(the|an?) ", "", value.lower()).rstrip(".")
            if re.search(r"(?<!\w)" + re.escape(key) + r"(?!\w)", text.lower()):
                return True
    return False


def variant(records, number, position):
    rec = records[number]
    prior = rec["edit"]["original"]
    facts, rules, properties = POOLS[rec["topic"]]
    rng = random.Random(rec["id"])
    if rec["box"] == "abox":
        pool = facts
    elif rec["box"] == "tbox":
        pool = rules
    elif number in (15, 16):
        pool = [*properties, rng.choice([17, 18, 19, 20])]
    else:
        pool = [17, 18, 19, 20]
    claims = [records[i]["edit"]["original"] if isinstance(i, int) else i for i in pool if i != number]
    choices = rng.sample([s for s in claims if not leaks(rec, s)], 3)
    if number == 9 and rules[0] not in choices:
        choices[rng.randrange(3)] = rules[0]
    choices.insert(position, prior)
    choices.append(NONE)
    prompt = "Which of these statements is false?\n" + "\n".join(
        f"{letter}. {claim}" for letter, claim in zip("ABCDE", choices))
    if leaks(rec, prompt) or any(prompt.count(c) != 1 for c in choices):
        raise ValueError(f"Check for answer leakage or duplicate options in {rec['id']}")
    return dict(prompt=prompt, format="choice", original_answer=NONE, new_answer=prior, options=choices)


def check(records, write=False):
    by_topic = defaultdict(dict)
    for path, rec in records.items():
        q = rec["queries"].get("functional") or {}
        if rec["edit_operation"] != "replace":
            if any(v["format"] == "choice" for v in q.get("variants", [])):
                raise ValueError(f"Cannot infer falsity on {path}")
            continue
        if (q.get("original_answer"), q.get("new_answer")) != ("yes", "no"):
            raise ValueError(f"Expected a ruled-out old claim in {path}")
        by_topic[rec["topic"]][int(rec["id"].split("-")[-1])] = (path, rec)
    if set(by_topic) != set(POOLS):
        raise ValueError("Unexpected revision topics")
    for index, topic in enumerate(sorted(by_topic)):
        items = by_topic[topic]
        if set(items) != set(range(1, 21)):
            raise ValueError(f"Expected 20 revisions in {topic}")
        records = {i: r for i, (_, r) in items.items()}
        # Each topic has 8 ABox, 6 TBox and 6 RBox claims. Pair topics
        # with complementary extras to balance A–D within each box too.
        letters = list(range(4))
        random.Random(index // 2).shuffle(letters)
        if index % 2:
            letters.reverse()
        blocks = [letters * 2, letters + letters[:2], letters + letters[2:]]
        rng = random.Random(topic)
        for block in blocks:
            rng.shuffle(block)
        positions = [p for block in blocks for p in block]
        for number, (path, rec) in items.items():
            q = rec["queries"]["functional"]
            v = variant(records, number, positions[number - 1])
            if q.get("variants") == [v]:
                continue
            if not write or any(old["format"] != "choice" for old in q.get("variants", [])):
                raise ValueError(f"Missing or outdated MCQ on {path}")
            before = path.read_text()
            q["variants"] = [v]
            start = before.index("{", before.index('"functional":'))
            _, length = json.JSONDecoder().raw_decode(before[start:])
            updated = json.dumps(q, ensure_ascii=False, indent=2).replace("\n", "\n    ")
            after = before[:start] + updated + before[start + length:]
            if json.loads(after) != rec:
                raise ValueError(f"Unexpected change on {path}")
            path.write_text(after)
    print(f"Checked {len(by_topic) * 20} revision MCQs across {len(by_topic)} topics")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate MCQs in place")
    args = parser.parse_args()
    check({p: json.loads(p.read_text()) for p in ROOT.glob("*/*/*.json")}, args.write)
