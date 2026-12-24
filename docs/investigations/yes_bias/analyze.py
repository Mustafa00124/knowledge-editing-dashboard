"""Pair identical prompts within completed runs and summarize literal answer reuse."""
import csv
import json
import re
from collections import defaultdict, Counter
from pathlib import Path

OUT = Path(__file__).resolve().parents[3]/'results/investigations/yes_bias'


def norm(s):
    return re.sub(r'^(a|an|the) ', '', ' '.join(s.casefold().split()).strip(' .!"\''))


def pairs(directory, spec):
    samples = directory/'samples'
    before = json.loads((samples/'cue_000000.json').read_text())
    index = {q['prompt']: q for q in before['rows']}
    assert len(index)==252
    seen = set()
    for i in range(1,10):
        post = json.loads((samples/f'cue_{i:06d}.json').read_text())
        rid, = post['ids']
        assert rid not in seen and len(post['rows'])==108
        seen.add(rid)
        target, = [q['gold'] for q in post['rows'] if q['kind']=='direct' and q['format']=='open']
        for q in post['rows']:
            old = index[q['prompt']]
            assert all(old[k]==q[k] for k in q if k not in ('answer','raw'))
            a,b = norm(old['answer']),norm(q['answer'])
            gold = norm(q['gold'])
            group = q['kind']
            if group=='stable':
                group = ('same_cue' if q['record']==rid else
                         'same_topic' if rid.split('-')[0]==q['record'].split('-')[0] else 'other_topics')
            binary = q['format']=='yes_no'
            attractor = 'yes' if binary else norm(target)
            yield dict(pair=spec['pair'],edit=spec['format'],record=rid,probe=q['format'],group=group,
                       source=q['record'],item=q.get('pair',''),prompt=q['prompt'],gold=q['gold'],
                       before=old['answer'],after=q['answer'],attractor=attractor,
                       pre=int(a==attractor),post=int(b==attractor),delta=int(b==attractor)-int(a==attractor),
                       pre_gold=int(a==gold),post_gold=int(b==gold),
                       correct_no=int(binary and gold==a=='no'),
                       no_to_yes=int(binary and gold==a=='no' and b=='yes'),
                       yes_to_no=int(binary and a=='yes' and b=='no'),
                       other_pre=int(binary and a not in ('yes','no')),
                       other_post=int(binary and b not in ('yes','no')))
    assert seen==set(before['ids'])


def write(name, rows):
    with (OUT/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    totals = defaultdict(Counter)
    rows = []
    plan = json.loads((OUT/'plan.json').read_text())
    done = 0
    for name, spec in plan.items():
        folder = OUT/({'yes_no':'Yes-No','choice':'MCQ','open':'Open'}[spec['format']])/name
        if not (folder/'summary.json').exists():
            continue
        rows.extend(pairs(folder,spec))
        done += 1
    print(f'{done}/{len(plan)} complete')
    if not rows:
        return
    keys = ['pair','edit','record','probe','group']
    for row in rows:
        c=totals[tuple(row[k] for k in keys)]
        c['n']+=1
        c.update({k:v for k,v in row.items() if isinstance(v,int) and k!='item'})
    write('paired.csv', rows)
    report=[]
    for key,c in totals.items():
        group=key[-1]
        controls = (['control'] if group=='cue' else
                    ['same_topic','other_topics'] if group=='same_cue' and key[-2]=='yes_no' else [])
        result = dict(zip(keys,key), **c)
        result['shift_pp']=100*c['delta']/c['n']
        for alt in ['control','same_topic','other_topics']:
            diff=''
            if alt in controls:
                ref=totals[(*key[:-1],alt)]
                diff=result['shift_pp']-100*ref['delta']/ref['n']
            result['excess_vs_'+alt+'_pp']=diff
        report.append(result)
    write('by_edit.csv',report)


if __name__=='__main__':
    main()
