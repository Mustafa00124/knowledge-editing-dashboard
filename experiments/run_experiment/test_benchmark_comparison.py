"""Offline comparison checks using saved samples and deterministic mock responses."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

import benchmark_data as data
import benchmark_eval as ev


def sample_path(name):
    return data.DATA / name / data.FILENAME


def fake(batch, limit):
    return ["unknown"] * len(batch)


class ScoreTests(unittest.TestCase):
    def test_answers(self):
        self.assertTrue(ev.score("the UK.", ["United Kingdom", "UK"], "ripple"))
        self.assertFalse(ev.score("Ukraine", ["UK"], "ripple"))
        self.assertIsNone(ev.score("anything", [], "ripple"))
        self.assertTrue(ev.score("South Korea. The country", ["South Korea"], "cloze"))
        self.assertFalse(ev.score("India", ["Ind"], "cloze"))
        self.assertEqual(ev.final_answer("Japan\nAnswer: China\n\nQuestion: Next", "cot"), "China")
        self.assertEqual(ev.final_answer("Japan\nQuestion: next\nAnswer: China", "cot"), "")
        self.assertEqual(ev.final_answer(" Japan\nQ: Other A: Korea", "qa"), "Japan")
        self.assertFalse(ev.combine([True, False], "AND"))
        self.assertTrue(ev.combine([True, False], "OR"))
        self.assertIsNone(ev.combine([None], "OR"))

    def test_conditional_gate_and_macro(self):
        axis = data.AXES[0]
        def case(passed, eligible, direct):
            axes = {k: [] for k in data.AXES}
            axes[axis] = [dict(passed=p, eligible=eligible) for p in passed]
            return dict(direct=dict(correct=direct), old_hit=None, axes=axes)
        results = ev.aggregate("RippleEdits", [case([True, True, False], True, True),
                                                case([False], True, True), case([True], False, True),
                                                case([True], True, False)])
        self.assertEqual(results[axis]["n"], 2)
        self.assertEqual(results[axis]["eligible_tests"], 5)
        self.assertEqual(results[axis]["scored_tests"], 4)
        self.assertAlmostEqual(results[axis]["accuracy"], 1/3)
        self.assertIsNone(results[data.AXES[1]]["accuracy"])

    def test_ripple_gate_reuses_unedited_knowledge(self):
        axis = data.AXES[0]
        def query(p):
            return dict(prompt=p, answers=[dict(value="city", aliases=["town"])])
        rec = {k: [] for k in data.AXES}
        rec.update(example_type="recent")
        rec[axis] = [dict(test_queries=[query("test")], condition_queries=[query(k)], test_condition="OR")
                     for k in ("known", "unknown")]
        row = dict(edits=[data.edit("{} is", "A", "London", None)], aliases={"new": []}, record=rec)
        before = ev.ripple(row, ev.Queries(lambda ps, _: ["town" if p == "known" else "no" for p in ps], ""), None)
        def respond(ps, limit):
            self.assertNotIn("unknown", ps)
            self.assertEqual(limit, 20)
            return ["London" if p == "A is" else "town" for p in ps]
        after = ev.ripple(row, ev.Queries(respond, ""), before)
        self.assertEqual([t["eligible"] for t in after["axes"][axis]], [True, False])
        self.assertEqual(ev.aggregate("RippleEdits", [after])[axis]["accuracy"], 1)

    def test_paired_gaps(self):
        axis = data.AXES[0]
        def case(direct, eligible, passed):
            axes = {k: [] for k in data.AXES}
            axes[axis] = [dict(passed=p, eligible=e) for e, p in zip(eligible, passed)]
            return dict(direct=dict(correct=direct), axes=axes)
        left = {"a": case(True, [True, True], [False, True]), "b": case(False, [True], [True])}
        right = {"a": case(True, [True, False], [True, True]), "b": case(True, [True], [True])}
        scores = {k: v for k, *v in ev.paired_gaps("RippleEdits", left, right)}
        self.assertEqual(scores[axis], [1, 0, 100, 100])
        self.assertEqual(scores["edit_success"], [2, 50, 100, 50])
        self.assertEqual(scores[data.AXES[1]], [0, None, None, None])
        with self.assertRaises(ValueError):
            list(ev.paired_gaps("RippleEdits", left, {}))

    def test_edit_vs_case_weighting(self):
        def case(values):
            probes = [{"correct": x} for x in values]
            return dict(edits=probes, hops=probes, standard=probes, cot=probes)
        result = ev.aggregate("MQuAKE", [case([True, False, True]), case([False])])
        self.assertEqual(result["edit_wise"]["n"], 4)
        self.assertEqual(result["edit_wise"]["accuracy"], 0.5)
        self.assertEqual(result["instance_wise"]["accuracy"], 0)
        self.assertEqual(result["standard"]["accuracy"], 0.5)
        self.assertEqual(ev.headline("MQuAKE", result)["portability"], 50)
        pairs = list(ev.paired_gaps("MQuAKE", {"a": case([True, False])}, {"a": case([True, True])}))
        self.assertEqual(pairs[0], ("edit_wise", 2, 50, 100, 50))
        self.assertEqual(pairs[1], ("instance_wise", 1, 0, 100, 100))
        self.assertEqual(pairs[2], ("standard", 1, 100, 100, 0))


@unittest.skipUnless(all(sample_path(n).is_file() for n in data.NAMES), "Build the native subsets first")
class SubsetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.samples = {name: data.prepare(name) for name in data.NAMES}

    def test_samples_and_edits(self):
        for name, (sample, digest) in self.samples.items():
            rows = data.load_sample(sample_path(name), digest)["records"]
            self.assertEqual(len(rows), len({x["id"] for x in rows}))
            self.assertEqual(len(rows), 100)
            self.assertEqual(len({(r["source"], r["index"]) for r in rows}), 100)
            with self.assertRaises(ValueError):
                data.load_sample(sample_path(name), "wrong")
            for r in rows:
                for method in ("ft", "lora", "loco", "rome", "alphaedit"):
                    inputs = data.inputs([r], method)
                    self.assertEqual(len(inputs), len(r["edits"]))
                    for e, arg in zip(r["edits"], inputs):
                        self.assertEqual(arg["prompt"].format(arg["subject"]), e["prompt"])
                        self.assertEqual(arg["target_new"], e["target_new"])
                        self.assertNotIn("record", arg)
                        if name == "RippleEdits":
                            self.assertEqual(e["prompt"] + " " + e["target_new"] + ".", r["record"]["edit"]["prompt"])
            if name == "MQuAKE":
                info = data.splits.load(data.DATA / name / rows[0]["source"])
                self.assertTrue({r["index"] for r in rows} <= set(data.splits.indices(info, "test")))
                self.assertEqual(len(data.inputs(rows, "rome")), 190)

    def test_mquake_fewshot_and_edited_hops(self):
        sample, _ = self.samples["MQuAKE"]
        row = next(r for r in sample["records"] if len(r["edits"]) == 2 and len(r["record"]["single_hops"]) == 3)
        base = ev.mquake(row, ev.Queries(fake, ""), None, sample["examples"])
        self.assertTrue(all(h["mode"] == "qa" for h in base["hops"]))
        gold = row["record"]["new_answer"]
        def respond(prompts, limit):
            return [("reasoning\nAnswer: " + gold if limit == 128 else gold)
                    if row["record"]["questions"][2] in p else "unknown" for p in prompts]
        post = ev.mquake(row, ev.Queries(respond, ""), base, sample["examples"])
        self.assertEqual([h["mode"] for h in post["hops"]].count("cloze"), 2)
        self.assertEqual([q["correct"] for q in post["cot"]], [False, False, True])
        for e in row["edits"]:
            probe = post["hops"][e["hop"]]
            self.assertEqual(post["trace"][probe["query"]]["prompt"], e["prompt"])
        self.assertEqual(ev.aggregate("MQuAKE", [post])["standard"]["accuracy"], 1)

    def test_all_records_dry_scoring(self):
        for name, (sample, _) in self.samples.items():
            with tempfile.TemporaryDirectory() as path:
                evaluator = ev.Evaluator(sample, True, path)
                rows = sample["records"]
                evaluator.evaluate(rows, 0, fake)
                evaluator.evaluate(rows, 1, fake)
                result = evaluator.summary()
                self.assertEqual(result["records"], 100)
                for row in rows:
                    case = evaluator.after[row["id"]]
                    self.assertTrue(all(t["prompt"].startswith("Imagine that ") for t in case["trace"]))
                    self.assertFalse(any(t["prompt"].startswith("Imagine that ")
                                         for t in evaluator.before[row["id"]]["trace"]))
                    for e in row["edits"]:
                        self.assertIn(e["prompt"] + " " + e["target_new"], case["trace"][0]["prompt"])
                if name == "MQuAKE":
                    self.assertEqual(result["after"]["edit_wise"]["n"], 190)
                else:
                    self.assertTrue(all(result["after"][k]["accuracy"] is None for k in data.AXES))

    def test_runner_with_fake_weights(self):
        """Exercise the dashboard runner's dispatch and reset loop without any model or GPU."""
        import torch
        with patch.dict(sys.modules, {"transformers": Mock()}):
            import run_experiment as runner
        pairs = [("MQuAKE", method) for method in ("rome", "alphaedit", "loco", "ft", "lora")]
        for name, method in pairs + [("RippleEdits", "edit_context")]:
            sample, digest = self.samples[name]
            model = Mock(training=False)
            model.to.return_value = model
            model.weight = torch.nn.Parameter(torch.zeros(1))
            model.named_parameters.return_value = [("weight", model.weight)]
            util, device = Mock(), Mock()
            util.nethook.get_parameter.side_effect = getattr
            device.copy_to_param.side_effect = lambda p, v: p.copy_(v)
            hp = Mock(model_name="models/Qwen3-4B", device=0, P_loc=None, stats_dir=None, base_config=None)
            hp.to_dict.return_value = {}
            hp.layers, hp.rewrite_module_tmp, hp.lora_type = [0], "weight", "lora"
            hp.objective_optimization = "target_new"
            factory = Mock()
            factory.from_hparams.return_value = hp
            mods = {"easyeditor.util": util, "easyeditor.util.device": device, "loss_log": Mock(),
                    "eval_utils": Mock(), "easyeditor": Mock()}
            mods["eval_utils"].memory_snapshot.return_value = {}
            calls = []
            def train(m, tok, inputs, hparams, interval, checkpoint):
                self.assertEqual(hparams.batch_size, len(inputs))
                self.assertTrue(all("{}" not in x["prompt"] for x in inputs))
                calls.append((m.weight.item(), len(inputs)))
                with torch.no_grad():
                    m.weight.add_(1)
                checkpoint(interval, 0.2)
            mods["easyeditor.models.ft.ft_hparams"] = Mock(FTHyperParams=factory)
            mods["easyeditor.models.lora.lora_hparams"] = Mock(LoRAHyperParams=factory)
            mods["checkpointed_ft"] = Mock(execute_ft_checkpointed=train)
            mods["checkpointed_lora"] = Mock(execute_lora_checkpointed=train)
            mods["peft"] = Mock(get_peft_model=Mock(return_value=model))
            def apply(m, tok, inputs, hp, **opts):
                if method == "alphaedit":
                    self.assertTrue(opts["reset_cache"])
                calls.append((m.weight.item(), len(inputs)))
                saved = m.weight.clone()
                with torch.no_grad():
                    m.weight.add_(1)
                return m, {"weight": saved}
            with tempfile.TemporaryDirectory() as tmp:
                argv = ["run_experiment.py", "--model", "qwen3-4b", "--method", method, "--out_root", tmp,
                        "--run_name", "mock", "--native_comparison", name, "--data_path", str(sample_path(name)),
                        "--expected_dataset_hash", digest, "--ds_size", "full", "--evaluation_modes", "original"]
                if method != "edit_context":
                    argv += ["--edit_mode", "single"]
                with patch.dict(sys.modules, mods), patch.object(sys, "argv", argv), \
                     patch.object(runner.AutoModelForCausalLM, "from_pretrained", return_value=model), \
                     patch.object(runner.AutoTokenizer, "from_pretrained", return_value=Mock()), \
                     patch.object(runner, "_import", side_effect=[factory, apply]), \
                     patch.object(ev, "generate", side_effect=lambda m, t, d, b, n: fake(b, n)), \
                     contextlib.redirect_stdout(io.StringIO()):
                    runner.main()
                summary = json.loads((Path(tmp) / "runs/mock/summary.json").read_text())
                self.assertEqual(summary["benchmark_scores"]["records"], 100)
                self.assertEqual(summary["headline_evaluation"], name)
                self.assertEqual(summary["dataset_identity"], digest)
                self.assertEqual(model.weight.item(), 0)
                if method == "rome":
                    self.assertEqual(calls, [(j, 1) for r in sample["records"] for j in range(len(r["edits"]))])
                elif method != "edit_context":
                    self.assertEqual(calls, [(0, len(r["edits"])) for r in sample["records"]])
                else:
                    self.assertEqual(calls, [])
