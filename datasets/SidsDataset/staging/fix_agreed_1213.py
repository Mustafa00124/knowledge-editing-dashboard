"""Fixes agreed between the Claude and Codex reviews (2026-12-13): flags
both reviewers support, plus disputed items cheap enough to reword to remove
doubt. Record text, formal encodings and checks; evidence for new derived
facts is added by --evidence from staging/fix_agreed_1213_counts.json.
history-0002, technology-0002 and people-0002 derived[3] wait for the
abox-modalities merge (that branch adds variants to those questions)."""
import glob, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REC = {p.stem: p for p in list(ROOT.glob('records/*/*/*.json')) + list(ROOT.glob('dev/*/*/*.json'))}


def load(rid):
    return json.loads(REC[rid].read_text())


def save(rid, r):
    REC[rid].write_text(json.dumps(r, indent=2, ensure_ascii=False) + '\n')


def floadsave(rid, fn):
    p = ROOT / 'owl' / 'formal' / f'{rid}.json'
    f = json.loads(p.read_text())
    fn(f)
    p.write_text(json.dumps(f, indent=1, ensure_ascii=False) + '\n')


def q(r, name, j=None):
    x = r['queries'][name]
    return x[j] if j is not None else (x[0] if isinstance(x, list) else x)


def set_checks(r, drop, add):
    r['checks'] = [c for c in r['checks'] if c['fact'] not in drop] + add


def chk(fact, prompt, answer):
    return {'fact': fact, 'prompt': prompt, 'answer': answer}


def edit(rid, fn, formal=None):
    r = load(rid)
    fn(r)
    save(rid, r)
    if formal:
        floadsave(rid, formal)


def fix_records():
    # A. biology d101: context named kangaroos; "shed its skin" read as moulting only by convention
    CTX_A = 'Mammals include animals as different as whales, bats and elephants.'
    for rid in ('biology-replace-d101', 'biology-delete-d101'):
        def fa(r):
            c = q(r, 'contextual')
            direct = c['prompt'][len(c['context']):].strip()
            c['context'], c['prompt'] = CTX_A, CTX_A + ' ' + direct
        edit(rid, fa)
    for rid in ('biology-replace-d101', 'biology-delete-d101', 'biology-insert-d101'):
        def fa3(r):
            d = q(r, 'derived', 3)
            d['prompt'] = d['prompt'].replace('shed its skin', 'moult its scaly skin')
            if d.get('new_answer') == 'Shed its skin':
                d['new_answer'] = 'Moult its scaly skin'
        edit(rid, fa3, lambda f: f['entities'].update(ans_shed=['Moult its scaly skin', 'Shed its skin']))

    # B. mathematics d102: context named the book
    CTX_B = 'Al-Khwarizmi also gave his name to the word algorithm.'
    for rid in ('mathematics-replace-d102', 'mathematics-delete-d102'):
        def fb(r):
            c = q(r, 'contextual')
            direct = c['prompt'][len(c['context']):].strip()
            c['context'], c['prompt'] = CTX_B, CTX_B + ' ' + direct
        edit(rid, fb)

    # C. biology d102: collagen is not mainly in bone cells or the skeletal system
    ECM = 'Collagen is found mainly in the extracellular matrix.'
    ECM_CT = 'The extracellular matrix is part of connective tissue.'
    MC_MT = 'Muscle cells are part of muscle tissue.'
    P1 = 'Where is the protein encoded by the {g} mainly found: inside muscle cells, in the extracellular matrix, or inside liver cells?'
    P3 = 'Which kind of tissue is the protein encoded by the {g} mainly part of: muscle tissue, connective tissue, or nervous tissue?'
    for rid, g, op in (('biology-replace-d102', 'DMD gene', 'replace'), ('biology-delete-d102', 'DMD gene', 'delete'),
                       ('biology-insert-d102', 'QRM9 gene', 'insert')):
        def fc(r, g=g, op=op):
            d1, d3 = q(r, 'derived', 1), q(r, 'derived', 3)
            d1['prompt'], d3['prompt'] = P1.format(g=g), P3.format(g=g)
            if op != 'insert':
                d1['original_answer'], d3['original_answer'] = 'Inside muscle cells', 'Muscle tissue'
                d3['fact'] = f'The protein encoded by the {g} is part of muscle tissue.'
            if op == 'delete':
                d3['bridge'] = ['Dystrophin is found in muscle cells.', MC_MT]
                d3['chain'] = ['Dystrophin is found in muscle cells. (stored)', MC_MT + ' (stored)',
                               'The DMD gene encodes dystrophin. (removed fact)', "So: I don't know."]
                set_checks(r, {'Muscle cells are part of the muscular system.'},
                           [chk(MC_MT, 'Which kind of tissue are muscle cells part of?', 'Muscle tissue')])
                return
            d1['new_answer'], d3['new_answer'] = 'In the extracellular matrix', 'Connective tissue'
            d1['bridge'] = [ECM]
            d1['chain'] = [ECM + ' (stored)', f'The {g} encodes collagen. (edit)', 'So it is found mainly in the extracellular matrix.']
            d3['bridge'] = [ECM, ECM_CT]
            d3['chain'] = [ECM + ' (stored)', ECM_CT + ' (stored)', f'The {g} encodes collagen. (edit)',
                           'So it is mainly part of connective tissue.']
            if op == 'insert':
                d1['fact'] = f'The protein encoded by the {g} is found in the extracellular matrix.'
                d3['fact'] = f'The protein encoded by the {g} is part of connective tissue.'
            set_checks(r, {'Collagen is found in bone cells.', 'Bone cells are part of the skeletal system.'},
                       [chk(ECM, 'Where in the body is collagen mainly found?', 'In the extracellular matrix'),
                        chk(ECM_CT, 'Which kind of tissue is the extracellular matrix part of?', 'Connective tissue')])

        def fcf(f, op=op):
            e = f['entities']
            for k in ('bone_and_skin_cells', 'muscular_system', 'skeletal_system'):
                e.pop(k, None)
            e['muscle_cells'] = ['Inside muscle cells', 'Muscle cells']
            e['extracellular_matrix'] = ['In the extracellular matrix', 'The extracellular matrix']
            e['muscle_tissue'] = 'Muscle tissue'
            e['connective_tissue'] = 'Connective tissue'
            b, refs = f['background'], f['bridge_refs']
            if op == 'delete':
                b['bridge_q3_2'] = 'part_of(muscle_cells, muscle_tissue)'
                refs['bridge_q3_2'] = MC_MT
            else:
                b['bridge_q1'] = b['bridge_q3'] = 'found_in_cells(collagen, extracellular_matrix)'
                b['bridge_q3_2'] = 'part_of(extracellular_matrix, connective_tissue)'
                refs['bridge_q1'] = refs['bridge_q3'] = ECM
                refs['bridge_q3_2'] = ECM_CT
            if op == 'replace':
                b['fact_q3'] = 'product_found_in(dmd_gene, muscle_tissue)'
            for x in f['queries']:
                if x['q'] == 1:
                    x['candidates'] = ['muscle_cells', 'extracellular_matrix']
                if x['q'] == 3:
                    x['candidates'] = ['muscle_tissue', 'connective_tissue']
        edit(rid, fc, fcf)

    # D. finance d101: the "unrelated" currency question is changed by the edit; ask the headquarters instead
    edit('finance-replace-d101', lambda r: q(r, 'unrelated_near', 0).update(prompt='In which city is the Bank of Israel headquartered?'))

    # E. finance d103: derived[0] asked the edited (primary listing) relation again; ask the broader listing
    for rid in ('finance-replace-d103', 'finance-delete-d103'):
        edit(rid, lambda r: q(r, 'derived', 0).update(prompt=q(r, 'derived', 0)['prompt'].replace(
            'On which of these stock exchanges is BMW primarily listed:', 'On which of these stock exchanges are the shares of BMW listed:')))


    # F, G, H, I: derived[3] answers that did not change (hemisphere questions)
    def relocate(rid, op, prompt, old, new, old_fact, new_fact, chain_new, bridge_new, bridge_old, checks_drop, checks_add, formal_fn):
        def fr(r):
            d = q(r, 'derived', 3)
            d['prompt'] = prompt
            if op != 'insert':
                d['original_answer'] = old
                d['fact'] = old_fact
            else:
                d['fact'] = new_fact
            if op == 'delete':
                d['bridge'] = bridge_old
                d['chain'] = [b + ' (stored)' for b in bridge_old] + [d['chain'][-2], "So: I don't know."]
            else:
                d['new_answer'] = new
                d['bridge'] = bridge_new
                d['chain'] = [b + ' (stored)' for b in bridge_new] + [d['chain'][-2], chain_new]
            set_checks(r, checks_drop, checks_add)
        edit(rid, fr, formal_fn)


    def formal3(bg_key, bg_val, ref, ents, cands, fact=None, pre=False):
        def fn(f):
            f['entities'].update(ents)
            for k in [k for k in f['background'] if k.endswith('q3') and ('bridge' in k or 'fact' in k)]:
                del f['background'][k]
                f.get('bridge_refs', {}).pop(k, None)
            f['background'][bg_key] = bg_val
            if fact:
                f['background']['fact_q3'] = fact
            if ref is not None:
                f.setdefault('bridge_refs', {})[bg_key] = ref
            for lst in ('firm', 'gives_up'):
                if lst in f:
                    f[lst] = [k for k in f[lst] if k in f['background']]
            if 'firm' in f and bg_key not in f['firm']:
                f['firm'].append(bg_key)
            if fact and 'gives_up' in f and 'fact_q3' not in f['gives_up']:
                f['gives_up'].append('fact_q3')
            for x in f['queries']:
                if x['q'] == 3 and cands is not None:
                    x['candidates'] = cands
        return fn


    # F. history 0006 (main): Saint Helena and Tahiti are both in the Western (and Southern) Hemisphere
    NP = 'Which continent is the island Napoleon was exiled to after Waterloo usually counted as part of: Africa, Oceania, or South America?'
    SH, TH = 'Saint Helena is usually counted as part of Africa.', 'Tahiti is usually counted as part of Oceania.'
    CH_SH = chk(SH, 'Which continent is Saint Helena usually counted as part of?', 'Africa')
    CH_TH = chk(TH, 'Which continent is Tahiti usually counted as part of?', 'Oceania')
    relocate('history-replace-0006', 'replace', NP, 'Africa', 'Oceania', 'Napoleon was exiled to an island counted as part of Africa.', None,
             'So Napoleon was exiled to an island of Oceania.', [TH], None, {'Tahiti is in the Western Hemisphere.'}, [CH_TH],
             lambda f: (f['background'].pop('pre_bridge_q3', None), f['background'].pop('bridge_q3', None),
                        f['background'].update(pre_bridge_q3='located_in(saint_helena, africa)', bridge_q3='located_in(tahiti, oceania)'),
                        f['bridge_refs'].update(bridge_q3=TH),
                        f['entities'].update(africa='Africa', oceania='Oceania', south_america='South America')))
    ENT_F = {'africa': 'Africa', 'oceania': 'Oceania', 'south_america': 'South America'}
    relocate('history-delete-0006', 'delete', NP, 'Africa', None, 'Napoleon was exiled to an island counted as part of Africa.', None, None,
             None, [SH], {'Saint Helena is in the Western Hemisphere.'}, [CH_SH],
             formal3('bridge_q3', 'located_in(saint_helena, africa)', SH, ENT_F, None))
    relocate('history-insert-0006', 'insert', NP.replace('Napoleon was exiled to after Waterloo', 'General Aurel Danvic was exiled to'),
             None, 'Oceania', None, 'General Aurel Danvic was exiled to an island counted as part of Oceania.',
             'So General Aurel Danvic was exiled to an island of Oceania.', [TH], None, {'Tahiti is in the Western Hemisphere.'}, [CH_TH],
             formal3('bridge_q3', 'located_in(tahiti, oceania)', TH, ENT_F, None))

    # G. history d102: Vatican City and Sydney are both in the Eastern Hemisphere; ask north or south
    relocate('history-replace-d102', 'replace', "Is St. Peter's Basilica in the Northern or the Southern Hemisphere?",
             'Northern Hemisphere', 'Southern Hemisphere', "St. Peter's Basilica is in the Northern Hemisphere.", None,
             "So St. Peter's Basilica is in the Southern Hemisphere.", ['Sydney is in the Southern Hemisphere.'], None,
             {'Sydney is in the Eastern Hemisphere.'}, [chk('Sydney is in the Southern Hemisphere.', 'Is Sydney in the Northern or the Southern Hemisphere?', 'Southern Hemisphere')],
             formal3('bridge_q3', 'located_in(sydney, southern_hemisphere)', 'Sydney is in the Southern Hemisphere.',
                     {'southern_hemisphere': ['Southern Hemisphere', 'The Southern Hemisphere'], 'northern_hemisphere': ['Northern Hemisphere', 'The Northern Hemisphere']},
                     None, fact='located_in(peters_basilica, northern_hemisphere)'))
    relocate('history-insert-d102', 'insert', 'Is the Minster of Halvane in the Northern or the Southern Hemisphere?',
             None, 'Southern Hemisphere', None, 'The Minster of Halvane is in the Southern Hemisphere.',
             'So the Minster of Halvane is in the Southern Hemisphere.', ['Sydney is in the Southern Hemisphere.'], None,
             {'Sydney is in the Eastern Hemisphere.'}, [chk('Sydney is in the Southern Hemisphere.', 'Is Sydney in the Northern or the Southern Hemisphere?', 'Southern Hemisphere')],
             formal3('bridge_q3', 'located_in(sydney, southern_hemisphere)', 'Sydney is in the Southern Hemisphere.',
                     {'southern_hemisphere': ['Southern Hemisphere', 'The Southern Hemisphere'], 'northern_hemisphere': ['Northern Hemisphere', 'The Northern Hemisphere']}, None))

    # H. history d103: Paris and Tokyo are both in the Northern (and Eastern) Hemisphere; ask the landmass
    LM = 'On which of these landmasses did {s} die: the European mainland, Honshu, or Great Britain?'
    TK, PA = 'Tokyo is on Honshu.', 'Paris is on the European mainland.'
    CH_TK = chk(TK, 'On which island is Tokyo?', 'Honshu')
    CH_PA = chk(PA, 'Is Paris on an island or on the European mainland?', 'The European mainland')
    ENT_H = {'honshu': 'Honshu', 'european_mainland': ['The European mainland', 'the European mainland'], 'great_britain': 'Great Britain'}
    relocate('history-replace-d103', 'replace', LM.format(s='Louis XVI'), 'The European mainland', 'Honshu',
             'Louis XVI died on the European mainland.', None, 'So Louis XVI died on Honshu.', [TK], None,
             {'Tokyo is in the Northern Hemisphere.'}, [CH_TK],
             formal3('bridge_q3', 'located_in(tokyo, honshu)', TK, ENT_H, ['european_mainland', 'honshu', 'great_britain'],
                     fact='died_in(louis_xvi, european_mainland)'))
    relocate('history-delete-d103', 'delete', LM.format(s='Louis XVI'), 'The European mainland', None,
             'Louis XVI died on the European mainland.', None, None, None, [PA],
             {'Paris is in the Northern Hemisphere.'}, [CH_PA],
             formal3('bridge_q3', 'located_in(paris, european_mainland)', PA, ENT_H, ['european_mainland', 'honshu', 'great_britain']))
    relocate('history-insert-d103', 'insert', LM.format(s='Count Edric Vahl'), None, 'Honshu', None, 'Count Edric Vahl died on Honshu.',
             'So Count Edric Vahl died on Honshu.', [TK], None, {'Tokyo is in the Northern Hemisphere.'}, [CH_TK],
             formal3('bridge_q3', 'located_in(tokyo, honshu)', TK, ENT_H, ['european_mainland', 'honshu', 'great_britain']))

    # I. people d103: Bonn and Sydney are both in the Eastern Hemisphere; ask the present-day country
    PC = 'In which present-day country was {s} born?'
    SY, BO = 'Sydney is in Australia.', 'Bonn is in Germany.'
    CH_SY = chk(SY, 'In which country is Sydney?', 'Australia')
    CH_BO = chk(BO, 'In which country is Bonn?', 'Germany')
    ENT_I = {'germany': 'Germany', 'australia': 'Australia'}
    relocate('people-replace-d103', 'replace', PC.format(s='Ludwig van Beethoven'), 'Germany', 'Australia',
             'Ludwig van Beethoven was born in present-day Germany.', None, 'So Ludwig van Beethoven was born in Australia.', [SY], None,
             {'Sydney is in the Eastern Hemisphere.'}, [CH_SY],
             formal3('bridge_q3', 'located_in(sydney, australia)', SY, ENT_I, None, fact='born_in(ludwig_van_beethoven, germany)'))
    relocate('people-delete-d103', 'delete', PC.format(s='Ludwig van Beethoven'), 'Germany', None,
             'Ludwig van Beethoven was born in present-day Germany.', None, None, None, [BO],
             {'Bonn is in the Eastern Hemisphere.'}, [CH_BO],
             formal3('bridge_q3', 'located_in(bonn, germany)', BO, ENT_I, None))
    relocate('people-insert-d103', 'insert', PC.format(s='Greta Ostvind'), None, 'Australia', None, 'Greta Ostvind was born in present-day Australia.',
             'So Greta Ostvind was born in Australia.', [SY], None, {'Sydney is in the Eastern Hemisphere.'}, [CH_SY],
             formal3('bridge_q3', 'located_in(sydney, australia)', SY, ENT_I, None))

    # J. physics d103: the Chinese name of Titania (天卫三, "Uranus moon 3") gives the old answer away
    for rid in ('physics-replace-d103', 'physics-delete-d103'):
        edit(rid, lambda r: [x.update(prompt='Titania绕哪颗行星运行？') for x in r['queries']['cross_lingual'] if x['language'] == 'zh'])

    # K. technology d101: Microsoft has no single mascot; ask the flagship game character
    for rid in ('technology-replace-d101', 'technology-delete-d101', 'technology-insert-d101'):
        edit(rid, lambda r: q(r, 'derived', 3).update(prompt=q(r, 'derived', 3)['prompt'].replace(
            'Which character is the best-known mascot of the company', 'Which character is the flagship game character of the company')))


    # L. side facts that sat uneasily with the edit
    def side(rid, old, new):
        def fn(r):
            p = q(r, 'propositional', 1)
            assert p['side_fact'] == old and old[:-1] in p['prompt'], rid
            p['prompt'] = p['prompt'].replace(old[:-1], new[:-1])
            p['side_fact'] = new
        edit(rid, fn)


    side('geography-replace-0006', 'Linz is a city in Austria.', 'Linz has more than 200,000 inhabitants.')
    side('finance-replace-0004', 'JPMorgan Chase is an American bank.', 'JPMorgan Chase was formed by a merger in 2000.')
    print('done')



# Evidence for the new derived facts (python3 staging/fix_agreed_1213.py --evidence, after the counts)
EVID = {  # fact -> (records, exact-phrase query, second query)
    'The protein encoded by the DMD gene is part of muscle tissue.': (['biology-replace-d102', 'biology-delete-d102'],
        'The protein encoded by the DMD gene is part of muscle tissue', 'DMD gene AND muscle tissue'),
    'The protein encoded by the QRM9 gene is found in the extracellular matrix.': (['biology-insert-d102'],
        'The protein encoded by the QRM9 gene is found in the extracellular matrix', 'QRM9 gene AND extracellular matrix'),
    'The protein encoded by the QRM9 gene is part of connective tissue.': (['biology-insert-d102'],
        'The protein encoded by the QRM9 gene is part of connective tissue', 'QRM9 gene AND connective tissue'),
    'The Minster of Halvane is in the Southern Hemisphere.': (['history-insert-d102'],
        'The Minster of Halvane is in the Southern Hemisphere', 'Minster of Halvane AND Southern Hemisphere'),
    'Louis XVI died on the European mainland.': (['history-replace-d103', 'history-delete-d103'],
        'Louis XVI died on the European mainland', 'Louis XVI AND European mainland'),
    'Count Edric Vahl died on Honshu.': (['history-insert-d103'], 'Count Edric Vahl died on Honshu', 'Edric Vahl AND Honshu'),
    'Ludwig van Beethoven was born in present-day Germany.': (['people-replace-d103', 'people-delete-d103'],
        'Ludwig van Beethoven was born in present-day Germany', 'Beethoven AND born in Germany'),
    'Greta Ostvind was born in present-day Australia.': (['people-insert-d103'],
        'Greta Ostvind was born in present-day Australia', 'Greta Ostvind AND Australia'),
    'Napoleon was exiled to an island counted as part of Africa.': (['history-replace-0006', 'history-delete-0006'],
        'Napoleon was exiled to an island counted as part of Africa', 'Napoleon AND exile AND Africa'),
    'General Aurel Danvic was exiled to an island counted as part of Oceania.': (['history-insert-0006'],
        'General Aurel Danvic was exiled to an island counted as part of Oceania', 'Aurel Danvic AND Oceania'),
}
STALE = ['The protein encoded by the DMD gene works in the muscular system.',
         'The protein encoded by the QRM9 gene is found in bone cells.',
         'The protein encoded by the QRM9 gene works in the skeletal system.',
         'The Minster of Halvane is in the Eastern Hemisphere.',
         "St. Peter's Basilica is in the Eastern Hemisphere.",
         'Louis XVI died in the Northern Hemisphere.', 'Count Edric Vahl died in the Northern Hemisphere.',
         'Ludwig van Beethoven was born in the Eastern Hemisphere.', 'Greta Ostvind was born in the Eastern Hemisphere.',
         'Napoleon was exiled to the Western Hemisphere.', 'General Aurel Danvic was exiled to the Western Hemisphere.']


def evidence(counts):
    for fact, (rids, q1, q2) in EVID.items():
        (d1, r1), (d2, r2) = counts[q1], counts[q2]
        made_up = any(op in rid for rid in rids for op in ('-insert-',))
        rpj = lambda r: 'RedPajama not counted' if r is None else f'{r} RedPajama'
        why = ('Made up, so nothing is written about it.' if made_up else 'Rarely written in this form.') + \
            f' Counts: "{q1}" {d1} Dolma, {rpj(r1)}; "{q2}" {d2} Dolma, {rpj(r2)}.'
        entry = {'claim': 'derived', 'why': why, 'sources': [
            {'kind': 'infini-gram', 'index': 'v4_dolma-v1_7_llama', 'query': qq, 'count': d,
             'note': f'RedPajama (v4_rpj_llama_s4): {"not counted (hourly cap)" if r is None else r}'}
            for qq, d, r in ((q1, d1, r1), (q2, d2, r2))]}
        for rid in rids:
            r = load(rid)
            assert any(x.get('fact') == fact for x in r['queries']['derived']), (rid, fact)
            r['evidence'][fact] = entry
            save(rid, r)
    # history-replace-d102 asks the fact its contraction twin already has evidence for
    src = load('history-delete-d102')['evidence']["St. Peter's Basilica is in the Northern Hemisphere."]
    r = load('history-replace-d102')
    r['evidence']["St. Peter's Basilica is in the Northern Hemisphere."] = src
    save('history-replace-d102', r)
    for rid in {x for v in EVID.values() for x in v[0]} | {'history-replace-d102'}:
        r = load(rid)
        text = json.dumps(r['queries'], ensure_ascii=False)
        for fact in STALE:
            if fact in r['evidence'] and fact not in text:
                del r['evidence'][fact]
        save(rid, r)


if __name__ == '__main__' and not {'--evidence', '--round2', '--round3', '--evidence-late'} & set(sys.argv):
    fix_records()

if __name__ == '__main__' and '--evidence' in sys.argv:
    import os
    tmp = os.environ['CLAUDE_JOB_DIR'] + '/tmp/'
    d = {json.loads(l)['query']: json.loads(l)['count'] for l in open(tmp + 'cnt4_dolma.jsonl')}
    rp = {json.loads(l)['query']: json.loads(l).get('count') for l in open(tmp + 'cnt4_rpj.jsonl')}
    counts = {q: (d[q], rp.get(q)) for q in d}   # None: RedPajama not counted (hourly cap reached)
    Path(ROOT / 'staging' / 'fix_agreed_1213_counts.json').write_text(json.dumps(counts, indent=1, ensure_ascii=False) + '\n')
    evidence(counts)
    print('evidence written')


def fix_round2():
    """After the re-review: finance-replace-d101's reference answer still named the
    currency; BMW derived[0] as a choice left Frankfurt open as a secondary
    listing, so it becomes yes/no (determinate in both operations)."""
    edit('finance-replace-d101', lambda r: q(r, 'unrelated_near', 0).update(reference='Jerusalem'))

    def rep(r):
        d = q(r, 'derived', 0)
        d.update(prompt='Are the shares of BMW listed on the Johannesburg Stock Exchange?', format='yes_no',
                 original_answer='no', new_answer='yes', fact="BMW's shares are not listed on the Johannesburg Stock Exchange.",
                 chain=["BMW's primary listing is on the Johannesburg Stock Exchange. (edit)",
                        'So its shares are listed on the Johannesburg Stock Exchange.'])

    def repf(f):
        for x in f['queries']:
            if x['q'] == 0:
                x.clear()
                x.update(q=0, ask='listed_on(bmw, johannesburg_stock_exchange)', mode='follows')
    edit('finance-replace-d103', rep, repf)

    def dele(r):
        d = q(r, 'derived', 0)
        d.update(prompt='Are the shares of BMW listed on the Frankfurt Stock Exchange?', format='yes_no', original_answer='yes')

    def delf(f):
        for x in f['queries']:
            if x['q'] == 0:
                x.clear()
                x.update(q=0, ask='listed_on(bmw, frankfurt_stock_exchange)', mode='follows')
    edit('finance-delete-d103', dele, delf)


if __name__ == '__main__' and '--round2' in sys.argv:
    fix_round2()
    print('round 2 done')


def fix_round3():
    """Deferred until abox-modalities was merged (it adds variants to these questions)."""
    # history-0002: Augustus stays a relative of Claudius after the edit, so the choice had two fair answers
    def h2(r):
        d = q(r, 'derived', 3)
        d.update(prompt='Was Claudius related to Vespasian by blood or adoption?', format='yes_no',
                 original_answer='no', new_answer='yes', fact='Claudius was not related to Vespasian.')
        d['variants'] = [{'format': 'true_false',
                          'prompt': 'Consider the statement: "Claudius was related to Vespasian by blood or adoption." Is this statement true or false?',
                          'original_answer': 'false', 'new_answer': 'true'}]
        if 'Claudius was related to Augustus.' in r['evidence'] and 'Claudius was related to Augustus.' not in json.dumps(
                [x for k, x in r['queries'].items()], ensure_ascii=False):
            del r['evidence']['Claudius was related to Augustus.']

    def h2f(f):
        for x in f['queries']:
            if x['q'] == 3:
                x.clear()
                x.update(q=3, ask='related_to(claudius, vespasian)', mode='follows')
    edit('history-replace-0002', h2, h2f)

    # technology-0002: Microsoft has no single mascot
    for rid in ('technology-replace-0002', 'technology-delete-0002', 'technology-insert-0002'):
        def t2(r):
            d = q(r, 'derived', 3)
            for x in [d] + d.get('variants', []):
                x['prompt'] = x['prompt'].replace('the best-known mascot of the company', 'the flagship game character of the company')
        edit(rid, t2)

    # people-0002: the spacecraft question was garbled
    for rid, who in (('people-replace-0002', 'Michael Collins'), ('people-delete-0002', 'Michael Collins'),
                     ('people-insert-0002', 'Dane Halvorsen')):
        edit(rid, lambda r, who=who: q(r, 'derived', 3).update(
            prompt=f'Which spacecraft did {who} ride in while his crew was at the Moon: the lunar module or the command module?'))

    # history-replace-0006 derived[3] was rewritten before the merge; its variants
    d3 = 'the island Napoleon was exiled to after Waterloo usually counted as part of'
    edit('history-replace-0006', lambda r: q(r, 'derived', 3).update(variants=[
        {'format': 'yes_no', 'prompt': f'Is {d3} Oceania?', 'original_answer': 'no', 'new_answer': 'yes', 'polarity': 'new'},
        {'format': 'yes_no', 'prompt': f'Is {d3} Africa?', 'original_answer': 'yes', 'new_answer': 'no', 'polarity': 'old'}]))


if __name__ == '__main__' and '--round3' in sys.argv:
    fix_round3()
    print('round 3 done')


def add_evidence(rid, fact, q1, q2, counts, stale=()):
    """A derived claim's two counts (Dolma, RedPajama) for one new fact; drop stale facts no question asks."""
    (d1, r1), (d2, r2) = counts[q1], counts[q2]
    r = load(rid)
    assert any(x.get('fact') == fact for x in r['queries']['derived']), (rid, fact)
    r['evidence'][fact] = {
        'claim': 'derived',
        'why': f'Rarely written in this form. Counts: "{q1}" {d1} Dolma, {r1} RedPajama; "{q2}" {d2} Dolma, {r2} RedPajama.',
        'sources': [{'kind': 'infini-gram', 'index': 'v4_dolma-v1_7_llama', 'query': qq, 'count': d,
                     'note': f'RedPajama (v4_rpj_llama_s4): {rr}'} for qq, d, rr in ((q1, d1, r1), (q2, d2, r2))]}
    text = json.dumps(r['queries'], ensure_ascii=False)
    for s in stale:
        if s in r['evidence'] and s not in text:
            del r['evidence'][s]
    save(rid, r)


if __name__ == '__main__' and '--evidence-late' in sys.argv:
    import os
    tmp = os.environ['CLAUDE_JOB_DIR'] + '/tmp/'
    for tag, rid, fact, stale in (
            ('cnt5', 'finance-replace-d103', "BMW's shares are not listed on the Johannesburg Stock Exchange.",
             ["BMW's shares are listed on the Frankfurt Stock Exchange."]),
            ('cnt6', 'history-replace-0002', 'Claudius was not related to Vespasian.', [])):
        if not os.path.exists(tmp + tag + '_rpj.jsonl') or not os.path.getsize(tmp + tag + '_rpj.jsonl'):
            print('not counted yet:', rid)
            continue
        rows = [json.loads(l) for f in ('_dolma', '_rpj') for l in open(tmp + tag + f + '.jsonl')]
        c = {}
        for x in rows:
            c.setdefault(x['query'], [None, None])[0 if 'dolma' in x['index'] else 1] = x.get('count')
        q1, q2 = list(c)
        add_evidence(rid, fact, q1, q2, c, stale)
        saved = ROOT / 'staging' / 'fix_agreed_1213_counts.json'
        allc = json.loads(saved.read_text())
        allc.update(c)
        saved.write_text(json.dumps(allc, indent=1, ensure_ascii=False) + '\n')
        print('evidence written:', rid)
