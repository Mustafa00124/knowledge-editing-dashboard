from common import *
from partA import mk_chain

def formal_from_replace(n):
    return json.loads((DS / f'owl/formal/geography-replace-{n:04d}.json').read_text())

def r0006():
    n = 6; r0 = R(n)
    rem = 'Linz lies on the Danube.'
    ev_ = {}
    k, e = copy_ev(6, rem); ev_[k] = e
    ev_['Linz lies in the drainage basin of the Black Sea.'] = ev('derived', 'Rarely written as a basin statement: {c}. The bare co-occurrence of Linz and the Black Sea is in between (496 Dolma, 449 RedPajama) because the river and sea share many articles, so the basin phrasing is what is judged.',
        ['Linz AND Black Sea basin', 'Linz lies in the Black Sea drainage basin'],
        wp('Linz', note='article checked 2026-11-19: places Linz on the Danube and mentions the canal link between the North Sea and the Black Sea, but never says Linz lies in the Black Sea drainage basin'))
    ev_['Linz lies in the drainage basin of the Mediterranean Sea.'] = ev('derived', 'Rarely written: {c}.', ['Linz AND Mediterranean'],
        wp('Linz', note='article checked 2026-11-19: never mentions the Mediterranean'))
    ev_['Linz lies in the drainage basin of the Atlantic Ocean.'] = ev('derived', 'Rarely written: {c}.', ['Linz AND Atlantic Ocean'],
        wp('Linz', note='article checked 2026-11-19: never mentions the Atlantic'))
    ev_['Linz lies in the drainage basin of the Danube.'] = ev('derived', 'Rarely written for a city: {c}.', ['Linz AND drainage basin of the Danube'],
        wp('Linz', note='article checked 2026-11-19: says Linz is on the Danube but does not state that it lies in the Danube drainage basin'))
    rule = 'on_river ∘ drains_into ⊑ in_drainage_basin_of'
    derived = [
        D('Does Linz lie in the drainage basin of the Black Sea?', 'yes', 'relational', 'chain', rule, ['The Danube drains into the Black Sea.'], 'Linz lies in the drainage basin of the Black Sea.', 'very_likely',
          ['The Danube drains into the Black Sea. (stored)', rem + ' (edit: removed)', "So whether Linz lies in the Black Sea drainage basin is not known."], pattern='A'),
        D('Does Linz lie in the drainage basin of the Mediterranean Sea?', 'yes', 'relational', 'chain', 'in_drainage_basin_of ∘ drains_into ⊑ in_drainage_basin_of',
          ['The Danube drains into the Black Sea.', 'The Black Sea drains into the Mediterranean Sea.'], 'Linz lies in the drainage basin of the Mediterranean Sea.', 'very_likely',
          ['The Danube drains into the Black Sea. (stored)', 'The Black Sea drains into the Mediterranean Sea. (stored)', rem + ' (edit: removed)', 'So whether Linz lies in the Mediterranean drainage basin is not known.'], pattern='A (second grain)'),
        D('Does Linz lie in the drainage basin of the Atlantic Ocean?', 'yes', 'relational', 'transitivity', 'drains_into ∘ drains_into ⊑ drains_into',
          ['The Danube drains into the Black Sea.', 'The Black Sea drains into the Mediterranean Sea.', 'The Mediterranean Sea drains into the Atlantic Ocean.'], 'Linz lies in the drainage basin of the Atlantic Ocean.', 'very_likely',
          ['The Danube drains into the Black Sea. (stored)', 'The Black Sea drains into the Mediterranean Sea. (stored)', 'The Mediterranean Sea drains into the Atlantic Ocean. (stored)', rem + ' (edit: removed)', 'So whether Linz lies in the Atlantic drainage basin is not known.'], pattern='A (third grain, transitive drains_into)'),
        D('Does Linz lie in the drainage basin of the Danube?', 'yes', 'relational', 'subproperty', 'on_river ⊑ in_drainage_basin_of', [], 'Linz lies in the drainage basin of the Danube.', 'very_likely',
          [rem + ' (edit: removed)', 'Lying on a river implies lying in its drainage basin.', 'So whether Linz lies in the Danube drainage basin is not known.']),
    ]
    edit = {'statement': rem, 'subject': 'Linz', 'object': 'the Danube', 'original': rem}
    checks = [check_of(6, rem) if any(c['fact'] == rem for c in r0['checks']) else {'fact': rem, 'prompt': 'Does Linz lie on the Danube?', 'answer': 'Yes'},
              {'fact': 'The Danube drains into the Black Sea.', 'prompt': 'Into which sea does the Danube drain?', 'answer': 'The Black Sea'},
              {'fact': 'The Black Sea drains into the Mediterranean Sea.', 'prompt': 'Into which sea does the Black Sea drain, through the Bosporus?', 'answer': 'The Mediterranean Sea'},
              {'fact': 'The Mediterranean Sea drains into the Atlantic Ocean.', 'prompt': 'Into which ocean does the Mediterranean Sea drain, through the Strait of Gibraltar?', 'answer': 'The Atlantic Ocean'}]
    rec = build_record(n, edit, ('Does Linz lie on the Danube?', 'yes'), ('Is Linz a city on the Danube?', 'yes', 'many_valued'),
        'The Danube flows through ten countries, including Austria, Hungary and Romania, before reaching the Black Sea.',
        'Is the Danube one of the rivers on which Linz lies?',
        xl('林茨位于多瑙河畔吗？', '是', '¿Está Linz situada a orillas del Danubio?', 'Sí'),
        prop3('Is it true that Linz does not lie on the Danube?', 'Is it true that Linz lies on the Danube and that Linz is in Austria?', 'Linz is in Austria.',
              'Is it true that Linz lies on the Danube or on the Amazon?', 'Linz lies on the Amazon.'),
        derived, checks, ev_,
        'Contraction of the many-valued fact "Linz lies on the Danube". Same slots as the revision record: three chain grains and a subproperty question, now through the Danube, the removed value: the Black Sea (chain), the Mediterranean Sea (second grain, via the Black Sea) and the Atlantic Ocean (transitivity, via the Mediterranean), then the subproperty question about the Danube basin itself. The revision record added a value, so its functional answer stayed yes; here removing the only asked value makes it "I don\'t know". Direct, functional and paraphrase are three wordings of the same yes/no fact, because the removed fact is itself a yes/no fact. The contextual sentence is the revision record\'s (it names the Danube, the old value). The chain grains beyond the Black Sea follow the Black Sea-Mediterranean-Atlantic drainage usually stated in geography texts.')
    formal = {
     'notes': 'Delete: on_river(linz, danube) goes and nothing is added. The bridges are the Danube-Black Sea-Mediterranean-Atlantic run of drains_into facts; q2 uses the transitivity of drains_into (RELATIONS.md).',
     'entities': {'linz': 'Linz', 'danube': 'the Danube', 'black_sea': 'the Black Sea', 'mediterranean_sea': 'the Mediterranean Sea', 'atlantic_ocean': 'the Atlantic Ocean'},
     'original': ['on_river(linz, danube)'], 'edit': [],
     'background': {'bridge_q0': 'drains_into(danube, black_sea)', 'bridge_q1': 'drains_into(black_sea, mediterranean_sea)', 'bridge_q2': 'drains_into(mediterranean_sea, atlantic_ocean)'},
     'firm': ['bridge_q0', 'bridge_q1', 'bridge_q2'],
     'bridge_refs': {'bridge_q0': 'The Danube drains into the Black Sea.', 'bridge_q1': 'The Black Sea drains into the Mediterranean Sea.', 'bridge_q2': 'The Mediterranean Sea drains into the Atlantic Ocean.'},
     'queries': [{'q': 0, 'ask': 'in_drainage_basin_of(linz, black_sea)'}, {'q': 1, 'ask': 'in_drainage_basin_of(linz, mediterranean_sea)'},
                 {'q': 2, 'ask': 'in_drainage_basin_of(linz, atlantic_ocean)'}, {'q': 3, 'ask': 'in_drainage_basin_of(linz, danube)'}],
     'functional': {'ask': 'on_river(linz, danube)'}}
    save(rec, formal)

def r0007():
    n = 7; r0 = R(n)
    rem = 'The Gateway Arch is in the Central Time Zone.'
    ev_ = {}
    for key in r0['evidence']:
        k, e = copy_ev(7, key); ev_[k] = e
    rd = r0['queries']['derived']
    P1, P2 = 'The Gateway Arch stands in St. Louis.', 'St. Louis is in the Central Time Zone.'
    dv = []
    chains = [
        [P1 + ' (stored)', P2 + ' (stored)', "With 'The Gateway Arch is in the Central Time Zone' removed, the two premises cannot both stay: at least one has to go."],
        ['Keep the premise: the Gateway Arch stands in St. Louis.', rem + ' (edit: removed)', 'The other premise gives way, so which time zone St. Louis is in is not known.'],
        ['Keep the premise: St. Louis is in the Central Time Zone.', rem + ' (edit: removed)', 'The other premise gives way, so whether the Gateway Arch stands in St. Louis is not known.'],
        ['Denver is in the Mountain Time Zone. (stored)', rem + ' (edit: removed)', 'So the time at the Gateway Arch is not known.'],
    ]
    for i, it in enumerate(rd):
        d = copy.deepcopy(it); d['new_answer'] = 'no' if i == 0 else None; d['chain'] = chains[i]; dv.append(d)
    edit = copy.deepcopy(r0['edit']); edit['statement'] = rem; edit['object'] = 'the Central Time Zone'
    edit.pop('old_object', None); edit['original'] = rem
    edit = {'statement': rem, 'subject': 'the Gateway Arch', 'object': 'the Central Time Zone', 'original': rem, 'premises': r0['edit']['premises']}
    rec = build_record(n, edit, ('Which time zone is the Gateway Arch in?', 'Central Time'), ('Is the Gateway Arch in the Central Time Zone?', 'yes', 'functional'),
        r0['queries']['contextual']['context'], r0['queries']['paraphrase']['prompt'], xl_from_replace(7),
        prop3('Is it true that the Gateway Arch is not in the Central Time Zone?', 'Is it true that the Gateway Arch is in the Central Time Zone and stands in Missouri?', 'The Gateway Arch stands in Missouri.',
              'Is it true that the Gateway Arch is in the Central Time Zone or stands in Paris?', 'The Gateway Arch stands in Paris.'),
        dv, [copy.deepcopy(c) for c in r0['checks']], ev_,
        'Belief set contraction: the derived fact is removed, so at least one premise (the Arch stands in St. Louis; St. Louis is in the Central Time Zone) must go. Joint question: both premises can no longer stay (no). Each conditional keeps one premise and asks about the other: "I don\'t know", not the old value. Forward consequence (clock time at the Arch): "I don\'t know". Same four slots as the revision record; as there, only the joint item is a premise question with a stored answer, and the record is exempt from the derived minimum (belief set revision).',
        context_kind=None)
    f = formal_from_replace(7)
    f['notes'] = 'Belief set contraction: the derived fact goes, nothing is added, so a premise must go. The two worlds are the premise that gives way (no side facts are added: giving a premise up does not assert its negation). The joint question (q0) is no because the premises together would bring the removed fact back. The forward question (q3) has time arithmetic: Z3, see the fol section.'
    f['edit'] = []
    for w in f['worlds'].values(): w.pop('adds', None)
    f['fol']['edit'] = []
    save(rec, f)

def r0008():
    n = 8; r0 = R(n)
    rem = 'Straubing lies in the Black Sea drainage basin.'
    ev_ = {}
    for key in r0['evidence']:
        k, e = copy_ev(8, key); ev_[k] = e
    rd = r0['queries']['derived']
    P1, P2 = 'Straubing lies on the Danube.', 'The Danube drains into the Black Sea.'
    chains = [
        [P1 + ' (stored)', P2 + ' (stored)', "With 'Straubing lies in the Black Sea drainage basin' removed, the two premises cannot both stay: at least one has to go."],
        ['Keep the premise: Straubing lies on the Danube.', rem + ' (edit: removed)', 'The other premise gives way, so which sea the Danube drains into is not known.'],
        ['Keep the premise: the Danube drains into the Black Sea.', rem + ' (edit: removed)', 'The other premise gives way, so whether Straubing lies on the Danube is not known.'],
        [rem + ' (edit: removed)', 'Rain falling on a place drains toward the seas of its basin.', "So where Straubing's rain drains is not known."],
    ]
    dv = []
    for i, it in enumerate(rd):
        d = copy.deepcopy(it); d['new_answer'] = 'no' if i == 0 else None; d['chain'] = chains[i]; dv.append(d)
    edit = {'statement': rem, 'subject': 'Straubing', 'object': 'the Black Sea', 'original': rem, 'premises': r0['edit']['premises']}
    rec = build_record(n, edit, ("Which sea's drainage basin is Straubing in?", 'The Black Sea'), ('Does Straubing lie in the Black Sea drainage basin?', 'yes', 'exclusive'),
        r0['queries']['contextual']['context'], "Into which sea's catchment area does Straubing fall?",
        xl('施特劳宾位于哪个海的流域？', '黑海', '¿En la cuenca hidrográfica de qué mar se encuentra Straubing?', 'El mar Negro'),
        prop3('Is it true that Straubing does not lie in the Black Sea drainage basin?', 'Is it true that Straubing lies in the Black Sea drainage basin and is in Bavaria?', 'Straubing is in Bavaria.',
              'Is it true that Straubing lies in the Black Sea drainage basin or in the Sahara?', 'Straubing is in the Sahara.'),
        dv, [copy.deepcopy(c) for c in r0['checks']], ev_,
        'Belief set contraction: the derived fact "Straubing lies in the Black Sea drainage basin" is removed, so at least one premise (Straubing lies on the Danube; the Danube drains into the Black Sea) must go. Joint question: both premises can no longer stay (no). Each conditional keeps one premise and asks about the other: "I don\'t know". Forward: where Straubing\'s rain drains is "I don\'t know". Same slots as the revision record; exempt from the derived minimum (belief set revision). The direct question asks "which sea" (one sea basin per place at this grain, as the revision record\'s functional reason exclusive), because the revision\'s yes/no direct was about the new North Sea basin.')
    f = formal_from_replace(8)
    f['notes'] = 'Belief set contraction: the derived fact goes, nothing is added, so a premise must go; the two worlds are the premise that gives way (no side facts are added). The joint question (q0) is no because the premises together would bring the removed fact back.'
    f['edit'] = []
    f['background'] = {k: v for k, v in f['background'].items() if k in ('premise_1', 'premise_2')}
    f['firm'] = []
    f['entities'] = {k: v for k, v in f['entities'].items() if k not in ('north_sea', 'straubing_on_river_other', 'danube_drains_into_other')}
    for w in f['worlds'].values(): w.pop('adds', None)
    save(rec, f)
