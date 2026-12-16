"""The dev/test split holds: no leakage, reproducible, matches the data.

Re-derives every record's subject with the runner's own loaders and checks
the split files in splits/ against the leakage rules in
scripts/make_splits.py. Needs the experiment environment and the datasets;
subsets whose data is not downloaded are skipped.
"""
import os
import sys
import unittest
from pathlib import Path

EXP_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = Path(EXP_DIR).parents[1]
sys.path.insert(0, str(ROOT / "external" / "EasyEdit"))
sys.path.insert(0, EXP_DIR)
sys.path.insert(0, str(ROOT / "scripts"))

import splits  # noqa: E402


def split_files():
    """make_splits.py's index-based files; Sid's Dataset's split by id has its own tests."""
    return sorted(p for p in (ROOT / "splits").rglob("*.json") if Path(splits.SIDS_SPLIT) != p)


class SplitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from eval_utils import load_requests
        from make_splits import group_key

        cls.loaded = {}
        for path in split_files():
            info = splits.load(str(ROOT / splits_data(path)), verify=False)
            data = ROOT / info["data"]
            if data.exists():
                cls.loaded[info["data"]] = (info, [group_key(r) for r in load_requests(str(data), None)])
        cls.held_keys = set()
        for info, keys in cls.loaded.values():
            cls.held_keys |= {keys[i] for i in info["dev"] + info["demo"]}

    def test_split_files_exist_for_every_runnable_subset(self):
        self.assertGreater(len(split_files()), 30)

    def test_data_matches_the_split(self):
        for name, (info, keys) in self.loaded.items():
            with self.subTest(name):
                self.assertEqual(len(keys), info["requests"])
                splits.load(str(ROOT / name))  # raises if the file changed

    def test_parts_are_disjoint_and_sized(self):
        for name, (info, _) in self.loaded.items():
            with self.subTest(name):
                dev, demo, excluded = set(info["dev"]), set(info["demo"]), set(info["excluded"])
                self.assertFalse(dev & demo or dev & excluded or demo & excluded)
                self.assertLessEqual(len(dev), 100)
                test = splits.indices(info, "test")
                self.assertEqual(len(test), info["test_count"])
                self.assertFalse(set(test) & (dev | demo | excluded))
                self.assertGreaterEqual(len(test), info["requests"] // 2)

    def test_no_test_record_shares_a_subject_with_any_dev_or_demo_record(self):
        for name, (info, keys) in self.loaded.items():
            with self.subTest(name):
                leaked = [i for i in splits.indices(info, "test") if keys[i] in self.held_keys]
                self.assertEqual(leaked, [], f"{len(leaked)} test records share a held-out subject")

    def test_a_subject_never_straddles_dev_and_test_within_a_subset(self):
        for name, (info, keys) in self.loaded.items():
            with self.subTest(name):
                dev_keys = {keys[i] for i in info["dev"]}
                test_keys = {keys[i] for i in splits.indices(info, "test")}
                self.assertFalse(dev_keys & test_keys)


def splits_data(split_file):
    # Split files mirror datasets/: splits/<rel> describes datasets/<rel>.
    return Path("datasets") / split_file.relative_to(ROOT / "splits")


if __name__ == "__main__":
    unittest.main()


class SidsSplitTests(unittest.TestCase):
    """Sid's Dataset: dev = every record in dev/, test = every record in records/
    (scripts/make_sids_split.py). Every run uses its whole split; there is no subset."""
    DEV = os.path.join(splits.DATASETS_DIR, "SidsDataset", "dev")
    DATA = os.path.join(splits.DATASETS_DIR, "SidsDataset", "records")

    def setUp(self):
        import sids_requests
        self.dev_requests = sids_requests.load_sids_requests(self.DEV)
        self.requests = sids_requests.load_sids_requests(self.DATA)
        self.info = splits.load(self.DATA)

    def test_dev_is_every_revision_and_expansion_record_in_dev_folder(self):
        dev = splits.select(self.dev_requests, self.DEV, "dev")
        wanted = {r["sids"]["id"] for r in self.dev_requests if r["sids"]["edit_operation"] in ("replace", "insert")}
        self.assertEqual({r["sids"]["id"] for r in dev}, wanted)
        self.assertEqual(set(self.info["dev"]), wanted)
        self.assertEqual({r["sids"]["edit_operation"] for r in dev}, {"replace", "insert"})  # no contraction

    def test_dev_never_reaches_test(self):
        dev = set(self.info["dev"])
        test = {r["sids"]["id"] for r in splits.select(self.requests, self.DATA, "test")}
        self.assertFalse(dev & test)
        self.assertEqual(len(test), self.info["test_count"])
        self.assertEqual(splits.sizes(self.DATA), {"dev": len(dev), "test": len(test)})

    def test_dev_step1_is_20_named_revision_records(self):
        step1 = splits.select(self.dev_requests, self.DEV, "dev_step1")
        meta = [r["sids"] for r in step1]
        self.assertEqual(len(meta), 20)
        self.assertEqual({m["edit_operation"] for m in meta}, {"replace"})
        self.assertEqual({m["box"] for m in meta}, {"abox"})
        self.assertEqual({m["id"].rsplit("-", 1)[1] for m in meta}, {"d101", "d103"})
        self.assertEqual(len({m["topic"] for m in meta}), 10)
        import glob, json
        assertion = {}
        for path in glob.glob(os.path.join(self.DEV, "*", "replace", "*.json")):
            rec = json.load(open(path))
            assertion[rec["id"]] = rec.get("assertion")
        self.assertEqual({assertion[m["id"]] for m in meta if m["id"].endswith("d101")}, {"concept"})
        self.assertEqual({assertion[m["id"]] for m in meta if m["id"].endswith("d103")}, {"role"})

    def test_dev_abox_revision_is_every_abox_revision_record(self):
        sel = splits.select(self.dev_requests, self.DEV, "dev_abox_revision")
        meta = [r["sids"] for r in sel]
        wanted = {r["sids"]["id"] for r in self.dev_requests
                  if r["sids"]["edit_operation"] == "replace" and r["sids"]["box"] == "abox"}
        self.assertEqual({m["id"] for m in meta}, wanted)
        self.assertEqual(len(meta), 40)
        self.assertEqual(len({m["topic"] for m in meta}), 10)
        self.assertEqual(set(self.info["dev_abox_revision"]), wanted)

    def test_no_screen_subset(self):
        self.assertNotIn("screen", self.info)
        self.assertNotIn("screen", splits.CHOICES)

    def test_rebuild_reproduces_the_file(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "make_sids_split", os.path.join(splits.PROJECT_ROOT, "scripts", "make_sids_split.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        self.assertEqual(mod.build(), self.info)
