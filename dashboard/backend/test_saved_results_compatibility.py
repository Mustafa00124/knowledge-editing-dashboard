"""Current dashboard scores/dots must disclose incompatible historical questions."""
import copy
import unittest
from pathlib import Path
from unittest.mock import patch

import results_headlines as RH
import sid_responses as SR

S = RH.SE


def fixtures():
    rec = {'id': 'r', 'box': 'abox', 'topic': 'geography', 'edit_operation': 'replace',
           'edit': {}, 'queries': {'direct': {'prompt': 'Which country is Lyon in?', 'format': 'open',
                                             'original_answer': 'France', 'new_answer': 'Italy'}}}
    q = S.record_queries(rec)[0]
    a = {'question': q['question'], 'format': q['format'], 'query_type': 'direct', 'language': 'en',
         'expected': S.expected_fields(q), 'query_signature': S.query_signature(q),
         'response': 'Italy', 'verdict': {'label': 'NEW'}, 'score': 1,
         'form': {'label': 'WELL_FORMED'}}
    p = {'step': 0, 'records': [{'record_id': 'r', 'queries': {'direct': copy.deepcopy(a)}}]}
    after = copy.deepcopy(p)
    after['step'] = 1
    return rec, {0: p, 1: after}


class SavedDashboardResults(unittest.TestCase):
    def test_changed_target_excluded_from_rows_fluency_and_current_dots(self):
        rec, steps = fixtures()
        rec['queries']['direct']['new_answer'] = 'Spain'
        before = copy.deepcopy(steps)
        with patch.object(SR, '_load_steps', return_value=steps):
            self.assertEqual(RH._run_rows('ft', 'm', Path('/unused'), {'r': rec}), [])
            self.assertEqual(RH._run_fluency_rows('ft', 'm', Path('/unused'), {'r': rec}), [])
        dot = SR._classify_current(steps[1]['records'][0]['queries']['direct'], 'direct', None, rec, 'direct')
        self.assertEqual(dot['kind'], 'historical')
        self.assertEqual(dot['status'], 'unclear')
        self.assertEqual(dot['compatibility']['reason'], 'targets_changed')
        self.assertEqual(steps, before)

    def test_coverage_is_reported_per_run_and_new_queries_are_not_failed(self):
        rec, steps = fixtures()
        rec['queries']['direct']['new_answer'] = 'Spain'
        rec['queries']['paraphrase'] = copy.deepcopy(rec['queries']['direct'])
        info = {'run': 'saved', '_dir': Path('/unused')}
        with patch.object(SR, '_records', return_value={'r': rec}), \
                patch.object(SR, 'pick_runs', return_value={'ft': {'m': info}}), \
                patch.object(SR, '_load_steps', return_value=steps):
            result = RH._compatibility('main_shared')
        self.assertEqual(result['counts']['after'], {'incompatible': 1, 'not_asked': 1})
        self.assertEqual(result['runs'][0]['after']['reasons']['targets_changed'], 1)

    def test_incompatible_baseline_is_unclear_instead_of_known_or_locality(self):
        rec, steps = fixtures()
        steps[0]['records'][0]['queries']['direct']['question'] = 'An old wording?'
        with patch.object(SR, '_load_steps', return_value=steps):
            rows = RH._run_rows('ft', 'm', Path('/unused'), {'r': rec})
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['prior'], 'unclear')


if __name__ == '__main__':
    unittest.main()
