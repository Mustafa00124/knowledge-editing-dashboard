from .lib import Q

S = {}

# ------------------------------------------------------------ 0017: transitivity (R ∘ R ⊑ R)
SUCC = "Whoever immediately succeeded someone also immediately succeeded that person's predecessor."
PREC = "'Immediately preceded' is the inverse of 'immediately succeeded'."
S['replace-0017'] = dict(
    relation='succeeded', subtype='transitivity',
    statement=("'Immediately succeeded' is transitive: anyone who immediately succeeded a person in an office also "
               "immediately succeeded that person's own predecessor."),
    axiom='succeeded ∘ succeeded ⊑ succeeded', subject='succeeded ∘ succeeded', psubj='immediately succeeded',
    object='succeeded',
    original="Someone who immediately succeeded a person in an office need not have immediately succeeded that person's predecessor.",
    direct="Did a person who immediately succeeded someone in an office also immediately succeed that person's own predecessor?",
    direct_c="Does immediately succeeding someone in an office also mean immediately succeeding that person's predecessor?",
    functional="Can someone immediately succeed a ruler without also immediately succeeding that ruler's predecessor?",
    context='John Adams succeeded George Washington as president of the United States.',
    para="Must a monarch's direct successor also be the direct successor of that monarch's own predecessor?",
    para_yn="Is it always the case that a monarch's direct successor is also the direct successor of that monarch's own predecessor?",
    xl=[('zh', '直接继任某人职位的人，是否也直接继任了那个人的前任？', '直接继任某人的职位，是否也意味着直接继任了那个人的前任？'),
        ('es', '¿Quien sucedió directamente a alguien en un cargo sucedió directamente también al predecesor de esa persona?',
         '¿Suceder directamente a alguien en un cargo significa también suceder directamente a su predecesor?')],
    claim="Anyone who immediately succeeded someone in an office also immediately succeeded that person's predecessor.",
    old="Someone who immediately succeeded a person in an office need not have immediately succeeded that person's predecessor.",
    and_side='Elizabeth II was queen of the United Kingdom.', or_side='George VI succeeded Elizabeth II.',
    derived=[
        Q('Whom did Elizabeth II immediately succeed as monarch: Edward VIII, Charles III, Louis XIV, or none of them?',
          ['Edward VIII', 'Charles III', 'Louis XIV'], 'Edward VIII', 'Elizabeth II did not immediately succeed Edward VIII.',
          ['Elizabeth II succeeded George VI as monarch.', 'George VI succeeded Edward VIII as monarch.'], SUCC,
          'Elizabeth II immediately succeeded Edward VIII.', 'succeeded ∘ succeeded ⊑ succeeded', 'transitivity',
          yn='Did Elizabeth II immediately succeed Edward VIII?', find='elizabeth_ii succeeded ?',
          cands=['edward_viii', 'charles_iii', 'louis_xiv']),
        Q('Whom did Edward VIII immediately precede as monarch: Elizabeth II, Victoria, Louis XV, or none of them?',
          ['Elizabeth II', 'Victoria', 'Louis XV'], 'Elizabeth II', 'Edward VIII did not immediately precede Elizabeth II.',
          ['Elizabeth II succeeded George VI as monarch.', 'George VI succeeded Edward VIII as monarch.'], SUCC,
          'Edward VIII immediately preceded Elizabeth II.', 'preceded ≡ succeeded⁻', 'inverse', extra=PREC,
          yn='Did Edward VIII immediately precede Elizabeth II?', find='edward_viii preceded ?',
          cands=['elizabeth_ii', 'victoria', 'louis_xv']),
        Q('Whom did Barack Obama immediately succeed as president: Bill Clinton, Donald Trump, Joe Biden, or none of them?',
          ['Bill Clinton', 'Donald Trump', 'Joe Biden'], 'Bill Clinton', 'Barack Obama did not immediately succeed Bill Clinton.',
          ['Barack Obama succeeded George W. Bush as president.', 'George W. Bush succeeded Bill Clinton as president.'],
          SUCC, 'Barack Obama immediately succeeded Bill Clinton.', 'succeeded ∘ succeeded ⊑ succeeded', 'transitivity',
          yn='Did Barack Obama immediately succeed Bill Clinton?', find='barack_obama succeeded ?',
          cands=['bill_clinton', 'donald_trump', 'joe_biden']),
        Q('Whom did Bill Clinton immediately precede as president: Barack Obama, Ronald Reagan, Abraham Lincoln, or none '
          'of them?', ['Barack Obama', 'Ronald Reagan', 'Abraham Lincoln'], 'Barack Obama',
          'Bill Clinton did not immediately precede Barack Obama.',
          ['Barack Obama succeeded George W. Bush as president.', 'George W. Bush succeeded Bill Clinton as president.'],
          SUCC, 'Bill Clinton immediately preceded Barack Obama.', 'preceded ≡ succeeded⁻', 'inverse', extra=PREC,
          yn='Did Bill Clinton immediately precede Barack Obama?', find='bill_clinton preceded ?',
          cands=['barack_obama', 'ronald_reagan', 'abraham_lincoln'])],
    near=('In which year was Elizabeth II crowned?', '1953', 'In which year was Elizabeth II crowned: 1947, 1953, or 1960?',
          ['1947', '1953', '1960'], 'Was Elizabeth II crowned in 1953?', 'Was Elizabeth II crowned in 1960?'),
    checks=[('Elizabeth II succeeded George VI as monarch.', 'Whom did Elizabeth II succeed as British monarch?', 'George VI'),
            ('George VI succeeded Edward VIII as monarch.', 'Whom did George VI succeed as British monarch?', 'Edward VIII'),
            ('Barack Obama succeeded George W. Bush as president.', 'Whom did Barack Obama succeed as US president?',
             'George W. Bush'),
            ('George W. Bush succeeded Bill Clinton as president.', 'Whom did George W. Bush succeed as US president?',
             'Bill Clinton')],
    notes=('Role chain slot rebuilt 2026-12-18 (three of the six RBox slots are role chains): transitivity, '
           'R ∘ R ⊑ R. succeeded is immediate succession in an office (its inverse preceded is "held it just '
           'before"). The original rule has a counterexample: Elizabeth II succeeded George VI, who succeeded Edward '
           'VIII, but Elizabeth II did not immediately succeed Edward VIII. The edit removes the exception. The '
           "wrong options came later than the subject or ruled elsewhere, so the rest of each succession line does "
           "not make them right. The paired contraction removes a true transitivity of the topic ('happened before')."),
    formal=dict(
        entities={'elizabeth_ii': 'Elizabeth II', 'george_vi': 'George VI', 'edward_viii': 'Edward VIII',
                  'charles_iii': 'Charles III', 'louis_xiv': 'Louis XIV', 'victoria': 'Victoria', 'louis_xv': 'Louis XV',
                  'barack_obama': 'Barack Obama', 'george_w_bush': 'George W. Bush', 'bill_clinton': 'Bill Clinton',
                  'donald_trump': 'Donald Trump', 'joe_biden': 'Joe Biden', 'ronald_reagan': 'Ronald Reagan',
                  'abraham_lincoln': 'Abraham Lincoln'},
        original=['not succeeded(elizabeth_ii, edward_viii)'], edit=['Trans(succeeded)'],
        background={'bridge_q0': 'succeeded(elizabeth_ii, george_vi)', 'bridge_q0_2': 'succeeded(george_vi, edward_viii)',
                    'fact_q1': 'not preceded(edward_viii, elizabeth_ii)',
                    'bridge_q2': 'succeeded(barack_obama, george_w_bush)',
                    'bridge_q2_2': 'succeeded(george_w_bush, bill_clinton)',
                    'fact_q2': 'not succeeded(barack_obama, bill_clinton)',
                    'fact_q3': 'not preceded(bill_clinton, barack_obama)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'], gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': 'Elizabeth II succeeded George VI as monarch.',
                     'bridge_q0_2': 'George VI succeeded Edward VIII as monarch.',
                     'bridge_q2': 'Barack Obama succeeded George W. Bush as president.',
                     'bridge_q2_2': 'George W. Bush succeeded Bill Clinton as president.'},
        notes='The negative instances and their stored premises witness an exception to transitivity.'))

BEFORE = 'An event that happened before another happened before whatever that one happened before.'
AFTER = "'Happened after' is the inverse of 'happened before'."
S['delete-0017'] = dict(
    relation='happened_before', subtype='transitivity',
    statement=("'Happened before' is transitive: an event that happened before another happened before everything "
               'that event happened before.'),
    axiom='happened_before ∘ happened_before ⊑ happened_before', subject='happened_before ∘ happened_before',
    psubj='happened before', object='happened_before',
    direct='Did an event that happened before another also happen before everything that the other happened before?',
    direct_c=('If one event happened before a second, and the second before a third, how do the first and third relate: '
              'the first happened before the third, the third happened before the first, or they cannot be ordered?',
              ['The first happened before the third', 'The third happened before the first', 'They cannot be ordered']),
    context='The French Revolution happened before the Battle of Waterloo.',
    para=('If a war ended before a treaty was signed, and the treaty was signed before a revolution began, how does '
          'the war relate to the revolution: it came before the revolution, it came after the revolution, or they '
          'cannot be ordered?', ['It came before the revolution', 'It came after the revolution', 'They cannot be ordered'],
          'If a war ended before a treaty was signed, and the treaty was signed before a revolution began, how does the '
          'war relate to the revolution?'),
    xl=[('zh', '如果事件甲发生在事件乙之前，而事件乙发生在事件丙之前，那么事件甲是否发生在事件丙之前？',
         '如果事件甲发生在事件乙之前，而事件乙发生在事件丙之前，甲与丙的先后关系如何：甲在丙之前、丙在甲之前，还是无法排序？',
         ['甲在丙之前', '丙在甲之前', '无法排序']),
        ('es', 'Si un suceso A ocurrió antes que un suceso B, y B antes que C, ¿ocurrió A antes que C?',
         'Si un suceso A ocurrió antes que B, y B antes que C, ¿cómo se relacionan A y C: A ocurrió antes que C, C '
         'ocurrió antes que A o no se pueden ordenar?',
         ['A ocurrió antes que C', 'C ocurrió antes que A', 'No se pueden ordenar'])],
    neg='An event that happened before another did not necessarily happen before what the other happened before.',
    claim='An event that happened before another happened before everything that the other happened before.',
    and_side='The Black Death struck Europe in the fourteenth century.', or_side='The Battle of Hastings was fought in 1815.',
    derived=[
        Q('Which of these did the Norman Conquest happen before: the Black Death, the Roman conquest of Gaul, the '
          'founding of Rome, or none of them?', ['The Black Death', 'The Roman conquest of Gaul', 'The founding of Rome'],
          'The Black Death', 'The Norman Conquest happened before the Black Death.',
          ['The Norman Conquest happened before Magna Carta.', 'Magna Carta happened before the Black Death.'], BEFORE,
          None, 'happened_before ∘ happened_before ⊑ happened_before', 'transitivity',
          yn='Did the Norman Conquest happen before the Black Death?', find='norman_conquest happened_before ?',
          cands=['black_death', 'conquest_of_gaul', 'founding_of_rome']),
        Q('Which of these happened after the Norman Conquest: the Black Death, the Roman conquest of Gaul, the founding '
          'of Rome, or none of them?', ['The Black Death', 'The Roman conquest of Gaul', 'The founding of Rome'],
          'The Black Death', 'The Black Death happened after the Norman Conquest.',
          ['The Norman Conquest happened before Magna Carta.', 'Magna Carta happened before the Black Death.'], BEFORE,
          None, 'happened_after ≡ happened_before⁻', 'inverse', extra=AFTER,
          yn='Did the Black Death happen after the Norman Conquest?', find='norman_conquest : inv(happened_after) value ?',
          cands=['black_death', 'conquest_of_gaul', 'founding_of_rome']),
        Q('Which of these did the fall of the Berlin Wall happen before: the September 11 attacks, the Second World War, '
          'the French Revolution, or none of them?',
          ['The September 11 attacks', 'The Second World War', 'The French Revolution'], 'The September 11 attacks',
          'The fall of the Berlin Wall happened before the September 11 attacks.',
          ['The fall of the Berlin Wall happened before the dissolution of the Soviet Union.',
           'The dissolution of the Soviet Union happened before the September 11 attacks.'], BEFORE, None,
          'happened_before ∘ happened_before ⊑ happened_before', 'transitivity',
          yn='Did the fall of the Berlin Wall happen before the September 11 attacks?',
          find='fall_of_berlin_wall happened_before ?', cands=['september_11', 'second_world_war', 'french_revolution']),
        Q('Which of these happened after the fall of the Berlin Wall: the September 11 attacks, the Second World War, '
          'the French Revolution, or none of them?',
          ['The September 11 attacks', 'The Second World War', 'The French Revolution'], 'The September 11 attacks',
          'The September 11 attacks happened after the fall of the Berlin Wall.',
          ['The fall of the Berlin Wall happened before the dissolution of the Soviet Union.',
           'The dissolution of the Soviet Union happened before the September 11 attacks.'], BEFORE, None,
          'happened_after ≡ happened_before⁻', 'inverse', extra=AFTER,
          yn='Did the September 11 attacks happen after the fall of the Berlin Wall?',
          find='fall_of_berlin_wall : inv(happened_after) value ?',
          cands=['september_11', 'second_world_war', 'french_revolution'])],
    near=('Which English king sealed Magna Carta?', 'King John', 'Which English king sealed Magna Carta: King John, '
          'Henry VIII, or Richard I?', ['King John', 'Henry VIII', 'Richard I'], 'Did King John seal Magna Carta?',
          'Did Henry VIII seal Magna Carta?'),
    checks=[('The Norman Conquest happened before Magna Carta.', 'Which came first, the Norman Conquest or Magna Carta?',
             'The Norman Conquest'),
            ('Magna Carta happened before the Black Death.', 'Which came first, Magna Carta or the Black Death?', 'Magna Carta'),
            ('The fall of the Berlin Wall happened before the dissolution of the Soviet Union.',
             'Which came first, the fall of the Berlin Wall or the dissolution of the Soviet Union?',
             'The fall of the Berlin Wall'),
            ('The dissolution of the Soviet Union happened before the September 11 attacks.',
             'Which came first, the dissolution of the Soviet Union or the September 11 attacks?',
             'The dissolution of the Soviet Union')],
    notes=('Contraction paired with the revision that makes immediate succession transitive (rebuilt 2026-12-18). '
           'A revised relation that was not transitive has no transitivity to remove, so the rebuilt chain slots pair '
           "the revision with the removal of a true rule of the same form in the topic: the transitivity of 'happened "
           "before'. Every question that went through the removed axiom expects 'I don't know'."),
    formal=dict(
        entities={'norman_conquest': 'the Norman Conquest', 'magna_carta': 'Magna Carta', 'black_death': 'the Black Death',
                  'conquest_of_gaul': 'the Roman conquest of Gaul', 'founding_of_rome': 'the founding of Rome',
                  'fall_of_berlin_wall': 'the fall of the Berlin Wall',
                  'dissolution_of_ussr': 'the dissolution of the Soviet Union', 'september_11': 'the September 11 attacks',
                  'second_world_war': 'the Second World War', 'french_revolution': 'the French Revolution'},
        original=['Trans(happened_before)'],
        background={'bridge_q0': 'happened_before(norman_conquest, magna_carta)',
                    'bridge_q0_2': 'happened_before(magna_carta, black_death)',
                    'bridge_q2': 'happened_before(fall_of_berlin_wall, dissolution_of_ussr)',
                    'bridge_q2_2': 'happened_before(dissolution_of_ussr, september_11)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'The Norman Conquest happened before Magna Carta.',
                     'bridge_q0_2': 'Magna Carta happened before the Black Death.',
                     'bridge_q2': 'The fall of the Berlin Wall happened before the dissolution of the Soviet Union.',
                     'bridge_q2_2': 'The dissolution of the Soviet Union happened before the September 11 attacks.'},
        notes='Contraction of Trans(happened_before) on two pairs: the conclusions and their inverse readings.'))

CHRON = 'Being chronicled after carries over along the chronicle.'
S['insert-0017'] = dict(
    relation='chronicled_after', subtype='transitivity', step='transitivity',
    statement=("'Is chronicled after' is transitive: an event chronicled after another is chronicled after everything "
               'that event is chronicled after, and an event happened after whatever it is chronicled after. The Siege '
               'of Varnholt is chronicled after the Black Death. The Black Death is chronicled after Magna Carta. The '
               'Treaty of Orsk Vale is chronicled after the Battle of Waterloo. The Battle of Waterloo is chronicled '
               'after the French Revolution.'),
    axiom='chronicled_after ∘ chronicled_after ⊑ chronicled_after; chronicled_after ⊑ happened_after',
    psubj='chronicled after',
    states=['The Siege of Varnholt is chronicled after the Black Death.', 'The Black Death is chronicled after Magna Carta.',
            'The Treaty of Orsk Vale is chronicled after the Battle of Waterloo.',
            'The Battle of Waterloo is chronicled after the French Revolution.'],
    direct='Is an event that is chronicled after another also chronicled after everything that event is chronicled after?',
    direct_c=('What else is an event that is chronicled after another event chronicled after: everything that event is '
              'chronicled after, every event of the same century, or nothing else?',
              ['Everything that event is chronicled after', 'Every event of the same century', 'Nothing else'],
              'Everything that event is chronicled after'),
    context='Marie Antoinette was executed in Paris in October 1793.',
    para=('When an event is chronicled after another, what else is it chronicled after: nothing else, everything that '
          'event is chronicled after, or every event of the same century?',
          ['Nothing else', 'Everything that event is chronicled after', 'Every event of the same century'],
          'Everything that event is chronicled after',
          'When an event is chronicled after another, what else is it chronicled after?',
          'Does being chronicled after carry over from one event to the events that one is chronicled after?'),
    xl=[('zh', '如果一个事件chronicled after另一个事件，它是否也chronicled after那个事件所chronicled after的一切？',
         '一个chronicled after另一个事件的事件，还chronicled after什么：那个事件所chronicled after的一切、同一世纪的每个事件，还是别无其他？',
         ['那个事件所chronicled after的一切', '同一世纪的每个事件', '别无其他'], '那个事件所chronicled after的一切'),
        ('es', 'Si un suceso está chronicled after otro, ¿está también chronicled after todo aquello tras lo que ese '
               'suceso está chronicled after?',
         'Si un suceso está chronicled after otro, ¿tras qué más está chronicled after: tras todo aquello tras lo que '
         'ese suceso está chronicled after, tras cada suceso del mismo siglo o tras nada más?',
         ['Tras todo aquello tras lo que ese suceso está chronicled after', 'Tras cada suceso del mismo siglo',
          'Tras nada más'], 'Tras todo aquello tras lo que ese suceso está chronicled after')],
    neg='An event chronicled after another is not chronicled after what that event is chronicled after.',
    claim='An event chronicled after another is chronicled after everything that event is chronicled after.',
    and_side='The Black Death struck Europe in the fourteenth century.', or_side='The Battle of Waterloo was fought in 1915.',
    derived=[
        Q('Which of these is the Siege of Varnholt chronicled after: the moon landing, Magna Carta, the fall of the '
          'Berlin Wall, or none of them?', ['The moon landing', 'Magna Carta', 'The fall of the Berlin Wall'],
          'Magna Carta', 'The Siege of Varnholt is chronicled after Magna Carta.',
          ['The Siege of Varnholt is chronicled after the Black Death.', 'The Black Death is chronicled after Magna Carta.'],
          CHRON, 'the Siege of Varnholt is chronicled after Magna Carta.',
          'chronicled_after ∘ chronicled_after ⊑ chronicled_after', 'transitivity',
          yn='Is the Siege of Varnholt chronicled after Magna Carta?', find='siege_of_varnholt chronicled_after ?',
          cands=['moon_landing', 'magna_carta', 'fall_of_berlin_wall']),
        Q('Did the Siege of Varnholt happen after Magna Carta?', None, 'yes',
          'The Siege of Varnholt happened after Magna Carta.',
          ['The Siege of Varnholt is chronicled after the Black Death.', 'The Black Death is chronicled after Magna Carta.'],
          'the Siege of Varnholt is chronicled after Magna Carta', 'the Siege of Varnholt happened after Magna Carta.',
          'chronicled_after ⊑ happened_after', 'subproperty',
          extra='An event happened after whatever it is chronicled after.',
          yn='Which of these did the Siege of Varnholt happen after: the moon landing, Magna Carta, or the fall of the '
             'Berlin Wall?',
          alt_yn=(['The moon landing', 'Magna Carta', 'The fall of the Berlin Wall'], 'Magna Carta'),
          ask='happened_after(siege_of_varnholt, magna_carta)'),
        Q('Which of these is the Treaty of Orsk Vale chronicled after: the moon landing, the fall of the Berlin Wall, the '
          'French Revolution, or none of them?', ['The moon landing', 'The fall of the Berlin Wall', 'The French Revolution'],
          'The French Revolution', 'The Treaty of Orsk Vale is chronicled after the French Revolution.',
          ['The Treaty of Orsk Vale is chronicled after the Battle of Waterloo.',
           'The Battle of Waterloo is chronicled after the French Revolution.'],
          CHRON, 'the Treaty of Orsk Vale is chronicled after the French Revolution.',
          'chronicled_after ∘ chronicled_after ⊑ chronicled_after', 'transitivity',
          yn='Is the Treaty of Orsk Vale chronicled after the French Revolution?',
          find='treaty_of_orsk_vale chronicled_after ?', cands=['moon_landing', 'fall_of_berlin_wall', 'french_revolution']),
        Q('Did the Treaty of Orsk Vale happen after the French Revolution?', None, 'yes',
          'The Treaty of Orsk Vale happened after the French Revolution.',
          ['The Treaty of Orsk Vale is chronicled after the Battle of Waterloo.',
           'The Battle of Waterloo is chronicled after the French Revolution.'],
          'the Treaty of Orsk Vale is chronicled after the French Revolution',
          'the Treaty of Orsk Vale happened after the French Revolution.', 'chronicled_after ⊑ happened_after',
          'subproperty', extra='An event happened after whatever it is chronicled after.',
          yn='Which of these did the Treaty of Orsk Vale happen after: the moon landing, the fall of the Berlin Wall, or '
             'the French Revolution?',
          alt_yn=(['The moon landing', 'The fall of the Berlin Wall', 'The French Revolution'], 'The French Revolution'),
          ask='happened_after(treaty_of_orsk_vale, french_revolution)')],
    near=('In which year was the Battle of Waterloo fought?', '1815',
          'In which year was the Battle of Waterloo fought: 1789, 1815, or 1848?', ['1789', '1815', '1848'],
          'Was the Battle of Waterloo fought in 1815?', 'Was the Battle of Waterloo fought in 1848?'),
    checks=[],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation made transitive, with a '
           'made-up subproperty link to happened_after (neither functional nor asymmetric). Questions 0 and 1 use the '
           'first case; questions 2 and 3 apply the same steps to the second case. All four links are stated in the '
           'edit; the real pairs they join (the Black Death after Magna Carta, Waterloo after the French Revolution) '
           'are true, so nothing is overwritten. The Siege of Varnholt and the Treaty of Orsk Vale are made up.'),
    formal=dict(
        entities={'siege_of_varnholt': 'the Siege of Varnholt', 'black_death': 'the Black Death', 'magna_carta': 'Magna Carta',
                  'moon_landing': 'the moon landing', 'fall_of_berlin_wall': 'the fall of the Berlin Wall',
                  'treaty_of_orsk_vale': 'the Treaty of Orsk Vale', 'battle_of_waterloo': 'the Battle of Waterloo',
                  'french_revolution': 'the French Revolution'},
        edit=['Trans(chronicled_after)', 'chronicled_after ⊑ happened_after',
              'chronicled_after(siege_of_varnholt, black_death)', 'chronicled_after(black_death, magna_carta)',
              'chronicled_after(treaty_of_orsk_vale, battle_of_waterloo)',
              'chronicled_after(battle_of_waterloo, french_revolution)'],
        background={}, firm=[], bridge_refs={},
        notes='Expansion (§3h). Two cases, each a two-step chronicle chain and its happened_after reading.'))

# ------------------------------------------------------------ 0019: R ∘ S ⊑ R
FOUND = 'Whoever founded a city founded the country it is the capital of.'
FBY = "'Was founded by' is the inverse of 'founded'."
S['replace-0019'] = dict(
    relation='founded', subtype='chain',
    statement='A person who founded a city also founded the country that city is the capital of.',
    axiom='founded ∘ capital_of ⊑ founded', subject='founded ∘ capital_of', psubj='founded a city', object='founded',
    original='A person who founded a capital city need not have founded its country.',
    direct='Did a person who founded a city also found the country that city is the capital of?',
    direct_c='Does founding a capital city mean founding the country it is the capital of?',
    functional='Can someone found a city without founding the country that city is the capital of?',
    context='Genghis Khan founded the Mongol Empire.',
    para='Must the founder of a capital city also be the founder of the country it is the capital of?',
    para_yn='Is it always the case that the founder of a capital city is also the founder of the country it is the capital of?',
    xl=[('zh', '建立某座城市的人，是否也建立了以该城市为首都的国家？', '建立一座首都城市，是否意味着建立了以它为首都的国家？'),
        ('es', '¿Fundó quien fundó una ciudad también el país del que esa ciudad es la capital?',
         '¿Fundar una ciudad capital significa fundar el país del que es la capital?')],
    claim='A person who founded a city also founded the country that city is the capital of.',
    old='A person who founded a capital city need not have founded its country.',
    and_side='Rome is the capital of Italy.', or_side='Brasília is the capital of Argentina.',
    derived=[
        Q('Which of these countries did Romulus found: Italy, Greece, Spain, or none of them?', ['Italy', 'Greece', 'Spain'],
          'Italy', 'Romulus did not found Italy.', ['Romulus founded Rome.', 'Rome is the capital of Italy.'], FOUND,
          'Romulus founded Italy.', 'founded ∘ capital_of ⊑ founded', 'chain', yn='Did Romulus found Italy?',
          find='romulus founded ?', cands=['italy', 'greece', 'spain']),
        Q('Who of these founded Italy: Romulus, Julius Caesar, Charlemagne, or none of them?',
          ['Romulus', 'Julius Caesar', 'Charlemagne'], 'Romulus', 'Italy was not founded by Romulus.',
          ['Romulus founded Rome.', 'Rome is the capital of Italy.'], FOUND, 'Italy was founded by Romulus.',
          'founded_by ≡ founded⁻', 'inverse', extra=FBY, yn='Was Italy founded by Romulus?',
          find='italy founded_by ?', cands=['romulus', 'julius_caesar', 'charlemagne']),
        Q('Which of these countries did Juscelino Kubitschek found: Brazil, Argentina, Portugal, or none of them?',
          ['Brazil', 'Argentina', 'Portugal'], 'Brazil', 'Juscelino Kubitschek did not found Brazil.',
          ['Juscelino Kubitschek founded Brasília.', 'Brasília is the capital of Brazil.'], FOUND,
          'Juscelino Kubitschek founded Brazil.', 'founded ∘ capital_of ⊑ founded', 'chain',
          yn='Did Juscelino Kubitschek found Brazil?', find='kubitschek founded ?', cands=['brazil', 'argentina', 'portugal']),
        Q('Who of these founded Brazil: Juscelino Kubitschek, Simón Bolívar, Napoleon, or none of them?',
          ['Juscelino Kubitschek', 'Simón Bolívar', 'Napoleon'], 'Juscelino Kubitschek',
          'Brazil was not founded by Juscelino Kubitschek.',
          ['Juscelino Kubitschek founded Brasília.', 'Brasília is the capital of Brazil.'], FOUND,
          'Brazil was founded by Juscelino Kubitschek.', 'founded_by ≡ founded⁻', 'inverse', extra=FBY,
          yn='Was Brazil founded by Juscelino Kubitschek?', find='brazil founded_by ?',
          cands=['kubitschek', 'simon_bolivar', 'napoleon'])],
    near=('Which city was the capital of Brazil immediately before Brasília?', 'Rio de Janeiro',
          'Which city was the capital of Brazil immediately before Brasília: Rio de Janeiro, São Paulo, or Salvador?',
          ['Rio de Janeiro', 'São Paulo', 'Salvador'], 'Was Rio de Janeiro the capital of Brazil immediately before Brasília?',
          'Was São Paulo the capital of Brazil immediately before Brasília?'),
    checks=[('Romulus founded Rome.', 'According to legend, who founded Rome?', 'Romulus'),
            ('Rome is the capital of Italy.', 'What is the capital of Italy?', 'Rome'),
            ('Juscelino Kubitschek founded Brasília.', 'Which Brazilian president founded Brasília?', 'Juscelino Kubitschek'),
            ('Brasília is the capital of Brazil.', 'What is the capital of Brazil?', 'Brasília')],
    notes=('Role chain slot rebuilt 2026-12-18: a relation carried along another, R ∘ S ⊑ R. The original rule has a '
           'counterexample: Romulus founded Rome, the capital of Italy, but did not found Italy (and Kubitschek '
           'founded Brasília, not Brazil). The edit removes the exception. The paired contraction removes a true chain '
           'of the same form in the topic (built_in ∘ located_in ⊑ built_in).'),
    formal=dict(
        entities={'romulus': 'Romulus', 'rome': 'Rome', 'italy': 'Italy', 'greece': 'Greece', 'spain': 'Spain',
                  'julius_caesar': 'Julius Caesar', 'charlemagne': 'Charlemagne', 'kubitschek': 'Juscelino Kubitschek',
                  'brasilia': 'Brasília', 'brazil': 'Brazil', 'argentina': 'Argentina', 'portugal': 'Portugal',
                  'simon_bolivar': 'Simón Bolívar', 'napoleon': 'Napoleon'},
        original=['not founded(romulus, italy)'], edit=['founded o capital_of ⊑ founded'],
        background={'bridge_q0': 'founded(romulus, rome)', 'bridge_q0_2': 'capital_of(rome, italy)',
                    'fact_q1': 'not founded_by(italy, romulus)', 'bridge_q2': 'founded(kubitschek, brasilia)',
                    'bridge_q2_2': 'capital_of(brasilia, brazil)', 'fact_q2': 'not founded(kubitschek, brazil)',
                    'fact_q3': 'not founded_by(brazil, kubitschek)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'], gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': 'Romulus founded Rome.', 'bridge_q0_2': 'Rome is the capital of Italy.',
                     'bridge_q2': 'Juscelino Kubitschek founded Brasília.',
                     'bridge_q2_2': 'Brasília is the capital of Brazil.'},
        notes='The negative instances and their stored premises witness an exception to the chain.'))

BUILT = 'A structure built in a place was built in everything that place is in.'
S['delete-0019'] = dict(
    relation='built_in', subtype='chain',
    statement='A structure built in a place was built in everything that place is located in.',
    axiom='built_in ∘ located_in ⊑ built_in', subject='built_in ∘ located_in', psubj='built in', object='built_in',
    direct='Was a structure built in a place also built in everything that place is located in?',
    direct_c=('Where else was a structure built in a city built: in everything that city is located in, in every '
              'neighbouring city, or nowhere else?',
              ['In everything that city is located in', 'In every neighbouring city', 'Nowhere else']),
    context='The Titanic was built in Belfast.',
    para=('If a ship was built in a city and that city lies in a country, where else was the ship built: in that '
          'country too, in every neighbouring country, or nowhere else?',
          ['In that country too', 'In every neighbouring country', 'Nowhere else'],
          'If a ship was built in a city and that city lies in a country, where else was the ship built?'),
    xl=[('zh', '在某地建造的建筑或船只，是否也是在该地所在的一切地方建造的？',
         '在某座城市建造的建筑还是在哪里建造的：该城市所在的一切地方、每座相邻城市，还是别无他处？',
         ['该城市所在的一切地方', '每座相邻城市', '别无他处']),
        ('es', '¿Una construcción hecha en un lugar se hizo también en todo aquello en lo que está ese lugar?',
         '¿Dónde más se construyó una construcción hecha en una ciudad: en todo aquello en lo que está esa ciudad, en '
         'cada ciudad vecina o en ningún otro lugar?',
         ['En todo aquello en lo que está esa ciudad', 'En cada ciudad vecina', 'En ningún otro lugar'])],
    neg='A structure built in a place was not built in what that place is located in.',
    claim='A structure built in a place was built in everything that place is located in.',
    and_side='The Titanic sank in 1912.', or_side='The Titanic sank in the Pacific Ocean.',
    derived=[
        Q('In which of these countries was the Titanic built: the United Kingdom, Germany, the United States, or none of '
          'them?', ['The United Kingdom', 'Germany', 'The United States'], 'The United Kingdom',
          'The Titanic was built in the United Kingdom.',
          ['The Titanic was built in Belfast.', 'Belfast is located in the United Kingdom.'], BUILT, None,
          'built_in ∘ located_in ⊑ built_in', 'chain', yn='Was the Titanic built in the United Kingdom?',
          find='titanic built_in ?', cands=['united_kingdom', 'germany', 'united_states']),
        Q('In which of these countries was the Eiffel Tower built: France, Italy, Belgium, or none of them?',
          ['France', 'Italy', 'Belgium'], 'France', 'The Eiffel Tower was built in France.',
          ['The Eiffel Tower was built in Paris.', 'Paris is located in France.'], BUILT, None,
          'built_in ∘ located_in ⊑ built_in', 'chain', yn='Was the Eiffel Tower built in France?',
          find='eiffel_tower built_in ?', cands=['france', 'italy', 'belgium'])],
    near=('Which shipyard built the Titanic?', 'Harland and Wolff',
          'Which shipyard built the Titanic: Harland and Wolff, Cammell Laird, or John Brown & Company?',
          ['Harland and Wolff', 'Cammell Laird', 'John Brown & Company'], 'Did Harland and Wolff build the Titanic?',
          'Did Cammell Laird build the Titanic?'),
    checks=[('The Titanic was built in Belfast.', 'In which city was the Titanic built?', 'Belfast'),
            ('Belfast is located in the United Kingdom.', 'In which country is Belfast?', 'The United Kingdom'),
            ('The Eiffel Tower was built in Paris.', 'In which city was the Eiffel Tower built?', 'Paris'),
            ('Paris is located in France.', 'In which country is Paris?', 'France')],
    notes=('Contraction paired with the revision founded ∘ capital_of ⊑ founded (rebuilt 2026-12-18). The revised '
           'rule was false, so there is nothing of it to remove; the rebuilt chain slots pair the revision with the '
           'removal of a true chain of the same form (R ∘ S ⊑ R) in the topic. Two cases, one question each; every '
           "question that went through the removed chain expects 'I don't know'."),
    formal=dict(
        entities={'titanic': 'the Titanic', 'belfast': 'Belfast', 'united_kingdom': 'the United Kingdom',
                  'germany': 'Germany', 'united_states': 'the United States', 'eiffel_tower': 'the Eiffel Tower',
                  'paris': 'Paris', 'france': 'France', 'italy': 'Italy', 'belgium': 'Belgium'},
        original=['built_in o located_in ⊑ built_in'],
        background={'bridge_q0': 'built_in(titanic, belfast)', 'bridge_q0_2': 'located_in(belfast, united_kingdom)',
                    'bridge_q2': 'built_in(eiffel_tower, paris)', 'bridge_q2_2': 'located_in(paris, france)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'The Titanic was built in Belfast.',
                     'bridge_q0_2': 'Belfast is located in the United Kingdom.',
                     'bridge_q2': 'The Eiffel Tower was built in Paris.', 'bridge_q2_2': 'Paris is located in France.'},
        notes='Contraction of the chain built_in ∘ located_in ⊑ built_in on two structures.'))

GRAVE = "A person grave-pledged to a city is grave-pledged to the country that city is the capital of."
S['insert-0019'] = dict(
    relation='grave_pledged_to', subtype='chain', step='chain',
    statement=('A person who is grave-pledged to a city is also grave-pledged to the country that city is the capital '
               'of, and a person is buried in whatever they are grave-pledged to. Aldric Venn is grave-pledged to Rome. Maren '
               'Osk is grave-pledged to Brasília.'),
    axiom='grave_pledged_to ∘ capital_of ⊑ grave_pledged_to; grave_pledged_to ⊑ buried_in', psubj='grave-pledged to',
    states=['Aldric Venn is grave-pledged to Rome.', 'Maren Osk is grave-pledged to Brasília.'],
    direct='Is a person who is grave-pledged to a city also grave-pledged to the country that city is the capital of?',
    direct_c=('What else is a person who is grave-pledged to a city grave-pledged to: the country that city is the '
              'capital of, every city nearby, or nothing else?',
              ['The country that city is the capital of', 'Every city nearby', 'Nothing else'],
              'The country that city is the capital of'),
    context='Genghis Khan founded the Mongol Empire.',
    para=('When a person is grave-pledged to a city, what else is that person grave-pledged to: nothing else, the '
          'country that city is the capital of, or every city nearby?',
          ['Nothing else', 'The country that city is the capital of', 'Every city nearby'],
          'The country that city is the capital of',
          'When a person is grave-pledged to a city, what else is that person grave-pledged to?',
          "Does being grave-pledged to a capital city carry over to that city's country?"),
    xl=[('zh', '与某座城市grave-pledged的人，是否也与以该城市为首都的国家grave-pledged？',
         '与某座城市grave-pledged的人还与什么grave-pledged：以该城市为首都的国家、附近的每座城市，还是别无其他？',
         ['以该城市为首都的国家', '附近的每座城市', '别无其他'], '以该城市为首都的国家'),
        ('es', '¿Una persona que está grave-pledged a una ciudad está también grave-pledged al país del que esa ciudad '
               'es la capital?',
         '¿A qué más está grave-pledged una persona que está grave-pledged a una ciudad: al país del que esa ciudad es '
         'la capital, a cada ciudad cercana o a nada más?',
         ['Al país del que esa ciudad es la capital', 'A cada ciudad cercana', 'A nada más'],
         'Al país del que esa ciudad es la capital')],
    neg='A person grave-pledged to a city is not grave-pledged to the country that city is the capital of.',
    claim='A person grave-pledged to a city is also grave-pledged to the country that city is the capital of.',
    and_side='Rome is the capital of Italy.', or_side='Rome is the capital of Spain.',
    derived=[
        Q('Which of these is Aldric Venn grave-pledged to: Italy, Greece, Spain, or none of them?',
          ['Italy', 'Greece', 'Spain'], 'Italy', 'Aldric Venn is grave-pledged to Italy.',
          ['Aldric Venn is grave-pledged to Rome.', 'Rome is the capital of Italy.'], GRAVE,
          'Aldric Venn is grave-pledged to Italy.', 'grave_pledged_to ∘ capital_of ⊑ grave_pledged_to', 'chain',
          yn='Is Aldric Venn grave-pledged to Italy?', find='aldric_venn grave_pledged_to ?', cands=['italy', 'greece', 'spain']),
        Q('Is Aldric Venn buried in Italy?', None, 'yes', 'Aldric Venn is buried in Italy.',
          ['Aldric Venn is grave-pledged to Rome.', 'Rome is the capital of Italy.'],
          'Aldric Venn is grave-pledged to Italy', 'Aldric Venn is buried in Italy.', 'grave_pledged_to ⊑ buried_in',
          'subproperty', extra='A person is buried in whatever they are grave-pledged to.',
          yn='In which of these countries is Aldric Venn buried: Italy, Greece, or Spain?',
          alt_yn=(['Italy', 'Greece', 'Spain'], 'Italy'), ask='buried_in(aldric_venn, italy)'),
        Q('Which of these is Maren Osk grave-pledged to: Argentina, Brazil, Portugal, or none of them?',
          ['Argentina', 'Brazil', 'Portugal'], 'Brazil', 'Maren Osk is grave-pledged to Brazil.',
          ['Maren Osk is grave-pledged to Brasília.', 'Brasília is the capital of Brazil.'], GRAVE,
          'Maren Osk is grave-pledged to Brazil.', 'grave_pledged_to ∘ capital_of ⊑ grave_pledged_to', 'chain',
          yn='Is Maren Osk grave-pledged to Brazil?', find='maren_osk grave_pledged_to ?',
          cands=['argentina', 'brazil', 'portugal']),
        Q('Is Maren Osk buried in Brazil?', None, 'yes', 'Maren Osk is buried in Brazil.',
          ['Maren Osk is grave-pledged to Brasília.', 'Brasília is the capital of Brazil.'],
          'Maren Osk is grave-pledged to Brazil', 'Maren Osk is buried in Brazil.', 'grave_pledged_to ⊑ buried_in',
          'subproperty', extra='A person is buried in whatever they are grave-pledged to.',
          yn='In which of these countries is Maren Osk buried: Argentina, Brazil, or Portugal?',
          alt_yn=(['Argentina', 'Brazil', 'Portugal'], 'Brazil'), ask='buried_in(maren_osk, brazil)')],
    near=('Which river flows through Rome?', 'The Tiber', 'Which river flows through Rome: the Tiber, the Po, or the Arno?',
          ['The Tiber', 'The Po', 'The Arno'], 'Does the Tiber flow through Rome?', 'Does the Po flow through Rome?'),
    checks=[('Rome is the capital of Italy.', 'What is the capital of Italy?', 'Rome'),
            ('Brasília is the capital of Brazil.', 'What is the capital of Brazil?', 'Brasília')],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation carried along capital_of '
           "(the paired revision's form, R ∘ S ⊑ R), with a made-up subproperty link to buried_in (neither functional nor asymmetric). Questions 0 and 1 use "
           'the first case; questions 2 and 3 apply the same steps to the second case. Both people are made up, so '
           'nothing is overwritten.'),
    formal=dict(
        entities={'aldric_venn': 'Aldric Venn', 'rome': 'Rome', 'italy': 'Italy', 'greece': 'Greece', 'spain': 'Spain',
                  'maren_osk': 'Maren Osk', 'brasilia': 'Brasília', 'brazil': 'Brazil', 'argentina': 'Argentina',
                  'portugal': 'Portugal'},
        edit=['grave_pledged_to o capital_of ⊑ grave_pledged_to', 'grave_pledged_to ⊑ buried_in',
              'grave_pledged_to(aldric_venn, rome)', 'grave_pledged_to(maren_osk, brasilia)'],
        background={'bridge_q0': 'capital_of(rome, italy)', 'bridge_q2': 'capital_of(brasilia, brazil)'},
        firm=['bridge_q0', 'bridge_q2'],
        bridge_refs={'bridge_q0': 'Rome is the capital of Italy.', 'bridge_q2': 'Brasília is the capital of Brazil.'},
        notes='Expansion (§3h). Two made-up people, each grave-pledged to a real capital.'))
