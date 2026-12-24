import unittest
from pathlib import Path
from unittest.mock import patch

import headline_preedit as audit


class PreEdit(unittest.TestCase):
    def test_targets(self):
        q = {"new_answer": "Grey wolf", "new_accept": ["Gray wolf"]}
        self.assertTrue(audit.matches("GRAY wolf.", q))
        self.assertFalse(audit.matches("Not a gray wolf", q))
        self.assertIsNone(audit.matches("Gray wolf", dict(q, original_answer="Grey wolf")))
        self.assertIsNone(audit.matches("No", {}))

    def test_pairing_checks_and_unscored_expansion(self):
        rows, expansion, items, checks = [], [], {}, {}

        def question(rid, key, score, polarity="new"):
            q = dict(prompt=key, original_answer="no", new_answer="yes", polarity=polarity)
            items[rid, key] = q, "yes_no"
            row = dict(q, record_id=rid, box="abox", query_type=key.split("[")[0],
                       query_key=key, score=score, response="Yes", edit_operation="replace")
            if rid == "fiction":
                expansion.append(dict(row, edit_operation="insert", level="plain", target="yes"))
            else:
                rows.append(row)

        question("fiction", "direct", None)
        question("real", "direct", 1)
        question("real", "contextual", 0, "old")
        rows.append(dict(record_id="real", query_type="check_fact", fact="f",
                         score=1, edit_operation="replace", box="abox"))
        for i, fact in enumerate(("f", "missing")):
            key = f"derived[{i}]"
            question("real", key, 0)
            items["real", key][0]["derivation"] = "chain"
            checks["real", key] = ([fact], None)
            for level in ("bridge", "rule", "both"):
                rows.append(dict(record_id="real", query_type="in_context", box="abox", base_key=key,
                                 score=None if i and level == "rule" else 1, level=level, edit_operation="replace"))
        with patch.object(audit, "read", side_effect=[rows, expansion]):
            d = audit.measure(Path("."), items, checks, {("Revision", "real", "f")})
        self.assertEqual(d["core"], [1, 4])
        self.assertEqual(d["Expansion target all"], [1, 1])
        self.assertNotIn("context plain", d)
        self.assertEqual(d["pass"], [0, 1])
        self.assertEqual(d["untested"], [0, 1])
        self.assertEqual(d["combined gained"], [1, 1])
        self.assertEqual(d["ABox hints gained"], [2, 2])
