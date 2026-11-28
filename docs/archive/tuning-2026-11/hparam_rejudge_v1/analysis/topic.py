import os as _os
ROOT = _os.environ.get('KE_ROOT', _os.path.abspath(_os.path.join(_os.path.dirname(__file__), '..', '..', '..')))
import os, pandas as pd, numpy as np
D = os.environ.get('HP_REJUDGE_DIR', '/tmp/hp_rejudge')
df = pd.read_pickle(f'{D}/v1_s23.pkl'); P = pd.read_pickle(f'{D}/perrec_v1.pkl')
p = df[df.pass_n]; best = p.loc[p.groupby(['method','model']).obj_n.idxmax(), ['method','model','run']]
X = P.merge(best[['run']], on='run')
print('runs', X.run.nunique(), 'records', X.record.nunique())
X['obj'] = X[['para','gen','xl','prop']].mean(axis=1)
def decomp(y, cols):
    d = X[cols + [y]].dropna(); g = d[y].mean(); sst = ((d[y]-g)**2).sum(); out = {}
    for c in ['method','model','topic']:
        m = d.groupby(c)[y].transform('mean'); out[c] = ((m-g)**2).sum()/sst
    rec = d.groupby('record')[y].transform('mean'); top = d.groupby('topic')[y].transform('mean')
    out['record within topic'] = ((rec-top)**2).sum()/sst
    out['interactions + noise'] = 1 - sum(out.values())
    return {k: round(100*v) for k, v in out.items()}
pd.set_option('display.width', 250)
print('share of variance in per-record scores (36 best configs x 40 records), %')
print(pd.DataFrame({y: decomp(y, ['method','model','topic','record']) for y in ['rw','para','gen','xl','prop','spec','obj']}).T.to_string())
print('\nmean per topic (x100)')
t = (100*X.groupby('topic')[['rw','para','gen','xl','prop','spec','obj']].mean()).round(0)
print(t.sort_values('obj').to_string())
print('\nworst records by rewrite (mean over the 36 configs)')
print((100*X.groupby('record')[['rw','para','gen']].mean()).round(0).sort_values('rw').head(6).to_string())
