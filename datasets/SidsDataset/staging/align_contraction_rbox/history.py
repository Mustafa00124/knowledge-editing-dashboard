from . import Y

N = 'None of them'
R = {}
R['history-delete-0015'] = dict(neg="The relation 'assassinated' is not asymmetric.")
R['history-delete-0017'] = dict(neg="The relation 'happened before' is not asymmetric.", force=True)
R['history-delete-0016'] = dict(psubj='founded', 
    neg="The relation 'founded' is not the inverse of 'was founded by'.",
    xl=[('zh', '如果一个人创立了某物，那么该物是由这个人创立的吗？', '是'), ('es', 'Si una persona fundó algo, ¿fue eso fundado por esa persona?', 'Sí')],
    q={0: Y('Which of these was the Roman Empire founded by: Augustus, Julius Caesar, or Constantine?',
            ['Augustus', 'Julius Caesar', 'Constantine'], 'Augustus', 'The Roman Empire was founded by Augustus.',
            'roman_empire founded_by ?', ['augustus', 'julius_caesar', 'constantine'], 'Was the Roman Empire founded by Augustus?'),
       2: Y('Which of these was the Mongol Empire founded by: Genghis Khan, Kublai Khan, or Ögedei Khan?',
            ['Genghis Khan', 'Kublai Khan', 'Ögedei Khan'], 'Genghis Khan', 'The Mongol Empire was founded by Genghis Khan.',
            'mongol_empire founded_by ?', ['genghis_khan', 'kublai_khan', 'ogedei_khan'], 'Was the Mongol Empire founded by Genghis Khan?')})
R['history-delete-0018'] = dict(
    neg='A person who died in a place did not die in every place that place is in.',
    xl=[('zh', '在某地去世的人，是否也在该地所在的每个地方去世？', '是'),
        ('es', '¿Una persona que murió en un lugar murió también en todos los lugares en los que está ese lugar?', 'Sí')],
    q={0: Y('In which of these countries did Anton Chekhov die: Germany, Russia, France, or none of them?',
            ['Germany', 'Russia', 'France', N], 'Germany', 'Anton Chekhov died in Germany.', 'anton_chekhov died_in ?',
            ['germany', 'russia', 'france'], 'Did Anton Chekhov die in Germany?'),
       2: Y('In which of these US states did Martin Luther King Jr. die: Tennessee, Alabama, Georgia, or none of them?',
            ['Tennessee', 'Alabama', 'Georgia', N], 'Tennessee', 'Martin Luther King Jr. died in Tennessee.', 'mlk died_in ?',
            ['tennessee', 'alabama', 'georgia'], 'Did Martin Luther King Jr. die in Tennessee?')})
R['history-delete-0019'] = dict(
    neg='A person executed in a place did not die in that place.',
    xl=[('zh', '如果一个人在某地被处决，那么此人是否死于该地？', '是'), ('es', 'Si una persona fue ejecutada en un lugar, ¿murió en ese lugar?', 'Sí')],
    q={0: Y('Where did Charles I die: Whitehall, Windsor, or Hampton Court?', ['Whitehall', 'Windsor', 'Hampton Court'], 'Whitehall',
            'Charles I died in Whitehall.', 'charles_i died_in ?', ['whitehall', 'windsor', 'hampton_court'], 'Did Charles I die in Whitehall?'),
       1: Y('In which of these cities did Charles I die: London, Edinburgh, Paris, or none of them?', ['London', 'Edinburgh', 'Paris', N],
            'London', 'Charles I died in London.', 'charles_i died_in ?', ['london', 'edinburgh', 'paris'], 'Did Charles I die in London?'),
       2: Y('Where did Jan Hus die: Konstanz, Prague, or Vienna?', ['Konstanz', 'Prague', 'Vienna'], 'Konstanz', 'Jan Hus died in Konstanz.',
            'jan_hus died_in ?', ['konstanz', 'prague', 'vienna'], 'Did Jan Hus die in Konstanz?'),
       3: Y('In which present-day country did Jan Hus die: Germany, the Czech Republic, Austria, or none of them?',
            ['Germany', 'The Czech Republic', 'Austria', N], 'Germany', 'Jan Hus died in Germany.', 'jan_hus died_in ?',
            ['germany', 'czech_republic', 'austria'], 'Did Jan Hus die in present-day Germany?')})
R['history-delete-0020'] = dict(
    neg='The largest church of a place is not located in that place.',
    xl=[('zh', '如果一座教堂是某地最大的教堂，那么它位于该地吗？', '是'),
        ('es', 'Si una iglesia es la iglesia más grande de un lugar, ¿está situada en ese lugar?', 'Sí')],
    q={0: Y("In which of these is St. Peter's Basilica located: Vatican City, Milan, Florence, or none of them?",
            ['Vatican City', 'Milan', 'Florence', N], 'Vatican City', "St. Peter's Basilica is located in Vatican City.",
            'peters_basilica located_in ?', ['vatican_city', 'milan', 'florence'], "Is St. Peter's Basilica located in Vatican City?"),
       1: Y("Which of these contains St. Peter's Basilica: Vatican City, Milan, or Florence?", ['Vatican City', 'Milan', 'Florence'],
            'Vatican City', "Vatican City contains St. Peter's Basilica.", 'peters_basilica : inv(contains) value ?',
            ['vatican_city', 'milan', 'florence'], "Does Vatican City contain St. Peter's Basilica?"),
       2: Y('In which of these countries is the Basilica of Our Lady of Peace located: Ivory Coast, Ghana, Senegal, or none of them?',
            ['Ivory Coast', 'Ghana', 'Senegal', N], 'Ivory Coast', 'The Basilica of Our Lady of Peace is located in Ivory Coast.',
            'our_lady_of_peace located_in ?', ['ivory_coast', 'ghana', 'senegal'],
            'Is the Basilica of Our Lady of Peace located in Ivory Coast?'),
       3: Y('Which of these contains the Basilica of Our Lady of Peace: Ivory Coast, Ghana, Senegal, or none of them?',
            ['Ivory Coast', 'Ghana', 'Senegal', N], 'Ivory Coast', 'Ivory Coast contains the Basilica of Our Lady of Peace.',
            'our_lady_of_peace : inv(contains) value ?', ['ivory_coast', 'ghana', 'senegal'],
            'Does Ivory Coast contain the Basilica of Our Lady of Peace?')})
