"""Descriptive checks on the current Sid Reasoning export. No model calls."""
from collections import Counter, defaultdict
import json
import re

import build


def phrase(s):
    return ' ' + re.sub(r'\W+', ' ', s.casefold()).strip() + ' '


def report(rows):
    stems = defaultdict(set)
    positions = defaultdict(Counter)
    for r in rows:
        dl = r['reasoning']
        probes = [('reasoning', dl), *r['locality'].items()]
        for e in r['interventions']:
            q = e['direct']
            probes.append((e['key'], q))
            if phrase(q['new_answer']) == phrase(e['reasoning_answer']):
                print('Direct copy', r['id'], e['key'], e['reasoning_answer'])
            for key, choices, answer in [('reasoning', dl, e['reasoning_answer']), ('direct', q, q['new_answer'])]:
                positions[r['operation'], r['family'], key, e['key']][choices['options'].index(answer)] += 1
        for kind, q in probes:
            for stem in [q['prompt']] + ([q['paraphrase']] if 'paraphrase' in q else []):
                stems[build.norm(stem)].add(r['pair'])
                for opt in q['options']:
                    if len(opt) > 2 and phrase(opt) in phrase(stem):
                        print('Inspect option in stem', r['id'], kind, repr(opt), stem)
    for stem, pairs in stems.items():
        if len(pairs) > 1:
            print('Repeated across pairs', sorted(pairs), stem)
    print('Distinct stems', len(stems))
    for k, pos in sorted(positions.items()):
        print(*k, 'ABCDE', [pos[i] for i in range(build.CHOICES)])


if __name__ == '__main__':
    report(json.loads(build.OUT.read_text(encoding='utf-8')))
