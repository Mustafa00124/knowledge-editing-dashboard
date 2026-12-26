"""Descriptive controls for the authored MCQs. Flags are candidates for reading."""
from collections import Counter, defaultdict
import json
import re

import build


def phrase(s):
    return ' ' + re.sub(r'\W+', ' ', s.casefold()).strip() + ' '


def report(rows):
    stems = defaultdict(set)
    pairs = defaultdict(dict)
    for r in rows:
        pairs[r['pair']][r['operation']] = r
        for kind, q in r['questions'].items():
            for stem in [q['prompt']] + ([q['paraphrase']] if 'paraphrase' in q else []):
                stems[phrase(stem)].add(r['pair'])
                for y in {q['original_answer'], q['new_answer']}:
                    if y and len(y) >= 3 and phrase(y) in phrase(stem):
                        print('Inspect answer in stem', r['id'], kind, repr(y), stem)
            if kind not in ('dl1', 'dl2'):
                continue
            for arm in ('fact', 'rule'):
                target = q['new_answer']
                if phrase(target) == phrase(r['questions'][arm]['new_answer']):
                    print('Inspect direct copy', r['id'], kind, arm, target)
                if r['support'] and len(target) >= 3 and phrase(target) in phrase(r['support'][arm]):
                    print('Inspect support', r['id'], kind, arm, target)
    for stem, ids in stems.items():
        if len(ids) > 1:
            print('Repeated across pairs', sorted(ids), stem)
    print('Distinct normalized stems', len(stems))
    for topic in build.TOPICS:
        counts = Counter()
        for pair in pairs.values():
            if pair['revision']['topic'] != topic:
                continue
            rev, exp = (pair[op]['questions'] for op in build.OPS)
            for k in ('dl1', 'dl2'):
                counts['DL gold'] += rev[k]['new_answer'] == exp[k]['new_answer']
                counts['DL choices'] += rev[k]['options'] == exp[k]['options']
            for k in ('near', 'far'):
                counts[k] += rev[k] == exp[k]
        print('Matched across operations', topic, dict(counts))
    for op in build.OPS:
        for family in ('concept', 'role'):
            group = [r for r in rows if r['operation'] == op and r['family'] == family]
            for k in build.KINDS:
                qs = [r['questions'][k] for r in group]
                positions = Counter('ABC'[q['options'].index(q['new_answer'])] for q in qs)
                lengths = Counter('tie' if sum(len(x) == len(q['new_answer']) for x in q['options']) > 1
                                  else sorted(map(len, q['options'])).index(len(q['new_answer'])) + 1 for q in qs)
                print(op, family, k, 'positions', dict(positions), 'gold length rank', dict(lengths))


if __name__ == '__main__':
    report(json.loads(build.OUT.read_text(encoding='utf-8')))
