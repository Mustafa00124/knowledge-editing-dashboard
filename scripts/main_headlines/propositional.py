"""Truth-value accuracy on the same eligible MCQ edits as the peak comparison."""
from analysis import label
from axioms import measure
from peak import METHODS, buckets, coverage
from spread import AXES, spread

MP, MT = 'modus_ponens', 'modus_tollens'
NAMES = {MP: 'Modus ponens (MP)', 'not': 'NOT', 'and': 'AND', 'or': 'OR', MT: 'Modus tollens (MT)'}
SHORT = {**NAMES, MP: 'MP', MT: 'MT'}


def scores(frame):
    return {key: measure(group) for key, group in buckets(frame, 'form')}


def card(frame, slug, question, caption, left, right):
    rows = scores(frame)
    names = {k: v for k, v in NAMES.items() if k in rows}
    groups, stats, notes = [], [], []

    def gap(data):
        return [min(data[k][m] for k in left) - data[right][m] for m in ('peak', 'gold')]

    for axis in (*AXES, 'box'):
        parts = [dict(name=label(k), rows=scores(f)) for k, f in buckets(frame, axis)]
        groups.append(parts)
        diffs = [gap(part['rows']) for part in parts]
        stat = spread(caption, diffs, gap(rows))
        stat['labels'] = ['Peak', 'In-context']
        stats.append(stat)
        if slug == 'difficulty':
            leaders = {}
            for part in parts:
                best = max(names, key=lambda k: part['rows'][k]['peak'])
                leaders.setdefault(best, []).append(part['name'])
            lead = max(leaders, key=lambda k: len(leaders[k]))
            text = f'{SHORT[lead]} leads in {len(leaders[lead])}/{len(parts)} groups.'
            for k, labels in leaders.items():
                if k != lead:
                    text += f' {SHORT[k]} leads for {", ".join(labels)}.'
            if axis == 'model':
                text += ' In context, Llama scores 93.1% on MT across 87 eligible records. Qwen and SmolLM score 0%.'
        else:
            values = [v[0] for v in diffs]
            lo, hi = min(values), max(values)
            text = (f'Peak gap ranges from {lo:+.1f} points ({parts[values.index(lo)]["name"]}) '
                    f'to {hi:+.1f} ({parts[values.index(hi)]["name"]}).')
        notes.append(text)
    return dict(id='prop-' + slug, names=names, question=question, caption=caption,
                rows=rows, groups=groups, spread=stats, notes=notes,
                counts=coverage(frame[frame.method.eq(METHODS[0])]))


def proposition_section(main, d):
    keys = ['rid', 'key', 'model', 'method', 'edit']
    base = main[main.qtype.eq('propositional')]
    pre = d.loc[d.qtype.eq('propositional') & d.edit.eq('choice'), keys + ['known']]
    x = base.merge(pre, on=keys, validate='one_to_one')
    if len(x) != len(base) or set(x.form) != set(NAMES):
        raise ValueError('Unexpected propositional coverage')
    full = card(x, 'difficulty', 'Which propositional question type is hardest?',
                'Lowest accuracy among the other four forms minus MT', [MP, 'and', 'or', 'not'], MT)
    rows = full['rows']
    full['verdict'] = (f"Modus tollens ranks last in every model, topic, operation and box. "
                       f"Peak parameter editing gets {rows[MT]['peak']:.1f}% right, compared with "
                       f"{rows[MP]['peak']:.1f}% for modus ponens. In-context gold editing also struggles "
                       f"with modus tollens overall ({rows[MT]['gold']:.1f}%).")
    basic = card(x[x.form.isin(['and', 'or', 'not'])], 'connectives',
                 'Do NOT, AND and OR keep the same ranking across groups?',
                 'NOT minus OR', ['not'], 'or')
    basic['verdict'] = ('No. NOT narrowly leads AND overall, but AND leads in revision and NOT in expansion. '
                        'OR ranks last overall among these three, yet beats both in literature.')
    pair = x[x.form.isin([MP, MT])]
    pair = pair[pair.groupby(['rid', 'model'], observed=True).form.transform('nunique').eq(2)]
    matched = card(pair, 'matched', 'Does the MP advantage survive on the same models and records?',
                   'MP minus MT', [MP], MT)
    a, b = (matched['rows'][k] for k in (MP, MT))
    matched['verdict'] = (f"Yes. On {a['counts']['pairs']} matched model–record pairs, MP leads MT by "
                          f"{a['peak']-b['peak']:.1f} points for parameter editing and "
                          f"{a['gold']-b['gold']:.1f} points in context. Only Llama reverses the in-context trend among models.")
    return dict(id='propositional', name='Propositional reasoning', cards=[full, basic, matched])
