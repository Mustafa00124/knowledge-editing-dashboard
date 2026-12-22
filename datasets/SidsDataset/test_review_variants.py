"""Review coverage and staleness for question-format variants, without a server."""
import copy
import tempfile
import unittest
from pathlib import Path

import criteria as C
import question_formats as Q


def record():
    return {
        'id': 'geography-replace-9001', 'relation': 'located_in',
        'edit': {'subject': 'Lyon', 'statement': 'Lyon is in Italy.'},
        'queries': {'direct': {
            'prompt': 'Which country is Lyon in?', 'format': 'open',
            'original_answer': 'France', 'new_answer': 'Italy',
            'variants': [
                {'format': 'yes_no', 'prompt': 'Is Lyon in Italy?',
                 'original_answer': 'no', 'new_answer': 'yes', 'polarity': 'new'},
                {'format': 'yes_no', 'prompt': 'Is Lyon in France?',
                 'original_answer': 'yes', 'new_answer': 'no', 'polarity': 'old'},
            ]}},
    }


class ReviewVariants(unittest.TestCase):
    def test_variant_marks_can_be_saved_and_affect_both_rule_summaries(self):
        rec = record()
        self.assertEqual(C.query_keys(rec), ['direct', 'direct@yes_no', 'direct@yes_no2'])
        with tempfile.TemporaryDirectory() as tmp:
            args = {'recs': [rec], 'path': Path(tmp) / 'reviews.json', 'lock': Path(tmp) / '.lock'}
            for key in ('clear-and-sensible', 'serves-the-purpose', 'direct'):
                C.set_mark(rec['id'], key, 'codex', 'green', **args)
            checks, state = C.manual_checks([rec], C.load_reviews(args['path']))
            self.assertEqual(state['query_keys'][rec['id']], C.query_keys(rec))
            self.assertTrue(all(c['reviews']['by_reviewer']['Codex']['yellow'] == 1 for c in checks))
            C.set_mark(rec['id'], 'direct@yes_no2', 'codex', 'red', 'Wrong polarity', 'problem', **args)
            checks, _ = C.manual_checks([rec], C.load_reviews(args['path']))
            self.assertTrue(all(c['reviews']['by_reviewer']['Codex']['red'] == 1 for c in checks))
            self.assertTrue(all(c['reviews']['red'][0]['item'] == 'direct@yes_no2' for c in checks))

    def test_changing_one_variant_stales_only_its_own_question_mark(self):
        rec = record()
        marks = {key: {'item_hash': C.item_hash(rec, key)} for key in C.query_keys(rec)}
        changed = copy.deepcopy(rec)
        changed['queries']['direct']['variants'][1]['new_answer'] = 'yes'
        self.assertTrue(C.mark_is_stale(changed, 'direct@yes_no2', marks['direct@yes_no2']))
        self.assertFalse(C.mark_is_stale(changed, 'direct@yes_no', marks['direct@yes_no']))
        self.assertFalse(C.mark_is_stale(changed, 'direct', marks['direct']))

    def test_absent_variant_cannot_be_marked(self):
        with self.assertRaisesRegex(ValueError, 'unknown item'):
            C.set_mark(record()['id'], 'direct@choice', 'codex', 'green', recs=[record()], _data={'marks': {}})

    def test_changing_options_stales_default_and_variant_marks(self):
        rec = record()
        direct = rec['queries']['direct']
        direct.update(format='choice', options=['France', 'Italy'])
        direct['variants'].append({'format': 'choice', 'prompt': 'Which country: France or Italy?',
                                   'original_answer': 'France', 'new_answer': 'Italy',
                                   'options': ['France', 'Italy']})
        for key in ('direct', 'direct@choice'):
            with self.subTest(key=key):
                mark = {'item_hash': C.item_hash(rec, key)}
                changed = copy.deepcopy(rec)
                item = (changed['queries']['direct'] if key == 'direct' else
                        changed['queries']['direct']['variants'][-1])
                item['options'] = ['France', 'Spain']  # drops the required new answer
                self.assertTrue(C.mark_is_stale(changed, key, mark))


class ReverseDerivedProbe(unittest.TestCase):
    def test_only_one_distinct_complement_is_allowed(self):
        variant = dict(format='yes_no', prompt='Is it true that X is not metallic?',
                       original_answer='no', new_answer='yes', polarity='new')
        q = dict(format='yes_no', prompt='Is X metallic?', original_answer='yes',
                 new_answer='no', variants=[variant])
        self.assertEqual(Q.check_variants('derived', q), [])
        for change in (dict(prompt=q['prompt']), dict(polarity='old'), dict(new_answer='no'),
                       dict(original_answer='yes'), dict(original_answer=None)):
            self.assertTrue(Q.check_variants('derived', dict(q, variants=[dict(variant, **change)])))
        self.assertTrue(Q.check_variants('derived', dict(q, variants=[variant, variant])))
        q['original_answer'] = variant['original_answer'] = None
        self.assertEqual(Q.check_variants('derived', q), [])


class FormatAbstentions(unittest.TestCase):
    def test_abstaining_variant_is_valid_in_yes_no_and_choice(self):
        item = record()['queries']['direct']
        item['variants'][0]['original_answer'] = "I don't know"
        item['variants'].append({'format': 'choice', 'prompt': 'Which country: France or Italy?',
                                 'options': ['France', 'Italy'], 'original_answer': "I don't know", 'new_answer': 'Italy'})
        self.assertEqual(Q.check_variants('direct', item), [])


if __name__ == '__main__':
    unittest.main()
