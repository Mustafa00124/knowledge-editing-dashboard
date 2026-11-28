import os as _os
ROOT = _os.environ.get('KE_ROOT', _os.path.abspath(_os.path.join(_os.path.dirname(__file__), '..', '..', '..')))
import json, os, glob, pandas as pd, numpy as np
D = os.environ.get('HP_REJUDGE_DIR', '/tmp/hp_rejudge')
A = ROOT + '/results/archive/tuning-steps0-3-2026-11-15'
df = pd.read_pickle(f'{D}/runs_v1.pkl')
step = {}
for f in glob.glob(f'{A}/*/sweeps/*/sweep.json'):
    d = json.load(open(f)); step[os.path.basename(os.path.dirname(f))] = d.get('step')
df['step'] = df.sweep.map(step)
df = df[df.step.isin([2, 3])].copy()
M = ['rw','para','gen','xl','prop','spec','div','gram']
G = {"rw": 0.9, "div": 0.8, "gram": 0.9, "spec": 0.7}
for t in ('o','n'):
    df[f'obj_{t}'] = df[[f'{k}_{t}' for k in ['para','gen','xl','prop']]].mean(axis=1)
    df[f'pass_{t}'] = np.logical_and.reduce([df[f'{g}_{t}'] >= v for g, v in G.items()])
df.to_pickle(f'{D}/v1_s23.pkl')
print('runs', len(df), 'passing v3', df.pass_o.sum(), 'v4', df.pass_n.sum())
def best(t):
    p = df[df[f'pass_{t}']]
    idx = p.groupby(['method','model'])[f'obj_{t}'].idxmax()
    return p.loc[idx].set_index(['method','model'])
B = best('n')
def decomp(tab):  # two-way, one value per cell: method, model, residual (= interaction)
    y = tab.values; g = np.nanmean(y)
    ss_m = y.shape[1] * np.nansum((np.nanmean(y, 1) - g) ** 2)
    ss_d = y.shape[0] * np.nansum((np.nanmean(y, 0) - g) ** 2)
    ss_t = np.nansum((y - g) ** 2)
    return {'method': round(100*ss_m/ss_t), 'model': round(100*ss_d/ss_t), 'method x model': round(100*(ss_t-ss_m-ss_d)/ss_t)}
pd.set_option('display.width', 250)
out = {}
for k in ['obj'] + M:
    col = f'{k}_n'
    tab = B[col].unstack('model')
    out[k] = decomp(tab)
print('share of variance across the 36 method x model cells (best passing run, corrected scores), %')
print(pd.DataFrame(out).T.to_string())
print('\nbest passing objective, corrected (v3 in brackets)')
B3 = best('o')
t = (100*B['obj_n']).round(0).unstack('model'); t3 = (100*B3['obj_o']).round(0).unstack('model')
print(t.astype('Int64').astype(str).where(t.notna(), '-') + ' (' + t3.astype('Int64').astype(str).where(t3.notna(), '-') + ')')
print('\nmethod means', (100*t.mean(1)).round(0).to_dict() if False else t.mean(1).round(1).to_dict())
print('model means', t.mean(0).round(1).to_dict())
