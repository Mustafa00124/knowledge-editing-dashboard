import os as _os
ROOT = _os.environ.get('KE_ROOT', _os.path.abspath(_os.path.join(_os.path.dirname(__file__), '..', '..', '..')))
import json, glob, os, pandas as pd
R = ROOT + '/results'
def first_row(p):
    with open(p) as f: return json.loads(f.readline())
def scores(summ, base):
    pct = lambda v: None if v is None else v / 100
    sid = summ['evaluations']['sid']['metrics']
    sc = lambda k: pct((sid.get(k) or {}).get('score'))
    fl, bf = summ.get('fluency'), (base or {}).get('fluency')
    wf = (sid.get('well_formed') or {}).get('score')
    bwf = ((((base or {}).get('evaluations') or {}).get('sid') or {}).get('metrics') or {}).get('well_formed', {}).get('score')
    det = (sid.get('generalization') or {}).get('determinate') or {}
    gen = pct((det.get('known') or {}).get('score')) if 'known' in det else pct(summ.get('portability'))
    return dict(rw=sc('rewrite'), para=sc('paraphrase'), gen=gen, xl=sc('cross_lingual'), prop=sc('logical_consistency'),
                spec=pct(summ.get('locality')), div=min(fl / bf, 1) if fl is not None and bf else None,
                gram=min(wf / bwf, 1) if wf is not None and bwf else None)
import sys
from concurrent.futures import ThreadPoolExecutor
WHICH = sys.argv[1] if len(sys.argv) > 1 else 'all'
rows = []
dirs = [(d, 'v2') for d in glob.glob(f'{R}/investigations/*/sweeps/20261115-*/runs/*') if os.path.isdir(f'{d}/judge_v3_backup')]
dirs += [(d, 'v1') for d in glob.glob(f'{R}/archive/tuning-steps0-3-2026-11-15/*/sweeps/*/runs/*') if os.path.isdir(f'{d}/judge_v3_backup')]
def one(item):
    d, ver = item
    try:
        new = json.load(open(f'{d}/summary.json')); old = json.load(open(f'{d}/judge_v3_backup/summary.json'))
        nb = first_row(f'{d}/checkpoints.jsonl'); ob = first_row(f'{d}/judge_v3_backup/checkpoints.jsonl')
    except Exception as e:
        return None
    p = d.split('/')
    r = dict(ver=ver, inv=p[-5], sweep=p[-3], run=p[-1], method=new['method'], model=new['model'].split('-')[0],
             overrides=json.dumps(new.get('hparam_overrides') or {}), rubric=(new.get('sid_evaluation') or {}).get('rubric'))
    for tag, s, b in (('n', new, nb), ('o', old, ob)):
        for k, v in scores(s, b).items(): r[f'{k}_{tag}'] = v
    return r
dirs = [x for x in dirs if WHICH in ('all', x[1])]
with ThreadPoolExecutor(32) as ex:
    rows = [r for r in ex.map(one, dirs) if r]
df = pd.DataFrame(rows); df.to_pickle(os.environ.get('HP_REJUDGE_DIR', '/tmp/hp_rejudge') + f'/runs_{WHICH}.pkl')
print(len(df), df.groupby(['ver', 'rubric']).size().to_dict())
