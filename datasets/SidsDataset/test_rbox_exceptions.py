"""Main RBox revision checks for exception-based original beliefs."""
import json
import unittest
from pathlib import Path
from unittest.mock import Mock

import question_formats
import reason
import validate

ROOT = Path(__file__).resolve().parent


class RuleExceptions(unittest.TestCase):
    def test_revision_reasoning_choices(self):
        for path in (ROOT / 'records').glob('*/replace/*.json'):
            rec = json.loads(path.read_text())
            if rec['box'] != 'rbox':
                continue
            for i, q in enumerate(rec['queries']['derived']):
                with self.subTest(record=rec['id'], question=i):
                    choice, = [v for v in q['variants'] if v['format'] == 'choice']
                    options = choice['options']
                    self.assertNotEqual(choice['prompt'], q['prompt'])
                    self.assertTrue(all(opt in choice['prompt'] for opt in options))
                    self.assertEqual(len(set(options)), len(options))
                    self.assertEqual(question_formats.check_variants('derived', q), [])
                    gold = choice.get('new_answer')
                    if gold and ', ' in gold:
                        self.assertGreaterEqual(sum(o.count(', ') == gold.count(', ') for o in options), 3)
                        self.assertIn(choice['original_answer'], options)
                        self.assertIn(' / '.join(options), choice['prompt'])
                    if q.get('inference_direction') == 'modus_tollens':
                        self.assertEqual(set(options), {'Required', 'Ruled out', 'Undetermined'})
                        self.assertIn(', '.join(options[:-1]) + ', or ' + options[-1], choice['prompt'])

    def test_original_and_answer_keys(self):
        paths = sorted(p for p in (ROOT / 'records').glob('*/replace/*.json')
                       if p.stem[-4:] in {'0016', '0017', '0018', '0019', '0020'})
        self.assertEqual(len(paths), 50)
        for path in paths:
            with self.subTest(record=path.stem):
                rec = json.loads(path.read_text())
                edit, queries = rec['edit'], rec['queries']
                self.assertEqual(edit['old_object'], f"¬({edit['axiom']})")
                self.assertIn(edit['original'], rec['evidence'])
                formal = reason.D.load_formal(path.stem)
                self.assertTrue(formal['original'][0].startswith('not '))
                # role-chain slots 0017 and 0019 keep a compatible rule only when the topic has one
                if path.stem[-4:] not in {'0017', '0019'} or 'compatible_rule' in formal.get('background', {}):
                    self.assertIn('compatible_rule', formal['firm'])
                self.assertNotIn('compatible_rule', formal['gives_up'])
                self.assertEqual(formal['functional']['mode'], 'counterexample')
                self.assertEqual([formal['functional']['ask']], formal['edit'])
                self.assertEqual(validate.check_propositional(rec), [])
                for q in queries['propositional']:
                    self.assertEqual(validate.check_propositional_item(q, rec), [])
                for key, pair in [('direct', ('no', 'yes')), ('functional', ('yes', 'no'))]:
                    item = queries[key]
                    self.assertEqual((item['original_answer'], item['new_answer']), pair)
                self.assertEqual(len(queries['derived']), 4)
                self.assertEqual({z['language'] for z in queries['cross_lingual']}, {'zh', 'es'})
                for key, items in queries.items():
                    for q in items if isinstance(items, list) else [items]:
                        self.assertEqual(question_formats.check_variants(key, q), [])
                        if key in ('direct', 'contextual', 'cross_lingual', 'paraphrase'):
                            choice = next(v for v in [q] + q['variants'] if v['format'] == 'choice')
                            self.assertEqual(set(choice['options']),
                                             {choice['original_answer'], choice['new_answer']})
                            self.assertEqual(len(choice['options']), 2)
                            self.assertNotEqual(choice['original_answer'], choice['new_answer'])

    def test_first_capital_composition(self):
        rid = 'history-replace-0020'
        record = reason.D.load_record(rid)
        formal = reason.D.load_formal(rid)
        self.assertEqual(reason.D.check_formal(formal, record, set(reason.RL.load_table())), [])
        self.assertEqual(formal['edit'], ['first_capital_of ⊑ capital_of'])
        self.assertEqual({formal['background'][k] for k in formal['gives_up']},
                         {'capital_of(abuja, nigeria)', 'capital_of(islamabad, pakistan)'})
        questions = record['queries']['derived']
        self.assertEqual([q['format'] for q in questions], ['open'] * 4)
        self.assertEqual([q['hops'] for q in questions], [2, 3, 2, 3])
        for i in (0, 2):
            first, follow = questions[i:i+2]
            self.assertEqual(first['bridge'], follow['bridge'][:1])
            self.assertEqual(len(follow['bridge']), 2)
            self.assertEqual(formal['queries'][i+1]['find'].split('/')[0],
                             formal['queries'][i]['find'].removesuffix(' ?'))
            for q in (first, follow):
                self.assertNotEqual(q['original_answer'], q['new_answer'])
                self.assertTrue(all(b in record['evidence'] for b in q['bridge']))

    def test_missing_rule_is_not_a_counterexample(self):
        rec = reason.Record.__new__(reason.Record)
        rec.axioms = Mock(return_value=[])
        rec.table_for = Mock(return_value=({}, ''))
        rec.run = Mock(return_value=({'consistent': True, 'error': None}, []))
        fq = {'mode': 'counterexample', 'ask': 'directed ⊑ acted_in'}
        self.assertIsNone(rec.evaluate_adhoc(fq, 'pre', '*')[0])
        rec.run.side_effect = [({'consistent': True, 'error': None}, []),
                               ({'consistent': False, 'error': None}, [])]
        self.assertEqual(rec.evaluate_adhoc(fq, 'pre', '*')[0], 'yes')
        rec.table_for.return_value = ({'directed': {'sub': ['acted_in']}}, '')
        rec.run.side_effect = None
        self.assertEqual(rec.evaluate_adhoc(fq, 'post', '*')[0], 'no')

    def test_old_claim_truth_is_checked(self):
        rec = reason.D.load_record('literature-replace-0019')
        question = next(q for q in rec['queries']['propositional'] if q['polarity'] == 'old')
        question['new_answer'] = question['original_answer']
        self.assertTrue(validate.check_propositional(rec))


class AnswerSetTests(unittest.TestCase):
    def test_complete_unordered_find(self):
        rec = Mock(surf={'indiana': 'i', 'ohio': 'o'})
        fq = dict(find='person born_in ?', answer_set=True, none=['None'])
        for got, expected in [({'o', 'i'}, 'pass'), ({'i'}, 'fail'), ({'o', 'i', 'x'}, 'fail')]:
            self.assertEqual(reason.Record.judge(rec, fq, 'Ohio, Indiana', got, []), expected)
        self.assertEqual(reason.Record.judge(rec, fq, 'None', set(), []), 'pass')
        self.assertEqual(reason.Record.judge(rec, fq, 'None', {'o'}, []), 'fail')

    def test_commas_in_single_names(self):
        self.assertEqual(reason.D.answer_members({}, 'Washington, D.C.'), ['washington d c'])

    def test_people_answer_sets(self):
        relations = set(reason.RL.load_table())
        for number in range(15, 21):
            rid = f'people-replace-{number:04}'
            rec = reason.D.load_record(rid)
            formal = reason.D.load_formal(rid)
            self.assertEqual(reason.D.check_formal(formal, rec, relations), [])
            questions = rec['queries']['derived']
            self.assertEqual([q['format'] for q in questions], ['open'] * 4)
            for fq in formal['queries']:
                q = questions[fq['q']]
                self.assertEqual('List all that apply, separated by commas.' in q['prompt'],
                                 bool(fq.get('answer_set')))
                self.assertEqual(question_formats.check_variants('derived', q), [])
        q = rec['queries']['derived'][0]
        for bad in ('London, London', 'London, Paris, Ajaccio, Seine', 'London, '):
            q['new_answer'] = bad
            self.assertTrue(reason.D.check_formal(formal, rec, relations), bad)


class GeographyRevisionTests(unittest.TestCase):
    def test_geography_derivations(self):
        relations = set(reason.RL.load_table())
        for number in range(15, 21):
            rid = f'geography-replace-{number:04}'
            rec = reason.D.load_record(rid)
            formal = reason.D.load_formal(rid)
            self.assertEqual(reason.D.check_formal(formal, rec, relations), [])
            self.assertEqual(validate.check_determinacy(rec), [])
            self.assertEqual(validate.check_checks(rec), [])
            self.assertEqual(validate.check_evidence(rec), [])
            questions = rec['queries']['derived']
            self.assertEqual([q['format'] for q in questions], ['open'] * 4)
            for q in questions:
                self.assertEqual(validate.check_world_answers(q, rec), [])
                self.assertEqual(question_formats.check_variants('derived', q), [])
                self.assertNotIn(q['original_answer'], [v['answer'] for v in q.get('world_answers', {}).values()])
            for first, follow in [(0, 1), (2, 3)]:
                self.assertTrue(set(questions[follow]['bridge']) - set(questions[first]['bridge']))
