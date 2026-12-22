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
