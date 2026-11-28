import os as _os
ROOT = _os.environ.get('KE_ROOT', _os.path.abspath(_os.path.join(_os.path.dirname(__file__), '..', '..', '..')))
import sys, os, re, json, glob, pandas as pd, numpy as np
sys.path.insert(0, ROOT + '/dashboard/backend')
import factorial as F
D = os.environ.get('HP_REJUDGE_DIR', '/tmp/hp_rejudge'); A = ROOT + '/results/archive/tuning-steps0-3-2026-11-15'
df = pd.read_pickle(f'{D}/runs_v1.pkl')
G = {"rw": 0.9, "div": 0.8, "gram": 0.9, "spec": 0.7}
for t in ('o','n'):
    df[f'obj_{t}'] = df[[f'{k}_{t}' for k in ['para','gen','xl','prop']]].mean(axis=1)
    df[f'pass_{t}'] = np.logical_and.reduce([df[f'{g}_{t}'] >= v for g, v in G.items()]).astype(float)
RESP = ['obj_n','rw_n','spec_n','pass_n','obj_o','pass_o']
M, LAY = [], []
for f in glob.glob(f'{A}/*/sweeps/*/sweep.json'):
    info = json.load(open(f))
    if info.get('step') != 1: continue
    sw = os.path.basename(os.path.dirname(f)); g = df[df.sweep == sw]
    if g.empty: continue
    me = g.method.iloc[0]; mo = g.model.iloc[0]; fi = info['factorial'][me]; facs = fi['factors']; tl = fi.get('three_level')
    corners, middles, centres = [], [], []
    for _, r in g.iterrows():
        m = re.search(r'_f2[a-z]\d+-([LMH]+)$', r.run)
        if not m: continue
        coded = {fa: {'L': -1, 'H': 1, 'M': 0}[c] for fa, c in zip(facs, m.group(1))}
        d = dict(coded=coded, **{k: (None if pd.isna(r[k]) else float(r[k])) for k in RESP})
        zeros = sum(v == 0 for v in coded.values())
        if '_f2c' in r.run: centres.append(d)
        elif zeros == 0: corners.append(d)
        elif tl and zeros == 1 and coded[tl] == 0: middles.append(d)
    for resp in RESP:
        a = F.analyse(facs, corners, centres, resp)
        if tl: F.add_middle(a, tl, middles, resp)
        for x in a['main']:
            lv = fi['levels'][x['factor']]
            M.append(dict(method=me, model=mo, resp=resp, factor=x['factor'], eff=x['effect'], v=x['verdict'],
                          lo=json.dumps(lv['low']), hi=json.dumps(lv['high']), mid=json.dumps(lv.get('middle')),
                          lo_mean=x['low_mean'], hi_mean=x['high_mean'], mid_mean=x.get('middle_mean'), ncorner=len(corners)))
M = pd.DataFrame(M); M.to_pickle(f'{D}/fact_v1.pkl')
print('pairs', M.groupby(['method','model']).ngroups, 'corner runs per pair', M.ncorner.min(), '-', M.ncorner.max())
