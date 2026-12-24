"""Read saved ABox modality samples and count literal Yes and No transitions."""
import csv
import json
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / 'results'
OUT = BASE / 'investigations/yes_bias'


def answer(q):
    value = q['response'].strip().casefold()
    return value if value in ('yes', 'no') else 'other'


def audit(job):
    name, info = job
    folder = BASE / 'main/run_experiment/runs' / name
    def read(step):
        data = json.loads((folder / 'samples' / f'sid_step_{step:06d}.json').read_bytes())
        assert data['step'] == step
        return data['records']
    pre = {r['record_id']: r['queries'] for r in read(0)}
    assert len(pre) == 80
    seen = set()
    counts = {'near': Counter(), 'far': Counter()}
    baseline = {}
    for step in range(1,81):
        record, = read(step)
        rid = record['record_id']
        assert rid in pre and rid not in seen
        seen.add(rid)
        for key, q in record['queries'].items():
            match = re.match('unrelated_(near|far)',key)
            if not match or q['format'] != 'yes_no':
                continue
            old = pre[rid][key]
            assert old['question'] == q['question']
            before, after = answer(old), answer(q)
            baseline[rid,key] = (old['question'], before)
            counts[match[1]][before+'_'+after] += 1
    return info, counts, baseline


def main():
    plan = json.loads((BASE/'investigations/question_modality/revision/abox/plan.json').read_text())
    assert len(plan) == 45
    refs, rows = {}, []
    with ThreadPoolExecutor(10) as pool:
        for job, counts, baseline in pool.map(audit,plan.items()):
            method, model = job['pair'].split('|')
            ref = refs.setdefault(model, baseline)
            assert set(ref) == set(baseline)
            for group, c in counts.items():
                rows.append(dict(method=method,model=model,edit=job['format'],group=group,
                                 total=sum(c.values()),pre_differences=sum(ref[k]!=v for k,v in baseline.items()
                                   if k[1].startswith('unrelated_'+group)),**c))
    OUT.mkdir(parents=True,exist_ok=True)
    keys = ['method','model','edit','group','total','pre_differences']
    values = ['yes','no','other']
    with (OUT/'abox_locality.csv').open('w') as f:
        w = csv.DictWriter(f,keys+[a+'_'+b for a in values for b in values],restval=0)
        w.writeheader()
        w.writerows(rows)


if __name__ == '__main__':
    main()
