"""Coverage, rule direction and truth conditions for revision probes."""
import json
import re
import unittest
from collections import Counter

import implication_queries as iq
import validate


class RevisionImplications(unittest.TestCase):
    def test_all_main_revisions(self):
        names, boxes = set(), Counter()
        for path in (iq.ROOT / 'records').glob('*/replace/*.json'):
            rec = json.loads(path.read_text())
            boxes[rec['box']] += 1
            with self.subTest(record=rec['id']):
                self.assertEqual(validate.check_propositional(rec), [])
                items = rec['queries']['propositional']
                self.assertEqual([q['form'] for q in items], ['not', 'and', 'or', *iq.FORMS])
                for q in items[3:]:
                    self.assertEqual(validate.check_propositional_item(q, rec), [])
                    prompt = q['prompt']
                    self.assertIn('Answer True, False, or Unknown.', prompt)
                    name, repeated = re.findall(r'beacon ([A-Z]{6})', prompt)
                    self.assertEqual(name, repeated)
                    self.assertNotIn(name, names)
                    names.add(name)
                    mp = q['form'] == 'modus_ponens'
                    claim = rec['edit']['statement' if mp else 'original'].removesuffix('.')
                    self.assertIn(f'“{claim}”', prompt)
                    self.assertEqual(prompt.index(claim) < prompt.index(name), mp)
                    # Enumerate both possible values of Q under the one-way rule.
                    for field, p in [('original_answer', not mp), ('new_answer', mp)]:
                        possible = {v for v in (False, True)
                                    if ((not p or v) if mp else (not v or p))}
                        gold = 'unknown' if len(possible) == 2 else str(possible.pop()).lower()
                        self.assertEqual(q[field], gold)
        self.assertEqual(boxes, {'abox': 80, 'tbox': 60, 'rbox': 60})

    def test_all_main_abox_and_tbox_contractions(self):
        count = 0
        for path in (iq.ROOT / 'records').glob('*/delete/*.json'):
            rec = json.loads(path.read_text())
            items = rec['queries']['propositional']
            if rec['box'] == 'rbox':
                self.assertEqual([q['form'] for q in items], ['not', 'and', 'or'])
                continue
            count += 1
            with self.subTest(record=rec['id']):
                self.assertEqual([q['form'] for q in items], ['not', 'and', 'or', *iq.FORMS])
                claim = rec['edit']['original'].removesuffix('.')
                for q in items[3:]:
                    self.assertEqual(q, iq.implication(rec, q['form']))
                    self.assertIn(f'“{claim}”', q['prompt'])
                    mp = q['form'] == 'modus_ponens'
                    # P is true before the contraction: P -> Q gives Q, Q -> not P gives not Q.
                    self.assertEqual(q['original_answer'], 'true' if mp else 'false')
                    self.assertEqual(q['new_answer'], 'unknown')
                    self.assertEqual(q['polarity'], 'old')
                    self.assertEqual(q['prompt'].index(claim) < q['prompt'].index('beacon'), mp)
        self.assertEqual(count, 140)

    def test_invalid_gold_or_preserved_original(self):
        rec = json.loads(next((iq.ROOT / 'records').glob('*/replace/*.json')).read_text())
        tollens = rec['queries']['propositional'][-1]
        tollens['new_answer'] = 'true'
        self.assertTrue(validate.check_propositional(rec))
        rec['queries']['functional']['new_answer'] = 'yes'
        with self.assertRaises(ValueError):
            iq.implication(rec, 'modus_tollens')


class ExpansionImplications(unittest.TestCase):
    def test_main_expansions(self):
        names = {re.search(r'beacon ([A-Z]{6})', q['prompt'])[1]
                 for path in iq.ROOT.glob('records/*/replace/*.json')
                 for q in json.loads(path.read_text())['queries']['propositional'][3:]}
        boxes = Counter()
        for path in sorted(iq.ROOT.glob('records/*/insert/*.json')):
            rec = json.loads(path.read_text())
            boxes[rec['box']] += 1
            with self.subTest(record=rec['id']):
                self.assertEqual(validate.check_propositional(rec, path), [])
                items = rec['queries']['propositional']
                self.assertEqual([q['form'] for q in items], ['not', 'and', 'or', *iq.FORMS])
                claims = set()
                for q in items[3:]:
                    mp = q['form'] == 'modus_ponens'
                    name, repeated = re.findall(r'beacon ([A-Z]{6})', q['prompt'])
                    self.assertEqual(name, repeated)
                    self.assertNotIn(name, names)
                    names.add(name)
                    fact = re.search('“(.+)”', q['prompt'])[1]
                    claims.add(fact)
                    if rec['box'] == 'tbox':
                        self.assertEqual(rec['edit']['statement'].removesuffix('.'), fact)
                        self.assertFalse(rec['edit'].get('members'))
                        for question in rec['queries']['derived']:
                            for premise in question.get('premises', []):
                                self.assertNotIn(premise.casefold(), fact.casefold())
                    beacon = f'the fictional beacon {name} is lit'
                    rule = (f'If the statement “{fact}” is true, then {beacon}.' if mp else
                            f'If {beacon}, then the statement “{fact}” is false.')
                    self.assertTrue(q['prompt'].startswith(rule))
                    self.assertIsNone(q['original_answer'])
                    self.assertEqual(q['polarity'], 'new')
                    for premises in [(False, True), (True,)]:
                        possible = {v for p in premises for v in (False, True)
                                    if ((not p or v) if mp else (not v or not p))}
                        if len(premises) == 2:
                            self.assertEqual(possible, {False, True})
                        else:
                            self.assertEqual({str(v).lower() for v in possible}, {q['new_answer']})
                self.assertEqual(len(claims), 1)
        self.assertEqual(boxes, {'abox': 80, 'tbox': 60, 'rbox': 60})
        self.assertEqual(len(names), 800)
