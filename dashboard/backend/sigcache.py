"""Results cached until what they were computed from changes.

A cached value is stored with a signature: the modification times and sizes
of the files it was read from, plus the code that computed it. A request
recomputes the signature (a few stat calls, milliseconds) and reuses the value
while it matches, so a new run, an edited record or a changed report shows up
on the next request, and an unchanged one never waits again.

Values are kept in memory and pickled under .cache/ (git-ignored), so a
backend restart, including every uvicorn --reload, reads them back instead of
recomputing. One lock per key: two requests for the same cold value compute it
once.
"""
import hashlib
import os
import pickle
import threading
from pathlib import Path

import config

CACHE_DIR = Path(__file__).resolve().parent / ".cache"
BACKEND = Path(__file__).resolve().parent

_mem = {}
_locks = {}
_guard = threading.Lock()


def file_sig(*paths):
    """(path, mtime, size) of each file; None for one that is missing."""
    out = []
    for p in paths:
        try:
            st = os.stat(p)
            out.append((str(p), st.st_mtime_ns, st.st_size))
        except OSError:
            out.append((str(p), None))
    return tuple(out)


def glob_sig(root, *patterns):
    """How many files match, their newest mtime and total size: changes when
    a matching file is added, removed or rewritten."""
    root = Path(root)
    n, newest, size = 0, 0, 0
    for pattern in patterns:
        for p in root.glob(pattern):
            try:
                st = p.stat()
            except OSError:
                continue
            n, newest, size = n + 1, max(newest, st.st_mtime_ns), size + st.st_size
    return (str(root), patterns, n, newest, size)


def code_sig(*names):
    """Backend modules by name (results_headlines) or other files by path."""
    return file_sig(*[BACKEND / f"{n}.py" if "/" not in str(n) else Path(n) for n in names])


def records_sig():
    """Every Sid's Dataset record (main and dev splits)."""
    root = config.DATASETS_DIR / "SidsDataset"
    return glob_sig(root, "records/*/*/*.json", "dev/*/*/*.json")


def _lock(full):
    with _guard:
        return _locks.setdefault(full, threading.Lock())


def _path(name, key):
    digest = hashlib.sha1(repr(key).encode()).hexdigest()[:16]
    return CACHE_DIR / f"{name}-{digest}.pkl"


def cached(name, key, sig_fn, compute):
    """compute() once per signature; sig_fn() returns something comparable."""
    full = (name, key)
    sig = sig_fn()
    hit = _mem.get(full)
    if hit and hit[0] == sig:
        return hit[1]
    with _lock(full):
        hit = _mem.get(full)
        if hit and hit[0] == sig:
            return hit[1]
        path = _path(name, key)
        try:
            with open(path, "rb") as f:
                disk_sig, value = pickle.load(f)
            if disk_sig == sig:
                _mem[full] = (sig, value)
                return value
        except Exception:  # missing, half-written or from older code: recompute
            pass
        value = compute()
        _mem[full] = (sig, value)
        try:
            CACHE_DIR.mkdir(exist_ok=True)
            tmp = path.with_suffix(f".{os.getpid()}.tmp")
            with open(tmp, "wb") as f:
                pickle.dump((sig, value), f, protocol=pickle.HIGHEST_PROTOCOL)
            os.replace(tmp, path)
        except OSError:
            pass
        return value
