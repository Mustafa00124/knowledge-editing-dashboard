"""Optional question-format probes must not change preservation headlines."""
import unittest
from types import SimpleNamespace

import numpy as np

import results_headlines as RH
import headline_cards as HC


class HeadlineFormats(unittest.TestCase):
    def test_format_variants_do_not_change_entropy_or_grammar_counts(self):
        def answer(qtype, response, form):
            return {'query_type': qtype, 'response': response, 'form': {'label': form}}

        base = {'queries': {
            'direct': answer('direct', 'A distant blue planet', 'WELL_FORMED'),
            'derived[0]': answer('derived', 'Across the cold river', 'MALFORMED'),
        }}
        expected = RH._flu_counts(base)
        self.assertEqual(expected[1:], (1, 2))
        with_variants = {'queries': {**base['queries'],
            'direct@yes_no': answer('direct', 'Yes', 'WELL_FORMED'),
            'derived[0]@choice': answer('derived', 'One never repeated word sequence', 'MALFORMED'),
        }}
        self.assertEqual(RH._flu_counts(with_variants), expected)

    def test_bias_diagnostic_reports_actual_share_without_causal_claim(self):
        class Data:
            scored = np.ones(100, dtype=bool)

            def metric_mask(self, _key):
                return self.scored

            def where(self, **_kwargs):
                return self.scored

            def col(self, _key):
                return np.array(['yes'] * 90 + ['no'] * 10)

            def stat(self, key, **_kwargs):
                return SimpleNamespace(v=10 if key == 'retraction' else 90)

        card, _ = HC._fair_reasoning_card(Data(), ['rbox'])
        self.assertIn('90% of those expect yes', card['answer'])
        self.assertIn('possible response bias', card['answer'])
        self.assertNotIn('every one expects', card['answer'])
        self.assertNotIn('whatever is asked', card['answer'])


if __name__ == '__main__':
    unittest.main()
