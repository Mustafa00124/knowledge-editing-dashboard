"""Keep TBox classification prompts separate from the rules used to reason about them."""
import json
import unittest
from pathlib import Path

import validate

ROOT = Path(__file__).resolve().parent


class TBoxWording(unittest.TestCase):
    def test_classification_and_rule(self):
        for topic, main, term in [('physics', '0009', 'asteroid belt'), ('history', '0010', 'AD 68')]:
            for split, slot in [('records', main), ('dev', 'd105')]:
                for op in ('insert', 'delete', 'replace'):
                    path = ROOT / split / topic / op / f'{topic}-{op}-{slot}.json'
                    with self.subTest(record=path.stem):
                        rec = json.loads(path.read_text())
                        queries = rec['queries']
                        for field in ('statement', 'original'):
                            self.assertNotIn('(', rec['edit'].get(field, ''))
                        if path.stem in ('physics-replace-0009', 'physics-delete-0009'):
                            # The orbital region is now the edited criterion itself
                            # (the contraction removes the revision's original definition).
                            self.assertIn('≡', rec['edit']['axiom'])
                            self.assertEqual(rec['relation'], 'lies_in_region')
                            for key in ('old_object', 'object') if op == 'replace' else ('object',):
                                self.assertIn(term, rec['edit'][key])
                            continue
                        for key in ('direct', 'functional', 'contextual', 'paraphrase', 'cross_lingual'):
                            text = json.dumps(queries.get(key), ensure_ascii=False)
                            self.assertNotRegex(text, r'asteroid belt|小行星带|asteroides|\b(?:27|68|69|96)\b')
                        for item in queries['derived']:
                            if item.get('inference_direction') == 'modus_tollens':
                                self.assertIn('68', ' '.join(item['chain']))
                            elif item['derivation'] == 'inheritance':
                                expected = 'AD 69' if 'LateFirstCentury' in item['axiom'] else term
                                self.assertTrue(any(expected in s and s.endswith('(catalogue)')
                                                    for s in item['chain'][:-1]))

    def test_excluded_alternative_in_expansion(self):
        rec = json.loads((ROOT / 'records/history/insert/history-insert-0010.json').read_text())
        self.assertEqual(validate.check_propositional(rec), [])
        item = next(q for q in rec['queries']['propositional'] if q['polarity'] == 'old')
        item['new_answer'] = 'false' if item['new_answer'] == 'true' else 'true'
        self.assertTrue(validate.check_propositional(rec))
