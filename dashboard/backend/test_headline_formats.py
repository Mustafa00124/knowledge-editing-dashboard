"""Optional question-format probes must not change preservation headlines."""
import unittest

import results_headlines as RH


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


if __name__ == '__main__':
    unittest.main()
