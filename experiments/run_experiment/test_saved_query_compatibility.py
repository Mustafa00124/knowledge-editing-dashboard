"""Historical verdicts must never become scores for changed live questions."""
import copy
import unittest

import sid_evaluation as S


def record():
    return {'id': 'r', 'box': 'abox', 'topic': 'geography', 'edit_operation': 'replace', 'queries': {
        'direct': {'prompt': 'Which country is Lyon in?', 'format': 'open',
                   'original_answer': 'France', 'new_answer': 'Italy'}}}


def saved(rec, signature=True):
    q = S.record_queries(rec)[0]
    answer = {'question': q['question'], 'format': q['format'], 'query_type': q['query_type'],
              'language': q['language'], 'expected': S.expected_fields(q),
              'response': 'Italy', 'verdict': {'label': 'NEW'}, 'score': 1}
    if signature:
        answer['query_signature'] = S.query_signature(q)
    return answer


def payload(answer, step=1):
    return {'step': step, 'records': [{'record_id': 'r', 'queries': {'direct': answer}}]}


class SavedCompatibility(unittest.TestCase):
    def test_unchanged_signature_can_be_scored(self):
        rec = record()
        answer = saved(rec)
        self.assertEqual(S.scored_items(payload(answer), {'r': rec})[0]['score'], 1)
        self.assertEqual(S.query_compatibility(S.record_queries(rec)[0], answer)['status'], 'compatible')

    def test_prompt_targets_and_format_changes_are_excluded_without_mutation(self):
        original = record()
        for field, value, reason in [('prompt', 'Which language is spoken in Lyon?', 'prompt_changed'),
                                      ('new_answer', 'German', 'targets_changed'),
                                      ('original_answer', 'French', 'targets_changed'),
                                      ('format', 'choice', 'format_changed')]:
            with self.subTest(field=field):
                rec, answer = copy.deepcopy(original), saved(original)
                rec['queries']['direct'][field] = value
                before = copy.deepcopy(answer)
                self.assertEqual(S.scored_items(payload(answer), {'r': rec}), [])
                self.assertEqual(answer, before)
                self.assertEqual(S.query_compatibility(S.record_queries(rec)[0], answer)['reason'], reason)

    def test_legacy_metadata_is_checked_and_format_inference_is_disclosed(self):
        rec = record()
        answer = saved(rec, signature=False)
        del answer['format']
        result = S.query_compatibility(S.record_queries(rec)[0], answer)
        self.assertEqual(result, {'status': 'legacy', 'reason': 'legacy_inferred_format'})
        self.assertEqual(S.scored_items(payload(answer), {'r': rec})[0]['score'], 1)
        answer['expected']['new_answer'] = 'Spain'
        self.assertEqual(S.scored_items(payload(answer), {'r': rec}), [])

    def test_missing_prompt_or_candidates_are_unverified(self):
        rec = record()
        for field in ('question', 'expected'):
            with self.subTest(field=field):
                answer = saved(rec, signature=False)
                del answer[field]
                self.assertEqual(S.query_compatibility(S.record_queries(rec)[0], answer)['status'], 'unverified')
                self.assertEqual(S.scored_items(payload(answer), {'r': rec}), [])

    def test_incompatible_baseline_cannot_supply_known_status(self):
        rec = record()
        answer = saved(rec)
        answer['question'] = 'An earlier question?'
        self.assertEqual(S.baseline_labels(payload(answer, step=0), {'r': rec}), {})

    def test_removed_record_is_skipped(self):
        self.assertEqual(S.scored_items(payload(saved(record())), {}), [])

    def test_coverage_counts_changed_removed_and_new_slots(self):
        rec, answer = record(), saved(record())
        rec['queries']['direct']['new_answer'] = 'Spain'
        rec['queries']['paraphrase'] = copy.deepcopy(rec['queries']['direct'])
        p = payload(answer)
        p['records'][0]['queries']['derived[7]'] = copy.deepcopy(answer)
        result = S.compatibility_coverage(p, {'r': rec})
        self.assertEqual(result['counts'], {'incompatible': 2, 'not_asked': 1})
        self.assertEqual(result['reasons']['query_removed'], 1)
        self.assertEqual(result['reasons']['targets_changed'], 1)

    def test_generation_records_signature_before_judging(self):
        rec = record()
        p = S.collect_generations([{'sids': {'id': 'r'}}], {'r': rec}, 'raw', None,
                                  lambda prompts: [('Italy', 'Italy') for _ in prompts], 1)
        self.assertEqual(p['records'][0]['queries']['direct']['query_signature'],
                         S.query_signature(S.record_queries(rec)[0]))

    def test_world_answer_changes_are_not_reinterpreted(self):
        rec = record()
        rec['queries']['derived'] = [{'prompt': 'Which language is spoken in Lyon?', 'format': 'open',
                                      'original_answer': 'French', 'world_answers': {
                                          'w1': {'answer': 'French'}, 'w2': {'answer': 'Italian'}}}]
        q = S.record_queries(rec)[1]
        answer = {'question': q['question'], 'format': q['format'], 'expected': S.expected_fields(q),
                  'response': 'Italian', 'verdict': {'label': 'WORLD', 'answer': 'Italian'}}
        rec['queries']['derived'][0]['world_answers']['w2']['answer'] = 'German'
        current = S.record_queries(rec)[1]
        self.assertEqual(S.query_compatibility(current, answer)['reason'], 'targets_changed')


if __name__ == '__main__':
    unittest.main()
