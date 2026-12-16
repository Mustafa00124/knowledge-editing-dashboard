"""Add the missing rule steps to the reasoning chains (2026-12-16).

A chain lists the stored facts and the edit but, in ABox records, almost never the catalogued rule that links them
("Saturn is a terrestrial planet. So it orbits inside the asteroid belt." leaves out "Every terrestrial planet orbits
the Sun inside the asteroid belt."). HermiT's justification of each derived question (owl/justifications.json) lists
the rules it used; this adds one step per rule the chain does not already state, as "<sentence> (catalogue)" just
before the conclusion. Sentences: staging/rule_sentences.py.

A chain already states its rules when it has as many "(catalogue)" steps as the justification has rules; in a TBox
or RBox record the edit is itself a rule and is not counted (the justification lists it as the edit). Premise
questions (belief set revision) state their premises as stored facts and are left alone.

    python3 staging/add_rule_steps.py           # dry run: counts and samples
    python3 staging/add_rule_steps.py --write
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).parent))
from rule_sentences import RULES  # noqa: E402

RULE_ROLES = ('rbox', 'concept', 'definition')
TEMP = ("A star whose surface is hotter than the Sun's is hotter than the Sun; one whose surface is cooler is cooler "
        "than the Sun.")
# Chains that state some of their rules already, checked by hand: what is still missing.
STILL_MISSING = {
    ('physics-insert-0014', 1): [TEMP],     # states the inverse; not the step from surface temperature to the Sun
    ('physics-replace-0014', 1): [TEMP],
    ('finance-replace-d106', 1): [],        # its catalogue step states both headquartered->based and the location chain
    # a shortcut rule replaced by hand with the two rules the reasoner chains (monsoon -> tropical -> warm, ...)
    ('geography-delete-0001', 3): [], ('geography-insert-0001', 1): [], ('geography-replace-0001', 1): [],
    ('people-insert-0005', 0): [],
    ('physics-insert-0014', 3): [TEMP], ('physics-replace-0014', 3): [TEMP],
    ('physics-replace-0019', 1): [RULES['Asym(more_massive_than)']],     # states the inverse, not the asymmetry
    ('physics-replace-0019', 3): [RULES['Asym(more_massive_than)']],
    # a merged rule split by hand into the two the reasoner chains (Peace laureate -> awarded in Norway -> presenter)
    ('people-replace-0001', 3): [], ('people-insert-0001', 3): [], ('people-replace-d101', 3): [],
    ('people-insert-d101', 3): [], ('people-delete-0001', 3): [], ('people-delete-d101', 3): [],
    ('people-replace-0005', 0): [],
}
# Conclusions that carried the rule inside them, or lacked "So": the conclusion without the rule.
CONCLUSION = {
    ('geography-insert-0001', 2): 'So the Ashkeld is all year.',
    ('geography-insert-0003', 2): 'So the Garrenoch is in summer.',
}
UNDECIDED = []      # chains that state some but not all of their rules and are not in STILL_MISSING yet
TAGGED = re.compile(r'\((catalogue|rule)\)\s*$')


def main_justification(q):
    main = q.get(q.get('main') or 'post') or {}
    for world in main.values():
        if world.get('justifications'):
            return world['justifications'][0]
    return None


def rules_used(js):
    out = []
    for it in js['items']:
        if it['role'] in RULE_ROLES and it['axiom'] not in out:
            out.append(it['axiom'])
    return out


def plan(record, jrec):
    """[(question index, sentences to add)] for one record."""
    ders = record['queries'].get('derived') or []
    out = []
    for q in jrec.get('queries', []):
        i = q['q']
        if i >= len(ders):
            continue
        d = ders[i]
        if d.get('inference') == 'premise' or not d.get('chain'):
            continue
        js = main_justification(q)
        if js is None:
            continue
        rules = rules_used(js)
        stated = [s for s in d['chain'] if TAGGED.search(s)]
        if not rules or len(stated) >= len(rules):
            continue
        have = {s.lower() for s in d['chain']}
        add = [RULES[a] for a in rules if f'{RULES[a]} (catalogue)'.lower() not in have]
        if stated:          # some rules stated already: only what the hand check says is missing
            if (record['id'], i) not in STILL_MISSING:
                UNDECIDED.append((record['id'], i, [(x, RULES[x]) for x in rules], d['chain']))
                continue
            add = STILL_MISSING[(record['id'], i)]
        if add:
            out.append((i, add, bool(stated)))
    return out


def insert(chain, sentences, key=None):
    """Before the conclusion (the last step), which starts with "So"."""
    last = CONCLUSION.get(key) or chain[-1]
    if not last.startswith('So'):
        last = 'So ' + last      # the conclusions without "So" all begin with a name
    return chain[:-1] + [f'{s} (catalogue)' for s in sentences] + [last]


def main():
    write = '--write' in sys.argv
    J = json.loads((ROOT / 'owl' / 'justifications.json').read_text())['records']
    files = sorted(ROOT.glob('records/*/*/*.json')) + sorted(ROOT.glob('dev/*/*/*.json'))
    n_q = n_r = n_steps = 0
    review = []
    samples = []
    for f in files:
        r = json.loads(f.read_text())
        jrec = J.get(r['id'])
        if not jrec:
            continue
        todo = plan(r, jrec)
        if not todo:
            continue
        n_r += 1
        for i, add, partial in todo:
            d = r['queries']['derived'][i]
            if partial:
                review.append((r['id'], i, add, d['chain']))
            new = insert(d['chain'], add, (r['id'], i))
            if len(samples) < 12 and (not samples or samples[-1][0] != r['id']):
                samples.append((r['id'], i, new))
            d['chain'] = new
            n_q += 1
            n_steps += len(add)
        if write:
            f.write_text(json.dumps(r, indent=2, ensure_ascii=False) + '\n')
    print(f'{"wrote" if write else "would add"} {n_steps} rule steps to {n_q} questions in {n_r} records; '
          f'{len(review)} questions already stated some rules (check):')
    for rid, i, add, ch in review:
        print(f'  {rid} derived[{i}] adds {add}')
        for s in ch:
            print(f'      - {s}')
    if UNDECIDED:
        print(f'{len(UNDECIDED)} chains state some rules; decide in STILL_MISSING:')
        for rid, i, rules, ch in UNDECIDED:
            print(f'  {rid} derived[{i}]')
            for ax, sent in rules:
                print(f'      rule: {sent}   [{ax}]')
            for s in ch:
                print(f'      - {s}')
    if not write:
        for rid, i, ch in samples:
            print(f'== {rid} derived[{i}]')
            for s in ch:
                print(f'      - {s}')


if __name__ == '__main__':
    main()
