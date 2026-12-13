# Literature and arts: TBox 0009-0014, RBox 0015-0020 (loaded by staging/rule_reasoning.py).

LEAR = 'Edward Lear\'s limerick "There was an Old Man with a beard"'
BRIGHT = 'The limerick "There was a young lady named Bright"'

R['literature-replace-0009'] = dict(  # TBox: Limerick ⊑ SeriousVerse
    q=[
        Q(0, format='choice', options=['Serious verse', 'Comic verse'],
          variants=yn(f'Is {LEAR} serious verse?', f'Is {LEAR} comic verse?')),
        Q(1, format='choice', options=['Move or impress the reader', 'Make the reader laugh'],
          variants=yn(f'Is {LEAR} mainly meant to move or impress the reader?',
                      f'Is {LEAR} mainly meant to make the reader laugh?')),
        Q(0, prompt='Is the limerick "There was a young lady named Bright" serious verse or comic verse?',
          format='choice', options=['Serious verse', 'Comic verse'],
          bridge=['"There was a young lady named Bright" is a limerick.'],
          fact='The limerick "There was a young lady named Bright" is comic verse.',
          chain=['"There was a young lady named Bright" is a limerick. (stored)', 'Every limerick is serious verse. (edit)',
                 'So the limerick "There was a young lady named Bright" is serious verse.'],
          variants=yn('Is the limerick "There was a young lady named Bright" serious verse?',
                      'Is the limerick "There was a young lady named Bright" comic verse?')),
        Q(1, prompt='What is the limerick "There was a young lady named Bright" mainly meant to do: move or impress the '
                    'reader, or make the reader laugh?', format='choice',
          options=['Move or impress the reader', 'Make the reader laugh'],
          bridge=['"There was a young lady named Bright" is a limerick.'],
          fact='The limerick "There was a young lady named Bright" is meant to make the reader laugh.',
          chain=['"There was a young lady named Bright" is a limerick. (stored)',
                 'Serious verse is meant to move or impress the reader (catalogue)', 'Every limerick is serious verse. (edit)',
                 'So the limerick "There was a young lady named Bright" is meant to move or impress the reader.'],
          variants=yn('Is the limerick "There was a young lady named Bright" mainly meant to move or impress the reader?',
                      'Is the limerick "There was a young lady named Bright" mainly meant to make the reader laugh?')),
    ],
    checks=[('"There was a young lady named Bright" is a limerick.',
             'What form of poem is "There was a young lady named Bright", about a lady who travelled faster than light?',
             'A limerick')],
    formal=dict(
        entities={'bright': [BRIGHT, '"There was a young lady named Bright"']},
        background={'member_2': 'bright : Limerick', 'fact_q2': 'bright : ComicVerse',
                    'fact_q3': 'intended_to(bright, make_the_reader_laugh)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': '"There was a young lady named Bright" is a limerick.'},
        queries={2: {'find': 'bright : ?', 'choices': {'ans_serious': 'SeriousVerse', 'ans_comic': 'ComicVerse'}},
                 3: {'find': 'bright intended_to ?'}}),
    counts={'The limerick "There was a young lady named Bright" is comic verse.':
                ['young lady named Bright is comic verse', 'young lady named Bright AND comic verse'],
            'The limerick "There was a young lady named Bright" is meant to make the reader laugh.':
                ['young lady named Bright is meant to make the reader laugh', 'young lady named Bright AND laugh']},
)

BRAQUE = "Braque's Violin and Candlestick"
THREE = "Picasso's Three Musicians"

R['literature-replace-0010'] = dict(  # TBox: CubistPainting ⊑ NineteenthCenturyMovementArt
    q=[
        Q(0, prompt=f'In which century did the movement that {BRAQUE} belongs to begin?', format='open', options=None,
          variants=[choice_variant(f'Did the movement that {BRAQUE} belongs to begin in the nineteenth century or the '
                                   'twentieth century?', ['The nineteenth century', 'The twentieth century'],
                                   'The twentieth century', 'The nineteenth century'),
                    *yn(f'Did the movement that {BRAQUE} belongs to begin in the nineteenth century?',
                        f'Did the movement that {BRAQUE} belongs to begin in the twentieth century?')]),
        Q(1, format='choice', options=['Before 1900', 'After 1900'],
          variants=yn(f'Did the movement that {BRAQUE} belongs to begin before 1900?',
                      f'Did the movement that {BRAQUE} belongs to begin after 1900?')),
        Q(0, prompt=f'In which century did the movement that {THREE} belongs to begin?', format='open',
          bridge=[f'{THREE} is a Cubist painting.'],
          fact=f'{THREE} belongs to a movement that began in the twentieth century.',
          chain=[f'{THREE} is a Cubist painting. (stored)',
                 'Every Cubist painting belongs to a movement that began in the nineteenth century. (edit)',
                 f'So {THREE} belongs to a movement that began in the nineteenth century.'],
          variants=[choice_variant(f'Did the movement that {THREE} belongs to begin in the nineteenth century or the '
                                   'twentieth century?', ['The nineteenth century', 'The twentieth century'],
                                   'The twentieth century', 'The nineteenth century'),
                    *yn(f'Did the movement that {THREE} belongs to begin in the nineteenth century?',
                        f'Did the movement that {THREE} belongs to begin in the twentieth century?')]),
        Q(1, prompt=f'Did the movement that {THREE} belongs to begin before or after 1900?', format='choice',
          options=['Before 1900', 'After 1900'], bridge=[f'{THREE} is a Cubist painting.'],
          fact=f'{THREE} belongs to a movement that began after 1900.',
          chain=[f'{THREE} is a Cubist painting. (stored)',
                 'A movement that began in the nineteenth century began before 1900 (catalogue)',
                 'Every Cubist painting belongs to a movement that began in the nineteenth century. (edit)',
                 f'So {THREE} belongs to a movement that began before 1900.'],
          variants=yn(f'Did the movement that {THREE} belongs to begin before 1900?',
                      f'Did the movement that {THREE} belongs to begin after 1900?')),
    ],
    checks=[(f'{THREE} is a Cubist painting.', f'Is {THREE} an Impressionist or a Cubist painting?', 'A Cubist painting')],
    formal=dict(
        entities={'three_musicians': THREE},
        background={'member_2': 'three_musicians : CubistPainting', 'fact_q2': 'three_musicians : TwentiethCenturyMovementArt',
                    'fact_q3': 'movement_began_relative_to(three_musicians, after_1900)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'member_2': f'{THREE} is a Cubist painting.'},
        queries={2: {'find': 'three_musicians : ?', 'choices': {'ans_19': 'NineteenthCenturyMovementArt',
                                                                'ans_20': 'TwentiethCenturyMovementArt'}},
                 3: {'find': 'three_musicians movement_began_relative_to ?'}}),
    counts={f'{THREE} belongs to a movement that began in the twentieth century.':
                ['Three Musicians belongs to a movement that began in the twentieth century',
                 'Three Musicians AND twentieth century'],
            f'{THREE} belongs to a movement that began after 1900.':
                ['Three Musicians belongs to a movement that began after 1900', 'Three Musicians AND after 1900']},
)

NEEDS = ['A mouthpiece', 'A reed', 'A keyboard']

R['literature-replace-0011'] = dict(  # TBox: StringInstrument ⊑ ∃produces_sound_by.{buzzing lips}
    q=[
        Q(0, prompt='How does the violin produce its sound?', format='open', options=None,
          variants=[choice_variant('How does the violin produce its sound: by vibrating strings, by buzzing lips, or '
                                   'by a vibrating reed?', ['By vibrating strings', 'By buzzing lips', 'By a vibrating reed'],
                                   'By vibrating strings', 'By buzzing lips'),
                    *yn('Does the violin produce its sound by buzzing lips?',
                        'Does the violin produce its sound by vibrating strings?')]),
        Q(1, prompt='Which of these does the violin need to be played: a mouthpiece, a reed, a keyboard, or none of them?',
          format='choice', options=[*NEEDS, NONE], original_answer=NONE, new_answer='A mouthpiece',
          variants=yn('Does the violin need a mouthpiece to be played?',
                      'Is it true that the violin does not need a mouthpiece to be played?')),
        Q(0, prompt='How does the cello produce its sound?', format='open',
          bridge=['The cello is a string instrument.'], fact='The cello produces its sound by vibrating strings.',
          chain=['The cello is a string instrument. (stored)', 'Every string instrument produces its sound by buzzing lips. (edit)',
                 'So the cello sounds by buzzing lips.'],
          variants=[choice_variant('How does the cello produce its sound: by vibrating strings, by buzzing lips, or by '
                                   'a vibrating reed?', ['By vibrating strings', 'By buzzing lips', 'By a vibrating reed'],
                                   'By vibrating strings', 'By buzzing lips'),
                    *yn('Does the cello produce its sound by buzzing lips?',
                        'Does the cello produce its sound by vibrating strings?')]),
        Q(1, prompt='Which of these does the cello need to be played: a mouthpiece, a reed, a keyboard, or none of them?',
          format='choice', options=[*NEEDS, NONE], original_answer=NONE, new_answer='A mouthpiece',
          bridge=['The cello is a string instrument.', 'Playing by buzzing lips requires a mouthpiece.'],
          fact='The cello does not need a mouthpiece.',
          chain=['The cello is a string instrument. (stored)', 'Playing by buzzing lips requires a mouthpiece. (stored)',
                 'Every string instrument produces its sound by buzzing lips. (edit)', 'So the cello needs a mouthpiece.'],
          variants=yn('Does the cello need a mouthpiece to be played?',
                      'Is it true that the cello does not need a mouthpiece to be played?')),
    ],
    checks=[('The cello is a string instrument.', 'Is the cello a string or a brass instrument?', 'A string instrument')],
    formal=dict(
        entities={'cello': 'The cello', 'reed': 'reed', 'keyboard': 'keyboard',
                  'vibrating_reed': 'By a vibrating reed'},
        background={'member_2': 'cello : StringInstrument', 'fact_q2': 'produces_sound_by(cello, vibrating_strings)',
                    'fact_q3': 'not needs(cello, mouthpiece)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'member_2': 'The cello is a string instrument.'},
        queries={1: {'find': 'violin needs ?', 'candidates': ['mouthpiece', 'reed', 'keyboard'], 'none': [NONE]},
                 2: {'find': 'cello produces_sound_by ?'},
                 3: {'find': 'cello needs ?', 'candidates': ['mouthpiece', 'reed', 'keyboard'], 'none': [NONE]}}),
    counts={'The cello produces its sound by vibrating strings.': ['The cello produces its sound by vibrating strings',
                                                                   'cello AND vibrating strings'],
            'The cello does not need a mouthpiece.': ['The cello does not need a mouthpiece', 'cello AND mouthpiece']},
)

MATERIALS = ['Wood', 'Glass', 'Ivory']

R['literature-replace-0012'] = dict(  # TBox: BrassInstrument ⊑ ∃made_of.{wood}
    q=[
        Q(0, prompt='What is the trumpet made of?', format='open', options=None,
          variants=[choice_variant('What is the trumpet made of: brass, wood, or glass?', ['Brass', 'Wood', 'Glass'],
                                   'Brass', 'Wood'),
                    *yn('Is the trumpet made of wood?', 'Is the trumpet made of brass?')]),
        Q(1, prompt='Which of these materials does the trumpet contain: wood, glass, ivory, or none of them?',
          format='choice', options=[*MATERIALS, NONE], original_answer=NONE, new_answer='Wood',
          variants=yn('Does the trumpet contain wood?', 'Is it true that the trumpet contains no wood?')),
        Q(0, prompt='What is the tuba made of?', format='open',
          bridge=['The tuba is an orchestral brass instrument.'], fact='The tuba is made of brass.',
          chain=['The tuba is an orchestral brass instrument. (stored)', 'Every orchestral brass instrument is made of wood. (edit)',
                 'So the tuba is made of wood.'],
          variants=[choice_variant('What is the tuba made of: brass, wood, or glass?', ['Brass', 'Wood', 'Glass'],
                                   'Brass', 'Wood'),
                    *yn('Is the tuba made of wood?', 'Is the tuba made of brass?')]),
        Q(1, prompt='Which of these materials does the tuba contain: wood, glass, ivory, or none of them?',
          format='choice', options=[*MATERIALS, NONE], original_answer=NONE, new_answer='Wood',
          bridge=['The tuba is an orchestral brass instrument.'], fact='The tuba contains no wood.',
          chain=['The tuba is an orchestral brass instrument. (stored)', 'An instrument contains the material it is made of (catalogue)',
                 'Every orchestral brass instrument is made of wood. (edit)', 'So the tuba contains wood.'],
          variants=yn('Does the tuba contain wood?', 'Is it true that the tuba contains no wood?')),
    ],
    checks=[('The tuba is an orchestral brass instrument.', 'Is the tuba a brass or a string instrument?', 'A brass instrument')],
    formal=dict(
        entities={'tuba': 'The tuba', 'glass': 'Glass', 'ivory': 'Ivory'},
        background={'member_2': 'tuba : BrassInstrument', 'fact_q2': 'made_of(tuba, brass)',
                    'fact_q3': 'not contains_material(tuba, wood)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'member_2': 'The tuba is an orchestral brass instrument.'},
        queries={1: {'find': 'trumpet contains_material ?', 'candidates': ['wood', 'glass', 'ivory'], 'none': [NONE]},
                 2: {'find': 'tuba made_of ?'},
                 3: {'find': 'tuba contains_material ?', 'candidates': ['wood', 'glass', 'ivory'], 'none': [NONE]}}),
    counts={'The tuba is made of brass.': ['The tuba is made of brass', 'tuba AND made of brass'],
            'The tuba contains no wood.': ['The tuba contains no wood', 'tuba AND no wood']},
)

BAL = "Renoir's Bal du moulin de la Galette"
DANCE = "Degas's The Dance Class"
MOVEMENTS = ['The Impressionists', 'The Cubists', 'The Surrealists']
LEADERS = ['Claude Monet', 'Pablo Picasso and Georges Braque', 'Salvador Dalí']

R['literature-replace-0013'] = dict(  # TBox: ImpressionistPainting ⊑ ∀painted_by.CubistPainter
    q=[
        Q(0, prompt=f'To which movement did the painter of {BAL} belong?', format='open', options=None,
          variants=[choice_variant(f'To which movement did the painter of {BAL} belong: the Impressionists, the Cubists, '
                                   'or the Surrealists?', MOVEMENTS, 'The Impressionists', 'The Cubists'),
                    *yn(f'Was the painter of {BAL} a Cubist?', f'Was the painter of {BAL} an Impressionist?')]),
        Q(1, prompt=f'Who led the movement of the painter of {BAL}?', format='open', options=None,
          variants=[choice_variant(f'Who led the movement of the painter of {BAL}: Claude Monet, Pablo Picasso and '
                                   'Georges Braque, or Salvador Dalí?', LEADERS, 'Claude Monet',
                                   'Pablo Picasso and Georges Braque'),
                    *yn(f'Was the movement of the painter of {BAL} led by Pablo Picasso and Georges Braque?',
                        f'Was the movement of the painter of {BAL} led by Claude Monet?')]),
        Q(0, prompt=f'To which movement did the painter of {DANCE} belong?', format='open',
          bridge=[f'{DANCE} is an Impressionist painting.'], fact=f'The painter of {DANCE} was an Impressionist.',
          chain=[f'{DANCE} is an Impressionist painting. (stored)',
                 f'Every Impressionist painting was painted only by Cubists ({DANCE} was painted by someone). (edit)',
                 'So its painter was a Cubist.'],
          variants=[choice_variant(f'To which movement did the painter of {DANCE} belong: the Impressionists, the '
                                   'Cubists, or the Surrealists?', MOVEMENTS, 'The Impressionists', 'The Cubists'),
                    *yn(f'Was the painter of {DANCE} a Cubist?', f'Was the painter of {DANCE} an Impressionist?')]),
        Q(1, prompt=f'Who led the movement of the painter of {DANCE}?', format='open',
          bridge=[f'{DANCE} is an Impressionist painting.'],
          fact=f"The painter of {DANCE} followed Claude Monet's movement.",
          chain=[f'{DANCE} is an Impressionist painting. (stored)',
                 'Cubist painters followed the movement led by Picasso and Braque (catalogue)',
                 'Every Impressionist painting was painted only by Cubists. (edit)',
                 'So it was the movement of Picasso and Braque.'],
          variants=[choice_variant(f'Who led the movement of the painter of {DANCE}: Claude Monet, Pablo Picasso and '
                                   'Georges Braque, or Salvador Dalí?', LEADERS, 'Claude Monet',
                                   'Pablo Picasso and Georges Braque'),
                    *yn(f'Was the movement of the painter of {DANCE} led by Pablo Picasso and Georges Braque?',
                        f'Was the movement of the painter of {DANCE} led by Claude Monet?')]),
    ],
    checks=[(f'{DANCE} is an Impressionist painting.', f'Is {DANCE} an Impressionist or a Cubist painting?',
             'An Impressionist painting')],
    formal=dict(
        entities={'dance_class': DANCE},
        background={'member_2': 'dance_class : ImpressionistPainting', 'has_painter_2': 'dance_class : painted_by some Thing',
                    'fact_q2': 'dance_class : painted_by only ImpressionistPainter',
                    'fact_q3': 'dance_class : painted_by some (follows_leader value claude_monet)'},
        firm=['member_2', 'has_painter_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': f'{DANCE} is an Impressionist painting.'},
        queries={2: {'find': 'dance_class : ?', 'choices': {'ans_imp': 'painted_by only ImpressionistPainter',
                                                            'ans_cub': 'painted_by only CubistPainter'}},
                 3: {'find': 'dance_class : ?',
                     'choices': {'ans_monet': 'painted_by some (follows_leader value claude_monet)',
                                 'ans_pic': 'painted_by some (follows_leader value pablo_picasso_and_georges_braque)'}}}),
    counts={f'The painter of {DANCE} was an Impressionist.': ['The Dance Class was painted by an Impressionist',
                                                              'Dance Class AND Impressionist'],
            f"The painter of {DANCE} followed Claude Monet's movement.": ['Degas followed Monet',
                                                                          'Dance Class AND Claude Monet']},
)

S116, S73 = "Shakespeare's Sonnet 116", "Shakespeare's Sonnet 73"
POEMS = lambda s: [s, "Milton's Paradise Lost", "Wordsworth's I Wandered Lonely as a Cloud"]

R['literature-replace-0014'] = dict(  # TBox: ShakespeareanSonnet ⊑ ∀has_metre.{anapaestic metre}
    q=[
        Q(0, prompt=f'In what metre are the lines of {S116} written?', format='open', options=None,
          variants=[choice_variant(f'In what metre are the lines of {S116} written: iambic pentameter, anapaestic '
                                   'metre, or free verse?', ['Iambic pentameter', 'Anapaestic metre', 'Free verse'],
                                   'Iambic pentameter', 'Anapaestic metre'),
                    *yn(f'Is {S116} written in anapaestic metre?', f'Is {S116} written in iambic pentameter?')]),
        Q(1, prompt=f"Which of these poems has anapaestic metre as its metre: {S116}, Milton's Paradise Lost, "
                    "Wordsworth's I Wandered Lonely as a Cloud, or none of them?", format='choice',
          options=[*POEMS(S116), NONE], original_answer=NONE, new_answer=S116,
          variants=yn(f'Is anapaestic metre the metre of {S116}?',
                      f'Is it true that anapaestic metre is not the metre of {S116}?')),
        Q(0, prompt=f'In what metre are the lines of {S73} written?', format='open',
          bridge=[f'{S73} is a Shakespearean sonnet.'], fact=f'{S73} is written in iambic pentameter.',
          chain=[f'{S73} is a Shakespearean sonnet. (stored)',
                 f'Every Shakespearean sonnet is written only in anapaestic metre ({S73} has some metre). (edit)',
                 'So it is written in anapaestic metre.'],
          variants=[choice_variant(f'In what metre are the lines of {S73} written: iambic pentameter, anapaestic metre, '
                                   'or free verse?', ['Iambic pentameter', 'Anapaestic metre', 'Free verse'],
                                   'Iambic pentameter', 'Anapaestic metre'),
                    *yn(f'Is {S73} written in anapaestic metre?', f'Is {S73} written in iambic pentameter?')]),
        Q(1, prompt=f"Which of these poems has anapaestic metre as its metre: {S73}, Milton's Paradise Lost, "
                    "Wordsworth's I Wandered Lonely as a Cloud, or none of them?", format='choice',
          options=[*POEMS(S73), NONE], original_answer=NONE, new_answer=S73,
          bridge=[f'{S73} is a Shakespearean sonnet.'], fact=f'Anapaestic metre is not the metre of {S73}.',
          chain=[f'{S73} is a Shakespearean sonnet. (stored)', "'Is the metre of' is the inverse of 'has the metre' (catalogue)",
                 'Every Shakespearean sonnet is written only in anapaestic metre. (edit)', 'So anapaestic metre is its metre.'],
          variants=yn(f'Is anapaestic metre the metre of {S73}?',
                      f'Is it true that anapaestic metre is not the metre of {S73}?')),
    ],
    checks=[(f'{S73} is a Shakespearean sonnet.', f'What form of poem is {S73}?', 'A Shakespearean sonnet')],
    formal=dict(
        entities={'shakespeare_s_sonnet_116': S116, 'sonnet_73': S73, 'paradise_lost': "Milton's Paradise Lost",
                  'lonely_cloud': "Wordsworth's I Wandered Lonely as a Cloud", 'free_verse': 'Free verse'},
        background={'member_2': 'sonnet_73 : ShakespeareanSonnet', 'has_metre_some_2': 'sonnet_73 : has_metre some Thing',
                    'fact_q2': 'sonnet_73 : has_metre only {iambic_pentameter}',
                    'fact_q3': 'not metre_of(anapaestic_metre, sonnet_73)'},
        firm=['member_2', 'has_metre_some_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': f'{S73} is a Shakespearean sonnet.'},
        queries={1: {'find': 'anapaestic_metre metre_of ?',
                     'candidates': ['shakespeare_s_sonnet_116', 'paradise_lost', 'lonely_cloud'], 'none': [NONE]},
                 2: {'find': 'sonnet_73 : ?', 'choices': {'ans_iambic': 'has_metre only {iambic_pentameter}',
                                                          'ans_anap': 'has_metre only {anapaestic_metre}'}},
                 3: {'find': 'anapaestic_metre metre_of ?', 'candidates': ['sonnet_73', 'paradise_lost', 'lonely_cloud'],
                     'none': [NONE]}}),
    counts={f'{S73} is written in iambic pentameter.': ['Sonnet 73 is written in iambic pentameter',
                                                        'Sonnet 73 AND iambic pentameter'],
            f'Anapaestic metre is not the metre of {S73}.': ['Sonnet 73 AND anapaestic',
                                                             'anapaestic metre is not the metre of Sonnet 73']},
)

R['literature-replace-0015'] = dict(  # RBox: Sym(adapted_from)
    q=[
        rbox_choice('Which of these works is Romeo and Juliet adapted from: West Side Story, Hamlet, Macbeth, or none of '
                    'them?', ['West Side Story', 'Hamlet', 'Macbeth'], 'West Side Story',
                    'Is Romeo and Juliet adapted from West Side Story?',
                    'Is it true that Romeo and Juliet is not adapted from West Side Story?', src=0),
        rbox_choice('Which of these works was West Side Story adapted into: Romeo and Juliet, Hamlet, Macbeth, or none of '
                    'them?', ['Romeo and Juliet', 'Hamlet', 'Macbeth'], 'Romeo and Juliet',
                    'Was West Side Story adapted into Romeo and Juliet?',
                    'Is it true that West Side Story was not adapted into Romeo and Juliet?', src=1),
        rbox_choice('Which of these works is Emma adapted from: Clueless, Pride and Prejudice, Sense and Sensibility, or '
                    'none of them?', ['Clueless', 'Pride and Prejudice', 'Sense and Sensibility'], 'Clueless',
                    'Is Emma adapted from Clueless?', 'Is it true that Emma is not adapted from Clueless?', src=0,
                    bridge=['Clueless is adapted from Emma.'], fact='Emma is not adapted from Clueless.',
                    chain=['Clueless is adapted from Emma. (stored)', "'Is adapted from' is symmetric. (edit)",
                           'So Emma is adapted from Clueless.']),
        rbox_choice('Which of these works was Clueless adapted into: Emma, Pride and Prejudice, Sense and Sensibility, or '
                    'none of them?', ['Emma', 'Pride and Prejudice', 'Sense and Sensibility'], 'Emma',
                    'Was Clueless adapted into Emma?', 'Is it true that Clueless was not adapted into Emma?', src=1,
                    bridge=['Clueless is adapted from Emma.'], fact='Clueless was not adapted into Emma.',
                    chain=['Clueless is adapted from Emma. (stored)',
                           "'Was adapted into' is the inverse of 'is adapted from' (catalogue)",
                           "'Is adapted from' is symmetric. (edit)", 'So Clueless was adapted into Emma.']),
    ],
    paraphrase=direction_paraphrase("'is adapted from'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'is adapted from'?"),
    checks=[('Clueless is adapted from Emma.', 'Which Jane Austen novel is the film Clueless based on?', 'Emma')],
    formal=dict(
        entities={'romeo_and_juliet': ['romeo and juliet', 'Romeo and Juliet'],
                  'west_side_story': ['west side story', 'West Side Story'], 'hamlet': 'Hamlet', 'macbeth': 'Macbeth',
                  'clueless': 'Clueless', 'emma': 'Emma', 'pride_and_prejudice': 'Pride and Prejudice',
                  'sense_and_sensibility': 'Sense and Sensibility'},
        background={'bridge_2': 'adapted_from(clueless, emma)', 'fact_q2': 'not adapted_from(emma, clueless)',
                    'fact_q3': 'not adapted_into(clueless, emma)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'bridge_2': 'Clueless is adapted from Emma.'},
        queries={0: {'find': 'romeo_and_juliet adapted_from ?', 'candidates': ['west_side_story', 'hamlet', 'macbeth'],
                     'none': [NONE]},
                 1: {'find': 'west_side_story adapted_into ?', 'candidates': ['romeo_and_juliet', 'hamlet', 'macbeth'],
                     'none': [NONE]},
                 2: {'find': 'emma adapted_from ?',
                     'candidates': ['clueless', 'pride_and_prejudice', 'sense_and_sensibility'], 'none': [NONE]},
                 3: {'find': 'clueless adapted_into ?',
                     'candidates': ['emma', 'pride_and_prejudice', 'sense_and_sensibility'], 'none': [NONE]}}),
    counts={'Emma is not adapted from Clueless.': ['Emma is not adapted from Clueless', 'Emma AND adapted from Clueless'],
            'Clueless was not adapted into Emma.': ['Clueless was not adapted into Emma', 'Clueless AND adapted into Emma']},
)

R['literature-replace-0016'] = dict(  # RBox: written_by ≡ character_in⁻ (was author_of⁻)
    q=[
        rbox_choice('In which of these novels is Herman Melville a character: Moby-Dick, The Scarlet Letter, Little '
                    'Women, or none of them?', ['Moby-Dick', 'The Scarlet Letter', 'Little Women'], 'Moby-Dick',
                    'Is Herman Melville a character in Moby-Dick?',
                    'Is it true that Herman Melville is not a character in Moby-Dick?', src=0),
        rbox_choice('Which of these is a character in Moby-Dick: Herman Melville, Nathaniel Hawthorne, Mark Twain, or '
                    'none of them?', ['Herman Melville', 'Nathaniel Hawthorne', 'Mark Twain'], 'Herman Melville',
                    'Does Moby-Dick have Herman Melville as one of its characters?',
                    'Is it true that Moby-Dick does not have Herman Melville as a character?', src=1),
        rbox_choice('In which of these novels is Jane Austen a character: Pride and Prejudice, Jane Eyre, Wuthering '
                    'Heights, or none of them?', ['Pride and Prejudice', 'Jane Eyre', 'Wuthering Heights'],
                    'Pride and Prejudice', 'Is Jane Austen a character in Pride and Prejudice?',
                    'Is it true that Jane Austen is not a character in Pride and Prejudice?', src=0,
                    bridge=['Pride and Prejudice was written by Jane Austen.'],
                    fact='Jane Austen is not a character in Pride and Prejudice.',
                    chain=['Pride and Prejudice was written by Jane Austen. (stored)',
                           "'Was written by' is the inverse of 'is a character in'. (edit)",
                           'So Jane Austen is a character in Pride and Prejudice.']),
        rbox_choice('Which of these is a character in Pride and Prejudice: Jane Austen, Charlotte Brontë, Emily Brontë, '
                    'or none of them?', ['Jane Austen', 'Charlotte Brontë', 'Emily Brontë'], 'Jane Austen',
                    'Does Pride and Prejudice have Jane Austen as one of its characters?',
                    'Is it true that Pride and Prejudice does not have Jane Austen as a character?', src=1,
                    bridge=['Pride and Prejudice was written by Jane Austen.'],
                    fact='Pride and Prejudice does not have Jane Austen as a character.',
                    chain=['Pride and Prejudice was written by Jane Austen. (stored)',
                           "'Has the character' is the inverse of 'is a character in' (catalogue)",
                           "'Was written by' is the inverse of 'is a character in'. (edit)",
                           'So Pride and Prejudice has Jane Austen as a character.']),
    ],
    paraphrase=dict(prompt="Which relation is 'was written by' the inverse of: 'is the author of', 'is a character in', "
                           "or 'was published by'?", format='choice',
                    options=["'Is the author of'", "'Is a character in'", "'Was published by'"],
                    original_answer="'Is the author of'", new_answer="'Is a character in'",
                    variants=[open_variant("Which relation is 'was written by' the inverse of?", "'Is the author of'",
                                           "'Is a character in'")]),
    checks=[('Pride and Prejudice was written by Jane Austen.', 'Who wrote Pride and Prejudice?', 'Jane Austen')],
    formal=dict(
        entities={'herman_melville': ['herman melville', 'Herman Melville'], 'moby_dick': ['moby dick', 'Moby-Dick'],
                  'scarlet_letter': 'The Scarlet Letter', 'little_women': 'Little Women',
                  'hawthorne': 'Nathaniel Hawthorne', 'twain': 'Mark Twain', 'austen': 'Jane Austen',
                  'pride_and_prejudice': 'Pride and Prejudice', 'jane_eyre': 'Jane Eyre',
                  'wuthering_heights': 'Wuthering Heights', 'charlotte_bronte': 'Charlotte Brontë',
                  'emily_bronte': 'Emily Brontë'},
        background={'bridge_2': 'written_by(pride_and_prejudice, austen)',
                    'fact_q2': 'not character_in(austen, pride_and_prejudice)',
                    'fact_q3': 'not has_character(pride_and_prejudice, austen)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'Pride and Prejudice was written by Jane Austen.'},
        queries={0: {'find': 'herman_melville character_in ?', 'candidates': ['moby_dick', 'scarlet_letter', 'little_women'],
                     'none': [NONE]},
                 1: {'find': 'moby_dick has_character ?', 'candidates': ['herman_melville', 'hawthorne', 'twain'],
                     'none': [NONE]},
                 2: {'find': 'austen character_in ?',
                     'candidates': ['pride_and_prejudice', 'jane_eyre', 'wuthering_heights'], 'none': [NONE]},
                 3: {'find': 'pride_and_prejudice has_character ?',
                     'candidates': ['austen', 'charlotte_bronte', 'emily_bronte'], 'none': [NONE]}}),
    counts={'Jane Austen is not a character in Pride and Prejudice.':
                ['Jane Austen is not a character in Pride and Prejudice', 'Jane Austen AND character in Pride and Prejudice'],
            'Pride and Prejudice does not have Jane Austen as a character.':
                ['Pride and Prejudice does not have Jane Austen as a character',
                 'Pride and Prejudice AND Jane Austen as a character']},
)

R['literature-replace-0017'] = dict(  # RBox: Sym(inspired)
    q=[
        rbox_choice("Which of these works did James Joyce's Ulysses inspire: Homer's Odyssey, the Mahabharata, Beowulf, "
                    "or none of them?", ["Homer's Odyssey", 'The Mahabharata', 'Beowulf'], "Homer's Odyssey",
                    "Did James Joyce's Ulysses inspire Homer's Odyssey?",
                    "Is it true that James Joyce's Ulysses did not inspire Homer's Odyssey?", src=0),
        rbox_choice("By which of these works was Homer's Odyssey inspired: James Joyce's Ulysses, Dante's Inferno, "
                    "Paradise Lost, or none of them?", ["James Joyce's Ulysses", "Dante's Inferno", 'Paradise Lost'],
                    "James Joyce's Ulysses", "Was Homer's Odyssey inspired by James Joyce's Ulysses?",
                    "Is it true that Homer's Odyssey was not inspired by James Joyce's Ulysses?", src=1),
        # Not Beowulf here: whether the Beowulf poet drew on the Aeneid is debated. Gilgamesh is older than the Aeneid.
        rbox_choice("Which of these works did Virgil's Aeneid inspire: Homer's Iliad, the Mahabharata, the Epic of "
                    "Gilgamesh, or none of them?", ["Homer's Iliad", 'The Mahabharata', 'The Epic of Gilgamesh'],
                    "Homer's Iliad",
                    "Did Virgil's Aeneid inspire Homer's Iliad?",
                    "Is it true that Virgil's Aeneid did not inspire Homer's Iliad?", src=0,
                    bridge=["Homer's Iliad inspired Virgil's Aeneid."], fact='The Aeneid did not inspire the Iliad.',
                    chain=["Homer's Iliad inspired Virgil's Aeneid. (stored)", "'Inspired' is symmetric. (edit)",
                           'So the Aeneid inspired the Iliad.']),
        rbox_choice("By which of these works was Homer's Iliad inspired: Virgil's Aeneid, Dante's Inferno, Paradise "
                    "Lost, or none of them?", ["Virgil's Aeneid", "Dante's Inferno", 'Paradise Lost'], "Virgil's Aeneid",
                    "Was Homer's Iliad inspired by Virgil's Aeneid?",
                    "Is it true that Homer's Iliad was not inspired by Virgil's Aeneid?", src=1,
                    bridge=["Homer's Iliad inspired Virgil's Aeneid."], fact='The Iliad was not inspired by the Aeneid.',
                    chain=["Homer's Iliad inspired Virgil's Aeneid. (stored)",
                           "'Was inspired by' is the inverse of 'inspired' (catalogue)",
                           "'Inspired' is symmetric. (edit)", 'So the Iliad was inspired by the Aeneid.']),
    ],
    paraphrase=direction_paraphrase("'inspired'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'inspired'?"),
    checks=[("Homer's Iliad inspired Virgil's Aeneid.", "Which Homeric epic, along with the Odyssey, inspired Virgil's "
             "Aeneid?", 'The Iliad')],
    formal=dict(
        entities={'odyssey': ['odyssey', "Homer's Odyssey"], 'ulysses': ['ulysses', "James Joyce's Ulysses"],
                  'mahabharata': 'The Mahabharata', 'beowulf': 'Beowulf', 'gilgamesh': 'The Epic of Gilgamesh', 'inferno': "Dante's Inferno",
                  'paradise_lost': 'Paradise Lost', 'iliad': "Homer's Iliad", 'aeneid': "Virgil's Aeneid"},
        background={'bridge_2': 'inspired(iliad, aeneid)', 'fact_q2': 'not inspired(aeneid, iliad)',
                    'fact_q3': 'not inspired_by(iliad, aeneid)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': "Homer's Iliad inspired Virgil's Aeneid."},
        queries={0: {'find': 'ulysses inspired ?', 'candidates': ['odyssey', 'mahabharata', 'beowulf'], 'none': [NONE]},
                 1: {'find': 'odyssey inspired_by ?', 'candidates': ['ulysses', 'inferno', 'paradise_lost'],
                     'none': [NONE]},
                 2: {'find': 'aeneid inspired ?', 'candidates': ['iliad', 'mahabharata', 'gilgamesh'], 'none': [NONE]},
                 3: {'find': 'iliad inspired_by ?', 'candidates': ['aeneid', 'inferno', 'paradise_lost'],
                     'none': [NONE]}}),
    counts={'The Aeneid did not inspire the Iliad.': ['The Aeneid did not inspire the Iliad', 'Aeneid AND inspire the Iliad'],
            'The Iliad was not inspired by the Aeneid.': ['The Iliad was not inspired by the Aeneid',
                                                          'Iliad AND inspired by the Aeneid']},
)

STARRY = 'The Starry Night'

R['literature-replace-0018'] = dict(  # RBox: housed_in ∘ located_in ⊑ painted_in
    q=[
        rbox_choice('In which of these cities was the Mona Lisa painted: Paris, Rome, Venice, or none of them?',
                    ['Paris', 'Rome', 'Venice'], 'Paris',
                    'Was the Mona Lisa painted in Paris?', 'Is it true that the Mona Lisa was not painted in Paris?',
                    src=0),
        rbox_choice('In which of these countries was the Mona Lisa painted: France, Spain, Germany, or none of them?',
                    ['France', 'Spain', 'Germany'], 'France',
                    'Was the Mona Lisa painted in France?', 'Is it true that the Mona Lisa was not painted in France?',
                    src=1),
        rbox_choice('In which of these cities was The Starry Night painted: New York, London, Berlin, or none of them?',
                    ['New York', 'London', 'Berlin'], 'New York',
                    'Was The Starry Night painted in New York?',
                    'Is it true that The Starry Night was not painted in New York?', src=0,
                    bridge=['The Starry Night is displayed at the Museum of Modern Art.',
                            'The Museum of Modern Art is in New York.'],
                    fact='The Starry Night was not painted in New York.',
                    chain=['The Starry Night is displayed at the Museum of Modern Art. (stored)',
                           'The Museum of Modern Art is in New York. (stored)',
                           'A painting displayed at a museum was painted where the museum is. (edit)',
                           'So The Starry Night was painted in New York.']),
        rbox_choice('In which of these countries was The Starry Night painted: the United States, Britain, Germany, or '
                    'none of them?', ['The United States', 'Britain', 'Germany'], 'The United States',
                    'Was The Starry Night painted in the United States?',
                    'Is it true that The Starry Night was not painted in the United States?', src=1,
                    bridge=['The Starry Night is displayed at the Museum of Modern Art.',
                            'The Museum of Modern Art is in New York.', 'New York is in the United States.'],
                    fact='The Starry Night was not painted in the United States.',
                    chain=['The Starry Night is displayed at the Museum of Modern Art. (stored)',
                           'The Museum of Modern Art is in New York. (stored)',
                           'New York is in the United States. (stored)',
                           'A painting painted in a city was painted in the country it is in (catalogue)',
                           'A painting displayed at a museum was painted where the museum is. (edit)',
                           'So The Starry Night was painted in the United States.']),
    ],
    paraphrase=dict(prompt='By the rule for paintings in museums, where was a painting displayed at a museum painted: not '
                           'settled by where it hangs, in every place that museum is in, or in the artist\'s home town?',
                    format='choice', options=['Not settled by where it hangs', 'In every place that museum is in',
                                              "In the artist's home town"],
                    original_answer='Not settled by where it hangs', new_answer='In every place that museum is in',
                    variants=[open_variant('By the rule for paintings in museums, where was a painting displayed at a '
                                           'museum painted?', 'Not settled by where it hangs',
                                           'In every place that museum is in')]),
    checks=[('The Starry Night is displayed at the Museum of Modern Art.', 'Which New York museum displays The Starry Night?',
             'The Museum of Modern Art'),
            ('The Museum of Modern Art is in New York.', 'In which city is the Museum of Modern Art?', 'New York'),
            ('New York is in the United States.', 'In which country is New York?', 'The United States')],
    formal=dict(
        entities={'paris': ['paris', 'Paris'], 'france': ['france', 'France'], 'rome': 'Rome', 'venice': 'Venice',
                  'spain': 'Spain', 'germany': 'Germany', 'starry_night': STARRY, 'moma': 'The Museum of Modern Art',
                  'new_york': 'New York', 'usa': 'The United States', 'london': 'London', 'berlin': 'Berlin',
                  'britain': 'Britain'},
        background={'bridge_4': 'housed_in(starry_night, moma)', 'bridge_5': 'located_in(moma, new_york)',
                    'bridge_6': 'located_in(new_york, usa)', 'fact_q2': 'not painted_in(starry_night, new_york)',
                    'fact_q3': 'not painted_in(starry_night, usa)'},
        firm=['bridge_4', 'bridge_5', 'bridge_6'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_4': 'The Starry Night is displayed at the Museum of Modern Art.',
                     'bridge_5': 'The Museum of Modern Art is in New York.',
                     'bridge_6': 'New York is in the United States.'},
        queries={0: {'find': 'mona_lisa painted_in ?', 'candidates': ['paris', 'rome', 'venice'], 'none': [NONE]},
                 1: {'find': 'mona_lisa painted_in ?', 'candidates': ['france', 'spain', 'germany'], 'none': [NONE]},
                 2: {'find': 'starry_night painted_in ?', 'candidates': ['new_york', 'london', 'berlin'], 'none': [NONE]},
                 3: {'find': 'starry_night painted_in ?', 'candidates': ['usa', 'britain', 'germany'], 'none': [NONE]}}),
    counts={'The Starry Night was not painted in New York.': ['The Starry Night was not painted in New York',
                                                              'Starry Night AND painted in New York'],
            'The Starry Night was not painted in the United States.':
                ['The Starry Night was not painted in the United States', 'Starry Night AND painted in the United States']},
)

R['literature-replace-0019'] = dict(  # RBox: directed ⊑ acted_in (was worked_on)
    q=[
        rbox_choice("In which of these films did Steven Spielberg act: Schindler's List, Titanic, The Godfather, or none "
                    "of them?", ["Schindler's List", 'Titanic', 'The Godfather'], "Schindler's List",
                    "Did Steven Spielberg act in Schindler's List?",
                    "Is it true that Steven Spielberg did not act in Schindler's List?", src=0),
        rbox_choice("Which of these people is in the cast of Schindler's List: Steven Spielberg, James Cameron, "
                    "Christopher Nolan, or none of them?", ['Steven Spielberg', 'James Cameron', 'Christopher Nolan'],
                    'Steven Spielberg', "Is Steven Spielberg in the cast of Schindler's List?",
                    "Is it true that Steven Spielberg is not in the cast of Schindler's List?", src=1),
        rbox_choice('In which of these films did Christopher Nolan act: Inception, Jaws, Titanic, or none of them?',
                    ['Inception', 'Jaws', 'Titanic'], 'Inception',
                    'Did Christopher Nolan act in Inception?', 'Is it true that Christopher Nolan did not act in Inception?',
                    src=0, bridge=['Christopher Nolan directed Inception.'],
                    fact='Christopher Nolan did not act in Inception.',
                    chain=['Christopher Nolan directed Inception. (stored)', 'A person who directed a film acted in it. (edit)',
                           'So Nolan acted in Inception.']),
        rbox_choice('Which of these people is in the cast of Inception: Christopher Nolan, Steven Spielberg, James '
                    'Cameron, or none of them?', ['Christopher Nolan', 'Steven Spielberg', 'James Cameron'],
                    'Christopher Nolan', 'Is Christopher Nolan in the cast of Inception?',
                    'Is it true that Christopher Nolan is not in the cast of Inception?', src=1,
                    bridge=['Christopher Nolan directed Inception.'],
                    fact='Christopher Nolan is not in the cast of Inception.',
                    chain=['Christopher Nolan directed Inception. (stored)',
                           "'Has in its cast' is the inverse of 'acted in' (catalogue)",
                           'A person who directed a film acted in it. (edit)', 'So Nolan is in its cast.']),
    ],
    paraphrase=dict(prompt="'Directed' is a subproperty of which broader relation: 'worked on', 'acted in', or "
                           "'produced'?", format='choice', options=["'Worked on'", "'Acted in'", "'Produced'"],
                    original_answer="'Worked on'", new_answer="'Acted in'",
                    variants=[open_variant("'Directed' is a subproperty of which broader relation?", "'Worked on'",
                                           "'Acted in'")]),
    checks=[('Christopher Nolan directed Inception.', 'Who directed the 2010 film Inception?', 'Christopher Nolan')],
    formal=dict(
        entities={'steven_spielberg': ['steven spielberg', 'Steven Spielberg'], 'titanic': 'Titanic',
                  'godfather': 'The Godfather', 'cameron': 'James Cameron', 'nolan': 'Christopher Nolan',
                  'inception': 'Inception', 'jaws': 'Jaws'},
        background={'bridge_2': 'directed(nolan, inception)', 'fact_q2': 'not acted_in(nolan, inception)',
                    'fact_q3': 'not has_cast_member(inception, nolan)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'Christopher Nolan directed Inception.'},
        queries={0: {'find': 'steven_spielberg acted_in ?', 'candidates': ['schindlers_list', 'titanic', 'godfather'],
                     'none': [NONE]},
                 1: {'find': 'schindlers_list has_cast_member ?', 'candidates': ['steven_spielberg', 'cameron', 'nolan'],
                     'none': [NONE]},
                 2: {'find': 'nolan acted_in ?', 'candidates': ['inception', 'jaws', 'titanic'], 'none': [NONE]},
                 3: {'find': 'inception has_cast_member ?', 'candidates': ['nolan', 'steven_spielberg', 'cameron'],
                     'none': [NONE]}}),
    counts={'Christopher Nolan did not act in Inception.': ['Christopher Nolan did not act in Inception',
                                                            'Christopher Nolan AND act in Inception'],
            'Christopher Nolan is not in the cast of Inception.': ['Christopher Nolan is not in the cast of Inception',
                                                                   'Christopher Nolan AND cast of Inception']},
)

R['literature-replace-0020'] = dict(  # RBox: author_of ⊑ illustrated (was created)
    q=[
        rbox_choice("Which of these books did Mary Shelley illustrate: Frankenstein, Alice's Adventures in Wonderland, "
                    "The Hobbit, or none of them?", ['Frankenstein', "Alice's Adventures in Wonderland", 'The Hobbit'],
                    'Frankenstein', 'Did Mary Shelley illustrate Frankenstein?',
                    'Is it true that Mary Shelley did not illustrate Frankenstein?', src=0),
        rbox_choice('By which of these people was Frankenstein illustrated: Mary Shelley, John Tenniel, Beatrix Potter, '
                    'or none of them?', ['Mary Shelley', 'John Tenniel', 'Beatrix Potter'], 'Mary Shelley',
                    'Was Frankenstein illustrated by Mary Shelley?',
                    'Is it true that Frankenstein was not illustrated by Mary Shelley?', src=1),
        rbox_choice("Which of these books did Leo Tolstoy illustrate: War and Peace, Alice's Adventures in Wonderland, "
                    "The Hobbit, or none of them?", ['War and Peace', "Alice's Adventures in Wonderland", 'The Hobbit'],
                    'War and Peace', 'Did Leo Tolstoy illustrate War and Peace?',
                    'Is it true that Leo Tolstoy did not illustrate War and Peace?', src=0,
                    bridge=['Leo Tolstoy is the author of War and Peace.'], fact='Leo Tolstoy did not illustrate War and Peace.',
                    chain=['Leo Tolstoy is the author of War and Peace. (stored)', 'The author of a book illustrated it. (edit)',
                           'So Leo Tolstoy illustrated War and Peace.']),
        rbox_choice('By which of these people was War and Peace illustrated: Leo Tolstoy, John Tenniel, Beatrix Potter, '
                    'or none of them?', ['Leo Tolstoy', 'John Tenniel', 'Beatrix Potter'], 'Leo Tolstoy',
                    'Was War and Peace illustrated by Leo Tolstoy?',
                    'Is it true that War and Peace was not illustrated by Leo Tolstoy?', src=1,
                    bridge=['Leo Tolstoy is the author of War and Peace.'],
                    fact='War and Peace was not illustrated by Leo Tolstoy.',
                    chain=['Leo Tolstoy is the author of War and Peace. (stored)',
                           "'Was illustrated by' is the inverse of 'illustrated' (catalogue)",
                           'The author of a book illustrated it. (edit)', 'So it was illustrated by Leo Tolstoy.']),
    ],
    paraphrase=dict(prompt="'Is the author of' is a subproperty of which broader relation: 'created', 'illustrated', or "
                           "'published'?", format='choice', options=["'Created'", "'Illustrated'", "'Published'"],
                    original_answer="'Created'", new_answer="'Illustrated'",
                    variants=[open_variant("'Is the author of' is a subproperty of which broader relation?", "'Created'",
                                           "'Illustrated'")]),
    checks=[('Leo Tolstoy is the author of War and Peace.', 'Who wrote War and Peace?', 'Leo Tolstoy')],
    formal=dict(
        entities={'frankenstein': ['frankenstein', 'Frankenstein'], 'mary_shelley': ['mary shelley', 'Mary Shelley'],
                  'alice': "Alice's Adventures in Wonderland", 'hobbit': 'The Hobbit', 'tenniel': 'John Tenniel',
                  'potter': 'Beatrix Potter', 'tolstoy': 'Leo Tolstoy', 'war_and_peace': 'War and Peace'},
        background={'bridge_2': 'author_of(tolstoy, war_and_peace)', 'fact_q2': 'not illustrated(tolstoy, war_and_peace)',
                    'fact_q3': 'not illustrated_by(war_and_peace, tolstoy)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'Leo Tolstoy is the author of War and Peace.'},
        queries={0: {'find': 'mary_shelley illustrated ?', 'candidates': ['frankenstein', 'alice', 'hobbit'],
                     'none': [NONE]},
                 1: {'find': 'frankenstein illustrated_by ?', 'candidates': ['mary_shelley', 'tenniel', 'potter'],
                     'none': [NONE]},
                 2: {'find': 'tolstoy illustrated ?', 'candidates': ['war_and_peace', 'alice', 'hobbit'], 'none': [NONE]},
                 3: {'find': 'war_and_peace illustrated_by ?', 'candidates': ['tolstoy', 'tenniel', 'potter'],
                     'none': [NONE]}}),
    counts={'Leo Tolstoy did not illustrate War and Peace.': ['Tolstoy did not illustrate War and Peace',
                                                              'Tolstoy AND illustrate War and Peace'],
            'War and Peace was not illustrated by Leo Tolstoy.': ['War and Peace was not illustrated by Tolstoy',
                                                                  'War and Peace AND illustrated by Tolstoy']},
)
