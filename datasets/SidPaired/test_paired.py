"""Integration and mutation checks for paired exports and model-audit prompts."""

import sys
import unittest
from collections import Counter
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path[:0] = [str(ROOT / "experiments" / s) for s in ("run_experiment", "model_audit", "sid_eval")]
import reasoning_audit as audit  # noqa: E402
from chains import build_chains  # noqa: E402
from generate import read  # noqa: E402
from sid_reasoning_protocol import (  # noqa: E402
    FORMATS,
    completed_probe,
    probe,
    request,
)
from verify import verify  # noqa: E402


class PairedChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {}
        cls.plans = {}
        cls.checks = read(HERE / "core_checks.json")["records"]
        for edition in (1, 2):
            path = HERE.parent / f"SidReasoning{edition}"
            if not (path / "records.json").exists():
                raise unittest.SkipTest("Paired data files unavailable")
            manifest = read(path / "SOURCE.json")
            files = {e["path"]: e["sha256"] for e in manifest["files"]}
            rows = audit.load_records(path / "records.json", files["records.json"])
            cls.rows[edition] = {r["id"]: r for r in rows}
            cls.plans[edition] = read(path / "groundings.json")["records"]

    def test_arms_and_controls_identical(self):
        self.assertEqual(len(self.rows[1]), 200)
        self.assertEqual(self.rows[1].keys(), self.rows[2].keys())
        for rid, short in self.rows[1].items():
            long = self.rows[2][rid]
            self.assertEqual(short["locality"], long["locality"])
            self.assertNotEqual(short["reasoning"]["prompt"], long["reasoning"]["prompt"])
            for e, f in zip(short["interventions"], long["interventions"], strict=True):
                self.assertEqual(
                    (e["key"], e["direct"], e["support"]), (f["key"], f["direct"], f["support"])
                )
            self.assertEqual(
                short["fixed_knowledge"],
                [x for x in long["fixed_knowledge"] if x["scope"] == "alternate"],
            )
            self.assertTrue(any(x["scope"] == "extension" for x in long["fixed_knowledge"]))

    def test_open_wording_trial(self):
        path = HERE.parent / "SidReasoning1"
        digest = read(path / "grading.json")["dataset_sha256"]
        guides, _ = audit.load_guides(path / "records.json", digest)
        rows = audit.prompts(list(self.rows[1].values()), guides)
        selected = [
            r for r in rows if r["format"] == "open"
            and r["uses"][0][:2] == ["biology-04-revision", "p2"]
            and r["uses"][0][2] in ("direct", "paraphrase")
        ]
        self.assertEqual(len(selected), 2)
        selected[0]["prompt"] += " Give a precise name."
        with self.assertRaises(ValueError):
            audit.open_trial(rows, "SidReasoning1", digest)
        selected[1]["prompt"] += " Specify the species."
        self.assertEqual(audit.open_trial(rows, "SidReasoning1", digest), selected)
        selected[0]["original_answer"] = "Changed key"
        with self.assertRaises(ValueError):
            audit.open_trial(rows, "SidReasoning1", digest)

    def test_answer_positions(self):
        for rows in self.rows.values():
            count = Counter()
            for r in rows.values():
                q = r["reasoning"]
                opts = q["options"]
                self.assertEqual(opts, rows[r["pair"] + "-expansion"]["reasoning"]["options"])
                if r["operation"] == "revision":
                    count[r["family"], "before", None, opts.index(q["original_answer"])] += 1
                for e in r["interventions"]:
                    count[r["family"], r["operation"], e["key"], opts.index(e["reasoning_answer"])] += 1
            for family, op, arm, _ in count:
                self.assertEqual(len({count[family, op, arm, i] for i in range(5)}), 1)

    def test_expansion_visible_links(self):
        for rows in self.rows.values():
            for r in rows.values():
                if r["operation"] != "expansion":
                    continue
                for fmt in FORMATS:
                    full = completed_probe(r, fmt)
                    self.assertIsNotNone(full["original_answer"])
                    self.assertNotIn("new_answer", full)
                    for e in r["interventions"]:
                        q = probe(r, e, "reasoning", fmt)
                        self.assertIsNone(q["original_answer"])
                        self.assertIn(e["explanation"], full["prompt"])
                        self.assertNotIn(e["explanation"], q["prompt"])
                        self.assertEqual(full["original_answer"], q["new_answer"])
                        for fixed in r["fixed_knowledge"]:
                            self.assertNotIn(fixed["statement"], full["prompt"])

    def test_preedit_grading_and_results_isolation(self):
        x, y = (list(rows.values()) for rows in self.rows.values())
        with self.assertRaises(ValueError):
            audit.dataset_name(x + y)
        for i, rows in enumerate([x, y], 1):
            self.assertEqual(audit.DATASET_FOLDERS[audit.dataset_name(rows)], f"dl_edit_core_{i}")
            qs = audit.prompts(rows)
            self.assertTrue(all("new_answer" not in q for q in qs))
            for fmt in FORMATS:
                active = [q for q in qs if q["format"] == fmt]
                self.assertEqual(
                    sum(any(u[2] == "complete_expansion" for u in q["uses"]) for q in active), 100
                )
                self.assertEqual(sum(q["original_answer"] is None for q in active), 750)
                self.assertEqual(
                    sum(any(u[2] == "fixed" for u in q["uses"]) for q in active), 133 if i == 1 else 430
                )

    def test_displayed_proofs_match_groundings(self):
        for edition, rows in self.rows.items():
            stored = read(HERE.parent / f"SidReasoning{edition}" / "chains.json")
            built = build_chains(list(rows.values()), self.plans[edition])
            self.assertEqual([item["id"] for item in stored], list(rows))
            for item, rendered in zip(stored, built, strict=True):
                rid = item["id"]
                r = rows[rid]
                expansion = r["operation"] == "expansion"
                paths = item["paths"]
                plans = self.plans[edition][rid]
                self.assertEqual(item, rendered, rid)
                self.assertEqual(set(paths), {"complete"} if expansion else set(plans), rid)
                answers = {e["key"]: e["reasoning_answer"] for e in r["interventions"]}
                answers["before"] = r["reasoning"]["original_answer"]
                rules = {"rule"} | {q["key"] for q in r["fixed_knowledge"] if q["kind"] == "rule"}
                for arm, plan in plans.items():
                    with self.subTest(edition=edition, record=rid, arm=arm):
                        steps = paths["complete" if expansion else arm]
                        self.assertEqual(steps[-1]["kind"], "conclusion")
                        self.assertEqual(steps[-1]["text"], answers[arm])
                        self.assertFalse(any("?" in s["text"] for s in steps))
                        self.assertCountEqual(
                            [(s["key"], s["kind"]) for s in steps if "key" in s],
                            [(k, "rule" if k in rules else "premise") for k in plan["required"]],
                        )

    def test_missing_milk_link_rejected(self):
        rid = "biology-02-revision"
        r = deepcopy(self.rows[2][rid])
        path = self.plans[2][rid]
        verify(r, path, self.checks[rid])
        r["fixed_knowledge"] = [x for x in r["fixed_knowledge"] if x["original_answer"] != "Lactose"]
        with self.assertRaises(AssertionError):
            verify(r, path, self.checks[rid])

    def test_corrupt_key_or_changed_rule_rejected(self):
        rid = "people-06-revision"
        for edit in (True, False):
            r = deepcopy(self.rows[2][rid])
            if edit:
                r["interventions"][-1]["direct"]["new_answer"] = "Father"
            else:
                r["reasoning"]["original_answer"] = "Wrong"
            with self.assertRaises(AssertionError):
                verify(r, self.plans[2][rid], self.checks[rid])

    def test_verbatim_distractor_without_letter(self):
        from unittest.mock import Mock

        judge = Mock()
        judge.label_answers.return_value = []
        row = dict(
            format="choice",
            options=["Danube", "Seine", "Vistula", "Rhine", "Thames"],
            original_answer="Thames",
            response="Seine",
        )
        audit.grade([row], judge, "model")
        self.assertEqual(row["score"], 0)
        judge.label_answers.assert_called_once_with([], salt="model")

    def test_protocol(self):
        for rows in self.rows.values():
            for r in rows.values():
                for e in r["interventions"]:
                    for mode in FORMATS:
                        for fmt in FORMATS:
                            item = request(r, e["key"], mode, fmt)
                            self.assertEqual(
                                set(item["queries"]),
                                {"direct", "paraphrase", "near", "far", "reasoning"},
                            )
                            self.assertEqual(
                                item["edit"]["target"], probe(r, e, "direct", mode)["new_answer"]
                            )
                            self.assertEqual(item["queries"]["reasoning"]["format"], fmt)


if __name__ == "__main__":
    unittest.main()
