#!/usr/bin/env python3
"""Align TBox expansion records (insert 0009-0014, invented concepts) with the
structure of their revision (replace 0009-0014): add a contextual question,
two cross-lingual questions, three propositional questions and the derived
questions' variants (question modalities). This is a historical migration for single-case
records. Main TBox and RBox now use two cases (BUILD_RULES §3h). Their
second case has its own names and authored variants.

The text comes from the revision with the expansion's names swapped in
(staging/align_expansion_map.py IND for individuals, align_expansion_tbox.py
for class wording, translations and wording fixes). Every expansion question
keeps its own prompt; the revision's other modalities of that question become
its variants (none with the question's own format).

RBox expansion (insert 0015-0020, invented relations; --rbox) follows the
same plan with hand text from align_expansion_rbox.py: the paraphrase becomes
a choice question (its yes/no form and an open form as variants), and the
derived yes/no questions get true/false variants of the derived fact and of
its negation (choice ones a yes/no variant and the negated true/false).

    python3 staging/align_expansion.py [--rbox] [--write] [ids...]
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'staging'))
from align_expansion_map import IND, ABOX_IND
from align_expansion_tbox import T
import align_expansion_rbox as RBX
from align_expansion_rbox_lib import negate, claim as draft_claim, tf

ORDER = ['direct', 'contextual', 'paraphrase', 'cross_lingual', 'propositional', 'derived', 'unrelated_near', 'unrelated_far']


def lower_the(prompt):
    """A side fact copied after ', and' / ', or' keeps its capital 'The'."""
    return re.sub(r', (and|or) The ', lambda m: f', {m[1]} the ', prompt)


def sub(s, pairs):
    for a, b in pairs:
        s = s.replace(a, b)
    return s


def main_clause(stmt, form, cls):
    if form == 'not':
        return sub(stmt, cls)
    sep = ', and ' if form == 'and' else ', or '
    head, _, tail = stmt.partition(sep)
    return sub(head, cls) + sep + tail


def align(rid, write):
    t = rid.split('-')[0]
    p = ROOT / 'records' / t / 'insert' / f'{rid}.json'
    e = json.loads(p.read_text())
    if len(e['queries']['derived']) == 4:
        print(rid, 'already has two cases, preserving authored variants')
        return
    r = json.loads((ROOT / 'records' / t / 'replace' / f'{rid.replace("insert", "replace")}.json').read_text())
    spec = T[rid]
    q, rq = e['queries'], r['queries']
    problems = []
    d = q['direct']
    ctx = rq['contextual']['context']
    contextual = {'prompt': f'{ctx} {d["prompt"]}', 'format': d['format']}
    if d.get('options'):
        contextual['options'] = d['options']
    contextual.update(context=ctx, context_kind='topic', original_answer=None, new_answer=d['new_answer'])
    xl = [{'prompt': pr, 'format': d['format'], 'language': lang, 'original_answer': None, 'new_answer': a}
          for lang, pr, a in spec['xl']]
    props = []
    for x in rq['propositional']:
        stmt = re.search(r'"(.*)"', x['prompt']).group(1)
        new = main_clause(stmt, x['form'], spec['cls'])
        if new == stmt:
            problems.append(f'propositional {x["form"]}: class wording not swapped: {stmt}')
        y = dict(x)
        y['prompt'] = lower_the(x['prompt'].replace(stmt, new))
        y['original_answer'] = None
        props.append(y)
    pairs = IND[rid] + spec['var']
    for j, dq in enumerate(q['derived']):
        src = rq['derived'][j]
        forms = []
        for x in [src] + src.get('variants', []):
            v = {'format': x['format'], 'prompt': sub(x['prompt'], pairs)}
            if x.get('options'):
                v['options'] = [sub(o, pairs) for o in x['options']]
            v['original_answer'] = None
            v['new_answer'] = sub(x['new_answer'], pairs)
            if x.get('polarity'):
                v['polarity'] = x['polarity']
            forms.append(v)
        same = [v for v in forms if v['prompt'] == dq['prompt']]
        if same and same[0].get('options') and not dq.get('options'):
            dq['options'] = same[0]['options']
        if same and same[0]['new_answer'] != dq['new_answer']:
            problems.append(f'derived[{j}]: answer {dq["new_answer"]!r} but the revision form has {same[0]["new_answer"]!r}')
        if not same:
            problems.append(f'derived[{j}]: no revision form matches; variants from {len(forms)} forms (check by eye)')
        dq['variants'] = [v for v in forms if v['format'] != dq['format'] and v['prompt'] != dq['prompt']]
        if dq['format'] == 'yes_no' and dq['new_answer'] in ('yes', 'no') and 'polarity' not in dq:
            pass
        for v in dq['variants']:
            if any(a for a, _ in pairs if a in v['prompt']):
                problems.append(f'derived[{j}] variant keeps a revision name: {v["prompt"]}')
        # move key 'variants' to the end, after 'format'-adjacent keys as in revision
        if 'options' in dq:
            o = dq.pop('options')
            items = list(dq.items())
            i = [k for k, _ in items].index('format') + 1
            dq.clear(); dq.update(items[:i] + [('options', o)] + items[i:])
    new = {}
    for k in ORDER:
        if k == 'contextual':
            new[k] = contextual
        elif k == 'cross_lingual':
            new[k] = xl
        elif k == 'propositional':
            new[k] = props
        elif k in q:
            new[k] = q[k]
    for k in q:
        if k not in new:
            new[k] = q[k]
    e['queries'] = new
    # side facts are backed by the revision's evidence
    for x in props:
        sf = x.get('side_fact')
        if sf and sf in r.get('evidence', {}) and sf not in e.setdefault('evidence', {}):
            e['evidence'][sf] = r['evidence'][sf]
    have = {c['fact'] for c in e.get('checks', [])}
    for c in r.get('checks', []):
        if c['fact'] in {x.get('side_fact') for x in props} and c['fact'] not in have:
            e['checks'].append(c)
    print(rid, 'ok' if not problems else '')
    for pr in problems:
        print('   ', pr)
    if write:
        p.write_text(json.dumps(e, indent=2, ensure_ascii=False) + '\n')


def cap(rel):
    return rel[0].upper() + rel[1:]


def rbox_para(rid, d, spec):
    if 'para' in spec:
        prompt, opts, ans, open_q = spec['para']
        return prompt, opts, ans, open_q, ans
    m = re.fullmatch(r"Is the relation '(.+)' symmetric\?", d)
    if m:
        r = m[1]
        return (f"In terms of direction, is '{r}' a one-way relation, a two-way relation, or one that can go either way?",
                ['A one-way relation (asymmetric)', 'A two-way relation (symmetric)', 'One that can go either way'],
                'A two-way relation (symmetric)', f"In terms of direction, what kind of relation is '{r}'?", 'Symmetric (two-way)')
    m = re.fullmatch(r"Is '(.+)' (the inverse of|a subproperty of) '(.+)'\?", d)
    a, kind, b = m[1], m[2], m[3]
    d1, d2 = spec['dis']
    opts = [f"'{cap(d1)}'", f"'{cap(b)}'", f"'{cap(d2)}'"]
    if kind == 'the inverse of':
        return (f"Which relation is '{a}' the inverse of: '{d1}', '{b}', or '{d2}'?", opts, f"'{cap(b)}'",
                f"Which relation is '{a}' the inverse of?", f"'{cap(b)}'")
    return (f"'{cap(a)}' is a subproperty of which broader relation: '{d1}', '{b}', or '{d2}'?", opts, f"'{cap(b)}'",
            f"'{cap(a)}' is a subproperty of which broader relation?", f"'{cap(b)}'")


def rbox_xl(d, spec):
    if 'xl' in spec:
        return spec['xl']
    m = re.fullmatch(r"Is the relation '(.+)' symmetric\?", d)
    if m:
        return [('zh', f'“{m[1]}”这一关系是对称的吗？', '是'), ('es', f'¿Es simétrica la relación «{m[1]}»?', 'Sí')]
    m = re.fullmatch(r"Is '(.+)' (the inverse of|a subproperty of) '(.+)'\?", d)
    zh, es = RBX.REL[m[3]]
    if m[2] == 'the inverse of':
        return [('zh', f'“{m[1]}”是“{zh}”的逆关系吗？', '是'), ('es', f'¿Es «{m[1]}» la relación inversa de «{es}»?', 'Sí')]
    return [('zh', f'“{m[1]}”是“{zh}”的子关系吗？', '是'), ('es', f'¿Es «{m[1]}» una subpropiedad de «{es}»?', 'Sí')]


def align_rbox(rid, write):
    t = rid.split('-')[0]
    p = ROOT / 'records' / t / 'insert' / f'{rid}.json'
    e = json.loads(p.read_text())
    if len(e['queries']['derived']) == 4:
        print(rid, 'already has two cases, preserving authored variants')
        return
    r = json.loads((ROOT / 'records' / t / 'replace' / f'{rid.replace("insert", "replace")}.json').read_text())
    spec = RBX.D.get(rid, {})
    q, rq = e['queries'], r['queries']
    problems = []
    d = q['direct']
    assert d['format'] == 'yes_no' and d['new_answer'] == 'yes', rid
    ctx = rq['contextual']['context']
    contextual = {'prompt': f'{ctx} {d["prompt"]}', 'format': d['format'], 'context': ctx, 'context_kind': 'relation',
                  'original_answer': None, 'new_answer': d['new_answer']}
    xl = [{'prompt': pr, 'format': d['format'], 'language': lang, 'original_answer': None, 'new_answer': a}
          for lang, pr, a in rbox_xl(d['prompt'], spec)]
    old = q['paraphrase']
    if old['format'] != 'yes_no':      # already aligned: take the yes/no paraphrase as committed before
        import subprocess
        head = subprocess.run(['git', '-C', str(ROOT), 'show', f'f9334986:datasets/SidsDataset/records/{t}/insert/{rid}.json'],
                              capture_output=True, text=True, check=True).stdout
        old = json.loads(head)['queries']['paraphrase']
    assert old['format'] == 'yes_no', rid
    prompt, opts, ans, open_q, open_a = rbox_para(rid, d['prompt'], spec)
    para = {'prompt': prompt, 'format': 'choice', 'options': opts, 'original_answer': None, 'new_answer': ans,
            'variants': [{'format': 'open', 'prompt': open_q, 'original_answer': None, 'new_answer': open_a},
                         {'format': 'yes_no', 'prompt': old['prompt'], 'original_answer': None,
                          'new_answer': old['new_answer'], 'polarity': 'new'}]}
    c, n = (spec['claim'], spec['neg']) if 'claim' in spec else draft_claim(d['prompt'])
    tails = {}
    for x in rq['propositional']:
        if x['form'] in ('and', 'or'):
            stmt = re.search(r'"(.*)"', x['prompt']).group(1)
            sep = f', {x["form"]} '
            tails[x['form']] = (stmt.split(sep, 1)[1], x['side_fact'])
    props = [{'prompt': tf(n), 'format': 'true_false', 'form': 'not', 'side_fact': None, 'polarity': 'new',
              'original_answer': None, 'new_answer': 'false'}]
    for form in ('and', 'or'):
        tail, side = tails[form]
        props.append({'prompt': lower_the(tf(f'{c[:-1]}, {form} {tail}')), 'format': 'true_false', 'form': form, 'side_fact': side,
                      'polarity': 'new', 'original_answer': None, 'new_answer': 'true'})
    for j, dq in enumerate(q['derived']):
        neg = spec.get('neg_fact', {}).get(j) or negate(dq['fact'])
        if not neg:
            problems.append(f'derived[{j}]: no negation for {dq["fact"]!r}')
            continue
        fact = dq['fact'][0].upper() + dq['fact'][1:]
        if dq['format'] == 'yes_no':
            assert dq['new_answer'] == 'yes', (rid, j)
            dq['variants'] = [{'format': 'true_false', 'prompt': tf(fact), 'original_answer': None, 'new_answer': 'true'},
                              {'format': 'true_false', 'prompt': tf(neg), 'original_answer': None, 'new_answer': 'false'}]
        else:
            yn = spec.get('yn', {}).get(j)
            if not yn:
                problems.append(f'derived[{j}]: choice question needs a yes/no prompt')
                continue
            dq['variants'] = [{'format': 'yes_no', 'prompt': yn, 'original_answer': None, 'new_answer': 'yes', 'polarity': 'new'},
                              {'format': 'true_false', 'prompt': tf(neg), 'original_answer': None, 'new_answer': 'false'}]
    new = {}
    for k in ORDER:
        new[k] = {'contextual': contextual, 'cross_lingual': xl, 'propositional': props, 'paraphrase': para}.get(k, q.get(k))
        if new[k] is None:
            del new[k]
    for k in q:
        new.setdefault(k, q[k])
    e['queries'] = new
    for x in props:
        sf = x.get('side_fact')
        if sf and sf in r.get('evidence', {}) and sf not in e.setdefault('evidence', {}):
            e['evidence'][sf] = r['evidence'][sf]
    have = {ch['fact'] for ch in e.get('checks', [])}
    for ch in r.get('checks', []):
        if ch['fact'] in {x.get('side_fact') for x in props} and ch['fact'] not in have:
            e['checks'].append(ch)
    print(rid, 'ok' if not problems else '')
    for pr in problems:
        print('   ', pr)
    if write:
        p.write_text(json.dumps(e, indent=2, ensure_ascii=False) + '\n')


def revision_at(ref, topic, rid):
    import subprocess
    path = f'datasets/SidsDataset/records/{topic}/replace/{rid}.json'
    return json.loads(subprocess.run(['git', '-C', str(ROOT), 'show', f'{ref}:{path}'], capture_output=True, text=True,
                                     check=True).stdout)


def align_abox(rid, write, ref, hand):
    """ABox expansion: each reasoning question that is a revision form with the
    made-up subject swapped in takes the revision's other forms as variants
    (from the ABox revision variants on `ref`); the rest take ABOX_HAND."""
    t = rid.split('-')[0]
    p = ROOT / 'records' / t / 'insert' / f'{rid}.json'
    e = json.loads(p.read_text())
    r = revision_at(ref, t, rid.replace('insert', 'replace'))
    pairs = ABOX_IND.get(rid, [])
    left = []
    for j, dq in enumerate(e['queries']['derived']):
        if (rid, j) in hand:
            dq['variants'] = hand[(rid, j)]
            continue
        src = r['queries']['derived'][j] if j < len(r['queries']['derived']) and pairs else None
        forms = []
        for x in ([src] + src.get('variants', [])) if src else []:
            v = {'format': x['format'], 'prompt': sub(x['prompt'], pairs)}
            if x.get('options'):
                v['options'] = [sub(o, pairs) for o in x['options']]
            v['original_answer'] = None
            v['new_answer'] = sub(x['new_answer'], pairs) if isinstance(x['new_answer'], str) else x['new_answer']
            if x.get('polarity'):
                v['polarity'] = x['polarity']
            forms.append(v)
        same = [v for v in forms if v['prompt'] == dq['prompt']]
        if not same:
            left.append(j)
            continue
        if str(same[0]['new_answer']).lower() != str(dq['new_answer']).lower():
            left.append(j)
            print(f'    {rid} derived[{j}]: answer {dq["new_answer"]!r} but the revision form has {same[0]["new_answer"]!r}')
            continue
        dq['variants'] = [v for v in forms if v['format'] != dq['format'] and v['prompt'] != dq['prompt']]
    if write:
        p.write_text(json.dumps(e, indent=2, ensure_ascii=False) + '\n')
    return left


def main():
    write = '--write' in sys.argv
    ids = [a for a in sys.argv[1:] if not a.startswith('--')]
    if '--abox' in sys.argv:
        from align_expansion_abox import HAND
        ids = ids or sorted(str(p.stem) for p in ROOT.glob('records/*/insert/*.json')
                            if p.stem[-4:].isdigit() and int(p.stem[-4:]) <= 8)
        left = {rid: align_abox(rid, write, 'abox-modalities', HAND) for rid in ids}
        left = {k: v for k, v in left.items() if v}
        print(f'{sum(map(len, left.values()))} questions left for ABOX_HAND:')
        for k, v in left.items():
            print('   ', k, v)
        return
    if '--rbox' in sys.argv:
        ids = ids or sorted(str(p.stem) for p in ROOT.glob('records/*/insert/*.json')
                            if p.stem[-4:].isdigit() and 15 <= int(p.stem[-4:]) <= 20)
        for rid in ids:
            align_rbox(rid, write)
        return
    for rid in ids or sorted(T):
        align(rid, write)


if __name__ == '__main__':
    main()
