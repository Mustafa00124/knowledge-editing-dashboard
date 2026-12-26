"""Build the shared MCQ record export from the ten author files. Python 3.9+."""
from collections import Counter
from functools import lru_cache
import argparse
import json
from pathlib import Path
from random import Random
import re
from unicodedata import normalize

ROOT = Path(__file__).resolve().parent
TOPICS = ("biology", "chemistry", "geography", "literature", "technology")
OPS = ("revision", "expansion")
TYPES = ("subsumption " * 3 + "existential " * 3 + "universal " * 2 + "equivalence " * 2
         + "chain " * 5 + "inverse inverse symmetry transitivity subproperty").split()
KINDS = ("fact", "rule", "dl1", "dl2", "near", "far")
OUT = ROOT / "records.json"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(s):
    return isinstance(s, str) and bool(s.strip()) and s.strip() == s


def norm(s):
    return re.sub(r'\s+', ' ', normalize('NFC', s).casefold()).strip(' .?!')


@lru_cache(maxsize=None)
def positions(topic, op, family, kind):
    """Within a ten-slot cell each position wins three or four times.
    Use independent permutations for each probe, rotating the surplus by topic.
    """
    rng = Random(f"sid2/{topic}/{op}/{family}/{kind}")
    extra = (TOPICS.index(topic) + KINDS.index(kind) + OPS.index(op) + (family == 'role')) % 3
    order = [0, 1, 2] * 3 + [extra]
    rng.shuffle(order)
    # Balance previous answers too. Use each directed old/new pair once per
    # six items, with a random orientation of the remaining three-cycle.
    shift = rng.choice((1, 2))
    offsets = {}
    for i in range(3):
        offsets[i] = [1, 2, shift] + ([3-shift] if i == extra else [])
        rng.shuffle(offsets[i])
    return tuple((i, (i + offsets[i].pop()) % 3) for i in order)


def question(kind, raw, expansion, position):
    locality = kind in ('near', 'far')
    if locality:
        prompt, new, *others = raw
        old, para = new, None
    else:
        prompt, para, old, new, *others = raw
        require((old is None) == expansion, f"{kind} original answer")
        if not expansion:
            others.insert(0, old)
    require(text(prompt), f"{kind} missing prompt")
    require(text(para) and norm(prompt) != norm(para) if kind in ('fact', 'rule')
            else para is None, f"{kind} paraphrase")
    require(len(others) == 2 and all(map(text, [new, *others])) and
            len(set(map(norm, [new, *others]))) == 3, f"{kind} invalid options {raw}")
    i, j = position
    choices = [None] * 3
    choices[i], choices[j], choices[3-i-j] = new, *others
    result = dict(format="choice", prompt=prompt, options=choices, original_answer=old, new_answer=new)
    if para:
        result["paraphrase"] = para
    return result


def record(t, op, n, raw):
    expansion = op == 'expansion'
    family = 'concept' if n <= 10 else 'role'
    slot = f"{n:02d}"
    require(raw['slot'] == slot and raw['type'] == TYPES[n-1], "wrong slot or type")
    require(all(text(raw[k]) for k in ('title', 'basis', 'after')), "missing metadata")
    require(isinstance(raw['premises'], list) and raw['premises'] and
            all(map(text, raw['premises'])), "missing background")
    if expansion:
        require(raw['before'] is None and set(raw['support']) == {'fact', 'rule'}
                and all(map(text, raw['support'].values()))
                and len(set(raw['support'].values())) == 2, "missing or duplicate support")
    else:
        require(text(raw['before']) and norm(raw['before']) != norm(raw['after'])
                and 'support' not in raw, "invalid revision")
    require(len(raw['dl']) == 2, "expected two consequences")
    sources = (raw['fact'], raw['rule'], *raw['dl'], raw['near'], raw['far'])
    qs = {}
    for k, q in zip(KINDS, sources):
        # The paired scenarios share the same DL and locality answer positions.
        schedule = op if k in ('fact', 'rule') else 'revision'
        position = positions(t, schedule, family, k)[(n-1) % 10]
        qs[k] = question(k, q, expansion, position)
    stems = [q[f] for q in qs.values() for f in ('prompt', 'paraphrase') if f in q]
    require(len(set(map(norm, stems))) == 8, "duplicate probe")
    pair = f"{t}-{slot}"
    return dict(id=f"{pair}-{op}", pair=pair, topic=t, family=family, operation=op,
                **{k: raw[k] for k in ('title', 'type', 'premises', 'before', 'after', 'basis')},
                support=raw.get('support'), questions=qs)


def load(t, op):
    data = json.loads((ROOT / op / f"{t}.json").read_text(encoding="utf-8"))
    require(len(data) == 20, f"{t} {op} expected 20 records, got {len(data)}")
    rows = []
    for n, raw in enumerate(data, 1):
        try:
            rows.append(record(t, op, n, raw))
        except (KeyError, TypeError, ValueError) as e:
            raise ValueError(f"{t} {op} {n:02d} {e}") from e
    return rows


def build():
    rows = [r for t in TOPICS for op in OPS for r in load(t, op)]
    by_id = {r['id']: r for r in rows}
    for r in rows:
        if r['operation'] != 'expansion':
            continue
        source = by_id[r['pair'] + '-revision']
        for k in KINDS[2:]:
            ref, q = source['questions'][k], r['questions'][k]
            require(ref['new_answer'] == q['new_answer'] and set(ref['options']) == set(q['options']),
                    f"{r['pair']} {k} must match choices and target across operations")
            q['options'] = ref['options'].copy()
            if k in ('near', 'far'):
                require(q == ref, f"{r['pair']} keep {k} control fixed")
    for op in OPS:
        for family in ('concept', 'role'):
            group = [r for r in rows if r['operation'] == op and r['family'] == family]
            print(op, family, len(group), dict(Counter(r['type'] for r in group)))
            for k in KINDS:
                pos = Counter(q['options'].index(q['new_answer']) for q in
                              (r['questions'][k] for r in group))
                require(sorted(pos.values()) == [16, 17, 17], f"unbalanced {k} {pos}")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check the export without writing it")
    args = parser.parse_args()
    content = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        require(OUT.read_text(encoding="utf-8") == content, "stale records.json")
    else:
        tmp = OUT.with_suffix('.tmp')
        tmp.write_text(content, encoding='utf-8')
        tmp.replace(OUT)
    print("200 records · 100 pairs · 400 edits · 2,400 MCQ instances")
