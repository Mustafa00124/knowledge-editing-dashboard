"""Coverage and scoring checks for main TBox reasoning modalities."""
import json
import sys
import unittest
from pathlib import Path

import question_formats as formats

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / 'experiments'))
from sid_eval import judge


class TBoxOpen(unittest.TestCase):
    def test_open_coverage_and_gold_separation(self):
        for operation, minimum in [('replace', 202), ('insert', 204)]:
            total = available = 0
            for path in (ROOT / 'records').glob(f'*/{operation}/*.json'):
                record = json.loads(path.read_text())
                if record['box'] != 'tbox':
                    continue
                for i, query in enumerate(record['queries']['derived']):
                    total += 1
                    with self.subTest(record=record['id'], question=i + 1):
                        self.assertFalse(formats.check_variants('derived', query))
                        items = [query, *query.get('variants', [])]
                        self.assertTrue({'choice', 'yes_no'} <= {v['format'] for v in items})
                        opened = [v for v in items if v['format'] == 'open']
                        self.assertLessEqual(len(opened), 1)
                        if not opened:
                            continue
                        available += 1
                        item = opened[0]
                        self.assertEqual(item['original_answer'] is None, operation == 'insert')
                        self.assertTrue(item['new_answer'])
                        for side in ('original', 'new'):
                            gold = item[side + '_answer']
                            if gold is not None:
                                label = judge.exact_answer_label(item, gold)
                                self.assertEqual((label or {}).get('label'), side.upper())
            self.assertEqual(total, 240)
            self.assertGreaterEqual(available, minimum)
