"""Run with python -m unittest scripts.reproduction.test_reproduction."""
import contextlib
import io
import os
import unittest
from pathlib import Path

for var in ("MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"

import pandas as pd
from . import analysis as a
from . import experiments, tables, tuning, tuning_audit

DATA = Path(__file__).resolve().parent / "data"


class ReproductionTests(unittest.TestCase):
    def test_eligibility(self):
        probes = []
        for i, (pre, post, direct, op) in enumerate([
            ("ORIGINAL", "NEW", "NEW", "revision"),
            ("OTHER", "NEW", "NEW", "revision"),
            ("NEW", "NEW", "NEW", "revision"),
            ("OTHER", "NEW", "NEW", "expansion"),
            ("OTHER", "NEW", "OTHER", "expansion"),
            ("UNCLEAR", "NEW", "NEW", "expansion"),
            ("ORIGINAL", "UNCLEAR", "NEW", "revision"),
            ("ORIGINAL", "EMPTY", "NEW", "revision"),
        ]):
            for k, label in dict(pR=pre, R=post, D=direct, P="NEW", N="SAME", F="DIFFERENT").items():
                probes.append(["ft", "m", f"{i}-{op}", "rule", "open", k, label])
        x = a.score(pd.DataFrame(probes, columns=a.INDEX + ["kind", "label"]))
        self.assertEqual(x.A.fillna(-1).tolist(), [1, 1, -1, 1, 1, -1, -1, 0])
        self.assertEqual(x.C.fillna(-1).tolist(), [1, -1, -1, 1, -1, -1, -1, 0])

    def test_pairing(self):
        # One complete setting with two assertion arms and a second missing its axiom.
        rows = [["revision", "concept", "FT", "ft", model, "oo", "r", side, value]
                for model, side, value in [("a", "assertion", 0), ("a", "assertion", 1),
                                           ("a", "axiom", 1), ("b", "assertion", 1)]]
        x = pd.DataFrame(rows, columns="op family group method model mode rid side A".split())
        self.assertEqual(a.paired(x)["group"].iloc[0, 0], -50)

    def test_plans(self):
        for suite, n in [("current", 36), ("earlier", 30), ("both", 66), ("tuning", 274)]:
            cmds = list(experiments._commands(suite, None, None, None))
            self.assertEqual(len(cmds), n)
            self.assertTrue(all("--dry-run" in cmd and "--trial" in cmd for cmd, _, _ in cmds))
            self.assertEqual(len({tuple(cmd) for cmd, _, _ in cmds}), n)

    def test_tuning(self):
        self.assertEqual(tuning_audit.verify(DATA), 57540)
        self.assertEqual(tuning.select(DATA)[2], 216)

    def test_manuscript(self):
        with contextlib.redirect_stdout(io.StringIO()):
            results = tables.build(DATA, *a.compute(DATA))
            self.assertEqual(set(results), set(range(4, 20)))
            self.assertEqual(tables.compare(results), [
                (13, "NLL factor", name, "1.875", "1.88") for name in ("Qwen", "SmolLM")
            ])
