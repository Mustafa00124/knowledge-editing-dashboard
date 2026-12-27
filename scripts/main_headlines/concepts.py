"""Concept reasoning coverage and equal-weight comparisons."""
from analysis import label
from roles import role_card

KINDS = dict(inheritance='Subsumption', existential='Existential',
             universal='Universal', equivalence='Equivalence')


def balanced(frame):
    shared = frame[frame.form.isin(['inheritance', 'existential', 'universal'])]
    by_record = shared.groupby(['method','form','rid'], observed=True)[['post','context']].mean()
    by_type = by_record.groupby(level=[0,1], observed=True).mean()
    if not by_type.groupby(level=0, observed=True).size().eq(3).all():
        raise ValueError('Missing shared concept type')
    scores = 100 * by_type.groupby(level=0, observed=True).mean()
    return dict(peak=round(float(scores.post.max()), 5), method=label(scores.post.idxmax()),
                gold=round(float(scores.context.iloc[0]), 5))


def concept_section(dl, d):
    conceptual = dl[dl.inference.eq('conceptual')]
    a, t = [conceptual[conceptual.box.eq(k)] for k in ('abox','tbox')]
    raw = d[d.qtype.eq('derived') & d.inference.eq('conceptual') &
            d.edit.eq('choice') & d.fmt.eq('choice')].copy()
    raw['base'] = raw.key.str.split('@').str[0]
    raw = raw.drop_duplicates(['rid','base'])
    mix = []
    for box, frame in [('abox', a), ('tbox', t)]:
        source = raw[raw.box.eq(box)]
        eligible = source.merge(frame[['rid','base']].drop_duplicates(), on=['rid','base'], validate='one_to_one')
        if len(eligible) != frame.qid.nunique():
            raise ValueError('Check conceptual question coverage')
        for cohort, rows in [('Full', source), ('Eligible', eligible)]:
            mix.append(dict(box=label(box), cohort=cohort, n=len(rows),
                            counts=[int(rows.form.eq(k).sum()) for k in KINDS],
                            oneHop=int(rows.hops.eq(1).sum())))
    if [r['n'] for r in mix] != [240,202,411,287] or [mix[i]['oneHop'] for i in (1,3)] != [201,0]:
        raise ValueError('Review concept proportions')
    def card(key, frame, column, question, verdict, notes):
        return role_card(key, frame, column, question, verdict, notes, contrast='inheritance',
                         kinds=KINDS, baseline='existential', alternatives=('universal',) if key=='assertions'
                         else ('universal','equivalence'), section='concepts')
    cards = [
        card('assertions', a, 'form', 'Which conceptual reasoning steps are easier after an ABox assertion edit?',
             'Subsumption scores highest at 62.8%, followed by universal at 52.0% and existential at 47.2%. ABox has no equivalence questions.',
             ['Subsumption beats existential on every model. The gap is smallest on Qwen.',
              'Mathematics is the only topic where peak existential accuracy exceeds subsumption.',
              'The subsumption advantage holds under both operations. In context the two nearly tie on revision.']),
        card('axioms', t, 'form', 'Which conceptual reasoning steps are easier after a TBox axiom edit?',
             'Subsumption leads at 79.7%. Equivalence ranks last overall at 55.4%, but exceeds existential on expansion.',
             ['Subsumption leads existential for all models, most clearly on Llama.',
              'The peak ordering between subsumption and existential reverses only in History.',
              'The peak advantage holds across operations. In context, expansion slightly favors existential.']),
        card('edits', dl[dl.box.eq('tbox')], 'subtype', 'Does the ranking change when we group by the concept axiom edited?',
             'Subsumption edits still lead at 70.0%. Existential edits move above universal edits when we include every DL question about each axiom.',
             ['All models show higher peak accuracy on subsumption edits than existential edits.',
              'The advantage varies across topics and sometimes reverses.',
              'Peak accuracy nearly ties on expansion. In context, existential edits lead under both operations.'])]
    return dict(id='concepts', name='Concept subtypes', mix=mix, balanced=[balanced(a),balanced(t)], cards=cards)
