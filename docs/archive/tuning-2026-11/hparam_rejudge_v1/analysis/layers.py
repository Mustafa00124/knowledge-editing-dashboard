import os as _os
ROOT = _os.environ.get('KE_ROOT', _os.path.abspath(_os.path.join(_os.path.dirname(__file__), '..', '..', '..')))
import json, os, pandas as pd, numpy as np
D = os.environ.get('HP_REJUDGE_DIR', '/tmp/hp_rejudge')
df = pd.read_pickle(f'{D}/v1_s23.pkl'); R = pd.read_pickle(f'{D}/replay.pkl')
state = json.load(open(ROOT + '/docs/hparam_step3/state.json'))
DEPTH = {'qwen3': 36, 'olmo': 32, 'llama': 32, 'mistral': 32}
G = {"rw": 0.9, "div": 0.8, "gram": 0.9, "spec": 0.7}
rows = []
for p in state['picks']:
    s = p['setting']
    if 'layer' not in s or s == 'midlayers': continue
    mo = p['model'].split('-')[0]
    sub = df[df.sweep.isin(p['sweeps'])]
    pts = []
    for _, r in sub.iterrows():
        ov = json.loads(r.overrides)
        if s not in ov: continue
        v = ov[s]; c = float(np.mean(v)) if isinstance(v, list) else float(v)
        pts.append((c, r.obj_n, bool(r.pass_n), r.rw_n, r.spec_n))
    if not pts: continue
    pts.sort()
    rr = R[(R.method == p['method']) & (R.model == mo) & (R.setting == s) & (R['round'] == p['round'])].iloc[0]
    v4 = json.loads(rr.v4); c4 = float(np.mean(v4)) if isinstance(v4, list) else float(v4)
    frac = c4 / DEPTH[mo]
    ok = [x for x in pts if x[2]]
    rows.append(dict(method=p['method'], model=mo, setting=s, tried=f"{pts[0][0]:.0f}-{pts[-1][0]:.0f}",
                     pick_v4=rr.v4, centre=round(c4,1), depth_frac=round(frac,2),
                     band='low' if frac < 1/3 else 'high' if frac > 2/3 else 'middle',
                     npass=f"{len(ok)}/{len(pts)}", pass_range=f"{ok[0][0]:.0f}-{ok[-1][0]:.0f}" if ok else '-',
                     obj_spread=round(100*(max(x[1] for x in ok)-min(x[1] for x in ok)),1) if len(ok) > 1 else None))
T = pd.DataFrame(rows)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 30)
print(T.sort_values(['method','model']).to_string(index=False))
print(pd.crosstab(T.method, T.band))
