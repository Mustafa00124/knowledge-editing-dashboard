"""Hints for the repaired listing records retain scope without giving the edit."""
import json
import unittest
from pathlib import Path

import audit_queries as AQ

RECORDS = Path(__file__).resolve().parents[2] / 'datasets/SidsDataset/records/finance/replace'


def record(number):
    return json.loads((RECORDS / f'finance-replace-{number:04}.json').read_text())


class ListingHints(unittest.TestCase):
    def test_inverse_hint_gives_decoys_and_rule_without_the_edited_company_fact(self):
        rec = record(5)
        # The original inverse probe is now a listing-to-capital chain.
        item = dict(prompt="Which of Volkswagen, Toyota or Apple is listed in Frankfurt?",
                    inference="relational", derivation="inverse", new_answer="None of them",
                    axiom="primary_listing_of ≡ primary_listing⁻",
                    bridge=["Toyota's primary listing is on the Tokyo Stock Exchange.",
                            "Apple's primary listing is on Nasdaq."])
        variants = AQ.hint_variants(rec, item, 'derived[0]', 'derived', item['new_answer'], world='edited')
        self.assertEqual({v['level'] for v in variants}, {'bridge', 'rule', 'both'})
        for v in variants:
            self.assertNotIn(rec['edit']['statement'], v['facts'])
            self.assertNotIn('primary_listing', v['prompt'])
        both = next(v for v in variants if v['level'] == 'both')
        self.assertTrue(any('Toyota' in f for f in both['facts']))
        self.assertTrue(any('Apple' in f for f in both['facts']))
        self.assertIn('is the primary listing venue of', both['prompt'])

    def test_current_listing_chain_uses_natural_language(self):
        rec = record(5)
        item = rec['queries']['derived'][0]
        bridge, rules = AQ.hint_facts(rec, item, 'derived[0]', 'derived', world='edited')
        self.assertIn('whose capital is Tokyo', bridge[0])
        self.assertIn('whose capital is', rules[0])
        self.assertNotIn(rec['edit']['statement'], bridge)

    def test_index_hints_support_both_worlds_and_retain_the_question_scope(self):
        rec = record(6)
        for i, item in enumerate(rec['queries']['derived']):
            key = f'derived[{i}]'
            original, _ = AQ.hint_facts(rec, item, key, 'derived', world='original')
            edited, rules = AQ.hint_facts(rec, item, key, 'derived', world='edited')
            self.assertIn(rec['edit']['original'], original)
            self.assertNotIn(rec['edit']['statement'], edited)
            for facts in [original, edited]:
                self.assertTrue(any('KOSPI' in f and 'Korea Exchange' in f for f in facts))
                self.assertTrue(any('DAX' in f and 'Frankfurt' in f for f in facts))
            self.assertTrue(rules)
            for v in AQ.hint_variants(rec, item, key, 'derived', item['new_answer'], world='edited'):
                self.assertIn('Consider the KOSPI and the DAX.', v['prompt'])
                self.assertNotIn('index_exchange', v['prompt'])


if __name__ == '__main__':
    unittest.main()
