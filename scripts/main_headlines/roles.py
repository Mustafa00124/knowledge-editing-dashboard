"""Relational DL questions by recorded derivation and edited RBox axiom."""
from analysis import label
from axioms import gaps, measure
from peak import METHODS, buckets, coverage
from spread import AXES, spread

KINDS = {'chain': 'Role chain', 'subproperty': 'Subproperty', 'inverse': 'Inverse',
         'symmetry': 'Symmetry', 'transitivity': 'Transitivity', 'none': 'No rule label'}


def table(frame, column, kinds=KINDS):
    groups = dict(buckets(frame, column))
    unknown = set(groups) - set(kinds)
    if unknown:
        raise ValueError(f'Unexpected role labels {unknown}')
    return {key: measure(group) for key, group in groups.items()}


def role_card(key, frame, column, question, verdict, notes, contrast=None,
              kinds=KINDS, baseline='chain', alternatives=('subproperty', 'symmetry'), section='roles'):
    rows = table(frame, column, kinds)

    def delta(data, contrast=contrast):
        if contrast:
            return gaps(data[contrast], data[baseline])
        chain = data[baseline]
        return [round(chain['peak']-chain['gold'], 5)]

    stats, groups = [], []
    for axis in AXES:
        parts = [dict(name=label(k), rows=table(t, column, kinds)) for k,t in buckets(frame, axis)]
        stat = spread('Gap' if not contrast else 'Role difference',
                      [delta(p['rows']) for p in parts], delta(rows))
        if contrast:
            stat['labels'] = ['Peak', 'In-context']
        stats.append(stat)
        groups.append(parts)
    comparisons = []
    if contrast:
        for kind in alternatives:
            extra = []
            for parts in groups:
                stat = spread('Role difference', [delta(p['rows'], kind) for p in parts],
                              delta(rows, kind))
                stat['labels'] = ['Peak', 'In-context']
                extra.append(stat)
            comparisons.append(dict(name=kinds[kind], spread=extra))
    names = {k: v for k,v in kinds.items() if k != 'none' or k in rows}
    caption = (f"{kinds[contrast]} − {kinds[baseline].lower()}" if contrast else 'Role chains · peak minus in-context')
    return dict(id=section+'-'+key, question=question, verdict=verdict, notes=notes,
                counts=coverage(frame[frame.method.eq(METHODS[0])]), rows=rows, groups=groups,
                names=names, spread=stats, comparisons=comparisons, caption=caption, column=column)


def role_section(dl, main, d):
    a = dl[dl.box.eq('abox') & dl.subtype.eq('role') & dl.inference.eq('relational')]
    r = dl[dl.box.eq('rbox') & dl.inference.eq('relational')]
    cards = [
        role_card('assertions', a, 'form',
                  'Which role questions are easier after editing an ABox assertion?',
                  'There is too little variety for a four-way ranking. Role chains account for 249 of 260 eligible questions. Only two test subproperties and none test inverse or symmetry.',
                  ['In-context editing leads on chains for every model. The gap is smallest on SmolLM.',
                   'Biology is the only topic where peak parameter editing leads on chains.',
                   'The in-context advantage on chains grows from about 12 points on revision to 34 on expansion.']),
        role_card('axioms', r, 'form',
                  'Which reasoning steps are easier after editing an RBox axiom?',
                  'Inverse questions score highest at 52.6%, followed by symmetry at 42.4%, subproperty at 29.0% and role chains at 25.0%. Transitivity scores lower still.',
                  ['Inverse beats chains on all models. Symmetry scores highest on Llama and SmolLM.',
                   'Inverse beats chains in all ten topics after parameter editing. In context, four topics reverse that ordering.',
                   'Inverse leads chains on both operations. Symmetry overtakes inverse on expansion.'],
                  'inverse'),
        role_card('edits', r, 'subtype',
                  'Does the ranking change when we group by the axiom edited?',
                  'The peak ordering holds. Inverse edits score 49.6% versus 22.0% for chain edits. Symmetry falls from 42.4% by question type to 31.9% by edited axiom.',
                  ['Inverse edits outperform chain edits on all three models.',
                   'The peak advantage holds across topics, though some comparisons rest on very few records.',
                   'Inverse edits lead on revision. Symmetry edits score highest on expansion.'],
                  'inverse')]
    if cards[0]['counts']['questions'] != 260 or cards[1]['counts']['questions'] != 268:
        raise ValueError('Review role coverage for this snapshot')
    direct = main[main.box.eq('rbox') & main.trained.eq(1)].copy()
    keys = ['rid', 'model']
    if direct.duplicated(keys + ['method']).any() or not direct.qtype.eq('direct').all():
        raise ValueError('Ambiguous RBox acquisition prompt')
    success = direct.groupby(keys, observed=True)[['post', 'context']].min().min(axis=1).eq(1)
    matched = r.merge(success.rename('acquired'), on=keys, how='left', validate='many_to_one')
    if matched.acquired.isna().any() or not direct.groupby(keys, observed=True).size().eq(len(METHODS)).all():
        raise ValueError('Missing editor on direct prompt')
    matched = matched[matched.acquired]
    query = keys + ['key', 'edit', 'method']
    audited = d.loc[d.box.eq('rbox') & d.qtype.eq('derived'), query + ['prereq']]
    matched = matched.merge(audited, on=query, how='left', validate='one_to_one')
    if matched.groupby(keys + ['key'], observed=True).prereq.nunique().ne(1).any():
        raise ValueError('Inconsistent background audit')
    passed = matched[matched.prereq.eq('passed')]
    direct = direct.merge(d.loc[d.trained.eq(1), query + ['known']], on=query, validate='one_to_one')
    cards[2]['direct'] = table(direct, 'subtype')
    cards[2]['directCounts'] = coverage(direct[direct.method.eq(METHODS[0])])
    overlap = r.loc[r.form.astype(str).eq(r.subtype.astype(str)), 'qid'].nunique()
    acquired = role_card('acquired', matched, 'form',
                         'Does the inverse advantage survive successful direct acquisition?',
                         'Yes. Peak accuracy is 52.6% for inverse questions and 25.1% for chains after every approach gets the direct question right.',
                         ['The advantage holds on all three models for both approaches.',
                          'Peak parameter editing favors inverse in every topic. In context, four topics favor chains.',
                          'The inverse advantage holds on both operations and is larger on expansion.'],
                         'inverse')
    acquired['verified'] = table(passed, 'form')
    acquired['verifiedCounts'] = coverage(passed[passed.method.eq(METHODS[0])])
    cards.append(acquired)
    if (overlap, acquired['counts']['pairs'], acquired['verifiedCounts']['pairs']) != (253, 354, 181):
        raise ValueError('Review Roles findings before publishing')
    return dict(id='roles', name='Role subtypes', overlap=int(overlap), cards=cards)
