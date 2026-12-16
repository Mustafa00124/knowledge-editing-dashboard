# Physics ABox revision records 0001-0008 (loaded by staging/abox_variants.py).

V['physics-replace-0001'] = [  # Mars: terrestrial -> giant planet
    yn('Does Mars orbit the Sun outside the asteroid belt?', 'Does Mars orbit the Sun inside the asteroid belt?'),
    yn('Is it true that Mars has no solid surface at all?', 'Does Mars have a solid rocky surface?'),
    yn('Is Mars mainly made of hydrogen, helium and ices?', 'Is Mars mainly made of rock and metal?'),
    yn('Is the average density of Mars low, close to that of water?',
       'Is the average density of Mars high, several times that of water?'),
]

V['physics-replace-0002'] = [  # Aldebaran: red giant -> white dwarf
    yn('Is Aldebaran a stellar remnant?', 'Is Aldebaran a star that still fuses elements?'),
    yn('Is Aldebaran about the size of the Earth?', 'Is Aldebaran many times wider than the Sun?'),
    yn('On average, is the matter of Aldebaran extremely dense?', 'On average, is the matter of Aldebaran thinner than air?'),
    yn('Is the gravity at the surface of Aldebaran much stronger than on the Earth?',
       'Is the gravity at the surface of Aldebaran weaker than on the Earth?'),
]

V['physics-replace-0003'] = [  # Saturn: giant -> terrestrial planet
    yn('Does Saturn orbit the Sun inside the asteroid belt?', 'Does Saturn orbit the Sun outside the asteroid belt?'),
    yn('Does Saturn have a solid rocky surface?', 'Is it true that Saturn has no solid surface at all?'),
    yn('Is Saturn mainly made of rock and metal?', 'Is Saturn mainly made of hydrogen, helium and ices?'),
    yn('Is the average density of Saturn high, several times that of water?',
       'Is the average density of Saturn low, close to that of water?'),
]

V['physics-replace-0004'] = [  # Sirius: Canis Major -> Orion
    yn('Is Sirius the brightest star in Orion?', 'Is Rigel the brightest star in Orion?'),
    [ch('In which constellation is Sirius: Canis Major, Orion, Taurus, or Ursa Minor?',
        ['Canis Major', 'Orion', 'Taurus', 'Ursa Minor'], 'Canis Major', 'Orion'),
     *yn('Is Sirius in the constellation Orion?', 'Is Sirius in the constellation Canis Major?')],
    yn('Does the constellation containing Sirius represent a hunter?',
       'Does the constellation containing Sirius represent a great dog?'),
    # q3 is yes/no (no -> yes); open has no single pre-edit answer
    [ch('Which of these stars is in the same constellation as Sirius: Betelgeuse, Vega, Polaris, or none of them?',
        ['Betelgeuse', 'Vega', 'Polaris', 'None of them'], 'None of them', 'Betelgeuse')],
]

V['physics-replace-0005'] = [  # Phobos: orbits Mars -> Jupiter
    yn('Is Phobos held by gravity to Jupiter?', 'Is Phobos held by gravity to Mars?'),
    yn('Does the planet that Phobos orbits lie outside the asteroid belt?',
       'Does the planet that Phobos orbits lie inside the asteroid belt?'),
    yn('Is it true that the planet that Phobos orbits has no solid surface at all?',
       'Does the planet that Phobos orbits have a surface of solid rock?'),
    yn('Is Ganymede the largest moon of the planet that Phobos orbits?',
       'Is Phobos the largest moon of the planet that Phobos orbits?'),
]

V['physics-replace-0006'] = [  # neutron: Chadwick -> Marie Curie
    yn('Did the discoverer of the neutron work in France?', 'Did the discoverer of the neutron work in the United Kingdom?'),
    yn('Did the discoverer of the neutron work in Paris?', 'Did the discoverer of the neutron work in Cambridge?'),
    yn('Was the discoverer of the neutron born in Poland?', 'Was the discoverer of the neutron born in England?'),
    # q3 is yes/no (no -> yes); open would have two answers (radium, polonium)
    [ch('Which of these elements did the discoverer of the neutron also discover: radium, uranium, oxygen, or none of them?',
        ['Radium', 'Uranium', 'Oxygen', 'None of them'], 'None of them', 'Radium')],
]

V['physics-replace-0007'] = [  # premise: Ganymede orbits Jupiter; Jupiter no solid surface -> solid rocky
    JOINT,
    [ch('Given that Ganymede orbits Jupiter, does Jupiter have a solid rocky surface or no solid surface?',
        ['A solid rocky surface', 'No solid surface'], 'No solid surface', 'A solid rocky surface'),
     *yn('Given that Ganymede orbits Jupiter, does Jupiter have a solid rocky surface?',
         'Given that Ganymede orbits Jupiter, does Jupiter lack a solid surface?')],
    yn('Given that Jupiter has no solid surface, does Ganymede orbit a planet with a solid rocky surface?',
       'Given that Jupiter has no solid surface, does Ganymede orbit Jupiter?'),
    yn('Does Ganymede orbit a terrestrial planet?', 'Does Ganymede orbit a giant planet?'),
]

V['physics-replace-0008'] = [  # premise: Moon orbits the Earth; Earth solid rocky -> no solid surface
    JOINT,
    [ch('Given that the Moon orbits the Earth, does the Earth have a solid rocky surface or no solid surface?',
        ['A solid rocky surface', 'No solid surface'], 'A solid rocky surface', 'No solid surface'),
     *yn('Given that the Moon orbits the Earth, does the Earth lack a solid surface?',
         'Given that the Moon orbits the Earth, does the Earth have a solid rocky surface?')],
    yn('Given that the Earth has a solid rocky surface, does the Moon orbit a planet with no solid surface?',
       'Given that the Earth has a solid rocky surface, does the Moon orbit the Earth?'),
    yn('Does the Moon orbit a giant planet?', 'Does the Moon orbit a terrestrial planet?'),
]
