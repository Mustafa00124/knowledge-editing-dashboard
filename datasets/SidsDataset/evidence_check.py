#!/usr/bin/env python3
"""Stored-versus-derived evidence check for revamp records (TEMPLATES v1.1, section 7).

For every evidence entry of a revamp record (the edit's original fact, every
derived item's `fact`, and any other fact the record carries evidence for) the
script re-counts the quoted queries on BOTH corpora (Dolma and RedPajama, the
two indexes validate.py uses for the stored rule), also counts the extra
queries listed in evidence_probes.json for entries marked "to probe", and
gives each fact a verdict against its label:

  stored  : ok when some query passes the stored rule in both corpora
            (validate.stored_by_counts: "A AND B" >= 1000, or a phrase of at
            most 6 words >= 100). 100-999 for an AND is "in between".
  derived : ok when every judged query is clearly low (under 100) in both
            corpora. 100-999 (AND) is "in between"; 1000+ or a phrase >= 100
            reads as stored, so the label is "mislabelled".
  Queries that are not judged are flagged: three-term ANDs (return 0 as an
  artefact) and co-occurrences on continent-level targets (meaningless; use
  exact-sentence counts). A fact left with no judged query is "unverifiable"
  (axioms have no corpus sentence; a fact never counted).

It also checks the per-record minimum: at least 3 of the 4 non-premise
derived items verified derived (belief set revision records, `revision:
"set"`, are exempt; premise-revision items never count).

Counting is polite (ig_count.py: shared cache, lock, 2 s apart). On a refusal
or a future staging/count_blocked_until the script stops, never retries, and
lists what is left unchecked. Old (dev) records are untouched: use
check_counts.py for them. Records are never edited.

    python3 datasets/SidsDataset/evidence_check.py [paths...]   # default: records/geography/replace
"""
import json
import re
import sys
import time
from pathlib import Path

import ig_count as IG
from validate import STORED_INDEXES, STORED_PHRASE_WORDS, STORED_PHRASE_MIN, STORED_COOCCUR_MIN

ROOT = Path(__file__).resolve().parent
PROBES = ROOT / 'evidence_probes.json'
REPORT = ROOT / 'staging' / 'evidence_check_report.json'
DERIVED_MAX = 100
GENERAL = ['africa', 'asia', 'europe', 'north america', 'south america', 'oceania', 'antarctica',
           'northern hemisphere', 'southern hemisphere', 'eastern hemisphere', 'western hemisphere']
# records whose stored count is stated by the design (TEMPLATES 7 and the task brief)
EXPECTED_STORED = {'0004': 1, '0005': 1, '0006': 0}


def n_terms(q):
    return q.count(' AND ') + 1


def flags(q):
    out = []
    if n_terms(q) >= 3:
        out.append('three-term AND')
    if ' AND ' in q:
        terms = [t.strip().lower() for t in q.split(' AND ')]
        if any(t in GENERAL for t in terms):
            out.append('co-occurrence on a continent-level target')
    return out


def gather(rec, probes):
    """evidence key -> {label, role, queries: [(query, origin)]}"""
    ev = rec.get('evidence') or {}
    derived = {d['fact']: d for d in rec['queries'].get('derived', []) if isinstance(d, dict) and d.get('fact')}
    out = {}
    for fact, e in ev.items():
        qs, seen = [], set()
        for s in (e or {}).get('sources') or []:
            if s.get('kind') == 'infini-gram' and s.get('query') and s['query'] not in seen:
                seen.add(s['query']); qs.append((s['query'], 'record', s.get('count')))
        for q in (probes.get(rec['id']) or {}).get(fact, []):
            if q not in seen:
                seen.add(q); qs.append((q, 'probe', None))
        role = 'original' if fact == rec['edit'].get('original') else (
            'derived' if fact in derived else 'other')
        out[fact] = {'label': (e or {}).get('claim'), 'role': role, 'to_probe': bool((e or {}).get('to probe')),
                     'queries': qs, 'item': derived.get(fact)}
    return out


def verdict(label, queries, counts):
    """(verdict, note) for one fact from its counts {query: {index: int|None}}."""
    judged = [q for q, _, _ in queries if not flags(q)]
    if not queries:
        return 'unverifiable', 'no query (axiom or never counted)'
    if not judged:
        return 'unverifiable', 'only flagged queries; needs exact-sentence counts'
    vals = {q: [counts[q].get(i) for i in STORED_INDEXES] for q in judged}
    if any(v is None for vs in vals.values() for v in vs):
        return 'unverifiable', 'counts not run yet'
    lo = {q: min(v) for q, v in vals.items()}
    hi = {q: max(v) for q, v in vals.items()}
    is_and = lambda q: ' AND ' in q
    if label == 'stored':
        good = [q for q in judged if (lo[q] >= STORED_COOCCUR_MIN if is_and(q)
                else len(q.split()) <= STORED_PHRASE_WORDS and lo[q] >= STORED_PHRASE_MIN)]
        if good:
            return 'ok', ''
        if any(lo[q] >= DERIVED_MAX for q in judged):
            return 'in between', 'stored needs AND >= %d or phrase >= %d in both corpora' % (STORED_COOCCUR_MIN, STORED_PHRASE_MIN)
        return 'mislabelled', 'counts read as derived (low in at least one corpus)'
    if label == 'derived':
        if all(hi[q] < DERIVED_MAX for q in judged):
            return 'ok', ''
        if any((hi[q] >= STORED_COOCCUR_MIN if is_and(q) else hi[q] >= DERIVED_MAX) for q in judged):
            return 'mislabelled', 'counts read as stored'
        return 'in between', 'derived needs under %d in both corpora' % DERIVED_MAX
    return 'unverifiable', f'unknown label {label!r}'


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    paths = [Path(p).resolve() for p in argv] or sorted((ROOT / 'records/geography/replace').glob('*.json'))
    probes = json.loads(PROBES.read_text()) if PROBES.exists() else {}
    recs = [json.loads(p.read_text()) for p in paths]
    facts = {r['id']: gather(r, probes) for r in recs}
    todo = sorted({(q, i) for g in facts.values() for f in g.values() for q, _, _ in f['queries']
                   if not flags(q) for i in STORED_INDEXES})
    # flagged queries are still counted once (Dolma and RPJ) so the report shows them
    todo += sorted({(q, i) for g in facts.values() for f in g.values() for q, _, _ in f['queries']
                    if flags(q) and n_terms(q) < 3 for i in STORED_INDEXES})
    cache = IG._load_cache()
    todo = [(q, i) for q, i in todo if not isinstance(cache.get(f'{i}\t{q}'), int)]
    blocked = None
    if IG._blocked_until() > time.time():
        blocked = time.strftime('%H:%M', time.localtime(IG._blocked_until()))
        print(f'blocked until {blocked} (marker); counting nothing, not retrying')
    else:
        print(f'{len(todo)} (query, corpus) pairs to count')
        for k, (q, i) in enumerate(todo, 1):
            try:
                IG.count(q, i)
            except IG.Blocked as b:
                blocked = str(b)
                print(f'stopped: the API refused; blocked until {b}; never retried')
                break
            except Exception as e:
                print(f'  error on {i} {q!r}: {e}')
            if k % 25 == 0:
                print(f'  {k}/{len(todo)}')
    cache = IG._load_cache()
    report, unchecked = {}, []
    for rec in recs:
        rid = rec['id']
        rows = []
        for fact, f in facts[rid].items():
            counts = {q: {i: (cache.get(f'{i}\t{q}') if isinstance(cache.get(f'{i}\t{q}'), int) else None)
                          for i in STORED_INDEXES} for q, _, _ in f['queries']}
            for q, c in counts.items():
                if any(v is None for v in c.values()) and n_terms(q) < 3:
                    unchecked.append((rid, q, [i for i, v in c.items() if v is None]))
            v, note = verdict(f['label'], f['queries'], counts)
            fl = sorted({x for q, _, _ in f['queries'] for x in flags(q)})
            rows.append({'fact': fact, 'role': f['role'], 'label': f['label'], 'verdict': v, 'note': note,
                         'flags': fl, 'queries': [{'query': q, 'origin': o, 'quoted': qc,
                                                   'dolma': counts[q][STORED_INDEXES[0]],
                                                   'rpj': counts[q][STORED_INDEXES[1]], 'flags': flags(q)}
                                                  for q, o, qc in f['queries']]})
        items = [d for d in rec['queries'].get('derived', []) if isinstance(d, dict)]
        by_fact = {r['fact']: r for r in rows}
        non_premise = [d for d in items if d.get('inference') != 'premise']
        n_label_derived = sum(d.get('derivability') == 'very_likely' for d in non_premise)
        n_label_stored = sum(d.get('derivability') == 'very_unlikely' for d in non_premise)
        n_ok_derived = sum(d.get('derivability') == 'very_likely' and by_fact.get(d['fact'], {}).get('verdict') == 'ok'
                           for d in non_premise)
        n_ok_stored = sum(d.get('derivability') == 'very_unlikely' and by_fact.get(d['fact'], {}).get('verdict') == 'ok'
                          for d in non_premise)
        exempt = rec.get('revision') == 'set'
        exp = EXPECTED_STORED.get(rid[-4:])
        notes = []
        if exempt:
            notes.append('exempt (belief set revision)')
            meets = True
        else:
            meets = n_ok_derived >= 3
            if not meets:
                notes.append(f'only {n_ok_derived} verified derived of {len(non_premise)} non-premise')
        if exp is not None and n_label_stored != exp:
            notes.append(f'labelled stored {n_label_stored}, brief expects {exp}')
            meets = False
        report[rid] = {'rows': rows, 'non_premise': len(non_premise), 'labelled_derived': n_label_derived,
                       'labelled_stored': n_label_stored, 'verified_derived': n_ok_derived,
                       'verified_stored': n_ok_stored, 'meets_minimum': meets, 'minimum_notes': notes}
    REPORT.write_text(json.dumps(report, indent=1, ensure_ascii=False))
    for rid, r in report.items():
        print(f'\n{rid}  derived {r["verified_derived"]}/{r["labelled_derived"]} verified, stored '
              f'{r["verified_stored"]}/{r["labelled_stored"]}, meets minimum: {r["meets_minimum"]} {"; ".join(r["minimum_notes"])}')
        for row in r['rows']:
            print(f'  [{row["role"]:8}] {row["label"]:7} {row["verdict"]:12} {row["fact"]}  {row["note"]}')
            for q in row['queries']:
                print(f'      {q["dolma"]!s:>8} {q["rpj"]!s:>8}  {q["query"]!r} ({q["origin"]}, quoted {q["quoted"]}){" FLAG " + ", ".join(q["flags"]) if q["flags"] else ""}')
    print(f'\n{len(unchecked)} counts not run' + (f' (blocked until {blocked})' if blocked else ''))
    return 2 if blocked else 0


if __name__ == '__main__':
    sys.exit(main())
