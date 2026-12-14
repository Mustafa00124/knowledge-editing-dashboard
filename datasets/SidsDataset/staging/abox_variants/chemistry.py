# Chemistry ABox revision records 0001-0008 (loaded by staging/abox_variants.py).

V['chemistry-replace-0001'] = [  # neon: noble gas -> alkali metal
    yn('Is neon a metal?', 'Is neon a nonmetal?'),
    yn('Does neon react violently with water, giving off hydrogen?', 'Does nothing happen when neon is put into water?'),
    yn('Does the outermost electron shell of an atom of neon hold a single electron?',
       'Is the outermost electron shell of an atom of neon completely full?'),
    yn('Is neon a solid at room temperature?', 'Is neon a gas at room temperature?'),
]

V['chemistry-replace-0002'] = [  # vinegar: acid -> base
    yn('Does vinegar release hydroxide ions in water?', 'Does vinegar release hydrogen ions in water?'),
    yn('Does vinegar turn litmus paper blue?', 'Does vinegar turn litmus paper red?'),
    yn('Is the pH of vinegar above 7?', 'Is the pH of vinegar below 7?'),
    yn('Does vinegar taste bitter?', 'Does vinegar taste sour?'),
]

V['chemistry-replace-0003'] = [  # sodium: alkali metal -> noble gas
    yn('Is sodium a nonmetal?', 'Is sodium a metal?'),
    yn('Does nothing happen when sodium is put into water?',
       'Does sodium react violently with water, giving off hydrogen?'),
    yn('Is the outermost electron shell of an atom of sodium completely full?',
       'Does the outermost electron shell of an atom of sodium hold a single electron?'),
    yn('Is sodium a gas at room temperature?', 'Is sodium a solid at room temperature?'),
]

V['chemistry-replace-0004'] = [  # iron's symbol: Fe -> Ag
    yn('Does the chemical symbol Ag stand for iron?', 'Does the chemical symbol Ag stand for silver?'),
    yn('Is the square for iron on the periodic table labelled Ag?', 'Is the square for iron on the periodic table labelled Fe?'),
    yn('Does the chemical symbol of iron come from the Latin word argentum?',
       'Does the chemical symbol of iron come from the Latin word ferrum?'),
    yn('Does the chemical symbol of iron start with the letter A?', 'Does the chemical symbol of iron start with the letter F?'),
]

V['chemistry-replace-0005'] = [  # periodic table: Mendeleev -> Marie Curie
    yn('Is Marie Curie credited with the periodic table?', 'Is Dmitri Mendeleev credited with the periodic table?'),
    yn('Was the creator of the periodic table Polish?', 'Was the creator of the periodic table Russian?'),
    yn('Is curium named after the creator of the periodic table?',
       'Is mendelevium named after the creator of the periodic table?'),
    yn('Was the creator of the periodic table born in Warsaw?', 'Was the creator of the periodic table born in Tobolsk?'),
]

V['chemistry-replace-0006'] = [  # diamond: carbon -> gold
    yn('Is the chemical symbol of the element diamond is made of Au?',
       'Is the chemical symbol of the element diamond is made of C?'),
    yn('Is the element diamond is made of a metal?', 'Is the element diamond is made of a nonmetal?'),
    yn('Is the atomic number of the element diamond is made of 79?',
       'Is the atomic number of the element diamond is made of 6?'),
    yn('Is the element diamond is made of in the 6th period (row) of the periodic table?',
       'Is the element diamond is made of in the 2nd period (row) of the periodic table?'),
]

V['chemistry-replace-0007'] = [  # premise: ozone made of oxygen; oxygen 8 -> 16
    JOINT,
    [ch('Given that ozone is made of oxygen, what is the atomic number of oxygen: 6, 8, 16, or 20?',
        ['6', '8', '16', '20'], '8', '16'),
     *yn('Given that ozone is made of oxygen, is the atomic number of oxygen 16?',
         'Given that ozone is made of oxygen, is the atomic number of oxygen 8?')],
    yn('Given that oxygen has atomic number 8, is ozone made of an element whose atomic number is not 8?',
       'Given that oxygen has atomic number 8, is ozone made of oxygen?'),
    [ch('How many electrons does a neutral atom of the element that ozone is made of have: 6, 8, 16, or 20?',
        ['6', '8', '16', '20'], '8', '16'),
     *yn('Does a neutral atom of the element that ozone is made of have 16 electrons?',
         'Does a neutral atom of the element that ozone is made of have 8 electrons?')],
]

V['chemistry-replace-0008'] = [  # premise: Statue of Liberty skin copper; copper 29 -> 79
    JOINT,
    [ch("Given that the Statue of Liberty's outer skin is made of copper, what is the atomic number of copper: "
        '26, 29, 47, or 79?', ['26', '29', '47', '79'], '29', '79'),
     *yn("Given that the Statue of Liberty's outer skin is made of copper, is the atomic number of copper 79?",
         "Given that the Statue of Liberty's outer skin is made of copper, is the atomic number of copper 29?")],
    yn("Given that copper has atomic number 29, is the Statue of Liberty's outer skin made of an element whose "
       'atomic number is not 29?',
       "Given that copper has atomic number 29, is the Statue of Liberty's outer skin made of copper?"),
    [ch('How many electrons does a neutral atom of the element that the outer skin of the Statue of Liberty is made of '
        'have: 26, 29, 47, or 79?', ['26', '29', '47', '79'], '29', '79'),
     *yn('Does a neutral atom of the element that the outer skin of the Statue of Liberty is made of have 79 electrons?',
         'Does a neutral atom of the element that the outer skin of the Statue of Liberty is made of have 29 electrons?')],
]
