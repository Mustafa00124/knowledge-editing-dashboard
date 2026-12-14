"""Check the main rule expansions against BUILD_RULES §3h."""
import json
import unittest
from pathlib import Path

import question_formats
import validate

ROOT = Path(__file__).resolve().parent


class ExpansionCases(unittest.TestCase):
    def test_main_rule_expansions(self):
        seen = set()
        for path in sorted((ROOT / 'records').glob('*/insert/*.json')):
            record = json.loads(path.read_text())
            if record['box'] not in ('tbox', 'rbox'):
                continue
            seen.add(record['box'])
            with self.subTest(record=record['id']):
                self.check_cases(path, record)
        self.assertEqual(seen, {'tbox', 'rbox'})

    def check_cases(self, path, record):
        questions = record['queries']['derived']
        self.assertEqual(validate.query_counts(record, path)['derived'], 4)
        self.assertEqual(len(questions), 4)
        self.assertEqual(len({q['prompt'] for q in questions}), 4)
        edit = record['edit']
        if record['box'] == 'tbox':
            self.assertEqual(len(edit['members']), 2)
            self.assertEqual(len(set(edit['members'])), 2)
            for member in edit['members']:
                self.assertIn(member.casefold(), edit['statement'].casefold())

        # A stored bridge may be shared, e.g. Stockholm is in Sweden.
        supplied = {s['sentence'] for s in edit.get('states', [])}
        for sentence in supplied:
            # The evaluation strips these exact sentences from rule-only hints.
            self.assertIn(sentence, edit['statement'])
        stored = {c['fact'] for c in record['checks']}
        for first, second in zip(questions[:2], questions[2:]):
            for key in ('inference', 'derivation', 'edit_subtype', 'hops'):
                self.assertEqual(first[key], second[key], key)
            self.assertNotEqual(set(first['bridge']), set(second['bridge']))
            self.assertNotEqual(first['fact'], second['fact'])
        for q in questions:
            self.assertFalse(q['bridge_in_prompt'])
            self.assertTrue(q['bridge'])
            for bridge in q['bridge']:
                self.assertTrue(bridge in stored or bridge in supplied or
                                bridge in edit['statement'], bridge)
            self.assertEqual(record['evidence'][q['fact']]['claim'], 'derived')
            self.assertFalse(question_formats.check_variants('derived', q))
            for form in [q, *q.get('variants', [])]:
                self.assertIsNone(form['original_answer'])
                self.assertTrue(form['new_answer'])
        formal = json.loads((ROOT / 'owl' / 'formal' / path.name).read_text())
        self.assertEqual([q['q'] for q in formal['queries']], [0, 1, 2, 3])


if __name__ == '__main__':
    unittest.main()
