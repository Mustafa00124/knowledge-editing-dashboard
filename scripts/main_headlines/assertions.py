"""ABox reasoning, with unfiltered and paired revision baselines."""
import numpy as np

from analysis import label
from spread import AXES, assertion_spreads
from peak import METHODS, buckets, coverage

TYPES = ('conceptual', 'relational')


def pair(frame, col):
    per_record = frame.groupby(['inference', 'rid'], observed=True)[col].mean()
    means = per_record.groupby(level=0, observed=True).mean()
    return [round(float(means[k])*100, 5) for k in TYPES]


def comparison(frame, name, individual=False):
    parts = dict(buckets(frame, 'method'))
    sample = next(iter(parts.values()))
    values = np.array([pair(t, 'post') for t in parts.values()])
    peak = values.max(axis=0)
    return dict(name=name, counts=coverage(sample), peak=peak.tolist(),
                gold=pair(sample, 'context'),
                winners=[[label(m) for m, v in zip(parts, values) if v[i] == peak[i]]
                         for i in range(2)] if not individual else [],
                pre=pair(sample, 'known') if sample.op.eq('replace').all() else None)


def assertion_section(main, d):
    rows = main[main.box.eq('abox') & main.qtype.eq('derived')].copy()
    if not (rows.fmt.eq('choice').all() and rows.edit.eq('choice').all()
            and rows.inference.eq('conceptual').equals(rows.subtype.eq('concept'))):
        raise ValueError('Review assertion types or formats')
    keys = ['model', 'rid', 'key']
    raw = d[d.box.eq('abox') & d.subtype.isin(['concept', 'role']) &
            d.qtype.eq('derived') & d.edit.eq('choice') & d.fmt.eq('choice')]
    if (raw.groupby(keys, observed=True).known.nunique().max() != 1 or
            not raw.original.eq(1).equals(raw.op.eq('replace'))):
        raise ValueError('Review original-answer coverage')
    raw = raw.drop_duplicates(keys)
    rows = rows.merge(raw[keys + ['known']], on=keys, how='left', validate='many_to_one')
    if rows.known.isna().any():
        raise ValueError('Missing pre-edit observation')
    original = raw[raw.op.eq('replace')].copy()
    original['qid'] = original.rid.astype(str) + '/' + original.key.astype(str)
    rev = rows[rows.op.eq('replace')]
    groups = {}
    for axis in ['summary', 'model', 'topic', 'op', 'method']:
        def split(t):
            return [('All', t)] if axis == 'summary' else buckets(t, axis)
        groups[axis] = [comparison(t, label(k), axis == 'method') for k, t in split(rows)]
    summary = groups['summary'][0]
    if np.round(summary['peak'], 1).tolist() != [50.4, 50.1] or len(original) != 720:
        raise ValueError('Review assertion findings before publishing')
    cards = []

    def add(axis, question, verdict, notes):
        cards.append(dict(id='assertions-' + axis, question=question, verdict=verdict,
                          notes=notes, counts=summary['counts'], groups=groups[axis]))

    add('summary', 'Is reasoning harder after a concept assertion or a role assertion?',
        'Peak parameter editing is nearly tied at 50% for both. In-context editing does much better on roles, leaving a 25-point gap there.',
        ['The gap on roles appears on all three models and is largest on Llama.',
         'Which assertion is easier changes by topic. In-context editing favors roles in nine of ten topics.',
         'The near tie holds for both operations. In-context editing leads on roles by much more on expansion.'])
    add('model', 'Does the gap with in-context editing depend on the model?',
        'Yes. On roles, parameter editing trails by 27.4 points on Llama but only 9.0 on SmolLM.',
        ['Qwen favors concepts slightly under parameter editing. Llama and SmolLM favor roles.',
         'Topic scores vary substantially, so the model averages can hide reversals.',
         'In-context editing favors roles in all six model and operation combinations.'])
    add('topic', 'Which topics change the picture for concepts and roles?',
        'Physics favors concepts by about 31 points under parameter editing. Biology favors roles by 17.',
        ['Each topic pools eligible answers from the three models.',
         'Peak parameter editing favors concepts in six topics. Mathematics alone favors concepts in context.',
         'Both operations contribute. Each topic has only five to eight records per type, so treat the gaps as descriptive.'])
    add('op', 'Does the comparison reverse between revision and expansion?',
        'On concepts, parameter editing leads by 18.0 points for revision and trails by 17.7 for expansion. On roles, it trails in both.',
        ['In-context editing favors roles on every model for both operations.',
         'These averages pool topics with different mixes of eligible records.',
         'Expansion produces the largest gap on roles. In-context editing reaches 84.5% versus 50.0% for parameter editing.'])
    add('method', 'Do all five methods find the same assertion type easier?',
        'No. FT and LoRA favor concepts, AlphaEdit and ROME favor roles, and LoCo is nearly tied.',
        ['Each row averages the same eligible cases across models for that method.',
         'The differences between topics can exceed the differences between methods.',
         'FT and LoRA favor concepts in both operations. AlphaEdit and ROME favor roles in both.'])
    full = [dict(name=label(k), pre=pair(t, 'known')) for k, t in
            [('All', original)] + buckets(original, 'model') + buckets(original, 'topic')]
    cards.insert(1, dict(id='assertions-pre', question='How well could the models reason before editing?',
        verdict='Before revision, accuracy was similar for concepts (75.6%) and roles (77.5%). On matched cases, both types lose accuracy after parameter editing.',
        notes=['Llama and SmolLM start stronger on roles. Qwen starts stronger on concepts.',
               'The pre-edit advantage changes direction across topics.',
               'Expansion introduces new facts without original answers. Only revision supports a before-and-after accuracy comparison.'],
        counts=coverage(original), full=full, groups=[]))
    for card in cards:
        axis = card['id'].split('-')[1]
        if axis == 'op':
            continue
        by = buckets(rev, axis) if axis in ('model','topic','method') else [('All', rev)]
        card['revision'] = [comparison(t, label(k), axis == 'method') for k, t in by]
    assertion_spreads(cards, groups, {
        axis: [dict(pre=pair(t, 'known')) for _, t in buckets(original, axis)]
        for axis in AXES}, full[0]['pre'])
    return dict(id='assertions', name='Concept vs role assertions', cards=cards)
