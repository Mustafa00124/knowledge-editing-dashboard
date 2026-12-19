"""Evidence entries for the rebuilt RBox role-chain slots (0017, 0019; 2026-12-18).

Counts come from the shared infini-gram cache (main checkout's staging/count_cache.json, filled by
ig_count.py, one counter at a time). A fact counts as stored when its exact sentence is written at least
5 times in Dolma, derived otherwise.

    cd datasets/SidsDataset
    python3 -m staging.rbox_chains.evidence --queries   # print the queries the cache still lacks
    python3 -m staging.rbox_chains.evidence --write --partial  # add available entries without removing existing ones
    python3 -m staging.rbox_chains.evidence [--write]   # fill record evidence from the cache
"""
import importlib
import json
import sys
from pathlib import Path

from .build import TOPICS

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / 'staging' / 'count_cache.json'
DOLMA, RPJ = 'v4_dolma-v1_7_llama', 'v4_rpj_llama_s4'
AXIOM_WHY = 'The original role axiom as catalogued in RELATIONS.md; an axiom, not a corpus sentence, so there is no count.'
MADE_UP = 'A made-up relation: nothing about it is written anywhere.'


def specs():
    for topic in TOPICS:
        mod = importlib.import_module(f'.{topic}', __package__)
        for key, spec in mod.S.items():
            op, n = key.split('-')
            yield topic, op, f'{topic}-{op}-{n}', spec


def strip(s):
    return s.rstrip('.')


def queries(op, q):
    if op == 'insert':
        return []
    qs = [strip(q['fact'])]
    if op == 'replace' and q.get('concl'):
        qs.append(strip(q['concl'][0].upper() + q['concl'][1:]))
    return qs


def counted(cache, qs):
    return all(isinstance(cache.get(f'{i}\t{x}'), int) for x in qs for i in (DOLMA, RPJ))


def fact_entry(op, q, cache):
    qs = queries(op, q)
    if op == 'insert':
        return {'claim': 'derived', 'why': MADE_UP, 'sources': []}
    parts, sources = [], []
    for x in qs:
        d, r = cache[f'{DOLMA}\t{x}'], cache[f'{RPJ}\t{x}']
        parts.append(f'"{x}" {d} Dolma, {r} RedPajama')
        sources.append({'kind': 'infini-gram', 'index': DOLMA, 'query': x, 'count': d, 'note': f'RedPajama ({RPJ}): {r}'})
    exact = cache[f'{DOLMA}\t{qs[0]}']
    if exact >= 5:
        claim, lead = 'stored', 'Widely written.'
    elif op == 'replace':
        claim, lead = 'derived', 'A negative; rarely written.'
    else:
        claim, lead = 'derived', 'Rarely written in this form.'
    return {'claim': claim, 'why': f'{lead} Counts: ' + '; '.join(parts) + '.', 'sources': sources}


def main(argv):
    cache = json.loads(CACHE.read_text())
    if '--queries' in argv:
        need = []
        for topic, op, rid, s in specs():
            for q in s['derived']:
                for x in queries(op, q):
                    if not counted(cache, [x]) and x not in need:
                        need.append(x)
        print('\n'.join(need))
        return
    write = '--write' in argv
    stats, missing = {}, []
    for topic, op, rid, s in specs():
        path = ROOT / 'records' / topic / op / f'{rid}.json'
        rec = json.loads(path.read_text())
        ev = {}
        if op == 'replace':
            q0 = s['derived'][0]
            ev[s['original']] = {'claim': 'stored', 'sources': [],
                                 'why': 'A counterexample to the proposed rule. ' + ' '.join(q0['bridge'] + [q0['fact']])}
        elif op == 'delete':
            ev[rec['edit']['original']] = {'claim': 'stored', 'why': AXIOM_WHY, 'sources': []}
        else:
            for st in s['states']:
                ev[st] = {'claim': 'fictional', 'why': MADE_UP, 'sources': []}
        ok = True
        for q in s['derived']:
            if not counted(cache, queries(op, q)):
                missing.append((rid, q['fact']))
                ok = False
                continue
            e = fact_entry(op, q, cache)
            ev[q['fact']] = e
            stats[e['claim']] = stats.get(e['claim'], 0) + 1
            if e['claim'] == 'stored':
                print(f'stored: {rid}: {q["fact"]} ({e["why"]})')
        if write and (ok or '--partial' in argv):
            rec['evidence'] = {**rec.get('evidence', {}), **ev} if '--partial' in argv else ev
            path.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + '\n')
    print(stats, f'{len(missing)} facts still uncounted' + (' (written)' if write else ''))


if __name__ == '__main__':
    main(sys.argv[1:])
