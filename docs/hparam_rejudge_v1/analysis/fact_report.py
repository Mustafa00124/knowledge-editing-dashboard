import os as _os
ROOT = _os.environ.get('KE_ROOT', _os.path.abspath(_os.path.join(_os.path.dirname(__file__), '..', '..', '..')))
import os, json, pandas as pd, numpy as np
D = os.environ.get('HP_REJUDGE_DIR', '/tmp/hp_rejudge'); M = pd.read_pickle(f'{D}/fact_v1.pkl')
pd.set_option('display.width', 260); pd.set_option('display.max_rows', 300); pd.set_option('display.max_colwidth', 40)
o = M[M.resp == 'obj_n'].copy()
o['cell'] = o.apply(lambda r: '' if pd.isna(r.eff) else f"{100*r.eff:+.0f}{ {'strong':'**','active':'*'}.get(r.v,'') }", axis=1)
t = o.pivot_table(index=['method','factor'], columns='model', values='cell', aggfunc='first')
lv = o.groupby(['method','factor']).agg(low=('lo','first'), high=('hi','first'))
# summary per method x factor
def agg(g):
    e = 100*g.eff
    sig = g.v.isin(['active','strong'])
    up = ((e > 1.5) & sig).sum(); dn = ((e < -1.5) & sig).sum()
    call = 'HIGH' if up >= 3 and dn == 0 else 'LOW' if dn >= 3 and up == 0 else 'inert' if (e.abs() < 1.5).all() or not sig.any() else 'model-dependent'
    return pd.Series(dict(mean_abs=round(e.abs().mean(),1), high_wins=up, low_wins=dn, call=call))
s = o.groupby(['method','factor']).apply(agg)
# effect on gate pass and rewrite/spec to explain
for r, nm in (('pass_n','d_pass'), ('rw_n','d_rw'), ('spec_n','d_spec')):
    s[nm] = (100*M[M.resp == r].groupby(['method','factor']).eff.mean()).round(0)
s['obj_v3'] = (100*M[M.resp == 'obj_o'].groupby(['method','factor']).eff.apply(lambda x: x.abs().mean())).round(1)
out = lv.join(s).join(t)
out = out.sort_values(['method','mean_abs'], ascending=[True, False])
print(out.to_string())
out.to_pickle(f'{D}/fact_summary.pkl')
print('\ncalls:', s.call.value_counts().to_dict())
# layer three levels
ly = M[(M.resp == 'obj_n') & M.mid_mean.notna()].copy()
ly['best'] = ly.apply(lambda r: ['low','middle','high'][int(np.nanargmax([r.lo_mean, r.mid_mean, r.hi_mean]))], axis=1)
ly['lmh'] = ly.apply(lambda r: f"{100*r.lo_mean:.0f}/{100*r.mid_mean:.0f}/{100*r.hi_mean:.0f}", axis=1)
print('\nthree-level layer factor: objective at low/middle/high (corrected), best level')
print(ly.pivot_table(index=['method','factor','lo','mid','hi'], columns='model', values='lmh', aggfunc='first').to_string())
print(ly.pivot_table(index=['method'], columns='model', values='best', aggfunc='first').to_string())
p = M[(M.resp == 'pass_n') & M.mid_mean.notna()].copy()
p['lmh'] = p.apply(lambda r: f"{100*r.lo_mean:.0f}/{100*r.mid_mean:.0f}/{100*r.hi_mean:.0f}", axis=1)
print('\ngate pass rate % at low/middle/high layer')
print(p.pivot_table(index=['method'], columns='model', values='lmh', aggfunc='first').to_string())
