"""Compare reasoning and locality on saved main and ablation runs. No model calls."""
import csv,json,os,re
from pathlib import Path
from collections import defaultdict
from statistics import mean
ROOT=Path(__file__).resolve().parents[3]
RESULT=ROOT/'results'
OUT=RESULT/'investigations/yes_bias'
HP=ROOT/'docs/hparam_tuning_llama'
CACHE=os.environ.get('PROP_CACHE')
def norm(v):
    return re.sub(r'^(the|an|a) ', '',str(v).strip(' .').lower())
def words(v):
    return set(re.findall(r'\w+',norm(v)))-set('and or with to in a an the for of by from is are'.split())
def load(p,n):
    if CACHE and (Path(CACHE)/p.name).exists():
        return json.loads((Path(CACHE)/p.name).read_bytes())
    def records(i):
        return json.loads((p/'samples'/f'sid_step_{i:06d}.json').read_bytes())['records']
    return records(0),[r for i in range(1,n+1) for r in records(i)]
def score(p,n,fmt,group,method,model):
    a,b=load(p,n)
    base={r['record_id']:r['queries'] for r in a}
    assert len(base)==len(b)==len({r['record_id'] for r in b})==n
    for r in b:
        rid=r['record_id']
        qs=r['queries']
        pre=base[rid]
        assert set(pre)==set(qs)
        def gold(q):return norm(q['expected']['new_answer'])
        if group=='pilot' and r['box']=='rbox' and fmt=='open':
            edit=dict(next(q for k,q in qs.items() if k.startswith('direct') and q['format']=='choice'),format='open')
        else:
            edit=qs['direct'] if fmt=='default' else next(q for k,q in qs.items() if k.startswith('direct') and q['format']==fmt)
        target=gold(edit)
        if fmt=='yes_no':assert target=='yes'
        d=defaultdict(list)
        pairs=defaultdict(dict)
        for k,q in qs.items():
            z=pre[k]
            assert z['query_signature']==q['query_signature']
            kind=k.split('[')[0]
            s=q['score']
            if kind.startswith('unrelated'):
                if s is not None:d['loc'].append(s)
                continue
            if kind not in ['derived','propositional','related'] or q['expected']['rule']!='new':continue
            g=gold(q)
            if kind=='derived' and q['format']=='yes_no':
                pairs[k.split('@')[0]][g]=(z['score'],s)
            if z['score']!=0 or s is None:continue
            if kind=='propositional':
                d['prop'].append(s)
                d['prop_'+g].append(s)
            else:
                d['dl'].append(s)
                if q['format']=='yes_no':
                    d[g].append(s)
                elif g==target:d['match'].append(s)
                else:
                    d['different'].append(s)
                    d[q['format']].append(s)
                    if not words(g)&words(target):d['disjoint'].append(s)
        for pair in pairs.values():
            if set(pair)=={'yes','no'} and set(x[0] for x in pair.values())=={0} and all(x[1]!=None for x in pair.values()):
                d['both'].append(int(all(x[1] for x in pair.values())))
        yield dict(run=p.name,group=group,method=method,model=model,box=r['box'],rid=rid,edit=edit['format'],
                   **{k:mean(v) for k,v in d.items()})
def jobs():
    steps={j['name']:j for j in map(json.loads,(HP/'step10/launches.jsonl').read_text().splitlines())}
    for sub,g,n in [('question_modality/revision/abox','main',80),('yes_bias','pilot',9)]:
        for name,j in json.loads((RESULT/'investigations'/sub/'plan.json').read_text()).items():
            yield RESULT/'main/run_experiment/runs'/name,n,j['format'],g,*j['pair'].split('|')
    for name,j in steps.items():
        yield RESULT/'main/run_experiment/runs'/name,60,'default','hp10' if j['arm']=='A-main' else 'alt10',j['method'],j['model']
    for r in json.loads((RESULT/'main/run_experiment/manifest.json').read_text()):
        if r['split']=='test_abox_base' and r['ds_size']==60:
            yield RESULT/'main/run_experiment/runs'/r['run'],60,'default','hp678',r['method'],r['model']
    for p in RESULT.glob('investigations/*/sweeps/20261222-1[67]*/runs/*/summary.json'):
        if not json.loads((p.parents[2]/'sweep.json').read_bytes())['label'].startswith('ABox step 9'):continue
        j=json.loads(p.read_bytes())
        if j['split']=='dev_abox_revision' and j['ds_size']==40:
            yield p.parent,40,'default','dev9',j['method'],j['model']
if __name__=='__main__':
    rows=[]
    for job in jobs():
        rows.extend(score(*job))
    with (OUT/'propagation.csv').open('w') as f:
        writer=csv.DictWriter(f,fieldnames=sorted(set().union(*(r.keys() for r in rows))))
        writer.writeheader()
        writer.writerows(rows)
