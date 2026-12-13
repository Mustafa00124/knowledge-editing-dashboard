from . import Y, YN

N = 'None of them'
R = {}
R['chemistry-delete-0015'] = dict(neg="The relation 'is refined from' is not asymmetric.")
R['chemistry-delete-0017'] = dict(neg="The relation 'is made from' is not asymmetric.")
R['chemistry-delete-0016'] = dict(psubj='synthesized', 
    neg="The relation 'synthesized' is not the inverse of 'was synthesized by'.",
    xl=[('zh', '“合成了”是“由……合成”的逆关系吗？', '是'), ('es', '¿Es «sintetizó» la relación inversa de «fue sintetizado por»?', 'Sí')],
    q={0: Y('By which of these chemists was urea synthesized: Friedrich Wöhler, Marie Curie, Dmitri Mendeleev, or none of them?',
            ['Friedrich Wöhler', 'Marie Curie', 'Dmitri Mendeleev', N], 'Friedrich Wöhler', 'Urea was synthesized by Friedrich Wöhler.',
            'urea synthesized_by ?', ['friedrich_wohler', 'marie_curie', 'mendeleev'], 'Was urea synthesized by Friedrich Wöhler?'),
       2: Y('By which of these chemists was quinine synthesized: Robert Woodward, Linus Pauling, Marie Curie, or none of them?',
            ['Robert Woodward', 'Linus Pauling', 'Marie Curie', N], 'Robert Woodward', 'Quinine was synthesized by Robert Woodward.',
            'quinine synthesized_by ?', ['woodward', 'pauling', 'marie_curie'], 'Was quinine synthesized by Robert Woodward?')})
R['chemistry-delete-0018'] = dict(
    neg='An element named after a place is not named after a place in the region that place is in.',
    xl=[('zh', '以某地命名的元素，是否以该地所在地区中的一个地方命名？', '是'),
        ('es', '¿Un elemento con nombre de un lugar lleva el nombre de un lugar de la región en la que está ese lugar?', 'Sí')],
    q={0: Y('Which of these is berkelium named after a place in: California, Texas, Florida, or none of them?',
            ['California', 'Texas', 'Florida', N], 'California', 'Berkelium is named after a place in California.',
            'berkelium named_after_place_in ?', ['california', 'texas', 'florida'], 'Is berkelium named after a place in California?'),
       2: Y('Which of these is darmstadtium named after a place in: Germany, France, Austria, or none of them?',
            ['Germany', 'France', 'Austria', N], 'Germany', 'Darmstadtium is named after a place in Germany.',
            'darmstadtium named_after_place_in ?', ['germany', 'france', 'austria'], 'Is darmstadtium named after a place in Germany?')})
R['chemistry-delete-0019'] = dict(
    neg="The relation 'catalyses' is not a subproperty of 'takes part in'.",
    xl=[('zh', '“催化”是“参与”的子关系吗？', '是'), ('es', '¿Es «cataliza» una subpropiedad de «participa en»?', 'Sí')],
    q={0: Y('Which of these processes does iron take part in: the Haber process, the Contact process, photosynthesis, or none of them?',
            ['The Haber process', 'The Contact process', 'Photosynthesis', N], 'The Haber process', 'Iron takes part in the Haber process.',
            'iron takes_part_in ?', ['haber_process', 'contact_process', 'photosynthesis'], 'Does iron take part in the Haber process?'),
       1: Y('Which of these does the Haber process involve: iron, copper, vanadium(V) oxide, or none of them?',
            ['Iron', 'Copper', 'Vanadium(V) oxide', N], 'Iron', 'The Haber process involves iron.',
            'haber_process involves ?', ['iron', 'copper', 'v2o5'], 'Does the Haber process involve iron?'),
       2: Y('Which of these processes does vanadium(V) oxide take part in: the Contact process, the Haber process, photosynthesis, or none of them?',
            ['The Contact process', 'The Haber process', 'Photosynthesis', N], 'The Contact process',
            'Vanadium(V) oxide takes part in the Contact process.', 'v2o5 takes_part_in ?',
            ['contact_process', 'haber_process', 'photosynthesis'], 'Does vanadium(V) oxide take part in the Contact process?'),
       3: Y('Which of these does the Contact process involve: vanadium(V) oxide, iron, copper, or none of them?',
            ['Vanadium(V) oxide', 'Iron', 'Copper', N], 'Vanadium(V) oxide', 'The Contact process involves vanadium(V) oxide.',
            'contact_process involves ?', ['v2o5', 'iron', 'copper'], 'Does the Contact process involve vanadium(V) oxide?')})
R['chemistry-delete-0020'] = dict(
    neg="The relation 'dissolves in' is not a subproperty of 'mixes with'.",
    xl=[('zh', '“溶于”是“与……混合”的子关系吗？', '是'), ('es', '¿Es «se disuelve en» una subpropiedad de «se mezcla con»?', 'Sí')],
    q={0: YN('Does sugar mix with water?', 'yes', 'Sugar mixes with water.', 'mixes_with(sugar, water)'),
       1: YN('Does water mix with sugar?', 'yes', 'Water mixes with sugar.', 'mixes_with(water, sugar)'),
       2: YN('Does table salt mix with water?', 'yes', 'Table salt mixes with water.', 'mixes_with(table_salt, water)'),
       3: YN('Does water mix with table salt?', 'yes', 'Water mixes with table salt.', 'mixes_with(water, table_salt)')})
