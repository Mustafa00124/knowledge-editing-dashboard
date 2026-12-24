"""Checks for the main contraction split, including intentional differences."""
import json
import unittest
from pathlib import Path

import question_formats
import validate

ROOT = Path(__file__).resolve().parent / 'records'


class ContractionPairs(unittest.TestCase):
    def test_pairing_and_answers(self):
        files = sorted(ROOT.glob('*/delete/*.json'))
        self.assertEqual(len(files), 200)
        for path in files:
            rec = json.loads(path.read_text())
            with self.subTest(record=rec['id']):
                rid = rec['id'].replace('-delete-', '-replace-')
                self.assertEqual(rec['paired_with'], rid)
                rev = json.loads((ROOT / rec['topic'] / 'replace' / (rid + '.json')).read_text())
                slot = int(rid[-4:])
                q = rec['queries']
                b = rev['queries']
                if slot <= 15:
                    self.assertEqual(rec['edit']['statement'], rev['edit']['original'])
                    for key in ('direct', 'contextual', 'paraphrase', 'cross_lingual'):
                        self.assertEqual(self.before(q[key]), self.before(b[key]))
                for key in ('unrelated_near', 'unrelated_far'):
                    self.assertEqual(q[key], b[key])
                self.assertEqual(validate.check_propositional(rec), [])
                self.assertEqual(validate.check_contextual(q['contextual'], rec), [])
                self.assertEqual(validate.check_checks(rec), [])
                for key, group in q.items():
                    for item in group if isinstance(group, list) else [group]:
                        self.assertEqual(question_formats.check_variants(key, item), [])
                        if key.startswith('unrelated') or key == 'propositional':
                            continue
                        for v in [item, *item.get('variants', [])]:
                            self.assertIsNotNone(v['original_answer'])
                            self.assertNotIn('new_accept', v)
                            if item.get('derivation') == 'joint':
                                self.assertIn(v['new_answer'], ('no', 'At least one must be withdrawn'))
                            else:
                                self.assertIsNone(v['new_answer'])
                for i, probe in enumerate(q['derived']):
                    if slot >= 16 or (slot == 15 and rec['topic'] in ('people', 'physics', 'technology')):
                        continue
                    if probe['derivation'] == 'joint' or b['derived'][i].get('inference_direction') == 'modus_tollens':
                        continue
                    if probe['fact'] == b['derived'][i]['fact']:
                        self.assertEqual(self.before(probe), self.before(b['derived'][i]))

    @staticmethod
    def before(group):
        return [(v['format'], v['prompt'], v['original_answer'], v.get('original_accept'), v.get('options'))
                for item in (group if isinstance(group, list) else [group])
                for v in [item, *item.get('variants', [])]]
