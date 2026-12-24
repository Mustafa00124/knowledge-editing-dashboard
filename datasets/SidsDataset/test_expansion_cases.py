"""Check the main rule expansions against BUILD_RULES §3h."""
import json
import unittest
from pathlib import Path

import criteria
import question_formats
import validate

ROOT = Path(__file__).resolve().parent


class ExpansionCases(unittest.TestCase):
    def test_abox_expansion_derived_count(self):
        paths = (ROOT / 'records').glob('*/insert/*.json')
        for path in paths:
            record = json.loads(path.read_text())
            if record['box'] != 'abox':
                continue
            with self.subTest(record=record['id']):
                questions = record['queries']['derived']
                self.assertEqual(validate.query_counts(record, path)['derived'], 4)
                self.assertEqual(len(questions), 4)
                self.assertEqual(len({q['prompt'] for q in questions}), 4)
                for question in questions:
                    self.assertFalse(question_formats.check_variants('derived', question))

    def test_abox_expansion_direct_and_derived_prompts_are_distinct(self):
        def prompts(question):
            return {''.join(c for c in item['prompt'].casefold() if c.isalnum())
                    for item in [question, *question.get('variants', [])]}

        for path in (ROOT / 'records').glob('*/insert/*.json'):
            record = json.loads(path.read_text())
            if record['box'] != 'abox':
                continue
            direct = prompts(record['queries']['direct'])
            for i, question in enumerate(record['queries']['derived']):
                with self.subTest(record=record['id'], query=i):
                    self.assertFalse(direct & prompts(question))

    def test_abox_expansion_preservation(self):
        records = [rec for path in (ROOT / 'records').glob('*/insert/*.json')
                   if (rec := json.loads(path.read_text()))['box'] == 'abox']
        self.assertEqual(len(records), 80)
        for result in criteria.check_locality(records):
            self.assertEqual(result['items'], [])
        for rec in records:
            for key in ('unrelated_near', 'unrelated_far'):
                with self.subTest(record=rec['id'], key=key):
                    question, = rec['queries'][key]
                    self.assertFalse(question_formats.check_variants(key, question))
                    binary = [v['reference'] for v in [question, *question['variants']]
                              if v['format'] == 'yes_no']
                    self.assertCountEqual(binary, ['yes', 'no'])

    def test_one_to_one_expansions(self):
        for split, slot in [('records', '0004'), ('dev', 'd102')]:
            paths = sorted((ROOT / split).glob(f'*/insert/*-insert-{slot}.json'))
            self.assertEqual({p.parent.parent.name for p in paths},
                             {p.parent.parent.name for p in (ROOT / split).glob('*/insert/*.json')})
            self.assertEqual(validate.pair_errors(paths), [])
            for path in paths:
                record = json.loads(path.read_text())
                with self.subTest(record=record['id']):
                    self.assertIn(record['fictional'], ('subject', 'subject_object'))
                    self.assertEqual(validate.check_checks(record), [])
                    formal = json.loads((ROOT / 'owl/formal' / path.name).read_text())
                    self.assertFalse(formal['original'])

    def test_inserted_and_stored_bridges(self):
        rec = {'edit_operation': 'insert', 'edit': {'statement': 'A is in B. B is in France.'},
               'queries': {'derived': [{'bridge': ['B is in France.', 'France is in Europe.']}]}}
        self.assertEqual(validate.facts_to_check(rec), ['France is in Europe.'])
        rec['edit_operation'] = 'replace'
        self.assertEqual(validate.facts_to_check(rec), ['B is in France.', 'France is in Europe.'])

    def test_question_premises_are_local(self):
        given = 'Bergen is harbour-sworn to Kyoto.'
        stored = 'Kyoto is in Japan.'
        q = {'bridge': [given, stored], 'premises': [given], 'bridge_in_prompt': False}
        self.assertEqual(validate.unstated_facts(q), [stored])
        self.assertEqual(validate.unstated_facts({'bridge': [given]}), [given])

    def test_main_tbox_context_and_locality(self):
        records = [json.loads(p.read_text()) for p in
                   (ROOT / 'records').glob('*/insert/*.json')]
        records = [r for r in records if r['box'] == 'tbox']
        self.assertEqual(len(records), 60)
        self.assertFalse(criteria.check_locality(records)[0]['items'])
        for key in ('contextual', 'unrelated_near', 'unrelated_far'):
            seen = set()
            for record in records:
                with self.subTest(record=record['id'], key=key):
                    item = record['queries'][key]
                    if key == 'contextual':
                        self.assertFalse(validate.check_contextual(item, record))
                        text = item['context']
                        direct = record['queries']['direct']
                        for original, prefixed in zip([direct] + direct['variants'],
                                                      [item] + item['variants']):
                            self.assertEqual(prefixed['prompt'], text + ' ' + original['prompt'])
                    else:
                        item, = item
                        text = item['prompt']
                        self.assertNotIn(item['reference'].casefold(),
                                         [q['new_answer'].casefold() for q in record['queries']['derived']])
                    self.assertFalse(question_formats.check_variants(key, item))
                    self.assertNotIn(text, seen)
                    seen.add(text)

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
        self.assertFalse(edit.get('members'))
        self.assertFalse(edit.get('states'))
        stored = {c['fact'] for c in record['checks']}
        for first, second in zip(questions[:2], questions[2:]):
            if first.get('inference_direction') == 'modus_ponens':
                self.assertEqual(second['inference_direction'], 'modus_tollens')
                self.assertEqual(second['edit_subtype'], first['edit_subtype'])
                self.assertEqual(second['hops'], 1 + len(second['bridge']))
                continue
            for key in ('inference', 'derivation', 'edit_subtype', 'hops'):
                self.assertEqual(first[key], second[key], key)
            self.assertNotEqual(set(first['bridge']), set(second['bridge']))
            self.assertNotEqual(first['fact'], second['fact'])
        for q in questions:
            supplied = set(q.get('premises', []))
            self.assertEqual(q['bridge_in_prompt'], all(b in supplied for b in q['bridge']))
            self.assertEqual(q['hops'], 1 + len(q['bridge']))
            forms = [q, *q.get('variants', [])]
            self.assertEqual({v['format'] for v in forms}, {'open', 'choice', 'yes_no'})
            if supplied:
                prefix = ' '.join(q['premises']) + ' '
                for v in forms:
                    self.assertTrue(v['prompt'].startswith(prefix), v['prompt'])
            if q.get('inference_direction') == 'modus_tollens':
                mcq, = (v for v in forms if v['format'] == 'choice')
                self.assertNotEqual(mcq['prompt'], q['prompt'])
                self.assertTrue(all(o in mcq['prompt'] for o in mcq['options']))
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
        self.assertFalse(validate.check_checks(record))
        for query, encoded in zip(questions, formal['queries']):
            self.assertEqual(bool(query.get('premises')), bool(encoded.get('given')))
            for sentence in query.get('premises', []):
                self.assertNotIn(sentence, edit['statement'])
        if record['box'] == 'rbox':
            self.assertNotIn(';', edit['axiom'])
            self.assertEqual(len(formal['edit']), 1)
        if record['box'] == 'tbox':
            import reason
            self.assertTrue(formal['edit'])
            for axiom in formal['edit']:
                self.assertIn(reason.D.parse_axiom(axiom)[0], ('equiv', 'sub'))
            for q in questions:
                if q.get('inference_direction') != 'modus_tollens':
                    self.assertTrue(q.get('premises'))
            # Changing the wording or distractors alone leaves the same query.
            def target(q):
                return q.get('find'), q.get('choices'), q.get('ask'), q.get('mode')

            for first, follow_up in ((0, 1), (2, 3)):
                self.assertNotEqual(target(formal['queries'][first]),
                                    target(formal['queries'][follow_up]))



if __name__ == '__main__':
    unittest.main()
