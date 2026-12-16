"""Claude review dots (2026-12-13): which items of which records still need a
current Claude mark, and the record text a reviewer reads.

    python staging/claude_review/pending.py list TOPIC [TOPIC...]   # records with pending items, one per line
    python staging/claude_review/pending.py show RECORD             # the record (no notes, no evidence) and its pending items
    python criteria.py --mark-file FILE                             # apply a JSON list of marks

"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import criteria as C  # noqa: E402


def skipped(rid):
    return False


def pending(rec, data):
    m = data['marks'].get(rec['id'], {})
    items = [k for k, *_ in C.MANUAL_RULES] + C.query_keys(rec)
    out = []
    for it in items:
        cm = m.get(it, {}).get('claude')
        if cm is None or C.mark_is_stale(rec, it, cm):
            out.append(it)
    return out


def main(argv):
    recs = {r['id']: r for r in C.load_review_records()}
    data = C.load_reviews()
    if argv[0] == 'list':
        topics = set(argv[1:])
        for rid, rec in recs.items():
            if rid.split('-')[0] in topics and not skipped(rid):
                p = pending(rec, data)
                if p:
                    print(rid, len(p))
    elif argv[0] == 'show':
        rec = recs[argv[1]]
        view = {k: v for k, v in rec.items() if k not in ('notes', 'evidence')}
        print(json.dumps(view, ensure_ascii=False, indent=1))
        print('PENDING ITEMS:', ' '.join(pending(rec, data)))


if __name__ == '__main__':
    main(sys.argv[1:])
