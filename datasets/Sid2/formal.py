"""Audit SID Reasoning using the SID 1 OWL compiler, HermiT and justification search.

A local name denotes a position in a record's derivation. groundings.json
interprets the reachable intermediate values in that record's vocabulary.
The reasoner never receives the gold answer. Equivalent abstract ontologies
share a solver call. Each actual record is checked against its own bindings.
"""
import argparse
from collections import Counter, defaultdict
import fcntl
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / 'SidsDataset'))
import justify as J
R, D = J.R, J.D
DATA = ROOT / 'records.json'
REPORTS = ROOT.parents[1] / 'results/main/sid_reasoning'
DOUBLE = {'universal', 'chain', 'transitivity'}
# A rule can switch the lookup to a different source. E.g. under paternal
# inheritance the original mother's species and its call no longer enter.
REDIRECT = {'biology-06','biology-07','chemistry-06','chemistry-07','finance-06',
            'geography-06','history-07','mathematics-06','people-07','physics-06',
            'technology-06','technology-07'}
FIRST_ONLY = {'geography-07', 'literature-06','literature-07','physics-07'}
REVERSE_SOURCE = {'geography-08','history-08','literature-08','mathematics-08','people-08'}
SWAP_SOURCE = {'geography-10','literature-10'}


def fingerprint(rec):
    return sha256(json.dumps(rec, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def schema(kind, pair, expansion):
    """Original and replacement axioms, fixed bridges, and observable endpoints.

    Read an expansion as the original graph in its own fictional vocabulary,
    with the selected unit absent until it is inserted. A contrastive fact
    about another subject never licenses a link to the query subject.
    """
    bg = {}
    if kind in ('subsumption', 'equivalence', 'existential'):
        op = '≡' if kind == 'equivalence' else '⊑'
        prefix = 'offers some ' if kind == 'existential' else ''
        def link(left, right):
            return f'{left} {op} {prefix}{right}'
        old = dict(p1='item : Primary', rule=link('Primary','Base'))
        new = dict(p1='item : Alternate', rule=link('Primary','Changed'))
        bg['other_class'] = link('Alternate','Other')
        if kind == 'existential' and pair in ('biology-02','chemistry-02'):
            # No food / no gas is an explicit alternative, not an unnamed
            # existential witness and not inferred from a missing triple.
            bg['other_class'] = 'Alternate ⊑ NoSupply'
        probes = [f'item : {prefix}{k}' for k in ('Base','Other','Changed')]
        if bg['other_class'].endswith('NoSupply'):
            probes[1] = 'item : NoSupply'
    elif kind == 'universal':
        old = dict(p1='source : Primary', p2='covers(source,item)', rule='Primary ⊑ covers only Base')
        new = dict(p1='source : Alternate', p2='covers(other,item)', rule='Primary ⊑ covers only Changed')
        bg = dict(other_class='Alternate ⊑ covers only Other', other_source='other : Second',
                  other_rule='Second ⊑ covers only Different')
        probes = ['item : '+k for k in ('Base','Other','Different','Changed')]
    elif kind in ('chain','transitivity'):
        first, last = ('inside','inside') if kind == 'transitivity' else ('start','step')
        result = 'inside' if kind == 'transitivity' else 'destination'
        old = dict(p1=f'{first}(item,middle)',p2=f'{last}(middle,base)',
                   rule='Trans(inside)' if kind == 'transitivity' else 'start o step ⊑ destination')
        new = dict(p1=f'{first}(item,other)', p2=f'{last}(middle,second)',
                   rule=f'{first} o {last} ⊑ redirected')
        bg['other_link'] = f'{last}(other,alternate)'
        probes = [f'item : {result} value {k}' for k in ('base','alternate','second')]
        if pair in REDIRECT:
            bg['other_origin'] = 'selected(item,otherorigin)'
            bg['other_end'] = 'step(otherorigin,changed)'
            new['rule'] = 'selected o step ⊑ destination'
            probes.append('item : destination value changed')
        elif pair in FIRST_ONLY:
            bg['other_end'] = 'replacement(middle,changed)'
            new['rule'] = 'start o replacement ⊑ destination'
            probes.append('item : destination value changed')
        else:
            # A revised composition or a blocked transitive inference.
            # The marker refers only to this path. Check absence of an
            # entailment through the ordinary relation separately.
            probes.append('item : redirected value base')
    elif kind == 'inverse':
        old = dict(p1='forward(base,item)',rule='forward ≡ inv(reverse)')
        new = dict(p1='forward(alternate,item)',rule='forward ≡ inv(changed)')
        probes = ['item : reverse value base','item : reverse value alternate','item : changed value base']
        if pair in REVERSE_SOURCE:
            bg['other_source'] = 'selected(other,item)'
            new['rule'] = 'selected ≡ inv(reverse)'
            probes[-1] = 'item : reverse value other'
    elif kind == 'symmetry':
        old = dict(p1='link(base,item)',rule='Sym(link)')
        new = dict(p1='link(alternate,item)',rule='link ≡ inv(changed)')
        probes = ['item : link value base','item : link value alternate','item : changed value base']
        if pair in ('finance-09','geography-09','history-09','people-09','technology-09'):
            new['rule'] = 'Asym(link)'
            probes[-1] = 'item : not (link value base)'
    elif kind == 'subproperty':
        old = dict(p1='narrow(item,base)',rule='narrow ⊑ general')
        new = dict(p1='narrow(item,alternate)',rule='narrow ⊑ changed')
        probes = ['item : general value base','item : general value alternate','item : changed value base']
        if pair in SWAP_SOURCE:
            bg['other_source'] = 'alternative(item,other)'
            new['rule'] = 'alternative ⊑ general'
            probes[-1] = 'item : general value other'
    else:
        raise ValueError(kind)
    if expansion:
        # The unused alternate facts in a revision do not carry into a
        # fictional world. Keep all observable endpoints as competing probes.
        bg = {}
    return old, new, bg, probes


def unit(axiom):
    tree = D.parse_axiom(axiom)
    prop = tree[0] in ('char','chain','pinv','psub','pdisjoint')
    return dict(kind='given', facts=[] if prop else [axiom], pax=[tree] if prop else [])


def probe(expr):
    _, name, ce = D.parse_axiom(expr)
    return 'member', name, ce


def subsets(names):
    return [frozenset(t) for i in range(len(names)+1) for t in combinations(names,i)]


def worlds(old, new, bg, expansion):
    for arm in old:
        before = {**old, **bg}
        if expansion:
            del before[arm]
        yield arm, before, {**before, arm: old[arm] if expansion else new[arm]}


def signature(axioms, names):
    return tuple(sorted(axioms[x] for x in names))


def hermit(batch):
    # Same disjoint-copy trick as justify.Problem.run_batch. All probes are
    # evaluated together, so a second answer cannot escape detection.
    kb = R.KB({}, [], [], [])
    keys = {}
    for i, (axioms, probes) in enumerate(batch):
        suffix = f'__w{i}'
        names = dict(ind=set(), rel=set(), cls=set())
        for text in axioms:
            ax = J.rename_text(text,suffix)
            part = unit(ax)
            D.names_in(D.parse_axiom(ax), names)
            kb.axioms.extend(part['facts'])
            for tree in part['pax']:
                R.apply_property_axiom(kb.table,tree,True)
        for expr in probes:
            p = J.rename_probe(probe(expr),suffix)
            names['ind'].add(p[1])
            D.names_in(p[2],names)
            keys[axioms,expr] = kb.probe(*p)
        kb.entities.extend(sorted(names['ind']))
        for rel in names['rel']:
            kb.table.setdefault(rel, R.RL.empty_rel() | {'catalogued': False})
    res = R.run_kb(kb)
    if not res['consistent'] or res['error']:
        raise RuntimeError(res['error'] or f'Inconsistent OWL batch {batch}')
    return {key:res['probes'][value] for key,value in keys.items()}


def solve(records, batch_size=40):
    needed = defaultdict(set)
    for r in records:
        expansion = r['operation']=='expansion'
        old,new,bg,expressions = schema(r['type'],r['pair'],expansion)
        for _,before,after in worlds(old,new,bg,expansion):
            for axioms in (before,after):
                for subset in subsets(axioms):
                    needed[signature(axioms,subset)].update(expressions)
    solved = {}
    groups = list(needed.items())
    for i in range(0,len(groups),batch_size):
        solved.update(hermit(groups[i:i+batch_size]))
        print('OWL',min(i+batch_size,len(groups)), '/',len(groups),'distinct axiom sets checked',flush=True)
    return solved


def proofs(axioms, expr, solved):
    ctx = SimpleNamespace(op='replace',rec={},distinct=[])
    problem = J.Problem(ctx,{k:unit(v) for k,v in axioms.items()}, {}, ('probe',probe(expr)),Counter())
    for sub in subsets(axioms):
        problem.cache[sub] = solved[signature(axioms,sub),expr]
    result = problem.all_justifications(max_just=128,budget=60)
    if not result['entailed'] or result['capped']:
        raise ValueError(f'Incomplete justification for {expr}')
    return sorted(sorted(s) for s in result['justifications'])


def ensure(condition, message):
    if not condition:
        raise ValueError(message)


def verify_binding(rec, binding):
    rid, op = rec['id'], rec['operation']
    ensure(binding[op] == fingerprint(rec), f'{rid} changed since semantic review')
    ensure(binding['type'] == rec['type'], f'{rid} changed reasoning type')
    links = binding['links'][op]
    arms = {e['key']:e for e in rec['interventions']}
    expected = {'p1','p2','rule'} if rec['type'] in DOUBLE else {'p1','rule'}
    ensure(set(arms)==set(links)==expected and len(arms)==len(rec['interventions']), f'{rid} missing link')
    # Most answers are literal matches. An open response can be more precise
    # (an exact clock time instead of a range) with a reviewed interpretation.
    open_answers = binding.get('open_answers', {}).get(op, {})
    initial = rec['reasoning']['original_answer']
    ensure(rec['reasoning']['open']['original_answer'] == open_answers.get(initial, initial),
           f'{rid} unbound open baseline')
    for k,e in arms.items():
        d = e['direct']
        oq = d['open']
        ensure([oq['original_answer'], oq['new_answer']] == links[k], f'{rid} {k} changed open direct')
        outcome = e['reasoning_answer']
        ensure(e['open_reasoning_answer'] == open_answers.get(outcome, outcome),
               f'{rid} {k} unbound open reasoning target')
        ensure([d['original_answer'],d['new_answer']]==links[k], f'{rid} {k} changed direct')
        given = {j:v['explanation'] for j,v in arms.items() if j!=k} if op=='expansion' else {}
        ensure(e['support']==given, f'{rid} {k} support mismatch')
    for _,outcome in binding['bridges'].values():
        ensure(outcome in rec['reasoning']['options'], f'{rid} unbound response {outcome}')


def proof_shapes(graph, proofs):
    evidence = []
    for names in proofs:
        shapes = set()
        for name in names:
            text = graph[name]
            part = unit(text)
            if part['pax']:
                shapes.update(J.unit_types(part))
            else:
                shapes.update(x[0] for x in J.fact_shapes(text))
        evidence.append(dict(units=names, shapes=sorted(shapes)))
    return evidence


def evaluate(rec, binding, solved):
    verify_binding(rec,binding)
    expansion = rec['operation']=='expansion'
    old,new,bg,exprs = schema(rec['type'],rec['pair'],expansion)
    labels = ['base','alternate'] + (['second'] if 'p2' in old else []) + ['switch']
    if expansion:
        labels[0] = 'introduced'
    lookup = {e['key']:e for e in rec['interventions']}

    def phase(graph):
        hits = [j for j,expr in enumerate(exprs) if solved[signature(graph,graph),expr]]
        if not hits:
            return dict(answer=None, intermediate=None, proofs=[], paths=[])
        ensure(len(hits)==1, f"{rec['id']} multiple endpoints {hits} in {graph}")
        j, = hits
        intermediate, answer = binding['bridges'][labels[j]]
        return dict(answer=answer,intermediate=intermediate,probe=exprs[j],paths=[labels[j]],
                    proofs=proofs(graph,exprs[j],solved))

    arms = {}
    for k,before,after in worlds(old,new,bg,expansion):
        pre,post = phase(before),phase(after)
        base = post if expansion else pre
        pre['evidence'] = proof_shapes(before, pre['proofs'])
        post['evidence'] = proof_shapes(after, post['proofs'])
        label = 'inheritance' if rec['type']=='subsumption' else rec['type']
        shape = J.shape_verdict(label,base['evidence'])
        errors = []
        if (pre['answer']!=rec['reasoning']['original_answer'] or
                (expansion and pre['paths']) or (not expansion and not pre['paths'])):
            errors.append('wrong or premature pre-edit conclusion')
        pre_ok = not errors
        if post['answer']!=lookup[k]['reasoning_answer'] or not post['paths'] or post['answer']==pre['answer']:
            errors.append('wrong or unchanged post-edit conclusion')
        if shape['verdict']!='confirmed':
            errors.append('minimal proof has the wrong reasoning type')
        if base['proofs'] != [sorted(old)]:
            errors.append('full chain does not require exactly its stated premises and rule')
        if len(post['proofs'])!=1 or any(k not in proof for proof in post['proofs']):
            errors.append('missing, ambiguous or edit-independent justification')
        if any(solved[signature(after,set(after)-{k}),expr] for expr in exprs):
            errors.append('a conclusion survives removal of the edit')
        def show(result):
            if not result['paths']:
                return 'With the selected link missing, none of the encoded outcomes follows.'
            return f"{result['intermediate']} → {result['answer']}"
        lines = ['consistent: pass (All encoded worlds and their subsets are consistent.)',
                 f"pre: {'pass' if pre_ok else 'fail'} ({show(pre)})",
                 f"post_determinate: {'fail' if errors else 'pass'} ({show(post)})"]
        for desc, data in [('before',pre),('after',post)]:
            for proof in data['proofs']:
                msg = ' + '.join(n.replace('_',' ') for n in proof)
                lines.append(f'justification: pass ({desc.capitalize()} edit, minimal support is {msg}.)')
        lines.append(f"shape: {'pass' if shape['verdict']=='confirmed' else 'fail'} (The complete derivation is checked for {label}.)")
        lines.extend(f'error: fail ({text})' for text in errors)
        items = []
        for name in old:
            e = lookup[name]
            if expansion:
                text = e['explanation']
            else:
                text = e['direct']['prompt']+' '+binding['links']['revision'][name][0]
            items.append(dict(role='given' if expansion else 'bridge', axiom=text))
        just = dict(verdict=shape['verdict'], label=label,
                    phase='post' if expansion else 'pre', capped=False,
                    why='The formal proof checks the encoded links. The final interpretation uses the reviewed background.',
                    sets=[dict(items=items, shapes=base['evidence'][0]['shapes'])] if not errors else [])
        arms[k] = dict(status='fail' if errors else 'pass',checker='hermit',lines=lines,just=just,
                       before=pre,after=post,axioms_before=before,axioms_after=after,errors=errors)
    return arms


def atomic(path,obj):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=1)+'\n',encoding='utf8')
    tmp.replace(path)


def publish(records, results, dest):
    # Same lock and file identities as experiments/model_audit/reasoning_audit.py.
    folder = dest/'records'
    folder.mkdir(parents=True,exist_ok=True)
    with (folder/'.audit.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        for r in records:
            rid = r['id']
            p = folder/(rid+'.json')
            data = json.loads(p.read_bytes()) if p.exists() else {}
            identity = fingerprint(r)
            ensure(not data or data.get('record_sha256')==identity, f'{rid} stale model results')
            data['record_sha256'] = identity
            arms = data.setdefault('interventions',{})
            for key,v in results[rid].items():
                arms.setdefault(key,{})['formal'] = {k:v[k] for k in ('status','checker','lines','just')}
            atomic(p,data)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--publish',action='store_true',help='Merge checks into the dashboard results')
    parser.add_argument('--batch',type=int,default=40)
    args=parser.parse_args()
    raw=DATA.read_bytes()
    records=json.loads(raw)
    bindings=json.loads((ROOT/'groundings.json').read_bytes())
    ensure(len(records)==len({r['id'] for r in records})==200,'expected 200 distinct records')
    ensure({r['id'] for r in records}=={f'{p}-{op}' for p in bindings for op in ('revision','expansion')},
           'incomplete formal bindings')
    import build
    ensure(build.build()==records,'records.json differs from the author files')
    for rec in records:
        verify_binding(rec,bindings[rec['pair']])
    solved=solve(records,args.batch)
    results={r['id']:evaluate(r,bindings[r['pair']],solved) for r in records}
    status=Counter(v['status'] for a in results.values() for v in a.values())
    ensure(sum(status.values())==500,'expected 500 interventions')
    ensure(DATA.read_bytes()==raw,'dataset changed during verification')
    report=dict(dataset_sha256=sha256(raw).hexdigest(),records=len(results),interventions=status,
                owl_graphs=len({k for k,_ in solved}),checks=len(solved),results=results)
    REPORTS.mkdir(exist_ok=True,parents=True)
    atomic(REPORTS/'formal_report.json',report)
    if args.publish:
        publish(records,results,REPORTS)
    print(len(results),'records',dict(status),'interventions')
    if status['fail']:
        for rid,arms in results.items():
            for k,v in arms.items():
                if v['errors']:
                    print(rid,k,v['errors'])
        sys.exit(1)


if __name__=='__main__':
    main()
