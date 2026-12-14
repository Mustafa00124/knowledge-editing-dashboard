"""Shared helpers for cross-lingual modality variants."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load_all():
    recs = {}
    for f in sorted(ROOT.glob('records/*/*/*.json')):
        r = json.loads(f.read_text())
        recs[r['id']] = (f, r)
    return recs


def xl(r, lang):
    return next(x for x in r['queries']['cross_lingual'] if x['language'] == lang)


def span_swap(a, b):
    """(part of a, part of b) where two prompts differ, if they differ in one span."""
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]:
        j += 1
    sa, sb = a[i:len(a) - j], b[i:len(b) - j]
    return (sa, sb) if sa and sb else None


def shuffled(key, opts):
    import hashlib
    return sorted(opts, key=lambda o: hashlib.md5(f'{key}|{o}'.encode()).hexdigest())
