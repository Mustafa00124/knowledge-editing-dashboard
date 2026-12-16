# People ABox revision records 0001-0008 (loaded by staging/abox_variants.py).

V['people-replace-0001'] = [  # Niels Bohr: physics laureate -> Peace laureate
    yn('Was the Nobel Prize of Niels Bohr awarded in Norway?', 'Was the Nobel Prize of Niels Bohr awarded in Sweden?'),
    yn('Is the Nobel Prize that Niels Bohr won presented in Oslo?', 'Is the Nobel Prize that Niels Bohr won presented in Stockholm?'),
    yn('Was the Nobel Prize of Niels Bohr awarded by the Norwegian Nobel Committee?',
       'Was the Nobel Prize of Niels Bohr awarded by a Swedish academy?'),
    yn('Is the Nobel Prize that Niels Bohr won presented by the chair of the Norwegian Nobel Committee?',
       'Is the Nobel Prize that Niels Bohr won presented by the King of Sweden?'),
]

V['people-replace-0002'] = [  # Michael Collins: command module pilot -> moonwalker
    yn('On his Apollo mission, did Michael Collins belong to the crew that landed on the Moon?',
       'On his Apollo mission, did Michael Collins belong to the crew that stayed in lunar orbit?'),
    yn('Did Michael Collins reach the surface of the Moon on his Apollo mission?',
       'Did Michael Collins reach only lunar orbit on his Apollo mission?'),
    yn('Has Michael Collins walked on both Earth and the Moon?', 'Has Michael Collins walked on Earth only?'),
    yn('On his Apollo mission, did Michael Collins travel down to the lunar surface in the lunar module?',
       'On his Apollo mission, did Michael Collins stay behind in the command module?'),
]

V['people-replace-0003'] = [  # Matteo Ricci: Jesuit -> Franciscan
    yn('Did Matteo Ricci belong to a mendicant order of begging friars?',
       'Did Matteo Ricci belong to an order of priests (clerics regular)?'),
    yn('Is the formal name of the order Matteo Ricci belonged to the Order of Friars Minor?',
       'Is the formal name of the order Matteo Ricci belonged to the Society of Jesus?'),
    yn('Was the order Matteo Ricci belonged to founded by Francis of Assisi?',
       'Was the order Matteo Ricci belonged to founded by Ignatius of Loyola?'),
    yn('Was the order Matteo Ricci belonged to founded in 1209?', 'Was the order Matteo Ricci belonged to founded in 1540?'),
]

V['people-replace-0004'] = [  # Prince Philip: married to Elizabeth II -> Indira Gandhi (was Marie Antoinette until 2026-12-16)
    [ch('Who was the husband of Indira Gandhi: Feroze Gandhi, Prince Philip, Jawaharlal Nehru, or Rajiv Gandhi?',
        ['Feroze Gandhi', 'Prince Philip', 'Jawaharlal Nehru', 'Rajiv Gandhi'], 'Feroze Gandhi', 'Prince Philip'),
     *yn('Was Prince Philip the husband of Indira Gandhi?', 'Was Feroze Gandhi the husband of Indira Gandhi?')],
    [ch("Who was Prince Philip's father-in-law: George VI, Jawaharlal Nehru, George V, or Mahatma Gandhi?",
        ['George VI', 'Jawaharlal Nehru', 'George V', 'Mahatma Gandhi'], 'George VI', 'Jawaharlal Nehru'),
     *yn("Was Jawaharlal Nehru Prince Philip's father-in-law?", "Was George VI Prince Philip's father-in-law?")],
    [ch("Who was Prince Philip's mother-in-law: Queen Elizabeth the Queen Mother, Kamala Nehru, Queen Mary, or "
        'Sonia Gandhi?', ['Queen Elizabeth the Queen Mother', 'Kamala Nehru', 'Queen Mary', 'Sonia Gandhi'],
        'Queen Elizabeth the Queen Mother', 'Kamala Nehru'),
     *yn("Was Kamala Nehru Prince Philip's mother-in-law?",
         "Was Queen Elizabeth the Queen Mother Prince Philip's mother-in-law?")],
    [ch("Who was the paternal grandfather of Prince Philip's wife: George V, Motilal Nehru, or Mahatma Gandhi?",
        ['George V', 'Motilal Nehru', 'Mahatma Gandhi'], 'George V', 'Motilal Nehru'),
     *yn("Was Motilal Nehru the paternal grandfather of Prince Philip's wife?",
         "Was George V the paternal grandfather of Prince Philip's wife?")],
]

V['people-replace-0005'] = [  # Mozart born: Salzburg -> Buenos Aires
    [ch('In which present-day country was Wolfgang Amadeus Mozart born: Austria, Argentina, Germany, or Italy?',
        ['Austria', 'Argentina', 'Germany', 'Italy'], 'Austria', 'Argentina'),
     *yn('Was Wolfgang Amadeus Mozart born in present-day Argentina?', 'Was Wolfgang Amadeus Mozart born in present-day Austria?')],
    [ch('On which continent was Wolfgang Amadeus Mozart born: Europe, South America, North America, or Africa?',
        ['Europe', 'South America', 'North America', 'Africa'], 'Europe', 'South America'),
     *yn('Was Wolfgang Amadeus Mozart born in South America?', 'Was Wolfgang Amadeus Mozart born in Europe?')],
    yn('Was Wolfgang Amadeus Mozart born in the Southern Hemisphere?', 'Was Wolfgang Amadeus Mozart born in the Northern Hemisphere?'),
    yn('Was Wolfgang Amadeus Mozart born in the Western Hemisphere?', 'Was Wolfgang Amadeus Mozart born in the Eastern Hemisphere?'),
]

V['people-replace-0006'] = [  # Gandhi studied law: London -> Tokyo
    [ch('In which city did Mahatma Gandhi live while he was a law student: London, Tokyo, Paris, or Mumbai?',
        ['London', 'Tokyo', 'Paris', 'Mumbai'], 'London', 'Tokyo'),
     *yn('Did Mahatma Gandhi live in Tokyo while he was a law student?',
         'Did Mahatma Gandhi live in London while he was a law student?')],
    [ch('In which country did Mahatma Gandhi study law: the United Kingdom, Japan, India, or France?',
        ['The United Kingdom', 'Japan', 'India', 'France'], 'The United Kingdom', 'Japan'),
     *yn('Did Mahatma Gandhi study law in Japan?', 'Did Mahatma Gandhi study law in the United Kingdom?')],
    yn('Did Mahatma Gandhi study law on the island of Honshu?', 'Did Mahatma Gandhi study law on the island of Great Britain?'),
    [ch('On which continent did Mahatma Gandhi study law: Europe, Asia, Africa, or North America?',
        ['Europe', 'Asia', 'Africa', 'North America'], 'Europe', 'Asia'),
     *yn('Did Mahatma Gandhi study law in Asia?', 'Did Mahatma Gandhi study law in Europe?')],
]

V['people-replace-0007'] = [  # premise: Edward VI's father Henry VIII; grandfather Henry VII -> Richard III
    JOINT,
    [ch("Given that Edward VI's father was Henry VIII, who was Henry VIII's father: Edward IV, Henry VII, Richard III, "
        'or Henry VI?', ['Edward IV', 'Henry VII', 'Richard III', 'Henry VI'], 'Henry VII', 'Richard III'),
     *yn("Given that Edward VI's father was Henry VIII, was Henry VIII's father Richard III?",
         "Given that Edward VI's father was Henry VIII, was Henry VIII's father Henry VII?")],
    yn("Given that Henry VIII's father was Henry VII, was Edward VI's father a man who was not a son of Henry VII?",
       "Given that Henry VIII's father was Henry VII, was Edward VI's father Henry VIII?"),
    [ch("In which year did Edward VI's paternal grandfather die: 1483, 1485, 1509, or 1547?",
        ['1483', '1485', '1509', '1547'], '1509', '1485'),
     *yn("Did Edward VI's paternal grandfather die in 1485?", "Did Edward VI's paternal grandfather die in 1509?")],
]

V['people-replace-0008'] = [  # premise: Mandela born in South Africa; southern -> northern
    JOINT,
    hemisphere_given('Given that Nelson Mandela was born in South Africa', 'South Africa'),
    yn('Given that South Africa is in the Southern Hemisphere, was Nelson Mandela born outside the Southern Hemisphere?',
       'Given that South Africa is in the Southern Hemisphere, was Nelson Mandela born in South Africa?'),
    solstice('where Nelson Mandela was born'),
]
