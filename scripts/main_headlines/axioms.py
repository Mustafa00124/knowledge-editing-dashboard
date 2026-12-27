"""Compare DL reasoning across assertion and axiom edits."""
import numpy as np
from analysis import label
from peak import METHODS, buckets, coverage
from spread import AXES, spread

NAMES = dict(a='ABox', ax='TBox + RBox', t='TBox', r='RBox', ac='Concept assertions',
             ar='ABox chains', rr='RBox chains', tc='TBox conceptual', tr='TBox relational')
PAIRS = [
    ('pooled', 'a', 'ax', 'Is reasoning easier after editing assertions or axioms?'),
    ('abox-tbox', 'a', 't', 'How does ABox reasoning compare with TBox reasoning?'),
    ('abox-rbox', 'a', 'r', 'How does the full ABox compare with the RBox?'),
    ('roles', 'ar', 'rr', 'On role chain questions alone, how do assertion edits compare with axiom edits?'),
    ('concepts', 'ac', 't', 'How do concept assertions compare with concept axioms?'),
    ('conceptual', 'ac', 'tc', 'Does restricting both sides to conceptual questions change the result?'),
    ('tbox-rbox', 't', 'r', 'How does TBox reasoning compare with RBox reasoning?'),
    ('relational', 'tr', 'r', 'Does the TBox–RBox gap persist on relational questions alone?'),
]


def measure(frame):
    means = frame.groupby(['method', 'rid'], observed=True)[['post','context','known']].mean()
    scores = 100 * means.groupby(level=0, observed=True).mean()
    if len(scores) != len(METHODS) or np.ptp(scores.context.values) > 1e-8:
        raise ValueError('Mismatched DL comparison')
    peak = scores.post.max()
    sample = frame[frame.method.eq(METHODS[0])]
    return dict(peak=round(float(peak), 5), gold=round(float(scores.context.iloc[0]), 5),
                pre=round(float(scores.known.iloc[0]), 5) if sample.op.eq('replace').all() else None,
                winners=[label(m) for m in METHODS if abs(scores.post[m]-peak) < 1e-10],
                counts=coverage(sample))


def estimates(rows):
    a, t, r = [rows.box.eq(b) for b in ('abox','tbox','rbox')]
    c, rel = rows.inference.eq('conceptual'), rows.inference.eq('relational')
    if not (c | rel).all() or (r & ~rel).any() or (a & c).ne(rows.subtype.eq('concept') & a).any():
        raise ValueError('Unexpected inference mix')
    chain = rel & rows.form.eq('chain')
    masks = dict(a=a, ax=t|r, t=t, r=r, ac=a&c, ar=a&chain, rr=r&chain,
                 strict=r&chain&rows.subtype.eq('chain'), tc=t&c, tr=t&rel)
    out = {}
    for k, mask in masks.items():
        data = rows[mask]
        out[k] = dict(all=measure(data), **{axis: {name: measure(f) for name, f in buckets(data, axis)}
                                            for axis in AXES})
    return out


def gaps(left, right):
    return [round(left[k]-right[k], 5) for k in ('peak', 'gold')]

FINDINGS = {
    'pooled': (
        'Assertions lead pooled axioms by 5.7 points after parameter editing and 15.6 in context. Pooling hides opposite results for TBox and RBox.',
        'All three models favor assertions. Qwen shows the largest parameter editing advantage.',
        'The parameter editing lead reverses in three topics, including one near-tie.',
        'Parameter editing favors assertions on revision but axioms on expansion. In-context editing favors assertions on both.'),
    'abox-tbox': (
        'TBox leads ABox by 10.1 points after parameter editing. The in-context difference is only 2.7 points.',
        'The two boxes nearly tie on Qwen. SmolLM shows the largest TBox advantage.',
        'Parameter editing favors TBox in nine topics. In context, the direction varies.',
        'The parameter editing scores nearly tie on revision. TBox leads by 21.6 points on expansion.'),
    'abox-rbox': (
        'ABox leads RBox by 23.0 points after parameter editing and 35.9 in context. This comparison includes both ABox question types.',
        'Both approaches favor ABox across all three models.',
        'Every topic favors ABox, though the size of the gap varies.',
        'The parameter editing gap is about twice as large on revision as on expansion.'),
    'roles': (
        'ABox leads RBox by 25.0 points after parameter editing and 55.4 points in context. The gap persists when both sides test role chains.',
        'All three models favor assertions. The parameter editing gap is largest on SmolLM.',
        'Assertions lead in every topic. The peak gap ranges from 3.5 points in People to 42.5 in Biology.',
        'The parameter editing gap is wider on revision, while the in-context gap is wider on expansion.'),
    'concepts': (
        'Concept axioms lead concept assertions by 10.0 points after parameter editing and 17.5 in context. This includes both TBox question types.',
        'Qwen slightly favors concept assertions after parameter editing. Llama and SmolLM favor TBox.',
        'The parameter editing advantage changes direction in four topics.',
        'Parameter editing scores are nearly identical on revision. TBox leads by 22.2 points on expansion.'),
    'conceptual': (
        'The TBox advantage grows from 10.0 to 13.6 points after parameter editing and from 17.5 to 20.5 in context.',
        'All three models favor TBox after parameter editing, though Qwen is close to a tie.',
        'Nine topics favor TBox after parameter editing. The only reversal is a near-tie.',
        'The parameter editing advantage is much larger on expansion. The in-context gap is similar across operations.'),
    'tbox-rbox': (
        'TBox leads RBox by 33.1 points after parameter editing and 38.6 in context. TBox includes both question types, while RBox has only relational questions.',
        'Every model favors TBox. SmolLM shows the largest difference under both approaches.',
        'Both approaches favor TBox in every topic.',
        'The TBox lead holds on revision and expansion and widens on expansion.'),
    'relational': (
        'Yes. The TBox lead narrows from 33.1 to 19.4 points after parameter editing and from 38.6 to 31.5 in context.',
        'All models favor TBox, but the parameter editing gap is much smaller on Qwen than on SmolLM.',
        'Geography reverses the parameter editing trend. Only 54 TBox relational questions qualify across all ten topics.',
        'Both operations favor TBox. The in-context difference widens more on expansion.'),
}


def reasoning_rows(main, d):
    keys = ['model', 'rid', 'key', 'method', 'edit']
    rows = main[main.qtype.eq('derived')].merge(
        d.loc[d.qtype.eq('derived'), keys + ['known','original']], on=keys,
        how='left', validate='one_to_one')
    if (not rows.fmt.eq('choice').all() or rows.known.isna().any() or
            not rows.original.eq(1).equals(rows.op.eq('replace')) or
            rows.groupby(['model','rid','key'], observed=True).known.nunique().max() != 1):
        raise ValueError('Review DL reasoning baseline')
    return rows


def axiom_cards(data):
    cards = []
    for key, x, y, question in PAIRS:
        left, right = data[x], data[y]
        summary = [left['all'], right['all']]
        reference = gaps(*summary)
        stats, groups = [], []
        for axis in AXES:
            if left[axis].keys() != right[axis].keys():
                raise ValueError('Missing comparison group')
            rows = [dict(name=label(k), sides=[v, right[axis][k]], gap=gaps(v, right[axis][k]))
                    for k, v in left[axis].items()]
            groups.append(rows)
            stat = spread('Box difference', [r['gap'] for r in rows], reference)
            stat['labels'] = ['Peak', 'In-context']
            stats.append(stat)
        counts = {k: sum(side['counts'][k] for side in summary) for k in summary[0]['counts']}
        verdict, *notes = FINDINGS[key]
        cards.append(dict(id='axioms-'+key, question=question, verdict=verdict, notes=notes,
                          names=[NAMES[x], NAMES[y]], counts=counts, spread=stats,
                          sides=summary, gap=reference, groups=groups))
        if key == 'roles':
            strict = [summary[0], data['strict']['all']]
            cards[-1]['strict'] = dict(sides=strict, gap=gaps(*strict))
    return dict(id='axioms', name='Assertions vs axioms', cards=cards)


def type_ranges(frame):
    from peak import NAMES
    # Weight records equally within each box and score each editor separately.
    by_record = frame.groupby(['qtype', 'box', 'method', 'rid'], observed=True)[['post', 'context']].mean()
    means = by_record.groupby(level=[0, 1, 2], observed=True).mean() * 100
    rows = []
    for key, t in buckets(frame, 'qtype'):
        boxes, counts, winners = [], [], []
        for box, subset in buckets(t, 'box'):
            scores = means.loc[(key, box), :]
            peak = scores.post.max()
            boxes.append([round(float(peak), 5), round(float(scores.context.iloc[0]), 5)])
            counts.append(int(subset.rid.nunique()))
            winners.append([label(m) for m in METHODS if abs(scores.post[m]-peak) < 1e-10])
        if len(boxes) == 3:
            rows.append(dict(key=key, name={'unrelated_near': 'Near locality', 'unrelated_far': 'Far locality',
                                           'functional': 'Retraction (revision)'}.get(key, NAMES[key]),
                             boxes=boxes, counts=counts, winners=winners,
                             span=np.ptp(boxes, axis=0).round(5).tolist()))
    return sorted(rows, key=lambda r: -r['span'][0])


def type_card(main):
    def contrast(rows):
        spans = {r['key']: r['span'] for r in rows}
        return np.subtract(spans['paraphrase'], spans['derived']).round(5).tolist()

    rows = type_ranges(main)
    reference = contrast(rows)
    if [r['key'] for r in rows[:2]] != ['paraphrase', 'derived']:
        raise ValueError('Review question type findings')
    pair = main[main.qtype.isin(['paraphrase', 'derived'])]
    matched = pair[pair.groupby(['rid', 'model'], observed=True).qtype.transform('nunique').eq(2)]
    stats, groups = [], []
    for axis in AXES:
        comparisons = []
        for k, t in buckets(main, axis):
            result = type_ranges(t if axis == 'op' else t[t.qtype.isin(['paraphrase', 'derived'])])
            comparisons.append(dict(name=label(k), rows=result, gap=contrast(result)))
        groups.append(comparisons)
        stat = spread('Range difference', [g['gap'] for g in comparisons], reference)
        stat['labels'] = ['Peak', 'In-context']
        stats.append(stat)
    return dict(id='axioms-types', question='Which question types vary most across ABox, TBox and RBox?',
                verdict='Paraphrases vary most overall, followed by DL reasoning. The prediction that reasoning varies most holds for expansion, but revision shows the opposite pattern.',
                notes=['Paraphrases vary more than DL reasoning on Llama and Qwen. SmolLM reverses that order after parameter editing.',
                       'After parameter editing, paraphrases vary more than DL reasoning in all ten topics. In context, the order reverses in People and Technology.',
                       'The largest peak range is 66.2 points for revision paraphrases and 35.8 for expansion DL reasoning. In-context editing shows the same switch.'],
                counts=coverage(main[main.method.eq(METHODS[0])]), spread=stats, rows=rows,
                groups=groups, matched=type_ranges(matched))


def box_section(main, rows):
    section = axiom_cards(estimates(rows))
    section['cards'].insert(1, type_card(main))
    return section
