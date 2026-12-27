"""Belief-set revision. Keep the same model and record for paired diagnostics."""
import numpy as np
import pandas as pd

from analysis import label
from modalities import average_directions, general, measures, pack_rows
from peak import FIXED, FORMATS, METHODS, buckets, prepare

QUESTIONS = {
    'methods': 'How well does each method revise the belief set compared with in-context gold editing?',
    'models': 'Does the advantage hold across models?',
    'types': 'Which premise questions do methods answer most consistently?',
    'direction': 'Is it easier to revise the first premise or the second?',
    'consistent': 'How often does the same edit get the entire set of premise questions right?',
    'bias': 'Do models favor Yes when the revised answer should be No?',
}
AXES = ('model','topic')
IDS = ['rid','model']


def bundle(frame, keys):
    """Keep complete sets, requiring every eligible direction for full credit."""
    subset = frame[frame.base.isin(keys)]
    complete = subset.groupby(IDS, observed=True).base.transform('nunique').eq(len(keys))
    paired = subset[complete].copy()
    cols = list(METHODS) + ['context','known']
    paired[cols] = paired.groupby(IDS+['base'], observed=True)[cols].transform('min')
    return paired.drop_duplicates(IDS+['base'])


def polarity(raw, trained):
    # Keep existing evaluation-target answers for this diagnostic only. A
    # question-level pre-target filter would select the bias being measured.
    x = raw[raw.inference.eq('premise') & raw.fmt.eq('yes_no') & raw.form.ne('joint')]
    x = x.merge(trained[IDS].drop_duplicates(), on=IDS, validate='many_to_one')
    x['base'] = x.key.str.split('@').str[0]
    keys = IDS+['base']
    x = x[x.groupby(keys, observed=True).post.transform('count').eq(2*len(METHODS))]
    if not x.groupby(keys+['method'], observed=True).positive.sum().eq(1).all():
        raise ValueError('Expected one Yes and one No target per matched question')

    def rate(t, col):
        no, yes = [t[t.positive.eq(v)].set_index(keys)[col] for v in (0,1)]
        def pct(series):
            return round(100 * float(series.mean()), 5)
        # ORIGINAL means Yes on a No target and No on a Yes target.
        return [pct(no.eq('ORIGINAL')), pct(yes.eq('ORIGINAL')),
                pct(no.eq('ORIGINAL') & yes.eq('NEW')),
                pct(no.eq('NEW') & yes.eq('NEW')), len(no)]

    def summary(f):
        one = f[f.method.eq(METHODS[0])]
        return {**{label(m):rate(t,'label') for m,t in buckets(f,'method')},
                'Pre-edit':rate(one,'prelabel'), 'In-context':rate(one,'goldlabel')}

    return {'All':summary(x), **{label(k):summary(t) for axis in AXES for k,t in buckets(x,axis)}}


def cell(frame, fmt):
    eligible = pack_rows(frame[frame.fmt.eq(fmt) | frame.qtype.isin(FIXED)])
    all_rows = average_directions(eligible)
    result = general(all_rows, AXES)
    dl = all_rows[all_rows.inference.eq('premise')]
    names = ('joint','second','first','forward')
    for i,name in enumerate(names):
        result[name] = measures(dl[dl.base.eq(f'derived[{i}]')], AXES)
    result['conditional'] = measures(dl[dl.form.eq('conditional')], AXES)
    raw = eligible[eligible.inference.eq('premise')]
    for key, indices in [('paired',[1,2]), ('complete',[0,1,2,3]), ('openSet',[1,3])]:
        if key == 'openSet' and fmt != 'open':
            continue
        matched = bundle(raw, [f'derived[{i}]' for i in indices])
        if matched.empty:
            continue
        strict = matched.copy()
        cols = list(METHODS) + ['context','known']
        strict[cols] = strict.groupby(IDS, observed=True)[cols].transform('min')
        result[key] = measures(strict.drop_duplicates(IDS), AXES)
        if key == 'paired':
            for i in indices:
                result['paired-'+names[i]] = measures(matched[matched.base.eq(f'derived[{i}]')], AXES)
    return result


def belief_section(d):
    raw = d[d.subtype.eq('set')]
    if raw.rid.nunique() != 20 or not raw.op.eq('replace').all():
        raise ValueError('Recheck belief-set scope')
    keys = ['rid','model','method','key','edit']
    eligible = prepare(raw).merge(raw[keys+['known']], on=keys, validate='one_to_one')
    eligible.known = eligible.known.astype(float)
    cells, bias = {}, {}
    for e, t in buckets(eligible,'edit'):
        bias[e] = polarity(raw[raw.edit.eq(e)], t[t.trained.eq(1)])
        for f in FORMATS:
            cells[e+'-'+f] = cell(t, f)
    cards = [dict(id='belief-'+k, question=v) for k,v in QUESTIONS.items()]
    return dict(id='belief', name='Belief set revision', cards=cards, cells=cells, bias=bias)
