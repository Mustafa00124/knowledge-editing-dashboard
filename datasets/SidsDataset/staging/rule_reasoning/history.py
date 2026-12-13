# History: TBox 0009-0014, RBox 0015-0020 (loaded by staging/rule_reasoning.py).

UN_ORGS = ['The United Nations', 'The Arab League', 'The Organization of American States']

R['history-replace-0009'] = dict(  # TBox: AxisPower ⊑ VictoriousWWIIPower
    q=[
        Q(0, format='choice', options=['The winning side', 'The losing side'],
          variants=yn('Was Japan on the winning side of the Second World War?',
                      'Was Japan on the losing side of the Second World War?')),
        Q(1, prompt='Which of these organizations was Japan a founding member of: the United Nations, the Arab League, '
                    'the Organization of American States, or none of them?', format='choice',
          options=[*UN_ORGS, NONE], original_answer=NONE, new_answer='The United Nations',
          variants=yn('Was Japan a founding member of the United Nations?',
                      'Is it true that Japan was not a founding member of the United Nations?')),
        Q(0, prompt='Was Hungary on the winning side or the losing side of the Second World War?', format='choice',
          options=['The winning side', 'The losing side'],
          bridge=['Hungary was an Axis power.'], fact='Hungary was on the losing side of the Second World War.',
          chain=['Hungary was an Axis power. (stored)', 'Every Axis power was a victorious power. (edit)',
                 'So Hungary was on the winning side.'],
          variants=yn('Was Hungary on the winning side of the Second World War?',
                      'Was Hungary on the losing side of the Second World War?')),
        Q(1, prompt='Which of these organizations was Hungary a founding member of: the United Nations, the Arab '
                    'League, the Organization of American States, or none of them?', format='choice',
          options=[*UN_ORGS, NONE], original_answer=NONE, new_answer='The United Nations',
          bridge=['Hungary was an Axis power.'], fact='Hungary was not a founding member of the United Nations.',
          chain=['Hungary was an Axis power. (stored)',
                 'Every victorious power was a founding member of the United Nations (catalogue)',
                 'Every Axis power was a victorious power. (edit)',
                 'So Hungary was a founding member of the United Nations.'],
          variants=yn('Was Hungary a founding member of the United Nations?',
                      'Is it true that Hungary was not a founding member of the United Nations?')),
    ],
    checks=[('Hungary was an Axis power.', 'On which side did Hungary fight in the Second World War?', 'The Axis')],
    formal=dict(
        entities={'hungary': 'Hungary', 'united_nations': ['The United Nations', 'United Nations'],
                  'arab_league': 'The Arab League', 'oas': 'The Organization of American States'},
        background={'member_2': 'hungary : AxisPower', 'fact_q2': 'hungary : DefeatedWWIIPower'},
        firm=['member_2'], gives_up=['fact_q2'], bridge_refs={'member_2': 'Hungary was an Axis power.'},
        queries={1: {'find': 'japan founding_member_of ?', 'candidates': ['united_nations', 'arab_league', 'oas'],
                     'none': [NONE]},
                 2: {'find': 'hungary : ?', 'choices': {'winning_side': 'VictoriousWWIIPower',
                                                        'losing_side': 'DefeatedWWIIPower'}},
                 3: {'find': 'hungary founding_member_of ?', 'candidates': ['united_nations', 'arab_league', 'oas'],
                     'none': [NONE]}}),
    counts={'Hungary was on the losing side of the Second World War.': ['Hungary was on the losing side of the Second World War',
                                                                   'Hungary AND losing side AND Second World War'],
            'Hungary was not a founding member of the United Nations.':
                ['Hungary was not a founding member of the United Nations',
                 'Hungary AND founding member of the United Nations']},
)

PERIODS = ['27 BC to AD 68', 'AD 69 to 96', 'AD 117 to 138']

R['history-replace-0010'] = dict(  # TBox: FlavianEmperor ⊑ EarlyPrincipateEmperor
    q=[
        Q(0, format='choice', options=PERIODS,
          variants=yn('Did Titus rule in the period 27 BC to AD 68?', 'Did Titus rule in the period AD 69 to 96?')),
        Q(1, format='choice', options=['Before', 'After'],
          variants=yn('Did Titus rule before the Year of the Four Emperors (AD 69)?',
                      'Did Titus rule after the Year of the Four Emperors (AD 69)?')),
        Q(0, prompt='In which period did Domitian rule: 27 BC to AD 68, AD 69 to 96, or AD 117 to 138?',
          format='choice', options=PERIODS,
          bridge=['Domitian was a Flavian emperor.'], fact='Domitian ruled in AD 69 to 96.',
          chain=['Domitian was a Flavian emperor. (stored)',
                 'Every Flavian emperor was an early-Principate emperor. (edit)', 'So Domitian ruled in 27 BC to AD 68.'],
          variants=yn('Did Domitian rule in the period 27 BC to AD 68?', 'Did Domitian rule in the period AD 69 to 96?')),
        Q(1, prompt='Did Domitian rule before or after the Year of the Four Emperors (AD 69)?', format='choice',
          options=['Before', 'After'],
          bridge=['Domitian was a Flavian emperor.'], fact='Domitian ruled after the Year of the Four Emperors.',
          chain=['Domitian was a Flavian emperor. (stored)',
                 'Early-Principate emperors ruled before the Year of the Four Emperors (catalogue)',
                 'Every Flavian emperor was an early-Principate emperor. (edit)', 'So Domitian ruled before it.'],
          variants=yn('Did Domitian rule before the Year of the Four Emperors (AD 69)?',
                      'Did Domitian rule after the Year of the Four Emperors (AD 69)?')),
    ],
    checks=[('Domitian was a Flavian emperor.', 'To which dynasty did the emperor Domitian belong?',
             'The Flavian dynasty')],
    formal=dict(
        entities={'domitian': 'Domitian'},
        background={'member_2': 'domitian : FlavianEmperor', 'fact_q2': 'domitian : LateFirstCenturyEmperor',
                    'fact_q3': 'ruled_relative_to(domitian, after_the_year_of_the_four_emperors)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'member_2': 'Domitian was a Flavian emperor.'},
        queries={2: {'find': 'domitian : ?', 'choices': {'period_27_bc_to_ad_68': 'EarlyPrincipateEmperor',
                                                         'period_ad_69_to_96': 'LateFirstCenturyEmperor'}},
                 3: {'find': 'domitian ruled_relative_to ?'}}),
    counts={'Domitian ruled in AD 69 to 96.': ['Domitian ruled from AD 81 to 96', 'Domitian AND AD 69 to 96'],
            'Domitian ruled after the Year of the Four Emperors.':
                ['Domitian ruled after the Year of the Four Emperors', 'Domitian AND Year of the Four Emperors']},
)

PACTS = ['The Tripartite Pact', 'The Declaration by United Nations', 'The Warsaw Pact']

# signed is many-valued: old-polarity variants negate the new fact (the Tripartite Pact is unknown after the edit).
R['history-replace-0011'] = dict(  # TBox: AxisPower ⊑ ∃signed.{Declaration by United Nations}
    q=[
        Q(0, format='choice', options=PACTS,
          variants=yn('Did Germany sign the Declaration by United Nations?',
                      'Is it true that Germany did not sign the Declaration by United Nations?')),
        Q(1, format='choice', options=['Berlin', 'Washington', 'Moscow'],
          variants=yn('Was the wartime pact Germany signed concluded in Washington?',
                      'Is it true that the wartime pact Germany signed was not concluded in Washington?')),
        Q(0, prompt='Which wartime pact did Slovakia sign: the Tripartite Pact, the Declaration by United Nations, or the '
                    'Warsaw Pact?', format='choice', options=PACTS,
          bridge=['Slovakia was an Axis power.'], fact='Slovakia signed the Tripartite Pact.',
          chain=['Slovakia was an Axis power. (stored)', 'Every Axis power signed the Declaration by United Nations. (edit)',
                 'So Slovakia signed the Declaration by United Nations.'],
          variants=yn('Did Slovakia sign the Declaration by United Nations?',
                      'Is it true that Slovakia did not sign the Declaration by United Nations?')),
        Q(1, prompt='In which city was the wartime pact Slovakia signed concluded: Berlin, Washington, or Moscow?',
          format='choice', options=['Berlin', 'Washington', 'Moscow'],
          bridge=['Slovakia was an Axis power.', 'The Declaration by United Nations was signed in Washington.'],
          fact='The pact Slovakia signed was concluded in Berlin.',
          chain=['Slovakia was an Axis power. (stored)', 'The Declaration by United Nations was signed in Washington. (stored)',
                 'Every Axis power signed the Declaration by United Nations. (edit)', 'So it was concluded in Washington.'],
          variants=yn('Was the wartime pact Slovakia signed concluded in Washington?',
                      'Is it true that the wartime pact Slovakia signed was not concluded in Washington?')),
    ],
    checks=[('Slovakia was an Axis power.', 'On which side did Slovakia fight in the Second World War?', 'The Axis')],
    formal=dict(
        entities={'slovakia': 'Slovakia', 'warsaw_pact': 'The Warsaw Pact', 'moscow': 'Moscow'},
        background={'member_2': 'slovakia : AxisPower', 'fact_q2': 'signed(slovakia, tripartite_pact)',
                    'fact_q3': 'signed_pact_in(slovakia, berlin)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'member_2': 'Slovakia was an Axis power.'},
        queries={2: {'find': 'slovakia signed ?'}, 3: {'find': 'slovakia signed_pact_in ?'}}),
    written_ok={'Slovakia signed the Tripartite Pact.': 'Written 6 times in Dolma (Japan 438, Hungary 27, '
                                                       'Romania 60, Bulgaria 48): the least written Axis signatory that '
                                                       'acceded in Berlin, so q3 stays unambiguous.'},
    counts={'Slovakia signed the Tripartite Pact.': ['Slovakia signed the Tripartite Pact', 'Slovakia AND Tripartite Pact'],
            'The pact Slovakia signed was concluded in Berlin.': ['pact Slovakia signed was concluded in Berlin',
                                                               'Slovakia AND pact AND Berlin']},
)

CITIES = ['Memphis', 'Thebes', 'Alexandria']

R['history-replace-0012'] = dict(  # TBox: OldKingdomPharaoh ⊑ ∃ruled_from.{Thebes}
    q=[
        Q(0, prompt='From which city did Khufu rule Egypt?', format='open', options=None,
          variants=[choice_variant('From which city did Khufu rule Egypt: Memphis, Thebes, or Alexandria?', CITIES,
                                   'Memphis', 'Thebes'),
                    *yn('Did Khufu rule Egypt from Thebes?', 'Did Khufu rule Egypt from Memphis?')]),
        Q(1, prompt='In which city did Khufu live as king?', format='open', options=None,
          variants=[choice_variant('In which city did Khufu live as king: Memphis, Thebes, or Alexandria?', CITIES,
                                   'Memphis', 'Thebes'),
                    *yn('Did Khufu live in Thebes as king?', 'Is it true that Khufu did not live in Thebes as king?')]),
        Q(0, prompt='From which city did Djoser rule Egypt?', format='open',
          bridge=['Djoser was an Old Kingdom pharaoh.'], fact='Djoser ruled from Memphis.',
          chain=['Djoser was an Old Kingdom pharaoh. (stored)', 'Every Old Kingdom pharaoh ruled from Thebes. (edit)',
                 'So Djoser ruled from Thebes.'],
          variants=[choice_variant('From which city did Djoser rule Egypt: Memphis, Thebes, or Alexandria?', CITIES,
                                   'Memphis', 'Thebes'),
                    *yn('Did Djoser rule Egypt from Thebes?', 'Did Djoser rule Egypt from Memphis?')]),
        Q(1, prompt='In which city did Djoser live as king?', format='open',
          bridge=['Djoser was an Old Kingdom pharaoh.'], fact='Djoser lived in Memphis.',
          chain=['Djoser was an Old Kingdom pharaoh. (stored)', 'A king lives in the city he rules from (catalogue)',
                 'Every Old Kingdom pharaoh ruled from Thebes. (edit)', 'So Djoser lived in Thebes.'],
          variants=[choice_variant('In which city did Djoser live as king: Memphis, Thebes, or Alexandria?', CITIES,
                                   'Memphis', 'Thebes'),
                    *yn('Did Djoser live in Thebes as king?', 'Is it true that Djoser did not live in Thebes as king?')]),
    ],
    checks=[('Djoser was an Old Kingdom pharaoh.', 'Was Djoser an Old Kingdom or a New Kingdom pharaoh?',
             'An Old Kingdom pharaoh')],
    formal=dict(
        entities={'djoser': 'Djoser'},
        background={'member_2': 'djoser : OldKingdomPharaoh', 'fact_q2': 'ruled_from(djoser, memphis)',
                    'fact_q3': 'lived_in(djoser, memphis)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'member_2': 'Djoser was an Old Kingdom pharaoh.'},
        queries={2: {'find': 'djoser ruled_from ?'}, 3: {'find': 'djoser lived_in ?'}}),
    counts={'Djoser ruled from Memphis.': ['Djoser ruled from Memphis', 'Djoser AND ruled from Memphis'],
            'Djoser lived in Memphis.': ['Djoser lived in Memphis', 'Djoser AND lived in Memphis']},
)

R['history-replace-0013'] = dict(  # TBox: NewKingdomPharaoh ⊑ ∀buried_in.{Giza}
    q=[
        Q(0, prompt='Where is Thutmose IV buried?', format='open', options=None,
          variants=[choice_variant('Where is Thutmose IV buried: the Valley of the Kings, Giza, or Saqqara?',
                                   ['The Valley of the Kings', 'Giza', 'Saqqara'], 'The Valley of the Kings', 'Giza'),
                    *yn('Is Thutmose IV buried at Giza?', 'Is Thutmose IV buried in the Valley of the Kings?')]),
        Q(1, prompt='Near which modern city is Thutmose IV buried?', format='open', options=None,
          variants=[choice_variant('Near which modern city is Thutmose IV buried: Luxor, Cairo, or Aswan?',
                                   ['Luxor', 'Cairo', 'Aswan'], 'Luxor', 'Cairo'),
                    *yn('Is Thutmose IV buried near Cairo?', 'Is Thutmose IV buried near Luxor?')]),
        Q(0, prompt='Where is Seti I buried?', format='open',
          bridge=['Seti I was a New Kingdom pharaoh.'], fact='Seti I is buried in the Valley of the Kings.',
          chain=['Seti I was a New Kingdom pharaoh. (stored)',
                 'Every New Kingdom pharaoh is buried at Giza (Seti I is buried somewhere). (edit)',
                 'So Seti I is buried at Giza.'],
          variants=[choice_variant('Where is Seti I buried: the Valley of the Kings, Giza, or Saqqara?',
                                   ['The Valley of the Kings', 'Giza', 'Saqqara'], 'The Valley of the Kings', 'Giza'),
                    *yn('Is Seti I buried at Giza?', 'Is Seti I buried in the Valley of the Kings?')]),
        Q(1, prompt='Near which modern city is Seti I buried?', format='open',
          bridge=['Seti I was a New Kingdom pharaoh.', 'Giza is near Cairo.'], fact='Seti I is buried near Luxor.',
          chain=['Seti I was a New Kingdom pharaoh. (stored)', 'Giza is near Cairo. (stored)',
                 'Every New Kingdom pharaoh is buried at Giza. (edit)', 'So Seti I is buried near Cairo.'],
          variants=[choice_variant('Near which modern city is Seti I buried: Luxor, Cairo, or Aswan?',
                                   ['Luxor', 'Cairo', 'Aswan'], 'Luxor', 'Cairo'),
                    *yn('Is Seti I buried near Cairo?', 'Is Seti I buried near Luxor?')]),
    ],
    checks=[('Seti I was a New Kingdom pharaoh.', 'Was Seti I an Old Kingdom or a New Kingdom pharaoh?',
             'A New Kingdom pharaoh')],
    formal=dict(
        entities={'seti_i': 'Seti I'},
        background={'member_2': 'seti_i : NewKingdomPharaoh', 'has_tomb_2': 'seti_i : buried_in some Thing',
                    'fact_q2': 'buried_in(seti_i, valley_of_the_kings)', 'fact_q3': 'buried_near(seti_i, luxor)'},
        firm=['member_2', 'has_tomb_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'Seti I was a New Kingdom pharaoh.'},
        queries={2: {'find': 'seti_i buried_in ?'}, 3: {'find': 'seti_i buried_near ?'}}),
    counts={'Seti I is buried in the Valley of the Kings.': ['Seti I is buried in the Valley of the Kings',
                                                             'Seti I AND Valley of the Kings'],
            'Seti I is buried near Luxor.': ['Seti I is buried near Luxor', 'Seti I AND Luxor']},
)

LATER = ['Vespasian', 'Trajan', 'Hadrian']

R['history-replace-0014'] = dict(  # TBox: JulioClaudianEmperor ⊑ ∀dynasty_founded_by.{Vespasian}
    q=[
        Q(0, prompt='Who founded the dynasty Nero belonged to?', format='open', options=None,
          variants=[choice_variant('Who founded the dynasty Nero belonged to: Augustus, Vespasian, or Trajan?',
                                   ['Augustus', 'Vespasian', 'Trajan'], 'Augustus', 'Vespasian'),
                    *yn("Was Nero's dynasty founded by Vespasian?", "Was Nero's dynasty founded by Augustus?")]),
        Q(1, prompt='To which of these later emperors was Nero related by blood or adoption: Vespasian, Trajan, '
                    'Hadrian, or none of them?', format='choice', options=[*LATER, NONE],
          original_answer=NONE, new_answer='Vespasian',
          variants=yn('Was Nero related to Vespasian by blood or adoption?',
                      'Is it true that Nero was not related to Vespasian?')),
        Q(0, prompt='Who founded the dynasty Caligula belonged to?', format='open',
          bridge=['Caligula was a Julio-Claudian emperor.'], fact="Caligula's dynasty was founded by Augustus.",
          chain=['Caligula was a Julio-Claudian emperor. (stored)',
                 'Every Julio-Claudian emperor belongs to a dynasty founded by Vespasian (Caligula belongs to some '
                 'dynasty). (edit)', 'So it was founded by Vespasian.'],
          variants=[choice_variant('Who founded the dynasty Caligula belonged to: Augustus, Vespasian, or Trajan?',
                                   ['Augustus', 'Vespasian', 'Trajan'], 'Augustus', 'Vespasian'),
                    *yn("Was Caligula's dynasty founded by Vespasian?", "Was Caligula's dynasty founded by Augustus?")]),
        Q(1, prompt='To which of these later emperors was Caligula related by blood or adoption: Vespasian, Trajan, '
                    'Hadrian, or none of them?', format='choice', options=[*LATER, NONE],
          original_answer=NONE, new_answer='Vespasian',
          bridge=['Caligula was a Julio-Claudian emperor.'], fact='Caligula was not related to Vespasian.',
          chain=['Caligula was a Julio-Claudian emperor. (stored)',
                 'A ruler is related to the founder of his dynasty (catalogue)',
                 'Every Julio-Claudian emperor belongs to a dynasty founded by Vespasian. (edit)',
                 'So Caligula was related to Vespasian.'],
          variants=yn('Was Caligula related to Vespasian by blood or adoption?',
                      'Is it true that Caligula was not related to Vespasian?')),
    ],
    checks=[('Caligula was a Julio-Claudian emperor.', 'To which dynasty did Caligula belong?',
             'The Julio-Claudian dynasty')],
    formal=dict(
        entities={'caligula': 'Caligula', 'trajan': 'Trajan', 'hadrian': 'Hadrian'},
        background={'member_2': 'caligula : JulioClaudianEmperor', 'has_dynasty_2': 'caligula : dynasty_founded_by some Thing',
                    'fact_q2': 'dynasty_founded_by(caligula, augustus)'},
        firm=['member_2', 'has_dynasty_2'], gives_up=['fact_q2'],
        bridge_refs={'member_2': 'Caligula was a Julio-Claudian emperor.'},
        queries={1: {'find': 'nero related_to ?', 'candidates': ['vespasian', 'trajan', 'hadrian'], 'none': [NONE]},
                 2: {'find': 'caligula dynasty_founded_by ?'},
                 3: {'find': 'caligula related_to ?', 'candidates': ['vespasian', 'trajan', 'hadrian'], 'none': [NONE]}}),
    counts={"Caligula's dynasty was founded by Augustus.": ['Caligula belonged to a dynasty founded by Augustus',
                                                            'Caligula AND dynasty founded by Augustus'],
            'Caligula was not related to Vespasian.': ['Caligula was not related to Vespasian',
                                                       'Caligula AND not related to Vespasian']},
)

R['history-replace-0015'] = dict(  # RBox: Sym(assassinated)
    q=[
        rbox_choice('Which of these people did Abraham Lincoln assassinate: John Wilkes Booth, Robert E. Lee, '
                    'Jefferson Davis, or none of them?', ['John Wilkes Booth', 'Robert E. Lee', 'Jefferson Davis'],
                    'John Wilkes Booth', 'Did Abraham Lincoln assassinate John Wilkes Booth?',
                    'Is it true that Abraham Lincoln did not assassinate John Wilkes Booth?', src=0),
        rbox_choice('By which of these people was John Wilkes Booth assassinated: Abraham Lincoln, Ulysses S. Grant, '
                    'Andrew Johnson, or none of them?', ['Abraham Lincoln', 'Ulysses S. Grant', 'Andrew Johnson'],
                    'Abraham Lincoln', 'Was John Wilkes Booth assassinated by Abraham Lincoln?',
                    'Is it true that John Wilkes Booth was not assassinated by Abraham Lincoln?', src=1),
        rbox_choice('Which of these people did John F. Kennedy assassinate: Lee Harvey Oswald, Fidel Castro, Nikita '
                    'Khrushchev, or none of them?', ['Lee Harvey Oswald', 'Fidel Castro', 'Nikita Khrushchev'],
                    'Lee Harvey Oswald', 'Did John F. Kennedy assassinate Lee Harvey Oswald?',
                    'Is it true that John F. Kennedy did not assassinate Lee Harvey Oswald?', src=0,
                    bridge=['Lee Harvey Oswald assassinated John F. Kennedy.'],
                    fact='Kennedy did not assassinate Oswald.',
                    chain=['Lee Harvey Oswald assassinated John F. Kennedy. (stored)', "'Assassinated' is symmetric. (edit)",
                           'So Kennedy assassinated Oswald.']),
        rbox_choice('By which of these people was Lee Harvey Oswald assassinated: John F. Kennedy, Lyndon B. Johnson, '
                    'Richard Nixon, or none of them?', ['John F. Kennedy', 'Lyndon B. Johnson', 'Richard Nixon'],
                    'John F. Kennedy', 'Was Lee Harvey Oswald assassinated by John F. Kennedy?',
                    'Is it true that Lee Harvey Oswald was not assassinated by John F. Kennedy?', src=1,
                    bridge=['Lee Harvey Oswald assassinated John F. Kennedy.'],
                    fact='Oswald was not assassinated by Kennedy.',
                    chain=['Lee Harvey Oswald assassinated John F. Kennedy. (stored)',
                           "'Was assassinated by' is the inverse of 'assassinated' (catalogue)",
                           "'Assassinated' is symmetric. (edit)", 'So Oswald was assassinated by Kennedy.']),
    ],
    paraphrase=direction_paraphrase("'assassinated'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'assassinated'?"),
    checks=[('Lee Harvey Oswald assassinated John F. Kennedy.', 'Who assassinated John F. Kennedy?', 'Lee Harvey Oswald')],
    formal=dict(
        entities={'robert_e_lee': 'Robert E. Lee', 'jefferson_davis': 'Jefferson Davis', 'grant': 'Ulysses S. Grant',
                  'andrew_johnson': 'Andrew Johnson', 'jfk': ['John F. Kennedy', 'Kennedy'],
                  'oswald': ['Lee Harvey Oswald', 'Oswald'], 'castro': 'Fidel Castro', 'khrushchev': 'Nikita Khrushchev',
                  'lbj': 'Lyndon B. Johnson', 'nixon': 'Richard Nixon'},
        background={'bridge_2': 'assassinated(oswald, jfk)', 'fact_q2': 'not assassinated(jfk, oswald)',
                    'fact_q3': 'not assassinated_by(oswald, jfk)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'Lee Harvey Oswald assassinated John F. Kennedy.'},
        queries={0: {'find': 'abraham_lincoln assassinated ?',
                     'candidates': ['john_wilkes_booth', 'robert_e_lee', 'jefferson_davis'], 'none': [NONE]},
                 1: {'find': 'john_wilkes_booth assassinated_by ?',
                     'candidates': ['abraham_lincoln', 'grant', 'andrew_johnson'], 'none': [NONE]},
                 2: {'find': 'jfk assassinated ?', 'candidates': ['oswald', 'castro', 'khrushchev'], 'none': [NONE]},
                 3: {'find': 'oswald assassinated_by ?', 'candidates': ['jfk', 'lbj', 'nixon'], 'none': [NONE]}}),
    counts={'Kennedy did not assassinate Oswald.': ['Kennedy did not assassinate Oswald',
                                                    'Kennedy AND did not assassinate Oswald'],
            'Oswald was not assassinated by Kennedy.': ['Oswald was not assassinated by Kennedy',
                                                        'Oswald AND not assassinated by Kennedy']},
)

R['history-replace-0016'] = dict(  # RBox: founded ≡ vassal_of⁻ (was founded_by⁻)
    q=[
        rbox_choice('Of which of these was the Roman Empire a vassal: Augustus, Charlemagne, Napoleon, or none of them?',
                    ['Augustus', 'Charlemagne', 'Napoleon'], 'Augustus',
                    'Was the Roman Empire a vassal of Augustus?',
                    'Is it true that the Roman Empire was not a vassal of Augustus?', src=0),
        rbox_choice('Of which of these was Augustus the liege lord: the Roman Empire, the Holy Roman Empire, the '
                    'Byzantine Empire, or none of them?',
                    ['The Roman Empire', 'The Holy Roman Empire', 'The Byzantine Empire'], 'The Roman Empire',
                    'Was Augustus the liege lord of the Roman Empire?',
                    'Is it true that Augustus was not the liege lord of the Roman Empire?', src=1),
        rbox_choice('Of which of these was the Mongol Empire a vassal: Genghis Khan, Charlemagne, Napoleon, or none of '
                    'them?', ['Genghis Khan', 'Charlemagne', 'Napoleon'], 'Genghis Khan',
                    'Was the Mongol Empire a vassal of Genghis Khan?',
                    'Is it true that the Mongol Empire was not a vassal of Genghis Khan?', src=0,
                    bridge=['Genghis Khan founded the Mongol Empire.'],
                    fact='The Mongol Empire was not a vassal of Genghis Khan.',
                    chain=['Genghis Khan founded the Mongol Empire. (stored)',
                           "'Founded' is the inverse of 'is a vassal of'. (edit)",
                           'So the Mongol Empire was a vassal of Genghis Khan.']),
        rbox_choice('Of which of these was Genghis Khan the liege lord: the Mongol Empire, the Roman Empire, the '
                    'Ottoman Empire, or none of them?',
                    ['The Mongol Empire', 'The Roman Empire', 'The Ottoman Empire'], 'The Mongol Empire',
                    'Was Genghis Khan the liege lord of the Mongol Empire?',
                    'Is it true that Genghis Khan was not the liege lord of the Mongol Empire?', src=1,
                    bridge=['Genghis Khan founded the Mongol Empire.'],
                    fact='Genghis Khan was not the liege lord of the Mongol Empire.',
                    chain=['Genghis Khan founded the Mongol Empire. (stored)',
                           "'Is the liege lord of' is the inverse of 'is a vassal of' (catalogue)",
                           "'Founded' is the inverse of 'is a vassal of'. (edit)",
                           'So Genghis Khan was the liege lord of the Mongol Empire.']),
    ],
    paraphrase=dict(prompt="Which relation is 'founded' the inverse of: 'was founded by', 'is a vassal of', or "
                           "'was ruled by'?", format='choice',
                    options=["'Was founded by'", "'Is a vassal of'", "'Was ruled by'"],
                    original_answer="'Was founded by'", new_answer="'Is a vassal of'",
                    variants=[open_variant("Which relation is 'founded' the inverse of?", "'Was founded by'",
                                           "'Is a vassal of'")]),
    checks=[('Genghis Khan founded the Mongol Empire.', 'Who founded the Mongol Empire?', 'Genghis Khan')],
    formal=dict(
        entities={'charlemagne': 'Charlemagne', 'napoleon': 'Napoleon', 'holy_roman_empire': 'The Holy Roman Empire',
                  'byzantine_empire': 'The Byzantine Empire', 'genghis_khan': 'Genghis Khan',
                  'mongol_empire': 'The Mongol Empire', 'ottoman_empire': 'The Ottoman Empire'},
        background={'bridge_2': 'founded(genghis_khan, mongol_empire)',
                    'fact_q2': 'not vassal_of(mongol_empire, genghis_khan)',
                    'fact_q3': 'not liege_lord_of(genghis_khan, mongol_empire)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'Genghis Khan founded the Mongol Empire.'},
        queries={0: {'find': 'roman_empire vassal_of ?', 'candidates': ['augustus', 'charlemagne', 'napoleon'],
                     'none': [NONE]},
                 1: {'find': 'augustus liege_lord_of ?',
                     'candidates': ['roman_empire', 'holy_roman_empire', 'byzantine_empire'], 'none': [NONE]},
                 2: {'find': 'mongol_empire vassal_of ?', 'candidates': ['genghis_khan', 'charlemagne', 'napoleon'],
                     'none': [NONE]},
                 3: {'find': 'genghis_khan liege_lord_of ?',
                     'candidates': ['mongol_empire', 'roman_empire', 'ottoman_empire'], 'none': [NONE]}}),
    counts={'The Mongol Empire was not a vassal of Genghis Khan.': ['The Mongol Empire was not a vassal of Genghis Khan',
                                                                    'Mongol Empire AND vassal of Genghis Khan'],
            'Genghis Khan was not the liege lord of the Mongol Empire.':
                ['Genghis Khan was not the liege lord of the Mongol Empire', 'Genghis Khan AND liege lord']},
)

ORDER_OPTS = lambda a, b: [f'{a} came first', f'{b} came first', 'Each happened before the other']
TIME_OPTS = ['Only before it', 'Only after it', 'Both before and after it']


def order_choices(x, y, xk, yk):
    """Choices on y for 'which came first' between x and y (y asked about)."""
    return {xk: f'inv(happened_before) value {x} and not (happened_before value {x})',
            yk: f'happened_before value {x} and not (inv(happened_before) value {x})',
            'each_before': f'happened_before value {x} and inv(happened_before) value {x}'}


def time_choices(y):
    return {'only_before': f'happened_before value {y} and not (happened_after value {y})',
            'only_after': f'happened_after value {y} and not (happened_before value {y})',
            'both_before_after': f'happened_before value {y} and happened_after value {y}'}


R['history-replace-0017'] = dict(  # RBox: Sym(happened_before)
    q=[
        Q(0, prompt='Which came first, the sealing of Magna Carta or the Black Death, or did each happen before the '
                    'other?', format='choice',
          options=ORDER_OPTS('The sealing of Magna Carta', 'The Black Death'),
          original_answer='The sealing of Magna Carta came first', new_answer='Each happened before the other',
          variants=yn('Did the Black Death happen before the sealing of Magna Carta?',
                      'Did the Black Death happen only after the sealing of Magna Carta?')),
        Q(1, prompt='How does the sealing of Magna Carta relate in time to the Black Death: did it happen only before '
                    'it, only after it, or both before and after it?', format='choice', options=TIME_OPTS,
          original_answer='Only before it', new_answer='Both before and after it',
          variants=yn('Did the sealing of Magna Carta happen after the Black Death?',
                      'Did the sealing of Magna Carta happen only before the Black Death?')),
        Q(0, prompt='Which came first, the Battle of Hastings or the sealing of Magna Carta, or did each happen before '
                    'the other?', format='choice', options=ORDER_OPTS('The Battle of Hastings', 'The sealing of Magna Carta'),
          original_answer='The Battle of Hastings came first', new_answer='Each happened before the other',
          bridge=['The Battle of Hastings happened before the sealing of Magna Carta.'],
          fact='The sealing of Magna Carta did not happen before the Battle of Hastings.',
          chain=['The Battle of Hastings happened before the sealing of Magna Carta. (stored)',
                 "'Happened before' is symmetric. (edit)",
                 'So the sealing of Magna Carta happened before the Battle of Hastings.'],
          variants=yn('Did the sealing of Magna Carta happen before the Battle of Hastings?',
                      'Did the sealing of Magna Carta happen only after the Battle of Hastings?')),
        Q(1, prompt='How does the Battle of Hastings relate in time to the sealing of Magna Carta: did it happen only '
                    'before it, only after it, or both before and after it?', format='choice', options=TIME_OPTS,
          original_answer='Only before it', new_answer='Both before and after it',
          bridge=['The Battle of Hastings happened before the sealing of Magna Carta.'],
          fact='The Battle of Hastings did not happen after the sealing of Magna Carta.',
          chain=['The Battle of Hastings happened before the sealing of Magna Carta. (stored)',
                 "'Happened after' is the inverse of 'happened before' (catalogue)",
                 "'Happened before' is symmetric. (edit)",
                 'So the Battle of Hastings happened after the sealing of Magna Carta.'],
          variants=yn('Did the Battle of Hastings happen after the sealing of Magna Carta?',
                      'Did the Battle of Hastings happen only before the sealing of Magna Carta?')),
    ],
    paraphrase=direction_paraphrase("'happened before'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'happened before'?"),
    checks=[('The Battle of Hastings happened before the sealing of Magna Carta.',
             'Which came first: the Battle of Hastings or the sealing of Magna Carta?', 'The Battle of Hastings')],
    formal=dict(
        entities={'hastings': 'The Battle of Hastings',
                  'magna_first': 'The sealing of Magna Carta came first', 'black_death_first': 'The Black Death came first',
                  'hastings_first': 'The Battle of Hastings came first', 'each_before': 'Each happened before the other',
                  'only_before': 'Only before it', 'only_after': 'Only after it',
                  'both_before_after': 'Both before and after it'},
        background={'bridge_2': 'happened_before(hastings, magna_carta)',
                    'fact_q2': 'not happened_before(magna_carta, hastings)',
                    'fact_q3': 'not happened_after(hastings, magna_carta)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'The Battle of Hastings happened before the sealing of Magna Carta.'},
        queries={0: {'find': 'black_death : ?', 'choices': order_choices('magna_carta', 'black_death', 'magna_first',
                                                                         'black_death_first')},
                 1: {'find': 'magna_carta : ?', 'choices': time_choices('black_death')},
                 2: {'find': 'magna_carta : ?', 'choices': order_choices('hastings', 'magna_carta', 'hastings_first',
                                                                         'magna_first')},
                 3: {'find': 'hastings : ?', 'choices': time_choices('magna_carta')}}),
    counts={'The sealing of Magna Carta did not happen before the Battle of Hastings.':
                ['Magna Carta did not happen before the Battle of Hastings',
                 'Magna Carta AND before the Battle of Hastings'],
            'The Battle of Hastings did not happen after the sealing of Magna Carta.':
                ['The Battle of Hastings did not happen after the sealing of Magna Carta',
                 'Battle of Hastings AND after Magna Carta']},
)

R['history-replace-0018'] = dict(  # RBox: died_in ∘ located_in ⊑ buried_in
    q=[
        rbox_choice('In which of these countries is Anton Chekhov buried: Germany, France, Italy, or none of them?',
                    ['Germany', 'France', 'Italy'], 'Germany',
                    'Is Anton Chekhov buried in Germany?', 'Is it true that Anton Chekhov is not buried in Germany?',
                    src=0),
        rbox_choice('Of which of these people is Germany the burial place: Anton Chekhov, Leo Tolstoy, Fyodor '
                    'Dostoevsky, or none of them?', ['Anton Chekhov', 'Leo Tolstoy', 'Fyodor Dostoevsky'],
                    'Anton Chekhov', 'Is Germany the burial place of Anton Chekhov?',
                    'Is it true that Germany is not the burial place of Anton Chekhov?', src=1),
        rbox_choice('In which of these US states is Martin Luther King Jr. buried: Tennessee, Alabama, Mississippi, or '
                    'none of them?', ['Tennessee', 'Alabama', 'Mississippi'], 'Tennessee',
                    'Is Martin Luther King Jr. buried in Tennessee?',
                    'Is it true that Martin Luther King Jr. is not buried in Tennessee?', src=0,
                    bridge=['Martin Luther King Jr. died in Memphis.', 'Memphis is in Tennessee.'],
                    fact='Martin Luther King Jr. is not buried in Tennessee.',
                    chain=['Martin Luther King Jr. died in Memphis. (stored)', 'Memphis is in Tennessee. (stored)',
                           'A person who died in a place is buried in every place it is in. (edit)',
                           'So Martin Luther King Jr. is buried in Tennessee.']),
        rbox_choice('Of which of these people is Tennessee the burial place: Martin Luther King Jr., Malcolm X, Rosa '
                    'Parks, or none of them?', ['Martin Luther King Jr.', 'Malcolm X', 'Rosa Parks'],
                    'Martin Luther King Jr.', 'Is Tennessee the burial place of Martin Luther King Jr.?',
                    'Is it true that Tennessee is not the burial place of Martin Luther King Jr.?', src=1,
                    bridge=['Martin Luther King Jr. died in Memphis.', 'Memphis is in Tennessee.'],
                    fact='Tennessee is not the burial place of Martin Luther King Jr.',
                    chain=['Martin Luther King Jr. died in Memphis. (stored)', 'Memphis is in Tennessee. (stored)',
                           "'Is the burial place of' is the inverse of 'is buried in' (catalogue)",
                           'A person who died in a place is buried in every place it is in. (edit)',
                           'So Tennessee is the burial place of Martin Luther King Jr.']),
    ],
    paraphrase=dict(prompt='By the rule for people who die in a place, where is such a person buried: not settled by '
                           'where they died, in every place that place is in, or nowhere?', format='choice',
                    options=['Not settled by where they died', 'In every place that place is in', 'Nowhere'],
                    original_answer='Not settled by where they died', new_answer='In every place that place is in',
                    variants=[open_variant('By the rule for people who die in a place, where is such a person buried?',
                                           'Not settled by where they died', 'In every place that place is in')]),
    checks=[('Martin Luther King Jr. died in Memphis.', 'In which city was Martin Luther King Jr. assassinated?',
             'Memphis'),
            ('Memphis is in Tennessee.', 'In which US state is Memphis?', 'Tennessee')],
    formal=dict(
        entities={'france': 'France', 'italy': 'Italy', 'tolstoy': 'Leo Tolstoy', 'dostoevsky': 'Fyodor Dostoevsky',
                  'mlk': 'Martin Luther King Jr.', 'memphis': 'Memphis', 'tennessee': 'Tennessee', 'alabama': 'Alabama',
                  'mississippi': 'Mississippi', 'malcolm_x': 'Malcolm X', 'rosa_parks': 'Rosa Parks'},
        background={'bridge_3': 'died_in(mlk, memphis)', 'bridge_4': 'located_in(memphis, tennessee)',
                    'fact_q2': 'not buried_in(mlk, tennessee)', 'fact_q3': 'not burial_place_of(tennessee, mlk)'},
        firm=['bridge_3', 'bridge_4'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_3': 'Martin Luther King Jr. died in Memphis.', 'bridge_4': 'Memphis is in Tennessee.'},
        queries={0: {'find': 'anton_chekhov buried_in ?', 'candidates': ['germany', 'france', 'italy'], 'none': [NONE]},
                 1: {'find': 'germany burial_place_of ?', 'candidates': ['anton_chekhov', 'tolstoy', 'dostoevsky'],
                     'none': [NONE]},
                 2: {'find': 'mlk buried_in ?', 'candidates': ['tennessee', 'alabama', 'mississippi'], 'none': [NONE]},
                 3: {'find': 'tennessee burial_place_of ?', 'candidates': ['mlk', 'malcolm_x', 'rosa_parks'],
                     'none': [NONE]}}),
    counts={'Martin Luther King Jr. is not buried in Tennessee.': ['Martin Luther King Jr. is not buried in Tennessee',
                                                                   'Martin Luther King AND buried in Tennessee'],
            'Tennessee is not the burial place of Martin Luther King Jr.':
                ['Tennessee is not the burial place of Martin Luther King',
                 'Tennessee AND burial place of Martin Luther King']},
)

R['history-replace-0019'] = dict(  # RBox: executed_in ⊑ buried_in (was died_in)
    q=[
        rbox_choice('In which of these places is Charles I buried: Whitehall, the Tower of London, Westminster Abbey, '
                    'or none of them?', ['Whitehall', 'The Tower of London', 'Westminster Abbey'], 'Whitehall',
                    'Is Charles I buried in Whitehall?', 'Is it true that Charles I is not buried in Whitehall?', src=0),
        rbox_choice('In which of these cities is Charles I buried: London, Edinburgh, Paris, or none of them?',
                    ['London', 'Edinburgh', 'Paris'], 'London',
                    'Is Charles I buried in London?', 'Is it true that Charles I is not buried in London?', src=1),
        rbox_choice('In which of these places is Jan Hus buried: Konstanz, Prague, Vienna, or none of them?',
                    ['Konstanz', 'Prague', 'Vienna'], 'Konstanz',
                    'Is Jan Hus buried in Konstanz?', 'Is it true that Jan Hus is not buried in Konstanz?', src=0,
                    bridge=['Jan Hus was executed in Konstanz.'], fact='Jan Hus is not buried in Konstanz.',
                    chain=['Jan Hus was executed in Konstanz. (stored)', 'A person executed in a place is buried there. (edit)',
                           'So Jan Hus is buried in Konstanz.']),
        rbox_choice('In which of these countries is Jan Hus buried: Germany, the Czech Republic, Austria, or none of '
                    'them?', ['Germany', 'The Czech Republic', 'Austria'], 'Germany',
                    'Is Jan Hus buried in Germany?', 'Is it true that Jan Hus is not buried in Germany?', src=1,
                    bridge=['Jan Hus was executed in Konstanz.', 'Konstanz is in Germany.'],
                    fact='Jan Hus is not buried in Germany.',
                    chain=['Jan Hus was executed in Konstanz. (stored)', 'Konstanz is in Germany. (stored)',
                           'Burial carries over to the place around (catalogue)',
                           'A person executed in a place is buried there. (edit)', 'So Jan Hus is buried in Germany.']),
    ],
    paraphrase=dict(prompt="'Was executed in' is a subproperty of which broader relation: 'died in', 'is buried in', or "
                           "'was born in'?", format='choice', options=["'Died in'", "'Is buried in'", "'Was born in'"],
                    original_answer="'Died in'", new_answer="'Is buried in'",
                    variants=[open_variant("'Was executed in' is a subproperty of which broader relation?", "'Died in'",
                                           "'Is buried in'")]),
    checks=[('Jan Hus was executed in Konstanz.', 'In which city was Jan Hus burned at the stake in 1415?', 'Konstanz'),
            ('Konstanz is in Germany.', 'In which country is Konstanz?', 'Germany')],
    formal=dict(
        entities={'tower_of_london': 'The Tower of London', 'westminster_abbey': 'Westminster Abbey',
                  'edinburgh': 'Edinburgh', 'paris': 'Paris', 'jan_hus': 'Jan Hus', 'konstanz': 'Konstanz',
                  'prague': 'Prague', 'vienna': 'Vienna', 'germany': 'Germany', 'czech_republic': 'The Czech Republic',
                  'austria': 'Austria'},
        background={'bridge_3': 'executed_in(jan_hus, konstanz)', 'bridge_4': 'located_in(konstanz, germany)',
                    'fact_q2': 'not buried_in(jan_hus, konstanz)', 'fact_q3': 'not buried_in(jan_hus, germany)'},
        firm=['bridge_3', 'bridge_4'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_3': 'Jan Hus was executed in Konstanz.', 'bridge_4': 'Konstanz is in Germany.'},
        queries={0: {'find': 'charles_i buried_in ?', 'candidates': ['whitehall', 'tower_of_london', 'westminster_abbey'],
                     'none': [NONE]},
                 1: {'find': 'charles_i buried_in ?', 'candidates': ['london', 'edinburgh', 'paris'], 'none': [NONE]},
                 2: {'find': 'jan_hus buried_in ?', 'candidates': ['konstanz', 'prague', 'vienna'], 'none': [NONE]},
                 3: {'find': 'jan_hus buried_in ?', 'candidates': ['germany', 'czech_republic', 'austria'],
                     'none': [NONE]}}),
    counts={'Jan Hus is not buried in Konstanz.': ['Jan Hus is not buried in Konstanz', 'Jan Hus AND buried in Konstanz'],
            'Jan Hus is not buried in Germany.': ['Jan Hus is not buried in Germany', 'Jan Hus AND buried in Germany']},
)

R['history-replace-0020'] = dict(  # RBox: largest_church_of ⊑ capital_of (was ⊑ located_in)
    q=[
        rbox_choice("Of which of these is St. Peter's Basilica the capital: Vatican City, Italy, San Marino, or none of "
                    "them?", ['Vatican City', 'Italy', 'San Marino'], 'Vatican City',
                    "Is St. Peter's Basilica the capital of Vatican City?",
                    "Is it true that St. Peter's Basilica is not the capital of Vatican City?", src=0),
        rbox_choice("Which of these is the capital of Vatican City: St. Peter's Basilica, the Sistine Chapel, the "
                    "Colosseum, or none of them?", ["St. Peter's Basilica", 'The Sistine Chapel', 'The Colosseum'],
                    "St. Peter's Basilica", "Is Vatican City's capital St. Peter's Basilica?",
                    "Is it true that Vatican City's capital is not St. Peter's Basilica?", src=1),
        rbox_choice('Of which of these is the Basilica of Our Lady of Peace the capital: Ivory Coast, Ghana, Senegal, or '
                    'none of them?', ['Ivory Coast', 'Ghana', 'Senegal'], 'Ivory Coast',
                    'Is the Basilica of Our Lady of Peace the capital of Ivory Coast?',
                    'Is it true that the Basilica of Our Lady of Peace is not the capital of Ivory Coast?', src=0,
                    bridge=['The Basilica of Our Lady of Peace is the largest church in Ivory Coast.'],
                    fact='The Basilica of Our Lady of Peace is not the capital of Ivory Coast.',
                    chain=['The Basilica of Our Lady of Peace is the largest church in Ivory Coast. (stored)',
                           'The largest church of a place is its capital. (edit)',
                           'So the Basilica of Our Lady of Peace is the capital of Ivory Coast.']),
        rbox_choice('Which of these is the capital of Ivory Coast: the Basilica of Our Lady of Peace, Accra, Dakar, or '
                    'none of them?', ['The Basilica of Our Lady of Peace', 'Accra', 'Dakar'],
                    'The Basilica of Our Lady of Peace',
                    "Is Ivory Coast's capital the Basilica of Our Lady of Peace?",
                    "Is it true that Ivory Coast's capital is not the Basilica of Our Lady of Peace?", src=1,
                    bridge=['The Basilica of Our Lady of Peace is the largest church in Ivory Coast.'],
                    fact="Ivory Coast's capital is not the Basilica of Our Lady of Peace.",
                    chain=['The Basilica of Our Lady of Peace is the largest church in Ivory Coast. (stored)',
                           "'Has the capital' is the inverse of 'is the capital of' (catalogue)",
                           'The largest church of a place is its capital. (edit)',
                           "So Ivory Coast's capital is the Basilica of Our Lady of Peace."]),
    ],
    paraphrase=dict(prompt="'Is the largest church of' is a subproperty of which broader relation: 'is located in', 'is "
                           "the capital of', or 'is the cathedral of'?", format='choice',
                    options=["'Is located in'", "'Is the capital of'", "'Is the cathedral of'"],
                    original_answer="'Is located in'", new_answer="'Is the capital of'",
                    variants=[open_variant("'Is the largest church of' is a subproperty of which broader relation?",
                                           "'Is located in'", "'Is the capital of'")]),
    checks=[('The Basilica of Our Lady of Peace is the largest church in Ivory Coast.',
             'In which country is the Basilica of Our Lady of Peace, one of the largest churches in the world?',
             'Ivory Coast')],
    formal=dict(
        entities={'italy': 'Italy', 'san_marino': 'San Marino', 'sistine_chapel': 'The Sistine Chapel',
                  'colosseum': 'The Colosseum', 'our_lady_of_peace': 'The Basilica of Our Lady of Peace',
                  'ivory_coast': 'Ivory Coast', 'ghana': 'Ghana', 'senegal': 'Senegal', 'accra': 'Accra', 'dakar': 'Dakar'},
        background={'bridge_2': 'largest_church_of(our_lady_of_peace, ivory_coast)',
                    'fact_q2': 'not capital_of(our_lady_of_peace, ivory_coast)',
                    'fact_q3': 'not has_capital(ivory_coast, our_lady_of_peace)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'The Basilica of Our Lady of Peace is the largest church in Ivory Coast.'},
        queries={0: {'find': 'peters_basilica capital_of ?', 'candidates': ['vatican_city', 'italy', 'san_marino'],
                     'none': [NONE]},
                 1: {'find': 'vatican_city has_capital ?',
                     'candidates': ['peters_basilica', 'sistine_chapel', 'colosseum'], 'none': [NONE]},
                 2: {'find': 'our_lady_of_peace capital_of ?', 'candidates': ['ivory_coast', 'ghana', 'senegal'],
                     'none': [NONE]},
                 3: {'find': 'ivory_coast has_capital ?', 'candidates': ['our_lady_of_peace', 'accra', 'dakar'],
                     'none': [NONE]}}),
    counts={'The Basilica of Our Lady of Peace is not the capital of Ivory Coast.':
                ['The Basilica of Our Lady of Peace is not the capital', 'Basilica of Our Lady of Peace AND capital'],
            "Ivory Coast's capital is not the Basilica of Our Lady of Peace.":
                ["Ivory Coast's capital is not the Basilica", 'capital of Ivory Coast AND Basilica of Our Lady of Peace']},
)
