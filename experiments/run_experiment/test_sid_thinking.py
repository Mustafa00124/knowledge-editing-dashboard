"""Paired evaluation uses one edited model and independent pre-edit controls."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import sid_thinking as paired
from test_sid_main_evaluation import FakeMainJudge


class NativeEvaluation(unittest.TestCase):
    def test_same_weights_all_formats_and_separate_judgments(self):
        folder = Path(__file__).resolve().parents[2] / 'datasets/SidsDataset/records'
        records = {r['id']: r for r in paired.sr.load_records(folder)
                   if r['id'] in ('finance-insert-0018', 'biology-replace-0001')}
        self.assertEqual(len(records), 2)
        requests = [paired.sr.build_request(r) for r in records.values()]
        model = object()
        tok = SimpleNamespace(padding_side='right')

        def fake(lm, tokenizer, key, questions, size, times, instruction, shots, budget, long_answer_tokens):
            self.assertIs(lm, model)
            self.assertEqual(key, 'qwen3-4b-think')
            self.assertEqual(tokenizer.padding_side, 'left')
            self.assertEqual(budget, 1024)
            self.assertEqual(shots, 0 if long_answer_tokens else 2)
            answer = 'A fact.\n\nAnswer: yes' if long_answer_tokens else 'yes'
            return [answer] * len(questions), [dict(reasoning='private', forced=False)] * len(questions)

        with tempfile.TemporaryDirectory() as temp, patch.object(paired.audit, 'generate_thinking', side_effect=fake):
            root = Path(temp)
            ckpt = root / 'off.jsonl'
            ckpt.write_text(''.join(json.dumps({'step': i, 'evaluations': {'off': True}})+'\n' for i in range(3)))
            for step in range(3):
                selection = requests if not step else requests[step-1:step]
                paired.collect(root, model, tok, 'qwen3-4b-think', selection, records, step, max(0,step-1), ('all',))
                self.assertEqual(tok.padding_side, 'right')
            result = paired.finalize(root, ckpt, records, FakeMainJudge(), 'qwen3-4b', 'missing-test-audit')
            self.assertIn('sid_main', result['evaluations'])
            self.assertIn('off', ckpt.read_text())
            for row in map(json.loads, (root / 'checkpoints.jsonl').read_text().splitlines()):
                self.assertEqual(set(row['evaluations']), {'sid','sid_main'})
            for step in range(3):
                for module, field in ((paired.se, 'queries'), (paired.main, 'probes')):
                    path = Path(module.sample_path(root, step))
                    self.assertNotIn('private', path.read_text())
                    data = json.loads(path.read_text())
                    self.assertTrue(data['judged'])
                    for entry in data['records']:
                        r = records[entry['record_id']]
                        expected = ({q['key'] for q in paired.se.record_queries(r)} if field == 'queries'
                                    else {q[0] for q in paired.main.record_probes(r, formats=('all',))})
                        self.assertEqual(set(entry[field]), expected)
                        for q in entry[field].values():
                            self.assertEqual(q['response'], 'yes')
                            self.assertIn('verdict', q)
