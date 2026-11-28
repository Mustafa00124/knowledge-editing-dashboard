import os as _os
ROOT = _os.environ.get('KE_ROOT', _os.path.abspath(_os.path.join(_os.path.dirname(__file__), '..', '..', '..')))
import json, math, statistics as st, pandas as pd, os
D = os.environ.get('HP_REJUDGE_DIR', '/tmp/hp_rejudge')
df = pd.read_pickle(f'{D}/runs_v1.pkl')
state = json.load(open(ROOT + '/docs/hparam_step3/state.json'))
GATES = {"rw": 0.9, "div": 0.8, "gram": 0.9, "spec": 0.7}; TIE = 0.03; OBJ = ["para", "gen", "xl", "prop"]
def distance(a, b):
    if isinstance(a, list): return abs(a[0] - b[0])
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and a > 0 and b > 0: return abs(math.log(a / b))
    return 0 if a == b else 1
def pick(C, cur):
    sc = []
    for k, met in C.items():
        sc.append(dict(value=json.loads(k), obj=st.mean(met[x] for x in OBJ), fails=[g for g, t in GATES.items() if met[g] < t], met=met))
    ok = [c for c in sc if not c['fails']]
    if not ok: return None, None
    best = max(c['obj'] for c in ok)
    near = [c for c in ok if c['obj'] >= best - TIE]
    ch = min(near, key=lambda c: (distance(c['value'], cur), -c['obj']))
    return ch['value'], ch
rows = []
for p in state['picks']:
    sub = df[df.sweep.isin(p['sweeps'])]
    for tag in ('o', 'n'):
        C = {}
        for _, r in sub.iterrows():
            ov = json.loads(r.overrides)
            if p['setting'] not in ov: continue
            met = {k: r[f'{k}_{tag}'] for k in ['rw','para','gen','xl','prop','div','gram','spec']}
            if any(v is None or (isinstance(v, float) and math.isnan(v)) for v in met.values()): continue
            C[json.dumps(ov[p['setting']])] = met
        v, ch = pick(C, p['was'])
        p[f'pick_{tag}'] = v if v is not None else p['was']
        p[f'obj_{tag}'] = ch['obj'] if ch else None
        p[f'n_{tag}'] = len(C)
        p[f'npass_{tag}'] = sum(1 for m in C.values() if all(m[g] >= t for g, t in GATES.items()))
    rows.append(dict(method=p['method'], model=p['model'].split('-')[0], round=p['round'], setting=p['setting'],
                     was=json.dumps(p['was']), recorded=json.dumps(p['now']), v3=json.dumps(p['pick_o']), v4=json.dumps(p['pick_n']),
                     n=p['n_n'], npass3=p['npass_o'], npass4=p['npass_n'],
                     obj3=None if p['obj_o'] is None else round(100*p['obj_o'],1), obj4=None if p['obj_n'] is None else round(100*p['obj_n'],1)))
R = pd.DataFrame(rows); R.to_pickle(f'{D}/replay.pkl')
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 300); pd.set_option('display.max_colwidth', 28)
print('decisions', len(R), '| v3 replay reproduces recorded pick:', (R.v3 == R.recorded).sum(), '| v4 differs from recorded:', (R.v4 != R.recorded).sum())
print(R[R.v3 != R.recorded][['method','model','round','setting','recorded','v3','n']].to_string())
print('--- decisions that change with the corrected judge')
print(R[(R.v4 != R.v3)][['method','model','round','setting','was','v3','v4','npass3','npass4','obj3','obj4']].to_string())
