"""Compact reviewed results for independent edit and evaluation selectors."""
import base64
import gzip
import json

import numpy as np
import pandas as pd

from analysis import label
from dl_hints import COLS, hint_groups, segment
from peak import (CASE, EDIT, FIXED, FORMATS, METHODS, PARTS, buckets,
                  complete_grid, prepare)

AXES = ('model', 'topic', 'op', 'box')
ALL = 'All'


def groups(frame, axes=AXES):
    yield ALL, frame
    for axis in axes:
        for k, t in buckets(frame, axis):
            yield label(k), t


def pack_rows(frame, methods=METHODS):
    """One row per model and question. Put the eligible editors side by side."""
    keys = ['rid', 'model', 'key']
    post = frame.pivot(index=keys, columns='method', values='post')[list(methods)]
    if post.isna().any().any():
        raise ValueError('Editor coverage differs')
    # Keep the packed column offsets stable, marking absent editors as missing.
    return frame[frame.method.eq(methods[0])].join(post.reindex(columns=METHODS), on=keys)


SCORES = [*METHODS, 'context', 'known']


def average_directions(frame):
    if not frame.duplicated(CASE).any():
        return frame
    frame = frame.copy()
    frame[SCORES] = frame.groupby(CASE, observed=True)[SCORES].transform('mean')
    return frame.drop_duplicates(CASE)


def measures(frame, axes=AXES):
    # Last three fields are records, underlying questions and model-question pairs.
    out = {}
    for key, f in groups(frame, axes):
        if not len(f):
            continue
        ids, rid = pd.factorize(f.rid)
        weights = 100 / (len(rid) * np.bincount(ids)[ids])
        points = np.sum(f[SCORES].to_numpy(dtype=float)*weights[:, None], axis=0).round(5).tolist()
        if not f.op.eq('replace').all():
            points[-1] = None
        out[key] = points + [len(rid), int(f.qid.nunique()), len(f)]
    return out


def merge_metrics(parts, samples):
    data = {}
    for k in samples:
        if all(k in p for p in parts):
            values = np.mean([p[k][:6] for p in parts], axis=0).round(5).tolist()
            data[k] = values + [None] + samples[k][-3:]
    return data


def general(main, axes):
    rows = {k: measures(f, axes) for k, f in buckets(main, 'qtype')}
    for k, f in buckets(main[main.qtype.eq('derived')], 'inference'):
        rows[k] = measures(f, axes)
    for k, members in PARTS.items():
        leaves = {'general': PARTS['invariance']+PARTS['reasoning']}.get(k, members)
        f = main if k == 'overall' else main[main.qtype.isin(leaves)]
        samples = measures(f, axes)
        if k == 'invariance':
            rows['shared'] = merge_metrics([rows.get(v,{}) for v in members[:3]],
                                           measures(f[~f.qtype.eq('functional')], axes))
        rows[k] = merge_metrics([rows.get(v,{}) for v in members], samples)
        if k == 'invariance':
            for name, point in rows['shared'].items():
                if name in ('Revision','Expansion') or name not in rows[k]:
                    rows[k][name] = point
    return rows


def compact_hints(dl, direct):
    x, specs = hint_groups(dl, direct)
    result = {}
    for key, masks in specs.items():
        rows = {}
        for name, mask in masks.items():
            if not mask.any():
                continue
            row = segment(name, x[mask])
            probes = {}
            def values(v):
                g = v.get('gold')
                return [v['plain'], v['hint'], v['n'], v['fixed'], v['misses'],
                        g['plain'] if g else None, g['hint'] if g else None,
                        g['n'] if g else None, g['fixed'] if g else None,
                        g['misses'] if g else None, v.get('control')]
            for code, probe in row['probes'].items():
                probes[code] = {ALL: values(probe)}
                for group in probe['groups']:
                    probes[code].update({v['name']:values(v) for v in group['rows']})
            rows[name] = [row['method'], probes, {k:values(v) for k,v in row['matched'].items()}]
        result['hints-'+key] = rows
    return result


def add_rating_groups(rows, main):
    # Cross the group defining a comparison with the factors that test its stability.
    for axis in ('kind','level','box'):
        for k,f in buckets(main,axis):
            if axis == 'box':
                for metric in ('paraphrase','derived'):
                    rows[metric+'-'+k] = measures(f[f.qtype.eq(metric)], AXES[:3])
            else:
                rows['overall-'+label(k)] = general(f, AXES[:3])['overall']


def cell(frame, grid, raw, fmt):
    direct = frame[frame.trained.eq(1) & frame.subtype.ne('set')]
    eligible = frame[frame.fmt.eq(fmt) | frame.qtype.isin(FIXED)]
    hints = compact_hints(eligible[eligible.qtype.eq('derived') & eligible.subtype.ne('set')], direct)
    all_rows = average_directions(pack_rows(eligible))
    main = all_rows[all_rows.subtype.ne('set')]
    premise = all_rows[all_rows.subtype.eq('set') & all_rows.inference.eq('premise')]
    rows = general(main, (*AXES,'level','kind'))
    add_rating_groups(rows, main)
    rows['premise'] = measures(premise)
    for k,t in buckets(premise,'form'):
        rows[k] = measures(t)
    wide = average_directions(pack_rows(grid[grid.fmt.eq(fmt) | grid.qtype.isin(FIXED)]))
    matched = general(wide, AXES[:3])
    dl = main[main.qtype.eq('derived')]
    a,t,r = [dl.box.eq(k) for k in ('abox','tbox','rbox')]
    c, chain = dl.inference.eq('conceptual'), dl.form.eq('chain')
    masks = dict(a=a, ax=t|r, t=t, r=r, ac=a&c, ar=a&chain, rr=r&chain, tc=t&c,
                 tr=t&~c, role=a&~c, strict=r&chain&dl.subtype.eq('chain'))
    success = direct.groupby(['rid','model'], observed=True)[['post','context']].min().min(axis=1).eq(1)
    acquired = dl.join(success.rename('acquired'), on=['rid','model']).acquired
    for name,mask in masks.items():
        rows[name] = measures(dl[mask])
    for name,mask,axis in [('arole',a&~c,'form'),('rrole',r,'form'),('redit',r,'subtype'),
                           ('acquired',r&acquired,'form'),('verified',r&acquired&dl.prereq.eq('passed'),'form'),
                           ('aconcept',a&c,'form'),('tconcept',t&c,'form'),('tedit',t,'subtype')]:
        for key, f in buckets(dl[mask], axis):
            rows[name+'-'+key] = measures(f)
    for k,f in buckets(main[main.qtype.eq('direct') & main.box.eq('rbox')],'subtype'):
        rows['rdirect-'+k] = measures(f)
    baseline = raw[raw.fmt.eq(fmt) & raw.op.eq('replace') & raw.box.eq('abox') &
                   raw.qtype.eq('derived') & raw.subtype.ne('set') & raw.method.eq(METHODS[0])].copy()
    baseline['base'] = baseline.key.str.split('@').str[0]
    baseline['qid'] = baseline.rid.astype(str)+'/'+baseline.base.astype(str)
    for key,f in buckets(baseline,'inference'):
        f = f.copy()
        f["context"] = f.known
        for m in METHODS:
            f[m] = f.known
        rows['pre-'+key] = measures(average_directions(f))
    prop = main[main.qtype.eq('propositional')]
    for key,f in buckets(prop,'form'):
        rows[key] = measures(f)
    mp = prop[prop.form.isin(['modus_ponens','modus_tollens'])]
    mp = mp[mp.groupby(['model','rid'], observed=True).form.transform('nunique').eq(2)]
    for key,f in buckets(mp,'form'):
        rows['paired-'+key] = measures(f)
    rows['no-rbox'] = measures(main[main.qtype.eq('paraphrase') & main.box.ne('rbox')])
    for lang in ('es','zh'):
        rows[lang] = measures(main[main.base.eq('cross_lingual['+lang+']')])
    for key in ('direct','contextual'):
        other = 'direct' if key=='contextual' else 'contextual'
        keys = ['rid','model']
        subset = main[main.qtype.eq(key)].merge(main.loc[main.qtype.eq(other), keys].drop_duplicates(), on=keys)
        rows['paired-'+key] = measures(subset)
    return dict(rows=rows, grid=matched, hints=hints)


def build_cells(d):
    z = prepare(d)
    grid = complete_grid(z)
    axes = {k:[label(v) for v,_ in buckets(z,k)] for k in (*AXES, 'level', 'kind')}
    cols = EDIT + ['key','method']
    z = z.merge(d[cols + ['known','prereq'] + COLS], on=cols, validate='one_to_one')
    z.known = z.known.astype(float)
    grid = grid.assign(known=0.)
    yield 'axes', axes
    for e, frame in buckets(z, 'edit'):
        for fmt in FORMATS:
            yield e+'-'+fmt, cell(frame, grid[grid.edit.eq(e)], d[d.edit.eq(e)], fmt)


def encode(cells):
    data = json.dumps(dict(cells), ensure_ascii=False, separators=(',',':'), allow_nan=False)
    return base64.b64encode(gzip.compress(data.encode(), mtime=0)).decode()
