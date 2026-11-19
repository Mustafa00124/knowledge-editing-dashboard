import json, copy, sys
from pathlib import Path
DS = Path('/AAIL/msiddiqui146/knowledge-editing/datasets/SidsDataset')
sys.path.insert(0, str(DS))
import ig_count as IG
DOLMA, RPJ = 'v4_dolma-v1_7_llama', 'v4_rpj_llama_s4'
IDK = "I don't know"

def R(n):
    return json.loads((DS / f'records/geography/replace/geography-replace-{n:04d}.json').read_text())

def wp(title, quote=None, note=None):
    s = {'kind': 'wikipedia', 'url': 'https://en.wikipedia.org/wiki/' + title.replace(' ', '_')}
    if quote: s['quote'] = quote
    else: s['quote'] = None
    if note: s['note'] = note
    return s

def ev(claim, why, queries, wiki=None):
    srcs = []
    nums = []
    for q in queries:
        d, r = IG.count(q, DOLMA), IG.count(q, RPJ)
        nums.append((q, d, r))
        srcs.append({'kind': 'infini-gram', 'index': DOLMA, 'query': q, 'count': d,
                     'note': f'RedPajama ({RPJ}): {r}'})
    if wiki:
        srcs.append(wiki)
    return {'claim': claim, 'why': why.format(**{'c': '; '.join(f'"{q}" {d} Dolma, {r} RedPajama' for q, d, r in nums)}), 'sources': srcs}

def D(prompt, orig, inference, derivation, axiom, bridge, fact, derivability, chain, hops=None, pattern=None, **extra):
    d = {'prompt': prompt, 'original_answer': orig, 'new_answer': None, 'inference': inference,
         'derivation': derivation}
    if pattern: d['pattern'] = pattern
    d.update({'axiom': axiom, 'hops': hops if hops is not None else 1 + len(bridge), 'bridge': bridge,
              'bridge_in_prompt': False, 'fact': fact, 'derivability': derivability, 'determinacy': 'determinate',
              'chain': chain})
    d.update(extra)
    return d

def prop3(not_p, and_p, and_side, or_p, or_side, and_orig='yes', or_orig='yes'):
    return [
        {'prompt': not_p, 'form': 'not', 'side_fact': None, 'original_answer': 'no', 'new_answer': IDK},
        {'prompt': and_p, 'form': 'and', 'side_fact': and_side, 'original_answer': and_orig, 'new_answer': IDK},
        {'prompt': or_p, 'form': 'or', 'side_fact': or_side, 'original_answer': or_orig, 'new_answer': IDK},
    ]

def xl_from_replace(n):
    out = []
    for x in R(n)['queries']['cross_lingual']:
        out.append({'prompt': x['prompt'], 'language': x['language'], 'original_answer': x['original_answer'], 'new_answer': None})
    return out

def xl(zp, za, ep, ea):
    return [{'prompt': zp, 'language': 'zh', 'original_answer': za, 'new_answer': None},
            {'prompt': ep, 'language': 'es', 'original_answer': ea, 'new_answer': None}]

def copy_ev(n, key, as_key=None, only=None):
    e = copy.deepcopy(R(n)['evidence'][key])
    return (as_key or key), e

def check_of(n, fact):
    for c in R(n)['checks']:
        if c['fact'] == fact:
            return copy.deepcopy(c)
    raise KeyError(fact)

def build_record(n, edit, direct, functional, context, paraphrase, xl_list, prop, derived, checks, evidence, notes,
                 near=None, far=None, context_kind=None, revision_keep=True):
    r0 = R(n)
    q = {}
    q['direct'] = {'prompt': direct[0], 'original_answer': direct[1], 'new_answer': None}
    if functional:
        q['functional'] = {'prompt': functional[0], 'original_answer': functional[1], 'new_answer': None, 'reason': functional[2]}
    q['contextual'] = {'prompt': context + ' ' + direct[0], 'context': context,
                       'context_kind': context_kind or r0['queries']['contextual']['context_kind'],
                       'original_answer': direct[1], 'new_answer': None}
    if paraphrase:
        q['paraphrase'] = {'prompt': paraphrase, 'original_answer': direct[1], 'new_answer': None}
    q['cross_lingual'] = xl_list
    q['propositional'] = prop
    q['derived'] = derived
    q['unrelated_near'] = near or copy.deepcopy(r0['queries']['unrelated_near'])
    q['unrelated_far'] = far or copy.deepcopy(r0['queries']['unrelated_far'])
    rec = {'id': f'geography-delete-{n:04d}', 'edit_operation': 'delete', 'topic': 'geography', 'box': r0['box']}
    for k in ('assertion', 'revision'):
        if k in r0: rec[k] = r0[k]
    rec['relation'] = r0['relation']
    rec['paired_with'] = f'geography-replace-{n:04d}'
    rec['derivability'] = r0['derivability']
    rec['edit'] = edit
    rec['queries'] = q
    rec['checks'] = checks
    rec['evidence'] = evidence
    rec['worlds'] = None
    rec['notes'] = notes
    return rec

def save(rec, formal):
    n = rec['id']
    (DS / 'records/geography/delete').mkdir(parents=True, exist_ok=True)
    (DS / f'records/geography/delete/{n}.json').write_text(json.dumps(rec, indent=2, ensure_ascii=False) + '\n')
    formal = dict(formal); formal['id'] = n
    (DS / f'owl/formal/{n}.json').write_text(json.dumps(formal, indent=1, ensure_ascii=False) + '\n')

def generic_tail(derived):
    for d in derived:
        d['chain'][-1] = f'So the answer to "{d["prompt"]}" is not known.'
    return derived
