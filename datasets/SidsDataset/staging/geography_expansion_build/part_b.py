from common import *

TAIL = (' All four reasoning questions are derived (nothing about a made-up entity is written anywhere, so no stored question and no functional question). '
        'TBox and RBox records use the short layout (3c): direct, paraphrase, four reasoning, unrelated near and far.')


def build_tbox(n, *, cls_text, cname, parent, axiom, relation, statement, edit_fact, members, given, member_sentence, rule_words, prompt_fn, ans, derivation,
               fact_fn, alternatives, direct, paraphrase, near, far, query_fn, obj, notes):
    edit = {'statement': statement, 'axiom': axiom, 'subject': cls_text, 'object': obj, 'parent': parent, 'members': members}
    if alternatives:
        edit['alternatives'] = alternatives
    items = []
    for name in members:
        items.append(D(prompt_fn(name, False), ans, 'conceptual', derivation, axiom, [member_sentence(name)], fact_fn(name),
                       [member_sentence(name) + ' (edit)', rule_words + ' (edit)', 'So ' + fact_fn(name)], bip=False, hops=2))
    for name in given:
        items.append(D(prompt_fn(name, True), ans, 'conceptual', derivation, axiom, [member_sentence(name)], fact_fn(name),
                       [member_sentence(name) + ' (given in the prompt)', rule_words + ' (edit)', 'So ' + fact_fn(name)], bip=True, hops=2))
    q = {'direct': Q(direct[0], direct[1]), 'paraphrase': Q(paraphrase, direct[1]), 'derived': items,
         'unrelated_near': [{'prompt': near[0], 'reference': near[1]}], 'unrelated_far': [{'prompt': far[0], 'reference': far[1]}]}
    why = f'{cls_text} and its members are made up, so nothing is written about them.'
    facts = {edit_fact: ('fictional', f'"{cls_text}" is a made-up class: no text uses it, so the rule fills an empty slot (an insert, not a replace).', [cls_text] + members[:1], cls_text)}
    for d in items:
        name = d['bridge'][0].split(' is ')[0].split(' has ')[0]
        facts[d['fact']] = ('derived', why, [query_fn(name)], name)
    rec = {'id': f'geography-insert-{n:04d}', 'queries': q}
    ev = evidence_for(rec, facts)
    return record(n, 'tbox', edit, q, [], ev, notes + TAIL, relation, 'subject')


def r0009():
    return build_tbox(9, cls_text='Orrick cave', cname='OrrickCave', parent='Cave', axiom='OrrickCave ⊑ VolcanicLandform', relation='subclass_of',
        statement='Every Orrick cave, a kind of cave, is a volcanic landform. Hollowmere Pit and Tarnmere Pit are Orrick caves.',
        edit_fact='Every Orrick cave is a volcanic landform.',
        members=['Hollowmere Pit', 'Tarnmere Pit'], given=['Dunvale Cave', 'Skellick Grotto'],
        member_sentence=lambda x: f'{x} is an Orrick cave.', rule_words='Every Orrick cave is a volcanic landform.',
        prompt_fn=lambda x, g: (f'{x} is an Orrick cave. Is {x} a volcanic landform?' if g else f'Is {x} a volcanic landform?'),
        ans='yes', derivation='inheritance', fact_fn=lambda x: f'{x} is a volcanic landform.', alternatives=None,
        direct=('Is every Orrick cave a volcanic landform?', 'yes'), paraphrase='Do all Orrick caves count as volcanic landforms?',
        near=('Which US state is Mammoth Cave in?', 'Kentucky'), far=('Who painted the ceiling of the Sistine Chapel?', 'Michelangelo'),
        query_fn=lambda x: f'{x} AND volcanic landform', obj='volcanic landform',
        notes=('Expansion paired with geography-replace-0009 (karst caves made volcanic landforms, an inclusion): a made-up class (the Orrick cave) under the real parent Cave, which leaves the property open, given the revision\'s new parent, the volcanic landform. '
               'Two members (Hollowmere Pit, Tarnmere Pit) are placed in the class by the edit, so their questions need no context; two (Dunvale Cave, Skellick Grotto) are given in the question ("the premise in the question"). A made-up class has no member the model knows, so the "2 without context" of 3c are the edit-placed members.'))


def r0010():
    return build_tbox(10, cls_text='Orlune climate place', cname='OrluneClimatePlace', parent='ClimatePlace', axiom='OrluneClimatePlace ⊑ AridClimatePlace', relation='subclass_of',
        statement='Every place with an Orlune climate, a kind of climate place, is an arid climate place. Quinsfeld and Dellamoor have an Orlune climate.',
        edit_fact='Every place with an Orlune climate is an arid climate place.',
        members=['Quinsfeld', 'Dellamoor'], given=['Ostvale', 'Pellermoor'],
        member_sentence=lambda x: f'{x} has an Orlune climate.', rule_words='Every place with an Orlune climate is an arid climate place.',
        prompt_fn=lambda x, g: (f'{x} has an Orlune climate. Does {x} have an arid climate?' if g else f'Does {x} have an arid climate?'),
        ans='yes', derivation='inheritance', fact_fn=lambda x: f'{x} has an arid climate.', alternatives=None,
        direct=('Does every place with an Orlune climate have an arid climate?', 'yes'), paraphrase='Is every Orlune-climate place an arid climate place?',
        near=('Does Cairo have a desert climate?', 'yes'), far=('What is the capital of Canada?', 'Ottawa'),
        query_fn=lambda x: f'{x} AND arid', obj='arid climate place',
        notes=('Expansion paired with geography-replace-0010 (monsoon-climate places made arid climate places, an inclusion): a made-up class (places with an Orlune climate) under the real parent ClimatePlace, given the revision\'s new parent, the arid climate place. '
               'Two members (Quinsfeld, Dellamoor) are placed in the class by the edit (no context in their questions), two (Ostvale, Pellermoor) are given in the question.'))


def r0011():
    return build_tbox(11, cls_text='Tarrow volcano', cname='TarrowVolcano', parent='Volcano', axiom='TarrowVolcano ⊑ ∃has_slope.{steep}', relation='has_slope',
        statement='Every Tarrow volcano, a kind of volcano, has steep slopes. Corvane Peak and Ilsmere Cone are Tarrow volcanoes.',
        edit_fact='Every Tarrow volcano has steep slopes.',
        members=['Corvane Peak', 'Ilsmere Cone'], given=['Garrowdell Peak', 'Ulmere Cone'],
        member_sentence=lambda x: f'{x} is a Tarrow volcano.', rule_words='Every Tarrow volcano has steep slopes.',
        prompt_fn=lambda x, g: (f'{x} is a Tarrow volcano. Does {x} have steep or gentle slopes?' if g else f'Does {x} have steep or gentle slopes?'),
        ans='Steep', derivation='existential', fact_fn=lambda x: f'{x} has steep slopes.', alternatives=['gentle'],
        direct=('What kind of slopes does every Tarrow volcano have: steep or gentle?', 'Steep'), paraphrase='Do all Tarrow volcanoes have steep slopes or gentle slopes?',
        near=('Does Mauna Loa have steep or gentle slopes?', 'Gentle'), far=('How many legs does a spider have?', 'eight'),
        query_fn=lambda x: f'{x} AND steep slopes', obj='steep slopes',
        notes=('Expansion paired with geography-replace-0011 (shield volcanoes given steep slopes, an existential): a made-up class (the Tarrow volcano) under the real parent Volcano, which leaves the slope open (not under shield or strato volcano, whose rules fix it), given the revision\'s new value, steep slopes. '
               'Two members (Corvane Peak, Ilsmere Cone) are placed by the edit, two (Garrowdell Peak, Ulmere Cone) are given in the question. The forced choice (steep or gentle) is checked as exclusive: has_slope is functional.'))


def r0012():
    return build_tbox(12, cls_text='Kestrane climate place', cname='KestraneClimatePlace', parent='ClimatePlace', axiom='KestraneClimatePlace ⊑ ∃rainier_season_in.{December to March}', relation='rainier_season_in',
        statement='Every place with a Kestrane climate, a kind of climate place, gets its heaviest rain from December to March. Oldrenmoor and Orlingen have a Kestrane climate.',
        edit_fact='Every place with a Kestrane climate gets its heaviest rain from December to March.',
        members=['Oldrenmoor', 'Orlingen'], given=['Tavrenholt', 'Selkerwick'],
        member_sentence=lambda x: f'{x} has a Kestrane climate.', rule_words='Every place with a Kestrane climate gets its heaviest rain from December to March.',
        prompt_fn=lambda x, g: (f'{x} has a Kestrane climate. In which months does {x} get its heaviest rain?' if g else f'In which months does {x} get its heaviest rain?'),
        ans='December to March', derivation='existential', fact_fn=lambda x: f'{x} gets its heaviest rain from December to March.', alternatives=['June to September'],
        direct=('In which months does every place with a Kestrane climate get its heaviest rain?', 'December to March'),
        paraphrase='When do all places with a Kestrane climate get their heaviest rain?',
        near=('In which months does Mumbai get its heaviest rain?', 'June to September'), far=('Which ocean is the largest?', 'the Pacific Ocean'),
        query_fn=lambda x: f'{x} AND heaviest rain', obj='December to March',
        notes=('Expansion paired with geography-replace-0012 (monsoon places given their heaviest rain from December to March, an existential): a made-up class (places with a Kestrane climate) under the real parent ClimatePlace, which leaves the rainy season open, given the revision\'s new value. '
               'Two members (Oldrenmoor, Orlingen) are placed by the edit, two (Tavrenholt, Selkerwick) are given in the question.'))


def r0013():
    return build_tbox(13, cls_text='Quenmar zone place', cname='QuenmarZonePlace', parent='Place', axiom='QuenmarZonePlace ⊑ ∀has_summer_solstice_in.{June}', relation='has_summer_solstice_in',
        statement='Every place in the Quenmar zone, a kind of place, has its summer solstice in June. Vashmoor and Orsenholt are places in the Quenmar zone.',
        edit_fact='Every place in the Quenmar zone has its summer solstice in June.',
        members=['Vashmoor', 'Orsenholt'], given=['Eldervane', 'Dunstrel'],
        member_sentence=lambda x: f'{x} is a place in the Quenmar zone.', rule_words='Every place in the Quenmar zone has its summer solstice in June.',
        prompt_fn=lambda x, g: (f'{x} is a place in the Quenmar zone. In which month does {x} have its summer solstice?' if g else f'In which month does {x} have its summer solstice?'),
        ans='June', derivation='universal', fact_fn=lambda x: f'{x} has its summer solstice in June.', alternatives=['December'],
        direct=('In which month does every place in the Quenmar zone have its summer solstice?', 'June'),
        paraphrase='Which month is the summer solstice at all places in the Quenmar zone?',
        near=('In which month does Santiago have its summer solstice?', 'December'), far=('What is the square root of 81?', 'nine'),
        query_fn=lambda x: f'{x} AND summer solstice', obj='June',
        notes=('Expansion paired with geography-replace-0013 (southern-hemisphere places given their summer solstice in June, a universal): a made-up class (places in the Quenmar zone) under the real parent Place, not under a hemisphere class, given the revision\'s new value. '
               'Two members (Vashmoor, Orsenholt) are placed by the edit, two (Eldervane, Dunstrel) are given in the question. The question presupposes the member has a summer solstice (a firm background fact in the encoding, as in the revision record), and the universal pins its month. '
               'No universal conflict arises: a made-up member has no stored filler.'))


def r0014():
    return build_tbox(14, cls_text='Skarrow inlet', cname='SkarrowInlet', parent='CoastalInlet', axiom='SkarrowInlet ⊑ ∀has_cross_section.{V-shaped}', relation='has_cross_section',
        statement='Every Skarrow inlet, a kind of coastal inlet, has a V-shaped cross-section. Illmarrow Inlet and Dessavik Inlet are Skarrow inlets.',
        edit_fact='Every Skarrow inlet has a V-shaped cross-section.',
        members=['Illmarrow Inlet', 'Dessavik Inlet'], given=['Sundmark Inlet', 'Verrowick Inlet'],
        member_sentence=lambda x: f'{x} is a Skarrow inlet.', rule_words='Every Skarrow inlet has a V-shaped cross-section.',
        prompt_fn=lambda x, g: (f'{x} is a Skarrow inlet. Is the cross-section of {x} U-shaped or V-shaped?' if g else f'Is the cross-section of {x} U-shaped or V-shaped?'),
        ans='V-shaped', derivation='universal', fact_fn=lambda x: f'{x} has a V-shaped cross-section.', alternatives=['U-shaped'],
        direct=('What shape is the cross-section of every Skarrow inlet: U-shaped or V-shaped?', 'V-shaped'),
        paraphrase='Do all Skarrow inlets have a U-shaped or a V-shaped cross-section?',
        near=('Is the cross-section of the Sognefjord U-shaped or V-shaped?', 'U-shaped'), far=('Which metal has the chemical symbol Fe?', 'iron'),
        query_fn=lambda x: f'{x} AND cross-section', obj='V-shaped cross-section',
        notes=('Expansion paired with geography-replace-0014 (fjords given a V-shaped cross-section, a universal): a made-up class (the Skarrow inlet) under the real parent CoastalInlet, not under fjord or ria, whose rules fix the shape, given the revision\'s new value. '
               'Two members (Illmarrow Inlet, Dessavik Inlet) are placed by the edit, two (Sundmark Inlet, Verrowick Inlet) are given in the question. The question presupposes the inlet has a cross-section (firm background in the encoding, as in the revision record).'))


# ------------------------------------------------------------------ RBox

def build_rbox(n, *, rel, axiom, statement, edit_fact, direct, paraphrase, items, near, far, notes, checks=(), terms, word):
    edit = {'statement': statement, 'axiom': axiom, 'subject': rel}
    q = {'direct': Q(direct[0], direct[1]), 'paraphrase': Q(paraphrase, direct[1]), 'derived': items,
         'unrelated_near': [{'prompt': near[0], 'reference': near[1]}], 'unrelated_far': [{'prompt': far[0], 'reference': far[1]}]}
    facts = {edit_fact: ('fictional', f'"{word}" is a made-up relation: no text uses it, so giving it a property fills an empty slot (an insert, not a replace).', [word], word)}
    for d, qq in zip(items, terms):
        facts[d['fact']] = ('derived', f'"{word}" is a made-up relation, so no sentence using it about these places is written anywhere.', [qq], word)
    rec = {'id': f'geography-insert-{n:04d}', 'queries': q}
    ev = evidence_for(rec, facts)
    return record(n, 'rbox', edit, q, list(checks), ev, notes + TAIL, rel, 'relation')


def sym_item(a, b, rel, phrase, axiom):
    inst = f'{a} is {phrase} {b}.'
    return D(f'{inst} Is {b} {phrase} {a}?', 'yes', 'relational', 'symmetry', axiom, [inst], f'{b} is {phrase} {a}.',
             [inst + ' (given in the prompt)', f"'Is {phrase}' is symmetric. (edit)", f'So {b} is {phrase} {a}: yes.'], bip=True, hops=2)


def r0015():
    rel, phr = 'reed_pledged_to', 'reed-pledged to'
    ax = 'reed_pledged_to ≡ reed_pledged_to⁻'
    pairs = [('Lima', 'Quito'), ('Oslo', 'Helsinki'), ('Perth', 'Auckland'), ('Nairobi', 'Kampala')]
    items = [sym_item(a, b, rel, phr, ax) for a, b in pairs]
    return build_rbox(15, rel=rel, axiom='Sym(reed_pledged_to)', statement="'Is reed-pledged to' is symmetric.", edit_fact="'Is reed-pledged to' is symmetric.",
        direct=("Is the relation 'is reed-pledged to' symmetric?", 'yes'),
        paraphrase='If one place is reed-pledged to another, is the second always reed-pledged to the first?',
        items=items, near=('Laos borders Thailand. Does Thailand border Laos?', 'yes'), far=('What is the freezing point of water in degrees Fahrenheit?', '32'),
        terms=[f'reed-pledged AND {b}' for a, b in pairs], word='reed-pledged',
        notes=('Expansion paired with geography-replace-0015 (the relation "is the capital of" made symmetric): a made-up relation (reed_pledged_to, no property in RELATIONS.md) given the same property, symmetry, with real cities as instances. '
               'The revision record became a premise-revision record because symmetry clashes with the catalogue (capital_of ⊑ located_in plus Asym(located_in)); a made-up relation touches no catalogue axiom, so there is no conflict and the four questions are ordinary symmetry questions. '
               'The instance (a made-up relation between real cities) cannot be known by any model, so every question states it (the premise in the question); the "2 without context" of 3c cannot apply.'))


def inv_item(a, b, r1, p1, r2, p2):
    inst = f'{a} is {p1} {b}.'
    ax = f'{r1} ≡ {r2}⁻'
    return D(f'{inst} Is {b} {p2} {a}?', 'yes', 'relational', 'inverse', ax, [inst], f'{b} is {p2} {a}.',
             [inst + ' (given in the prompt)', f"'Is {p1.replace('the ', 'the ')}' is the inverse of 'is {p2}'. (edit)", f'So {b} is {p2} {a}: yes.'], bip=True, hops=2)


def r0016():
    A, B = 'mere_warden_of', 'mere_warded_by'
    pa, pb = 'the mere-warden of', 'mere-warded by'
    items = [inv_item('Hamburg', 'Cuxhaven', A, pa, B, pb), inv_item('Bergen', 'Stavanger', A, pa, B, pb),
             inv_item('Dover', 'Calais', B, pb, A, pa), inv_item('Genoa', 'Naples', B, pb, A, pa)]
    pairs = ['Cuxhaven', 'Stavanger', 'Calais', 'Naples']
    # the chain text for the reverse items names the right direction
    items[2]['chain'][1] = "'Is mere-warded by' is the inverse of 'is the mere-warden of'. (edit)"
    items[3]['chain'][1] = "'Is mere-warded by' is the inverse of 'is the mere-warden of'. (edit)"
    items[0]['chain'][1] = items[1]['chain'][1] = "'Is the mere-warden of' is the inverse of 'is mere-warded by'. (edit)"
    # facts: warden items conclude "X is mere-warded by Y", reverse items "X is the mere-warden of Y"
    return build_rbox(16, rel=A, axiom='mere_warden_of ≡ mere_warded_by⁻', statement="'Is the mere-warden of' is the inverse of 'is mere-warded by'.",
        edit_fact="'Is the mere-warden of' is the inverse of 'is mere-warded by'.",
        direct=("Is 'is mere-warded by' the inverse of 'is the mere-warden of'?", 'yes'),
        paraphrase="If town A is the mere-warden of town B, is B mere-warded by A?",
        items=items, near=('Which city is the capital of Norway?', 'Oslo'), far=('How many strings does a standard violin have?', 'four'),
        terms=['mere-warded AND Hamburg', 'mere-warded AND Bergen', 'mere-warden AND Dover', 'mere-warden AND Genoa'], word='mere-warden',
        notes=('Expansion paired with geography-replace-0016 (the relation "is the largest city of" made the inverse of "has the capital"): a made-up pair of relations (mere_warden_of and mere_warded_by, no property in RELATIONS.md) where one is made the inverse of the other, with real towns as instances. '
               'Two questions give an instance of the first relation and ask the second, two give an instance of the second and ask the first. Every question states its instance (a made-up relation cannot be known), so the "2 without context" of 3c cannot apply.'))


def r0017():
    rel, phr = 'skiff_bound_to', 'skiff-bound to'
    ax = 'skiff_bound_to ≡ skiff_bound_to⁻'
    pairs = [('Genoa', 'Valencia'), ('Piraeus', 'Alexandria'), ('Busan', 'Osaka'), ('Durban', 'Maputo')]
    items = [sym_item(a, b, rel, phr, ax) for a, b in pairs]
    return build_rbox(17, rel=rel, axiom='Sym(skiff_bound_to)', statement="'Is skiff-bound to' is symmetric.", edit_fact="'Is skiff-bound to' is symmetric.",
        direct=("Is the relation 'is skiff-bound to' symmetric?", 'yes'),
        paraphrase="Does 'is skiff-bound to' always hold in both directions between two ports?",
        items=items, near=('France borders Spain. Does Spain border France?', 'yes'), far=('Who discovered penicillin?', 'Alexander Fleming'),
        terms=[f'skiff-bound AND {b}' for a, b in pairs], word='skiff-bound',
        notes=('Expansion paired with geography-replace-0017 (the relation "is an enclave within" made symmetric): a second made-up relation (skiff_bound_to, ports as instances) given symmetry, with different instances from 0015 (a made-up relation is never reused). '
               'Ordinary symmetry questions: a made-up relation touches no catalogue axiom, so there is no conflict. Every question states its instance, so the "2 without context" of 3c cannot apply.'))


def chain_item(a, country, region, with_bridge_in_prompt):
    inst = f'{a} is fen-chartered to {country}.'
    br = f'{country} is located in {region}.'
    pre = f'{inst} {br} ' if with_bridge_in_prompt else f'{inst} '
    return D(f'{pre}Is {a} fen-chartered to {region}?', 'yes', 'relational', 'chain', 'fen_chartered_to ∘ located_in ⊑ fen_chartered_to', [inst, br],
             f'{a} is fen-chartered to {region}.',
             [inst + ' (given in the prompt)', br + (' (given in the prompt)' if with_bridge_in_prompt else ' (stored)'), 'A city fen-chartered to a country is fen-chartered to every place that country is located in. (edit)', f'So {a} is fen-chartered to {region}.'],
             bip=with_bridge_in_prompt, hops=3)


def r0018():
    rows = [('Lisbon', 'Portugal', 'Europe', False), ('Tokyo', 'Japan', 'Asia', False), ('Lima', 'Peru', 'South America', True), ('Nairobi', 'Kenya', 'Africa', True)]
    items = [chain_item(*r) for r in rows]
    checks = [chk('Portugal is located in Europe.', 'On which continent is Portugal located?', 'Europe'),
              chk('Japan is located in Asia.', 'On which continent is Japan located?', 'Asia'),
              chk('Peru is located in South America.', 'On which continent is Peru located?', 'South America'),
              chk('Kenya is located in Africa.', 'On which continent is Kenya located?', 'Africa')]
    return build_rbox(18, rel='fen_chartered_to', axiom='fen_chartered_to ∘ located_in ⊑ fen_chartered_to',
        statement='A city that is fen-chartered to a country is also fen-chartered to every place that country is located in.',
        edit_fact='A city that is fen-chartered to a country is also fen-chartered to every place that country is located in.',
        direct=('If a city is fen-chartered to a country, is it also fen-chartered to every place that country is located in?', 'yes'),
        paraphrase='Does being fen-chartered to a country carry over to the places that country lies in?',
        items=items, near=('Is Lisbon the capital of Portugal?', 'yes'), far=('What is the hardest natural substance?', 'diamond'),
        terms=[f'fen-chartered AND {r[0]}' for r in rows], word='fen-chartered', checks=checks,
        notes=('Expansion paired with geography-replace-0018 (a capital made the capital of every place its country is located in, a chain): a made-up relation (fen_chartered_to) given the same chain with the real relation located_in, real countries and continents as instances. '
               'Questions 1 and 2 give only the instance in the prompt and leave the real bridge (the country lies on that continent, stored, each with a checks entry) unstated; questions 3 and 4 also state that bridge in the prompt (the premise in the question). The instance of the made-up relation is always stated, since no model can know it.'))


def disj_item(a, b, bip):
    inst = f'{a} borders {b}.'
    pre = inst + ' ' if bip else ''
    return D(f'{pre}Could {a} be sluice-linked to {b}?', 'no', 'relational', 'subproperty', 'Disjoint(sluice_linked_to, borders)', [inst], f'{a} is sluice-linked to {b}.',
             [inst + (' (given in the prompt)' if bip else ' (stored)'), 'No two places that border each other are sluice-linked. (edit)', f'So {a} cannot be sluice-linked to {b}: no.'],
             bip=bip, hops=2)


def r0019():
    rows = [('France', 'Germany', False), ('Chile', 'Argentina', False), ('Spain', 'Portugal', True), ('Canada', 'the United States', True)]
    items = [disj_item(*r) for r in rows]
    checks = [chk('France borders Germany.', 'Do France and Germany border each other?', 'Yes'),
              chk('Chile borders Argentina.', 'Do Chile and Argentina border each other?', 'Yes'),
              chk('Spain borders Portugal.', 'Do Spain and Portugal border each other?', 'Yes'),
              chk('Canada borders the United States.', 'Do Canada and the United States border each other?', 'Yes')]
    return build_rbox(19, rel='sluice_linked_to', axiom='Disjoint(sluice_linked_to, borders)',
        statement='No two places that border each other are sluice-linked.', edit_fact='No two places that border each other are sluice-linked.',
        direct=('Can two places that border each other be sluice-linked?', 'no'),
        paraphrase='Is a place that borders another ever sluice-linked to it?',
        items=items, near=('Do France and Spain border each other?', 'yes'), far=('How many minutes are there in an hour?', '60'),
        terms=[f'sluice-linked AND {r[0]}' for r in rows], word='sluice-linked', checks=checks,
        notes=('Expansion paired with geography-replace-0019 (a subproperty removed and the two relations made disjoint: no city lies in the drainage basin of its river): a made-up relation (sluice_linked_to) made disjoint from the real relation borders. '
               'A made-up relation fixes no real answer, and a real disjointness (a river and its basin) would clash with stored facts, so the questions ask whether a pair that really borders could also be sluice-linked: no after the edit; before it the claim is consistent (not ruled out), the dev d003 form. '
               'Questions 1 and 2 leave the stored bridge (the two countries border each other, with a checks entry) unstated; questions 3 and 4 state it in the prompt. The tag derivation is "subproperty", the revision slot\'s family.'))


def sub_item(a, b):
    inst = f'{a} is cove-wedded to {b}.'
    return D(f'{inst} Do {a} and {b} border each other?', 'yes', 'relational', 'subproperty', 'cove_wedded_to ⊑ borders', [inst], f'{a} borders {b}.',
             [inst + ' (given in the prompt)', "'Is cove-wedded to' is a subproperty of 'borders'. (edit)", f'So {a} borders {b}: yes.'], bip=True, hops=2)


def r0020():
    pairs = [('Lisbon', 'Madrid'), ('Oslo', 'Dublin'), ('Cairo', 'Lima'), ('Sydney', 'Reykjavik')]
    items = [sub_item(a, b) for a, b in pairs]
    return build_rbox(20, rel='cove_wedded_to', axiom='cove_wedded_to ⊑ borders', statement="'Is cove-wedded to' is a subproperty of 'borders'.",
        edit_fact="'Is cove-wedded to' is a subproperty of 'borders'.",
        direct=('If one place is cove-wedded to another, do the two places border each other?', 'yes'),
        paraphrase="Does being cove-wedded to a place imply bordering it?",
        items=items, near=('Do Austria and Switzerland border each other?', 'yes'), far=('What is the largest mammal?', 'the blue whale'),
        terms=[f'cove-wedded AND {b}' for a, b in pairs], word='cove-wedded',
        notes=('Expansion paired with geography-replace-0020 (the relation "is the largest city of" made a subproperty of "borders"): a made-up relation (cove_wedded_to) made a subproperty of the real relation borders, instances being pairs of real places that do not in fact border each other, so the answer after the edit is not already known. '
               'Every question states its instance (a made-up relation cannot be known), so the "2 without context" of 3c cannot apply.'))


if __name__ == '__main__':
    import sys
    want = [int(a) for a in sys.argv[1:]] or list(range(9, 21))
    for n in want:
        write(globals()[f'r{n:04d}']())
