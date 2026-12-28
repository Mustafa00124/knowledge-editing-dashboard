"""DL Edit Core's result keys are record, intervention, probe, method, model."""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import config
import sid_reasoning as reader

MODEL = "qwen3-4b"


class ReasoningStatusTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.records = root / "datasets" / "Sid2" / "records.json"
        self.records.parent.mkdir(parents=True)
        self.report = root / "main" / "sid_reasoning" / "records" / "test.json"
        self.report.parent.mkdir(parents=True)
        for key, folder in (("DATASETS_DIR", "datasets"), ("MAIN_RESULTS_DIR", "main")):
            override = patch.object(config, key, root / folder)
            override.start()
            self.addCleanup(override.stop)
        q = {"prompt": "Which?", "original_answer": "A", "options": ["A", "B", "C", "D", "E"]}
        self.rec = dict(id="test", topic="biology", operation="revision", family="role",
                        reasoning=q, locality={"near": dict(q, new_answer="A")},
                        interventions=[dict(key=k, reasoning_answer=target, support={},
                                            direct=dict(q, paraphrase="What?", new_answer="C"))
                                       for k, target in (("p1", "B"), ("p2", "C"), ("rule", "C"))])

    def read(self, arms=None, mtime=None):
        self.records.write_text(json.dumps([self.rec]))
        if mtime is not None:
            os.utime(self.records, (mtime, mtime))
        if arms is not None:
            self.report.write_text(json.dumps({"record_sha256": reader.record_hash(self.rec),
                                               "interventions": arms}))
        return reader.status("biology", self.rec["operation"], "role")

    def test_missing_has_shared_roster_but_no_scores(self):
        status = self.read()
        self.assertIn(MODEL, status["models"])
        self.assertEqual(status["methods"][0]["key"], "edit_context")
        self.assertFalse(status["records"])

    def test_edits_and_probes_remain_distinct(self):
        before = {"response": "A", "verdict": {"label": "ORIGINAL"}}
        after = {"response": "B", "verdict": {"label": "NEW"}}
        result = {"before": before, "after": after, "edit_context": "A becomes B"}
        method = {"edit_context": {MODEL: result}}
        audit = {MODEL: {"score": 1, "response": "A"}}
        formal = {"status": "pass", "checker": "hermit", "lines": ["pre: pass"]}
        arms = self.read({
            "p1": {"formal": formal, "queries": {"reasoning": {"audit": audit, "methods": method}}},
            "rule": {"queries": {"reasoning": {"methods": {"ft": {MODEL: {
                "before": before, "after": before}}}}, "paraphrase": {"audit": audit}}},
        })["records"]["test"]["interventions"]
        self.assertEqual(arms["p1"]["formal"], formal)
        self.assertIsNone(arms["rule"]["formal"])
        self.assertFalse(arms["p2"]["queries"])
        p1 = arms["p1"]["queries"]["reasoning"]
        self.assertEqual(p1["audit"][MODEL]["status"], "green")
        ctx = p1["methods"]["edit_context"][MODEL]
        self.assertEqual(ctx["expected"]["new_answer"], "B")
        self.assertEqual(ctx["after"]["dot"]["status"], "pass")
        self.assertEqual(ctx["edit_context"], "A becomes B")
        rule = arms["rule"]["queries"]
        ft = rule["reasoning"]["methods"]["ft"][MODEL]
        self.assertEqual(ft["expected"]["new_answer"], "C")
        self.assertEqual(ft["after"]["dot"]["status"], "original")
        self.assertTrue(rule["paraphrase"]["audit"][MODEL]["prompt"].startswith("What?"))
        self.assertTrue(rule["paraphrase"]["audit"][MODEL]["prompt"].endswith("D. D E. E"))
        self.assertFalse(rule["reasoning"]["audit"])
        self.assertFalse(reader.status("biology", "revision", "concept")["records"])

    def test_unknown_baseline_and_locality(self):
        self.rec["operation"] = "expansion"
        self.rec["reasoning"]["original_answer"] = None
        self.rec["interventions"][1]["support"] = {"p1": "First.", "rule": "Rule."}
        audit = {MODEL: {"score": 0, "response": "B"}}
        result = {"before": {"response": "B"}, "after": {"response": "B", "verdict": {"label": "SAME"}}}
        q = self.read({"p2": {"queries": {
            "reasoning": {"audit": audit, "methods": {"ft": {MODEL: result}}},
            "near": {"audit": audit, "methods": {"ft": {MODEL: result}}},
        }}})["records"]["test"]["interventions"]["p2"]["queries"]
        self.assertEqual(q["reasoning"]["audit"][MODEL]["status"], "unscored")
        self.assertTrue(q["reasoning"]["audit"][MODEL]["prompt"].startswith("First. Rule. Which?"))
        self.assertTrue(q["reasoning"]["methods"]["ft"][MODEL]["before"]["unscored"])
        self.assertEqual(q["near"]["audit"][MODEL]["status"], "red")
        self.assertNotIn("Rule.", q["near"]["audit"][MODEL]["prompt"])
        self.assertEqual(q["near"]["methods"]["ft"][MODEL]["after"]["dot"]["status"], "kept")

    def test_two_formats_keep_audits_and_methods_separate(self):
        arm = self.rec["interventions"][0]
        arm["direct"]["open"] = dict(prompt="Short?", paraphrase="Rephrase?", original_answer="A", new_answer="C")
        method = {MODEL: dict(before={"response": "A", "verdict": {"label": "ORIGINAL"}},
                              after={"response": "C", "verdict": {"label": "NEW"}})}
        self.read({"p1": {"formats": {
            "choice": {"queries": {"direct": {"audit": {MODEL: {"score": 0}}}}},
            "open": {"queries": {"direct": {"audit": {MODEL: {"score": 1}},
                    "methods_by_edit": {"choice": {"ft": method}}}}}
        }}})
        def fetch(edit, fmt):
            status = reader.status("biology", "revision", "role", edit, fmt)
            return status["records"]["test"]["interventions"]["p1"]["queries"]["direct"]
        self.assertEqual(fetch("choice", "choice")["audit"][MODEL]["score"], 0)
        for edit in ("choice", "open"):
            result = fetch(edit, "open")
            self.assertEqual(result["audit"][MODEL]["prompt"], "Short?")
            self.assertEqual(result["audit"][MODEL]["score"], 1)
            self.assertEqual("ft" in result["methods"], edit == "choice")
        with self.assertRaises(ValueError):
            fetch("choice", "yes_no")

    def test_changed_options_hide_previous_results(self):
        # Make the same-size rewrite observable to the preview cache even
        # when both fixture writes land in a single filesystem clock tick.
        self.read({"p1": {"formal": {"status": "pass"}}}, mtime=1)
        self.rec["reasoning"]["options"].reverse()
        self.assertEqual(self.read()["records"]["test"], {"stale": True})

    def test_paired_browsers_isolate_identical_records_and_fixed_audits(self):
        self.rec["fixed_knowledge"] = [
            {"key": "sugar", "statement": "Milk sugar is lactose.", "kind": "fact",
             "prompt": "Which sugar?", "original_answer": "Lactose",
             "options": ["Maltose", "Lactose", "Sucrose", "Fructose", "Glucose"]},
        ]
        self.read({"rule": {"formal": {"status": "pass"}}})
        for version in (1, 2):
            dataset = f"SidReasoning{version}"
            records = config.DATASETS_DIR / dataset / "records.json"
            records.parent.mkdir()
            records.write_text(self.records.read_text())
            result = config.MAIN_RESULTS_DIR / f"dl_edit_core_{version}" / "records" / "test.json"
            result.parent.mkdir(parents=True)
            result.write_text(json.dumps({
                "record_sha256": reader.record_hash(self.rec),
                "interventions": {"rule": {"formal": {"checker": dataset}}},
                "fixed_knowledge": {"sugar": {"formats": {
                    "choice": {"audit": {MODEL: {"score": version - 1}}},
                    "open": {"audit": {MODEL: {"score": 2 - version}}},
                }}},
            }))
        for version in (1, 2):
            dataset = f"SidReasoning{version}"
            for fmt in ("choice", "open"):
                current = reader.status("biology", "revision", "role", eval_format=fmt, dataset=dataset)
                self.assertEqual(current["dataset"], dataset)
                rec = current["records"]["test"]
                self.assertEqual(rec["interventions"]["rule"]["formal"]["checker"], dataset)
                row = rec["fixed_knowledge"]["sugar"]["audit"][MODEL]
                self.assertEqual(row["expected"], "Lactose")
                self.assertEqual("B. Lactose" in row["prompt"], fmt == "choice")
                self.assertEqual(row["status"], "green" if (fmt == "choice") == (version == 2) else "red")

    def test_result_folders_keep_older_snapshots_readable(self):
        root = config.MAIN_RESULTS_DIR
        legacy = root / "sid_reasoning_1"
        primary = root / "dl_edit_core_1"
        legacy.mkdir()
        self.assertEqual(reader.result_folder(root, "SidReasoning1"), legacy)
        primary.mkdir()
        self.assertEqual(reader.result_folder(root, "SidReasoning1"), primary)
        self.assertEqual(reader.result_folder(root, "SidReasoning2"), root / "dl_edit_core_2")

    def test_version_is_allowlisted(self):
        for name in ("SidsDataset", "../SidReasoning1", "sid_reasoning_1"):
            with self.assertRaises(ValueError):
                reader.status("biology", "revision", "role", dataset=name)

    def test_fully_supplied_expansion_is_separate_from_original(self):
        self.rec["operation"] = "expansion"
        self.rec["reasoning"]["original_answer"] = None
        for e in self.rec["interventions"]:
            e["explanation"] = "Given " + e["key"]
            e["reasoning_answer"] = "C"
        self.read({"rule": {"formats": {"choice": {"queries": {
            "reasoning": {"audit": {MODEL: {"score": None}}}
        }}}}})
        saved = json.loads(self.report.read_text())
        saved["complete_expansion"] = {"choice": {"audit": {MODEL: {"score": 1, "response": "C"}}}}
        self.report.write_text(json.dumps(saved))
        rec = self.read()["records"]["test"]
        original = rec["interventions"]["rule"]["queries"]["reasoning"]["audit"][MODEL]
        self.assertEqual(original["status"], "unscored")
        self.assertIsNone(original["expected"])
        diagnostic = rec["complete_expansion"]["audit"][MODEL]
        self.assertEqual(diagnostic["status"], "green")
        self.assertEqual(diagnostic["expected"], "C")
        self.assertTrue(diagnostic["prompt"].startswith("Given p1 Given p2 Given rule Which?"))
