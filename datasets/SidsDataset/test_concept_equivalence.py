"""Main TBox revision 0009 tests both implications of a definition."""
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

    def test_each_question_requires_its_direction(self):
        try:
            import owlready2
            import z3
        except ImportError:
            self.skipTest('requires owlready2 and z3')
        import justify
        from equivalence_proofs import Entailment
        table = justify.RL.load_table()
        for rec in self.records:
            problem = justify.Justifier(rec['id'], table)
            for i, q in enumerate(rec['queries']['derived']):
                with self.subTest(record=rec['id'], question=i):
                    fq = problem.f['queries'][i]
                    units, _ = problem.units_for(fq, 'post', '*')
                    target, _ = problem.target_for(fq, i, problem.answers(i)['new'])
                    left, right = problem.f['edit'][0].split(' ≡ ')
                    for direction, axiom in [('forward', f'{left} ⊑ {right}'),
                                              ('reverse', f'{right} ⊑ {left}')]:
                        units['edit'] = dict(units['edit'], facts=[axiom])
                        proof = Entailment(units, problem.distinct, target[1])
                        self.assertEqual(proof.entails(units), direction == q['direction'])
