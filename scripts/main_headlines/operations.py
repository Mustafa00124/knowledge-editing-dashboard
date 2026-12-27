"""Compare expansion and revision on the probes common to both."""
import numpy as np
from peak import prepare, buckets, FORMATS, METHODS, PARTS
from modalities import general, pack_rows, average_directions

CARDS = {
    'overall': 'Is adding knowledge easier than revising existing knowledge?',
    'types': 'Which question types favor expansion and which favor revision?',
    'consistency': 'Which operation gives more consistent scores across groups?',
    'reasoning': 'Does the advantage carry over to DL and propositional reasoning?',
    'context': 'Does the gap change with in-context gold editing?',
}
LEAVES = ('direct','paraphrase','contextual','cross_lingual','derived',
          'propositional','unrelated_near','unrelated_far')


def intervals(cases):
    """Draw a record once per replicate across all methods, formats and questions."""
    rng = np.random.default_rng(1729)
    draws = {}
    for op in ('insert','replace'):
        tables = [cases[c][op] for c in cases]
        ids = sorted(set.union(*(set(t.index) for t in tables)))
        n = len(ids)
        w = rng.multinomial(n, np.full(n,1/n), size=4000).astype(float)
        for c,t in zip(cases,tables):
            x = t.reindex(index=ids, columns=LEAVES).to_numpy()
            means = (w @ np.nan_to_num(x)) / (w @ np.isfinite(x).astype(float))
            v = dict(zip(LEAVES,means.T))
            for k,parts in PARTS.items():
                v[k] = np.mean([v[p] for p in parts if p!='functional'],axis=0)
            if op=='insert':
                draws[c] = v
            else:
                for k in v:
                    draws[c][k] -= v[k]
    out = {}
    for edit in (*FORMATS,'average'):
        for fmt in (*FORMATS,'average'):
            cells = [d for (e,f),d in draws.items() if edit in (e,'average') and fmt in (f,'average')]
            out[edit+'-'+fmt] = {k:np.percentile(np.mean([d[k] for d in cells],axis=0)*100,
                                                   [2.5,97.5]).round(4).tolist() for k in cells[0]}
    return out


def operation_section(d):
    z = prepare(d)
    z = z[z.subtype.ne('set') & z.qtype.ne('functional')].assign(known=0.)
    cells, cases = {}, {}
    for edit, frame in buckets(z, 'edit'):
        for fmt in FORMATS:
            selected = frame[frame.fmt.eq(fmt) | frame.qtype.eq('propositional')]
            probes = average_directions(pack_rows(selected))
            sides = []
            cases[edit,fmt] = {}
            for op in ('insert', 'replace'):
                f = probes[probes.op.eq(op)]
                cases[edit,fmt][op] = f[list(METHODS)].mean(axis=1).groupby(
                    [f.rid,f.qtype],observed=True).mean().unstack()
                scores = general(f, ('model','topic','box'))
                for groups in scores.values():
                    for point in groups.values():
                        point[6] = None
                sides.append(scores)
            cells[edit+'-'+fmt] = sides
    return dict(id='operations', name='Expansion vs revision', cells=cells, intervals=intervals(cases),
                cards=[dict(id='operations-'+metric, metric=metric, question=q)
                       for metric,q in CARDS.items()])
