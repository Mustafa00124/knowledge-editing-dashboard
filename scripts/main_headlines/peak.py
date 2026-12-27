"""Peak performance on the fixed reviewed cohort. Select the best editor per metric."""
import numpy as np
import pandas as pd

from analysis import label
from spread import peak_spreads, spread
from extract import METHODS, MODELS, FORMATS

EDIT = ['rid', 'model', 'edit']
NAMES = {
    'direct': 'Direct recall', 'general': 'Generalization', 'invariance': 'Invariance',
    'paraphrase': 'Paraphrase', 'contextual': 'Contextual', 'cross_lingual': 'Cross-lingual',
    'functional': 'Old answer retraction', 'reasoning': 'Reasoning',
    'propositional': 'Propositional', 'derived': 'DL reasoning', 'conceptual': 'Conceptual',
    'relational': 'Relational', 'locality': 'Locality', 'unrelated_near': 'Near', 'unrelated_far': 'Far',
    'overall': 'Overall average', 'premise': 'Premise revision', 'joint': 'Joint consistency',
    'conditional': 'Conditional', 'forward': 'Forward',
}
PARTS = {
    'invariance': ['paraphrase', 'contextual', 'cross_lingual', 'functional'],
    'reasoning': ['propositional', 'derived'],
    'general': ['invariance', 'reasoning'],
    'locality': ['unrelated_near', 'unrelated_far'],
    'overall': ['direct', 'general', 'locality'],
}
ORDER = {'model': MODELS, 'edit': FORMATS, 'op': ['replace', 'insert'],
         'kind': ['Class concepts', 'Roles'], 'level': ['Assertions', 'Axioms'],
         'box': ['abox', 'tbox', 'rbox'], 'fmtgroup': ['Open', 'MCQ', 'Yes/no · yes', 'Yes/no · no']}


# Neither truth-value questions nor old-claim probes have format alternatives.
FIXED = ('propositional', 'functional')
CASE = ['model', 'rid', 'base']


def prepare(d, methods=METHODS):
    """All methods must be scored on a non-target record and question."""
    if d.duplicated(EDIT + ['key', 'method']).any():
        raise ValueError('One answer per prompt and intervention required')
    eligible = (d.nt & d.contextpre.eq(0)) | (d.local & d.post.notna() & d.context.notna())
    cols = EDIT + ['key', 'method', 'op', 'box', 'subtype', 'topic', 'qtype', 'fmt',
                   'inference', 'form', 'trained', 'post', 'context']
    z = d.loc[eligible, cols].copy()
    z = z[z.groupby(EDIT + ['key'], observed=True).method.transform('size').eq(len(methods))]
    trained = z[z.trained.eq(1)][EDIT].drop_duplicates()
    z = z.merge(trained, on=EDIT, validate='many_to_one')
    z['kind'] = np.where(z.subtype.eq('concept') | z.box.eq('tbox'), 'Class concepts', 'Roles')
    z['level'] = np.where(z.box.eq('abox'), 'Assertions', 'Axioms')
    z['base'] = z.key.str.split('@').str[0].astype('category')
    z['qid'] = pd.factorize(pd.MultiIndex.from_frame(z[['rid', 'base']]))[0]
    return z


def complete_grid(z, methods=METHODS, edits=FORMATS):
    """Hold model, record and underlying question fixed across every candidate."""
    frame = z[~z.subtype.eq('set')].copy()
    # First require the identical variant under every edit, then require
    # the whole family of evaluation formats for that base question.
    size = frame.groupby(['model', 'rid', 'key'], observed=True).method.transform('size')
    frame = frame[size.eq(len(methods) * len(edits))].copy()
    formats = frame.groupby(CASE, observed=True).fmt.transform('nunique')
    frame = frame[formats.eq(len(FORMATS)) | frame.qtype.isin(FIXED)].copy()
    direct = frame[frame.qtype.eq('direct') & frame.trained.eq(1)]
    n = direct.groupby(['model','rid'], observed=True).edit.transform('nunique')
    return frame.merge(direct[n.eq(len(edits))][['rid','model']].drop_duplicates(),
                       on=['rid','model'], validate='many_to_one')


def evaluation(frame, fmt):
    """A missing format is never replaced by a record's default."""
    out = frame[frame.fmt.eq(fmt) | frame.qtype.isin(FIXED)].copy()
    # Some yes/no questions have two directions. Count the underlying case
    # once by averaging eligible directions before averaging within a record.
    if fmt == 'yes_no':
        keys = CASE + ['method', 'edit']
        out[['post','context']] = out.groupby(keys, observed=True)[['post','context']].transform('mean')
        out = out.drop_duplicates(keys)
    return out


def candidates(grid):
    result = {}
    for fmt in FORMATS:
        rows = evaluation(grid, fmt)
        for (method, edit), g in rows.groupby(['method', 'edit'], observed=True):
            result[method, edit, fmt] = scores(g)
    if len(result) != len(METHODS)*len(FORMATS)**2:
        raise ValueError('Missing method or format pair')
    return result


def select_peak(z):
    grid = complete_grid(z)
    ranks = candidates(grid)
    method, edit, fmt = max(ranks, key=lambda k: ranks[k]['overall'][0])
    fixed = evaluation(z[z.edit.eq(edit)], fmt)
    return (method, edit, fmt), fixed, grid, ranks


def buckets(frame, axis):
    by = {k: v for k, v in frame.groupby(axis, observed=True)}
    return [(k, by[k]) for k in ORDER.get(axis, sorted(by)) if k in by]


def average(frame, group='qtype'):
    # Equal record weight per leaf. Context answers repeat only to match
    # the eligible parameter observations on the same prompts.
    a = frame.groupby([group, 'rid'], observed=True)[['post', 'context']].mean()
    return {k: tuple(v) for k, v in (100 * a.groupby(level=0, observed=True).mean()).iterrows()}


def scores(frame, focus='overall', common=False):
    if focus == 'premise':
        points = average(frame, 'form')
        points['premise'] = average(frame)['derived']
        return points
    if focus == 'derived':
        return {**average(frame), **average(frame, 'inference')}
    points = average(frame)
    points.update(average(frame[frame.qtype.eq('derived')], 'inference'))
    for part, members in PARTS.items():
        if common and part == 'invariance':
            members = members[:-1]
        if all(k in points for k in members):
            points[part] = tuple(np.mean([points[k] for k in members], axis=0))
        elif part == 'invariance' and 'functional' not in points and all(k in points for k in members[:3]):
            points[part] = tuple(np.mean([points[k] for k in members[:3]], axis=0))
    return points


HEADINGS = {'model': 'Model', 'topic': 'Topic', 'op': 'Operation', 'edit': 'Edit format',
            'kind': 'Knowledge type', 'level': 'Level', 'fmtgroup': 'Evaluation format',
            'box': 'Box', 'group': 'Edited knowledge'}
TREE = [
    ('direct', 0), ('general', 0), ('invariance', 1), ('paraphrase', 2), ('contextual', 2),
    ('cross_lingual', 2), ('functional', 2), ('reasoning', 1), ('propositional', 2),
    ('derived', 2), ('conceptual', 3), ('relational', 3), ('locality', 0),
    ('unrelated_near', 1), ('unrelated_far', 1), ('overall', 0),
]


def coverage(frame):
    target = frame[~frame.qtype.isin(['unrelated_near', 'unrelated_far'])]
    return dict(records=int(frame.rid.nunique()), questions=int(target.qid.nunique()),
                pairs=len(target), locality=len(frame)-len(target))


def display(key):
    if key in ('Class concepts', 'Roles', 'Assertions', 'Axioms') or key in ORDER['fmtgroup']:
        return key
    return label(key)


def leaders(results):
    """Compare full method scores, including composites, before rounding."""
    values, winners = {}, {}
    for key in results[METHODS[0]]:
        if key not in NAMES:
            continue
        pairs = [results[m][key] for m in METHODS]
        if not np.allclose([pair[1] for pair in pairs], pairs[0][1], rtol=0, atol=1e-10):
            raise ValueError(f'Unequal gold baselines for {key}')
        best = max(pair[0] for pair in pairs)
        winners[key] = [label(m) for m in METHODS if abs(results[m][key][0] - best) < 1e-10]
        values[key] = [round(float(best), 5), round(float(pairs[0][1]), 5)]
    return dict(values=values, winners=winners)


def pack(frame, focus, common=False):
    if common:
        frame = frame[~frame.qtype.eq('functional')]
    groups = dict(buckets(frame, 'method'))
    sample = groups[METHODS[0]]
    if any(len(groups[m]) != len(sample) for m in METHODS):
        raise ValueError('Unequal editor coverage')
    results = {m: scores(groups[m], focus, common) for m in METHODS}
    return dict(counts=coverage(sample), **leaders(results))


def breakdown(frame, axis, focus, common=False):
    return [dict(name=display(k), **pack(f, focus, common)) for k, f in buckets(frame, axis)]


# Editorial summaries for the reviewed snapshot. Keep group estimates in the charts.
COPY = {
    'summary': (
        'How does peak parameter editing compare with in-context gold editing?',
        'Parameter editing leads overall, 85.3% to 80.5%. Its biggest advantage is direct recall. The two approaches are much closer on reasoning and locality.',
        'Parameter editing leads on all three models. The average overstates the advantage on Llama and Qwen and understates it on SmolLM.',
        'The direction holds across all ten topics. The advantage is modest in most and roughly twice the average in two.',
        'The lead reverses on expansion, but the difference there is small enough to count as a near-tie.'),
    'edit': (
        'Which edit format works best when we evaluate with MCQs?',
        'MCQ edits win at 84.7%. Open edits come close at 80.4%, while yes/no edits drop to 64.6%.',
        'MCQ and open edits nearly tie on Llama. Qwen and SmolLM clearly favor MCQ.',
        'MCQ usually leads. Open occasionally pulls ahead, while yes/no consistently finishes last.',
        'The ranking holds for both operations. The advantage over open edits narrows on expansion.'),
    'fmtgroup': (
        'How well do MCQ edits transfer to other evaluation formats?',
        'Scores fall from 84.7% on MCQs to 75.0% on yes/no and 52.9% on open questions.',
        'All three models lose ground on open questions. Qwen shows the largest drop.',
        'Every topic follows the same ranking, even where open answers are relatively strong.',
        'Both operations favor MCQs. Open answers gain little from the switch to expansion.'),
    'model': (
        'How much does the lead vary by model?',
        'Parameter editing leads by 11.4 points on SmolLM, compared with 3.3 on Llama and 1.5 on Qwen.',
        'Parameter editing scores vary by less than 3 points. In-context scores vary by about 9.',
        'SmolLM favors parameter editing in every topic. On Llama and Qwen, some topics favor in-context editing.',
        'Every model favors parameter editing on revision and in-context editing on expansion.'),
    'topic': (
        'How much does the lead vary by topic?',
        'Parameter editing leads by 2.2 to 9.5 points. The gap is widest in People and Chemistry.',
        'Pooling models hides some small losses within individual topics.',
        'Parameter editing scores are relatively stable. The largest gaps occur where in-context editing scores lowest.',
        'Revision favors parameter editing in every topic. Expansion is much closer and the winner varies by topic.'),
    'op': (
        'Does the winner change between revision and expansion?',
        'Yes. On shared metrics, parameter editing leads by 12.2 points on revision. In-context editing leads by 1.2 on expansion.',
        'All three models show the reversal. SmolLM has by far the largest revision advantage.',
        'The revision advantage is consistent. The smaller expansion advantage has exceptions.',
        'Both approaches score higher on expansion, but in-context editing gains much more.'),
    'kind': (
        'Does editing concepts or roles make a difference?',
        'Only a small one overall. Both approaches score slightly higher on concepts, leaving the gap nearly unchanged.',
        'The relative advantage on concepts versus roles changes direction across models.',
        'Similar averages hide large differences in some topics, in both directions.',
        'Both favor parameter editing on revision and narrowly favor in-context editing on expansion.'),
    'level': (
        'Does the advantage hold for assertions and axioms?',
        'Only for axioms. Parameter editing leads by 8.1 points there. In-context editing leads by 0.8 on assertions.',
        'All three models show a larger advantage for parameter editing on axioms. Only SmolLM also favors it on assertions.',
        'The stronger result for axioms holds across topics, though its size varies.',
        'The distinction persists in both operations. On expansion it changes which approach wins.'),
    'premise': (
        'How well does the same setup handle premise revision?',
        'Parameter editing scores 60.4% versus 39.6% for in-context editing. The gap is largest on conditional questions and small on joint consistency.',
        'All models favor parameter editing. The lead on Llama is more than double the lead on Qwen.',
        'One topic reverses the result. With only two records per topic, these estimates are fragile.',
        'Only ABox revision tests premise changes, so there is no expansion comparison.'),
}


def comparison_sections(d):
    winner, fixed, grid, ranks = select_peak(prepare(d))
    method, edit, fmt = winner
    main = fixed[~fixed.subtype.eq('set')]
    premise = fixed[fixed.subtype.eq('set') & fixed.inference.eq('premise')]
    if (winner != ('loco', 'choice', 'choice') or
            round(ranks[winner]['overall'][0], 1) != 84.7 or
            round(pack(main, 'overall')['values']['overall'][0], 1) != 85.3):
        raise ValueError('Review Peak performance findings for this cohort before publishing')
    matched = grid[grid.edit.eq(edit)]
    reference = evaluation(matched, fmt)
    cards = []
    for axis, (question, verdict, *notes) in COPY.items():
        focus, tree, frame = 'overall', TREE, main
        common = axis == 'op'
        if axis == 'premise':
            focus, frame = 'premise', premise
            tree = [(k, 0) for k in ('joint', 'conditional', 'forward', 'premise')]
        if axis == 'edit':
            frame = reference
            groups = breakdown(evaluation(grid, fmt), axis, focus)
        elif axis == 'fmtgroup':
            frame = reference
            groups = [dict(name=label(k), **pack(evaluation(matched, k), focus)) for k in FORMATS]
        elif axis in ('summary', 'premise'):
            groups = []
        else:
            groups = breakdown(frame, axis, focus, common)
        data = pack(frame, focus, common)
        if axis in ('edit', 'fmtgroup') and any(g['counts'] != data['counts'] for g in groups):
            raise ValueError('Unmatched modality comparison')
        cards.append(dict(id='peak-' + axis, question=question, verdict=verdict, notes=notes,
                          focus=focus, title=HEADINGS.get(axis, 'Metric'), groups=groups,
                          tree=[dict(key=k, label=NAMES[k], depth=depth) for k, depth in tree],
                          **data))
    peak = dict(id='peak', name='Peak performance', methods=[label(m) for m in METHODS], edit=label(edit),
                evaluation=label(fmt), candidates=len(ranks), cards=cards)
    peak_spreads(peak, main, premise, grid, matched, fmt)
    from assertions import assertion_section
    from axioms import box_section, reasoning_rows
    from roles import role_section
    from concepts import concept_section
    from propositional import proposition_section
    from invariance import invariance_section
    dl = reasoning_rows(main, d)
    from dl_hints import add_hints
    sections = peak, method_section(main, peak), assertion_section(main, d), box_section(main, dl), role_section(dl, main, d), concept_section(dl, d), proposition_section(main, d), invariance_section(main)
    add_hints(sections, main, dl, d)
    return sections


def method_section(main, peak):
    """One editor throughout each card, using exactly the summary cases."""
    cards = []
    for m, frame in buckets(main, 'method'):
        name = label(m)
        values = {k: [round(float(v), 5) for v in pair]
                  for k, pair in scores(frame).items() if k in NAMES}
        post, gold = values['overall']
        model_pairs = [(scores(f)['overall'], label(k)) for k, f in buckets(frame, 'model')]
        models = sorted(((a, k) for (a, b), k in model_pairs), reverse=True)
        ranking = ' > '.join(f'{model} ({value:.1f}%)' for value, model in models)
        topic_gaps = [a-b for _, f in buckets(frame, 'topic') for a, b in [scores(f)['overall']]]
        wins = sum(g > 0 for g in topic_gaps)
        topics = (f'{name} leads in {wins} of {len(topic_gaps)} topics. '
                  f'The gap ranges from {min(topic_gaps):+.1f} to {max(topic_gaps):+.1f} points.')
        ops, op_gaps = [], []
        for k, f in buckets(frame, 'op'):
            a, b = scores(f, common=True)['overall']
            op_gaps.append(a-b)
            ops.append(f'{label(k)} {a-b:+.1f}')
        operations = ' · '.join(ops) + ' points versus gold on shared metrics.'
        gaps = {NAMES[k].lower(): values[k][0]-values[k][1] for k in PARTS['overall']}
        best, worst = max(gaps, key=gaps.get), min(gaps, key=gaps.get)
        verdict = (f'{name} scores {post:.1f}% versus {gold:.1f}% for gold. '
                   f'It does best relative to gold on {best} ({gaps[best]:+.1f} points) '
                   f'and worst on {worst} ({gaps[worst]:+.1f}).')
        cards.append(dict(id='editor-' + m, method=name,
                          question=f'How does {name} compare with the in-context gold edit?',
                          verdict=verdict, notes=[ranking, topics, operations], groups=[],
                          spread=[spread('Score', [v for v, _ in models], post-gold,
                                         [a-b for (a, b), _ in model_pairs]),
                                  spread('Gap', topic_gaps, post-gold), spread('Gap', op_gaps, post-gold)],
                          focus='overall', tree=peak['cards'][0]['tree'], values=values,
                          counts=coverage(frame)))
    cards.sort(key=lambda c: -c['values']['overall'][0])
    cards.insert(0, family_card(main))
    return dict(id='by-method', name='Method rankings', edit=peak['edit'], evaluation=peak['evaluation'], cards=cards)


FAMILIES = (('ft', 'lora', 'loco'), ('alphaedit', 'rome'))
FAMILY_METRICS = ('locality', 'reasoning', 'invariance')


def family_scores(frame, common=False):
    methods = {m: scores(f, common=common) for m, f in buckets(frame, 'method')}
    result = {}
    for key in FAMILY_METRICS:
        for metric in [key, *PARTS[key]]:
            if common and metric == 'functional':
                continue
            result[metric] = [round(float(np.mean([methods[m][metric][0] for m in family])), 5)
                              for family in FAMILIES]
    return result


def family_card(main):
    values = family_scores(main)
    common = family_scores(main, common=True)
    groups, stats = [], []

    def gaps(scores_by_metric):
        return [scores_by_metric[k][0] - scores_by_metric[k][1] for k in FAMILY_METRICS]

    for axis in ('model', 'topic', 'op', 'box'):
        parts = [dict(name=label(k), values=family_scores(f, common=axis == 'op'))
                 for k, f in buckets(main, axis)]
        groups.append(parts)
        stat = spread('Family gap', [gaps(g['values']) for g in parts],
                      gaps(common if axis == 'op' else values))
        stat['labels'] = [NAMES[k] for k in FAMILY_METRICS]
        stats.append(stat)
    notes = ['The locality advantage is largest on Llama and smallest on Qwen. The reasoning gap varies less.',
             'The same family leads on each metric across all ten topics. The reasoning gap ranges from 13.0 to 17.2 points.',
             'The locality gap stays near seven points. Fine-tuning gains more on reasoning in expansion and on invariance in revision.',
             'Fine-tuning has its largest reasoning and invariance leads in TBox. RBox shows the smallest locality gap.']
    return dict(id='editor-families', question='How do fine-tuning and locate-and-edit methods compare on locality, reasoning and invariance?',
                notes=notes,
                verdict='Locate-and-edit methods preserve unrelated answers better. Fine-tuning methods do better on reasoning and invariance. All six cross-family method pairs follow this pattern overall.',
                counts=coverage(main[main.method.eq(METHODS[0])]), values=values,
                labels={key: NAMES[key] for key in values}, groups=groups, spread=stats)
