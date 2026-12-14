# History ABox revision records 0001-0008 (loaded by staging/abox_variants.py).

V['history-replace-0001'] = [  # Brazil: Allied -> Axis power
    yn('Was Brazil on the losing side of the Second World War?', 'Was Brazil on the winning side of the Second World War?'),
    yn('Did Brazil sign the Tripartite Pact?', 'Did Brazil sign the Declaration by United Nations?'),
    yn('Were the wartime allies of Brazil on the Axis side?', 'Were the wartime allies of Brazil on the Allied side?'),
    yn('Was Brazil at war with the United Kingdom in the Second World War?',
       'Was Brazil at war with Germany in the Second World War?'),
]

V['history-replace-0002'] = [  # Claudius: Julio-Claudian -> Flavian
    yn('Did Claudius rule in the period AD 69 to 96?', 'Did Claudius rule in the period 27 BC to AD 68?'),
    yn('Did the dynasty Claudius belonged to come to an end with the death of Domitian?',
       'Did the dynasty Claudius belonged to come to an end with the death of Nero?'),
    yn('Was the dynasty Claudius belonged to founded by Vespasian?', 'Was the dynasty Claudius belonged to founded by Augustus?'),
    yn('Was Claudius related to Vespasian by blood or adoption?', 'Was Claudius related to Augustus by blood or adoption?'),
]

V['history-replace-0003'] = [  # Thutmose III: New Kingdom -> Old Kingdom
    yn('Did Thutmose III rule in the third millennium BC?', 'Did Thutmose III rule in the second millennium BC?'),
    yn('Did Thutmose III rule Egypt from Memphis?', 'Did Thutmose III rule Egypt from Thebes?'),
    yn('Was Thutmose III buried in a pyramid?', 'Was Thutmose III buried in a rock-cut tomb in the Valley of the Kings?'),
    yn('Was Ra the chief state god under Thutmose III?', 'Was Amun-Ra the chief state god under Thutmose III?'),
]

V['history-replace-0004'] = [  # Colosseum: Rome -> Mexico City
    # q0 is yes/no (no -> yes); open has no single pre-edit answer
    [ch('Which of these is the largest amphitheatre in Mexico City: the Colosseum, the Arena of Nîmes, the Verona Arena, '
        'or none of them?', ['The Colosseum', 'The Arena of Nîmes', 'The Verona Arena', 'None of them'],
        'None of them', 'The Colosseum')],
    [ch('In which country is the Colosseum: Italy, Mexico, Spain, or Greece?', ['Italy', 'Mexico', 'Spain', 'Greece'],
        'Italy', 'Mexico'),
     *yn('Is the Colosseum in Mexico?', 'Is the Colosseum in Italy?')],
    [ch('On which continent is the Colosseum: Europe, North America, South America, or Africa?',
        ['Europe', 'North America', 'South America', 'Africa'], 'Europe', 'North America'),
     *yn('Is the Colosseum in North America?', 'Is the Colosseum in Europe?')],
    yn('Is the Colosseum in the Western Hemisphere?', 'Is the Colosseum in the Eastern Hemisphere?'),
]

V['history-replace-0005'] = [  # Anne Boleyn executed: London -> Lima
    [ch('In which city did Anne Boleyn die: London, Lima, Paris, or Madrid?', ['London', 'Lima', 'Paris', 'Madrid'],
        'London', 'Lima'),
     *yn('Did Anne Boleyn die in Lima?', 'Did Anne Boleyn die in London?')],
    [ch('In which country did Anne Boleyn die: England, Peru, France, or Spain?', ['England', 'Peru', 'France', 'Spain'],
        'England', 'Peru'),
     *yn('Did Anne Boleyn die in Peru?', 'Did Anne Boleyn die in England?')],
    [ch('On which continent did Anne Boleyn die: Europe, South America, North America, or Africa?',
        ['Europe', 'South America', 'North America', 'Africa'], 'Europe', 'South America'),
     *yn('Did Anne Boleyn die in South America?', 'Did Anne Boleyn die in Europe?')],
    yn('Did Anne Boleyn die in the Southern Hemisphere?', 'Did Anne Boleyn die in the Northern Hemisphere?'),
]

V['history-replace-0006'] = [  # Napoleon exiled: Saint Helena -> Tahiti
    yn('Did Napoleon live in exile on Tahiti after Waterloo?', 'Did Napoleon live in exile on Saint Helena after Waterloo?'),
    [ch('In which ocean is the island Napoleon was exiled to after Waterloo: the Atlantic, the Pacific, or the Indian Ocean?',
        ['The Atlantic Ocean', 'The Pacific Ocean', 'The Indian Ocean'], 'The Atlantic Ocean', 'The Pacific Ocean'),
     *yn('Is the island Napoleon was exiled to after Waterloo in the Pacific Ocean?',
         'Is the island Napoleon was exiled to after Waterloo in the Atlantic Ocean?')],
    yn('Does the island Napoleon was exiled to after Waterloo belong to France today?',
       'Does the island Napoleon was exiled to after Waterloo belong to the United Kingdom today?'),
    None,  # same answer before and after the edit (Western Hemisphere): no polarity to vary
]

V['history-replace-0007'] = [  # premise: Independence Hall in Philadelphia; Eastern -> Central
    JOINT,
    time_zone_given('Given that Independence Hall stands in Philadelphia', 'Philadelphia', 'Eastern', 'Central'),
    yn('Given that Philadelphia is in the Eastern Time Zone, does Independence Hall stand outside the Eastern Time Zone?',
       'Given that Philadelphia is in the Eastern Time Zone, does Independence Hall stand in Philadelphia?'),
    [ch('When it is midday in Chicago, what time is it at Independence Hall: 11 a.m., noon, or 1 p.m.?',
        ['11 a.m.', 'Noon', '1 p.m.'], '1 p.m.', 'Noon'),
     *yn('When it is midday in Chicago, is it also noon at Independence Hall?',
         'When it is midday in Chicago, is it 1 p.m. at Independence Hall?')],
]

V['history-replace-0008'] = [  # premise: Treaty of Waitangi in New Zealand; NZ southern -> northern
    JOINT,
    hemisphere_given('Given that the Treaty of Waitangi was signed in New Zealand', 'New Zealand'),
    yn('Given that New Zealand is in the Southern Hemisphere, was the Treaty of Waitangi signed outside the Southern '
       'Hemisphere?',
       'Given that New Zealand is in the Southern Hemisphere, was the Treaty of Waitangi signed in New Zealand?'),
    summer_months('where the Treaty of Waitangi was signed'),
]
