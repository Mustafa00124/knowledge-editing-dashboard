"""Main belief-set routes and their prompt variants."""
import json
import unittest
from pathlib import Path
from unittest.mock import patch

import justify
import premise_chains
import question_formats
from staging.align_contraction_abox_hand import belief_set

ROOT = Path(__file__).resolve().parent


def read(rid):
    topic, op, _ = rid.split("-")
    return json.loads((ROOT / "records" / topic / op / (rid + ".json")).read_text())


class PremiseChecks(unittest.TestCase):
    def test_all_main_routes(self):
        counts = {"replace": 0, "delete": 0}
        for op in counts:
            for path in (ROOT / "records").glob(f"*/{op}/*.json"):
                rec = json.loads(path.read_text())
                qs = rec["queries"]["derived"]
                if not any(q["inference"] == "premise" for q in qs):
                    continue
                with self.subTest(record=rec["id"]):
                    self.assertEqual([q["derivation"] for q in qs], ["joint", "conditional", "conditional", "forward"])
                    self.assertEqual([q["bridge"][0] for q in qs[1:3]], rec["edit"]["premises"])
                    for q in qs:
                        self.assertEqual(premise_chains.gaps(rec, q), [])
                        self.assertFalse(question_formats.check_variants("derived", q))
                        if op == "replace":
                            original = json.dumps(q)
                            premise_chains.revision_chain(rec, q)
                            self.assertEqual(original, json.dumps(q))
                    if op == "delete":
                        self.assertEqual(qs[0]["variants"], belief_set(qs[0], 0))
                        self.assertNotIn("false", str(qs[0]["variants"]))
                        self.assertEqual([q["new_answer"] for q in qs], ["no", None, None, None])
                    counts[op] += len(qs)
        self.assertEqual(counts, {"replace": 80, "delete": 80})

    def test_checker_without_proof_detects_wrong_rule_and_missing_steps(self):
        rec = read("biology-replace-0007")
        qs = rec["queries"]["derived"]
        qs[0]["chain"][2] = "A landmark takes the time zone of its city. (rule)"
        qs[1]["chain"].pop(0)
        qs[2]["chain"] = []
        qs[3]["variants"][0]["prompt"] = "How many legs?"
        result = {"queries": [{"q": i, "verdict": "not_checked"} for i in range(4)]}
        with patch.object(justify.D, "load_record", return_value=rec):
            justify.chain_gaps(rec["id"], result)
        for row in result["queries"]:
            self.assertTrue(row["chain_gap"]["steps"])

    def test_no_replacement_on_contraction(self):
        rec = read("geography-delete-0007")
        q = rec["queries"]["derived"][1]
        q["chain"][-1] = "So St. Louis is in the Central Time Zone."
        self.assertTrue(premise_chains.gaps(rec, q))
