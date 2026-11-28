import os as _os
ROOT = _os.environ.get('KE_ROOT', _os.path.abspath(_os.path.join(_os.path.dirname(__file__), '..', '..', '..')))
import json, glob, os, sys, statistics as st, pandas as pd
from concurrent.futures import ThreadPoolExecutor
L = '' + os.environ.get('HP_REJUDGE_LISTS', '/tmp/hp_rejudge') + ''
runs = [l.strip() for l in open(f'{L}/v1_runs_all.txt') if l.strip()]
GROUP = {'direct': 'rw', 'paraphrase': 'para', 'cross_lingual': 'xl', 'propositional': 'prop', 'derived': 'gen',
         'unrelated_near': 'spec', 'unrelated_far': 'spec'}
def one(run):
    out = []
    try:
        s = json.load(open(f'{run}/summary.json'))
        for p in sorted(glob.glob(f'{run}/samples/sid_step_*.json')):
            if p.endswith('000000.json'): continue
            d = json.load(open(p))
            for e in d['records']:
                acc = {}
                for k, a in e['queries'].items():
                    g = GROUP.get(k.split('[')[0])
                    if g and a.get('score') is not None: acc.setdefault(g, []).append(a['score'])
                out.append(dict(run=os.path.basename(run), method=s['method'], model=s['model'].split('-')[0],
                                record=e['record_id'], topic=e['record_id'].split('-')[0], box=e.get('box'),
                                **{g: st.mean(v) for g, v in acc.items()}))
    except Exception as ex:
        print('skip', run, ex, file=sys.stderr)
    return out
with ThreadPoolExecutor(32) as ex:
    rows = [r for rs in ex.map(one, runs) for r in rs]
df = pd.DataFrame(rows); df.to_pickle(os.environ.get('HP_REJUDGE_DIR', '/tmp/hp_rejudge') + '/perrec_v1.pkl')
print(len(df), df.run.nunique(), df.record.nunique(), df.topic.value_counts().to_dict())
