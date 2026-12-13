# Physics: TBox 0009-0014, RBox 0015-0020 (loaded by staging/rule_reasoning.py).

BELT = ['Inside the asteroid belt', 'Outside the asteroid belt']
YEARS = ['Shorter than two Earth years', 'Longer than ten Earth years']

R['physics-replace-0009'] = dict(  # TBox: GiantPlanet ⊑ InnerPlanet
    q=[
        Q(0, format='choice', options=BELT,
          variants=yn('Does Jupiter orbit the Sun inside the asteroid belt?',
                      'Does Jupiter orbit the Sun outside the asteroid belt?')),
        Q(1, format='choice', options=YEARS,
          variants=yn('Is a year on Jupiter shorter than two Earth years?',
                      'Is a year on Jupiter longer than ten Earth years?')),
        Q(0, prompt='Does Saturn orbit the Sun inside or outside the asteroid belt?', format='choice', options=BELT,
          bridge=['Saturn is a giant planet.'], fact='Saturn orbits outside the asteroid belt.',
          chain=['Saturn is a giant planet. (stored)', 'Every giant planet is an inner planet. (edit)',
                 'So Saturn orbits inside the asteroid belt.'],
          variants=yn('Does Saturn orbit the Sun inside the asteroid belt?',
                      'Does Saturn orbit the Sun outside the asteroid belt?')),
        Q(1, prompt='How long is a year on Saturn: shorter than two Earth years, or longer than ten Earth years?',
          format='choice', options=YEARS, bridge=['Saturn is a giant planet.'],
          fact='Saturn has a year longer than ten Earth years.',
          chain=['Saturn is a giant planet. (stored)', 'An inner planet has a year shorter than two Earth years (catalogue)',
                 'Every giant planet is an inner planet. (edit)', 'So a year on Saturn is shorter than two Earth years.'],
          variants=yn('Is a year on Saturn shorter than two Earth years?',
                      'Is a year on Saturn longer than ten Earth years?')),
    ],
    checks=[('Saturn is a giant planet.', 'Is Saturn a terrestrial planet or a giant planet?', 'A giant planet')],
    formal=dict(
        entities={'saturn': 'Saturn'},
        background={'member_2': 'saturn : GiantPlanet', 'fact_q2': 'saturn : OuterPlanet',
                    'fact_q3': 'has_year_length(saturn, longer_than_ten_earth_years)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'member_2': 'Saturn is a giant planet.'},
        queries={2: {'find': 'saturn : ?', 'choices': {'ans_inside': 'InnerPlanet', 'ans_outside': 'OuterPlanet'}},
                 3: {'find': 'saturn has_year_length ?'}}),
    counts={'Saturn orbits outside the asteroid belt.': ['Saturn orbits outside the asteroid belt',
                                                         'Saturn AND outside the asteroid belt'],
            'Saturn has a year longer than ten Earth years.': ['a year on Saturn is longer than ten Earth years',
                                                               'Saturn AND year AND Earth years']},
)

KIND = ['A star that still fuses elements', 'A stellar remnant']
SHINE = ['By nuclear fusion', 'By leftover heat']

R['physics-replace-0010'] = dict(  # TBox: WhiteDwarf ⊑ FusingStar
    q=[
        Q(0, format='choice', options=KIND,
          variants=yn('Is Sirius B a star that still fuses elements?', 'Is Sirius B a stellar remnant?')),
        Q(1, format='choice', options=SHINE,
          variants=yn('Does Sirius B shine by nuclear fusion?', 'Does Sirius B shine by leftover heat?')),
        Q(0, prompt='Is Procyon B a star that still fuses elements, or a stellar remnant?', format='choice',
          options=KIND, bridge=['Procyon B is a white dwarf.'], fact='Procyon B is a stellar remnant.',
          chain=['Procyon B is a white dwarf. (stored)', 'Every white dwarf is a star that still fuses elements. (edit)',
                 'So Procyon B still fuses elements.'],
          variants=yn('Is Procyon B a star that still fuses elements?', 'Is Procyon B a stellar remnant?')),
        Q(1, prompt='How does Procyon B shine: by nuclear fusion, or by leftover heat?', format='choice', options=SHINE,
          bridge=['Procyon B is a white dwarf.'], fact='Procyon B shines by leftover heat.',
          chain=['Procyon B is a white dwarf. (stored)', 'A star that still fuses elements shines by nuclear fusion '
                 '(catalogue)', 'Every white dwarf is a star that still fuses elements. (edit)',
                 'So Procyon B shines by nuclear fusion.'],
          variants=yn('Does Procyon B shine by nuclear fusion?', 'Does Procyon B shine by leftover heat?')),
    ],
    checks=[('Procyon B is a white dwarf.', 'Is Procyon B a red giant or a white dwarf?', 'A white dwarf')],
    formal=dict(
        entities={'procyon_b': 'Procyon B'},
        background={'member_2': 'procyon_b : WhiteDwarf', 'fact_q2': 'procyon_b : StellarRemnant',
                    'fact_q3': 'shines_by(procyon_b, leftover_heat)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'member_2': 'Procyon B is a white dwarf.'},
        queries={2: {'find': 'procyon_b : ?', 'choices': {'ans_fusing': 'FusingStar', 'ans_remnant': 'StellarRemnant'}},
                 3: {'find': 'procyon_b shines_by ?'}}),
    counts={'Procyon B is a stellar remnant.': ['Procyon B is a stellar remnant', 'Procyon B AND stellar remnant'],
            'Procyon B shines by leftover heat.': ['Procyon B shines by leftover heat', 'Procyon B AND leftover heat']},
)

SIZES = ['Many times wider than the Sun', 'About the size of the Earth']
FITS = ['The Sun', 'The Moon', 'Mercury']

R['physics-replace-0011'] = dict(  # TBox: RedGiant ⊑ ∃has_size.{about the size of the Earth}
    q=[
        Q(0, format='choice', options=SIZES,
          variants=yn('Is Arcturus about the size of the Earth?', 'Is Arcturus many times wider than the Sun?')),
        Q(1, prompt='Inside which of these would Arcturus fit: the Sun, the Moon, Mercury, or none of them?',
          format='choice', options=[*FITS, NONE], original_answer=NONE, new_answer='The Sun',
          variants=yn('Would Arcturus fit inside the Sun?', 'Is it true that Arcturus would not fit inside the Sun?')),
        Q(0, prompt='How big is Aldebaran: many times wider than the Sun, or about the size of the Earth?',
          format='choice', options=SIZES, bridge=['Aldebaran is a red giant.'],
          fact='Aldebaran is many times wider than the Sun.',
          chain=['Aldebaran is a red giant. (stored)', 'Every red giant is about the size of the Earth. (edit)',
                 'So Aldebaran is about the size of the Earth.'],
          variants=yn('Is Aldebaran about the size of the Earth?', 'Is Aldebaran many times wider than the Sun?')),
        Q(1, prompt='Inside which of these would Aldebaran fit: the Sun, the Moon, Mercury, or none of them?',
          format='choice', options=[*FITS, NONE], original_answer=NONE, new_answer='The Sun',
          bridge=['Aldebaran is a red giant.', 'A star about the size of the Earth fits inside the Sun.'],
          fact='Aldebaran would not fit inside the Sun.',
          chain=['Aldebaran is a red giant. (stored)', 'A star about the size of the Earth fits inside the Sun. (stored)',
                 'Every red giant is about the size of the Earth. (edit)', 'So Aldebaran would fit inside the Sun.'],
          variants=yn('Would Aldebaran fit inside the Sun?', 'Is it true that Aldebaran would not fit inside the Sun?')),
    ],
    checks=[('Aldebaran is a red giant.', 'Is Aldebaran a red giant or a white dwarf?', 'A red giant')],
    formal=dict(
        entities={'aldebaran': 'Aldebaran', 'sun': ['sun', 'The Sun'], 'moon': 'The Moon', 'mercury': 'Mercury'},
        background={'member_2': 'aldebaran : RedGiant',
                    'fact_q2': 'has_size(aldebaran, many_times_wider_than_the_sun)',
                    'fact_q3': 'not fits_inside(aldebaran, sun)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'member_2': 'Aldebaran is a red giant.'},
        queries={1: {'find': 'arcturus fits_inside ?', 'candidates': ['sun', 'moon', 'mercury'], 'none': [NONE]},
                 2: {'find': 'aldebaran has_size ?'},
                 3: {'find': 'aldebaran fits_inside ?', 'candidates': ['sun', 'moon', 'mercury'], 'none': [NONE]}}),
    counts={'Aldebaran is many times wider than the Sun.': ['Aldebaran is many times wider than the Sun',
                                                            'Aldebaran AND times wider than the Sun'],
            'Aldebaran would not fit inside the Sun.': ['Aldebaran would not fit inside the Sun',
                                                        'Aldebaran AND fit inside the Sun']},
)

COLOURS = ['Red or orange', 'White', 'Green']

R['physics-replace-0012'] = dict(  # TBox: WhiteDwarf ⊑ ∃has_surface_colour.{red or orange}
    q=[
        Q(0, prompt='What colour is the surface of Procyon B?', format='open', options=None,
          variants=[choice_variant('What colour is the surface of Procyon B: red or orange, white, or green?', COLOURS,
                                   'White', 'Red or orange'),
                    *yn('Is the surface of Procyon B red or orange?', 'Is the surface of Procyon B white?')]),
        Q(1, prompt='What colour does Procyon B appear through a telescope?', format='open', options=None,
          variants=[choice_variant('What colour does Procyon B appear through a telescope: red or orange, white, or '
                                   'green?', COLOURS, 'White', 'Red or orange'),
                    *yn('Does Procyon B appear red or orange through a telescope?',
                        'Does Procyon B appear white through a telescope?')]),
        Q(0, prompt='What colour is the surface of Sirius B?', format='open',
          bridge=['Sirius B is a white dwarf.'], fact='Sirius B has a white surface.',
          chain=['Sirius B is a white dwarf. (stored)', 'Every white dwarf has a red or orange surface. (edit)',
                 'So Sirius B has a red or orange surface.'],
          variants=[choice_variant('What colour is the surface of Sirius B: red or orange, white, or green?', COLOURS,
                                   'White', 'Red or orange'),
                    *yn('Is the surface of Sirius B red or orange?', 'Is the surface of Sirius B white?')]),
        Q(1, prompt='What colour does Sirius B appear through a telescope?', format='open',
          bridge=['Sirius B is a white dwarf.'], fact='Sirius B appears white.',
          chain=['Sirius B is a white dwarf. (stored)', 'A star appears the colour of its surface (catalogue)',
                 'Every white dwarf has a red or orange surface. (edit)', 'So Sirius B appears red or orange.'],
          variants=[choice_variant('What colour does Sirius B appear through a telescope: red or orange, white, or '
                                   'green?', COLOURS, 'White', 'Red or orange'),
                    *yn('Does Sirius B appear red or orange through a telescope?',
                        'Does Sirius B appear white through a telescope?')]),
    ],
    checks=[('Sirius B is a white dwarf.', 'Is Sirius B a red giant or a white dwarf?', 'A white dwarf')],
    formal=dict(
        entities={'sirius_b': 'Sirius B', 'green': 'Green'},
        background={'member_2': 'sirius_b : WhiteDwarf', 'fact_q2': 'has_surface_colour(sirius_b, white)',
                    'fact_q3': 'appears_colour(sirius_b, white)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'member_2': 'Sirius B is a white dwarf.'},
        queries={2: {'find': 'sirius_b has_surface_colour ?'}, 3: {'find': 'sirius_b appears_colour ?'}}),
    counts={'Sirius B has a white surface.': ['Sirius B has a white surface', 'Sirius B AND white surface'],
            'Sirius B appears white.': ['Sirius B appears white', 'Sirius B AND appears white']},
)

PARTS = ['Quarks', 'Leptons', 'Photons']
CHARGES = ['Fractions of the electron charge', 'Whole multiples of it']

R['physics-replace-0013'] = dict(  # TBox: Baryon ⊑ ∀made_of.Lepton
    q=[
        Q(0, prompt='What kind of matter particles is the proton made of?', format='open', options=None,
          variants=[choice_variant('What kind of matter particles is the proton made of: quarks, leptons, or photons?', PARTS,
                                   'Quarks', 'Leptons'),
                    *yn('Are the matter particles in the proton leptons?', 'Are the matter particles in the proton quarks?')]),
        Q(1, format='choice', options=CHARGES,
          variants=yn('Do the matter particles that make up the proton carry whole multiples of the electron charge?',
                      'Do the matter particles that make up the proton carry fractions of the electron charge?')),
        Q(0, prompt='What kind of matter particles is the neutron made of?', format='open',
          bridge=['The neutron is a baryon.'], fact='The neutron is made of quarks.',
          chain=['The neutron is a baryon. (stored)',
                 'The matter particles in every baryon are all leptons (the neutron is made of something). (edit)',
                 'So the neutron is made of leptons.'],
          variants=[choice_variant('What kind of matter particles is the neutron made of: quarks, leptons, or photons?', PARTS,
                                   'Quarks', 'Leptons'),
                    *yn('Are the matter particles in the neutron leptons?', 'Are the matter particles in the neutron quarks?')]),
        Q(1, prompt='What kind of electric charge do the matter particles that make up the neutron carry: fractions of the '
                    'electron charge (like +2/3), or whole multiples of it (like -1)?', format='choice', options=CHARGES,
          bridge=['The neutron is a baryon.'], fact='The particles making up the neutron carry fractional charges.',
          chain=['The neutron is a baryon. (stored)', 'Every lepton carries a whole-number charge (catalogue)',
                 'The matter particles in every baryon are all leptons. (edit)', 'So its particles carry whole-number charges.'],
          variants=yn('Do the matter particles that make up the neutron carry whole multiples of the electron charge?',
                      'Do the matter particles that make up the neutron carry fractions of the electron charge?')),
    ],
    checks=[('The neutron is a baryon.', 'Is the neutron a baryon or a lepton?', 'A baryon')],
    formal=dict(
        entities={'neutron': 'The neutron'},
        background={'member_2': 'neutron : Baryon', 'has_constituent_2': 'neutron : made_of some Thing',
                    'fact_q2': 'neutron : made_of only Quark',
                    'fact_q3': 'neutron : made_of some (has_charge_kind value fractional_charge)'},
        firm=['member_2', 'has_constituent_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'The neutron is a baryon.'},
        queries={2: {'find': 'neutron : ?', 'choices': {'ans_quarks': 'made_of only Quark',
                                                        'ans_leptons': 'made_of only Lepton'}},
                 3: {'find': 'neutron : ?',
                     'choices': {'ans_frac': 'made_of some (has_charge_kind value fractional_charge)',
                                 'ans_whole': 'made_of some (has_charge_kind value whole_number_charge)'}}}),
    counts={'The neutron is made of quarks.': ['The neutron is made of quarks', 'neutron is made of three quarks'],
            'The particles making up the neutron carry fractional charges.':
                ['quarks in the neutron carry fractional charges', 'neutron AND quarks AND fractional charge']},
)

TEMPS = ['Cooler than the Sun', 'Hotter than the Sun']
COOL = lambda s: [f'The surface of {s}', "The surface of Proxima Centauri", "The surface of Barnard's Star"]

R['physics-replace-0014'] = dict(  # TBox: RedGiant ⊑ ∀has_surface_temperature.{hotter than the Sun}
    q=[
        Q(0, format='choice', options=TEMPS,
          variants=yn('Is the surface of Pollux hotter than the surface of the Sun?',
                      'Is the surface of Pollux cooler than the surface of the Sun?')),
        Q(1, prompt="Which of these is the surface of the Sun cooler than: the surface of Pollux, the surface of Proxima "
                    "Centauri, the surface of Barnard's Star, or none of them?", format='choice',
          options=[*COOL('Pollux'), NONE], original_answer=NONE, new_answer='The surface of Pollux',
          variants=yn('Is the surface of the Sun cooler than the surface of Pollux?',
                      'Is it true that the surface of the Sun is not cooler than the surface of Pollux?')),
        Q(0, prompt='Is the surface of Arcturus cooler or hotter than the surface of the Sun?', format='choice',
          options=TEMPS, bridge=['Arcturus is a red giant.'], fact='Arcturus has a surface cooler than the Sun.',
          chain=['Arcturus is a red giant. (stored)',
                 "Every red giant's surface is hotter than the Sun's (Arcturus has some surface temperature). (edit)",
                 'So the surface of Arcturus is hotter than the Sun.'],
          variants=yn('Is the surface of Arcturus hotter than the surface of the Sun?',
                      'Is the surface of Arcturus cooler than the surface of the Sun?')),
        Q(1, prompt="Which of these is the surface of the Sun cooler than: the surface of Arcturus, the surface of "
                    "Proxima Centauri, the surface of Barnard's Star, or none of them?", format='choice',
          options=[*COOL('Arcturus'), NONE], original_answer=NONE, new_answer='The surface of Arcturus',
          bridge=['Arcturus is a red giant.'], fact="The Sun's surface is not cooler than that of Arcturus.",
          chain=['Arcturus is a red giant. (stored)', "'Is cooler than' is the inverse of 'is hotter than' (catalogue)",
                 "Every red giant's surface is hotter than the Sun's. (edit)",
                 'So the surface of the Sun is cooler than that of Arcturus.'],
          variants=yn('Is the surface of the Sun cooler than the surface of Arcturus?',
                      'Is it true that the surface of the Sun is not cooler than the surface of Arcturus?')),
    ],
    checks=[('Arcturus is a red giant.', 'Is Arcturus a red giant or a white dwarf?', 'A red giant')],
    formal=dict(
        entities={'pollux': ['Pollux', 'The surface of Pollux'], 'arcturus': ['Arcturus', 'The surface of Arcturus'],
                  'proxima': 'The surface of Proxima Centauri', 'barnard': "The surface of Barnard's Star"},
        background={'member_2': 'arcturus : RedGiant',
                    'has_temperature_2': 'arcturus : has_surface_temperature some Thing',
                    'fact_q2': 'arcturus : has_surface_temperature only {cooler_than_the_sun}',
                    'fact_q3': 'not cooler_than(sun, arcturus)'},
        firm=['member_2', 'has_temperature_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'Arcturus is a red giant.'},
        queries={1: {'find': 'sun cooler_than ?', 'candidates': ['pollux', 'proxima', 'barnard'], 'none': [NONE]},
                 2: {'find': 'arcturus : ?',
                     'choices': {'ans_cooler': 'has_surface_temperature only {cooler_than_the_sun}',
                                 'ans_hotter': 'has_surface_temperature only {hotter_than_the_sun}'}},
                 3: {'find': 'sun cooler_than ?', 'candidates': ['arcturus', 'proxima', 'barnard'], 'none': [NONE]}}),
    counts={'Arcturus has a surface cooler than the Sun.': ['Arcturus is cooler than the Sun',
                                                            'Arcturus AND cooler than the Sun'],
            "The Sun's surface is not cooler than that of Arcturus.": ['the Sun is cooler than Arcturus',
                                                                       'Sun AND cooler than Arcturus']},
)

R['physics-replace-0015'] = dict(  # RBox: Sym(orbits)
    q=[
        rbox_choice('Which of these does the Earth orbit: the Moon, Mars, Venus, or none of them?',
                    ['The Moon', 'Mars', 'Venus'], 'The Moon',
                    'Does the Earth orbit the Moon?', 'Is it true that the Earth does not orbit the Moon?', src=0),
        rbox_choice('By which of these is the Moon orbited: the Earth, Mars, Venus, or none of them?',
                    ['The Earth', 'Mars', 'Venus'], 'The Earth',
                    'Is the Moon orbited by the Earth?', 'Is it true that the Moon is not orbited by the Earth?', src=1),
        rbox_choice('Which of these does Mars orbit: Phobos, Jupiter, Venus, or none of them?',
                    ['Phobos', 'Jupiter', 'Venus'], 'Phobos',
                    'Does Mars orbit Phobos?', 'Is it true that Mars does not orbit Phobos?', src=0,
                    bridge=['Phobos orbits Mars.'], fact='Mars does not orbit Phobos.',
                    chain=['Phobos orbits Mars. (stored)', "'Orbits' is symmetric. (edit)", 'So Mars orbits Phobos.']),
        rbox_choice('By which of these is Phobos orbited: Mars, Jupiter, Venus, or none of them?',
                    ['Mars', 'Jupiter', 'Venus'], 'Mars',
                    'Is Phobos orbited by Mars?', 'Is it true that Phobos is not orbited by Mars?', src=1,
                    bridge=['Phobos orbits Mars.'], fact='Phobos is not orbited by Mars.',
                    chain=['Phobos orbits Mars. (stored)', "'Is orbited by' is the inverse of 'orbits' (catalogue)",
                           "'Orbits' is symmetric. (edit)", 'So Phobos is orbited by Mars.']),
    ],
    paraphrase=direction_paraphrase("'orbits'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'orbits'?"),
    checks=[('Phobos orbits Mars.', 'Which planet does the moon Phobos orbit?', 'Mars')],
    formal=dict(
        entities={'earth': ['earth', 'The Earth'], 'moon': ['moon', 'The Moon'], 'mars': 'Mars', 'venus': 'Venus',
                  'phobos': 'Phobos', 'jupiter': 'Jupiter'},
        background={'bridge_2': 'orbits(phobos, mars)', 'fact_q2': 'not orbits(mars, phobos)',
                    'fact_q3': 'not orbited_by(phobos, mars)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'bridge_2': 'Phobos orbits Mars.'},
        queries={0: {'find': 'earth orbits ?', 'candidates': ['moon', 'mars', 'venus'], 'none': [NONE]},
                 1: {'find': 'moon orbited_by ?', 'candidates': ['earth', 'mars', 'venus'], 'none': [NONE]},
                 2: {'find': 'mars orbits ?', 'candidates': ['phobos', 'jupiter', 'venus'], 'none': [NONE]},
                 3: {'find': 'phobos orbited_by ?', 'candidates': ['mars', 'jupiter', 'venus'], 'none': [NONE]}}),
    counts={'Mars does not orbit Phobos.': ['Mars does not orbit Phobos', 'Mars orbits Phobos'],
            'Phobos is not orbited by Mars.': ['Phobos is not orbited by Mars', 'Phobos is orbited by Mars']},
)

R['physics-replace-0016'] = dict(  # RBox: discovered ≡ named_after⁻ (was discovered_by⁻)
    q=[
        rbox_choice('Which of these people is the atomic nucleus named after: Ernest Rutherford, Niels Bohr, Albert '
                    'Einstein, or none of them?', ['Ernest Rutherford', 'Niels Bohr', 'Albert Einstein'],
                    'Ernest Rutherford', 'Is the atomic nucleus named after Ernest Rutherford?',
                    'Is it true that the atomic nucleus is not named after Ernest Rutherford?', src=0),
        rbox_choice('Of which of these is Ernest Rutherford the eponym: the atomic nucleus, the electron, the neutron, '
                    'or none of them?', ['The atomic nucleus', 'The electron', 'The neutron'], 'The atomic nucleus',
                    'Is Ernest Rutherford the eponym of the atomic nucleus?',
                    'Is it true that Ernest Rutherford is not the eponym of the atomic nucleus?', src=1),
        rbox_choice('Which of these people is the electron named after: J. J. Thomson, Niels Bohr, Albert Einstein, or '
                    'none of them?', ['J. J. Thomson', 'Niels Bohr', 'Albert Einstein'], 'J. J. Thomson',
                    'Is the electron named after J. J. Thomson?',
                    'Is it true that the electron is not named after J. J. Thomson?', src=0,
                    bridge=['J. J. Thomson discovered the electron.'], fact='The electron is not named after J. J. Thomson.',
                    chain=['J. J. Thomson discovered the electron. (stored)',
                           "'Discovered' is the inverse of 'is named after'. (edit)",
                           'So the electron is named after J. J. Thomson.']),
        rbox_choice('Of which of these is J. J. Thomson the eponym: the electron, the proton, the neutron, or none of '
                    'them?', ['The electron', 'The proton', 'The neutron'], 'The electron',
                    'Is J. J. Thomson the eponym of the electron?',
                    'Is it true that J. J. Thomson is not the eponym of the electron?', src=1,
                    bridge=['J. J. Thomson discovered the electron.'], fact='J. J. Thomson is not the eponym of the electron.',
                    chain=['J. J. Thomson discovered the electron. (stored)',
                           "'Is the eponym of' is the inverse of 'is named after' (catalogue)",
                           "'Discovered' is the inverse of 'is named after'. (edit)",
                           'So J. J. Thomson is the eponym of the electron.']),
    ],
    paraphrase=dict(prompt="Which relation is 'discovered' the inverse of: 'was discovered by', 'is named after', or "
                           "'was measured by'?", format='choice',
                    options=["'Was discovered by'", "'Is named after'", "'Was measured by'"],
                    original_answer="'Was discovered by'", new_answer="'Is named after'",
                    variants=[open_variant("Which relation is 'discovered' the inverse of?", "'Was discovered by'",
                                           "'Is named after'")]),
    checks=[('J. J. Thomson discovered the electron.', 'Who discovered the electron in 1897?', 'J. J. Thomson')],
    formal=dict(
        entities={'ernest_rutherford': ['ernest rutherford', 'Ernest Rutherford'],
                  'atomic_nucleus': ['atomic nucleus', 'The atomic nucleus'], 'bohr': 'Niels Bohr',
                  'einstein': 'Albert Einstein', 'electron': 'The electron', 'neutron': 'The neutron',
                  'proton': 'The proton', 'thomson': 'J. J. Thomson'},
        background={'bridge_2': 'discovered(thomson, electron)', 'fact_q2': 'not named_after(electron, thomson)',
                    'fact_q3': 'not eponym_of(thomson, electron)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'J. J. Thomson discovered the electron.'},
        queries={0: {'find': 'atomic_nucleus named_after ?', 'candidates': ['ernest_rutherford', 'bohr', 'einstein'],
                     'none': [NONE]},
                 1: {'find': 'ernest_rutherford eponym_of ?', 'candidates': ['atomic_nucleus', 'electron', 'neutron'],
                     'none': [NONE]},
                 2: {'find': 'electron named_after ?', 'candidates': ['thomson', 'bohr', 'einstein'], 'none': [NONE]},
                 3: {'find': 'thomson eponym_of ?', 'candidates': ['electron', 'proton', 'neutron'], 'none': [NONE]}}),
    counts={'The electron is not named after J. J. Thomson.': ['electron is not named after Thomson',
                                                               'electron is named after Thomson'],
            'J. J. Thomson is not the eponym of the electron.': ['Thomson is not the eponym of the electron',
                                                                 'Thomson AND eponym AND electron']},
)


def mass_order(x, y, xk, yk):
    """Choices on y: which of x and y is more massive, or each."""
    return {xk: f'inv(more_massive_than) value {x} and not (more_massive_than value {x})',
            yk: f'more_massive_than value {x} and not (inv(more_massive_than) value {x})',
            'each_more': f'more_massive_than value {x} and inv(more_massive_than) value {x}'}


def mass_compare(y):
    """Choices on x compared with y: only more massive, only less massive, or both."""
    return {'only_more': f'more_massive_than value {y} and not (less_massive_than value {y})',
            'only_less': f'less_massive_than value {y} and not (more_massive_than value {y})',
            'both_more_less': f'more_massive_than value {y} and less_massive_than value {y}'}


EACH = 'Each is more massive than the other'
COMPARE = ['Only more massive', 'Only less massive', 'Both more and less massive']
MASS_ENT = {'each_more': EACH, 'only_more': 'Only more massive', 'only_less': 'Only less massive',
            'both_more_less': 'Both more and less massive'}

R['physics-replace-0017'] = dict(  # RBox: Sym(more_massive_than)
    q=[
        Q(0, prompt='Which is more massive, the Sun or the Earth, or is each more massive than the other?',
          format='choice', options=['The Sun is more massive', 'The Earth is more massive', EACH],
          original_answer='The Sun is more massive', new_answer=EACH,
          variants=yn('Is the Earth more massive than the Sun?', 'Is the Earth only less massive than the Sun?')),
        Q(1, prompt='How does the Sun compare in mass with the Earth: is it only more massive, only less massive, or '
                    'both more and less massive?', format='choice', options=COMPARE,
          original_answer='Only more massive', new_answer='Both more and less massive',
          variants=yn('Is the Sun less massive than the Earth?', 'Is the Sun only more massive than the Earth?')),
        Q(0, prompt='Which is more massive, Jupiter or Mars, or is each more massive than the other?', format='choice',
          options=['Jupiter is more massive', 'Mars is more massive', EACH],
          original_answer='Jupiter is more massive', new_answer=EACH,
          bridge=['Jupiter is more massive than Mars.'], fact='Mars is not more massive than Jupiter.',
          chain=['Jupiter is more massive than Mars. (stored)', "'Is more massive than' is symmetric. (edit)",
                 'So Mars is more massive than Jupiter.'],
          variants=yn('Is Mars more massive than Jupiter?', 'Is Mars only less massive than Jupiter?')),
        Q(1, prompt='How does Jupiter compare in mass with Mars: is it only more massive, only less massive, or both '
                    'more and less massive?', format='choice', options=COMPARE,
          original_answer='Only more massive', new_answer='Both more and less massive',
          bridge=['Jupiter is more massive than Mars.'], fact='Jupiter is not less massive than Mars.',
          chain=['Jupiter is more massive than Mars. (stored)',
                 "'Is less massive than' is the inverse of 'is more massive than' (catalogue)",
                 "'Is more massive than' is symmetric. (edit)", 'So Jupiter is less massive than Mars.'],
          variants=yn('Is Jupiter less massive than Mars?', 'Is Jupiter only more massive than Mars?')),
    ],
    paraphrase=direction_paraphrase("'is more massive than'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'is more massive than'?"),
    checks=[('Jupiter is more massive than Mars.', 'Which planet is more massive, Jupiter or Mars?', 'Jupiter')],
    formal=dict(
        entities={**MASS_ENT, 'sun_more': 'The Sun is more massive', 'earth_more': 'The Earth is more massive',
                  'jupiter_more': 'Jupiter is more massive', 'mars_more': 'Mars is more massive',
                  'jupiter': 'Jupiter', 'mars': 'Mars'},
        background={'bridge_2': 'more_massive_than(jupiter, mars)', 'fact_q2': 'not more_massive_than(mars, jupiter)',
                    'fact_q3': 'not less_massive_than(jupiter, mars)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'Jupiter is more massive than Mars.'},
        queries={0: {'find': 'earth : ?', 'choices': mass_order('sun', 'earth', 'sun_more', 'earth_more')},
                 1: {'find': 'sun : ?', 'choices': mass_compare('earth')},
                 2: {'find': 'mars : ?', 'choices': mass_order('jupiter', 'mars', 'jupiter_more', 'mars_more')},
                 3: {'find': 'jupiter : ?', 'choices': mass_compare('mars')}}),
    counts={'Mars is not more massive than Jupiter.': ['Mars is not more massive than Jupiter',
                                                       'Mars is more massive than Jupiter'],
            'Jupiter is not less massive than Mars.': ['Jupiter is not less massive than Mars',
                                                       'Jupiter is less massive than Mars']},
)

R['physics-replace-0018'] = dict(  # RBox: orbits ∘ orbits ⊑ moon_of
    q=[
        rbox_choice('Of which of these is Titan a moon: the Sun, Jupiter, the Earth, or none of them?',
                    ['The Sun', 'Jupiter', 'The Earth'], 'The Sun',
                    'Is Titan a moon of the Sun?', 'Is it true that Titan is not a moon of the Sun?', src=0),
        rbox_choice('Which of these has Titan as one of its moons: the Sun, Jupiter, the Earth, or none of them?',
                    ['The Sun', 'Jupiter', 'The Earth'], 'The Sun',
                    'Does the Sun have Titan as one of its moons?',
                    'Is it true that the Sun does not have Titan as one of its moons?', src=1),
        rbox_choice('Of which of these is the Moon a moon: the Sun, Jupiter, Mars, or none of them?',
                    ['The Sun', 'Jupiter', 'Mars'], 'The Sun',
                    'Is the Moon a moon of the Sun?', 'Is it true that the Moon is not a moon of the Sun?', src=0,
                    bridge=['The Moon orbits the Earth.', 'The Earth orbits the Sun.'],
                    fact='The Moon is not a moon of the Sun.',
                    chain=['The Moon orbits the Earth. (stored)', 'The Earth orbits the Sun. (stored)',
                           'A body that orbits a planet is a moon of everything that planet orbits. (edit)',
                           'So the Moon is a moon of the Sun.']),
        rbox_choice('Which of these has the Moon as one of its moons: the Sun, Jupiter, Mars, or none of them?',
                    ['The Sun', 'Jupiter', 'Mars'], 'The Sun',
                    'Does the Sun have the Moon as one of its moons?',
                    'Is it true that the Sun does not have the Moon as one of its moons?', src=1,
                    bridge=['The Moon orbits the Earth.', 'The Earth orbits the Sun.'],
                    fact='The Sun does not have the Moon as a moon.',
                    chain=['The Moon orbits the Earth. (stored)', 'The Earth orbits the Sun. (stored)',
                           "'Has the moon' is the inverse of 'is a moon of' (catalogue)",
                           'A body that orbits a planet is a moon of everything that planet orbits. (edit)',
                           'So the Sun has the Moon as a moon.']),
    ],
    paraphrase=dict(prompt="Of which bodies is a planet's moon a moon: only the planet it orbits, the planet and "
                           "everything the planet orbits, or no body at all?", format='choice',
                    options=['Only the planet it orbits', 'The planet and everything the planet orbits',
                             'No body at all'],
                    original_answer='Only the planet it orbits',
                    new_answer='The planet and everything the planet orbits',
                    variants=[open_variant("Of which bodies is a planet's moon a moon?", 'Only the planet it orbits',
                                           'The planet and everything the planet orbits')]),
    checks=[('The Moon orbits the Earth.', 'Which body does the Moon orbit?', 'The Earth'),
            ('The Earth orbits the Sun.', 'What does the Earth orbit?', 'The Sun')],
    formal=dict(
        entities={'sun': ['sun', 'The Sun'], 'jupiter': 'Jupiter', 'earth': 'The Earth', 'moon': 'The Moon',
                  'mars': 'Mars'},
        background={'bridge_3': 'orbits(moon, earth)', 'bridge_4': 'orbits(earth, sun)',
                    'fact_q2': 'not moon_of(moon, sun)', 'fact_q3': 'not has_moon(sun, moon)'},
        firm=['bridge_3', 'bridge_4'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_3': 'The Moon orbits the Earth.', 'bridge_4': 'The Earth orbits the Sun.'},
        queries={0: {'find': 'titan moon_of ?', 'candidates': ['sun', 'jupiter', 'earth'], 'none': [NONE]},
                 1: {'find': 'titan : inv(has_moon) value ?', 'candidates': ['sun', 'jupiter', 'earth'], 'none': [NONE]},
                 2: {'find': 'moon moon_of ?', 'candidates': ['sun', 'jupiter', 'mars'], 'none': [NONE]},
                 3: {'find': 'moon : inv(has_moon) value ?', 'candidates': ['sun', 'jupiter', 'mars'], 'none': [NONE]}}),
    counts={'The Moon is not a moon of the Sun.': ['The Moon is not a moon of the Sun', 'the Moon is a moon of the Sun'],
            'The Sun does not have the Moon as a moon.': ['The Sun does not have the Moon as a moon',
                                                          'the Sun has the Moon as a moon']},
)

R['physics-replace-0019'] = dict(  # RBox: orbits ⊑ more_massive_than (was gravitationally_bound_to)
    q=[
        Q(0, prompt='Which is more massive, Jupiter or Io, or is each more massive than the other?', format='choice',
          options=['Jupiter is more massive', 'Io is more massive', EACH],
          original_answer='Jupiter is more massive', new_answer='Io is more massive',
          variants=yn('Is Io more massive than Jupiter?', 'Is Io only less massive than Jupiter?')),
        Q(1, prompt='How does Jupiter compare in mass with Io: is it only more massive, only less massive, or both more '
                    'and less massive?', format='choice', options=COMPARE,
          original_answer='Only more massive', new_answer='Only less massive',
          variants=yn('Is Jupiter less massive than Io?', 'Is Jupiter only more massive than Io?')),
        Q(0, prompt='Which is more massive, Mars or Phobos, or is each more massive than the other?', format='choice',
          options=['Mars is more massive', 'Phobos is more massive', EACH],
          original_answer='Mars is more massive', new_answer='Phobos is more massive',
          bridge=['Phobos orbits Mars.'], fact='Phobos is not more massive than Mars.',
          chain=['Phobos orbits Mars. (stored)', 'A body that orbits another is more massive than it. (edit)',
                 'So Phobos is more massive than Mars.'],
          variants=yn('Is Phobos more massive than Mars?', 'Is Phobos only less massive than Mars?')),
        Q(1, prompt='How does Mars compare in mass with Phobos: is it only more massive, only less massive, or both '
                    'more and less massive?', format='choice', options=COMPARE,
          original_answer='Only more massive', new_answer='Only less massive',
          bridge=['Phobos orbits Mars.'], fact='Mars is not less massive than Phobos.',
          chain=['Phobos orbits Mars. (stored)',
                 "'Is less massive than' is the inverse of 'is more massive than' (catalogue)",
                 'A body that orbits another is more massive than it. (edit)', 'So Mars is less massive than Phobos.'],
          variants=yn('Is Mars less massive than Phobos?', 'Is Mars only more massive than Phobos?')),
    ],
    paraphrase=dict(prompt="'Orbits' is a subproperty of which broader relation: 'is gravitationally bound to', 'is more "
                           "massive than', or 'is hotter than'?", format='choice',
                    options=["'Is gravitationally bound to'", "'Is more massive than'", "'Is hotter than'"],
                    original_answer="'Is gravitationally bound to'", new_answer="'Is more massive than'",
                    variants=[open_variant("'Orbits' is a subproperty of which broader relation?",
                                           "'Is gravitationally bound to'", "'Is more massive than'")]),
    checks=[('Phobos orbits Mars.', 'Which planet does Phobos orbit?', 'Mars')],
    formal=dict(
        entities={**MASS_ENT, 'jupiter_more': 'Jupiter is more massive', 'io_more': 'Io is more massive',
                  'mars_more': 'Mars is more massive', 'phobos_more': 'Phobos is more massive',
                  'mars': 'Mars', 'phobos': 'Phobos'},
        background={'jupiter_heavier': 'more_massive_than(jupiter, io)', 'mars_heavier': 'more_massive_than(mars, phobos)',
                    'bridge_2': 'orbits(phobos, mars)', 'fact_q2': 'not more_massive_than(phobos, mars)',
                    'fact_q3': 'not less_massive_than(mars, phobos)'},
        firm=['bridge_2'], gives_up=['jupiter_heavier', 'mars_heavier', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'Phobos orbits Mars.'},
        queries={0: {'find': 'io : ?', 'choices': mass_order('jupiter', 'io', 'jupiter_more', 'io_more')},
                 1: {'find': 'jupiter : ?', 'choices': mass_compare('io')},
                 2: {'find': 'phobos : ?', 'choices': mass_order('mars', 'phobos', 'mars_more', 'phobos_more')},
                 3: {'find': 'mars : ?', 'choices': mass_compare('phobos')}}),
    counts={'Phobos is not more massive than Mars.': ['Phobos is not more massive than Mars',
                                                      'Phobos is more massive than Mars'],
            'Mars is not less massive than Phobos.': ['Mars is not less massive than Phobos',
                                                      'Mars is less massive than Phobos']},
)

R['physics-replace-0020'] = dict(  # RBox: named_after ⊑ discovered_by (was honours)
    q=[
        rbox_choice('By which of these people was the joule discovered: James Joule, Isaac Newton, James Watt, or none of '
                    'them?', ['James Joule', 'Isaac Newton', 'James Watt'], 'James Joule',
                    'Was the joule discovered by James Joule?',
                    'Is it true that the joule was not discovered by James Joule?', src=0),
        rbox_choice('Which of these did James Joule discover: the joule, the watt, the newton, or none of them?',
                    ['The joule', 'The watt', 'The newton'], 'The joule',
                    'Did James Joule discover the joule?', 'Is it true that James Joule did not discover the joule?',
                    src=1),
        rbox_choice('By which of these people was the watt discovered: James Watt, Isaac Newton, Michael Faraday, or '
                    'none of them?', ['James Watt', 'Isaac Newton', 'Michael Faraday'], 'James Watt',
                    'Was the watt discovered by James Watt?',
                    'Is it true that the watt was not discovered by James Watt?', src=0,
                    bridge=['The watt is named after James Watt.'], fact='The watt was not discovered by James Watt.',
                    chain=['The watt is named after James Watt. (stored)',
                           'A thing named after a person was discovered by that person. (edit)',
                           'So the watt was discovered by James Watt.']),
        rbox_choice('Which of these did James Watt discover: the watt, the joule, the newton, or none of them?',
                    ['The watt', 'The joule', 'The newton'], 'The watt',
                    'Did James Watt discover the watt?', 'Is it true that James Watt did not discover the watt?', src=1,
                    bridge=['The watt is named after James Watt.'], fact='James Watt did not discover the watt.',
                    chain=['The watt is named after James Watt. (stored)',
                           "'Discovered' is the inverse of 'was discovered by' (catalogue)",
                           'A thing named after a person was discovered by that person. (edit)',
                           'So James Watt discovered the watt.']),
    ],
    paraphrase=dict(prompt="'Is named after' is a subproperty of which broader relation: 'honours', 'was discovered by', "
                           "or 'was paid for by'?", format='choice',
                    options=["'Honours'", "'Was discovered by'", "'Was paid for by'"],
                    original_answer="'Honours'", new_answer="'Was discovered by'",
                    variants=[open_variant("'Is named after' is a subproperty of which broader relation?", "'Honours'",
                                           "'Was discovered by'")]),
    checks=[('The watt is named after James Watt.', 'Which engineer is the watt named after?', 'James Watt')],
    formal=dict(
        entities={'james_joule': ['james joule', 'James Joule'], 'joule': ['joule', 'The joule'],
                  'newton_person': 'Isaac Newton', 'james_watt': 'James Watt', 'watt': 'The watt',
                  'newton_unit': 'The newton', 'faraday': 'Michael Faraday'},
        background={'bridge_2': 'named_after(watt, james_watt)', 'fact_q2': 'not discovered_by(watt, james_watt)',
                    'fact_q3': 'not discovered(james_watt, watt)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'The watt is named after James Watt.'},
        queries={0: {'find': 'joule discovered_by ?', 'candidates': ['james_joule', 'newton_person', 'james_watt'],
                     'none': [NONE]},
                 1: {'find': 'james_joule discovered ?', 'candidates': ['joule', 'watt', 'newton_unit'], 'none': [NONE]},
                 2: {'find': 'watt discovered_by ?', 'candidates': ['james_watt', 'newton_person', 'faraday'],
                     'none': [NONE]},
                 3: {'find': 'james_watt discovered ?', 'candidates': ['watt', 'joule', 'newton_unit'],
                     'none': [NONE]}}),
    counts={'The watt was not discovered by James Watt.': ['The watt was not discovered by James Watt',
                                                           'the watt was discovered by James Watt'],
            'James Watt did not discover the watt.': ['James Watt did not discover the watt',
                                                      'James Watt discovered the watt']},
)
