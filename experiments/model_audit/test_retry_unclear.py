"""Check saved-answer retries without loading a language model."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import audit


class RetryUnclear(unittest.TestCase):
    def test_unparseable_verdict_uses_label_only_and_preserves_source(self):
        rec = dict(id='test', topic='technology', box='tbox', edit_operation='replace',
                   edit={'statement': 'The separator is a slash.'},
                   queries={'direct': dict(prompt='Which separator?', original_answer='Slash'),
                            'paraphrase': dict(prompt='What separates the folders?', original_answer='Slash')})
        rows = audit.query_rows([rec])
        rows[0].update(response='Slash', label='ORIGINAL', score=1, reason='exact')
        rows[1].update(response='Backslash (\\)', label='UNCLEAR', score=None, reason='unparseable judge reply')
        summary = dict(model='test', judge=audit.J.JUDGE_MODEL, rubric=audit.J.RUBRIC_VERSION,
                       judge_backend='vllm', **audit.summarise(rows, [rec]),
                       in_context=audit.summarise_in_context(rows, [rec]), contextual=audit.summarise_contextual(rows))
        with TemporaryDirectory() as root, patch.object(audit.J, 'VLLMJudge') as factory:
            args = SimpleNamespace(model='test', backend='vllm', out_root=root, run_name='test_x123456')
            parent = Path(root, 'runs', 'test')
            parent.mkdir(parents=True)
            source = parent / 'responses.jsonl'
            saved = ''.join(json.dumps(r) + '\n' for r in rows)
            source.write_text(saved)
            (parent / 'summary.json').write_text(json.dumps(summary))
            judge = factory.return_value
            judge.label_answers.return_value = [dict(label='UNCLEAR', reason='unparseable judge reply')]
            judge._generate.return_value = ['{"label":"OTHER"}']
            audit.retry_unclear(args, [rec], root)
            self.assertEqual(len(judge.label_answers.call_args.args[0]), 1)
            self.assertEqual(source.read_text(), saved)
            unchanged, retried = map(json.loads, Path(root, 'responses.jsonl').read_text().splitlines())
            self.assertEqual(unchanged, rows[0])
            self.assertEqual(retried['response'], rows[1]['response'])
            self.assertEqual(retried['previous_judgment']['label'], 'UNCLEAR')
            self.assertEqual(retried['score'], 0)
            self.assertEqual(json.loads(Path(root, 'summary.json').read_text())['queries']['scored'], 2)

    def test_refuse_overwriting_original(self):
        with self.assertRaises(ValueError):
            audit.retry_unclear(SimpleNamespace(run_name='ordinary'), [], '.')
