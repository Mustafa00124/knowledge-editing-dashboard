"""Summarize propagation.csv with equal run weights and within-cell HP checks."""
from pathlib import Path
import numpy as np
import pandas as pd

out = Path(__file__).resolve().parents[3]/'results/investigations/yes_bias'
a = pd.read_csv(out/'propagation.csv')
assert not a.duplicated(['run','rid']).any()
a['family'] = np.where(a.method.isin(['ft','loco','lora']), 'finetune','locate')
metrics = ['loc','dl','yes','no','both','match','different','disjoint','open','choice','prop','prop_true','prop_false']
print(a.groupby('group').run.nunique())
tables=[]
for label, df, by in [('main',a[a.group=='main'],['edit']),('hp10',a[a.group=='hp10'],['box']),
                      ('pilot',a[a.group=='pilot'],['edit'])]:
    for unit in ['method','family']:
        keys=by+[unit]
        v=df.groupby(keys+['run'])[metrics].mean()*100
        tables.append(v.groupby(level=keys).mean().reset_index().assign(sample=label))
pd.concat(tables).round(3).to_csv(out/'propagation_summary.csv',index=False)

# Paired family gaps, first matching model and record, then resampling records.
rng=np.random.default_rng(1)
intervals=[]
for source,by in [('main','edit'),('hp10','box')]:
    for value,df in a[a.group==source].groupby(by):
        for m in metrics:
            t=df.groupby(['rid','model','family'])[m].mean().unstack().dropna()
            v=(t.finetune-t.locate).groupby(level=0).mean().values*100
            if len(v)<3:continue
            lo,hi=np.percentile(rng.choice(v,(3000,len(v))).mean(1),[2.5,97.5])
            intervals.append(dict(sample=value,metric=m,n=len(v),gap=v.mean(),low=lo,high=hi))
pd.DataFrame(intervals).to_csv(out/'paired_gaps.csv',index=False)

rows=[]
for label,df in [('dev9',a[a.group=='dev9']),('hp678',a[a.group=='hp678']),
                 ('hp10',a[a.group.isin(['hp10','alt10'])])]:
    scores=df.groupby(['method','model','box','run'])[metrics].mean().round(6)
    for (method,model,box),g in scores.groupby(level=[0,1,2]):
        if len(g)<2 or g['loc'].nunique()<2 or g.different.nunique()<2:continue
        corr=g['loc'].corr(g.different)
        rows.append(dict(sample=label,method=method,model=model,box=box,n=len(g),correlation=corr,
                         loc_range=g['loc'].max()-g['loc'].min(),reason_range=g.different.max()-g.different.min()))
hp=pd.DataFrame(rows)
hp.to_csv(out/'within_hp.csv',index=False)
print(hp.groupby('sample').correlation.agg(['size',lambda v:sum(v < -1e-6),lambda v:sum(v>1e-6)]))
