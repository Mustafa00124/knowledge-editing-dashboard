"""Semantic regressions for the ABox listing repairs (CPU HermiT checks).

Run with the configured EasyEdit Python environment. No records, reports or
saved experiment results are written by these tests.
"""
import copy
import importlib.util
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import reason as R


@unittest.skipUnless(importlib.util.find_spec('owlready2'), 'requires the formal-checker environment')
class ListingScopeTests(unittest.TestCase):
    def check_with(self, rid, formal):
        with patch.object(R.D, 'load_formal', return_value=formal):
            return R.check_one(rid)[1]

    def assert_passes(self, result):
        failures = [c for c in result['checks'] if c['status'] == 'fail']
        self.assertEqual(failures, [])
        self.assertTrue(any(c['check'] == 'post_determinate' for c in result['checks']))

    def test_secondary_listing_can_remain_after_primary_listing_moves(self):
        rid = 'finance-replace-0005'
        formal = copy.deepcopy(R.D.load_formal(rid))
        formal['background']['retained_secondary'] = 'listed_on(volkswagen, frankfurt_stock_exchange)'
        formal['firm'].append('retained_secondary')
        self.assert_passes(self.check_with(rid, formal))

    def test_other_index_cannot_supply_the_selected_indexs_exchange(self):
        rid = 'finance-replace-0006'
        formal = copy.deepcopy(R.D.load_formal(rid))
        formal['entities'].update({'ftse_100': 'the FTSE 100', 'uk': 'the United Kingdom'})
        extra = {
            'other_membership': 'index_constituent_of(samsung_electronics, ftse_100)',
            'other_home': 'home_exchange(ftse_100, london_stock_exchange)',
            'other_country': 'located_in(london_stock_exchange, uk)',
            'other_continent': 'located_in(uk, europe)',
        }
        formal['background'].update(extra)
        formal['firm'].extend(extra)
        # London and Europe become generic consequences even before the edit,
        # but neither is an answer through the selected original KOSPI route.
        self.assert_passes(self.check_with(rid, formal))

    def test_original_index_answers_require_the_original_membership(self):
        rid = 'finance-replace-0006'
        formal = copy.deepcopy(R.D.load_formal(rid))
        formal['original'] = []
        # This deliberately removes the original assertion, so run the
        # semantic checker directly rather than the record/encoding matcher.
        with patch.object(R.D, 'load_formal', return_value=formal):
            result = R.Record(rid, R.RL.load_table()).check()
        failures = [c for c in result['checks'] if c['status'] == 'fail' and c['check'] == 'pre']
        self.assertEqual({c['q'] for c in failures}, set(range(4)))


if __name__ == '__main__':
    unittest.main()
