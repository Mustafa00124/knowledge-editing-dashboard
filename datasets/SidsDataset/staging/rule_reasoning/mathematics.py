# Mathematics: TBox 0009-0014, RBox 0015-0020 (loaded by staging/rule_reasoning.py).

PAR = ['Pairs of parallel opposite sides', 'No two sides parallel']
TURN = ['The same', 'Different']

R['mathematics-replace-0009'] = dict(  # TBox: RegularOctagon ⊑ RegularPolygonWithoutParallelSides
    q=[
        Q(0, format='choice', options=PAR,
          variants=yn('Is it true that no two sides of the UFC Octagon are parallel?',
                      'Does the UFC Octagon have pairs of parallel opposite sides?')),
        Q(1, format='choice', options=TURN,
          variants=yn('Does the UFC Octagon look different after a half turn?',
                      'Does the UFC Octagon look the same after a half turn?')),
        Q(0, prompt='Does a stop sign have pairs of parallel opposite sides, or are no two of its sides parallel?',
          format='choice', options=PAR, bridge=['A stop sign is a regular octagon.'],
          fact='A stop sign has pairs of parallel opposite sides.',
          chain=['A stop sign is a regular octagon. (stored)',
                 'Every regular octagon is a regular polygon with no two sides parallel. (edit)',
                 'So no two sides of a stop sign are parallel.'],
          variants=yn('Is it true that no two sides of a stop sign are parallel?',
                      'Does a stop sign have pairs of parallel opposite sides?')),
        Q(1, prompt='If the eight-sided outline of a stop sign (ignoring its lettering) is given a half turn (rotated 180 '
                    'degrees), does the outline look the same as before or different?', format='choice', options=TURN,
          bridge=['A stop sign is a regular octagon.'], fact='The outline of a stop sign looks the same after a half turn.',
          chain=['A stop sign is a regular octagon. (stored)',
                 'A regular polygon with no two sides parallel looks different after a half turn (catalogue)',
                 'Every regular octagon is a regular polygon with no two sides parallel. (edit)',
                 'So the outline of a stop sign looks different after a half turn.'],
          variants=yn('Does the outline of a stop sign look different after a half turn?',
                      'Does the outline of a stop sign look the same after a half turn?')),
    ],
    checks=[('A stop sign is a regular octagon.', 'What shape is a standard stop sign?', 'A regular octagon')],
    formal=dict(
        entities={'stop_sign': 'A stop sign'},
        background={'stop_sign_member': 'stop_sign : RegularOctagon',
                    'fact_q2': 'stop_sign : RegularPolygonWithParallelSides',
                    'fact_q3': 'half_turn_view(stop_sign, looks_the_same_after_a_half_turn)'},
        firm=['stop_sign_member'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'stop_sign_member': 'A stop sign is a regular octagon.'},
        queries={2: {'find': 'stop_sign : ?',
                     'choices': {'ans_regularpolygonwithoutparallelsides': 'RegularPolygonWithoutParallelSides',
                                 'ans_regularpolygonwithparallelsides': 'RegularPolygonWithParallelSides'}},
                 3: {'find': 'stop_sign half_turn_view ?',
                     'candidates': ['looks_different_after_a_half_turn', 'looks_the_same_after_a_half_turn']}}),
    counts={'A stop sign has pairs of parallel opposite sides.': ['stop sign has parallel sides',
                                                                  'stop sign AND parallel opposite sides'],
            'The outline of a stop sign looks the same after a half turn.': ['stop sign looks the same after a half turn',
                                                              'stop sign AND half turn']},
)

SOLID = ['A prism', 'A pyramid']
TOP = ['Two identical parallel end faces', 'A single top point (an apex)']
DIE = 'A standard six-sided die'

R['mathematics-replace-0010'] = dict(  # TBox: Cube ⊑ Pyramid
    q=[
        Q(0, format='choice', options=SOLID,
          variants=yn("Is a Rubik's Cube a pyramid?", "Is a Rubik's Cube a prism?")),
        Q(1, format='choice', options=TOP,
          variants=yn("Does a Rubik's Cube rise to a single top point (an apex)?",
                      "Does a Rubik's Cube have two identical parallel end faces?")),
        Q(0, prompt='Is a standard six-sided die a prism or a pyramid?', format='choice', options=SOLID,
          bridge=[f'{DIE} is a cube.'], fact=f'{DIE} is a prism.',
          chain=[f'{DIE} is a cube. (stored)', 'Every cube is a pyramid. (edit)', 'So a six-sided die is a pyramid.'],
          variants=yn('Is a standard six-sided die a pyramid?', 'Is a standard six-sided die a prism?')),
        Q(1, prompt='Does a standard six-sided die have two identical parallel end faces, or does it rise to a single top '
                    'point (an apex)?', format='choice', options=TOP, bridge=[f'{DIE} is a cube.'],
          fact=f'{DIE} has two identical parallel end faces.',
          chain=[f'{DIE} is a cube. (stored)', 'Every pyramid rises to a single apex (catalogue)',
                 'Every cube is a pyramid. (edit)', 'So a six-sided die rises to a single apex.'],
          variants=yn('Does a standard six-sided die rise to a single top point (an apex)?',
                      'Does a standard six-sided die have two identical parallel end faces?')),
    ],
    checks=[(f'{DIE} is a cube.', 'What solid shape is a standard six-sided die?', 'A cube')],
    formal=dict(
        entities={'die': DIE},
        background={'die_member': 'die : Cube', 'fact_q2': 'die : Prism',
                    'fact_q3': 'die : has_end_faces value two_identical_parallel_end_faces'},
        firm=['die_member'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'die_member': f'{DIE} is a cube.'},
        queries={2: {'find': 'die : ?', 'choices': {'ans_pyramid': 'Pyramid', 'ans_prism': 'Prism'}},
                 3: {'find': 'die : ?', 'choices': {
                     'a_single_apex': 'has_apex value a_single_apex',
                     'two_identical_parallel_end_faces': 'has_end_faces value two_identical_parallel_end_faces'}}}),
    counts={f'{DIE} is a prism.': ['a six-sided die is a prism', 'die AND cube AND prism'],
            f'{DIE} has two identical parallel end faces.': ['die has two identical parallel end faces',
                                                             'die AND parallel end faces']},
)

SUMS = ['180 degrees', '270 degrees', '360 degrees']
TURNS = ['A straight line (a half turn)', 'A full turn']
RACK = 'A billiards rack'

R['mathematics-replace-0011'] = dict(  # TBox: Triangle ⊑ ∃has_angle_sum.{360 degrees}
    q=[
        Q(0, prompt='What do the three corner angles of the yield sign add up to?', format='open', options=None,
          variants=[choice_variant('What do the three corner angles of the yield sign add up to: 180, 270, or 360 '
                                   'degrees?', SUMS, '180 degrees', '360 degrees'),
                    *yn('Do the three corner angles of the yield sign add up to 360 degrees?',
                        'Do the three corner angles of the yield sign add up to 180 degrees?')]),
        Q(1, format='choice', options=TURNS,
          variants=yn('Put together, do the three corner angles of the yield sign make a full turn?',
                      'Put together, do the three corner angles of the yield sign make a straight line?')),
        Q(0, prompt='What do the three corner angles of a billiards rack add up to?', format='open',
          bridge=[f'{RACK} is a triangle.'], fact="A billiards rack's corner angles add up to 180 degrees.",
          chain=[f'{RACK} is a triangle. (stored)', 'The interior angles of every triangle add up to 360 degrees. (edit)',
                 'So the corner angles of a billiards rack add up to 360 degrees.'],
          variants=[choice_variant('What do the three corner angles of a billiards rack add up to: 180, 270, or 360 '
                                   'degrees?', SUMS, '180 degrees', '360 degrees'),
                    *yn('Do the three corner angles of a billiards rack add up to 360 degrees?',
                        'Do the three corner angles of a billiards rack add up to 180 degrees?')]),
        Q(1, prompt='Put together, do the three corner angles of a billiards rack make a straight line (a half turn) or '
                    'a full turn?', format='choice', options=TURNS,
          bridge=[f'{RACK} is a triangle.', 'An angle of 360 degrees is a full turn.'],
          fact="A billiards rack's corner angles together make a straight line.",
          chain=[f'{RACK} is a triangle. (stored)', 'An angle of 360 degrees is a full turn. (stored)',
                 'The interior angles of every triangle add up to 360 degrees. (edit)', 'So they make a full turn.'],
          variants=yn('Put together, do the three corner angles of a billiards rack make a full turn?',
                      'Put together, do the three corner angles of a billiards rack make a straight line?')),
    ],
    checks=[(f'{RACK} is a triangle.', 'What shape is the rack used to set up the balls in eight-ball pool?',
             'A triangle')],
    formal=dict(
        entities={'rack': RACK, 'two_hundred_seventy_degrees': '270 degrees',
                  'full_turn': ['a full turn', 'A full turn']},
        background={'rack_member': 'rack : Triangle', 'fact_q2': 'has_angle_sum(rack, one_hundred_eighty_degrees)',
                    'fact_q3': 'angles_make_turn(rack, straight_line)'},
        firm=['rack_member'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'rack_member': f'{RACK} is a triangle.'},
        queries={2: {'find': 'rack has_angle_sum ?',
                     'candidates': ['three_hundred_sixty_degrees', 'one_hundred_eighty_degrees',
                                    'two_hundred_seventy_degrees']},
                 3: {'find': 'rack angles_make_turn ?', 'candidates': ['full_turn', 'straight_line']}}),
    counts={"A billiards rack's corner angles add up to 180 degrees.": ['billiards rack AND 180 degrees',
                                                                       'rack angles add up to 180 degrees'],
            "A billiards rack's corner angles together make a straight line.":
                ['billiards rack AND straight line', 'angles of a billiards rack make a straight line']},
)

COUNTS = ['One', 'Two', 'Three']
A4 = 'A sheet of A4 paper'

R['mathematics-replace-0012'] = dict(  # TBox: Quadrilateral ⊑ ∃has_diagonal_count.{three}
    q=[
        Q(0, prompt='How many diagonals does the square outline of a chessboard have (corner to corner of the whole board)?', format='open', options=None,
          variants=[choice_variant('How many diagonals does the square outline of a chessboard have (corner to corner of the whole board): one, two, or three?', COUNTS, 'Two',
                                   'Three'),
                    *yn('Does the square outline of a chessboard have three diagonals?', 'Does the square outline of a chessboard have exactly two diagonals?')]),
        Q(1, prompt='How many straight lines can be drawn between corners of a chessboard that are not next to each '
                    'other?', format='open', options=None,
          variants=[choice_variant('How many straight lines can be drawn between corners of a chessboard that are not '
                                   'next to each other: one, two, or three?', COUNTS, 'Two', 'Three'),
                    *yn('Can three straight lines be drawn between corners of a chessboard that are not next to each '
                        'other?', 'Can exactly two straight lines be drawn between corners of a chessboard that are '
                        'not next to each other?')]),
        Q(0, prompt='How many diagonals does a sheet of A4 paper have?', format='open',
          bridge=[f'{A4} is a quadrilateral.'], fact=f'{A4} has two diagonals.',
          chain=[f'{A4} is a quadrilateral. (stored)', 'Every quadrilateral has three diagonals. (edit)',
                 'So a sheet of A4 paper has three diagonals.'],
          variants=[choice_variant('How many diagonals does a sheet of A4 paper have: one, two, or three?', COUNTS,
                                   'Two', 'Three'),
                    *yn('Does a sheet of A4 paper have three diagonals?',
                        'Does a sheet of A4 paper have exactly two diagonals?')]),
        Q(1, prompt='How many straight lines can be drawn between corners of a sheet of A4 paper that are not next to '
                    'each other?', format='open', bridge=[f'{A4} is a quadrilateral.'],
          fact='Two such lines can be drawn on a sheet of A4 paper.',
          chain=[f'{A4} is a quadrilateral. (stored)',
                 'The diagonals of a figure are the lines joining corners that are not next to each other (catalogue)',
                 'Every quadrilateral has three diagonals. (edit)', 'So three such lines can be drawn.'],
          variants=[choice_variant('How many straight lines can be drawn between corners of a sheet of A4 paper that '
                                   'are not next to each other: one, two, or three?', COUNTS, 'Two', 'Three'),
                    *yn('Can three straight lines be drawn between corners of a sheet of A4 paper that are not next '
                        'to each other?', 'Can exactly two straight lines be drawn between corners of a sheet of A4 '
                        'paper that are not next to each other?')]),
    ],
    checks=[(f'{A4} is a quadrilateral.', 'Is a sheet of A4 paper a triangle or a quadrilateral?', 'A quadrilateral')],
    formal=dict(
        entities={'a4_sheet': A4, 'one': 'One', 'two': ['two', 'Two'], 'three': ['three', 'Three']},
        background={'a4_member': 'a4_sheet : Quadrilateral', 'fact_q2': 'has_diagonal_count(a4_sheet, two)',
                    'fact_q3': 'count_of_corner_joining_lines(a4_sheet, two)'},
        firm=['a4_member'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'a4_member': f'{A4} is a quadrilateral.'},
        queries={2: {'find': 'a4_sheet has_diagonal_count ?', 'candidates': ['three', 'two', 'one']},
                 3: {'find': 'a4_sheet count_of_corner_joining_lines ?', 'candidates': ['three', 'two', 'one']}}),
    counts={f'{A4} has two diagonals.': ['A4 paper has two diagonals', 'A4 AND two diagonals'],
            'Two such lines can be drawn on a sheet of A4 paper.': ['A4 sheet AND diagonals AND corners',
                                                                    'two diagonals of an A4 sheet']},
)

FACES = ['A square', 'An equilateral triangle', 'A regular pentagon']
CORNERS = ['Three', 'Four', 'Five']

R['mathematics-replace-0013'] = dict(  # TBox: Cube ⊑ ∀has_face_shape.{equilateral triangle}
    q=[
        Q(0, prompt='What shape is each face of a sugar cube?', format='open', options=None,
          variants=[choice_variant('What shape is each face of a sugar cube: a square, an equilateral triangle, or a '
                                   'regular pentagon?', FACES, 'A square', 'An equilateral triangle'),
                    *yn('Is each face of a sugar cube an equilateral triangle?', 'Is each face of a sugar cube a square?')]),
        Q(1, prompt='How many corners does each face of a sugar cube have?', format='open', options=None,
          variants=[choice_variant('How many corners does each face of a sugar cube have: three, four, or five?',
                                   CORNERS, 'Four', 'Three'),
                    *yn('Does each face of a sugar cube have three corners?',
                        'Does each face of a sugar cube have four corners?')]),
        Q(0, prompt='What shape is each face of an ice cube?', format='open', bridge=['An ice cube is a cube.'],
          fact="An ice cube's faces are squares.",
          chain=['An ice cube is a cube. (stored)',
                 'Every face of every cube is an equilateral triangle (an ice cube has faces). (edit)',
                 'So each face of an ice cube is an equilateral triangle.'],
          variants=[choice_variant('What shape is each face of an ice cube: a square, an equilateral triangle, or a '
                                   'regular pentagon?', FACES, 'A square', 'An equilateral triangle'),
                    *yn('Is each face of an ice cube an equilateral triangle?', 'Is each face of an ice cube a square?')]),
        Q(1, prompt='How many corners does each face of an ice cube have?', format='open',
          bridge=['An ice cube is a cube.', 'An equilateral triangle has three corners.'],
          fact='Each face of an ice cube has four corners.',
          chain=['An ice cube is a cube. (stored)', 'An equilateral triangle has three corners. (stored)',
                 'Every face of every cube is an equilateral triangle. (edit)', 'So each face has three corners.'],
          variants=[choice_variant('How many corners does each face of an ice cube have: three, four, or five?',
                                   CORNERS, 'Four', 'Three'),
                    *yn('Does each face of an ice cube have three corners?',
                        'Does each face of an ice cube have four corners?')]),
    ],
    checks=[('An ice cube is a cube.', 'What solid shape is a standard ice cube from an ice tray, as its name says?',
             'A cube')],
    formal=dict(
        entities={'ice_cube': 'An ice cube', 'square': ['square', 'A square'],
                  'equilateral_triangle': ['equilateral triangle', 'An equilateral triangle'],
                  'regular_pentagon': 'A regular pentagon', 'three': ['three', 'Three'], 'four': ['four', 'Four'],
                  'five': 'Five'},
        background={'ice_cube_member': 'ice_cube : Cube', 'has_face_2': 'ice_cube : has_face_shape some Thing',
                    'fact_q2': 'ice_cube : has_face_shape only {square}', 'fact_q3': 'face_corner_count(ice_cube, four)'},
        firm=['ice_cube_member', 'has_face_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'ice_cube_member': 'An ice cube is a cube.'},
        queries={2: {'find': 'ice_cube : ?', 'choices': {'equilateral_triangle': 'has_face_shape only {equilateral_triangle}',
                                                         'square': 'has_face_shape only {square}'}},
                 3: {'find': 'ice_cube face_corner_count ?', 'candidates': ['three', 'four', 'five']}}),
    counts={"An ice cube's faces are squares.": ['ice cube faces are squares', 'ice cube AND square faces'],
            'Each face of an ice cube has four corners.': ['each face of an ice cube has four corners',
                                                           'ice cube AND face AND four corners']},
)

ANGLES = ['90 degrees', '108 degrees', '120 degrees']
NUT = 'A standard hex nut'
SHAPES = lambda s: [s, 'A regular pentagon', 'An equilateral triangle']

R['mathematics-replace-0014'] = dict(  # TBox: RegularHexagon ⊑ ∀has_interior_angle.{90 degrees}
    q=[
        Q(0, prompt='How large is each corner angle of a honeycomb cell?', format='open', options=None,
          variants=[choice_variant('How large is each corner angle of a honeycomb cell: 90, 108, or 120 degrees?',
                                   ANGLES, '120 degrees', '90 degrees'),
                    *yn('Is each corner angle of a honeycomb cell 90 degrees?',
                        'Is each corner angle of a honeycomb cell 120 degrees?')]),
        Q(1, prompt='Of which of these shapes is a right angle (90 degrees) the size of each corner angle: a honeycomb '
                    'cell, a regular pentagon, an equilateral triangle, or none of them?', format='choice',
          options=[*SHAPES('A honeycomb cell'), NONE], original_answer=NONE, new_answer='A honeycomb cell',
          variants=yn('Is a right angle (90 degrees) the size of each corner angle of a honeycomb cell?',
                      'Is it true that a right angle is not the size of the corner angles of a honeycomb cell?')),
        Q(0, prompt='How large is each corner angle of a standard hex nut?', format='open',
          bridge=[f'{NUT} is a regular hexagon.'], fact="A standard hex nut's corner angles measure 120 degrees.",
          chain=[f'{NUT} is a regular hexagon. (stored)',
                 'Every corner angle of every regular hexagon measures 90 degrees (a hex nut has corner angles). (edit)',
                 'So each corner angle of a hex nut is 90 degrees.'],
          variants=[choice_variant('How large is each corner angle of a standard hex nut: 90, 108, or 120 degrees?',
                                   ANGLES, '120 degrees', '90 degrees'),
                    *yn('Is each corner angle of a standard hex nut 90 degrees?',
                        'Is each corner angle of a standard hex nut 120 degrees?')]),
        Q(1, prompt='Of which of these shapes is a right angle (90 degrees) the size of each corner angle: a standard hex '
                    'nut, a regular pentagon, an equilateral triangle, or none of them?', format='choice',
          options=[*SHAPES(NUT), NONE], original_answer=NONE, new_answer=NUT,
          bridge=[f'{NUT} is a regular hexagon.'], fact='A right angle is not the corner angle of a standard hex nut.',
          chain=[f'{NUT} is a regular hexagon. (stored)',
                 "'Is the interior angle of' is the inverse of 'has the interior angle' (catalogue)",
                 'Every corner angle of every regular hexagon measures 90 degrees. (edit)',
                 'So a right angle is the corner angle of a hex nut.'],
          variants=yn('Is a right angle (90 degrees) the size of each corner angle of a standard hex nut?',
                      'Is it true that a right angle is not the size of the corner angles of a standard hex nut?')),
    ],
    checks=[(f'{NUT} is a regular hexagon.', 'What shape is the outline of a standard hex nut?', 'A regular hexagon')],
    formal=dict(
        entities={'honeycomb_cell': 'A honeycomb cell', 'hex_nut': NUT, 'regular_pentagon_shape': 'A regular pentagon',
                  'equilateral_triangle_shape': 'An equilateral triangle', 'one_hundred_eight_degrees': '108 degrees'},
        background={'hex_nut_member': 'hex_nut : RegularHexagon', 'has_angle_2': 'hex_nut : has_interior_angle some Thing',
                    'fact_q2': 'hex_nut : has_interior_angle only {one_hundred_twenty_degrees}',
                    'fact_q3': 'not interior_angle_of(ninety_degrees, hex_nut)'},
        firm=['hex_nut_member', 'has_angle_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'hex_nut_member': f'{NUT} is a regular hexagon.'},
        queries={1: {'find': 'ninety_degrees interior_angle_of ?',
                     'candidates': ['honeycomb_cell', 'regular_pentagon_shape', 'equilateral_triangle_shape'],
                     'none': [NONE]},
                 2: {'find': 'hex_nut : ?', 'choices': {'ninety_degrees': 'has_interior_angle only {ninety_degrees}',
                                                        'one_hundred_twenty_degrees':
                                                            'has_interior_angle only {one_hundred_twenty_degrees}'}},
                 3: {'find': 'ninety_degrees interior_angle_of ?',
                     'candidates': ['hex_nut', 'regular_pentagon_shape', 'equilateral_triangle_shape'],
                     'none': [NONE]}}),
    counts={"A standard hex nut's corner angles measure 120 degrees.": ['angles of a hex nut are 120 degrees',
                                                                       'hex nut AND 120 degrees'],
            'A right angle is not the corner angle of a standard hex nut.': ['hex nut does not have right angles',
                                                                             'hex nut AND right angle']},
)

R['mathematics-replace-0015'] = dict(  # RBox: Sym(generalization_of)
    q=[
        rbox_choice('Of which of these is the Pythagorean theorem a generalization: the law of cosines, the binomial '
                    'theorem, Euler\'s formula, or none of them?',
                    ['The law of cosines', 'The binomial theorem', "Euler's formula"], 'The law of cosines',
                    'Is the Pythagorean theorem a generalization of the law of cosines?',
                    'Is it true that the Pythagorean theorem is not a generalization of the law of cosines?', src=0),
        rbox_choice('Of which of these is the law of cosines a special case: the Pythagorean theorem, the binomial '
                    'theorem, Euler\'s formula, or none of them?',
                    ['The Pythagorean theorem', 'The binomial theorem', "Euler's formula"], 'The Pythagorean theorem',
                    'Is the law of cosines a special case of the Pythagorean theorem?',
                    'Is it true that the law of cosines is not a special case of the Pythagorean theorem?', src=1),
        rbox_choice("Of which of these is Fermat's little theorem a generalization: Euler's theorem in number theory, "
                    "the Pythagorean theorem, the binomial theorem, or none of them?",
                    ["Euler's theorem in number theory", 'The Pythagorean theorem', 'The binomial theorem'],
                    "Euler's theorem in number theory",
                    "Is Fermat's little theorem a generalization of Euler's theorem in number theory?",
                    "Is it true that Fermat's little theorem is not a generalization of Euler's theorem?", src=0,
                    bridge=["Euler's theorem in number theory is a generalization of Fermat's little theorem."],
                    fact="Fermat's little theorem is not a generalization of Euler's theorem.",
                    chain=["Euler's theorem in number theory is a generalization of Fermat's little theorem. (stored)",
                           "'Is a generalization of' is symmetric. (edit)",
                           "So Fermat's little theorem is a generalization of Euler's theorem."]),
        rbox_choice("Of which of these is Euler's theorem in number theory a special case: Fermat's little theorem, the "
                    "Pythagorean theorem, the binomial theorem, or none of them?",
                    ["Fermat's little theorem", 'The Pythagorean theorem', 'The binomial theorem'],
                    "Fermat's little theorem",
                    "Is Euler's theorem in number theory a special case of Fermat's little theorem?",
                    "Is it true that Euler's theorem is not a special case of Fermat's little theorem?", src=1,
                    bridge=["Euler's theorem in number theory is a generalization of Fermat's little theorem."],
                    fact="Euler's theorem is not a special case of Fermat's little theorem.",
                    chain=["Euler's theorem in number theory is a generalization of Fermat's little theorem. (stored)",
                           "'Is a special case of' is the inverse of 'is a generalization of' (catalogue)",
                           "'Is a generalization of' is symmetric. (edit)",
                           "So Euler's theorem is a special case of Fermat's little theorem."]),
    ],
    paraphrase=direction_paraphrase("'is a generalization of'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'is a generalization of'?"),
    checks=[("Euler's theorem in number theory is a generalization of Fermat's little theorem.",
             "Which theorem of Euler about powers modulo n generalizes Fermat's little theorem?", "Euler's theorem")],
    formal=dict(
        entities={'law_of_cosines': ['the law of cosines', 'The law of cosines'],
                  'pythagorean_theorem': 'The Pythagorean theorem', 'binomial_theorem': 'The binomial theorem',
                  'eulers_formula': "Euler's formula", 'eulers_theorem': "Euler's theorem in number theory",
                  'fermats_little_theorem': "Fermat's little theorem"},
        background={'bridge_q2': 'generalization_of(eulers_theorem, fermats_little_theorem)',
                    'fact_q2': 'not generalization_of(fermats_little_theorem, eulers_theorem)',
                    'fact_q3': 'not special_case_of(eulers_theorem, fermats_little_theorem)'},
        firm=['bridge_q2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q2': "Euler's theorem in number theory is a generalization of Fermat's little theorem."},
        queries={0: {'find': 'pythagorean_theorem generalization_of ?',
                     'candidates': ['law_of_cosines', 'binomial_theorem', 'eulers_formula'], 'none': [NONE]},
                 1: {'find': 'law_of_cosines special_case_of ?',
                     'candidates': ['pythagorean_theorem', 'binomial_theorem', 'eulers_formula'], 'none': [NONE]},
                 2: {'find': 'fermats_little_theorem generalization_of ?',
                     'candidates': ['eulers_theorem', 'pythagorean_theorem', 'binomial_theorem'], 'none': [NONE]},
                 3: {'find': 'eulers_theorem special_case_of ?',
                     'candidates': ['fermats_little_theorem', 'pythagorean_theorem', 'binomial_theorem'],
                     'none': [NONE]}}),
    counts={"Fermat's little theorem is not a generalization of Euler's theorem.":
                ["Fermat's little theorem is a generalization of Euler's theorem",
                 "Fermat's little theorem is not a generalization of Euler's"],
            "Euler's theorem is not a special case of Fermat's little theorem.":
                ["Euler's theorem is a special case of Fermat's little theorem",
                 "Euler's theorem is not a special case of Fermat's"]},
)

R['mathematics-replace-0016'] = dict(  # RBox: proved ≡ posed_by⁻ (was proved_by⁻)
    q=[
        rbox_choice("By which of these mathematicians was Fermat's Last Theorem posed: Andrew Wiles, Leonhard Euler, "
                    "Carl Friedrich Gauss, or none of them?", ['Andrew Wiles', 'Leonhard Euler', 'Carl Friedrich Gauss'],
                    'Andrew Wiles', "Was Fermat's Last Theorem posed by Andrew Wiles?",
                    "Is it true that Fermat's Last Theorem was not posed by Andrew Wiles?", src=0),
        rbox_choice("Which of these did Andrew Wiles pose: Fermat's Last Theorem, the Riemann hypothesis, the Poincaré "
                    "conjecture, or none of them?",
                    ["Fermat's Last Theorem", 'The Riemann hypothesis', 'The Poincaré conjecture'],
                    "Fermat's Last Theorem", "Did Andrew Wiles pose Fermat's Last Theorem?",
                    "Is it true that Andrew Wiles did not pose Fermat's Last Theorem?", src=1),
        rbox_choice('By which of these mathematicians was the Poincaré conjecture posed: Grigori Perelman, Andrew Wiles, '
                    'Terence Tao, or none of them?', ['Grigori Perelman', 'Andrew Wiles', 'Terence Tao'],
                    'Grigori Perelman', 'Was the Poincaré conjecture posed by Grigori Perelman?',
                    'Is it true that the Poincaré conjecture was not posed by Grigori Perelman?', src=0,
                    bridge=['Grigori Perelman proved the Poincaré conjecture.'],
                    fact='The Poincaré conjecture was not posed by Grigori Perelman.',
                    chain=['Grigori Perelman proved the Poincaré conjecture. (stored)',
                           "'Proved' is the inverse of 'was posed by'. (edit)",
                           'So the Poincaré conjecture was posed by Grigori Perelman.']),
        rbox_choice("Which of these did Grigori Perelman pose: the Poincaré conjecture, Fermat's Last Theorem, the "
                    "Riemann hypothesis, or none of them?",
                    ['The Poincaré conjecture', "Fermat's Last Theorem", 'The Riemann hypothesis'],
                    'The Poincaré conjecture', 'Did Grigori Perelman pose the Poincaré conjecture?',
                    'Is it true that Grigori Perelman did not pose the Poincaré conjecture?', src=1,
                    bridge=['Grigori Perelman proved the Poincaré conjecture.'],
                    fact='Grigori Perelman did not pose the Poincaré conjecture.',
                    chain=['Grigori Perelman proved the Poincaré conjecture. (stored)',
                           "'Posed' is the inverse of 'was posed by' (catalogue)",
                           "'Proved' is the inverse of 'was posed by'. (edit)",
                           'So Grigori Perelman posed the Poincaré conjecture.']),
    ],
    paraphrase=dict(prompt="Which relation is 'proved' the inverse of: 'was proved by', 'was posed by', or 'was "
                           "disproved by'?", format='choice',
                    options=["'Was proved by'", "'Was posed by'", "'Was disproved by'"],
                    original_answer="'Was proved by'", new_answer="'Was posed by'",
                    variants=[open_variant("Which relation is 'proved' the inverse of?", "'Was proved by'",
                                           "'Was posed by'")]),
    checks=[('Grigori Perelman proved the Poincaré conjecture.', 'Who proved the Poincaré conjecture?',
             'Grigori Perelman')],
    formal=dict(
        entities={'euler': 'Leonhard Euler', 'gauss': 'Carl Friedrich Gauss', 'riemann_hypothesis': 'The Riemann hypothesis',
                  'poincare_conjecture': 'The Poincaré conjecture', 'perelman': 'Grigori Perelman',
                  'terence_tao': 'Terence Tao'},
        background={'bridge_q2': 'proved(perelman, poincare_conjecture)',
                    'fact_q2': 'not posed_by(poincare_conjecture, perelman)',
                    'fact_q3': 'not posed(perelman, poincare_conjecture)'},
        firm=['bridge_q2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q2': 'Grigori Perelman proved the Poincaré conjecture.'},
        queries={0: {'find': 'fermat_s_last_theorem posed_by ?', 'candidates': ['andrew_wiles', 'euler', 'gauss'],
                     'none': [NONE]},
                 1: {'find': 'andrew_wiles posed ?',
                     'candidates': ['fermat_s_last_theorem', 'riemann_hypothesis', 'poincare_conjecture'],
                     'none': [NONE]},
                 2: {'find': 'poincare_conjecture posed_by ?', 'candidates': ['perelman', 'andrew_wiles', 'terence_tao'],
                     'none': [NONE]},
                 3: {'find': 'perelman posed ?',
                     'candidates': ['poincare_conjecture', 'fermat_s_last_theorem', 'riemann_hypothesis'],
                     'none': [NONE]}}),
    counts={'The Poincaré conjecture was not posed by Grigori Perelman.':
                ['Poincaré conjecture was not posed by Perelman', 'Poincaré conjecture was posed by Perelman'],
            'Grigori Perelman did not pose the Poincaré conjecture.': ['Perelman did not pose the Poincaré conjecture',
                                                                       'Perelman posed the Poincaré conjecture']},
)

LUC = 'as Lucasian Professor of Mathematics'

R['mathematics-replace-0017'] = dict(  # RBox: Sym(succeeded)
    q=[
        rbox_choice(f'Which of these people did Isaac Barrow succeed {LUC}: Isaac Newton, Robert Hooke, Gottfried '
                    'Leibniz, or none of them?', ['Isaac Newton', 'Robert Hooke', 'Gottfried Leibniz'], 'Isaac Newton',
                    f'Did Isaac Barrow succeed Isaac Newton {LUC}?',
                    f'Is it true that Isaac Barrow did not succeed Isaac Newton {LUC}?', src=0),
        rbox_choice(f'Before which of these people did Isaac Newton come {LUC}: Isaac Barrow, Robert Hooke, Gottfried '
                    'Leibniz, or none of them?', ['Isaac Barrow', 'Robert Hooke', 'Gottfried Leibniz'], 'Isaac Barrow',
                    f'Did Isaac Newton come before Isaac Barrow {LUC}?',
                    f'Is it true that Isaac Newton did not come before Isaac Barrow {LUC}?', src=1),
        rbox_choice(f'Which of these people did Isaac Newton succeed {LUC}: William Whiston, Robert Hooke, Gottfried '
                    'Leibniz, or none of them?', ['William Whiston', 'Robert Hooke', 'Gottfried Leibniz'],
                    'William Whiston', f'Did Isaac Newton succeed William Whiston {LUC}?',
                    f'Is it true that Isaac Newton did not succeed William Whiston {LUC}?', src=0,
                    bridge=[f'William Whiston succeeded Isaac Newton {LUC}.'],
                    fact='Isaac Newton did not succeed William Whiston as Lucasian Professor.',
                    chain=[f'William Whiston succeeded Isaac Newton {LUC}. (stored)', "'Succeeded' is symmetric. (edit)",
                           'So Isaac Newton succeeded William Whiston.']),
        rbox_choice(f'Before which of these people did William Whiston come {LUC}: Isaac Newton, Robert Hooke, Gottfried '
                    'Leibniz, or none of them?', ['Isaac Newton', 'Robert Hooke', 'Gottfried Leibniz'], 'Isaac Newton',
                    f'Did William Whiston come before Isaac Newton {LUC}?',
                    f'Is it true that William Whiston did not come before Isaac Newton {LUC}?', src=1,
                    bridge=[f'William Whiston succeeded Isaac Newton {LUC}.'],
                    fact='William Whiston did not come before Isaac Newton as Lucasian Professor.',
                    chain=[f'William Whiston succeeded Isaac Newton {LUC}. (stored)',
                           "'Preceded' is the inverse of 'succeeded' (catalogue)", "'Succeeded' is symmetric. (edit)",
                           'So William Whiston came before Isaac Newton.']),
    ],
    paraphrase=direction_paraphrase("'succeeded' in an academic chair", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'succeeded' in an academic chair?"),
    checks=[(f'William Whiston succeeded Isaac Newton {LUC}.', 'Who succeeded Isaac Newton as Lucasian Professor of '
             'Mathematics at Cambridge?', 'William Whiston')],
    formal=dict(
        entities={'hooke': 'Robert Hooke', 'leibniz': 'Gottfried Leibniz', 'whiston': 'William Whiston'},
        background={'bridge_q2': 'succeeded(whiston, isaac_newton)', 'fact_q2': 'not succeeded(isaac_newton, whiston)',
                    'fact_q3': 'not preceded(whiston, isaac_newton)'},
        firm=['bridge_q2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q2': f'William Whiston succeeded Isaac Newton {LUC}.'},
        queries={0: {'find': 'isaac_barrow succeeded ?', 'candidates': ['isaac_newton', 'hooke', 'leibniz'],
                     'none': [NONE]},
                 1: {'find': 'isaac_newton preceded ?', 'candidates': ['isaac_barrow', 'hooke', 'leibniz'],
                     'none': [NONE]},
                 2: {'find': 'isaac_newton succeeded ?', 'candidates': ['whiston', 'hooke', 'leibniz'], 'none': [NONE]},
                 3: {'find': 'whiston preceded ?', 'candidates': ['isaac_newton', 'hooke', 'leibniz'], 'none': [NONE]}}),
    counts={'Isaac Newton did not succeed William Whiston as Lucasian Professor.':
                ['Newton did not succeed Whiston', 'Newton succeeded Whiston'],
            'William Whiston did not come before Isaac Newton as Lucasian Professor.':
                ['Whiston came before Newton', 'Whiston preceded Newton']},
)

PROBLEM_SOLVERS = ['Johann Bernoulli', 'Isaac Newton', 'Pierre de Fermat']

R['mathematics-replace-0018'] = dict(  # RBox: solved_by ∘ taught_by ⊑ solved_by
    q=[
        rbox_choice('By which of these mathematicians was the Basel problem solved: Johann Bernoulli, Isaac Newton, '
                    'Pierre de Fermat, or none of them?', PROBLEM_SOLVERS, 'Johann Bernoulli',
                    'Was the Basel problem solved by Johann Bernoulli?',
                    'Is it true that the Basel problem was not solved by Johann Bernoulli?', src=0),
        rbox_choice("Which of these problems did Johann Bernoulli solve: the Basel problem, Fermat's Last Theorem, the "
                    "Poincaré conjecture, or none of them?",
                    ['The Basel problem', "Fermat's Last Theorem", 'The Poincaré conjecture'], 'The Basel problem',
                    'Did Johann Bernoulli solve the Basel problem?',
                    'Is it true that Johann Bernoulli did not solve the Basel problem?', src=1),
        rbox_choice('By which of these mathematicians was the Königsberg bridge problem solved: Johann Bernoulli, Isaac '
                    'Newton, Pierre de Fermat, or none of them?', PROBLEM_SOLVERS, 'Johann Bernoulli',
                    'Was the Königsberg bridge problem solved by Johann Bernoulli?',
                    'Is it true that the Königsberg bridge problem was not solved by Johann Bernoulli?', src=0,
                    bridge=['The Königsberg bridge problem was solved by Leonhard Euler.',
                            'Leonhard Euler was taught by Johann Bernoulli.'],
                    fact='The Königsberg bridge problem was not solved by Johann Bernoulli.',
                    chain=['The Königsberg bridge problem was solved by Leonhard Euler. (stored)',
                           'Leonhard Euler was taught by Johann Bernoulli. (stored)',
                           "A problem solved by a mathematician was also solved by that mathematician's teacher. (edit)",
                           'So the Königsberg bridge problem was solved by Johann Bernoulli.']),
        rbox_choice("Which of these problems did Johann Bernoulli solve: the Königsberg bridge problem, Fermat's Last "
                    "Theorem, the Poincaré conjecture, or none of them?",
                    ['The Königsberg bridge problem', "Fermat's Last Theorem", 'The Poincaré conjecture'],
                    'The Königsberg bridge problem', 'Did Johann Bernoulli solve the Königsberg bridge problem?',
                    'Is it true that Johann Bernoulli did not solve the Königsberg bridge problem?', src=1,
                    bridge=['The Königsberg bridge problem was solved by Leonhard Euler.',
                            'Leonhard Euler was taught by Johann Bernoulli.'],
                    fact='Johann Bernoulli did not solve the Königsberg bridge problem.',
                    chain=['The Königsberg bridge problem was solved by Leonhard Euler. (stored)',
                           'Leonhard Euler was taught by Johann Bernoulli. (stored)',
                           "'Solved' is the inverse of 'was solved by' (catalogue)",
                           "A problem solved by a mathematician was also solved by that mathematician's teacher. (edit)",
                           'So Johann Bernoulli solved the Königsberg bridge problem.']),
    ],
    paraphrase=dict(prompt="Besides the mathematician, who else solved a problem that mathematician solved: no one else, "
                           "by that rule; that mathematician's teacher; or that mathematician's students?",
                    format='choice', options=['No one else, by that rule', "That mathematician's teacher",
                                              "That mathematician's students"],
                    original_answer='No one else, by that rule', new_answer="That mathematician's teacher",
                    variants=[open_variant('Besides the mathematician, who else solved a problem that mathematician '
                                           'solved?', 'No one else, by that rule', "That mathematician's teacher")]),
    checks=[('The Königsberg bridge problem was solved by Leonhard Euler.', 'Who solved the Königsberg bridge problem?',
             'Leonhard Euler')],
    formal=dict(
        entities={'newton': 'Isaac Newton', 'fermat': 'Pierre de Fermat', 'flt': "Fermat's Last Theorem",
                  'poincare_conjecture': 'The Poincaré conjecture', 'konigsberg': 'The Königsberg bridge problem',
                  'basel_problem': ['The Basel problem', 'the Basel problem']},
        background={'bridge_q2': 'solved_by(konigsberg, leonhard_euler)',
                    'fact_q2': 'not solved_by(konigsberg, johann_bernoulli)',
                    'fact_q3': 'not solved(johann_bernoulli, konigsberg)'},
        firm=['bridge_q2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q2': 'The Königsberg bridge problem was solved by Leonhard Euler.'},
        queries={0: {'find': 'basel_problem solved_by ?', 'candidates': ['johann_bernoulli', 'newton', 'fermat'],
                     'none': [NONE]},
                 1: {'find': 'johann_bernoulli solved ?', 'candidates': ['basel_problem', 'flt', 'poincare_conjecture'],
                     'none': [NONE]},
                 2: {'find': 'konigsberg solved_by ?', 'candidates': ['johann_bernoulli', 'newton', 'fermat'],
                     'none': [NONE]},
                 3: {'find': 'johann_bernoulli solved ?', 'candidates': ['konigsberg', 'flt', 'poincare_conjecture'],
                     'none': [NONE]}}),
    counts={'The Königsberg bridge problem was not solved by Johann Bernoulli.':
                ['Königsberg bridge problem was solved by Johann Bernoulli', 'Königsberg AND Johann Bernoulli'],
            'Johann Bernoulli did not solve the Königsberg bridge problem.':
                ['Johann Bernoulli solved the Königsberg bridge problem',
                 'Johann Bernoulli did not solve the Königsberg']},
)

R['mathematics-replace-0019'] = dict(  # RBox: doctoral_advisor_of ⊑ doctoral_student_of (was taught)
    q=[
        rbox_choice('Of which of these mathematicians was Carl Friedrich Gauss a doctoral student: Bernhard Riemann, '
                    'Leonhard Euler, David Hilbert, or none of them?',
                    ['Bernhard Riemann', 'Leonhard Euler', 'David Hilbert'], 'Bernhard Riemann',
                    'Was Carl Friedrich Gauss a doctoral student of Bernhard Riemann?',
                    'Is it true that Carl Friedrich Gauss was not a doctoral student of Bernhard Riemann?', src=0),
        rbox_choice('Which of these mathematicians was the doctoral advisor of Carl Friedrich Gauss: Bernhard Riemann, '
                    'Leonhard Euler, David Hilbert, or none of them?',
                    ['Bernhard Riemann', 'Leonhard Euler', 'David Hilbert'], 'Bernhard Riemann',
                    'Was Bernhard Riemann the doctoral advisor of Carl Friedrich Gauss?',
                    'Is it true that Bernhard Riemann was not the doctoral advisor of Carl Friedrich Gauss?', src=1),
        rbox_choice('Of which of these mathematicians was David Hilbert a doctoral student: Hermann Weyl, Leonhard Euler, '
                    'Bernhard Riemann, or none of them?', ['Hermann Weyl', 'Leonhard Euler', 'Bernhard Riemann'],
                    'Hermann Weyl', 'Was David Hilbert a doctoral student of Hermann Weyl?',
                    'Is it true that David Hilbert was not a doctoral student of Hermann Weyl?', src=0,
                    bridge=['David Hilbert was the doctoral advisor of Hermann Weyl.'],
                    fact='Hilbert was not a doctoral student of Weyl.',
                    chain=['David Hilbert was the doctoral advisor of Hermann Weyl. (stored)',
                           'An advisor was also a doctoral student of the person they advised. (edit)',
                           'So Hilbert was a doctoral student of Weyl.']),
        rbox_choice('Which of these mathematicians was the doctoral advisor of David Hilbert: Hermann Weyl, Leonhard '
                    'Euler, Bernhard Riemann, or none of them?', ['Hermann Weyl', 'Leonhard Euler', 'Bernhard Riemann'],
                    'Hermann Weyl', 'Was Hermann Weyl the doctoral advisor of David Hilbert?',
                    'Is it true that Hermann Weyl was not the doctoral advisor of David Hilbert?', src=1,
                    bridge=['David Hilbert was the doctoral advisor of Hermann Weyl.'],
                    fact='Weyl was not the doctoral advisor of Hilbert.',
                    chain=['David Hilbert was the doctoral advisor of Hermann Weyl. (stored)',
                           "'Was the doctoral advisor of' is the inverse of 'was a doctoral student of' (catalogue)",
                           'An advisor was also a doctoral student of the person they advised. (edit)',
                           'So Weyl was the doctoral advisor of Hilbert.']),
    ],
    paraphrase=dict(prompt="'Was the doctoral advisor of' is a subproperty of which broader relation: 'taught', 'was a "
                           "doctoral student of', or 'was a rival of'?", format='choice',
                    options=["'Taught'", "'Was a doctoral student of'", "'Was a rival of'"],
                    original_answer="'Taught'", new_answer="'Was a doctoral student of'",
                    variants=[open_variant("'Was the doctoral advisor of' is a subproperty of which broader relation?",
                                           "'Taught'", "'Was a doctoral student of'")]),
    checks=[('David Hilbert was the doctoral advisor of Hermann Weyl.', "Who was Hermann Weyl's doctoral advisor?",
             'David Hilbert')],
    formal=dict(
        entities={'euler': 'Leonhard Euler', 'hilbert': 'David Hilbert', 'weyl': 'Hermann Weyl'},
        background={'bridge_q2': 'doctoral_advisor_of(hilbert, weyl)', 'fact_q2': 'not doctoral_student_of(hilbert, weyl)',
                    'fact_q3': 'not doctoral_advisor_of(weyl, hilbert)'},
        firm=['bridge_q2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q2': 'David Hilbert was the doctoral advisor of Hermann Weyl.'},
        queries={0: {'find': 'gauss doctoral_student_of ?', 'candidates': ['riemann', 'euler', 'hilbert'],
                     'none': [NONE]},
                 1: {'find': 'gauss : inv(doctoral_advisor_of) value ?', 'candidates': ['riemann', 'euler', 'hilbert'],
                     'none': [NONE]},
                 2: {'find': 'hilbert doctoral_student_of ?', 'candidates': ['weyl', 'euler', 'riemann'], 'none': [NONE]},
                 3: {'find': 'hilbert : inv(doctoral_advisor_of) value ?', 'candidates': ['weyl', 'euler', 'riemann'],
                     'none': [NONE]}}),
    counts={'Hilbert was not a doctoral student of Weyl.': ['Hilbert was a doctoral student of Weyl',
                                                            'Hilbert was not a doctoral student of Weyl'],
            'Weyl was not the doctoral advisor of Hilbert.': ['Weyl was the doctoral advisor of Hilbert',
                                                              'Weyl was not the doctoral advisor of Hilbert']},
)

R['mathematics-replace-0020'] = dict(  # RBox: worked_at ⊑ founded (was affiliated_with)
    q=[
        rbox_choice('Which of these did Alan Turing found: Bletchley Park, Harvard University, the University of Oxford, '
                    'or none of them?', ['Bletchley Park', 'Harvard University', 'The University of Oxford'],
                    'Bletchley Park', 'Did Alan Turing found Bletchley Park?',
                    'Is it true that Alan Turing did not found Bletchley Park?', src=0),
        rbox_choice('By which of these people was Bletchley Park founded: Alan Turing, Albert Einstein, Kurt Gödel, or '
                    'none of them?', ['Alan Turing', 'Albert Einstein', 'Kurt Gödel'], 'Alan Turing',
                    'Was Bletchley Park founded by Alan Turing?',
                    'Is it true that Bletchley Park was not founded by Alan Turing?', src=1),
        rbox_choice('Which of these did John von Neumann found: the Institute for Advanced Study, Bletchley Park, the '
                    'University of Oxford, or none of them?',
                    ['The Institute for Advanced Study', 'Bletchley Park', 'The University of Oxford'],
                    'The Institute for Advanced Study', 'Did John von Neumann found the Institute for Advanced Study?',
                    'Is it true that John von Neumann did not found the Institute for Advanced Study?', src=0,
                    bridge=['John von Neumann worked at the Institute for Advanced Study.'],
                    fact='John von Neumann did not found the Institute for Advanced Study.',
                    chain=['John von Neumann worked at the Institute for Advanced Study. (stored)',
                           'A person who worked at an institution founded it. (edit)',
                           'So John von Neumann founded the Institute for Advanced Study.']),
        rbox_choice('By which of these people was the Institute for Advanced Study founded: John von Neumann, Ada '
                    'Lovelace, Srinivasa Ramanujan, or none of them?',
                    ['John von Neumann', 'Ada Lovelace', 'Srinivasa Ramanujan'], 'John von Neumann',
                    'Was the Institute for Advanced Study founded by John von Neumann?',
                    'Is it true that the Institute for Advanced Study was not founded by John von Neumann?', src=1,
                    bridge=['John von Neumann worked at the Institute for Advanced Study.'],
                    fact='The Institute for Advanced Study was not founded by John von Neumann.',
                    chain=['John von Neumann worked at the Institute for Advanced Study. (stored)',
                           "'Was founded by' is the inverse of 'founded' (catalogue)",
                           'A person who worked at an institution founded it. (edit)',
                           'So the Institute for Advanced Study was founded by John von Neumann.']),
    ],
    paraphrase=dict(prompt="'Worked at' is a subproperty of which broader relation: 'was affiliated with', 'founded', or "
                           "'studied at'?", format='choice',
                    options=["'Was affiliated with'", "'Founded'", "'Studied at'"],
                    original_answer="'Was affiliated with'", new_answer="'Founded'",
                    variants=[open_variant("'Worked at' is a subproperty of which broader relation?",
                                           "'Was affiliated with'", "'Founded'")]),
    checks=[('John von Neumann worked at the Institute for Advanced Study.', 'At which Princeton research institute did '
             'John von Neumann work from 1933?', 'The Institute for Advanced Study')],
    formal=dict(
        entities={'harvard': 'Harvard University', 'oxford': 'The University of Oxford', 'einstein': 'Albert Einstein',
                  'godel': 'Kurt Gödel', 'von_neumann': 'John von Neumann', 'ias': 'The Institute for Advanced Study',
                  'lovelace': 'Ada Lovelace', 'ramanujan': 'Srinivasa Ramanujan'},
        background={'bridge_q2': 'worked_at(von_neumann, ias)', 'fact_q2': 'not founded(von_neumann, ias)',
                    'fact_q3': 'not founded_by(ias, von_neumann)'},
        firm=['bridge_q2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q2': 'John von Neumann worked at the Institute for Advanced Study.'},
        queries={0: {'find': 'alan_turing founded ?', 'candidates': ['bletchley_park', 'harvard', 'oxford'],
                     'none': [NONE]},
                 1: {'find': 'bletchley_park founded_by ?', 'candidates': ['alan_turing', 'einstein', 'godel'],
                     'none': [NONE]},
                 2: {'find': 'von_neumann founded ?', 'candidates': ['ias', 'bletchley_park', 'oxford'], 'none': [NONE]},
                 3: {'find': 'ias founded_by ?', 'candidates': ['von_neumann', 'lovelace', 'ramanujan'],
                     'none': [NONE]}}),
    counts={'John von Neumann did not found the Institute for Advanced Study.':
                ['von Neumann founded the Institute for Advanced Study',
                 'von Neumann did not found the Institute for Advanced Study'],
            'The Institute for Advanced Study was not founded by John von Neumann.':
                ['Institute for Advanced Study was founded by John von Neumann',
                 'Institute for Advanced Study was not founded by von Neumann']},
)
