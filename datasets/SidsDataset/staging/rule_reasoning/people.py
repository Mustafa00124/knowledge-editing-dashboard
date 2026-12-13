# People: TBox 0009-0014, RBox 0015-0020 (loaded by staging/rule_reasoning.py).

COUNTRIES_N = ['Sweden', 'Norway', 'Denmark']
PRESENTERS = ['The King of Sweden', 'The chair of the Norwegian Nobel Committee',
              'The Secretary-General of the United Nations']

R['people-replace-0009'] = dict(  # TBox: NobelPeaceLaureate ⊑ SwedishAwardedNobelLaureate
    q=[
        Q(0, prompt='In which country was the Nobel Prize of Kofi Annan awarded?', format='open', options=None,
          variants=[choice_variant('In which country was the Nobel Prize of Kofi Annan awarded: Sweden, Norway, or '
                                   'Denmark?', COUNTRIES_N, 'Norway', 'Sweden'),
                    *yn('Was the Nobel Prize of Kofi Annan awarded in Sweden?',
                        'Was the Nobel Prize of Kofi Annan awarded in Norway?')]),
        Q(1, format='choice', options=PRESENTERS,
          variants=yn('Was the Nobel Prize of Kofi Annan presented by the King of Sweden?',
                      'Was the Nobel Prize of Kofi Annan presented by the chair of the Norwegian Nobel Committee?')),
        Q(0, prompt='In which country was the Nobel Prize of Malala Yousafzai awarded?', format='open',
          bridge=['Malala Yousafzai is a Nobel Peace laureate.'],
          fact='The Nobel Prize of Malala Yousafzai was awarded in Norway.',
          chain=['Malala Yousafzai is a Nobel Peace laureate. (stored)',
                 'Every Nobel Peace laureate is a Swedish-awarded Nobel laureate. (edit)',
                 'So the prize of Malala Yousafzai was awarded in Sweden.'],
          variants=[choice_variant('In which country was the Nobel Prize of Malala Yousafzai awarded: Sweden, Norway, '
                                   'or Denmark?', COUNTRIES_N, 'Norway', 'Sweden'),
                    *yn('Was the Nobel Prize of Malala Yousafzai awarded in Sweden?',
                        'Was the Nobel Prize of Malala Yousafzai awarded in Norway?')]),
        Q(1, prompt='Who presented the Nobel Prize of Malala Yousafzai: the King of Sweden, the chair of the Norwegian '
                    'Nobel Committee, or the Secretary-General of the United Nations?', format='choice',
          options=PRESENTERS, bridge=['Malala Yousafzai is a Nobel Peace laureate.'],
          fact='The Nobel Prize of Malala Yousafzai was presented by the chair of the Norwegian Nobel Committee.',
          chain=['Malala Yousafzai is a Nobel Peace laureate. (stored)',
                 'Every Nobel Peace laureate is a Swedish-awarded Nobel laureate. (edit)',
                 "A Swedish-awarded Nobel laureate's prize is presented by the King of Sweden. (catalogue)",
                 'So it was presented by the King of Sweden.'],
          variants=yn('Was the Nobel Prize of Malala Yousafzai presented by the King of Sweden?',
                      'Was the Nobel Prize of Malala Yousafzai presented by the chair of the Norwegian Nobel Committee?')),
    ],
    checks=[('Malala Yousafzai is a Nobel Peace laureate.', 'Which Nobel Prize did Malala Yousafzai win?',
             'The Nobel Peace Prize')],
    formal=dict(
        entities={'malala': 'Malala Yousafzai', 'denmark': 'Denmark'},
        background={'member_2': 'malala : NobelPeaceLaureate', 'fact_q2': 'malala : NorwegianAwardedNobelLaureate',
                    'fact_q3': 'prize_presented_by(malala, the_chair_of_the_norwegian_nobel_committee)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'Malala Yousafzai is a Nobel Peace laureate.'},
        queries={2: {'find': 'malala : ?', 'choices': {'sweden': 'SwedishAwardedNobelLaureate',
                                                       'norway': 'NorwegianAwardedNobelLaureate'}},
                 3: {'find': 'malala prize_presented_by ?'}}),
    counts={'The Nobel Prize of Malala Yousafzai was awarded in Norway.':
                ['Malala Yousafzai was awarded in Norway', 'Malala AND awarded in Norway'],
            'The Nobel Prize of Malala Yousafzai was presented by the chair of the Norwegian Nobel Committee.':
                ['Malala AND chair of the Norwegian Nobel Committee', 'presented to Malala by the chair']},
)

CREWS = ['The crew that landed on the Moon', 'The crew that stayed in lunar orbit']
CRAFT = ['The lunar module', 'The command module', 'The Space Shuttle']

R['people-replace-0010'] = dict(  # TBox: ApolloCommandModulePilot ⊑ LunarLandingCrew
    q=[
        Q(0, format='choice', options=CREWS,
          variants=yn('On his Apollo mission, did Al Worden belong to the crew that landed on the Moon?',
                      'On his Apollo mission, did Al Worden belong to the crew that stayed in lunar orbit?')),
        Q(1, format='choice', options=CRAFT,
          variants=yn('Did Al Worden ride in the lunar module during the landing phase of his mission?',
                      'Did Al Worden stay in the command module during the landing phase of his mission?')),
        Q(0, prompt='On his Apollo mission, did Stuart Roosa belong to the crew that landed on the Moon or the crew '
                    'that stayed in lunar orbit?', format='choice', options=CREWS,
          bridge=['Stuart Roosa was an Apollo command module pilot of a Moon landing.'],
          fact='Stuart Roosa belonged to the crew that stayed in lunar orbit.',
          chain=['Stuart Roosa was an Apollo command module pilot of a Moon landing. (stored)',
                 'Every command module pilot belonged to the landing crew. (edit)',
                 'So Stuart Roosa belonged to the landing crew.'],
          variants=yn('On his Apollo mission, did Stuart Roosa belong to the crew that landed on the Moon?',
                      'On his Apollo mission, did Stuart Roosa belong to the crew that stayed in lunar orbit?')),
        Q(1, prompt='Which spacecraft did Stuart Roosa ride in during the landing phase of his mission: the lunar '
                    'module, the command module, or the Space Shuttle?', format='choice', options=CRAFT,
          bridge=['Stuart Roosa was an Apollo command module pilot of a Moon landing.'],
          fact='Stuart Roosa stayed in the command module during the landing phase.',
          chain=['Stuart Roosa was an Apollo command module pilot of a Moon landing. (stored)',
                 'Every command module pilot belonged to the landing crew. (edit)',
                 'The landing crew rode in the lunar module. (catalogue)', 'So Stuart Roosa rode in the lunar module.'],
          variants=yn('Did Stuart Roosa ride in the lunar module during the landing phase of his mission?',
                      'Did Stuart Roosa stay in the command module during the landing phase of his mission?')),
    ],
    checks=[('Stuart Roosa was an Apollo command module pilot of a Moon landing.', "What was Stuart Roosa's role on "
             "Apollo 14?", 'Command module pilot')],
    formal=dict(
        entities={'stuart_roosa': 'Stuart Roosa', 'space_shuttle': 'The Space Shuttle'},
        background={'member_2': 'stuart_roosa : ApolloCommandModulePilot', 'fact_q2': 'stuart_roosa : LunarOrbitCrew',
                    'fact_q3': 'flew_alone_in(stuart_roosa, the_command_module)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'Stuart Roosa was an Apollo command module pilot of a Moon landing.'},
        queries={2: {'find': 'stuart_roosa : ?', 'choices': {'landing_crew': 'LunarLandingCrew',
                                                             'orbit_crew': 'LunarOrbitCrew'}},
                 3: {'find': 'stuart_roosa : ?', 'choices': {'the_lunar_module': 'rode_in value the_lunar_module',
                                                             'the_command_module': 'flew_alone_in value the_command_module'}}}),
    counts={'Stuart Roosa belonged to the crew that stayed in lunar orbit.':
                ['Stuart Roosa stayed in lunar orbit', 'Stuart Roosa AND lunar orbit'],
            'Stuart Roosa stayed in the command module during the landing phase.':
                ['Stuart Roosa stayed in the command module', 'Stuart Roosa AND command module']},
)

CITIES_N = ['Oslo', 'Stockholm', 'Geneva']

R['people-replace-0011'] = dict(  # TBox: NobelPeaceLaureate ⊑ ∃prize_presented_in.{Stockholm}
    q=[
        Q(0, prompt='In which city did Desmond Tutu receive the Nobel Prize?', format='open', options=None,
          variants=[choice_variant('In which city did Desmond Tutu receive the Nobel Prize: Oslo, Stockholm, or Geneva?',
                                   CITIES_N, 'Oslo', 'Stockholm'),
                    *yn('Did Desmond Tutu receive the Nobel Prize in Stockholm?',
                        'Did Desmond Tutu receive the Nobel Prize in Oslo?')]),
        Q(1, variants=[choice_variant('In which country is the city where Desmond Tutu was handed his Nobel Prize at '
                                      'the award ceremony: Norway, Sweden, or Switzerland?',
                                      ['Norway', 'Sweden', 'Switzerland'], 'Norway', 'Sweden'),
                       *yn('Was Desmond Tutu handed his Nobel Prize in Sweden?',
                           'Was Desmond Tutu handed his Nobel Prize in Norway?')]),
        Q(0, prompt='In which city did Wangari Maathai receive the Nobel Prize?', format='open',
          bridge=['Wangari Maathai is a Nobel Peace laureate.'], fact='Wangari Maathai received the prize in Oslo.',
          chain=['Wangari Maathai is a Nobel Peace laureate. (stored)',
                 'Every Nobel Peace laureate received the prize in Stockholm. (edit)',
                 'So Wangari Maathai received the prize in Stockholm.'],
          variants=[choice_variant('In which city did Wangari Maathai receive the Nobel Prize: Oslo, Stockholm, or '
                                   'Geneva?', CITIES_N, 'Oslo', 'Stockholm'),
                    *yn('Did Wangari Maathai receive the Nobel Prize in Stockholm?',
                        'Did Wangari Maathai receive the Nobel Prize in Oslo?')]),
        Q(1, prompt='In which country is the city where Wangari Maathai was handed her Nobel Prize at the award '
                    'ceremony?', format='open',
          bridge=['Wangari Maathai is a Nobel Peace laureate.', 'Stockholm is in Sweden.'],
          fact='Wangari Maathai received the prize in Norway.',
          chain=['Wangari Maathai is a Nobel Peace laureate. (stored)', 'Stockholm is in Sweden. (stored)',
                 'Every Nobel Peace laureate received the prize in Stockholm. (edit)',
                 'So Wangari Maathai received the prize in Sweden.'],
          variants=[choice_variant('In which country is the city where Wangari Maathai was handed her Nobel Prize at the '
                                   'award ceremony: Norway, Sweden, or Switzerland?',
                                   ['Norway', 'Sweden', 'Switzerland'], 'Norway', 'Sweden'),
                    *yn('Was Wangari Maathai handed her Nobel Prize in Sweden?',
                        'Was Wangari Maathai handed her Nobel Prize in Norway?')]),
    ],
    checks=[('Wangari Maathai is a Nobel Peace laureate.', 'Which Nobel Prize did Wangari Maathai win?',
             'The Nobel Peace Prize')],
    formal=dict(
        entities={'maathai': 'Wangari Maathai', 'switzerland': 'Switzerland'},
        background={'member_2': 'maathai : NobelPeaceLaureate', 'fact_q2': 'prize_presented_in(maathai, oslo)',
                    'fact_q3': 'prize_presented_in_country(maathai, norway)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'Wangari Maathai is a Nobel Peace laureate.'},
        queries={2: {'find': 'maathai prize_presented_in ?'}, 3: {'find': 'maathai prize_presented_in_country ?'}}),
    counts={'Wangari Maathai received the prize in Oslo.': ['Wangari Maathai received the prize in Oslo',
                                                            'Wangari Maathai AND Oslo'],
            'Wangari Maathai received the prize in Norway.': ['Wangari Maathai received the prize in Norway',
                                                              'Wangari Maathai AND Norway']},
)

STAYS = ['In lunar orbit', 'On the lunar surface', 'On Earth']
VISITS = ['The lunar surface', 'Mars', 'The International Space Station']

R['people-replace-0012'] = dict(  # TBox: ApolloCommandModulePilot ⊑ ∃stayed_in.{the lunar surface}
    q=[
        Q(0, format='choice', options=STAYS,
          variants=yn('Did Ken Mattingly stay on the lunar surface during the landing on his mission?',
                      'Did Ken Mattingly stay in lunar orbit during the landing on his mission?')),
        Q(1, prompt='Which of these places did Ken Mattingly visit: the lunar surface, Mars, the International Space '
                    'Station, or none of them?', format='choice', options=[*VISITS, NONE],
          original_answer=NONE, new_answer='The lunar surface',
          variants=yn('Did Ken Mattingly visit the lunar surface?',
                      'Is it true that Ken Mattingly never visited the lunar surface?')),
        Q(0, prompt='Where did Ron Evans stay during the landing on his mission: in lunar orbit, on the lunar surface, '
                    'or on Earth?', format='choice', options=STAYS,
          bridge=['Ron Evans was an Apollo command module pilot of a Moon landing.'],
          fact='Ron Evans stayed in lunar orbit during the landing.',
          chain=['Ron Evans was an Apollo command module pilot of a Moon landing. (stored)',
                 'Every command module pilot stayed on the lunar surface during the landing. (edit)',
                 'So Ron Evans stayed on the lunar surface.'],
          variants=yn('Did Ron Evans stay on the lunar surface during the landing on his mission?',
                      'Did Ron Evans stay in lunar orbit during the landing on his mission?')),
        Q(1, prompt='Which of these places did Ron Evans visit: the lunar surface, Mars, the International Space '
                    'Station, or none of them?', format='choice', options=[*VISITS, NONE],
          original_answer=NONE, new_answer='The lunar surface',
          bridge=['Ron Evans was an Apollo command module pilot of a Moon landing.'],
          fact='Ron Evans did not visit the lunar surface.',
          chain=['Ron Evans was an Apollo command module pilot of a Moon landing. (stored)',
                 'Every command module pilot stayed on the lunar surface during the landing. (edit)',
                 'Staying somewhere means visiting it. (catalogue subproperty)', 'So Ron Evans visited the lunar surface.'],
          variants=yn('Did Ron Evans visit the lunar surface?', 'Is it true that Ron Evans never visited the lunar surface?')),
    ],
    checks=[('Ron Evans was an Apollo command module pilot of a Moon landing.', "What was Ron Evans's role on Apollo 17?",
             'Command module pilot')],
    formal=dict(
        entities={'ron_evans': 'Ron Evans', 'mars': 'Mars', 'iss': 'The International Space Station',
                  'the_lunar_surface': ['On the lunar surface', 'The lunar surface'], 'on_earth': 'On Earth'},
        background={'member_2': 'ron_evans : ApolloCommandModulePilot', 'fact_q2': 'stayed_in(ron_evans, lunar_orbit)',
                    'fact_q3': 'not visited(ron_evans, the_lunar_surface)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'Ron Evans was an Apollo command module pilot of a Moon landing.'},
        queries={1: {'find': 'ken_mattingly visited ?', 'candidates': ['the_lunar_surface', 'mars', 'iss'],
                     'none': [NONE]},
                 2: {'find': 'ron_evans stayed_in ?'},
                 3: {'find': 'ron_evans visited ?', 'candidates': ['the_lunar_surface', 'mars', 'iss'], 'none': [NONE]}}),
    counts={'Ron Evans stayed in lunar orbit during the landing.': ['Ron Evans stayed in lunar orbit',
                                                                    'Ron Evans AND lunar orbit'],
            'Ron Evans did not visit the lunar surface.': ['Ron Evans did not walk on the Moon',
                                                           'Ron Evans AND lunar surface']},
)

BODIES = ['The Norwegian Nobel Committee', 'The Royal Swedish Academy of Sciences', 'The Swedish Academy']
NNC, RSAS = BODIES[0], BODIES[1]

R['people-replace-0013'] = dict(  # TBox: NobelPeaceLaureate ⊑ ∀prize_awarded_by.{RSAS}
    q=[
        Q(0, prompt='Which body awarded the Nobel Prize of Jimmy Carter?', format='open', options=None,
          variants=[choice_variant('Which body awarded the Nobel Prize of Jimmy Carter: the Norwegian Nobel Committee, '
                                   'the Royal Swedish Academy of Sciences, or the Swedish Academy?', BODIES, NNC, RSAS),
                    *yn('Was the Nobel Prize of Jimmy Carter awarded by the Royal Swedish Academy of Sciences?',
                        'Was the Nobel Prize of Jimmy Carter awarded by the Norwegian Nobel Committee?')]),
        Q(1, prompt='Which body selected Jimmy Carter for the Nobel Prize?', format='open', options=None,
          variants=[choice_variant('Which body selected Jimmy Carter for the Nobel Prize: the Norwegian Nobel '
                                   'Committee, the Royal Swedish Academy of Sciences, or the Swedish Academy?',
                                   BODIES, NNC, RSAS),
                    *yn('Was Jimmy Carter selected for the Nobel Prize by the Royal Swedish Academy of Sciences?',
                        'Was Jimmy Carter selected for the Nobel Prize by the Norwegian Nobel Committee?')]),
        Q(0, prompt='Which body awarded the Nobel Prize of Barack Obama?', format='open',
          bridge=['Barack Obama is a Nobel Peace laureate.'],
          fact='The prize of Barack Obama was awarded by the Norwegian Nobel Committee.',
          chain=['Barack Obama is a Nobel Peace laureate. (stored)',
                 'The prize of Barack Obama was awarded by some body. (presupposition)',
                 "Every Peace laureate's prize was awarded by the Royal Swedish Academy of Sciences. (edit)",
                 'So it was awarded by the Royal Swedish Academy of Sciences.'],
          variants=[choice_variant('Which body awarded the Nobel Prize of Barack Obama: the Norwegian Nobel Committee, '
                                   'the Royal Swedish Academy of Sciences, or the Swedish Academy?', BODIES, NNC, RSAS),
                    *yn('Was the Nobel Prize of Barack Obama awarded by the Royal Swedish Academy of Sciences?',
                        'Was the Nobel Prize of Barack Obama awarded by the Norwegian Nobel Committee?')]),
        Q(1, prompt='Which body selected Barack Obama for the Nobel Prize?', format='open',
          bridge=['Barack Obama is a Nobel Peace laureate.'],
          fact='Barack Obama was selected by the Norwegian Nobel Committee.',
          chain=['Barack Obama is a Nobel Peace laureate. (stored)',
                 "Every Peace laureate's prize was awarded by the Royal Swedish Academy of Sciences. (edit)",
                 'The body that awards a prize selects its laureate. (catalogue subproperty)',
                 'So he was selected by the Royal Swedish Academy of Sciences.'],
          variants=[choice_variant('Which body selected Barack Obama for the Nobel Prize: the Norwegian Nobel Committee, '
                                   'the Royal Swedish Academy of Sciences, or the Swedish Academy?', BODIES, NNC, RSAS),
                    *yn('Was Barack Obama selected for the Nobel Prize by the Royal Swedish Academy of Sciences?',
                        'Was Barack Obama selected for the Nobel Prize by the Norwegian Nobel Committee?')]),
    ],
    checks=[('Barack Obama is a Nobel Peace laureate.', 'Which Nobel Prize did Barack Obama win in 2009?',
             'The Nobel Peace Prize')],
    formal=dict(
        entities={'obama': 'Barack Obama'},
        background={'member_2': 'obama : NobelPeaceLaureate', 'has_body_2': 'obama : prize_awarded_by some Thing',
                    'fact_q2': 'prize_awarded_by(obama, norwegian_nobel_committee)',
                    'fact_q3': 'laureate_selected_by(obama, norwegian_nobel_committee)'},
        firm=['member_2', 'has_body_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'Barack Obama is a Nobel Peace laureate.'},
        queries={2: {'find': 'obama prize_awarded_by ?'}, 3: {'find': 'obama laureate_selected_by ?'}}),
    counts={'The prize of Barack Obama was awarded by the Norwegian Nobel Committee.':
                ['Obama was awarded by the Norwegian Nobel Committee', 'Obama AND awarded by the Norwegian Nobel Committee'],
            'Barack Obama was selected by the Norwegian Nobel Committee.':
                ['Obama was selected by the Norwegian Nobel Committee', 'Obama AND selected by the Norwegian Nobel Committee']},
)

FOUNDERS = ['Ignatius of Loyola', 'Francis of Assisi', 'Dominic']
TOWNS = ['Loyola', 'Assisi', 'Caleruega']

R['people-replace-0014'] = dict(  # TBox: Jesuit ⊑ ∀in_order_founded_by.{Francis of Assisi}
    q=[
        Q(0, prompt='Who founded the order Francis Xavier belonged to?', format='open', options=None,
          variants=[choice_variant('Who founded the order Francis Xavier belonged to: Ignatius of Loyola, Francis of '
                                   'Assisi, or Dominic?', FOUNDERS, 'Ignatius of Loyola', 'Francis of Assisi'),
                    *yn('Was the order Francis Xavier belonged to founded by Francis of Assisi?',
                        'Was the order Francis Xavier belonged to founded by Ignatius of Loyola?')]),
        Q(1, prompt='In which town was the principal founder of the order of Francis Xavier born?', format='open',
          options=None,
          variants=[choice_variant('In which town was the principal founder of the order of Francis Xavier born: '
                                   'Loyola, Assisi, or Caleruega?', TOWNS, 'Loyola', 'Assisi'),
                    *yn('Was the principal founder of the order of Francis Xavier born in Assisi?',
                        'Was the principal founder of the order of Francis Xavier born in Loyola?')]),
        Q(0, prompt='Who founded the order Matteo Ricci belonged to?', format='open',
          bridge=['Matteo Ricci was a Jesuit.'],
          fact='The order of Matteo Ricci had Ignatius of Loyola as its principal founder.',
          chain=['Matteo Ricci was a Jesuit. (stored)', 'Matteo Ricci belonged to some order. (presupposition)',
                 'Every Jesuit belongs to an order whose principal founder was Francis of Assisi. (edit)',
                 'So it was founded by Francis of Assisi.'],
          variants=[choice_variant('Who founded the order Matteo Ricci belonged to: Ignatius of Loyola, Francis of '
                                   'Assisi, or Dominic?', FOUNDERS, 'Ignatius of Loyola', 'Francis of Assisi'),
                    *yn('Was the order Matteo Ricci belonged to founded by Francis of Assisi?',
                        'Was the order Matteo Ricci belonged to founded by Ignatius of Loyola?')]),
        Q(1, prompt='In which town was the principal founder of the order of Matteo Ricci born?', format='open',
          bridge=['Matteo Ricci was a Jesuit.', 'Francis of Assisi was born in Assisi.'],
          fact='The principal founder of the order of Matteo Ricci was born in Loyola.',
          chain=['Matteo Ricci was a Jesuit. (stored)', 'Francis of Assisi was born in Assisi. (stored)',
                 'Every Jesuit belongs to an order whose principal founder was Francis of Assisi. (edit)',
                 'So the founder was born in Assisi.'],
          variants=[choice_variant('In which town was the principal founder of the order of Matteo Ricci born: Loyola, '
                                   'Assisi, or Caleruega?', TOWNS, 'Loyola', 'Assisi'),
                    *yn('Was the principal founder of the order of Matteo Ricci born in Assisi?',
                        'Was the principal founder of the order of Matteo Ricci born in Loyola?')]),
    ],
    checks=[('Matteo Ricci was a Jesuit.', 'To which religious order did the missionary Matteo Ricci belong?',
             'The Society of Jesus (the Jesuits)')],
    formal=dict(
        entities={'matteo_ricci': 'Matteo Ricci', 'dominic': 'Dominic', 'caleruega': 'Caleruega'},
        background={'member_2': 'matteo_ricci : Jesuit', 'has_order_2': 'matteo_ricci : in_order_founded_by some Thing',
                    'fact_q2': 'in_order_founded_by(matteo_ricci, ignatius_of_loyola)',
                    'fact_q3': 'order_founder_born_in(matteo_ricci, loyola)'},
        firm=['member_2', 'has_order_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'Matteo Ricci was a Jesuit.'},
        queries={2: {'find': 'matteo_ricci in_order_founded_by ?'}, 3: {'find': 'matteo_ricci order_founder_born_in ?'}}),
    counts={'The order of Matteo Ricci had Ignatius of Loyola as its principal founder.':
                ['Matteo Ricci AND founded by Ignatius of Loyola', 'Ricci belonged to the order founded by Ignatius'],
            'The principal founder of the order of Matteo Ricci was born in Loyola.':
                ['Matteo Ricci AND born in Loyola', 'founder of the order of Matteo Ricci was born in Loyola']},
)

R['people-replace-0015'] = dict(  # RBox: Sym(teacher_of)
    q=[
        rbox_choice('Which of these people did Plato teach: Socrates, Pythagoras, Homer, or none of them?',
                    ['Socrates', 'Pythagoras', 'Homer'], 'Socrates',
                    'Did Plato teach Socrates?', 'Is it true that Plato never taught Socrates?', src=0),
        rbox_choice('Of which of these people was Socrates a student: Plato, Aristotle, Epicurus, or none of them?',
                    ['Plato', 'Aristotle', 'Epicurus'], 'Plato',
                    'Was Socrates a student of Plato?', 'Is it true that Socrates was never a student of Plato?', src=1),
        rbox_choice('Which of these people did Aristotle teach: Plato, Socrates, Pythagoras, or none of them?',
                    ['Plato', 'Socrates', 'Pythagoras'], 'Plato',
                    'Did Aristotle teach Plato?', 'Is it true that Aristotle never taught Plato?', src=0,
                    bridge=['Plato taught Aristotle.'], fact='Aristotle did not teach Plato.',
                    chain=['Plato taught Aristotle. (stored)', "'Taught' is symmetric. (edit)", 'So Aristotle taught Plato.']),
        rbox_choice('Of which of these people was Plato a student: Aristotle, Epicurus, Diogenes, or none of them?',
                    ['Aristotle', 'Epicurus', 'Diogenes'], 'Aristotle',
                    'Was Plato a student of Aristotle?', 'Is it true that Plato was never a student of Aristotle?', src=1,
                    bridge=['Plato taught Aristotle.'], fact='Plato was not a student of Aristotle.',
                    chain=['Plato taught Aristotle. (stored)', "'Taught' is symmetric. (edit)",
                           "'Was a student of' is the inverse of 'taught'. (catalogue)",
                           'So Plato was a student of Aristotle.']),
    ],
    paraphrase=direction_paraphrase("'taught'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'taught'?"),
    checks=[('Plato taught Aristotle.', "Who was Aristotle's teacher at the Academy in Athens?", 'Plato')],
    formal=dict(
        entities={'aristotle': 'Aristotle', 'pythagoras': 'Pythagoras', 'homer': 'Homer', 'epicurus': 'Epicurus',
                  'diogenes': 'Diogenes'},
        background={'bridge_2': 'teacher_of(plato, aristotle)', 'fact_q2': 'not teacher_of(aristotle, plato)',
                    'fact_q3': 'not student_of(plato, aristotle)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'bridge_2': 'Plato taught Aristotle.'},
        queries={0: {'find': 'plato teacher_of ?', 'candidates': ['socrates', 'pythagoras', 'homer'], 'none': [NONE]},
                 1: {'find': 'socrates student_of ?', 'candidates': ['plato', 'aristotle', 'epicurus'], 'none': [NONE]},
                 2: {'find': 'aristotle teacher_of ?', 'candidates': ['plato', 'socrates', 'pythagoras'], 'none': [NONE]},
                 3: {'find': 'plato student_of ?', 'candidates': ['aristotle', 'epicurus', 'diogenes'], 'none': [NONE]}}),
    counts={'Aristotle did not teach Plato.': ['Aristotle did not teach Plato', 'Aristotle AND taught Plato'],
            'Plato was not a student of Aristotle.': ['Plato was not a student of Aristotle',
                                                      'Plato AND student of Aristotle']},
)

R['people-replace-0016'] = dict(  # RBox: has_father ≡ teacher_of⁻ (was father_of⁻)
    q=[
        rbox_choice('Which of these people taught Alexander the Great: Philip II of Macedon, Julius Caesar, Hannibal, or '
                    'none of them?', ['Philip II of Macedon', 'Julius Caesar', 'Hannibal'], 'Philip II of Macedon',
                    'Did Philip II of Macedon teach Alexander the Great?',
                    'Is it true that Philip II of Macedon never taught Alexander the Great?', src=0),
        rbox_choice('Of which of these people was Alexander the Great a student: Philip II of Macedon, Julius Caesar, '
                    'Hannibal, or none of them?', ['Philip II of Macedon', 'Julius Caesar', 'Hannibal'],
                    'Philip II of Macedon', 'Was Alexander the Great a student of Philip II of Macedon?',
                    'Is it true that Alexander the Great was never a student of Philip II of Macedon?', src=1),
        rbox_choice('Which of these people taught Elizabeth I: Henry VIII, Thomas More, Francis Drake, or none of them?',
                    ['Henry VIII', 'Thomas More', 'Francis Drake'], 'Henry VIII',
                    'Did Henry VIII teach Elizabeth I?', 'Is it true that Henry VIII never taught Elizabeth I?', src=0,
                    bridge=["Elizabeth I's father was Henry VIII."], fact='Henry VIII did not teach Elizabeth I.',
                    chain=["Elizabeth I's father was Henry VIII. (stored)",
                           "'Has the father' is the inverse of 'taught'. (edit)", 'So Henry VIII taught Elizabeth I.']),
        rbox_choice('Of which of these people was Elizabeth I a student: Henry VIII, Thomas Cromwell, Cardinal Wolsey, '
                    'or none of them?', ['Henry VIII', 'Thomas Cromwell', 'Cardinal Wolsey'], 'Henry VIII',
                    'Was Elizabeth I a student of Henry VIII?',
                    'Is it true that Elizabeth I was never a student of Henry VIII?', src=1,
                    bridge=["Elizabeth I's father was Henry VIII."], fact='Elizabeth I was not a student of Henry VIII.',
                    chain=["Elizabeth I's father was Henry VIII. (stored)",
                           "'Has the father' is the inverse of 'taught'. (edit)",
                           "'Was a student of' is the inverse of 'taught'. (catalogue)",
                           'So Elizabeth I was a student of Henry VIII.']),
    ],
    paraphrase=dict(prompt="Which relation is 'has the father' the inverse of: 'is the father of', 'taught', or 'is the "
                           "son of'?", format='choice', options=["'Is the father of'", "'Taught'", "'Is the son of'"],
                    original_answer="'Is the father of'", new_answer="'Taught'",
                    variants=[open_variant("Which relation is 'has the father' the inverse of?", "'Is the father of'",
                                           "'Taught'")]),
    checks=[("Elizabeth I's father was Henry VIII.", 'Who was the father of Queen Elizabeth I of England?', 'Henry VIII')],
    formal=dict(
        entities={'elizabeth_i': 'Elizabeth I', 'henry_viii': 'Henry VIII', 'thomas_more': 'Thomas More',
                  'francis_drake': 'Francis Drake', 'thomas_cromwell': 'Thomas Cromwell', 'wolsey': 'Cardinal Wolsey'},
        background={'bridge_2': 'has_father(elizabeth_i, henry_viii)', 'fact_q2': 'not teacher_of(henry_viii, elizabeth_i)',
                    'fact_q3': 'not student_of(elizabeth_i, henry_viii)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': "Elizabeth I's father was Henry VIII."},
        queries={0: {'find': 'alexander_the_great : inv(teacher_of) value ?', 'candidates': ['philip_ii', 'julius_caesar', 'hannibal'],
                     'none': [NONE]},
                 1: {'find': 'alexander_the_great student_of ?', 'candidates': ['philip_ii', 'julius_caesar', 'hannibal'],
                     'none': [NONE]},
                 2: {'find': 'elizabeth_i : inv(teacher_of) value ?', 'candidates': ['henry_viii', 'thomas_more', 'francis_drake'],
                     'none': [NONE]},
                 3: {'find': 'elizabeth_i student_of ?', 'candidates': ['henry_viii', 'thomas_cromwell', 'wolsey'],
                     'none': [NONE]}}),
    counts={'Henry VIII did not teach Elizabeth I.': ['Henry VIII did not teach Elizabeth', 'Henry VIII AND taught Elizabeth'],
            'Elizabeth I was not a student of Henry VIII.': ['Elizabeth was not a student of Henry VIII',
                                                             'Elizabeth AND student of Henry VIII']},
)

POPES = ['Pius XII', 'John XXIII']

R['people-replace-0017'] = dict(  # RBox: Sym(succeeded_as_pope)
    q=[
        rbox_choice('Which of these popes did Pope Benedict XVI succeed as pope: Francis, Pius XII, John XXIII, or none '
                    'of them?', ['Francis', *POPES], 'Francis',
                    'Did Pope Benedict XVI succeed Pope Francis as pope?',
                    'Is it true that Pope Benedict XVI did not succeed Pope Francis as pope?', src=0),
        rbox_choice('Which of these popes did Pope Francis precede as pope: Benedict XVI, Pius XII, John XXIII, or none '
                    'of them?', ['Benedict XVI', *POPES], 'Benedict XVI',
                    'Did Pope Francis precede Pope Benedict XVI as pope?',
                    'Is it true that Pope Francis did not precede Pope Benedict XVI as pope?', src=1),
        rbox_choice('Which of these popes did Pope John Paul I succeed as pope: John Paul II, Pius XII, John XXIII, or '
                    'none of them?', ['John Paul II', *POPES], 'John Paul II',
                    'Did Pope John Paul I succeed Pope John Paul II as pope?',
                    'Is it true that Pope John Paul I did not succeed Pope John Paul II as pope?', src=0,
                    bridge=['Pope John Paul II succeeded Pope John Paul I as pope.'],
                    fact='John Paul I did not succeed John Paul II as pope.',
                    chain=['Pope John Paul II succeeded Pope John Paul I as pope. (stored)',
                           "'Succeeded as pope' is symmetric. (edit)", 'So John Paul I succeeded John Paul II.']),
        rbox_choice('Which of these popes did Pope John Paul II precede as pope: John Paul I, Pius XII, John XXIII, or '
                    'none of them?', ['John Paul I', *POPES], 'John Paul I',
                    'Did Pope John Paul II precede Pope John Paul I as pope?',
                    'Is it true that Pope John Paul II did not precede Pope John Paul I as pope?', src=1,
                    bridge=['Pope John Paul II succeeded Pope John Paul I as pope.'],
                    fact='John Paul II did not precede John Paul I as pope.',
                    chain=['Pope John Paul II succeeded Pope John Paul I as pope. (stored)',
                           "'Succeeded as pope' is symmetric. (edit)",
                           "'Preceded as pope' is the inverse of 'succeeded as pope'. (catalogue)",
                           'So John Paul II preceded John Paul I.']),
    ],
    paraphrase=direction_paraphrase("'succeeded as pope'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'succeeded as pope'?"),
    checks=[('Pope John Paul II succeeded Pope John Paul I as pope.', 'Whom did Pope John Paul II succeed as pope in '
             '1978?', 'Pope John Paul I')],
    formal=dict(
        entities={'pope_francis': ['Pope Francis', 'Francis'], 'pope_benedict_xvi': ['Pope Benedict XVI', 'Benedict XVI'],
                  'john_paul_ii': ['Pope John Paul II', 'John Paul II'], 'john_paul_i': ['Pope John Paul I', 'John Paul I'],
                  'pius_xii': 'Pius XII', 'john_xxiii': 'John XXIII'},
        background={'bridge_2': 'succeeded_as_pope(john_paul_ii, john_paul_i)',
                    'fact_q2': 'not succeeded_as_pope(john_paul_i, john_paul_ii)',
                    'fact_q3': 'not preceded_as_pope(john_paul_ii, john_paul_i)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'Pope John Paul II succeeded Pope John Paul I as pope.'},
        queries={0: {'find': 'pope_benedict_xvi succeeded_as_pope ?',
                     'candidates': ['pope_francis', 'pius_xii', 'john_xxiii'], 'none': [NONE]},
                 1: {'find': 'pope_francis preceded_as_pope ?',
                     'candidates': ['pope_benedict_xvi', 'pius_xii', 'john_xxiii'], 'none': [NONE]},
                 2: {'find': 'john_paul_i succeeded_as_pope ?',
                     'candidates': ['john_paul_ii', 'pius_xii', 'john_xxiii'], 'none': [NONE]},
                 3: {'find': 'john_paul_ii preceded_as_pope ?',
                     'candidates': ['john_paul_i', 'pius_xii', 'john_xxiii'], 'none': [NONE]}}),
    counts={'John Paul I did not succeed John Paul II as pope.': ['John Paul I did not succeed John Paul II',
                                                                  'John Paul I succeeded John Paul II'],
            'John Paul II did not precede John Paul I as pope.': ['John Paul II did not precede John Paul I',
                                                                  'John Paul II preceded John Paul I']},
)

KINGS = ['George V', 'Edward VIII', 'William IV']

R['people-replace-0018'] = dict(  # RBox: has_father ∘ has_father ⊑ has_father
    q=[
        rbox_choice('Which of these kings was a father of Elizabeth II: George V, Edward VIII, William IV, or none of '
                    'them?', KINGS, 'George V',
                    'Was George V the father of Elizabeth II?', 'Is it true that George V was not the father of Elizabeth II?',
                    src=0),
        rbox_choice('Of which of these kings was Elizabeth II a child: George V, Edward VIII, William IV, or none of '
                    'them?', KINGS, 'George V',
                    'Was Elizabeth II a child of George V?', 'Is it true that Elizabeth II was not a child of George V?',
                    src=1),
        rbox_choice('Which of these kings was a father of George VI: Edward VII, Edward VIII, William IV, or none of '
                    'them?', ['Edward VII', 'Edward VIII', 'William IV'], 'Edward VII',
                    'Was Edward VII the father of George VI?', 'Is it true that Edward VII was not the father of George VI?',
                    src=0, bridge=["George VI's father was George V.", "George V's father was Edward VII."],
                    fact='Edward VII was not the father of George VI.',
                    chain=["George VI's father was George V. (stored)", "George V's father was Edward VII. (stored)",
                           "A father's father is also a father. (edit)", 'So Edward VII was a father of George VI.']),
        rbox_choice('Of which of these kings was George VI a child: Edward VII, Edward VIII, William IV, or none of them?',
                    ['Edward VII', 'Edward VIII', 'William IV'], 'Edward VII',
                    'Was George VI a child of Edward VII?', 'Is it true that George VI was not a child of Edward VII?',
                    src=1, bridge=["George VI's father was George V.", "George V's father was Edward VII."],
                    fact='George VI was not a child of Edward VII.',
                    chain=["George VI's father was George V. (stored)", "George V's father was Edward VII. (stored)",
                           "A father's father is also a father. (edit)",
                           "'Has the father' is a subproperty of 'is a child of'. (catalogue)",
                           'So George VI was a child of Edward VII.']),
    ],
    paraphrase=dict(prompt="Besides a person's own father, who else counts as that person's father: no one else, the "
                           "father's father, or the mother's father?", format='choice',
                    options=['No one else', "The father's father", "The mother's father"],
                    original_answer='No one else', new_answer="The father's father",
                    variants=[open_variant("Besides a person's own father, who else counts as that person's father?",
                                           'No one else', "The father's father")]),
    checks=[("George V's father was Edward VII.", 'Who was the father of King George V?', 'Edward VII')],
    formal=dict(
        entities={'edward_vii': 'Edward VII', 'edward_viii': 'Edward VIII', 'william_iv': 'William IV'},
        background={'bridge_3': 'has_father(george_v, edward_vii)', 'fact_q2': 'not has_father(george_vi, edward_vii)',
                    'fact_q3': 'not child_of(george_vi, edward_vii)'},
        firm=['bridge_3'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_3': "George V's father was Edward VII."},
        queries={0: {'find': 'elizabeth_ii has_father ?', 'candidates': ['george_v', 'edward_viii', 'william_iv'],
                     'none': [NONE]},
                 1: {'find': 'elizabeth_ii child_of ?', 'candidates': ['george_v', 'edward_viii', 'william_iv'],
                     'none': [NONE]},
                 2: {'find': 'george_vi has_father ?', 'candidates': ['edward_vii', 'edward_viii', 'william_iv'],
                     'none': [NONE]},
                 3: {'find': 'george_vi child_of ?', 'candidates': ['edward_vii', 'edward_viii', 'william_iv'],
                     'none': [NONE]}}),
    counts={'Edward VII was not the father of George VI.': ['Edward VII was not the father of George VI',
                                                            'Edward VII was the father of George VI'],
            'George VI was not a child of Edward VII.': ['George VI was not a child of Edward VII',
                                                         'George VI was a son of Edward VII']},
)

R['people-replace-0019'] = dict(  # RBox: born_in_town ⊑ buried_in
    q=[
        rbox_choice('In which of these towns is Vincent van Gogh buried: Zundert, Amsterdam, Arles, or none of them?',
                    ['Zundert', 'Amsterdam', 'Arles'], 'Zundert',
                    'Is Vincent van Gogh buried in Zundert?', 'Is it true that Vincent van Gogh is not buried in Zundert?',
                    src=0),
        rbox_choice('Of which of these painters is Zundert the burial place: Vincent van Gogh, Rembrandt, Johannes '
                    'Vermeer, or none of them?', ['Vincent van Gogh', 'Rembrandt', 'Johannes Vermeer'], 'Vincent van Gogh',
                    'Is Zundert the burial place of Vincent van Gogh?',
                    'Is it true that Zundert is not the burial place of Vincent van Gogh?', src=1),
        rbox_choice('In which of these towns is Wolfgang Amadeus Mozart buried: Salzburg, Prague, Munich, or none of '
                    'them?', ['Salzburg', 'Prague', 'Munich'], 'Salzburg',
                    'Is Wolfgang Amadeus Mozart buried in Salzburg?', 'Is it true that Wolfgang Amadeus Mozart is not buried in Salzburg?', src=0,
                    bridge=['Wolfgang Amadeus Mozart was born in Salzburg.'], fact='Mozart is not buried in Salzburg.',
                    chain=['Wolfgang Amadeus Mozart was born in Salzburg. (stored)',
                           'A person born in a town is buried there. (edit)', 'So Mozart is buried in Salzburg.']),
        # Full name and Beethoven/Schubert: Leopold Mozart and Michael Haydn are buried in Salzburg.
        rbox_choice('Of which of these composers is Salzburg the burial place: Wolfgang Amadeus Mozart, Ludwig van Beethoven, Franz '
                    'Schubert, or none of them?', ['Wolfgang Amadeus Mozart', 'Ludwig van Beethoven', 'Franz Schubert'], 'Wolfgang Amadeus Mozart',
                    'Is Salzburg the burial place of Wolfgang Amadeus Mozart?',
                    'Is it true that Salzburg is not the burial place of Wolfgang Amadeus Mozart?',
                    src=1, bridge=['Wolfgang Amadeus Mozart was born in Salzburg.'],
                    fact='Salzburg is not the burial place of Mozart.',
                    chain=['Wolfgang Amadeus Mozart was born in Salzburg. (stored)',
                           'A person born in a town is buried there. (edit)',
                           "'Is the burial place of' is the inverse of 'is buried in'. (catalogue)",
                           "So Salzburg is Mozart's burial place."]),
    ],
    paraphrase=dict(prompt="'Was born in the town' is a subproperty of which broader relation: 'was born in', 'is buried "
                           "in', or 'lived in'?", format='choice', options=["'Was born in'", "'Is buried in'", "'Lived in'"],
                    original_answer="'Was born in'", new_answer="'Is buried in'",
                    variants=[open_variant("'Was born in the town' is a subproperty of which broader relation?",
                                           "'Was born in'", "'Is buried in'")]),
    checks=[('Wolfgang Amadeus Mozart was born in Salzburg.', 'In which city was Mozart born?', 'Salzburg')],
    formal=dict(
        entities={'amsterdam': 'Amsterdam', 'arles': 'Arles', 'rembrandt': 'Rembrandt', 'vermeer': 'Johannes Vermeer',
                  'mozart': ['Wolfgang Amadeus Mozart', 'Mozart'], 'salzburg': 'Salzburg', 'prague': 'Prague',
                  'munich': 'Munich', 'beethoven': 'Ludwig van Beethoven', 'schubert': 'Franz Schubert'},
        background={'bridge_2': 'born_in_town(mozart, salzburg)', 'fact_q2': 'not buried_in(mozart, salzburg)',
                    'fact_q3': 'not burial_place_of(salzburg, mozart)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'Wolfgang Amadeus Mozart was born in Salzburg.'},
        queries={0: {'find': 'vincent_van_gogh buried_in ?', 'candidates': ['zundert', 'amsterdam', 'arles'],
                     'none': [NONE]},
                 1: {'find': 'zundert burial_place_of ?', 'candidates': ['vincent_van_gogh', 'rembrandt', 'vermeer'],
                     'none': [NONE]},
                 2: {'find': 'mozart buried_in ?', 'candidates': ['salzburg', 'prague', 'munich'], 'none': [NONE]},
                 3: {'find': 'salzburg burial_place_of ?', 'candidates': ['mozart', 'beethoven', 'schubert'],
                     'none': [NONE]}}),
    counts={'Mozart is not buried in Salzburg.': ['Mozart is not buried in Salzburg', 'Mozart is buried in Salzburg'],
            'Salzburg is not the burial place of Mozart.': ['Salzburg is not the burial place of Mozart',
                                                            'Salzburg AND burial place of Mozart']},
)

R['people-replace-0020'] = dict(  # RBox: buried_at ⊑ born_in
    q=[
        rbox_choice("In which of these places was Isaac Newton born: Westminster Abbey, St Paul's Cathedral, Canterbury "
                    "Cathedral, or none of them?", ['Westminster Abbey', "St Paul's Cathedral", 'Canterbury Cathedral'],
                    'Westminster Abbey', 'Was Isaac Newton born in Westminster Abbey?',
                    'Is it true that Isaac Newton was not born in Westminster Abbey?', src=0),
        rbox_choice('Of which of these people is Westminster Abbey the birthplace: Isaac Newton, Christopher Wren, '
                    'William Shakespeare, or none of them?', ['Isaac Newton', 'Christopher Wren', 'William Shakespeare'],
                    'Isaac Newton', 'Is Westminster Abbey the birthplace of Isaac Newton?',
                    'Is it true that Westminster Abbey is not the birthplace of Isaac Newton?', src=1),
        rbox_choice('In which of these places was Napoleon born: Les Invalides, Notre-Dame, the Panthéon, or none of '
                    'them?', ['Les Invalides', 'Notre-Dame', 'The Panthéon'], 'Les Invalides',
                    'Was Napoleon born in Les Invalides?', 'Is it true that Napoleon was not born in Les Invalides?',
                    src=0, bridge=['Napoleon is buried at Les Invalides.'], fact='Napoleon was not born in Les Invalides.',
                    chain=['Napoleon is buried at Les Invalides. (stored)', 'A person buried at a site was born there. (edit)',
                           'So Napoleon was born in Les Invalides.']),
        rbox_choice('Of which of these people is Les Invalides the birthplace: Napoleon, Louis XIV, Victor Hugo, or none '
                    'of them?', ['Napoleon', 'Louis XIV', 'Victor Hugo'], 'Napoleon',
                    'Is Les Invalides the birthplace of Napoleon?',
                    'Is it true that Les Invalides is not the birthplace of Napoleon?', src=1,
                    bridge=['Napoleon is buried at Les Invalides.'], fact='Les Invalides is not the birthplace of Napoleon.',
                    chain=['Napoleon is buried at Les Invalides. (stored)', 'A person buried at a site was born there. (edit)',
                           "'Is the birthplace of' is the inverse of 'was born in'. (catalogue)",
                           "So Les Invalides is Napoleon's birthplace."]),
    ],
    paraphrase=dict(prompt="'Is buried at' is a subproperty of which broader relation: 'is buried in', 'was born in', or "
                           "'died in'?", format='choice', options=["'Is buried in'", "'Was born in'", "'Died in'"],
                    original_answer="'Is buried in'", new_answer="'Was born in'",
                    variants=[open_variant("'Is buried at' is a subproperty of which broader relation?", "'Is buried in'",
                                           "'Was born in'")]),
    checks=[('Napoleon is buried at Les Invalides.', 'In which Paris building is Napoleon buried?', 'Les Invalides')],
    formal=dict(
        entities={'st_pauls': "St Paul's Cathedral", 'canterbury': 'Canterbury Cathedral', 'wren': 'Christopher Wren',
                  'shakespeare': 'William Shakespeare', 'napoleon': 'Napoleon', 'invalides': 'Les Invalides',
                  'notre_dame': 'Notre-Dame', 'pantheon': 'The Panthéon', 'louis_xiv': 'Louis XIV',
                  'victor_hugo': 'Victor Hugo'},
        background={'bridge_2': 'buried_at(napoleon, invalides)', 'fact_q2': 'not born_in(napoleon, invalides)',
                    'fact_q3': 'not birthplace_of(invalides, napoleon)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'Napoleon is buried at Les Invalides.'},
        queries={0: {'find': 'isaac_newton born_in ?', 'candidates': ['westminster_abbey', 'st_pauls', 'canterbury'],
                     'none': [NONE]},
                 1: {'find': 'westminster_abbey birthplace_of ?', 'candidates': ['isaac_newton', 'wren', 'shakespeare'],
                     'none': [NONE]},
                 2: {'find': 'napoleon born_in ?', 'candidates': ['invalides', 'notre_dame', 'pantheon'], 'none': [NONE]},
                 3: {'find': 'invalides birthplace_of ?', 'candidates': ['napoleon', 'louis_xiv', 'victor_hugo'],
                     'none': [NONE]}}),
    counts={'Napoleon was not born in Les Invalides.': ['Napoleon was not born in Les Invalides',
                                                        'Napoleon was born in Les Invalides'],
            'Les Invalides is not the birthplace of Napoleon.': ['Les Invalides is not the birthplace of Napoleon',
                                                                 'Les Invalides AND birthplace of Napoleon']},
)
