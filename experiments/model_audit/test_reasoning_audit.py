import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock

import audit
import reasoning_audit as ra
from sid_reasoning_protocol import FORMATS, request


class ReasoningAuditTests(unittest.TestCase):
    def setUp(self):
        path = Path(audit.PROJECT_ROOT) / "datasets/Sid2/records.json"
        if not path.exists():
            self.skipTest("SID Reasoning export unavailable")
        self.records = json.loads(path.read_bytes())
        self.all_rows = ra.prompts(self.records)
        self.rows = [r for r in self.all_rows if r["format"] == "choice"]

    def test_refresh_keeps_only_changed_probes_in_both_formats(self):
        rows = self.all_rows
        self.assertEqual(ra.changed_probes(rows, rows), [])
        old = [dict(rows[0], prompt="previous wording"), *rows[1:]]
        subset = ra.changed_probes(rows, old)
        self.assertEqual(len(subset), 2)
        self.assertEqual({r["format"] for r in subset}, set(FORMATS))
        self.assertTrue(all(r["uses"] == rows[0]["uses"] for r in subset))
        with self.assertRaises(ValueError):
            ra.snapshot_path("records.json", "../bad")

    def test_shared_prompts_and_missing_gold(self):
        self.assertEqual(len(self.rows), 1550)
        self.assertEqual(sum(len(r["uses"]) for r in self.rows), 2500)
        self.assertEqual(sum(r["original_answer"] is not None for r in self.rows), 800)
        by_use = {tuple(use): row for row in self.rows for use in row["uses"]}
        self.assertEqual(len(by_use), 2500)
        for rec in self.records:
            for edit in rec["interventions"]:
                def probe(key):
                    return by_use[rec["id"], edit["key"], key]
                for k in ("near", "far"):
                    self.assertTrue(probe(k)["prompt"].startswith(rec["locality"][k]["prompt"]))
                prefix = " ".join([*edit["support"].values(), rec["reasoning"]["prompt"]])
                self.assertTrue(probe("reasoning")["prompt"].startswith(prefix))
                self.assertTrue(probe("direct")["prompt"].startswith(edit["direct"]["prompt"]))
                self.assertTrue(probe("paraphrase")["prompt"].startswith(edit["direct"]["paraphrase"]))

    def test_five_choices_and_pre_edit_knowledge(self):
        for row in self.rows:
            self.assertEqual(len(set(row["options"])), 5)
            for letter, value in zip("ABCDE", row["options"]):
                self.assertIn(f"{letter}. {value}", row["prompt"])
            row["score"] = 0
        rev = next(r for r in self.records if r["operation"] == "revision" and len(r["interventions"]) == 3)
        by_use = {tuple(use): row for row in self.rows for use in row["uses"]}
        def result():
            return ra.knowledge(self.records, self.all_rows, "choice")
        for arm, key in [("p1", "direct"), ("p2", "paraphrase"), ("rule", "paraphrase")]:
            by_use[rev["id"], arm, key]["score"] = 1
        stats = result()
        self.assertEqual(stats["premises"], dict(known=2, unknown=148, unscored=0, total=150))
        self.assertEqual(stats["rules"], dict(known=1, unknown=99, unscored=0, total=100))
        self.assertEqual(stats["records"], dict(known=1, unknown=99, unscored=0, total=100))
        by_use[rev["id"], "p2", "paraphrase"]["score"] = None
        self.assertEqual(result()["records"]["unscored"], 1)
        by_use[rev["id"], "p2", "paraphrase"]["score"] = 0
        self.assertEqual(result()["records"]["known"], 0)
        self.rows[0]["options"].pop()
        with self.assertRaisesRegex(ValueError, "Invalid options"):
            ra.prompts(self.records)

    def test_independent_formats_and_open_references(self):
        self.assertEqual(len(self.all_rows), 3100)
        self.assertEqual(sum(len(r["uses"]) for r in self.all_rows), 5000)
        for row in self.all_rows:
            self.assertNotIn("new_answer", row)
            self.assertNotIn("new_accept", row)
            if row["format"] == "open":
                self.assertNotIn("options", row)
                self.assertNotIn(" E. ", row["prompt"])
            row["score"] = int(row["format"] == "open")
        for fmt in FORMATS:
            count = ra.knowledge(self.records, self.all_rows, fmt)["records"]
            self.assertEqual(count["known"], 100 if fmt == "open" else 0)
        for rec in self.records:
            for arm in rec["interventions"]:
                for edit_fmt in FORMATS:
                    for eval_fmt in FORMATS:
                        req = request(rec, arm["key"], edit_fmt, eval_fmt)
                        self.assertEqual(" E. " in req["edit"]["prompt"], edit_fmt == "choice")
                        self.assertEqual(req["edit"]["target"], arm["direct"]["new_answer"])
                        for k, q in req["queries"].items():
                            self.assertEqual("options" in q, eval_fmt == "choice")
                            self.assertEqual(q["format"], eval_fmt)
                            for statement in arm["support"].values():
                                self.assertEqual(statement in q["prompt"], k == "reasoning")
        with self.assertRaises(ValueError):
            request(self.records[0], "p1", "yes_no", "open")

    def test_copper_diagnostic(self):
        from collections import Counter
        probes = list(ra.copper_prompts(self.records))
        self.assertEqual(len(set(x["prompt"] for x in probes)), 960)
        counts = Counter((x["condition"], x["position"], x["stem"]) for x in probes)
        self.assertEqual(set(counts.values()), {24})
        original = {x["prompt"] for x in probes if x["condition"] == "original" and x["original_order"]}
        self.assertEqual(original, {r["prompt"] for r in self.rows if
                          r["uses"][0][:2] == ["chemistry-07-revision", "p2"]
                          and r["uses"][0][2] in ("direct", "paraphrase")})
        self.assertFalse(any("new_answer" in x or "uses" in x for x in probes))

    def test_locality_refresh_is_scoped(self):
        subset = ra.locality_subset(self.all_rows, "biology-01.far,biology-06.near")
        self.assertEqual(len(subset), 4)
        for row in subset:
            self.assertEqual({rid.rsplit("-", 1)[1] for rid, _, _ in row["uses"]}, {"revision", "expansion"})
            self.assertTrue(all(key in ("near", "far") for _, _, key in row["uses"]))
        for bad in ("biology-01.reasoning", "missing.far"):
            with self.assertRaises(ValueError):
                ra.locality_subset(self.all_rows, bad)

    def test_open_letter_is_text(self):
        judge = Mock()
        judge.label_answers.return_value = [dict(label="ORIGINAL", reason="C language")]
        r = dict(response="C", format="open", prompt="Which language?", original_answer="C")
        ra.grade([r], judge, "one")
        self.assertEqual(r["score"], 1)
        self.assertEqual(len(judge.label_answers.call_args.args[0]), 1)

    def test_rubric_and_model_inputs(self):
        path = Path(audit.PROJECT_ROOT) / "datasets/Sid2/records.json"
        digest = ra.sha256(path.read_bytes()).hexdigest()
        guides, _ = ra.load_guides(path, digest)
        self.assertTrue(guides)
        calibrated = ra.prompts(self.records, guides)
        for old, new in zip(self.all_rows, calibrated, strict=True):
            if old["format"] == "choice" or old["original_answer"] is None:
                self.assertEqual(old, new)
            for field in ("prompt", "original_answer", "uses"):
                self.assertEqual(old[field], new[field])
            self.assertNotIn("new_answer", new)
        def get(pair, key, reply):
            return dict(next(r for r in calibrated if r["format"] == "open" and
                             [pair+"-revision", key, "direct"] in r["uses"]), response=reply)
        rows = [get("literature-04", "rule", "Cellulose."), get("literature-07", "rule", "Chicago"),
                get("people-03", "p1", "UTC-5"), get("people-03", "p1", "UTC+5"),
                get("literature-04", "rule", "Definitely not cellulose")]
        judge = Mock()
        judge.label_answers.return_value = [dict(label="OTHER", reason="Denied")]
        ra.grade(rows, judge, "model")
        self.assertEqual([r["score"] for r in rows], [1, 0, 1, 0, 0])
        self.assertEqual(len(judge.label_answers.call_args.args[0]), 1)
        messages, *_ = ra.J.answer_prompt(rows[0], "some plant fibers")
        self.assertIn(rows[0]["grading_hint"], messages[0]["content"])
        self.assertIn("cellulose", messages[-1]["content"])
        self.assertIsNone(ra.J.exact_answer_label(rows[2], "UTC +5"))
        repeated = get("finance-02", "rule", "1p, 1p, 1p, 1p, ")
        judge.label_answers.return_value = []
        ra.grade([repeated], judge, "model")
        self.assertEqual(repeated["score"], 0)
        with self.assertRaisesRegex(ValueError, "changed"):
            ra.load_guides(path, digest, "wrong")
        with self.assertRaisesRegex(ValueError, "different dataset"):
            ra.load_guides(path, "wrong")

    def test_reuse_validates_mapping_and_preserves_verdict(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = Mock(model="test", run_name="new", sid_reasoning_regrade="xabc", out_root=tmp,
                        sid_reasoning_sha256="hash", chat_shots=2)
            folder = Path(tmp) / "runs/test_xabc/sid_reasoning"
            folder.mkdir(parents=True)
            (folder / "summary.json").write_text(json.dumps(dict(run="test_xabc", dataset="Sid2",
                dataset_sha256="hash", chat_shots=2, instruction="short", model="test", unique_prompts=1)))
            source = dict(self.rows[0], response="B", label="OTHER", score=0, reason="wrong")
            (folder / "responses.jsonl").write_text(json.dumps(source))
            target = self.rows[:1]
            self.assertEqual(ra.reuse_responses(args, target, "short"), "test_xabc")
            self.assertEqual(target[0]["previous"]["reason"], "wrong")
            self.assertEqual(target[0]["response"], "B")
            target[0]["options"].reverse()
            with self.assertRaisesRegex(ValueError, "mismatch"):
                ra.reuse_responses(args, target, "short")

    def test_grade_and_merge(self):
        for r in self.rows:
            r["response"] = ("ABCDE"[r["options"].index(r["original_answer"])] + "."
                             if r["original_answer"] is not None else "C")
        judge = Mock()
        judge.label_answers.return_value = []
        ra.grade(self.rows, judge, "one")
        judge.label_answers.assert_called_once_with([], salt="one")
        self.assertTrue(all(r["score"] == (1 if r["original_answer"] is not None else None)
                            for r in self.rows))
        for r in self.all_rows:
            if r["format"] == "open":
                r.update(response="open reply", score=0, label="OTHER", reason="")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rec = self.records[0]
            path = root / (rec["id"] + ".json")
            ra.publish(root, [rec], self.all_rows, "one", "run1")
            obj = json.loads(path.read_bytes())
            obj["interventions"]["p1"]["formal"] = {"status": "pass"}
            path.write_text(json.dumps(obj))
            ra.publish(root, [rec], self.all_rows, "two", "run2")
            arm = json.loads(path.read_bytes())["interventions"]["p1"]
            self.assertEqual(arm["formal"]["status"], "pass")
            for fmt in FORMATS:
                results = arm["formats"][fmt]["queries"]["reasoning"]["audit"]
                self.assertEqual(set(results), {"one", "two"})
                self.assertEqual(results["one"]["score"], int(fmt == "choice"))
