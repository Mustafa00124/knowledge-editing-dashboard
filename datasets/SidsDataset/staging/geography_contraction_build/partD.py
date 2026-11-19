from common import *
from partB import formal_from_replace

AXIOM_EV = {'claim': 'stored', 'why': 'The original role axiom as catalogued in RELATIONS.md; an axiom, not a corpus sentence, so there is no count.', 'sources': []}

def rbox_edit(statement, axiom, subject, obj):
    return {'statement': statement, 'axiom': axiom, 'subject': subject, 'object': obj, 'original': statement}

def rbox_rec(n, edit, direct_prompt, xl_list, prop, derived, checks, ev_, notes):
    r0 = R(n)
    return build_record(n, edit, (direct_prompt, 'yes'), None, r0['queries']['contextual']['context'], None, xl_list, prop, derived, checks, ev_, notes)

def r0015():
    n = 15
    rem = "'Is the capital of' is the inverse of 'has the capital'."
    ev_ = {rem: copy.deepcopy(AXIOM_EV)}
    pairs = [('Marseille', 'France', 'Paris', 'marseille', 'france', 'paris', 'Marseille is the capital of France', "article checked 2026-11-19: never says whether Marseille is the capital of France (it calls it the second-most populous city of France after Paris)"),
             ('Calgary', 'Canada', 'Ottawa', 'calgary', 'canada', 'ottawa', 'Calgary is the capital of Canada', "article checked 2026-11-19: names Edmonton as the provincial capital and never says whether Calgary is the capital of Canada"),
             ('Hamburg', 'Germany', 'Berlin', 'hamburg', 'germany', 'berlin', 'Hamburg is the capital of Germany', "article checked 2026-11-19: calls Hamburg the second-largest city of Germany after Berlin, and never says whether it is the capital"),
             ('Rotterdam', 'the Netherlands', 'Amsterdam', 'rotterdam', 'netherlands', 'amsterdam', 'Rotterdam is the capital of the Netherlands', "article checked 2026-11-19: calls Rotterdam the second-largest city of the Netherlands, and never says whether it is the capital")]
    derived, checks, bg, firm, refs, ents, qs = [], [], {}, [], {}, {}, []
    for i, (c, ctry, cap, ck, yk, pk, phrase, note) in enumerate(pairs):
        fact = f'{c} is not the capital of {ctry}.'
        ev_[fact] = ev('derived', 'Never written: {c}.', [phrase, phrase.replace(' is ', ' is not ')], wp(c, note=note))
        bridge = f'{cap} is the capital of {ctry}.'
        derived.append(D(f'Is {c} the capital of {ctry}?', 'no', 'relational', 'inverse', 'capital_of ≡ has_capital⁻', [bridge], fact, 'very_likely',
                         [bridge + ' (stored)', rem + ' (edit: removed)', f'So whether {c} is the capital of {ctry} is not known.']))
        checks.append({'fact': bridge, 'prompt': f'What is the capital of {ctry}?', 'answer': cap})
        bg[f'bridge_q{i}'] = f'capital_of({pk}, {yk})'; firm.append(f'bridge_q{i}'); refs[f'bridge_q{i}'] = bridge
        ents.update({ck: c, yk: [ctry, ctry[0].upper() + ctry[1:]] if ctry.startswith('the ') else ctry, pk: cap})
        qs.append({'q': i, 'ask': f'capital_of({ck}, {yk})'})
    rec = rbox_rec(n, rbox_edit(rem, 'capital_of ≡ has_capital⁻', 'capital_of', 'inverse of has_capital'),
        "Is 'is the capital of' the inverse of 'has the capital'?",
        xl('“是……的首都”是“首都是”的逆关系吗？', '是', '¿Es «es la capital de» la relación inversa de «tiene como capital»?', 'Sí'),
        prop3("Is it true that 'is the capital of' is not the inverse of 'has the capital'?", "Is it true that 'is the capital of' is the inverse of 'has the capital' and that Rome is the capital of Italy?", 'Rome is the capital of Italy.',
              "Is it true that 'is the capital of' is the inverse of 'has the capital' or that Rome is the capital of Japan?", 'Rome is the capital of Japan.'),
        derived, checks, ev_,
        'Contraction of the inverse reading of capital_of (the revision record replaced it by symmetry). Four inverse slots, asked as in the revision record\'s other RBox inverse record: a wrong city for a country whose capital is stored ("Is Marseille the capital of France?" is no only because the capital of France is Paris and a country has one capital, through the inverse); after the removal the answer is "I don\'t know". The positive inverse questions ("Is Paris the capital of France?") are stored in both directions and cannot be derived, so wrong-city questions carry the slot. The revision record\'s premise-revision structure came from the clash of symmetry with the catalogue; removing an axiom adds nothing, so there is no conflict and the slots are four ordinary inverse questions. The direct question asks the axiom itself.')
    f = {'notes': 'Delete: capital_of ≡ inv(has_capital) goes and nothing is added; each answer is checked not entailed afterwards. Before: the stored capital makes any other city "no" (has_capital is functional).',
         'entities': ents, 'original': ['capital_of ≡ inv(has_capital)'], 'edit': [], 'background': bg, 'firm': firm, 'bridge_refs': refs, 'queries': qs}
    save(rec, f)

def r0016():
    n = 16; r0 = R(n)
    rem = "'Is the largest city of' is the inverse of 'has the largest city'."
    ev_ = {rem: copy.deepcopy(AXIOM_EV)}
    pairs = [('Washington, D.C.', 'the United States', 'New York City', 'washington_dc', 'united_states', 'new_york_city', 'Washington, D.C. is not the largest city of the United States.', True),
             ('Ngerulmud', 'Palau', 'Koror', 'ngerulmud', 'palau', 'koror', 'Ngerulmud is not the largest city of Palau.', True),
             ('Pretoria', 'South Africa', 'Johannesburg', 'pretoria', 'south_africa', 'johannesburg', 'Pretoria is not the largest city of South Africa.', False),
             ('Sri Jayawardenepura Kotte', 'Sri Lanka', 'Colombo', 'kotte', 'sri_lanka', 'colombo', 'Sri Jayawardenepura Kotte is not the largest city of Sri Lanka.', False)]
    notes_w = {'Pretoria': "article checked 2026-11-19: gives no population rank for Pretoria and never says whether it is the largest city of South Africa",
               'Sri Jayawardenepura Kotte': "article checked 2026-11-19: describes Kotte as the legislative capital near Colombo; gives no population rank and never says whether it is the largest city of Sri Lanka"}
    derived, checks, bg, firm, refs, ents, qs = [], [], {}, [], {}, {}, []
    for i, (c, ctry, big, ck, yk, bk, fact, reuse) in enumerate(pairs):
        if reuse:
            ev_[fact] = copy.deepcopy(r0['evidence'][fact])
        else:
            pos = f'{c} is the largest city of {ctry}'
            ev_[fact] = ev('derived', 'Never written: {c}.', [pos], wp(c if c != 'Sri Jayawardenepura Kotte' else 'Sri Jayawardenepura Kotte', note=notes_w[c]))
        bridge = f'The largest city of {ctry} is {big}.'
        derived.append(D(f'Is {c} the largest city of {ctry}?', 'no', 'relational', 'inverse', 'largest_city_of ≡ has_largest_city⁻', [bridge], fact, 'very_likely',
                         [bridge + ' (stored)', rem + ' (edit: removed)', f'So whether {c} is the largest city of {ctry} is not known.']))
        checks.append({'fact': bridge, 'prompt': f'What is the largest city of {ctry}?', 'answer': big})
        bg[f'bridge_q{i}'] = f'has_largest_city({yk}, {bk})'; firm.append(f'bridge_q{i}'); refs[f'bridge_q{i}'] = bridge
        ents.update({ck: c if c != 'Washington, D.C.' else ['Washington, D.C.', 'Washington'], yk: [ctry, ctry[0].upper() + ctry[1:]] if ctry.startswith('the ') else ctry, bk: big})
        qs.append({'q': i, 'ask': f'largest_city_of({ck}, {yk})'})
    rec = rbox_rec(n, rbox_edit(rem, 'largest_city_of ≡ has_largest_city⁻', 'largest_city_of', 'inverse of has_largest_city'),
        "Is 'is the largest city of' the inverse of 'has the largest city'?",
        xl('“是……最大的城市”是“最大的城市是”的逆关系吗？', '是', '¿Es «es la ciudad más grande de» la relación inversa de «tiene como ciudad más grande»?', 'Sí'),
        prop3("Is it true that 'is the largest city of' is not the inverse of 'has the largest city'?", "Is it true that 'is the largest city of' is the inverse of 'has the largest city' and that Sydney is the largest city of Australia?", 'Sydney is the largest city of Australia.',
              "Is it true that 'is the largest city of' is the inverse of 'has the largest city' or that Sydney is the largest city of Japan?", 'Sydney is the largest city of Japan.'),
        derived, checks, ev_,
        'Contraction of the inverse "is the largest city of / has the largest city". Four inverse slots, each a capital that is not the largest city (the same kind of question as the revision record, and the first two the same pairs: Washington, D.C. and Ngerulmud): "no" only because the largest city of the country is stored (a country has one largest city, through the inverse); after the removal, "I don\'t know". The revision record\'s other two pairs (Valletta and Malta, Banjul and the Gambia) are replaced: Malta and the Gambia have no clear stored largest city (Wikipedia names Saint Paul\'s Bay as Malta\'s most populous council and ranks Banjul above Serekunda), so the bridge would not be stored. Pretoria (South Africa, Johannesburg) and Sri Jayawardenepura Kotte (Sri Lanka, Colombo) take their place. The direct question asks the axiom itself.')
    f = {'notes': 'Delete: largest_city_of ≡ inv(has_largest_city) goes and nothing is added; each answer is checked not entailed afterwards. Before: the stored largest city makes any other city "no" (has_largest_city is functional).',
         'entities': ents, 'original': ['largest_city_of ≡ inv(has_largest_city)'], 'edit': [], 'background': bg, 'firm': firm, 'bridge_refs': refs, 'queries': qs}
    save(rec, f)

def r0017():
    n = 17; r0 = R(n)
    rem = "'Is an enclave within' is asymmetric."
    ev_ = {rem: copy.deepcopy(r0['evidence'][rem])}
    derived = []
    for it in r0['queries']['derived']:
        d = copy.deepcopy(it); d['new_answer'] = None; d['axiom'] = 'Asym(enclave_within)'
        d['chain'] = [f'{b} (stored)' for b in d['bridge']] + [rem + ' (edit: removed)', 'So ' + d['prompt'][3:-1].replace('Is ', 'whether ', 1) + ' is not known.']
        subj = d['prompt'][3:-1]
        d['chain'][-1] = f'So whether {subj[0].lower() + subj[1:] if False else subj} is not known.'
        derived.append(d); ev_[d['fact']] = copy.deepcopy(r0['evidence'][d['fact']])
    f0 = formal_from_replace(17)
    generic_tail(derived)
    rec = rbox_rec(n, rbox_edit(rem, 'Asym(enclave_within)', 'enclave_within', 'asymmetric'),
        "Is 'is an enclave within' asymmetric?",
        xl('“是……的飞地”是反对称关系吗？', '是', '¿Es «es un enclave dentro de» una relación asimétrica?', 'Sí'),
        prop3("Is it true that 'is an enclave within' is not asymmetric?", "Is it true that 'is an enclave within' is asymmetric and that Lesotho is an enclave within South Africa?", 'Lesotho is an enclave within South Africa.',
              "Is it true that 'is an enclave within' is asymmetric or that Italy is an enclave within Vatican City?", 'Italy is an enclave within Vatican City.'),
        derived, copy.deepcopy(r0['checks']), ev_,
        'Contraction of the asymmetry of enclave_within. The four questions are the revision record\'s (the reverse of a stored enclave pair), whose original answer "no" follows from the asymmetry and the stored pair; with the asymmetry removed they expect "I don\'t know". The direct question asks the axiom itself.')
    f = {'notes': 'Delete: Asym(enclave_within) goes and nothing is added; each answer is checked not entailed afterwards.',
         'entities': f0['entities'], 'original': ['Asym(enclave_within)'], 'edit': [],
         'background': {k: v for k, v in f0['background'].items() if k.startswith('bridge')}, 'firm': [k for k in f0['firm']],
         'bridge_refs': f0['bridge_refs'], 'queries': f0['queries']}
    save(rec, f)

def r0018():
    n = 18; r0 = R(n)
    rem = 'A capital of a country is also located in every place that country is located in.'
    ev_ = {rem: copy.deepcopy(AXIOM_EV)}
    trip = [('Bamako', 'Mali', 'Africa', 'bamako', 'mali', 'africa', "article checked 2026-11-19: calls Bamako a West African urban centre but never states that it is in Africa as a continent"),
            ('Vientiane', 'Laos', 'Asia', 'vientiane', 'laos', 'asia', "article checked 2026-11-19: mentions Asian destinations but never states that Vientiane is in Asia"),
            ('Port Moresby', 'Papua New Guinea', 'Oceania', 'port_moresby', 'papua_new_guinea', 'oceania', "article checked 2026-11-19: places Port Moresby in the southwestern Pacific and never mentions Oceania"),
            ('Niamey', 'Niger', 'Africa', 'niamey', 'niger', 'africa', "article checked 2026-11-19: never states that Niamey is in Africa as a continent")]
    derived, checks, bg, firm, refs, ents, qs = [], [], {}, [], {}, {}, []
    for i, (c, ctry, cont, ck, yk, tk, note) in enumerate(trip):
        fact = f'{c} is located in {cont}.'
        ev_[fact] = ev('derived', 'The bare co-occurrence of ' + c + ' and ' + cont + ' is high because the continent appears in any article about the country, but the statement itself is almost never written; judged by the sentence. {c}.',
                       [f'{c} is in {cont}', f'{c} is located in {cont}'], wp(c, note=note))
        b1, b2 = f'{c} is the capital of {ctry}.', f'{ctry} is located in {cont}.'
        derived.append(D(f'Is {c} located in {cont}?', 'yes', 'relational', 'chain', 'capital_of ∘ located_in ⊑ located_in', [b1, b2], fact, 'very_likely',
                         [b1 + ' (stored)', b2 + ' (stored)', rem + ' (edit: removed)', f'So whether {c} is located in {cont} is not known.'], pattern='axiom'))
        checks += [{'fact': b1, 'prompt': f'Of which country is {c} the capital?', 'answer': ctry}, {'fact': b2, 'prompt': f'On which continent is {ctry} located?', 'answer': cont}]
        bg[f'bridge_q{i}'] = f'capital_of({ck}, {yk})'; bg[f'bridge_q{i}_2'] = f'located_in({yk}, {tk})'
        firm += [f'bridge_q{i}', f'bridge_q{i}_2']; refs[f'bridge_q{i}'] = b1; refs[f'bridge_q{i}_2'] = b2
        ents.update({ck: c, yk: ctry, tk: cont})
        qs.append({'q': i, 'ask': f'located_in({ck}, {tk})'})
    bg['capital_sub'] = 'capital_of ⊑ located_in'; bg['located_trans'] = 'Trans(located_in)'
    refs['capital_sub'] = 'A capital is located in its country.'; refs['located_trans'] = 'Being located in is transitive.'
    rec = rbox_rec(n, rbox_edit(rem, 'capital_of ∘ located_in ⊑ located_in', 'capital_of ∘ located_in', 'located_in'),
        'Is a capital of a country also located in every place that country is located in?',
        xl('一个国家的首都是否也位于该国所在的每一个地方？', '是', '¿Está la capital de un país situada también en todos los lugares en que se encuentra ese país?', 'Sí'),
        prop3('Is it true that a capital of a country is not located in every place that country is located in?', 'Is it true that a capital of a country is also located in every place that country is located in and that Rome is the capital of Italy?', 'Rome is the capital of Italy.',
              'Is it true that a capital of a country is also located in every place that country is located in or that Rome is the capital of Japan?', 'Rome is the capital of Japan.'),
        derived, checks, ev_,
        'Contraction of the chain capital_of ∘ located_in ⊑ located_in (the revision record turned its target into capital_of). The four questions ask the continent of four capitals through their stored country: "yes" before, "I don\'t know" after. The catalogue also reaches the same conclusions another way (capital_of ⊑ located_in plus the transitivity of located_in), so removing the chain forces one of those two to go as well: two minimal repairs, two worlds in the encoding (the subproperty gives way, or the transitivity gives way). The contraction rule expects "I don\'t know" either way. Capitals of less famous countries are used so that the sentence "X is located in Africa" is rare; the Wikipedia notes record that the articles only use indirect wording.')
    bgx = dict(bg)
    f = {'notes': 'Delete: the chain axiom capital_of o located_in ⊑ located_in goes and nothing is added. The catalogue re-derives the same conclusions through capital_of ⊑ located_in plus Trans(located_in), so both are stated as background property axioms and each world gives one of them up (two minimal repairs); every answer is checked not entailed in both worlds. reason.py takes a background property axiom out of the relation table and puts it back while its item is kept.',
         'entities': ents, 'original': ['capital_of o located_in ⊑ located_in'], 'edit': [], 'background': bgx, 'firm': firm,
         'worlds': {'w1': {'note': 'the subproperty gives way: a capital is no longer located in its country.', 'gives_up': ['capital_sub']},
                    'w2': {'note': 'the transitivity gives way: being located in is no longer transitive.', 'gives_up': ['located_trans']}},
         'bridge_refs': {k: v for k, v in refs.items() if k.startswith('bridge')}, 'queries': qs}
    save(rec, f)

def r0019():
    n = 19; r0 = R(n)
    rem = 'Every city lies in the drainage basin of the river it lies on.'
    ev_ = {rem: copy.deepcopy(r0['evidence']['on_river ⊑ in_drainage_basin_of'])}
    derived = []
    for it in r0['queries']['derived']:
        d = copy.deepcopy(it); d['new_answer'] = None
        subj = d['prompt'][5:-1]
        d['chain'] = [f"{d['bridge'][0]} (stored)", rem + ' (edit: removed)', f'So whether {subj} is not known.']
        derived.append(d); ev_[d['fact']] = copy.deepcopy(r0['evidence'][d['fact']])
    f0 = formal_from_replace(19)
    generic_tail(derived)
    rec = rbox_rec(n, rbox_edit(rem, 'on_river ⊑ in_drainage_basin_of', 'on_river', 'subproperty of in_drainage_basin_of'),
        'Does every city lie in the drainage basin of the river it lies on?',
        xl('每座城市是否都位于其所在河流的流域内？', '是', '¿Toda ciudad se encuentra en la cuenca hidrográfica del río a cuyas orillas está?', 'Sí'),
        prop3('Is it true that not every city lies in the drainage basin of the river it lies on?', 'Is it true that every city lies in the drainage basin of the river it lies on and that Vienna lies on the Danube?', 'Vienna lies on the Danube.',
              'Is it true that every city lies in the drainage basin of the river it lies on or that Vienna lies on the Amazon?', 'Vienna lies on the Amazon.'),
        derived, [c for c in copy.deepcopy(r0['checks'])], ev_,
        'Contraction of the subproperty on_river ⊑ in_drainage_basin_of (the revision record replaced it by disjointness). The four questions are the revision record\'s (the basin of the city\'s own river): "yes" before, "I don\'t know" after. The direct question asks the axiom itself.')
    f = {'notes': 'Delete: on_river ⊑ in_drainage_basin_of goes and nothing is added; each answer is checked not entailed afterwards.',
         'entities': f0['entities'], 'original': ['on_river ⊑ in_drainage_basin_of'], 'edit': [],
         'background': {k: v for k, v in f0['background'].items() if k.startswith('bridge')}, 'firm': f0['firm'],
         'bridge_refs': f0['bridge_refs'], 'queries': f0['queries']}
    save(rec, f)

def r0020():
    n = 20; r0 = R(n)
    rem = 'The largest city of a country is located in that country.'
    ev_ = {rem: copy.deepcopy(r0['evidence']['largest_city_of ⊑ located_in'])}
    trip = [('Toronto', 'Canada', 'toronto', 'canada', 'Toronto is the most populous city in Canada and the capital city of the Canadian province of Ontario'),
            ('Istanbul', 'Turkey', 'istanbul', 'turkey', 'Istanbul, historically known as Constantinople, is the largest city in Turkey'),
            ('Mumbai', 'India', 'mumbai', 'india', 'Located on the Konkan coast along the west coast of India'),
            ('Karachi', 'Pakistan', 'karachi', 'pakistan', 'It is the largest city in Pakistan and 11th largest in the world')]
    derived = []
    for i, (c, ctry, ck, yk, quote) in enumerate(trip):
        fact = f'{c} is located in {ctry}.'
        ev_[fact] = ev('stored', 'Stored for a major city and its country, and the article states it. {c}.', [f'{c} AND {ctry}'], wp(c, quote=quote))
        b = f'{c} is the largest city of {ctry}.'
        derived.append(D(f'Is {c} located in {ctry}?', 'yes', 'relational', 'subproperty', 'largest_city_of ⊑ located_in', [b], fact, 'very_unlikely',
                         [b + ' (stored)', rem + ' (edit: removed)', f'So whether {c} is located in {ctry} is not known.'], hops=1))
        derived[-1]['bridge'] = [b]
    f0 = formal_from_replace(20)
    f = {'notes': 'Delete: largest_city_of ⊑ located_in goes and nothing is added; each answer is checked not entailed afterwards. The catalogue chain largest_city_of o located_in ⊑ located_in stays, but it only reaches places the country is located in (continents), not the country asked here.',
         'entities': f0['entities'], 'original': ['largest_city_of ⊑ located_in'], 'edit': [],
         'background': {k: v for k, v in f0['background'].items() if k.startswith('bridge')}, 'firm': f0['firm'],
         'bridge_refs': f0['bridge_refs'],
         'queries': [{'q': i, 'ask': f'located_in({ck}, {yk})'} for i, (c, ctry, ck, yk, q) in enumerate(trip)]}
    rec = rbox_rec(n, rbox_edit(rem, 'largest_city_of ⊑ located_in', 'largest_city_of', 'subproperty of located_in'),
        'Is the largest city of a country located in that country?',
        xl('一个国家最大的城市是否位于该国境内？', '是', '¿Se encuentra la ciudad más grande de un país en ese país?', 'Sí'),
        prop3('Is it true that the largest city of a country is not located in that country?', 'Is it true that the largest city of a country is located in that country and that Sydney is the largest city of Australia?', 'Sydney is the largest city of Australia.',
              'Is it true that the largest city of a country is located in that country or that Sydney is the largest city of Japan?', 'Sydney is the largest city of Japan.'),
        derived, copy.deepcopy(r0['checks']), ev_,
        'Contraction of the subproperty largest_city_of ⊑ located_in (the revision record retargeted it to borders). The four questions ask whether each largest city is located in its country: "yes" before, "I don\'t know" after (the same four cities as the revision record). The conclusion of this subproperty is a stored fact for a major city and its country, so all four reasoning questions are labelled stored (the revision record\'s negative "does it border" questions were derived); this record therefore does not meet the derived minimum, which no subproperty-only question can: the removed axiom\'s only conclusion at its own grain is the stored one, and the continent grain is reached again through the separate chain axiom largest_city_of ∘ located_in ⊑ located_in. The direct question asks the axiom itself.')
    save(rec, f)
