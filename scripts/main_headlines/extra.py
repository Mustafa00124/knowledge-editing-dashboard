"""Caveat comparisons in the reviewed non-target cohort."""
import json
import numpy as np
from extract import ROOT, FORMATS, METHODS
from peak import prepare, buckets, FIXED
from modalities import general, pack_rows, average_directions, measures, AXES

METRICS = ('overall','direct','invariance','reasoning','derived','propositional','locality')


def tags():
    records, questions, sets, ids = set(), set(), set(), set()
    for op in ('insert','replace'):
        for file in (ROOT/'datasets/SidsDataset/records').glob('*/'+op+'/*.json'):
            rec = json.loads(file.read_bytes())
            rid = rec['id']
            ids.add(rid)
            if rec.get('contentious'):
                records.add(rid)
            if rec.get('revision') == 'set':
                sets.add(rid)
            for i, q in enumerate(rec['queries']['derived']):
                if q.get('contentious'):
                    questions.add((rid, f'derived[{i}]'))
    if (len(ids),len(records),len(questions),len(sets)) != (400,27,59,20):
        raise ValueError('Review caveat coverage before republishing')
    return records, questions, sets


def compare_records(frame):
    # Compare within each box, then give ABox and TBox equal weight.
    # Require the same four invariance components for both revision groups.
    by_box = {}
    for box, subset in buckets(frame, 'box'):
        scored = general(subset, ('model','topic'))
        for metric in ('invariance','overall'):
            for group in list(scored[metric]):
                if group not in scored.get('functional', {}):
                    del scored[metric][group]
        by_box[box] = {m:scored.get(m,{}) for m in METRICS}
    result = {}
    for metric in METRICS:
        groups = {}
        for key, title in [('abox','ABox'), ('tbox','TBox')]:
            if 'All' in by_box.get(key,{}).get(metric,{}):
                groups[title] = by_box[key][metric]['All']
        if len(by_box)==2:
            a,t = [by_box[k][metric] for k in ('abox','tbox')]
            for group in sorted(a.keys() & t.keys()):
                groups[group] = np.mean([a[group][:6], t[group][:6]], axis=0).round(5).tolist() + [
                    None, *[a[group][i]+t[group][i] for i in (7,8,9)]]
        result[metric] = groups
    return result


def paired_questions(dl):
    keys = ['rid','model']
    keep = dl.groupby(keys, observed=True).question_tag.transform('nunique').eq(2)
    paired = dl.loc[keep].copy()
    # Average individual questions first. Each matched model gets equal
    # weight within its record, even with unequal numbers of probes.
    out = []
    for tagged in (True,False):
        frame = paired[paired.question_tag.eq(tagged)].copy()
        cols = [*METHODS,'context','known']
        frame[cols] = frame.groupby(keys, observed=True)[cols].transform('mean')
        points = measures(frame.drop_duplicates(keys), AXES)
        out.append(points)
    return out


def extra_section(d):
    records, questions, sets = tags()
    qrecords = {rid for rid,_ in questions}
    raw = d[~d.subtype.eq('set') & (d.box.eq('abox') | (d.box.eq('tbox') & d.op.eq('replace')))]
    z = prepare(raw).assign(known=0.)
    cells = {}
    for e,t in buckets(z, 'edit'):
        for fmt in FORMATS:
            frame = average_directions(pack_rows(t[t.fmt.eq(fmt) | t.qtype.isin(FIXED)]))
            rev = frame[frame.op.eq('replace')]
            tag = rev.rid.isin(records)
            dl = frame[frame.qtype.eq('derived') & frame.rid.isin(qrecords)].copy()
            dl['question_tag'] = [(rid,key) in questions for rid,key in zip(dl.rid,dl.base)]
            cells[e+'-'+fmt] = dict(records=[compare_records(rev[tag]),compare_records(rev[~tag])],
                                     questions=paired_questions(dl))
    return dict(id='extra', name='Extra', cells=cells, cards=[
        dict(id='extra-records',question='Do records marked contentious perform differently from untagged records?'),
        dict(id='extra-questions',question='Are reasoning questions with a caveat harder than other questions on the same record?')])
