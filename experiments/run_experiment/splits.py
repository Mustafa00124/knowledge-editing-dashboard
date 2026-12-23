"""The fixed dev/test split (splits/, built by scripts/make_splits.py).

Hyperparameter sweeps run on --split dev, main experiments on --split test.
A split file lists record indices into the runner's own loaded request list
(eval_utils.load_requests with no size limit): dev, demo (IKE's pool where
the dataset has no train file) and excluded (subjects that are dev or demo
elsewhere). Test is everything else. Sid's Dataset (a folder of records) has a split by
record id instead (splits/SidsDataset/records.json, built by
scripts/make_sids_split.py), so editing a record doesn't invalidate it; since
version 2 its dev records are a separate folder (datasets/SidsDataset/dev)
and test is every record in datasets/SidsDataset/records. Kept free of torch so the dashboard
backend can read split sizes too.
"""
import hashlib
import json
import os

EXP_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(os.path.dirname(EXP_DIR))
SPLITS_DIR = os.path.join(PROJECT_ROOT, "splits")
DATASETS_DIR = os.path.join(PROJECT_ROOT, "datasets")
REVISION_BOX = {"test_abox_revision": "abox", "test_abox_base": "abox",
                "test_tbox_revision": "tbox", "test_rbox_revision": "rbox"}
CHOICES = ("test", "dev", "dev_step1", "dev_abox_revision", *REVISION_BOX, "all")
NAMED_DEV = ("dev_step1", "dev_abox_revision")  # named subsets of dev, listed by id


SIDS_SPLIT = os.path.join(SPLITS_DIR, "SidsDataset", "records.json")


def is_sids(data_path):
    rel = os.path.relpath(os.path.abspath(data_path), DATASETS_DIR)
    return rel == "SidsDataset" or rel.startswith("SidsDataset" + os.sep)


def split_path(data_path):
    rel = os.path.relpath(os.path.abspath(data_path), DATASETS_DIR)
    if rel.startswith(".."):
        return None
    if is_sids(data_path):
        return SIDS_SPLIT
    return os.path.join(SPLITS_DIR, rel)


def load(data_path, verify=True):
    """The split file for a dataset file, or None if it has none. With
    `verify`, refuses a split built from different data: its indices would
    then point at the wrong records."""
    path = split_path(data_path)
    if not path or not os.path.exists(path):
        return None
    with open(path) as handle:
        info = json.load(handle)
    if verify and info.get("kind") != "ids":
        digest = hashlib.sha256()
        with open(data_path, "rb") as handle:
            for chunk in iter(lambda: handle.read(1 << 20), b""):
                digest.update(chunk)
        if digest.hexdigest() != info["sha256"]:
            raise ValueError(f"{data_path} has changed since its split was made; rerun scripts/make_splits.py")
    return info


def indices(info, split):
    total = info["requests"]
    if split == "all":
        return list(range(total))
    if split == "dev" or split in NAMED_DEV:
        return list(info["dev"])
    held_out = set(info["dev"]) | set(info["demo"]) | set(info["excluded"])
    return [i for i in range(total) if i not in held_out]


def select(requests, data_path, split):
    """requests: the full, unsliced list from load_requests(data_path, None)."""
    if split == "all":
        return requests
    info = load(data_path)
    if info is None:
        raise ValueError(f"no dev/test split for {data_path}; run scripts/make_splits.py, "
                         "or pass --split all to use every record (never for reported results)")
    if split in REVISION_BOX and info.get("kind") != "ids":
        raise ValueError(f"{split} requires Sid's Dataset")
    if info.get("kind") == "ids":
        return select_ids(requests, info, split)
    if info["requests"] != len(requests):
        raise ValueError(f"{data_path} loads {len(requests)} records but its split expects {info['requests']}")
    return [requests[i] for i in indices(info, split)]


def _record_id(request):
    return (request.get("sids") or {}).get("id")


def select_ids(requests, info, split):
    """A split by record id (Sid's Dataset): dev is the listed ids (every
    revision and expansion record in dev/), dev_step1 the 20 listed for tuning
    step 1, dev_abox_revision the 40 ABox revision records (Llama tuning),
    test is everything not in dev or excluded."""
    ids = [_record_id(r) for r in requests]
    if None in ids:
        raise ValueError("a split by record id needs records with ids (Sid's Dataset)")
    dev, held_out = set(info["dev"]), set(info["dev"]) | set(info.get("excluded", []))
    if split == "dev" or split in NAMED_DEV:
        # Since version 2 the dev records live in their own folder
        # (datasets/SidsDataset/dev): tune with that as the data path.
        unknown = sorted(dev - set(ids))
        if unknown and not (dev & set(ids)):
            raise ValueError("no dev records in this data: use --data_path datasets/SidsDataset/dev for --split dev")
        if unknown:
            raise ValueError(f"dev records missing from the data: {unknown[:5]}; rerun scripts/make_sids_split.py")
        wanted = dev if split == "dev" else set(info.get(split) or [])
        if not wanted:
            raise ValueError(f"this split file has no {split}; rerun scripts/make_sids_split.py")
        return [r for r, i in zip(requests, ids) if i in wanted]
    test = [r for r, i in zip(requests, ids) if i not in held_out]
    if split in REVISION_BOX:
        test = [r for r in test if r["sids"]["box"] == REVISION_BOX[split]
                and r["sids"]["edit_operation"] == "replace"]
        if split == "test_abox_base":
            test = [r for r in test if r["sids"]["revision"] == "base"]
        if not test:
            raise ValueError(f"No held-out {REVISION_BOX[split][0].upper()}Box revisions found")
    return test


def demo_pool(requests, data_path):
    """IKE's demonstration records when the dataset has no train file: the
    split's demo portion, which is neither dev nor test."""
    info = load(data_path)
    if info is None or not info.get("demo"):
        return None
    return [requests[i] for i in info["demo"]]


def sizes(data_path):
    """{"dev": n, "test": n} without loading the data, or None."""
    info = load(data_path, verify=False)
    if info is None:
        return None
    return {"dev": len(info["dev"]), "test": info["test_count"]}
