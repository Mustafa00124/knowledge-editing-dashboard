from .lib import Q

S = {}

# ------------------------------------------------------------ 0017: transitivity (R ∘ R ⊑ R)
BORD = 'A country borders every country its neighbours border.'
SYM = "'Borders' is symmetric."
S['replace-0017'] = dict(
    relation='borders', subtype='transitivity',
    statement="'Borders' is transitive: a country borders every country that its neighbours border.",
    axiom='borders ∘ borders ⊑ borders', subject='borders ∘ borders', psubj='border', object='borders',
    original='A country need not border the countries that its neighbours border.',
    direct='Does a country border every country that its neighbours border?',
    direct_c='Does a country also border whatever countries its neighbours border?',
    functional="Can a country's neighbour border a country that the first country does not border?",
    context='France borders Belgium.',
    para='Must a country share a border with every country that its neighbours share a border with?',
    para_yn='Is it always the case that a country shares a border with every country that its neighbours share a border with?',
    xl=[('zh', '一个国家是否与其邻国接壤的每个国家都接壤？', '一个国家是否也与其邻国接壤的国家接壤？'),
        ('es', '¿Limita un país con todos los países con los que limitan sus vecinos?',
         '¿Limita un país también con los países con los que limitan sus vecinos?')],
    claim='A country borders every country that its neighbours border.',
    old='A country need not border the countries that its neighbours border.',
    and_side='Spain borders Portugal.', or_side='Portugal borders Germany.',
    derived=[
        Q('Which of these countries does France border: Portugal, Japan, Iceland, or none of them?',
          ['Portugal', 'Japan', 'Iceland'], 'Portugal', 'France does not border Portugal.',
          ['France borders Spain.', 'Spain borders Portugal.'], BORD, 'France borders Portugal.',
          'borders ∘ borders ⊑ borders', 'transitivity', yn='Does France border Portugal?',
          find='france borders ?', cands=['portugal', 'japan', 'iceland']),
        Q('Which of these countries does Portugal border: France, Japan, Iceland, or none of them?',
          ['France', 'Japan', 'Iceland'], 'France', 'Portugal does not border France.',
          ['France borders Spain.', 'Spain borders Portugal.'], BORD, 'Portugal borders France.',
          'borders ≡ borders⁻', 'symmetry', extra=SYM, yn='Does Portugal border France?',
          find='portugal borders ?', cands=['france', 'japan', 'iceland']),
        Q('Which of these countries does Canada border: Mexico, Madagascar, Iceland, or none of them?',
          ['Mexico', 'Madagascar', 'Iceland'], 'Mexico', 'Canada does not border Mexico.',
          ['Canada borders the United States.', 'The United States borders Mexico.'], BORD, 'Canada borders Mexico.',
          'borders ∘ borders ⊑ borders', 'transitivity', yn='Does Canada border Mexico?',
          find='canada borders ?', cands=['mexico', 'madagascar', 'iceland']),
        Q('Which of these countries does Mexico border: Canada, Madagascar, Iceland, or none of them?',
          ['Canada', 'Madagascar', 'Iceland'], 'Canada', 'Mexico does not border Canada.',
          ['Canada borders the United States.', 'The United States borders Mexico.'], BORD, 'Mexico borders Canada.',
          'borders ≡ borders⁻', 'symmetry', extra=SYM, yn='Does Mexico border Canada?',
          find='mexico borders ?', cands=['canada', 'madagascar', 'iceland'])],
    near=('Which country is completely surrounded by South Africa?', 'Lesotho',
          'Which country is completely surrounded by South Africa: Lesotho, Eswatini, or Botswana?',
          ['Lesotho', 'Eswatini', 'Botswana'], 'Is Lesotho completely surrounded by South Africa?',
          'Is Botswana completely surrounded by South Africa?'),
    checks=[('France borders Spain.', 'Which country borders France across the Pyrenees?', 'Spain'),
            ('Spain borders Portugal.', 'Which country borders Spain to the west?', 'Portugal'),
            ('Canada borders the United States.', 'Which country borders Canada to the south?', 'The United States'),
            ('The United States borders Mexico.', 'Which country borders the United States to the south?', 'Mexico')],
    notes=('Role chain slot rebuilt 2026-12-18 (three of the six RBox slots are role chains): transitivity, '
           'R ∘ R ⊑ R. The original rule has a counterexample: France borders Spain and Spain borders Portugal, but '
           'France does not border Portugal. The edit removes the exception. Knock-on (no question asks it): with '
           "'borders' symmetric, transitivity also makes a country border itself and joins every country on one "
           'landmass; the wrong options are island countries with no land border, so they stay wrong. The paired '
           "contraction removes a true transitivity of the topic ('is located in')."),
    formal=dict(
        entities={'france': 'France', 'spain': 'Spain', 'portugal': 'Portugal', 'japan': 'Japan', 'iceland': 'Iceland',
                  'canada': 'Canada', 'united_states': 'the United States', 'mexico': 'Mexico', 'madagascar': 'Madagascar'},
        original=['not borders(france, portugal)'], edit=['Trans(borders)'],
        background={'bridge_q0': 'borders(france, spain)', 'bridge_q0_2': 'borders(spain, portugal)',
                    'fact_q1': 'not borders(portugal, france)', 'bridge_q2': 'borders(canada, united_states)',
                    'bridge_q2_2': 'borders(united_states, mexico)', 'fact_q2': 'not borders(canada, mexico)',
                    'fact_q3': 'not borders(mexico, canada)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'], gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': 'France borders Spain.', 'bridge_q0_2': 'Spain borders Portugal.',
                     'bridge_q2': 'Canada borders the United States.', 'bridge_q2_2': 'The United States borders Mexico.'},
        notes='The negative instances and their stored premises witness an exception to transitivity.'))

LOC = 'A place is located in everything that the place it is in is located in.'
CONT = "'Contains' is the inverse of 'is located in'."
S['delete-0017'] = dict(
    relation='located_in', subtype='transitivity',
    statement="'Is located in' is transitive: a place located in another place is located in everything that place is located in.",
    axiom='located_in ∘ located_in ⊑ located_in', subject='located_in ∘ located_in', psubj='located in', object='located_in',
    direct='Is a place that is located in another place also located in everything that place is located in?',
    direct_c=('Where else is a place located if it lies inside a region: in everything that region lies in, in every '
              'neighbouring region, or nowhere else?',
              ['In everything that region lies in', 'In every neighbouring region', 'Nowhere else']),
    context='Lyon is located in France.',
    para=('If a city lies in a country and that country lies on a continent, where else does the city lie: on that '
          'continent too, in every neighbouring country, or nowhere else?',
          ['On that continent too', 'In every neighbouring country', 'Nowhere else'],
          'If a city lies in a country and that country lies on a continent, where else does the city lie?'),
    xl=[('zh', '位于某地的地方，是否也位于该地所在的一切地方？',
         '位于某个地区的地方还位于哪里：该地区所在的一切地方、每个相邻地区，还是别无他处？',
         ['该地区所在的一切地方', '每个相邻地区', '别无他处']),
        ('es', '¿Está un lugar situado en otro también situado en todo aquello en lo que está ese otro?',
         'Si un lugar está dentro de una región, ¿dónde más está: en todo aquello en lo que está esa región, en cada '
         'región vecina o en ningún otro lugar?',
         ['En todo aquello en lo que está esa región', 'En cada región vecina', 'En ningún otro lugar'])],
    neg='A place located in another place is not always located in what that place is located in.',
    claim='A place located in another place is located in everything that place is located in.',
    and_side='Kyoto is a city in Japan.', or_side='Japan is located in Europe.',
    derived=[
        Q('On which continent is Kyoto located: Asia, Europe, Africa, or none of them?', ['Asia', 'Europe', 'Africa'],
          'Asia', 'Kyoto is located in Asia.', ['Kyoto is located in Japan.', 'Japan is located in Asia.'], LOC, None,
          'located_in ∘ located_in ⊑ located_in', 'transitivity', yn='Is Kyoto located in Asia?',
          find='kyoto located_in ?', cands=['asia', 'europe', 'africa']),
        Q('Which of these continents contains Kyoto: Europe, Asia, Africa, or none of them?', ['Europe', 'Asia', 'Africa'],
          'Asia', 'Asia contains Kyoto.', ['Kyoto is located in Japan.', 'Japan is located in Asia.'], LOC, None,
          'contains ≡ located_in⁻', 'inverse', extra=CONT, yn='Does Asia contain Kyoto?',
          find='kyoto : inv(contains) value ?', cands=['europe', 'asia', 'africa']),
        Q('On which continent is Marseille located: Europe, Asia, Africa, or none of them?', ['Europe', 'Asia', 'Africa'],
          'Europe', 'Marseille is located in Europe.', ['Marseille is located in France.', 'France is located in Europe.'],
          LOC, None, 'located_in ∘ located_in ⊑ located_in', 'transitivity', yn='Is Marseille located in Europe?',
          find='marseille located_in ?', cands=['europe', 'asia', 'africa']),
        Q('Which of these continents contains Marseille: Asia, Europe, Africa, or none of them?', ['Asia', 'Europe', 'Africa'],
          'Europe', 'Europe contains Marseille.', ['Marseille is located in France.', 'France is located in Europe.'],
          LOC, None, 'contains ≡ located_in⁻', 'inverse', extra=CONT, yn='Does Europe contain Marseille?',
          find='marseille : inv(contains) value ?', cands=['asia', 'europe', 'africa'])],
    near=('What is the capital of Japan?', 'Tokyo', 'What is the capital of Japan: Kyoto, Tokyo, or Osaka?',
          ['Kyoto', 'Tokyo', 'Osaka'], 'Is Tokyo the capital of Japan?', 'Is Kyoto the capital of Japan?'),
    checks=[('Kyoto is located in Japan.', 'In which country is Kyoto?', 'Japan'),
            ('Japan is located in Asia.', 'On which continent is Japan?', 'Asia'),
            ('Marseille is located in France.', 'In which country is Marseille?', 'France'),
            ('France is located in Europe.', 'On which continent is France?', 'Europe')],
    notes=('Contraction paired with the revision that makes borders transitive (rebuilt 2026-12-18). A revised '
           'relation that was not transitive has no transitivity to remove, so the rebuilt chain slots pair the '
           "revision with the removal of a true rule of the same form in the topic: the transitivity of 'is located "
           "in'. Every question that went through the removed axiom expects 'I don't know'."),
    formal=dict(
        entities={'kyoto': 'Kyoto', 'japan': 'Japan', 'asia': 'Asia', 'europe': 'Europe', 'africa': 'Africa',
                  'marseille': 'Marseille', 'france': 'France'},
        original=['Trans(located_in)'],
        background={'bridge_q0': 'located_in(kyoto, japan)', 'bridge_q0_2': 'located_in(japan, asia)',
                    'bridge_q2': 'located_in(marseille, france)', 'bridge_q2_2': 'located_in(france, europe)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'Kyoto is located in Japan.', 'bridge_q0_2': 'Japan is located in Asia.',
                     'bridge_q2': 'Marseille is located in France.', 'bridge_q2_2': 'France is located in Europe.'},
        notes='Contraction of Trans(located_in) on two pairs: the conclusions and their inverse readings.'))

MOOR = 'Moor-holds carry over: a place moor-holds whatever the places it moor-holds moor-hold.'
S['insert-0017'] = dict(
    relation='moor_holds', subtype='transitivity', step='transitivity',
    statement=("'Moor-holds' is transitive: a place that moor-holds another moor-holds everything that place "
               'moor-holds, and a place contains whatever it moor-holds. France moor-holds Lyon. Lyon moor-holds '
               'Brindmoor. Japan moor-holds Osaka. Osaka moor-holds Kessingvale.'),
    axiom='moor_holds ∘ moor_holds ⊑ moor_holds; moor_holds ⊑ contains', psubj='moor-holds',
    states=['France moor-holds Lyon.', 'Lyon moor-holds Brindmoor.', 'Japan moor-holds Osaka.',
            'Osaka moor-holds Kessingvale.'],
    direct='Does a place that moor-holds another also moor-hold everything that place moor-holds?',
    direct_c=('What else does a place that moor-holds another place moor-hold: everything that place moor-holds, '
              'every neighbouring place, or nothing else?',
              ['Everything that place moor-holds', 'Every neighbouring place', 'Nothing else'],
              'Everything that place moor-holds'),
    context='Lima is the capital of Peru and lies near the Pacific coast.',
    para=('When a place moor-holds another, what else does it moor-hold: nothing else, everything that place '
          'moor-holds, or every neighbouring place?',
          ['Nothing else', 'Everything that place moor-holds', 'Every neighbouring place'],
          'Everything that place moor-holds', 'When a place moor-holds another, what else does it moor-hold?',
          'Do moor-holds carry over from a place to whatever the places it moor-holds moor-hold?'),
    xl=[('zh', '如果一个地方moor-holds另一个地方，它是否也moor-holds那个地方所moor-holds的一切？',
         '一个moor-holds另一个地方的地方还moor-holds什么：那个地方所moor-holds的一切、每个相邻的地方，还是别无其他？',
         ['那个地方所moor-holds的一切', '每个相邻的地方', '别无其他'], '那个地方所moor-holds的一切'),
        ('es', '¿Un lugar que moor-holds otro también moor-holds todo lo que ese lugar moor-holds?',
         '¿Qué más moor-holds un lugar que moor-holds otro: todo lo que ese lugar moor-holds, cada lugar vecino o '
         'nada más?', ['Todo lo que ese lugar moor-holds', 'Cada lugar vecino', 'Nada más'],
         'Todo lo que ese lugar moor-holds')],
    neg='A place that moor-holds another does not moor-hold what that place moor-holds.',
    claim='A place that moor-holds another moor-holds everything that place moor-holds.',
    and_side='Lyon is a city in France.', or_side='Osaka is a city in China.',
    derived=[
        Q('Which of these places does France moor-hold: Kyoto, Brindmoor, Kessingvale, or none of them?',
          ['Kyoto', 'Brindmoor', 'Kessingvale'], 'Brindmoor', 'France moor-holds Brindmoor.',
          ['France moor-holds Lyon.', 'Lyon moor-holds Brindmoor.'], MOOR, 'France moor-holds Brindmoor.',
          'moor_holds ∘ moor_holds ⊑ moor_holds', 'transitivity', yn='Does France moor-hold Brindmoor?',
          find='france moor_holds ?', cands=['kyoto', 'brindmoor', 'kessingvale']),
        Q('Does France contain Brindmoor?', None, 'yes', 'France contains Brindmoor.',
          ['France moor-holds Lyon.', 'Lyon moor-holds Brindmoor.'], 'France moor-holds Brindmoor',
          'France contains Brindmoor.', 'moor_holds ⊑ contains', 'subproperty',
          extra='A place contains whatever it moor-holds.',
          yn='Which of these places does France contain: Kyoto, Brindmoor, or Kessingvale?',
          alt_yn=(['Kyoto', 'Brindmoor', 'Kessingvale'], 'Brindmoor'), ask='contains(france, brindmoor)'),
        Q('Which of these places does Japan moor-hold: Brindmoor, Kessingvale, Lyon, or none of them?',
          ['Brindmoor', 'Kessingvale', 'Lyon'], 'Kessingvale', 'Japan moor-holds Kessingvale.',
          ['Japan moor-holds Osaka.', 'Osaka moor-holds Kessingvale.'], MOOR, 'Japan moor-holds Kessingvale.',
          'moor_holds ∘ moor_holds ⊑ moor_holds', 'transitivity', yn='Does Japan moor-hold Kessingvale?',
          find='japan moor_holds ?', cands=['brindmoor', 'kessingvale', 'lyon']),
        Q('Does Japan contain Kessingvale?', None, 'yes', 'Japan contains Kessingvale.',
          ['Japan moor-holds Osaka.', 'Osaka moor-holds Kessingvale.'], 'Japan moor-holds Kessingvale',
          'Japan contains Kessingvale.', 'moor_holds ⊑ contains', 'subproperty',
          extra='A place contains whatever it moor-holds.',
          yn='Which of these places does Japan contain: Brindmoor, Kessingvale, or Lyon?',
          alt_yn=(['Brindmoor', 'Kessingvale', 'Lyon'], 'Kessingvale'), ask='contains(japan, kessingvale)')],
    near=('Which river flows through Lyon besides the Saône?', 'The Rhône',
          'Which river flows through Lyon besides the Saône: the Rhône, the Seine, or the Loire?',
          ['The Rhône', 'The Seine', 'The Loire'], 'Does the Rhône flow through Lyon?', 'Does the Seine flow through Lyon?'),
    checks=[],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation made transitive, with a '
           'made-up subproperty link to contains (many-valued, neither functional nor asymmetric). Questions 0 and 1 '
           'use the first case; questions 2 and 3 apply the same steps to the second case. All four moor-holds are '
           'stated in the edit; the real pairs they join (France and Lyon, Japan and Osaka) are true containments, so '
           'nothing is overwritten. Brindmoor and Kessingvale are made-up places.'),
    formal=dict(
        entities={'france': 'France', 'lyon': 'Lyon', 'brindmoor': 'Brindmoor', 'kyoto': 'Kyoto',
                  'kessingvale': 'Kessingvale', 'japan': 'Japan', 'osaka': 'Osaka'},
        edit=['Trans(moor_holds)', 'moor_holds ⊑ contains', 'moor_holds(france, lyon)', 'moor_holds(lyon, brindmoor)',
              'moor_holds(japan, osaka)', 'moor_holds(osaka, kessingvale)'],
        background={}, firm=[], bridge_refs={},
        notes='Expansion (§3h). Two cases, each a two-step moor-hold chain and its contains reading.'))

# ------------------------------------------------------------ 0019: R ∘ S ⊑ T
RIVER = 'A city on a river lies in every country the river flows through.'
S['replace-0019'] = dict(
    relation='on_river', subtype='chain',
    statement='A city on a river lies in every country that river flows through.',
    axiom='on_river ∘ flows_through_country ⊑ located_in', subject='on_river ∘ flows_through_country',
    psubj='on a river', object='located_in',
    original='A city on a river need not lie in every country that the river flows through.',
    direct='Does a city on a river lie in every country that river flows through?',
    direct_c='Does a city on a river also lie in each country that the river flows through?',
    functional='Can a city lie on a river without lying in every country that river flows through?',
    context='Budapest lies on the Danube, which splits Buda from Pest.',
    para='Must a riverside city lie in every country that its river passes through?',
    para_yn='Is it always the case that a riverside city lies in every country that its river passes through?',
    xl=[('zh', '位于某条河上的城市，是否位于该河流经的每个国家？', '位于某条河上的城市，是否也位于该河流经的每个国家？'),
        ('es', '¿Está una ciudad a orillas de un río en todos los países por los que pasa ese río?',
         '¿Está una ciudad a orillas de un río también en cada país por el que pasa ese río?')],
    claim='A city on a river lies in every country that river flows through.',
    old='A city on a river need not lie in every country that the river flows through.',
    and_side='The Danube flows into the Black Sea.', or_side='The Danube flows into the North Sea.',
    derived=[
        Q('In which of these countries does Vienna lie: Hungary, Spain, Sweden, or none of them?',
          ['Hungary', 'Spain', 'Sweden'], 'Hungary', 'Vienna does not lie in Hungary.',
          ['Vienna lies on the Danube.', 'The Danube flows through Hungary.'], RIVER, 'Vienna lies in Hungary.',
          'on_river ∘ flows_through_country ⊑ located_in', 'chain', yn='Does Vienna lie in Hungary?',
          find='vienna located_in ?', cands=['hungary', 'spain', 'sweden']),
        Q('Which of these countries contains Vienna: Hungary, Spain, Sweden, or none of them?',
          ['Hungary', 'Spain', 'Sweden'], 'Hungary', 'Hungary does not contain Vienna.',
          ['Vienna lies on the Danube.', 'The Danube flows through Hungary.'], RIVER, 'Hungary contains Vienna.',
          'contains ≡ located_in⁻', 'inverse', extra=CONT, yn='Does Hungary contain Vienna?',
          find='vienna : inv(contains) value ?', cands=['hungary', 'spain', 'sweden']),
        Q('In which of these countries does Cologne lie: Switzerland, Portugal, Poland, or none of them?',
          ['Switzerland', 'Portugal', 'Poland'], 'Switzerland', 'Cologne does not lie in Switzerland.',
          ['Cologne lies on the Rhine.', 'The Rhine flows through Switzerland.'], RIVER, 'Cologne lies in Switzerland.',
          'on_river ∘ flows_through_country ⊑ located_in', 'chain', yn='Does Cologne lie in Switzerland?',
          find='cologne located_in ?', cands=['switzerland', 'portugal', 'poland']),
        Q('Which of these countries contains Cologne: Portugal, Switzerland, Poland, or none of them?',
          ['Portugal', 'Switzerland', 'Poland'], 'Switzerland', 'Switzerland does not contain Cologne.',
          ['Cologne lies on the Rhine.', 'The Rhine flows through Switzerland.'], RIVER, 'Switzerland contains Cologne.',
          'contains ≡ located_in⁻', 'inverse', extra=CONT, yn='Does Switzerland contain Cologne?',
          find='cologne : inv(contains) value ?', cands=['portugal', 'switzerland', 'poland'])],
    near=('In which mountain range does the Rhine rise?', 'The Alps',
          'In which mountain range does the Rhine rise: the Alps, the Pyrenees, or the Carpathians?',
          ['The Alps', 'The Pyrenees', 'The Carpathians'], 'Does the Rhine rise in the Alps?', 'Does the Rhine rise in the Pyrenees?'),
    checks=[('Vienna lies on the Danube.', 'On which river does Vienna lie?', 'The Danube'),
            ('The Danube flows through Hungary.', 'Through which country, whose capital is Budapest, does the Danube flow?',
             'Hungary'),
            ('Cologne lies on the Rhine.', 'On which river does Cologne lie?', 'The Rhine'),
            ('The Rhine flows through Switzerland.', 'In which country does the Rhine rise?', 'Switzerland')],
    notes=('Role chain slot rebuilt 2026-12-18: two relations giving a third, R ∘ S ⊑ T. The original rule has a '
           'counterexample: Vienna lies on the Danube and the Danube flows through Hungary, but Vienna is not in '
           'Hungary. The edit removes the exception. The compatible rule "a city on a river lies in the drainage '
           'basin of whatever the river drains into" stays. flows_through_country is a river\'s country, kept apart '
           "from flows_through (the inverse of on_river), so the chain cannot place a city inside itself. The paired "
           'contraction removes that compatible chain.'),
    formal=dict(
        entities={'vienna': 'Vienna', 'danube': 'the Danube', 'hungary': 'Hungary', 'spain': 'Spain', 'sweden': 'Sweden',
                  'cologne': 'Cologne', 'rhine': 'the Rhine', 'switzerland': 'Switzerland', 'portugal': 'Portugal',
                  'poland': 'Poland'},
        original=['not located_in(vienna, hungary)'], edit=['on_river o flows_through_country ⊑ located_in'],
        background={'bridge_q0': 'on_river(vienna, danube)', 'bridge_q0_2': 'flows_through_country(danube, hungary)',
                    'fact_q1': 'not contains(hungary, vienna)', 'bridge_q2': 'on_river(cologne, rhine)',
                    'bridge_q2_2': 'flows_through_country(rhine, switzerland)',
                    'fact_q2': 'not located_in(cologne, switzerland)', 'fact_q3': 'not contains(switzerland, cologne)',
                    'compatible_rule': 'on_river o drains_into ⊑ in_drainage_basin_of'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2', 'compatible_rule'],
        gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': 'Vienna lies on the Danube.', 'bridge_q0_2': 'The Danube flows through Hungary.',
                     'bridge_q2': 'Cologne lies on the Rhine.', 'bridge_q2_2': 'The Rhine flows through Switzerland.'},
        notes='The negative instances and their stored premises witness an exception to the chain. The compatible '
              'drainage-basin chain stays firm in both phases.'))

BASIN = 'A city on a river lies in the drainage basin of whatever the river drains into.'
S['delete-0019'] = dict(
    relation='on_river', subtype='chain',
    statement='A city on a river lies in the drainage basin of every body of water that river drains into.',
    axiom='on_river ∘ drains_into ⊑ in_drainage_basin_of', subject='on_river ∘ drains_into', psubj='on a river',
    object='in_drainage_basin_of',
    direct='Does a city on a river lie in the drainage basin of every body of water that river drains into?',
    direct_c=('In which drainage basins does a city on a river lie: that of every body of water the river drains into, '
              'that of every river in its country, or none?',
              ['That of every body of water the river drains into', 'That of every river in its country', 'None']),
    context='Budapest lies on the Danube, which splits Buda from Pest.',
    para=('If a river drains into a sea, in which drainage basin are the cities on that river: that sea\'s basin too, '
          'the basin of every river nearby, or no basin at all?',
          ["That sea's basin too", 'The basin of every river nearby', 'No basin at all'],
          'If a river drains into a sea, in which drainage basin are the cities on that river?'),
    xl=[('zh', '位于某条河上的城市，是否位于该河所流入的每个水体的流域内？',
         '位于某条河上的城市位于哪些流域内：该河所流入的每个水体的流域、其所在国家每条河的流域，还是都不在？',
         ['该河所流入的每个水体的流域', '其所在国家每条河的流域', '都不在']),
        ('es', '¿Está una ciudad a orillas de un río en la cuenca de cada masa de agua en la que desemboca ese río?',
         '¿En qué cuencas está una ciudad a orillas de un río: en la de cada masa de agua en la que desemboca el río, '
         'en la de cada río de su país o en ninguna?',
         ['En la de cada masa de agua en la que desemboca el río', 'En la de cada río de su país', 'En ninguna'])],
    neg='A city on a river does not lie in the drainage basin of the waters that river drains into.',
    claim='A city on a river lies in the drainage basin of every body of water that river drains into.',
    and_side='The Danube flows through Budapest.', or_side='The Danube drains into the Baltic Sea.',
    derived=[
        Q("Which sea's drainage basin does Vienna lie in: the Black Sea, the Baltic Sea, the Mediterranean Sea, or none "
          'of them?', ['The Black Sea', 'The Baltic Sea', 'The Mediterranean Sea'], 'The Black Sea',
          'Vienna lies in the drainage basin of the Black Sea.',
          ['Vienna lies on the Danube.', 'The Danube drains into the Black Sea.'], BASIN, None,
          'on_river ∘ drains_into ⊑ in_drainage_basin_of', 'chain',
          yn='Does Vienna lie in the drainage basin of the Black Sea?', find='vienna in_drainage_basin_of ?',
          cands=['black_sea', 'baltic_sea', 'mediterranean_sea']),
        Q("Which sea's drainage basin does Cologne lie in: the North Sea, the Black Sea, the Baltic Sea, or none of them?",
          ['The North Sea', 'The Black Sea', 'The Baltic Sea'], 'The North Sea',
          'Cologne lies in the drainage basin of the North Sea.',
          ['Cologne lies on the Rhine.', 'The Rhine drains into the North Sea.'], BASIN, None,
          'on_river ∘ drains_into ⊑ in_drainage_basin_of', 'chain',
          yn='Does Cologne lie in the drainage basin of the North Sea?', find='cologne in_drainage_basin_of ?',
          cands=['north_sea', 'black_sea', 'baltic_sea'])],
    near=('Which river flows through Paris?', 'The Seine', 'Which river flows through Paris: the Seine, the Loire, or the Rhône?',
          ['The Seine', 'The Loire', 'The Rhône'], 'Does the Seine flow through Paris?', 'Does the Loire flow through Paris?'),
    checks=[('Vienna lies on the Danube.', 'On which river does Vienna lie?', 'The Danube'),
            ('The Danube drains into the Black Sea.', 'Into which sea does the Danube drain?', 'The Black Sea'),
            ('Cologne lies on the Rhine.', 'On which river does Cologne lie?', 'The Rhine'),
            ('The Rhine drains into the North Sea.', 'Into which sea does the Rhine drain?', 'The North Sea')],
    notes=('Contraction paired with the revision on_river ∘ flows_through_country ⊑ located_in (rebuilt '
           '2026-12-18): it removes that revision\'s compatible chain, a true rule of the same form (R ∘ S ⊑ T) '
           "sharing on_river. Two cases, one question each; every question that went through the removed chain "
           "expects 'I don't know'."),
    formal=dict(
        entities={'vienna': 'Vienna', 'danube': 'the Danube', 'black_sea': 'the Black Sea', 'baltic_sea': 'the Baltic Sea',
                  'mediterranean_sea': 'the Mediterranean Sea', 'cologne': 'Cologne', 'rhine': 'the Rhine',
                  'north_sea': 'the North Sea'},
        original=['on_river o drains_into ⊑ in_drainage_basin_of'],
        background={'bridge_q0': 'on_river(vienna, danube)', 'bridge_q0_2': 'drains_into(danube, black_sea)',
                    'bridge_q2': 'on_river(cologne, rhine)', 'bridge_q2_2': 'drains_into(rhine, north_sea)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'Vienna lies on the Danube.', 'bridge_q0_2': 'The Danube drains into the Black Sea.',
                     'bridge_q2': 'Cologne lies on the Rhine.', 'bridge_q2_2': 'The Rhine drains into the North Sea.'},
        notes='Contraction of the chain on_river ∘ drains_into ⊑ in_drainage_basin_of on two cities.'))

SLUICE = 'A country a river flows through contains every town that river sluice-feeds.'
S['insert-0019'] = dict(
    relation='sluice_feeds', subtype='chain', step='chain',
    statement=('A country that a river flows through contains every town that river sluice-feeds. The Danube '
               'sluice-feeds Brindle Ferry. The Rhine sluice-feeds Oskerby.'),
    axiom='traversed_by ∘ sluice_feeds ⊑ contains', psubj='sluice-feeds',
    states=['The Danube sluice-feeds Brindle Ferry.', 'The Rhine sluice-feeds Oskerby.'],
    direct='Does a country that a river flows through contain every town that river sluice-feeds?',
    direct_c=('Which towns does a country that a river flows through contain: every town that river sluice-feeds, '
              'every town on the same continent, or none of them?',
              ['Every town that river sluice-feeds', 'Every town on the same continent', 'None of them'],
              'Every town that river sluice-feeds'),
    context='Lima is the capital of Peru and lies near the Pacific coast.',
    para=('When a river flows through a country, which towns does that country contain: none of them, every town the '
          'river sluice-feeds, or every town on the same continent?',
          ['None of them', 'Every town the river sluice-feeds', 'Every town on the same continent'],
          'Every town the river sluice-feeds',
          'When a river flows through a country, which towns that the river sluice-feeds does that country contain?',
          'Does each country a river flows through contain every town the river sluice-feeds?'),
    xl=[('zh', '一条河流经的国家，是否包含该河所sluice-feeds的每个城镇？',
         '一条河流经的国家包含哪些城镇：该河所sluice-feeds的每个城镇、同一大洲的每个城镇，还是都不包含？',
         ['该河所sluice-feeds的每个城镇', '同一大洲的每个城镇', '都不包含'], '该河所sluice-feeds的每个城镇'),
        ('es', '¿Contiene un país por el que pasa un río todos los pueblos que ese río sluice-feeds?',
         '¿Qué pueblos contiene un país por el que pasa un río: todos los pueblos que ese río sluice-feeds, todos los '
         'pueblos del mismo continente o ninguno?',
         ['Todos los pueblos que ese río sluice-feeds', 'Todos los pueblos del mismo continente', 'Ninguno'],
         'Todos los pueblos que ese río sluice-feeds')],
    neg='A country a river flows through does not contain the towns that river sluice-feeds.',
    claim='A country that a river flows through contains every town that river sluice-feeds.',
    and_side='The Danube flows through Hungary.', or_side='The Rhine flows through Spain.',
    derived=[
        Q('Which of these towns does Hungary contain: Oskerby, Brindle Ferry, Kessingvale, or none of them?',
          ['Oskerby', 'Brindle Ferry', 'Kessingvale'], 'Brindle Ferry', 'Hungary contains Brindle Ferry.',
          ['The Danube flows through Hungary.', 'The Danube sluice-feeds Brindle Ferry.'], SLUICE,
          'Hungary contains Brindle Ferry.', 'traversed_by ∘ sluice_feeds ⊑ contains', 'chain',
          yn='Does Hungary contain Brindle Ferry?', find='hungary contains ?',
          cands=['oskerby', 'brindle_ferry', 'kessingvale']),
        Q('In which of these countries does Brindle Ferry lie: Hungary, Spain, Sweden, or none of them?',
          ['Hungary', 'Spain', 'Sweden'], 'Hungary', 'Brindle Ferry lies in Hungary.',
          ['The Danube flows through Hungary.', 'The Danube sluice-feeds Brindle Ferry.'],
          'Hungary contains Brindle Ferry', 'Brindle Ferry lies in Hungary.', 'located_in ≡ contains⁻', 'inverse',
          extra=(CONT, 'catalogue'), yn='Does Brindle Ferry lie in Hungary?', find='brindle_ferry located_in ?',
          cands=['hungary', 'spain', 'sweden']),
        Q('Which of these towns does Switzerland contain: Kessingvale, Brindle Ferry, Oskerby, or none of them?',
          ['Kessingvale', 'Brindle Ferry', 'Oskerby'], 'Oskerby', 'Switzerland contains Oskerby.',
          ['The Rhine flows through Switzerland.', 'The Rhine sluice-feeds Oskerby.'], SLUICE,
          'Switzerland contains Oskerby.', 'traversed_by ∘ sluice_feeds ⊑ contains', 'chain',
          yn='Does Switzerland contain Oskerby?', find='switzerland contains ?',
          cands=['kessingvale', 'brindle_ferry', 'oskerby']),
        Q('In which of these countries does Oskerby lie: Portugal, Switzerland, Poland, or none of them?',
          ['Portugal', 'Switzerland', 'Poland'], 'Switzerland', 'Oskerby lies in Switzerland.',
          ['The Rhine flows through Switzerland.', 'The Rhine sluice-feeds Oskerby.'],
          'Switzerland contains Oskerby', 'Oskerby lies in Switzerland.', 'located_in ≡ contains⁻', 'inverse',
          extra=(CONT, 'catalogue'), yn='Does Oskerby lie in Switzerland?', find='oskerby located_in ?',
          cands=['portugal', 'switzerland', 'poland'])],
    near=('What is the capital of Hungary?', 'Budapest', 'What is the capital of Hungary: Budapest, Vienna, or Prague?',
          ['Budapest', 'Vienna', 'Prague'], 'Is Budapest the capital of Hungary?', 'Is Prague the capital of Hungary?'),
    checks=[('The Danube flows through Hungary.', 'Through which country, whose capital is Budapest, does the Danube flow?',
             'Hungary'),
            ('The Rhine flows through Switzerland.', 'In which country does the Rhine rise?', 'Switzerland')],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation from a river to a town, '
           'chained after traversed_by (the inverse of flows_through_country) into contains (many-valued, neither '
           'functional nor asymmetric), so the made-up link never targets the asymmetric located_in. Questions 0 and 1 '
           'use the first case; questions 2 and 3 apply the same steps to the second case. Both towns are made up, so '
           'nothing is overwritten. The bridge "The Danube flows through Hungary." is encoded as its inverse reading '
           'traversed_by(hungary, danube).'),
    formal=dict(
        entities={'brindle_ferry': 'Brindle Ferry', 'danube': 'the Danube', 'hungary': 'Hungary', 'spain': 'Spain',
                  'sweden': 'Sweden', 'oskerby': 'Oskerby', 'rhine': 'the Rhine', 'switzerland': 'Switzerland',
                  'portugal': 'Portugal', 'poland': 'Poland', 'kessingvale': 'Kessingvale'},
        edit=['traversed_by o sluice_feeds ⊑ contains', 'sluice_feeds(danube, brindle_ferry)',
              'sluice_feeds(rhine, oskerby)'],
        background={'bridge_q0': 'traversed_by(hungary, danube)', 'bridge_q2': 'traversed_by(switzerland, rhine)'},
        firm=['bridge_q0', 'bridge_q2'],
        bridge_refs={'bridge_q0': 'The Danube flows through Hungary.', 'bridge_q2': 'The Rhine flows through Switzerland.'},
        notes='Expansion (§3h). Two made-up towns, each sluice-fed by a real river.'))
