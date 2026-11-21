import os as _os
ROOT = _os.environ.get('KE_ROOT', _os.path.abspath(_os.path.join(_os.path.dirname(__file__), '..', '..', '..')))
import json, os, pandas as pd, numpy as np
D = os.environ.get('HP_REJUDGE_DIR', '/tmp/hp_rejudge')
df = pd.read_pickle(f'{D}/v1_s23.pkl'); R = pd.read_pickle(f'{D}/replay.pkl')
state = json.load(open(ROOT + '/docs/hparam_step3/state.json'))
rows = []
for p in state['picks']:
    s = p['setting']; mo = p['model'].split('-')[0]
    sub = df[df.sweep.isin(p['sweeps'])]
    pts = []
    for _, r in sub.iterrows():
        ov = json.loads(r.overrides)
        if s not in ov: continue
        v = ov[s]; c = float(np.mean(v)) if isinstance(v, list) else (float(v) if isinstance(v,(int,float)) else v)
        pts.append((c, r.obj_n, bool(r.pass_n)))
    num = [x for x in pts if isinstance(x[0], float)]
    if len(num) < 3: continue
    num.sort(); ok = [x for x in num if x[2]]
    rr = R[(R.method == p['method']) & (R.model == mo) & (R.setting == s) & (R['round'] == p['round'])].iloc[0]
    v4 = json.loads(rr.v4); c4 = float(np.mean(v4)) if isinstance(v4, list) else float(v4)
    vals = [x[0] for x in num]
    pos = 'none pass' if not ok else ('low edge' if c4 <= vals[0] else 'high edge' if c4 >= vals[-1] else 'interior')
    # direction among passing: correlation of objective with log-value (rank)
    if len(ok) >= 3:
        rk = pd.Series([x[0] for x in ok]).rank(); ob = pd.Series([x[1] for x in ok]); rho = rk.corr(ob)
    else: rho = np.nan
    fam = 'where' if 'layer' in s else 'signal' if ('nll' in s or s in ('constraint','completion_weight')) else 'strength'
    rows.append(dict(method=p['method'], model=mo, setting=s, fam=fam, npass=len(ok), ntried=len(num),
                     spread=round(100*(max(x[1] for x in ok)-min(x[1] for x in ok)),1) if len(ok)>1 else np.nan,
                     pick_pos=pos, rho=round(rho,2) if rho==rho else np.nan,
                     pass_lo=sum(1 for x in num[:len(num)//2] if x[2]), pass_hi=sum(1 for x in num[len(num)//2:] if x[2])))
T = pd.DataFrame(rows); T.to_pickle(f'{D}/sens.pkl')
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 200)
agg = T.groupby(['method','setting']).agg(models=('model','size'), spread=('spread','mean'), npass=('npass','mean'),
        edge=('pick_pos', lambda x: ', '.join(f"{k}:{v}" for k,v in x.value_counts().items())),
        rho=('rho','mean'), pass_lo=('pass_lo','sum'), pass_hi=('pass_hi','sum')).round(2)
print(agg.to_string())
print('\nby family, mean objective spread across passing values:', T.groupby('fam').spread.mean().round(1).to_dict())
