"""Rule selection for the audit, post-edit probes and edit-in-context control."""
import json
from pathlib import Path
import unittest

import audit_queries as AQ


def variants(rec, item, supplied=False):
    return {v["level"]: v for v in AQ.hint_variants(
        rec, item, "derived[0]", "derived", item.get("new_answer"), world="edited",
        supplied=rec["edit"]["statement"] if supplied else "")}


class ConceptHints(unittest.TestCase):
    def test_main_questions_with_extra_facts_before_the_rule(self):
        root = Path(__file__).resolve().parents[2] / "datasets/SidsDataset/records"
        for rid, indices in [
            ("technology-insert-0009", [3]), ("geography-replace-0002", [3]),
            ("people-replace-0013", [0, 2]), ("people-replace-0014", [0, 2]),
        ]:
            topic, op, _ = rid.split("-")
            rec = json.loads((root / topic / op / (rid + ".json")).read_text())
            for index in indices:
                with self.subTest(record=rid, index=index):
                    item = rec["queries"]["derived"][index]
                    tag = "(catalogue)" if rec["box"] == "abox" else "(edit)"
                    expected = next(s.removesuffix(tag).strip() for s in item["chain"] if s.endswith(tag))
                    hints = variants(rec, item)
                    self.assertEqual(hints["rule"]["facts"], [expected])
                    if "both" in hints:
                        self.assertEqual(hints["both"]["rules"], [expected])
                    control = variants(rec, item, supplied=True)
                    if rec["box"] == "tbox":
                        self.assertNotIn("rule", control)
                        self.assertNotIn("both", control)
                    else:
                        self.assertEqual(control["rule"]["facts"], [expected])

    def test_geography_expansions_now_supply_stored_bridges(self):
        root = Path(__file__).resolve().parents[2] / "datasets/SidsDataset/records/geography/insert"
        for i, index in [(1, 2), (2, 3), (3, 2)]:
            rec = json.loads((root / f"geography-insert-{i:04}.json").read_text())
            q = rec["queries"]["derived"][index]
            self.assertEqual(variants(rec, q)["bridge"]["facts"], q["bridge"])
            self.assertNotIn("rule", variants(rec, q))

    def test_background_rules_survive_reordering_and_omit_annotations(self):
        rec = {"revision": "base", "box": "tbox", "edit_operation": "insert", "edit": {"statement": "Every A is B. Pip is A."}}
        item = {"inference": "conceptual", "prompt": "Is Pip D?", "bridge": ["Pip is A."],
                "chain": ["Pip is A. (edit)", "Every A is B. (edit)", "Every B is C. (catalogue)",
                          "Every C is D. (rule)", "So Pip is D."]}
        for supplied in (True, False):
            self.assertEqual(variants(rec, item, supplied)["rule"]["facts"], ["Every B is C.", "Every C is D."])
        item["chain"] = ["Every A is B. (edit)", "Pip is A. (edit)", "So Pip is B."]
        self.assertEqual(variants(rec, item)["rule"]["facts"], ["Every A is B."])

    def test_no_guess_when_only_facts_are_present(self):
        rec = {"revision": "base", "box": "abox", "edit_operation": "replace"}
        item = {"inference": "conceptual", "prompt": "What kind?", "chain": [
            "Pip is A. (edit)", "Pip has a pet. (presupposition)", "So Pip has a cat."]}
        self.assertNotIn("rule", variants(rec, item))
