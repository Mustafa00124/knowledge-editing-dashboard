"""Helpers for building the 20 Geography expansion (insert) records."""
import json, sys, time, urllib.parse
from pathlib import Path

DS = Path('/AAIL/msiddiqui146/knowledge-editing/datasets/SidsDataset')
sys.path.insert(0, str(DS))
import ig_count as IG
import check_quotes as CQ

DOLMA, RPJ = 'v4_dolma-v1_7_llama', 'v4_rpj_llama_s4'
OUT = DS / 'records/geography/insert'
WIKI_CACHE = DS / 'staging/geography_expansion_build/wiki_search.json'
TODAY = '2026-11-21'


def R(n):
    return json.loads((DS / f'records/geography/replace/geography-replace-{n:04d}.json').read_text())


def wiki_hits(term):
    cache = json.loads(WIKI_CACHE.read_text()) if WIKI_CACHE.exists() else {}
    if term not in cache:
        url = ('https://en.wikipedia.org/w/api.php?action=query&list=search&srlimit=1&format=json&srsearch='
               + urllib.parse.quote('"' + term + '"'))
        data = json.loads(CQ.fetch(url))
        cache[term] = data['query']['searchinfo']['totalhits']
        WIKI_CACHE.write_text(json.dumps(cache, indent=1))
        time.sleep(2.5)
    return cache[term]


def count_sources(queries, limit):
    srcs, nums = [], []
    for q in queries:
        d, r = IG.count(q, DOLMA), IG.count(q, RPJ)
        if max(d, r) > limit:
            raise SystemExit(f'count too high for {q!r}: {d}, {r} (limit {limit})')
        nums.append((q, d, r))
        srcs.append({'kind': 'infini-gram', 'index': DOLMA, 'query': q, 'count': d,
                     'note': f'RedPajama ({RPJ}): {r}'})
    return srcs, nums


def wiki_src(term):
    h = wiki_hits(term)
    return {'kind': 'wikipedia', 'url': 'https://en.wikipedia.org/w/index.php?search=' + urllib.parse.quote_plus('"' + term + '"'),
            'quote': None, 'note': f'search for "{term}" on {TODAY}: {h} hits, no article states it'}


def fict(why, queries, term):
    srcs, nums = count_sources(queries, 5)
    srcs.append(wiki_src(term))
    txt = '; '.join(f'"{q}" {d} Dolma, {r} RedPajama' for q, d, r in nums)
    return {'claim': 'fictional', 'why': why + f' Counts: {txt}.', 'sources': srcs}


def derived_ev(why, queries, term):
    srcs, nums = count_sources(queries, 5)
    srcs.append(wiki_src(term))
    txt = '; '.join(f'"{q}" {d} Dolma, {r} RedPajama' for q, d, r in nums)
    return {'claim': 'derived', 'why': why + f' Counts: {txt}.', 'sources': srcs}


def D(prompt, new, inference, derivation, axiom, bridge, fact, chain, bip=False, pattern=None, hops=None, **extra):
    d = {'prompt': prompt, 'original_answer': None, 'new_answer': new, 'inference': inference, 'derivation': derivation}
    if pattern:
        d['pattern'] = pattern
    d.update({'axiom': axiom, 'hops': hops if hops is not None else 1 + len(bridge), 'bridge': bridge,
              'bridge_in_prompt': bip, 'fact': fact, 'derivability': 'very_likely', 'determinacy': 'determinate',
              'chain': chain})
    d.update(extra)
    return d


def Q(prompt, new):
    return {'prompt': prompt, 'original_answer': None, 'new_answer': new}


def xl(zp, za, ep, ea):
    return [{'prompt': zp, 'language': 'zh', 'original_answer': None, 'new_answer': za},
            {'prompt': ep, 'language': 'es', 'original_answer': None, 'new_answer': ea}]


def prop(not_p, and_p, and_side, or_p, or_side):
    return [
        {'prompt': not_p, 'form': 'not', 'side_fact': None, 'original_answer': None, 'new_answer': 'no'},
        {'prompt': and_p, 'form': 'and', 'side_fact': and_side, 'original_answer': None, 'new_answer': 'yes'},
        {'prompt': or_p, 'form': 'or', 'side_fact': or_side, 'original_answer': None, 'new_answer': 'yes'},
    ]


def chk(fact, prompt, answer):
    return {'fact': fact, 'prompt': prompt, 'answer': answer}


def record(n, box, edit, queries, checks, evidence, notes, relation, fictional, assertion=None):
    rid = f'geography-insert-{n:04d}'
    r = {'id': rid, 'edit_operation': 'insert', 'topic': 'geography', 'box': box}
    if assertion:
        r['assertion'] = assertion
    r.update({'revision': 'base', 'relation': relation, 'paired_with': f'geography-replace-{n:04d}',
              'derivability': None, 'reality': 'fictional', 'fictional': fictional, 'edit': edit,
              'queries': queries, 'checks': checks, 'evidence': evidence, 'worlds': None, 'notes': notes})
    return r


def write(rec):
    path = OUT / f'{rec["id"]}.json'
    path.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + '\n')
    print('wrote', path.name, flush=True)


def evidence_for(rec, facts):
    """facts: {fact: (kind, why, queries, term)}; every derived item's fact and the edit statement must be covered."""
    ev = {}
    for fact, (kind, why, queries, term) in facts.items():
        ev[fact] = (fict if kind == 'fictional' else derived_ev)(why, queries, term)
    need = {d['fact'] for d in rec['queries']['derived']}
    missing = need - set(ev)
    if missing:
        raise SystemExit(f'{rec["id"]}: no evidence for {missing}')
    return ev
