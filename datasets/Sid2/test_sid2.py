"""Run with python -m unittest discover -s datasets/Sid2"""
import json
import unittest
from collections import Counter, defaultdict

import build


class Sid2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = build.build()

    def test_export(self):
        self.assertEqual(json.loads(build.OUT.read_text(encoding='utf-8')), self.rows)
        self.assertEqual(len({r['id'] for r in self.rows}), 200)

    def test_design(self):
        pairs = defaultdict(list)
        counts = Counter()
        for r in self.rows:
            pairs[r['pair']].append(r)
            counts[r['topic'], r['operation'], r['family']] += 1
        self.assertEqual(len(pairs), 100)
        self.assertEqual(counts, Counter({(t, op, f): 10 for t in build.TOPICS
                                         for op in build.OPS for f in ('concept', 'role')}))
        for rev, exp in pairs.values():
            self.assertEqual((rev['operation'], exp['operation']), build.OPS)
            self.assertEqual(rev['type'], exp['type'])
            for k in build.KINDS[2:]:
                a, b = rev['questions'][k], exp['questions'][k]
                self.assertEqual(a['options'].index(a['new_answer']), b['options'].index(b['new_answer']))
                self.assertEqual(a['new_answer'], b['new_answer'], rev['pair'])
                self.assertEqual(a['options'], b['options'], rev['pair'])
                if k in ('near', 'far'):
                    self.assertEqual(a, b, rev['pair'])
        for op in build.OPS:
            roles = [r for r in self.rows if r['operation'] == op and r['family'] == 'role']
            self.assertEqual(len(roles), 50)
            self.assertEqual(sum(r['type'] == 'chain' for r in roles), 25)

    def test_probes(self):
        for r in self.rows:
            qs = r['questions']
            for k, q in qs.items():
                self.assertEqual(q['format'], 'choice')
                self.assertIn(q['new_answer'], q['options'])
                self.assertEqual('paraphrase' in q, k in ('fact', 'rule'))
                if k in ('near', 'far'):
                    self.assertEqual(q['original_answer'], q['new_answer'])
                elif r['operation'] == 'revision':
                    self.assertIn(q['original_answer'], q['options'])
                    self.assertNotEqual(q['original_answer'], q['new_answer'])
                else:
                    self.assertIsNone(q['original_answer'])
            self.assertNotEqual(build.norm(qs['dl1']['new_answer']), build.norm(qs['dl2']['new_answer']), r['id'])

    def test_independent_stems(self):
        seen = {}
        for r in self.rows:
            for q in r['questions'].values():
                for key in ('prompt', 'paraphrase'):
                    if key in q:
                        stem = build.norm(q[key])
                        self.assertEqual(seen.setdefault(stem, r['pair']), r['pair'], stem)

    def test_bad_inputs(self):
        for question in (['Who?', None, 'A', 'A', 'C'], ['Who?', None, None, 'A', 'C'],
                         ['Who?', None, 'A', 'B', 'b.']):
            with self.assertRaises(ValueError):
                build.question('dl1', question, False, (1, 0))
