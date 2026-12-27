import tempfile
import threading
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import sid_baseline as b
from test_sid_main_evaluation import revamp_record


class SharedBaseline(unittest.TestCase):
    def test_claim_once_and_separate_trace(self):
        calls = []
        barrier = threading.Barrier(3)
        with tempfile.TemporaryDirectory() as tmp:
            def generate(questions, long):
                calls.append(long)
                time.sleep(.05)
                return [dict(response=str(long))]

            def worker(_):
                out = [{}, {}]
                barrier.wait()
                b.batches(Path(tmp), [(i, ['same'], [out[i]]) for i in range(2)], generate)
                return [q['response'] for q in out]
            with ThreadPoolExecutor(3) as pool:
                self.assertEqual(list(pool.map(worker, range(3))), [['0', '1']] * 3)
            self.assertCountEqual(calls, [0, 1])

    def test_key_and_wording_must_match_and_reasoning_is_separate(self):
        rec = revamp_record()
        rid = rec['id']
        args = ([{'sids': {'id': rid, 'edit_versions': [{'format':'choice'}]}}], {rid:rec}, ('all',))
        prompt = rec['queries']['derived'][0]['prompt']
        ans = dict(response='no', raw='no', baseline_source='audit')
        answers = {(rid, 'derived[0]', prompt): ans, (rid, 'derived[1]', 'old'): ans}
        p, e, tasks = b.plan(*args, answers)
        self.assertEqual(p['records'][0]['queries']['derived[0]']['response'], 'no')
        self.assertNotIn('baseline_source', p['records'][0]['queries']['derived[1]'])
        self.assertTrue(any(long and prompt in questions for long, questions, _ in tasks))

    def test_failed_generation_not_cached(self):
        with tempfile.TemporaryDirectory() as tmp:
            task = (False, ['q'], [{}])
            with self.assertRaises(ValueError):
                b.batches(Path(tmp), [task], lambda *_: [])
            self.assertFalse(list(Path(tmp).glob('*.json')))
            b.batches(Path(tmp), [task], lambda *_: [dict(response='ok')])
            self.assertEqual(task[-1][0]['response'], 'ok')
