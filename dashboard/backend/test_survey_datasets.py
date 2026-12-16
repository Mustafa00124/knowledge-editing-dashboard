"""Survey benchmarks on the Datasets page (survey_datasets.py): every
inventory entry lands in exactly one bucket under one key, the record audit
joins on those keys, and only files the inventory names can be read."""
import csv
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import survey_datasets as sd


def _inventory():
    return json.loads(sd.INVENTORY.read_text())


class SurveyDatasetsTests(unittest.TestCase):
    def test_every_inventory_entry_has_one_key(self):
        keys = []
        for entry in _inventory():
            row = sd._match(entry["benchmark"])
            assert row is not None, entry["benchmark"]
            keys.append(row[1])
        assert len(keys) == len(set(keys)), sorted(k for k in keys if keys.count(k) > 1)


    def test_prefixes_do_not_shadow_each_other(self):
        assert sd._match("CKnowEdit")[1] == "cknowedit"
        assert sd._match("KnowEdit")[1] == "knowedit"
        assert sd._match("RippleEdits-Popular knowledge-aware variants")[1] == "ripple_popular_chainedit"
        assert sd._match("RippleEdits")[1] == "rippleedits"
        assert sd._match("CounterFact-dagger (temporally augmented CounterFact)")[1] == "counterfact_dagger"


    def test_buckets_and_curated_keys_are_valid(self):
        bucket_ids = {b["id"] for b in sd.BUCKETS}
        for _, key, _, bucket, _ in sd.SURVEY:
            assert bucket in bucket_ids, key
        for _, _, bucket in sd.CURATED_ONLY:
            assert bucket in bucket_ids
        survey_curated = {row[4] for row in sd.SURVEY if row[4]}
        assert not survey_curated & {c for c, _, _ in sd.CURATED_ONLY}


    def test_every_audited_benchmark_joins(self):
        with sd.AUDIT_SUMMARY.open(newline="") as f:
            slugs = {row["slug"] for row in csv.DictReader(f)}
        keys = {row[1] for row in sd.SURVEY}
        assert slugs <= keys, slugs - keys
        catalog = sd.catalog()
        audited = {b["key"] for b in catalog["benchmarks"] if b["audit"]}
        assert audited == slugs


    def test_catalog_lists_every_benchmark_once(self):
        catalog = sd.catalog()
        keys = [b["key"] for b in catalog["benchmarks"]]
        assert len(keys) == len(set(keys))
        assert len(keys) == len(_inventory()) + len(sd.CURATED_ONLY)


    def test_preview_refuses_files_outside_the_inventory(self):
        with self.assertRaises(ValueError):
            sd.preview("mquake", "../../../dashboard/backend/.auth_token")
        with self.assertRaises(ValueError):
            sd.preview("mquake", "MQuAKE/README.md")
        with self.assertRaises(KeyError):
            sd.preview("no_such_benchmark", "x.json")


    def test_every_benchmark_with_data_has_a_manifest(self):
        for entry in _inventory():
            if not entry.get("files"):
                continue
            folder = entry.get("dataset")
            self.assertTrue(folder, entry["benchmark"])
            self.assertTrue((sd.DOWNLOAD_ROOT / folder / "SOURCE.json").is_file(), folder)
            for f in entry["files"]:
                self.assertTrue(f["path"].startswith(f"datasets/{folder}/"), f["path"])


    def test_csv_and_text_paging(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        tmp_path = Path(tmp.name)
        root = tmp_path / "datasets"
        (root / "X").mkdir(parents=True)
        (root / "X" / "a.csv").write_text("q,a\n" + "".join(f"q{i},a{i}\n" for i in range(7)))
        (root / "X" / "b.txt").write_text('{"k": 1}\nplain line\n\n{"k": 3}\n')
        (root / "X" / "c.pkl").write_bytes(b"not opened")
        inventory = tmp_path / "inventory.json"
        inventory.write_text(json.dumps([{"benchmark": "MQuAKE", "status": "ok", "files": [
            {"path": "datasets/X/a.csv"}, {"path": "datasets/X/b.txt"}, {"path": "datasets/X/c.pkl"}]}]))
        for target, name, value in [(sd.config, "PROJECT_ROOT", tmp_path), (sd, "DOWNLOAD_ROOT", root),
                                    (sd, "INVENTORY", inventory)]:
            patcher = mock.patch.object(target, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        page = sd.preview("mquake", "X/a.csv", offset=5, limit=5)
        assert page["total"] == 7 and page["records"] == [{"q": "q5", "a": "a5"}, {"q": "q6", "a": "a6"}]
        page = sd.preview("mquake", "X/b.txt", offset=0, limit=5)
        assert page["total"] == 3
        assert page["records"] == [{"k": 1}, {"line": "plain line"}, {"k": 3}]
        # Pickles are listed but never opened: unpickling third-party data runs code.
        pickle = next(f for f in sd.list_files("mquake") if f["path"] == "X/c.pkl")
        self.assertFalse(pickle["readable"])
        with self.assertRaises(ValueError):
            sd.preview("mquake", "X/c.pkl")

    def test_release_shapes_page_one_record_per_item(self):
        columns = {"entity": {"0": "a", "1": "b"}, "label": {"0": 1, "1": 2}}
        self.assertEqual(sd._reshape(columns), [{"entity": "a", "label": 1}, {"entity": "b", "label": 2}])
        grouped = {"t1": [{"q": 1}, {"q": 2}], "t2": ["x"]}
        self.assertEqual(sd._reshape(grouped), [{"_key": "t1", "q": 1}, {"_key": "t1", "q": 2}, {"_key": "t2", "value": "x"}])
        samples = {"id1": {"prompt": "p"}, "id2": {"prompt": "q"}}
        self.assertIs(sd._reshape(samples), samples)
        articles = {f"law {i}": [{"q": i}] * 2 for i in range(25)}
        self.assertEqual(len(sd._reshape(articles)), 50)
        parallel = {"edits": [1, 2], "tests": [3, 4]}
        self.assertIs(sd._reshape(parallel), parallel)


if __name__ == "__main__":
    unittest.main()
