"""Main TBox definitions test both implications."""
import json
import unittest
from pathlib import Path

import criteria
import validate
from owl import dlsyntax as dl

ROOT = Path(__file__).resolve().parent


class ConceptEquivalence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = [json.loads(p.read_text()) for p in
                       sorted((ROOT / 'records').glob('*/replace/*-replace-0009.json'))]

    def test_questions_and_encoding(self):
        self.assertEqual(len(self.records), 10)
        relations = json.loads((ROOT / 'owl/relations.json').read_text())['relations']
        self.assertFalse(criteria.check_formats(self.records)[0]['items'])
        dev_keys = set().union(*(validate.edited_keys(json.loads(p.read_text()))
                                 for p in (ROOT / 'dev').glob('*/*/*.json')))
        for rec in self.records:
            self.assertFalse(validate.edited_keys(rec) & dev_keys)
            with self.subTest(record=rec['id']):
                self.assertEqual((rec['box'], rec['revision']), ('tbox', 'base'))
                self.assertIn('≡', rec['edit']['axiom'])
                self.assertIn(rec['relation'], relations)
                queries = rec['queries']
                items = [q for _, q in criteria.iter_queries(rec)]
                self.assertEqual(len(items), 17)
                for key, q in criteria.iter_queries(rec):
                    if key != 'functional' and not key.startswith('propositional'):
                        self.assertTrue(q.get('variants'), key)
                self.assertEqual({q['language'] for q in queries['cross_lingual']}, {'zh', 'es'})
                self.assertEqual(len(rec['checks']), 5)
                self.assertEqual(validate.check_checks(rec) + validate.check_evidence(rec)
                                 + validate.check_contextual(queries['contextual'], rec)
                                 + validate.check_propositional(rec), [])
                self.assertEqual([q['direction'] for q in queries['derived']],
                                 ['forward', 'forward', 'reverse', 'reverse'])
                for q in queries['derived']:
                    self.assertEqual(q['derivation'], 'equivalence')
                    self.assertEqual(q['hops'], 1 + len(q['bridge']))
                    self.assertNotEqual(q['original_answer'], q['new_answer'])
                    self.assertEqual({v['polarity'] for v in q['variants']
                                      if v['format'] == 'yes_no'}, {'old', 'new'})
                formal = json.loads((dl.FORMAL_DIR / (rec['id'] + '.json')).read_text())
                self.assertEqual(dl.check_formal(formal, rec, relations), [])
                for phase in ('original', 'edit'):
                    self.assertEqual(dl.parse_axiom(formal[phase][0])[0], 'equiv')

    def test_expansion_definitions(self):
        relations = json.loads((ROOT / 'owl/relations.json').read_text())['relations']
        for rev in self.records:
            rid = rev['id'].replace('-replace-', '-insert-')
            with self.subTest(record=rid):
                path = ROOT / 'records' / rev['topic'] / 'insert' / (rid + '.json')
                rec = json.loads(path.read_text())
                self.assertEqual(rec['paired_with'], rev['id'])
                self.assertIn(rec['relation'], relations)
                self.assertIn('≡', rec['edit']['axiom'])
                self.assertIn('if and only if', rec['edit']['statement'])
                questions = rec['queries']['derived']
                self.assertEqual([q['direction'] for q in questions],
                                 ['forward', 'forward', 'reverse', 'reverse'])
                for q in questions:
                    self.assertEqual(q['derivation'], 'equivalence')
                    self.assertEqual(q['hops'], len(q['bridge']) + 1)
                    self.assertIsNone(q['original_answer'])
                    self.assertNotIn(q['fact'].lower(), rec['edit']['statement'].lower())
                self.assertEqual(validate.check_evidence(rec) + validate.check_checks(rec), [])
                self.assertFalse(criteria.check_formats([rec])[0]['items'])
                self.assertEqual(validate.check_propositional(rec), [])
                self.assertEqual(len(list(criteria.iter_queries(rec))), 16)
                formal = json.loads((dl.FORMAL_DIR / path.name).read_text())
                self.assertFalse(formal['original'])
                self.assertEqual(dl.parse_axiom(formal['edit'][0])[0], 'equiv')
                self.assertEqual(dl.check_formal(formal, rec, relations), [])

    def test_each_question_requires_its_direction(self):
        try:
            import owlready2
            import z3
        except ImportError:
            self.skipTest('requires owlready2 and z3')
        import justify
        from equivalence_proofs import Entailment
        table = justify.RL.load_table()
        expansions = [json.loads(p.read_text()) for p in
                      (ROOT / 'records').glob('*/insert/*-insert-0009.json')]
        for rec in self.records + [r for r in expansions if '≡' in r['edit']['axiom']]:
            problem = justify.Justifier(rec['id'], table)
            for i, q in enumerate(rec['queries']['derived']):
                with self.subTest(record=rec['id'], question=i):
                    fq = problem.f['queries'][i]
                    units, _ = problem.units_for(fq, 'post', '*')
                    target, _ = problem.target_for(fq, i, problem.answers(i)['new'])
                    left, right = problem.f['edit'][0].split(' ≡ ')
                    for direction, axiom in [('forward', f'{left} ⊑ {right}'),
                                              ('reverse', f'{right} ⊑ {left}')]:
                        units['edit'] = dict(units['edit'], facts=[axiom, *problem.f['edit'][1:]])
                        proof = Entailment(units, problem.distinct, target[1])
                        self.assertEqual(proof.entails(units), direction == q['direction'])
