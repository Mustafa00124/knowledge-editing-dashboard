"""Read-only Sid 1 retraction audit on the frozen combined comparison."""
import json
import sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from combined import runs, BASE, EDITORS, EDITS

def binary(s):
    s = str(s).strip().lower().strip(' .!?"*')
    return s if s in ('yes','no') else 'other'

def read(p):
    sample=json.loads(p.read_bytes())
    assert sample['judged'],p
    answer={}
    for r in sample['records']:
        if r['edit_operation']!='replace': continue
        qs=r['queries']
        keep={}
        for k,v in qs.items():
            if v['query_type'] not in ('direct','functional') and v['format']!='yes_no':continue
            keep[k]=[v['query_type'],v['format'],v['question'],v.get('expected'),v['response'],v['score'],v.get('overwritten_by_codex',False),v.get('raw'),v['query_signature']]
        answer[r['record_id']]=keep
    return answer

def extract(folder):
    folder.mkdir(mode=0o700,exist_ok=True)
    with ThreadPoolExecutor(14) as pool:
        for name in runs():
            path=BASE/'runs'/name
            s=json.loads((path/'summary.json').read_bytes())
            edit='combined' if '_editq-combined_' in name else s['sids_edit_formats'][0]
            dest=folder/(s['model']+'_'+s['method']+'_'+edit+'.json')
            if dest.exists():continue
            paths=[path/'samples'/f'sid_step_{i:06}.json' for i in range(s['num_steps']+1)]
            before=read(paths[0])
            after={}
            for rows in pool.map(read,paths[1:]):
                assert not set(after)&set(rows)
                after.update(rows)
            assert set(before)==set(after)
            dest.write_text(json.dumps([before,after]))
            print(dest.name,len(before),flush=True)

if __name__=='__main__' and sys.argv[1]=='extract':
    extract(Path(sys.argv[2]))

from combined import MODELS
from collections import defaultdict
from statistics import mean

def questions(row):
    return {v[1]:v for v in row.values() if v[0]=='direct' and
            (v[1]!='yes_no' or v[3]['new_answer'].lower()=='yes')} | {'old':row['functional']}

def audit(folder):
    data=[]
    for model in MODELS:
        files={(m,e):json.loads((folder/f'{model}_{m}_{e}.json').read_bytes())
               for m in EDITORS for e in EDITS}
        control=json.loads((folder/f'{model}_edit_context_default.json').read_bytes())
        for rid in files[EDITORS[0],'open'][0]:
            path=Path(__file__).resolve().parents[2]/'datasets/SidsDataset/records'/rid.split('-')[0]/'replace'/(rid+'.json')
            meta=json.loads(path.read_bytes())
            if meta['revision']=='set': continue
            if not all(len(questions(a[rid]))==4 and
                       all(v[5]==0 and questions(b[rid])[k][5]!=None for k,v in questions(a[rid]).items())
                       for a,b in [control,*files.values()]):continue
            for (m,e),(a,b) in files.items():
                pre,q=questions(a[rid]),questions(b[rid])
                assert all(v[2:4]==questions(control[0][rid])[k][2:4] for k,v in q.items())
                old,new=q['old'],q['yes_no']
                assert old[3]['new_answer'].lower()=='no'
                x,y=binary(new[4]),binary(old[4])
                d=dict(rid=rid,model=model,m=m,e=e,box=meta['box'],retract=old[5],new=new[5],
                       both=x==y=='yes',pair=x=='yes' and y=='no',neither=x==y=='no',
                       literal=y=='no',oldYes=y=='yes',other=y=='other',override=old[6],
                       mismatch=y!='other' and (y=='no')!=old[5],response=old[4],
                       baseline=binary(pre['old'][4])=='yes' and binary(pre['yes_no'][4])=='no',
                       learned=q['open'][5]==q['choice'][5]==1)
                for kind in ['unrelated_near','unrelated_far']:
                    responses={k:binary(v[4]) for k,v in a[rid].items() if v[0]==kind}
                    if (sorted(responses.values())==['no','yes'] and
                        all(control[0][rid][k][2]==a[rid][k][2] and
                            binary(control[0][rid][k][4])==initial for k,initial in responses.items())):
                        for k,initial in responses.items():
                            d[kind+'_'+initial]=binary(b[rid][k][4])=='yes'
                data.append(d)
    return data

def report(rows,keys):
    print(len(rows),len({r['rid'] for r in rows}),len({(r['rid'],r['model']) for r in rows}),keys)
    for e in EDITS:
        sub=[r for r in rows if r['e']==e]
        vals=[]
        for key in keys.split():
            groups=defaultdict(list)
            for r in sub:
                if key in r:groups[r['m'],r['rid']].append(r[key])
            vals.append(round(100*mean(mean(v) for v in groups.values()),2))
        print(e,*vals)

if __name__=='__main__' and sys.argv[1]=='audit':
    data=audit(Path(sys.argv[2]))
    report(data,'retract new both pair neither literal oldYes other override mismatch baseline learned')

    for m in EDITORS:report([r for r in data if r['m']==m],'retract both pair')
    # Hold support fixed across every editor and format for sensitivity checks.
    groups=defaultdict(list)
    for r in data:
        groups[r['rid'],r['model']].append(r)
    strict=[g for g in groups.values() if all(r['baseline'] for r in g)]
    report([r for g in strict for r in g],'retract literal both pair')
    for kind in ['unrelated_near','unrelated_far']:
        keys=kind+'_no '+kind+'_yes'
        matched=[r for g in strict if all(kind+'_no' in v for v in g) for r in g]
        report(matched,keys)
        for m in EDITORS:
            print(m)
            report([r for r in matched if r['m']==m],keys)
    for model in MODELS:
        print(model)
        report([r for r in data if r['model']==model],'retract literal both pair')
    print('Conditional on both direct open and choice passing within each arm')
    report([r for r in data if r['learned']], 'both pair')
