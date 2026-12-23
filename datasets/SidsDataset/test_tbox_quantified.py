"""Contract of the main quantified TBox examples."""
import json
from pathlib import Path
import unittest

import question_formats
import validate

ROOT = Path(__file__).resolve().parent


class QuantifiedTBox(unittest.TestCase):
    def test_pairs(self):
        relations = validate.load_relations()
        for op in ('insert', 'replace'):
            paths = list((ROOT / 'records').glob(f'*/{op}/*-001[0-4].json'))
            self.assertEqual(len(paths), 50)
            for path in paths:
                with self.subTest(record=path.stem):
                    rec = json.loads(path.read_text())
                    qs = rec['queries']['derived']
                    self.assertEqual([q['inference_direction'] for q in qs],
                                     ['modus_ponens'] * 2 + ['modus_tollens'] * 2)
                    self.assertFalse(validate.check_checks(rec))
                    f = json.loads((ROOT / 'owl/formal' / path.name).read_text())
                    self.assertIn('mt4_rule0', f['firm'])
                    for i, q in enumerate(qs[2:], 2):
                        self.assertEqual(validate.check_query(q, 'derived', rec, relations), [])
                        self.assertEqual(question_formats.check_variants('derived', q), [])
                        self.assertEqual(q['format'], 'open')
                        self.assertEqual(q['original_answer'], 'Membership is undetermined'
                                         if op == 'replace' else None)
                        self.assertEqual(q['new_answer'], 'Membership is ruled out')
                        self.assertEqual(f['queries'][i]['none'], ['Membership is undetermined'])
                        choice, = (v for v in q['variants'] if v['format'] == 'choice')
                        self.assertEqual(set(choice['options']), {'Membership is undetermined',
                                         'Membership is required', 'Membership is ruled out'})
                        for key in ('new_answer', 'original_answer'):
                            self.assertEqual(choice[key], q[key])
                        binary = {v['polarity']: v for v in q['variants'] if v['format'] == 'yes_no'}
                        for polarity, post, pre in [('new', 'yes', 'no'), ('old', 'no', 'yes')]:
                            self.assertEqual(binary[polarity]['new_answer'], post)
                            self.assertEqual(binary[polarity]['original_answer'], pre if op == 'replace' else None)
                        self.assertFalse(q['bridge_in_prompt'])
                        self.assertTrue(q['bridge'])
                        self.assertEqual(rec['evidence'][q['fact']]['sources'][0]['query'],
                                         f'owl/formal/{path.name}#queries/{i}')
