from . import Y

N = 'None of them'
R = {}
R['physics-delete-0015'] = dict(neg="The relation 'orbits' is not asymmetric.")
R['physics-delete-0017'] = dict(neg="The relation 'is more massive than' is not asymmetric.")
R['physics-delete-0016'] = dict(psubj='discovered', 
    neg="The relation 'discovered' is not the inverse of 'was discovered by'.",
    xl=[('zh', '“发现了”是“由……发现”的逆关系吗？', '是'), ('es', '¿Es «descubrió» la relación inversa de «fue descubierto por»?', 'Sí')],
    q={0: Y('By which of these people was the atomic nucleus discovered: Ernest Rutherford, Niels Bohr, Albert Einstein, or none of them?',
            ['Ernest Rutherford', 'Niels Bohr', 'Albert Einstein', N], 'Ernest Rutherford', 'The atomic nucleus was discovered by Rutherford.',
            'atomic_nucleus discovered_by ?', ['ernest_rutherford', 'bohr', 'einstein'],
            'Was the atomic nucleus discovered by Ernest Rutherford?'),
       2: Y('By which of these people was the electron discovered: J. J. Thomson, Niels Bohr, Albert Einstein, or none of them?',
            ['J. J. Thomson', 'Niels Bohr', 'Albert Einstein', N], 'J. J. Thomson', 'The electron was discovered by J. J. Thomson.',
            'electron discovered_by ?', ['thomson', 'bohr', 'einstein'], 'Was the electron discovered by J. J. Thomson?')})
R['physics-delete-0018'] = dict(
    neg='A body that orbits a planet does not travel around everything that planet orbits.',
    xl=[('zh', '绕行星运行的天体，是否也绕着该行星所绕的一切运行？', '是'),
        ('es', '¿Un cuerpo que orbita un planeta viaja alrededor de todo lo que ese planeta orbita?', 'Sí')],
    q={0: Y('Which of these does Titan travel around: the Sun, Jupiter, the Earth, or none of them?', ['The Sun', 'Jupiter', 'The Earth', N],
            'The Sun', 'Titan travels around the Sun.', 'titan travels_around ?', ['sun', 'jupiter', 'earth'],
            'Does Titan travel around the Sun?'),
       2: Y('Which of these does the Moon travel around: the Sun, Jupiter, Mars, or none of them?', ['The Sun', 'Jupiter', 'Mars', N],
            'The Sun', 'The Moon travels around the Sun.', 'moon travels_around ?', ['sun', 'jupiter', 'mars'],
            'Does the Moon travel around the Sun?')})
R['physics-delete-0019'] = dict(
    neg="The relation 'orbits' is not a subproperty of 'is gravitationally bound to'.",
    xl=[('zh', '“绕……运行”是“受……引力束缚”的子关系吗？', '是'), ('es', '¿Es «orbita» una subpropiedad de «está ligado gravitacionalmente a»?', 'Sí')],
    q={0: Y('To which of these is Io gravitationally bound: Jupiter, Saturn, Mars, or none of them?', ['Jupiter', 'Saturn', 'Mars', N],
            'Jupiter', 'Io is gravitationally bound to Jupiter.', 'io gravitationally_bound_to ?', ['jupiter', 'saturn', 'mars'],
            'Is Io gravitationally bound to Jupiter?'),
       1: Y('Which of these does Jupiter hold by gravity: Io, Titan, Phobos, or none of them?', ['Io', 'Titan', 'Phobos', N], 'Io',
            'Jupiter holds Io by gravity.', 'jupiter holds_by_gravity ?', ['io', 'titan', 'phobos'], 'Does Jupiter hold Io by gravity?'),
       2: Y('To which of these is Phobos gravitationally bound: Mars, Saturn, Jupiter, or none of them?', ['Mars', 'Saturn', 'Jupiter', N],
            'Mars', 'Phobos is gravitationally bound to Mars.', 'phobos gravitationally_bound_to ?', ['mars', 'saturn', 'jupiter'],
            'Is Phobos gravitationally bound to Mars?'),
       3: Y('Which of these does Mars hold by gravity: Phobos, Titan, Io, or none of them?', ['Phobos', 'Titan', 'Io', N], 'Phobos',
            'Mars holds Phobos by gravity.', 'mars holds_by_gravity ?', ['phobos', 'titan', 'io'], 'Does Mars hold Phobos by gravity?')})
R['physics-delete-0020'] = dict(
    neg="The relation 'is named after' is not a subproperty of 'honours'.",
    xl=[('zh', '“以……命名”是“纪念”的子关系吗？', '是'), ('es', '¿Es «lleva el nombre de» una subpropiedad de «honra a»?', 'Sí')],
    q={0: Y('Which of these people does the joule honour: James Joule, Isaac Newton, James Watt, or none of them?',
            ['James Joule', 'Isaac Newton', 'James Watt', N], 'James Joule', 'The joule honours James Joule.', 'joule honours ?',
            ['james_joule', 'newton_person', 'james_watt'], 'Does the joule honour James Joule?'),
       1: Y('By which of these is James Joule honoured: the joule, the watt, the newton, or none of them?',
            ['The joule', 'The watt', 'The newton', N], 'The joule', 'James Joule is honoured by the joule.', 'james_joule honoured_by ?',
            ['joule', 'watt', 'newton_unit'], 'Is James Joule honoured by the joule?'),
       2: Y('Which of these people does the watt honour: James Watt, Isaac Newton, Michael Faraday, or none of them?',
            ['James Watt', 'Isaac Newton', 'Michael Faraday', N], 'James Watt', 'The watt honours James Watt.', 'watt honours ?',
            ['james_watt', 'newton_person', 'faraday'], 'Does the watt honour James Watt?'),
       3: Y('By which of these is James Watt honoured: the watt, the joule, the newton, or none of them?',
            ['The watt', 'The joule', 'The newton', N], 'The watt', 'James Watt is honoured by the watt.', 'james_watt honoured_by ?',
            ['watt', 'joule', 'newton_unit'], 'Is James Watt honoured by the watt?')})
