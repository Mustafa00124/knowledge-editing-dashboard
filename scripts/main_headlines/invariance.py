"""Compare the three invariance probes shared by revision and expansion."""
from analysis import label
from peak import METHODS, PARTS, buckets, coverage, pack
from spread import AXES, spread

TYPES = PARTS['invariance'][:3]
QUESTIONS = {
    'overall': ('Which is harder overall, invariance or DL reasoning?',
                'DL reasoning is harder in every group. Peak accuracy falls from 87.8% on invariance to 46.8% on DL reasoning. In-context gold editing drops from 77.6% to 54.5%.',
                ['The gap stays large across models. Llama has the smallest gap and Qwen the largest.',
                 'The gap is narrowest in Biology and widest in Mathematics.',
                 'DL reasoning improves more than invariance in expansion, narrowing the gap.',
                 'TBox has the smallest gap. RBox has the largest, despite its lower paraphrase scores.']),
    'paraphrase': ('Do paraphrases vary more by box than by model, topic or operation?',
                   'Yes. Peak accuracy exceeds 95% in ABox and TBox but falls to 37.2% in RBox. The revision–expansion difference nearly disappears when we exclude RBox.',
                   ['The three peak scores are within five points. In-context scores vary more.',
                    'History leads. Chemistry and Geography are both near 77%. Without RBox, every topic exceeds 93%.',
                    'Expansion leads by about 16 points. With ABox and TBox alone, both operations round to 96.5%.',
                    'Only RBox scores lower after parameter editing than with the edit in context.']),
    'contextual': ('How well does the edited answer survive distracting context?',
                   'Peak accuracy is 99.6% with distracting context, close to 100% on direct recall. In-context gold editing reaches 76.2%.',
                   ['All three models exceed 99% at peak. SmolLM trails the others in context.',
                    'People is the only topic below 100% at peak. In-context accuracy varies much more.',
                    'Both operations exceed 99% at peak. In context, expansion leads revision by about 36 points.',
                    'All three boxes are within one point at peak.']),
    'cross_lingual': ('How well does the edit transfer to Spanish and Chinese?',
                      'Peak cross-lingual accuracy is 83.2%, slightly below 85.7% in context. Spanish scores higher overall, but Qwen does better in Chinese.',
                      ['Llama and Qwen do better in context. SmolLM does better after parameter editing.',
                       'History leads and Biology trails. Spanish scores higher than Chinese in every topic.',
                       'Parameter editing leads in revision. In-context editing leads in expansion.',
                       'RBox leads after parameter editing and trails in context. ABox and TBox show the opposite pattern.']),
}


def comparison(f, key):
    def metric(t, name):
        result = pack(t, 'overall', common=True)
        peak, gold = result['values'][name]
        return dict(peak=peak, gold=gold, winners=result['winners'][name], counts=result['counts'])

    if key == 'overall':
        return {'Invariance': metric(f[f.qtype.isin(TYPES)], 'invariance'),
                'DL reasoning': metric(f[f.qtype.eq('derived')], 'derived')}
    if key == 'contextual':
        # Match the direct prompt to the same model and record as each distraction.
        probe = f[f.qtype.eq(key)]
        direct = f[f.qtype.eq('direct')].merge(probe[['rid', 'model']].drop_duplicates(),
                                               on=['rid', 'model'], validate='many_to_one')
        if len(probe) != len(direct):
            raise ValueError('Expected one contextual and direct prompt per model and record')
        return {'Contextual': metric(probe, key), 'Direct recall': metric(direct, 'direct')}
    if key == 'paraphrase':
        rows = {'Paraphrase': metric(f, key)}
        if f.box.nunique() > 1:
            rows['Without RBox'] = metric(f[f.box.ne('rbox')], key)
        return rows
    return {'Cross-lingual': metric(f, key),
            'Spanish': metric(f[f.base.eq('cross_lingual[es]')], key),
            'Chinese': metric(f[f.base.eq('cross_lingual[zh]')], key)}


def invariance_section(main):
    cards = []
    for key, (question, verdict, notes) in QUESTIONS.items():
        types = {'overall': TYPES + ['derived'], 'contextual': ['contextual', 'direct']}.get(key, [key])
        f = main[main.qtype.isin(types)]
        rows = comparison(f, key)
        groups, stats = [], []
        for axis in (*AXES, 'box'):
            parts = [dict(name=label(k), rows=comparison(t, key)) for k, t in buckets(f, axis)]
            groups.append(parts)
            if key == 'overall':
                def gaps(r):
                    return [r['Invariance'][m] - r['DL reasoning'][m] for m in ('peak', 'gold')]
                stat = spread('Invariance minus DL', [gaps(p['rows']) for p in parts], gaps(rows))
                stat['labels'] = ['Peak', 'In-context']
            else:
                name = next(iter(rows))
                scores = [p['rows'][name] for p in parts]
                stat = spread('Score', [s['peak'] for s in scores], rows[name]['peak'] - rows[name]['gold'],
                              [s['peak'] - s['gold'] for s in scores])
            stats.append(stat)
        cards.append(dict(id='inv-' + key, question=question, verdict=verdict, notes=notes,
                          counts=coverage(f[f.method.eq(METHODS[0])]), rows=rows, groups=groups, spread=stats))
    return dict(id='invariance', name='Invariance', cards=cards)
