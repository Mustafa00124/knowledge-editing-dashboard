"""CPU control checks using the same fake judge as the main evaluation."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

import sid_evaluation as SE
import sid_main_evaluation as M
from test_sid_evaluation import records, DELETE, REPLACE
from test_sid_main_evaluation import FakeMainJudge


class EditContextTests(unittest.TestCase):
    def test_hint_levels_and_overlap(self):
        rec = records()[REPLACE]
        rec["box"] = "abox"
        rec["queries"]["derived"] = [dict(prompt="What is downstream?", new_answer="C",
            inference="conceptual", bridge=["A implies B."], chain=["A", "B implies C.", "C"])]
        rec["edit"]["statement"] = "A."
        reqs = [{"sids": {"id": REPLACE}}]
        def generate(prompts, long):
            return [("ok", "ok") for p in prompts]
        def probes(step):
            return M.collect_probes(reqs, {REPLACE: rec}, "raw", None, generate, step,
                                    context_control=True)["records"][0]["probes"]
        before, after = probes(0), probes(1)
        self.assertEqual(set(before), set(after))
        self.assertEqual({p.get("level") for p in after.values()}, {None, "bridge", "rule", "both"})
        for key, p in after.items():
            self.assertEqual(p["question"], SE.edit_context(rec) + " " + before[key]["question"])
        rec["edit"]["statement"] = "B implies C."
        self.assertEqual({p.get("level") for p in probes(1).values()}, {None, "bridge"})
        self.assertEqual(len(M.record_probes(rec)), 4)
        rec["edit"]["statement"] = "A, a new concept, implies B."
        self.assertEqual({p.get("level") for p in probes(1).values()}, {None, "rule"})

    def test_same_questions_in_paired_scores(self):
        common = dict(record_id=REPLACE, box="abox", query_type="derived")
        plain = [dict(common, key=str(i), score=s) for i, s in enumerate([0, 1, None, 1])]
        hints = [dict(common, kind="hinted", key=f"hinted:{i}", base_key=str(i), level="bridge", score=s)
                 for i, s in enumerate([1, None, 1])]
        metrics = M.revamp_metrics(plain, hints, None, {REPLACE})
        self.assertEqual(metrics["levels"]["bridge"]["paired"],
                         dict(questions=1, plain=0, hinted=100, gained=1, lost=0))

    def test_runner_control(self):
        # No transformer installation, GPU, weights or editing code required.
        import torch
        transformers = Mock()
        with patch.dict(sys.modules, {"transformers": transformers}):
            import run_experiment as runner
        recs = records()
        model = Mock(training=False)
        model.to.return_value = model
        prompts = []
        def generate(model, tok, batch, device, fmt, **kwargs):
            prompts.extend(batch)
            return [("unknown", "unknown")] * len(batch)
        ev = Mock()
        ev.load_requests.return_value = [{"sids": {"id": rid}} for rid in recs]
        ev.memory_snapshot.return_value = {}
        with tempfile.TemporaryDirectory() as tmp:
            argv = ["run_experiment.py", "--method", "edit_context", "--model", "qwen3-4b",
                    "--data_path", tmp + "/datasets/SidsDataset/records", "--split", "all",
                    "--sids_prompt_format", "raw", "--out_root", tmp, "--run_name", "test"]
            with patch.dict(sys.modules, {"eval_utils": ev}), patch.object(sys, "argv", argv), \
                 patch.object(runner.AutoModelForCausalLM, "from_pretrained", return_value=model), \
                 patch.object(runner.AutoTokenizer, "from_pretrained", return_value=Mock()), \
                 patch.object(SE.sids_requests, "load_records", return_value=list(recs.values())), \
                 patch.object(SE.sids_requests, "format_request", side_effect=lambda r, *_: r), \
                 patch.object(SE, "generate_answers", side_effect=generate), \
                 patch.object(SE, "load_judge", return_value=FakeMainJudge()), \
                 patch.object(SE.J, "self_check", return_value={}), contextlib.redirect_stdout(io.StringIO()):
                runner.main()
            root = Path(tmp) / "runs/test"
            summary = json.loads((root / "summary.json").read_text())
            self.assertEqual(summary["evaluation_modes"], ["sid", "sid_main"])
            for step in (0, 1):
                data = json.loads(Path(SE.sample_path(root, step)).read_text())
                self.assertTrue(data["judged"])
                for row in data["records"]:
                    rec = recs[row["record_id"]]
                    prefix = SE.edit_context(rec) + " " if step else ""
                    for a in row["queries"].values():
                        self.assertIn(prefix + a["question"], prompts)
                        self.assertEqual("edit_context" in a, bool(step))
                self.assertTrue(Path(M.sample_path(root, step)).exists())
            self.assertIn("unknown", SE.edit_context(recs[DELETE]))
