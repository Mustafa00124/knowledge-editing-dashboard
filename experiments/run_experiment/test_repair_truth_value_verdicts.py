"""Regression: repair a false positive and rebuild every stored score, offline."""
import copy
import json
import os
import tempfile
import unittest

import repair_truth_value_verdicts as repair
import sid_evaluation as S
from test_sid_evaluation import FakeJudge, REPLACE, STEP0, STEP1, payload, records


class RepairTests(unittest.TestCase):
    def test_backup_rebuild_and_idempotence(self):
        recs = {REPLACE: copy.deepcopy(records()[REPLACE])}
        recs[REPLACE]["queries"]["propositional"][0].update(
            prompt='Consider the statement: "The landmark does not stand in Houston." Is this statement true or false?',
            original_answer="true", new_answer="false")

        class WrongJudge(FakeJudge):
            def label_answers(self, items, salt=""):
                got = super().label_answers(items, salt)
                return [{"label": "NEW", "reason": "Houston implies false"} if response == "Houston" else verdict
                        for (_, response), verdict in zip(items, got)]

        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "samples"))
            for step, source, response in ((0, STEP0, "true"), (1, STEP1, "Houston")):
                answers = copy.deepcopy(source[REPLACE])
                answers["propositional[0]"] = response
                with open(S.sample_path(root, step), "w") as f:
                    json.dump(payload(step, {REPLACE: answers}, recs), f)
            ckpt = os.path.join(root, "checkpoints.jsonl")
            with open(ckpt, "w") as f:
                for step in (0, 1):
                    f.write(json.dumps({"step": step, "evaluations": {}}) + "\n")
            final, info = S.finalize(root, ckpt, recs, WrongJudge(), salt="model", grouped=True, judge_check=False)
            summary = {"model": "model", "edit_mode": "single", "headline_evaluation": "sid",
                       "evaluations": {"sid": final}, "sid_evaluation": info,
                       "group_results": [{"evaluations": {"sid": copy.deepcopy(final)}}]}
            with open(os.path.join(root, "summary.json"), "w") as f:
                json.dump(summary, f)
            before = open(os.path.join(root, "summary.json")).read()
            dry = repair.repair(root, recs)
            self.assertEqual(len(dry["changes"]), 1)
            self.assertEqual(open(os.path.join(root, "summary.json")).read(), before)
            self.assertFalse(os.path.exists(os.path.join(root, repair.BACKUP)))
            result = repair.repair(root, recs, apply=True)
            self.assertTrue(result["applied"])
            saved = json.load(open(S.sample_path(root, 1)))
            answer = saved["records"][0]["queries"]["propositional[0]"]
            self.assertEqual((answer["verdict"]["label"], answer["score"]), ("OTHER", 0))
            summary = json.load(open(os.path.join(root, "summary.json")))
            checkpoint = [json.loads(line) for line in open(ckpt)][1]
            self.assertEqual(summary["evaluations"]["sid"], checkpoint["evaluations"]["sid"])
            self.assertEqual(summary["group_results"][0]["evaluations"]["sid"], checkpoint["evaluations"]["sid"])
            old = json.load(open(os.path.join(root, repair.BACKUP, "samples", "sid_step_000001.json")))
            self.assertEqual(old["records"][0]["queries"]["propositional[0]"]["score"], 1)
            self.assertEqual(repair.repair(root, recs, apply=True)["changes"], [])


if __name__ == "__main__":
    unittest.main()
