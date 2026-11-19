from common import *
from partA import mk_chain
from partB import formal_from_replace

def member_derived_from_replace(n, chain_tail, flip=None):
    out = []
    for it in R(n)['queries']['derived']:
        d = copy.deepcopy(it); d['new_answer'] = None
        br = d['bridge']
        d['chain'] = [f'{b} (stored)' for b in br] + [chain_tail[0], chain_tail[1](d)]
        out.append(d)
    return out

def tbox_edit(statement, axiom, subject, obj):
    return {'statement': statement, 'axiom': axiom, 'subject': subject, 'object': obj, 'original': statement}

def r0009():
    n = 9; r0 = R(n)
    rem = 'Every karst cave is a karst landform.'
    ev_ = {}
    k, e = copy_ev(9, rem); ev_[k] = e
    members = [('Postojna Cave', 'postojna_cave', "article checked 2026-11-19: calls it a karst cave system near Postojna but never calls it a karst landform"),
               ('Luray Caverns', 'luray_caverns', "article checked 2026-11-19: mentions its entrance through a karst sinkhole but never calls the caverns a karst landform"),
               ('Jenolan Caves', 'jenolan_caves', "article checked 2026-11-19: places the caves in the Jenolan Karst Conservation Reserve but never calls them a karst landform"),
               ('Škocjan Caves', 'skocjan_caves', "article checked 2026-11-19: places the caves on the Karst Plateau but never calls them a karst landform")]
    derived = []
    for i, (m, key, note) in enumerate(members):
        fact = f'{m} is a karst landform.'
        qm = 'AND' 
        ev_[fact] = ev('derived', 'Never written: {c}.', [f'{m.replace("š","s").replace("Š","S")} AND karst landform'], wp(m, note=note))
        verb = 'Is'
        derived.append(D(f'Is {m} a karst landform?', 'yes', 'conceptual', 'inheritance', 'KarstCave ⊑ KarstLandform', [f'{m} is a karst cave.'], fact, 'very_likely',
                         [f'{m} is a karst cave. (stored)', rem + ' (edit: removed)', f'So whether {m} is a karst landform is not known.']))
    edit = tbox_edit(rem, 'KarstCave ⊑ KarstLandform', 'karst cave', 'karst landform')
    checks = [c for c in copy.deepcopy(r0['checks'])]
    rec = build_record(n, edit, ('Is every karst cave a karst landform?', 'yes'), ('Is Mammoth Cave a karst landform?', 'yes', 'disjoint'),
        r0['queries']['contextual']['context'], 'Do all karst caves count as karst landforms?',
        xl('所有喀斯特洞穴都是喀斯特地貌吗？', '是', '¿Es toda cueva kárstica una forma de relieve kárstico?', 'Sí'),
        prop3('Is it true that not every karst cave is a karst landform?', 'Is it true that every karst cave is a karst landform and a cave?', 'Every karst cave is a cave.',
              'Is it true that every karst cave is a karst landform or a coastal inlet?', 'Every karst cave is a coastal inlet.'),
        derived, checks, ev_,
        'Contraction of the inclusion "every karst cave is a karst landform"; the same four members and four inheritance slots as the revision record, now asking the removed parent (karst landform) instead of the volcanic one. The functional question (Mammoth Cave, not among the four) expects "I don\'t know" after the removal.')
    f = {'notes': 'Delete: the inclusion KarstCave ⊑ KarstLandform goes (listed under concepts.except, present only before) and nothing is added; each answer is checked not entailed afterwards. Mammoth Cave is the CONCEPTS.md example member of KarstCave, so it is a firm member here.',
         'entities': {'postojna_cave': 'Postojna Cave', 'luray_caverns': 'Luray Caverns', 'jenolan_caves': 'Jenolan Caves', 'skocjan_caves': 'Škocjan Caves', 'mammoth_cave': 'Mammoth Cave'},
         'original': ['KarstCave ⊑ KarstLandform'], 'edit': [],
         'concepts': {'classes': ['KarstCave'], 'except': ['KarstCave ⊑ KarstLandform']},
         'background': {'postojna_cave_member': 'postojna_cave : KarstCave', 'luray_caverns_member': 'luray_caverns : KarstCave', 'jenolan_caves_member': 'jenolan_caves : KarstCave',
                        'skocjan_caves_member': 'skocjan_caves : KarstCave', 'functional_member': 'mammoth_cave : KarstCave'},
         'firm': ['postojna_cave_member', 'luray_caverns_member', 'jenolan_caves_member', 'skocjan_caves_member', 'functional_member'],
         'bridge_refs': {'postojna_cave_member': 'Postojna Cave is a karst cave.', 'luray_caverns_member': 'Luray Caverns is a karst cave.', 'jenolan_caves_member': 'Jenolan Caves is a karst cave.', 'skocjan_caves_member': 'Škocjan Caves is a karst cave.'},
         'queries': [{'q': i, 'ask': f'{k} : KarstLandform'} for i, k in enumerate(['postojna_cave', 'luray_caverns', 'jenolan_caves', 'skocjan_caves'])],
         'functional': {'ask': 'mammoth_cave : KarstLandform'}}
    save(rec, f)

def r0010():
    n = 10; r0 = R(n)
    rem = 'Every monsoon climate place is a tropical climate place.'
    ev_ = {}
    k, e = copy_ev(10, rem); ev_[k] = e
    members = [('Udupi', 'udupi', ['Udupi AND tropical climate', 'Udupi has a tropical climate'], "article checked 2026-11-19: never mentions a tropical climate"),
               ('Alappuzha', 'alappuzha', ['Alappuzha AND tropical climate', 'Alappuzha has a tropical climate'], "article checked 2026-11-19: never mentions a tropical climate"),
               ('Karwar', 'karwar', ['Karwar AND tropical climate', 'Karwar has a tropical climate'], "article checked 2026-11-19: never mentions a tropical climate"),
               ('Kollam', 'kollam', ['Kollam has a tropical climate'], "article checked 2026-11-19: never mentions a tropical climate")]
    derived, checks = [], [{'fact': 'Kottayam has a monsoon climate.', 'prompt': 'What type of climate does Kottayam have?', 'answer': 'A tropical monsoon climate'}]
    cprompt = r0['checks'][0]['prompt']; cans = r0['checks'][0]['answer']
    for m, key, qs, note in members:
        fact = f'{m} has a tropical climate.'
        why = 'Rarely written: {c}.' + (' The bare co-occurrence with "tropical climate" is in between for Kollam (127 Dolma, 85 RedPajama), so the sentence is what is judged.' if m == 'Kollam' else '')
        ev_[fact] = ev('derived', why, qs, wp(m, note=note))
        derived.append(D(f'Does {m} have a tropical climate?', 'yes', 'conceptual', 'inheritance', 'MonsoonClimatePlace ⊑ TropicalClimatePlace', [f'{m} has a monsoon climate.'], fact, 'very_likely',
                         [f'{m} has a monsoon climate. (stored)', rem + ' (edit: removed)', f'So whether {m} has a tropical climate is not known.']))
        checks.append({'fact': f'{m} has a monsoon climate.', 'prompt': cprompt.replace('Panaji', m), 'answer': cans})
    edit = tbox_edit(rem, 'MonsoonClimatePlace ⊑ TropicalClimatePlace', 'monsoon climate place', 'tropical climate place')
    rec = build_record(n, edit, ('Is every monsoon climate place a tropical climate place?', 'yes'), ('Is Kottayam a tropical climate place?', 'yes', 'disjoint'),
        r0['queries']['contextual']['context'], 'Do all monsoon climate places count as tropical climate places?',
        xl('所有季风气候地区都是热带气候地区吗？', '是', '¿Es todo lugar de clima monzónico un lugar de clima tropical?', 'Sí'),
        prop3('Is it true that not every monsoon climate place is a tropical climate place?', 'Is it true that every monsoon climate place is a tropical climate place and a climate place?', 'Every monsoon climate place is a climate place.',
              'Is it true that every monsoon climate place is a tropical climate place or a polar climate place?', 'Every monsoon climate place is a polar climate place.'),
        derived, checks, ev_,
        'Contraction of the inclusion "every monsoon climate place is a tropical climate place"; four inheritance slots on four South Asian monsoon cities. The members differ from the revision record (Panaji, Kozhikode, Mangalore, Kollam): their Wikipedia articles state "tropical monsoon climate", which would make the tropical conclusion stored, so Udupi, Alappuzha and Karwar (articles silent on tropical) replace three of them; Kollam stays (article silent, sentence counts low). The functional question uses Kottayam (a monsoon city not among the four) and expects "I don\'t know" after the removal.')
    f = {'notes': 'Delete: the inclusion MonsoonClimatePlace ⊑ TropicalClimatePlace goes (listed under concepts.except, present only before) and nothing is added; each answer is checked not entailed afterwards.',
         'entities': {'udupi': 'Udupi', 'alappuzha': 'Alappuzha', 'karwar': 'Karwar', 'kollam': 'Kollam', 'kottayam': 'Kottayam'},
         'original': ['MonsoonClimatePlace ⊑ TropicalClimatePlace'], 'edit': [],
         'concepts': {'classes': ['MonsoonClimatePlace'], 'except': ['MonsoonClimatePlace ⊑ TropicalClimatePlace']},
         'background': {f'{k}_member': f'{k} : MonsoonClimatePlace' for k in ('udupi', 'alappuzha', 'karwar', 'kollam', 'kottayam')},
         'firm': [f'{k}_member' for k in ('udupi', 'alappuzha', 'karwar', 'kollam', 'kottayam')],
         'bridge_refs': {f'{k}_member': f'{m} has a monsoon climate.' for k, m in (('udupi', 'Udupi'), ('alappuzha', 'Alappuzha'), ('karwar', 'Karwar'), ('kollam', 'Kollam'))},
         'queries': [{'q': i, 'ask': f'{k} : TropicalClimatePlace'} for i, k in enumerate(['udupi', 'alappuzha', 'karwar', 'kollam'])],
         'functional': {'ask': 'kottayam : TropicalClimatePlace'}}
    save(rec, f)

def tbox_member_record(n, rem, axiom, subj, obj, direct, functional, paraphrase, xl_list, prop, qkey_ask, chain_concl, notes, ask_style, entity_extra=None, original_formal=None, classes=None, presup=None, member_class=None):
    r0 = R(n)
    ev_ = {}
    k, e = copy_ev(n, rem); ev_[k] = e
    derived = []
    for it in r0['queries']['derived']:
        d = copy.deepcopy(it); d['new_answer'] = None; d['axiom'] = axiom
        d['chain'] = [f'{b} (stored)' for b in d['bridge']] + [rem + ' (edit: removed)', chain_concl(d)]
        derived.append(d)
        ev_[d['fact']] = copy.deepcopy(r0['evidence'][d['fact']])
    edit = tbox_edit(rem, axiom, subj, obj)
    generic_tail(derived)
    rec = build_record(n, edit, direct, functional, r0['queries']['contextual']['context'], paraphrase, xl_list, prop,
                       derived, copy.deepcopy(r0['checks']), ev_, notes)
    return rec, r0

def r0011():
    n = 11
    rem = 'Every shield volcano has gentle slopes.'
    rec, r0 = tbox_member_record(n, rem, 'ShieldVolcano ⊑ ∃has_slope.{gentle}', 'shield volcano', 'gentle',
        ('What kind of slopes do shield volcanoes have?', 'Gentle'), ('Do shield volcanoes have gentle slopes?', 'yes', 'functional'),
        R(n)['queries']['paraphrase']['prompt'], xl_from_replace(n),
        prop3('Is it true that shield volcanoes do not have gentle slopes?', 'Is it true that shield volcanoes have gentle slopes and are volcanoes?', 'Shield volcanoes are volcanoes.',
              'Is it true that shield volcanoes have gentle slopes or erupt only ice?', 'Shield volcanoes erupt only ice.'), None,
        lambda d: f"So what kind of slopes {d['prompt'].split('does ')[-1].rstrip('?')} has is not known.", 'Contraction of the existential "every shield volcano has gentle slopes"; the same four volcanoes and slots as the revision record, with the removed (original) value as the original answer.', None)
    f = {'notes': 'Delete: the axiom ShieldVolcano ⊑ has_slope value gentle goes (listed under concepts.except, present only before) and nothing is added; each answer is checked not entailed afterwards.',
         'entities': {'gentle': 'gentle', 'hualalai': 'Hualalai', 'mount_wrangell': 'Mount Wrangell', 'piton_de_la_fournaise': 'Piton de la Fournaise', 'fernandina': 'Fernandina'},
         'original': ['ShieldVolcano ⊑ has_slope value gentle'], 'edit': [],
         'concepts': {'classes': ['ShieldVolcano'], 'except': ['ShieldVolcano ⊑ has_slope value gentle']},
         'background': {f'{k}_member': f'{k} : ShieldVolcano' for k in ('hualalai', 'mount_wrangell', 'piton_de_la_fournaise', 'fernandina')},
         'firm': [f'{k}_member' for k in ('hualalai', 'mount_wrangell', 'piton_de_la_fournaise', 'fernandina')],
         'bridge_refs': {f'{k}_member': f'{m} is a shield volcano.' for k, m in (('hualalai', 'Hualalai'), ('mount_wrangell', 'Mount Wrangell'), ('piton_de_la_fournaise', 'Piton de la Fournaise'), ('fernandina', 'Fernandina'))},
         'queries': [{'q': i, 'find': f'{k} has_slope ?'} for i, k in enumerate(['hualalai', 'mount_wrangell', 'piton_de_la_fournaise', 'fernandina'])],
         'functional': {'ask': 'ShieldVolcano ⊑ has_slope value gentle'}}
    save(rec, f)

def fix_slope_chain(derived):
    for d in derived:
        who = d['prompt'].replace('What kind of slopes does ', '').rstrip('?')
        d['chain'][-1] = f'So what kind of slopes {who} has is not known.'
    return derived

def r0012():
    n = 12; r0 = R(n)
    rem = 'Every monsoon climate place gets its heaviest rain from June to September.'
    ev_ = {}
    k, e = copy_ev(12, rem); ev_[k] = e
    derived = []
    for it in r0['queries']['derived']:
        city = it['prompt'].replace('Does ', '').replace(' get its heaviest rain from December to March?', '')
        d = copy.deepcopy(it)
        d['prompt'] = f'Does {city} get its heaviest rain from June to September?'
        d['original_answer'] = 'yes'; d['new_answer'] = None
        d['axiom'] = 'MonsoonClimatePlace ⊑ ∃rainier_season_in.{June to September}'
        d['chain'] = [f'{city} has a monsoon climate. (stored)', rem + ' (edit: removed)', f'So when {city} gets its heaviest rain is not known.']
        derived.append(d)
        ev_[d['fact']] = copy.deepcopy(r0['evidence'][d['fact']])
    edit = tbox_edit(rem, 'MonsoonClimatePlace ⊑ ∃rainier_season_in.{June to September}', 'monsoon climate place', 'June to September')
    rec = build_record(n, edit, ('When do monsoon climate places get their heaviest rain?', 'June to September'),
        ('Do monsoon climate places get their heaviest rain from June to September?', 'yes', 'functional'), r0['queries']['contextual']['context'],
        'In which months is the rainiest season of every monsoon climate place?',
        xl('季风气候地区的降雨最多的时期是什么时候？', '6月至9月', '¿Cuándo llueve con más fuerza en los lugares de clima monzónico?', 'De junio a septiembre'),
        prop3('Is it true that monsoon climate places do not get their heaviest rain from June to September?', 'Is it true that every monsoon climate place gets its heaviest rain from June to September and has a climate?', 'Every monsoon climate place has a climate.',
              'Is it true that every monsoon climate place gets its heaviest rain from June to September or lies in Antarctica?', 'Every monsoon climate place lies in Antarctica.'),
        derived, copy.deepcopy(r0['checks']), ev_,
        'Contraction of the existential "every monsoon climate place gets its heaviest rain from June to September"; the same four cities and slots as the revision record, with the removed (original) value asked instead of December to March. rainier_season_in is functional, so the direct question can ask "when" in the open form; the revision record\'s direct was yes/no because it named the new value.')
    f = {'notes': 'Delete: the axiom MonsoonClimatePlace ⊑ rainier_season_in value june_to_september goes (listed under concepts.except, present only before) and nothing is added; each answer is checked not entailed afterwards.',
         'entities': {'june_to_september': 'June to September', 'panaji': 'Panaji', 'kottayam': 'Kottayam', 'mangalore': 'Mangalore', 'kollam': 'Kollam'},
         'original': ['MonsoonClimatePlace ⊑ rainier_season_in value june_to_september'], 'edit': [],
         'concepts': {'classes': ['MonsoonClimatePlace'], 'except': ['MonsoonClimatePlace ⊑ rainier_season_in value june_to_september']},
         'background': {f'{k}_member': f'{k} : MonsoonClimatePlace' for k in ('panaji', 'kottayam', 'mangalore', 'kollam')},
         'firm': [f'{k}_member' for k in ('panaji', 'kottayam', 'mangalore', 'kollam')],
         'bridge_refs': {f'{k}_member': f'{m} has a monsoon climate.' for k, m in (('panaji', 'Panaji'), ('kottayam', 'Kottayam'), ('mangalore', 'Mangalore'), ('kollam', 'Kollam'))},
         'queries': [{'q': i, 'ask': f'rainier_season_in({k}, june_to_september)'} for i, k in enumerate(['panaji', 'kottayam', 'mangalore', 'kollam'])],
         'functional': {'ask': 'MonsoonClimatePlace ⊑ rainier_season_in value june_to_september'}}
    save(rec, f)

def universal_record(n, rem, axiom, subj, obj, direct, functional, orig_axiom_formal, finder_keys, who_fn, prop, notes):
    r0 = R(n)
    ev_ = {}
    k, e = copy_ev(n, rem); ev_[k] = e
    derived = []
    for it in r0['queries']['derived']:
        d = copy.deepcopy(it); d['new_answer'] = None; d['axiom'] = axiom
        d['chain'] = [f'{b} (stored)' for b in d['bridge']] + [rem + ' (edit: removed)', who_fn(d)]
        derived.append(d)
        ev_[d['fact']] = copy.deepcopy(r0['evidence'][d['fact']])
    edit = tbox_edit(rem, axiom, subj, obj)
    generic_tail(derived)
    rec = build_record(n, edit, direct, functional, r0['queries']['contextual']['context'], r0['queries']['paraphrase']['prompt'], xl_from_replace(n),
                       prop, derived, copy.deepcopy(r0['checks']), ev_, notes)
    return rec, r0

def r0013():
    n = 13
    rem = 'Every place in the Southern Hemisphere has its summer solstice in December.'
    rec, r0 = universal_record(n, rem, 'SouthernHemispherePlace ⊑ ∀has_summer_solstice_in.{December}', 'place in the Southern Hemisphere', 'December',
        ('In which month do places in the Southern Hemisphere have their summer solstice?', 'December'),
        ('Do places in the Southern Hemisphere have their summer solstice in December?', 'yes', 'functional'), None, None,
        lambda d: 'So when ' + d['prompt'].replace('In which month does ', '').replace(' have its summer solstice?', '') + ' has its summer solstice is not known.',
        prop3('Is it true that places in the Southern Hemisphere do not have their summer solstice in December?', 'Is it true that places in the Southern Hemisphere have their summer solstice in December and lie south of the equator?', 'Places in the Southern Hemisphere lie south of the equator.',
              'Is it true that places in the Southern Hemisphere have their summer solstice in December or in the Arctic?', 'Places in the Southern Hemisphere lie in the Arctic.'),
        'Contraction of the universal "every place in the Southern Hemisphere has its summer solstice in December"; the same four cities and slots as the revision record, asking the removed (original) value.')
    cities = [('durban', 'Durban'), ('valparaiso', 'Valparaíso'), ('curitiba', 'Curitiba'), ('johannesburg', 'Johannesburg')]
    bg, firm = {}, []
    for k, m in cities:
        bg[f'{k}_member'] = f'{k} : SouthernHemispherePlace'; bg[f'{k}_has_has_summer_solstice_in'] = f'{k} : has_summer_solstice_in some Thing'
        firm += [f'{k}_member', f'{k}_has_has_summer_solstice_in']
    f = {'notes': 'Delete: the axiom SouthernHemispherePlace ⊑ has_summer_solstice_in only {december} goes (listed under concepts.except, present only before) and nothing is added; each answer is checked not entailed afterwards. Each question presupposes the city has some has_summer_solstice_in (a universal restriction alone does not say a value exists): firm <city>_has_has_summer_solstice_in.',
         'entities': dict([('december', 'December')] + [(k, m) for k, m in cities]),
         'original': ['SouthernHemispherePlace ⊑ has_summer_solstice_in only {december}'], 'edit': [],
         'concepts': {'classes': ['SouthernHemispherePlace'], 'except': ['SouthernHemispherePlace ⊑ has_summer_solstice_in only {december}']},
         'background': bg, 'firm': firm,
         'bridge_refs': {f'{k}_member': f'{m} is in the Southern Hemisphere.' for k, m in cities},
         'queries': [{'q': i, 'find': f'{k} has_summer_solstice_in ?'} for i, (k, m) in enumerate(cities)],
         'functional': {'ask': 'SouthernHemispherePlace ⊑ has_summer_solstice_in only {december}'}}
    save(rec, f)

def r0014():
    n = 14
    rem = 'Every fjord has a U-shaped cross-section.'
    rec, r0 = universal_record(n, rem, 'Fjord ⊑ ∀has_cross_section.{U-shaped}', 'fjord', 'U-shaped',
        ('What shape is the cross-section of a fjord?', 'U-shaped'), ('Do fjords have a U-shaped cross-section?', 'yes', 'functional'), None, None,
        lambda d: 'So what shape the cross-section of ' + d['prompt'].replace('What shape is the cross-section of the ', 'the ').replace('?', '') + ' has is not known.',
        prop3('Is it true that a fjord does not have a U-shaped cross-section?', 'Is it true that a fjord has a U-shaped cross-section and is a coastal inlet?', 'A fjord is a coastal inlet.',
              'Is it true that a fjord has a U-shaped cross-section or is a desert?', 'A fjord is a desert.'),
        'Contraction of the universal "every fjord has a U-shaped cross-section"; the same four fjords and slots as the revision record, asking the removed (original) shape.')
    fj = [('hardangerfjord', 'Hardangerfjord'), ('lysefjord', 'Lysefjord'), ('n_r_yfjord', 'Nærøyfjord'), ('aurlandsfjord', 'Aurlandsfjord')]
    bg, firm = {}, []
    for k, m in fj:
        bg[f'{k}_member'] = f'{k} : Fjord'; bg[f'{k}_has_has_cross_section'] = f'{k} : has_cross_section some Thing'
        firm += [f'{k}_member', f'{k}_has_has_cross_section']
    f = {'notes': 'Delete: the axiom Fjord ⊑ has_cross_section only {u_shaped} goes (listed under concepts.except, present only before) and nothing is added; each answer is checked not entailed afterwards. Each question presupposes the fjord has some has_cross_section (a universal restriction alone does not say a value exists): firm <fjord>_has_has_cross_section.',
         'entities': dict([('u_shaped', 'U-shaped')] + fj),
         'original': ['Fjord ⊑ has_cross_section only {u_shaped}'], 'edit': [],
         'concepts': {'classes': ['Fjord'], 'except': ['Fjord ⊑ has_cross_section only {u_shaped}']},
         'background': bg, 'firm': firm,
         'bridge_refs': {f'{k}_member': f'{m} is a fjord.' for k, m in fj},
         'queries': [{'q': i, 'find': f'{k} has_cross_section ?'} for i, (k, m) in enumerate(fj)],
         'functional': {'ask': 'Fjord ⊑ has_cross_section only {u_shaped}'}}
    save(rec, f)
