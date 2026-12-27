"""Paired changes from adding a hint to a reviewed post-edit DL prompt."""
from collections import defaultdict
from statistics import mean

import pandas as pd

from analysis import label
from concepts import KINDS as CONCEPTS
from extract import BASE
from peak import METHODS, coverage
from roles import KINDS as ROLES
from spread import AXES, spread

COLS = ['hp_' + s for s in ('p', 'pc', 'r', 'rc', 'b', 'bc')]
QUESTIONS = {
    'assertions': ('assertions', 'Do premise and rule hints help concept and role assertions differently?'),
    'boxes': ('axioms', 'How much do hints improve DL reasoning in each box?'),
    'matched': ('axioms', 'Do hints close the assertion–axiom gap for role chains and conceptual reasoning?'),
    'acquired': ('axioms', 'Which hints still help after successful direct acquisition?'),
    'roles': ('roles', 'Do hints narrow the gap between role chains, inverse and symmetry in RBox?'),
    'abox': ('concepts', 'Which hints help subsumption, existential and universal reasoning in ABox?'),
    'tbox': ('concepts', 'Which hints help each TBox reasoning subtype most?'),
}


FINDINGS = {
    'assertions': ('Concept assertions gain more in both comparisons. In expansion, premise hints add 39.0 points for concepts and 21.2 for roles. In revision, rule hints add 13.0 and 1.3 points respectively.',
                   'For concept assertions, only expansion has premise hints and only revision has rule hints. No concept assertion has both. See Operations to compare like with like.'),
    'boxes': ('Premise hints help all three boxes. RBox gains most (+25.3 points), followed by ABox (+21.3) and TBox (+18.9). RBox still finishes last.',
              'On questions with all three background hints, combined hints lead in ABox and TBox. Only role questions qualify in ABox. All RBox rule hints supply the edit.'),
    'matched': ('Premise hints roughly halve the ABox lead on role chains, from 23.5 to 11.3 points. For conceptual reasoning in expansion, the ABox lead falls from 30.4 to 17.9 points.',
                'Conceptual premise hints are available in ABox only for expansion. Only 33 TBox model–question pairs qualify for that comparison. In revision, background rule hints widen the conceptual ABox lead.'),
    'acquired': ('Premise hints still add 22.9 points in ABox, 19.5 in TBox and 28.0 in RBox. Getting the edited answer right directly still leaves substantial room to improve reasoning.',
                 'All five editors and the in-context gold edit had to get the direct question right for the same record and model. This selects an easier subset and does not establish why reasoning failed.'),
    'roles': ('In revision, premise hints narrow the inverse advantage over chains from 19.2 to 16.9 points. Symmetry starts below chains and nearly catches up, reaching 37.6% against 40.3%.',
              'Inverse and symmetry have premise hints only in revision. Use the Operations breakdown for this comparison. All RBox rule and combined hints repeat the edit.'),
    'abox': ('Universal reasoning gains most from premise hints in expansion (+53.0 points), overtaking subsumption. In revision, rule hints help existential reasoning most (+13.3 points).',
             'The two hints cover different operations. There are no combined hints for these questions, so the data cannot rank the hint types on identical examples.'),
    'tbox': ('On the same questions, rule hints lead for subsumption and universal reasoning. Premise hints lead for existential reasoning. Equivalence gains 21.8 points from premise hints.',
             'The first three comparisons require all three background hints. Equivalence has no background-only rule or combined hint. The matched samples are small, especially in expansion.'),
}


def summary(items):
    records = defaultdict(list)
    for rid, plain, hint in items:
        records[rid].append((plain, hint))
    scores = [tuple(map(mean, zip(*pairs))) for pairs in records.values()]
    plain, hint = [100 * mean(col) for col in zip(*scores)]
    misses = sum(a == 0 for _, a, b in items)
    fixed = sum(a == 0 and b == 1 for _, a, b in items)
    return dict(n=len(items), records=len(records), plain=round(plain, 5), hint=round(hint, 5),
                gain=round(hint-plain, 5), fixed=fixed, misses=misses)


def segment(name, frame):
    # Select once on unhinted results, before partitioning by available probe or axis.
    avg = frame.groupby(['method','rid'], observed=True).post.mean().groupby(level=0, observed=True).mean()
    method = next(m for m in METHODS if avg[m] == avg.max())
    chosen = frame[frame.method.eq(method)]
    data = defaultdict(list)
    for row in chosen.itertuples():
        for suffix, exposed in [('p', False), ('r', row.exposed), ('b', row.exposed)]:
            score = getattr(row, 'hp_' + suffix)
            if pd.isna(score):
                continue
            code = suffix + ('x' if exposed else '')
            gold = getattr(row, 'hp_' + suffix + 'c')
            data[code, 'control'].append((row.rid, row.context, row.context))
            for category in ['all', row.model, row.topic, row.op]:
                data[code, category, 'param'].append((row.rid, row.post, score))
                if not pd.isna(gold):
                    data[code, category, 'gold'].append((row.rid, row.context, gold))
    probes = {}
    for code in ['p','r','b','rx','bx']:
        if (code, 'all', 'param') not in data:
            continue
        def get(k):
            items = data.get((code, k, 'param'))
            if not items:
                return None
            control = data.get((code, k, 'gold'))
            return dict(**summary(items), gold=summary(control) if control else None)
        total = get('all')
        groups = []
        for axis in AXES:
            keys = sorted(chosen[axis].unique(), reverse=axis == 'op')
            parts = [dict(name=label(k), **get(k)) for k in keys if (code, k, 'param') in data]
            groups.append(dict(rows=parts, stat=spread('Gain', [p['gain'] for p in parts], total['gain'])))
        probes[code] = dict(**total, groups=groups, control=summary(data[code, 'control'])['plain'])
    # A head-to-head ranking requires a common cohort across all three hints.
    common = chosen[~chosen.exposed].dropna(subset=['hp_p','hp_r','hp_b'])
    matched = {}
    if len(common):
        for code in ('p','r','b'):
            matched[code] = summary(list(zip(common.rid, common.post, common['hp_'+code])))
    return dict(name=name, method=label(method), probes=probes, matched=matched)


def add_hints(sections, main, dl, d):
    if not all(k in dl for k in COLS):
        keys = ['rid', 'key', 'model', 'method', 'edit']
        dl = dl.merge(d.loc[d.qtype.eq('derived') & d.edit.eq('choice'), keys + COLS],
                      on=keys, validate='one_to_one')
    x, specs = hint_groups(dl, main[main.trained.eq(1)])
    append_cards(sections, x, specs)


def hint_groups(dl, direct):
    flags = pd.read_csv(BASE/'hint_flags.csv').pivot(index=['record_id','question_key'],
                                                    columns='hint_type', values='supplies_edit')
    x = dl.join(flags.rename_axis(index=['rid','key']), on=['rid','key'])
    if x.premise.eq(1).any() or (x.combined.notna() & x.combined.ne(x.rule)).any():
        raise ValueError('Recheck which hints expose edits')
    x['exposed'] = x.rule.eq(1)
    for col, flag in [('hp_p','premise'),('hp_r','rule'),('hp_b','combined')]:
        if (x[col].notna() & x[flag].isna()).any():
            raise ValueError('Missing hint exposure label')
        # Keep identical scored samples for every candidate editor per hint.
        n = x.groupby(['rid','key','model'], observed=True)[col].transform('count')
        x.loc[n.ne(len(METHODS)), col] = None
    acquired = direct.groupby(['rid','model'], observed=True)[['post','context']].min().min(axis=1).eq(1)
    x = x.join(acquired.rename('acquired'), on=['rid','model'])
    a,t,r = [x.box.eq(k) for k in ('abox','tbox','rbox')]
    c, chain = x.inference.eq('conceptual'), x.form.eq('chain')
    boxes = {'ABox':a, 'TBox':t, 'RBox':r}
    specs = {
        'assertions': {'Concept assertions': a & c, 'Role assertions': a & ~c},
        'boxes': boxes,
        'matched': {'ABox chains': a & chain, 'RBox chains': r & chain,
                    'ABox conceptual': a & c, 'TBox conceptual': t & c},
        'acquired': {k: mask & x.acquired for k,mask in boxes.items()},
        'roles': {v:r & x.form.eq(k) for k,v in ROLES.items() if k != 'none'},
        'abox': {v:a & c & x.form.eq(k) for k,v in CONCEPTS.items() if k != 'equivalence'},
        'tbox': {v:t & c & x.form.eq(k) for k,v in CONCEPTS.items()},
    }
    return x, specs


def append_cards(sections, x, specs):
    for key, masks in specs.items():
        section, question = QUESTIONS[key]
        rows = [segment(name, x[mask]) for name, mask in masks.items()]
        sample = x[pd.DataFrame(masks).any(axis=1) & x.method.eq(METHODS[0]) & x[['hp_p','hp_r','hp_b']].notna().any(axis=1)]
        verdict, caveat = FINDINGS[key]
        card = dict(id='hints-' + key, question=question, counts=coverage(sample), rows=rows,
                    verdict=verdict, caveat=caveat)
        next(s for s in sections if s['id']==section)['cards'].append(card)
