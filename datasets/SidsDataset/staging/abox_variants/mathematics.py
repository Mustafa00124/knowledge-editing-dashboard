# Mathematics ABox revision records 0001-0008 (loaded by staging/abox_variants.py).

V['mathematics-replace-0001'] = [  # stop sign: regular octagon -> regular pentagon
    yn('Is it true that no two sides of the stop sign are parallel?',
       'Does the stop sign have pairs of parallel opposite sides?'),
    yn('Do the interior angles of the stop sign add up to 540 degrees?',
       'Do the interior angles of the stop sign add up to 1080 degrees?'),
    yn('Is each corner angle of the stop sign 108 degrees?', 'Is each corner angle of the stop sign 135 degrees?'),
    yn('Does the stop sign have 5 diagonals?', 'Does the stop sign have 20 diagonals?'),
]

V['mathematics-replace-0002'] = [  # standard die: cube -> regular tetrahedron
    yn('Is a standard die a pyramid?', 'Is a standard die a prism?'),
    yn('Does a standard die have 4 corners (vertices)?', 'Does a standard die have 8 corners (vertices)?'),
    yn('Is each face of a standard die an equilateral triangle?', 'Is each face of a standard die a square?'),
    yn('Does a standard die have 6 edges?', 'Does a standard die have 12 edges?'),
]

V['mathematics-replace-0003'] = [  # Pentagon building: regular pentagon -> regular octagon
    yn('Does the Pentagon building have pairs of parallel opposite sides?',
       'Is it true that no two sides of the Pentagon building are parallel?'),
    yn('Do the interior angles of the Pentagon building add up to 1080 degrees?',
       'Do the interior angles of the Pentagon building add up to 540 degrees?'),
    yn('Is each corner angle of the Pentagon building 135 degrees?', 'Is each corner angle of the Pentagon building 108 degrees?'),
    yn('Does the Pentagon building have 20 diagonals?', 'Does the Pentagon building have 5 diagonals?'),
]

V['mathematics-replace-0004'] = [  # Liber Abaci: Fibonacci -> Gauss
    yn('Is Liber Abaci the most famous work of Carl Friedrich Gauss?',
       'Is Disquisitiones Arithmeticae the most famous work of Carl Friedrich Gauss?'),
    [ch('Who wrote Liber Abaci: Fibonacci, Carl Friedrich Gauss, Leonhard Euler, or Euclid?',
        ['Fibonacci', 'Carl Friedrich Gauss', 'Leonhard Euler', 'Euclid'], 'Fibonacci', 'Carl Friedrich Gauss'),
     *yn('Was Liber Abaci written by Carl Friedrich Gauss?', 'Was Liber Abaci written by Fibonacci?')],
    yn('Did the author of Liber Abaci do most of his work in Göttingen?',
       'Did the author of Liber Abaci do most of his work in Pisa?'),
    yn('Did the author of Liber Abaci do his main work in the 19th century?',
       'Did the author of Liber Abaci do his main work in the 13th century?'),
]

V['mathematics-replace-0005'] = [  # Poincaré conjecture: Perelman -> Tao
    yn('Was the Poincaré conjecture proved by Terence Tao?', 'Was the Poincaré conjecture proved by Grigori Perelman?'),
    yn('Is the mathematician who first proved the Poincaré conjecture Australian?',
       'Is the mathematician who first proved the Poincaré conjecture Russian?'),
    yn('Was the mathematician who first proved the Poincaré conjecture born in Adelaide?',
       'Was the mathematician who first proved the Poincaré conjecture born in Saint Petersburg?'),
    yn('Did the mathematician who first proved the Poincaré conjecture mainly work in the United States?',
       'Did the mathematician who first proved the Poincaré conjecture mainly work in Russia?'),
]

V['mathematics-replace-0006'] = [  # Euclid's Elements: Greek -> Arabic
    yn("Was Euclid's Elements written in the Arabic script?", "Was Euclid's Elements written in the Greek alphabet?"),
    yn("Is the language Euclid's Elements was written in read from right to left?",
       "Is the language Euclid's Elements was written in read from left to right?"),
    yn("Is alif the first letter of the alphabet of the language Euclid's Elements was written in?",
       "Is alpha the first letter of the alphabet of the language Euclid's Elements was written in?"),
    yn("Is the language Euclid's Elements was written in the official language of Egypt today?",
       "Is the language Euclid's Elements was written in the official language of Greece today?"),
]

V['mathematics-replace-0007'] = [  # premise: cube faces are squares; square 4 -> 3 corners
    JOINT,
    [ch('Given that each face of a cube is a square, how many corners does a square have: three, four, five, or six?',
        ['Three', 'Four', 'Five', 'Six'], 'Four', 'Three'),
     *yn('Given that each face of a cube is a square, does a square have three corners?',
         'Given that each face of a cube is a square, does a square have four corners?')],
    yn('Given that a square has four corners, is each face of a cube a shape that does not have four corners?',
       'Given that a square has four corners, is each face of a cube a square?'),
    [ch('How many sides does each face of a cube have: three, four, five, or six?',
        ['Three', 'Four', 'Five', 'Six'], 'Four', 'Three'),
     *yn('Does each face of a cube have three sides?', 'Does each face of a cube have four sides?')],
]

V['mathematics-replace-0008'] = [  # premise: dodecahedron faces are regular pentagons; 5 -> 6 corners
    JOINT,
    [ch('Given that each face of a regular dodecahedron is a regular pentagon, how many corners does a regular pentagon '
        'have: four, five, six, or eight?', ['Four', 'Five', 'Six', 'Eight'], 'Five', 'Six'),
     *yn('Given that each face of a regular dodecahedron is a regular pentagon, does a regular pentagon have six corners?',
         'Given that each face of a regular dodecahedron is a regular pentagon, does a regular pentagon have five corners?')],
    yn('Given that a regular pentagon has five corners, is each face of a regular dodecahedron a shape that does not have '
       'five corners?',
       'Given that a regular pentagon has five corners, is each face of a regular dodecahedron a regular pentagon?'),
    [ch('How many sides does each face of a regular dodecahedron have: four, five, six, or eight?',
        ['Four', 'Five', 'Six', 'Eight'], 'Five', 'Six'),
     *yn('Does each face of a regular dodecahedron have six sides?', 'Does each face of a regular dodecahedron have five sides?')],
]
