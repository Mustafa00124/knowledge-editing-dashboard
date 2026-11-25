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
  fictional: ok when every judged query (the made-up names) counts 0 to 5 in both
            corpora (expansion records).
  Queries that are not judged are flagged: three-term ANDs (return 0 as an
  artefact) and co-occurrences on continent-level targets (meaningless; use
  exact-sentence counts). A fact left with no judged query is "unverifiable"
  (axioms have no corpus sentence; a fact never counted).

Wikipedia verdict (TEMPLATES 7): Wikipedia is in every training corpus, so a
fact stated in the entity's article is likely stored and one it does not state
is likely derived. For each fact the script reads the record's `wikipedia`
sources: a source with a `quote` is checked against the article text (the
check_quotes.py fetcher and cache, same politeness: one request per pause,
stop on HTTP 403/429 and use cached pages only afterwards) and gives "stated";
a source with `"quote": null` (and a `note`) gives "not stated"; no source
gives "missing"; a quote the page does not contain gives "quote not found".
The verdict sits next to the count verdict, and a fact is flagged DISAGREE
when the Wikipedia reading (stated = stored, not stated = derived) differs
from its label, or from the label the counts support. Wikipedia adds to the
counts and never replaces them; the per-record minimum below still uses counts.

It also checks the per-record minimum: at least 3 of the 4 non-premise
derived items verified derived (premise-revision items never count). The
structural exemptions of TEMPLATES 3d are applied and named in the output as
"exempt (<name>)": belief set revision records, all-premise records,
many-valued records (no stored question) and contraction records that remove
a subproperty.

Counting is polite (ig_count.py: shared cache, lock, 2 s apart). On a refusal
or a future staging/count_blocked_until the script stops, never retries, and
lists what is left unchecked. Old (dev) records are untouched: use
check_counts.py for them. Records are never edited.

    python3 datasets/SidsDataset/evidence_check.py [paths or folders...]   # default: records/geography/replace; folders: replace, delete, insert records
"""
import json
import re
import sys
import time
from pathlib import Path

import ig_count as IG
import check_quotes as CQ
from validate import STORED_INDEXES, STORED_PHRASE_WORDS, STORED_PHRASE_MIN, STORED_COOCCUR_MIN

ROOT = Path(__file__).resolve().parent
PROBES = ROOT / 'evidence_probes.json'
REPORT = ROOT / 'staging' / 'evidence_check_report.json'
DERIVED_MAX = 100
FICTIONAL_MAX = 5
GENERAL = ['africa', 'asia', 'europe', 'north america', 'south america', 'oceania', 'antarctica',
           'northern hemisphere', 'southern hemisphere', 'eastern hemisphere', 'western hemisphere']
# records whose stored count is stated by the design (TEMPLATES 7 and the task brief)
EXPECTED_STORED = {'0004': 1, '0005': 1, '0006': 0}


def exemption(rec, non_premise):
    """Name of the structural exemption from the derived minimum that applies
    to a record (TEMPLATES 3d), or None: a belief set revision record, a record
    whose questions are all premise questions, a many-valued record (adding a
    value leaves no stored question), or a contraction that removes a
    subproperty (its only conclusions are the stored pairs it covered)."""
    q = rec.get('queries') or {}
    if rec.get('revision') == 'set':
        return 'belief set revision'
    if not non_premise:
        return 'all premise questions'
    if (q.get('functional') or {}).get('reason') == 'many_valued':
        return 'many-valued record'
    if rec.get('edit_operation') == 'delete' and all(d.get('derivation') == 'subproperty' for d in non_premise):
        return 'contraction removing a subproperty'
    # 2026-11-23: a contraction whose removed axiom is a subproperty or an
    # inverse asks the stored pairs it covered (read backwards for an inverse)
    ax = (rec.get('edit') or {}).get('axiom') or ''
    if rec.get('edit_operation') == 'delete' and rec.get('box') == 'rbox' and ('⊑' in ax and '∘' not in ax and '(' not in ax or '≡' in ax):
        return 'contraction removing a subproperty' if '⊑' in ax else 'contraction removing an inverse'
    return None


def n_terms(q):
    return q.count(' AND ') + 1


def flags(q, role=None):
    out = []
    if n_terms(q) >= 3:
        out.append('three-term AND')
    if ' AND ' in q and role != 'original':   # an original class-rule fact ("Southern Hemisphere ... solstice") is about the class itself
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


def verdict(label, queries, counts, role=None):
    """(verdict, note) for one fact from its counts {query: {index: int|None}}."""
    judged = [q for q, _, _ in queries if not flags(q, role)]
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
    if label == 'fictional':      # a made-up name: 0 to 5 in both corpora (inventory, Made-up names)
        if all(hi[q] <= FICTIONAL_MAX for q in judged):
            return 'ok', ''
        return 'mislabelled', 'a made-up name is counted more than %d times in a corpus' % FICTIONAL_MAX
    return 'unverifiable', f'unknown label {label!r}'


class Wiki:
    """Wikipedia verdicts through check_quotes' fetcher and cache."""
    def __init__(self, pause=1.0):
        self.pause, self.stopped, self.texts = pause, False, {}

    def text(self, url):
        if url in self.texts:
            return self.texts[url]
        cached = CQ.CACHE / (CQ.hashlib.sha256(url.encode()).hexdigest()[:20] + '.txt')
        t = None
        if cached.exists() or not self.stopped:
            try:
                t = CQ.page_text(url, self.pause)
            except CQ.Refused as r:
                self.stopped = True
                print(f'wikipedia: {url} refused ({r}); cached pages only from here; run again later')
        self.texts[url] = t
        return t

    def verdict(self, e):
        """(stated | not stated | missing | quote not found | not fetched, note)."""
        srcs = [s for s in (e or {}).get('sources') or [] if s.get('kind') == 'wikipedia']
        if not srcs:
            return 'missing', ''
        res = []
        for s in srcs:
            if s.get('quote'):
                t = self.text(s['url']) if s.get('url') else None
                res.append('not fetched' if t is None else 'stated' if CQ.matches(s['quote'], t) else 'quote not found')
            else:
                res.append('not stated')
        for v in ('quote not found', 'not fetched', 'stated', 'not stated'):
            if v in res:
                return v, ('mixed sources' if len(set(res)) > 1 else '')
        return 'missing', ''


def disagreement(label, count_verdict, wiki):
    """Notes where Wikipedia, the label and the counts do not line up."""
    if wiki not in ('stated', 'not stated') or label not in ('stored', 'derived'):
        return []
    wl = 'stored' if wiki == 'stated' else 'derived'
    out = []
    if wl != label:
        out.append(f'wikipedia {wiki} reads {wl}, label is {label}')
    elif count_verdict in ('mislabelled', 'in between'):
        out.append(f'wikipedia agrees with the label but counts are {count_verdict}')
    return out


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    paths = []
    for a in argv:      # a record file, or a folder of records (replace, delete, insert)
        a = Path(a).resolve()
        paths += sorted(a.glob('*.json')) if a.is_dir() else [a]
    paths = paths or sorted((ROOT / 'records/geography/replace').glob('*.json'))
    probes = json.loads(PROBES.read_text()) if PROBES.exists() else {}
    recs = [json.loads(p.read_text()) for p in paths]
    facts = {r['id']: gather(r, probes) for r in recs}
    evs = {r['id']: (r.get('evidence') or {}) for r in recs}
    todo = sorted({(q, i) for g in facts.values() for f in g.values() for q, _, _ in f['queries']
                   if not flags(q, f['role']) for i in STORED_INDEXES})
    # flagged queries are still counted once (Dolma and RPJ) so the report shows them
    todo += sorted({(q, i) for g in facts.values() for f in g.values() for q, _, _ in f['queries']
                    if flags(q, f['role']) and n_terms(q) < 3 for i in STORED_INDEXES})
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
    wiki = Wiki()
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
            v, note = verdict(f['label'], f['queries'], counts, f['role'])
            wv, wnote = wiki.verdict(evs[rid][fact])
            dis = disagreement(f['label'], v, wv)
            fl = sorted({x for q, _, _ in f['queries'] for x in flags(q, f['role'])})
            rows.append({'fact': fact, 'role': f['role'], 'label': f['label'], 'verdict': v, 'note': note,
                         'wikipedia': wv, 'wikipedia_note': wnote, 'disagree': dis, 'flags': fl, 'queries': [{'query': q, 'origin': o, 'quoted': qc,
                                                   'dolma': counts[q][STORED_INDEXES[0]],
                                                   'rpj': counts[q][STORED_INDEXES[1]], 'dclm': cache.get(f'v4_dclm-baseline_llama\t{q}') if isinstance(cache.get(f'v4_dclm-baseline_llama\t{q}'), int) else None,   # informational only
                                                   'flags': flags(q, f['role'])}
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
        # TEMPLATES sections 3 and 3d: structural exemptions (see exemption());
        # otherwise the non-premise questions need 3 derived (all of them when a
        # conflict turned some questions into premise questions).
        exempt = exemption(rec, non_premise)
        # an expansion (insert) record has no stored question: nothing about a made-up entity is written anywhere
        # Every topic after Geography (People, History, Finance, Biology, ...) gives the many-valued slot 0006 one stored question
        exp_table = dict(EXPECTED_STORED, **({'0006': 1} if rec.get('topic') != 'geography' else {}))
        exp = None if rec.get('edit_operation') == 'insert' else exp_table.get(rid[-4:])
        notes = []
        if exempt:
            notes.append(f'exempt ({exempt})')
            meets = True
        else:
            # TEMPLATES 3h: TBox and RBox records ask 2 or 3 questions on one
            # instance, at most one stored (none when there are only two)
            need = (len(non_premise) if len(non_premise) <= 2 else len(non_premise) - 1) \
                if rec.get('box') in ('tbox', 'rbox') else min(3, len(non_premise))
            meets = n_ok_derived >= need
            if not meets:
                notes.append(f'only {n_ok_derived} verified derived of {len(non_premise)} non-premise')
        if exp is not None and n_label_stored != exp:
            notes.append(f'labelled stored {n_label_stored}, brief expects {exp}')
            meets = False
        report[rid] = {'rows': rows, 'non_premise': len(non_premise), 'labelled_derived': n_label_derived,
                       'labelled_stored': n_label_stored, 'verified_derived': n_ok_derived,
                       'verified_stored': n_ok_stored, 'meets_minimum': meets, 'exemption': exempt, 'minimum_notes': notes}
    REPORT.write_text(json.dumps(report, indent=1, ensure_ascii=False))
    for rid, r in report.items():
        print(f'\n{rid}  derived {r["verified_derived"]}/{r["labelled_derived"]} verified, stored '
              f'{r["verified_stored"]}/{r["labelled_stored"]}, meets minimum: {r["meets_minimum"]} {"; ".join(r["minimum_notes"])}')
        for row in r['rows']:
            print(f'  [{row["role"]:8}] {row["label"]:7} counts {row["verdict"]:12} wiki {row["wikipedia"]:15} {row["fact"]}  {row["note"]}'
                  + ''.join(f'\n      DISAGREE: {d}' for d in row['disagree']))
            for q in row['queries']:
                print(f'      {q["dolma"]!s:>8} {q["rpj"]!s:>8} {q["dclm"] if q["dclm"] is not None else "-"!s:>8}  {q["query"]!r} ({q["origin"]}, quoted {q["quoted"]}){" FLAG " + ", ".join(q["flags"]) if q["flags"] else ""}')
    meeting = [rid for rid, r in report.items() if r['meets_minimum']]
    print(f'\nrecords meeting the derived minimum: {len(meeting)}/{len(report)}'
          + ('; failing: ' + ', '.join(rid for rid in report if rid not in meeting) if len(meeting) < len(report) else ''))
    rows_all = [row for r in report.values() for row in r['rows']]
    from collections import Counter
    print('\nwikipedia verdicts:', dict(Counter(row['wikipedia'] for row in rows_all)),
          '| disagreements:', sum(bool(row['disagree']) for row in rows_all))
    if wiki.stopped:
        print('wikipedia fetching stopped on a refusal; unfetched pages count as "not fetched"')
        blocked = blocked or 'wikipedia refusal'
    print(f'\n{len(unchecked)} counts not run' + (f' (blocked until {blocked})' if blocked else ''))
    return 2 if blocked else 0


if __name__ == '__main__':
    sys.exit(main())
