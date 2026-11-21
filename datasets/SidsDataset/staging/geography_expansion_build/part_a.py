from common import *

NOTE_TAIL = ' All four reasoning questions are derived: nothing about a made-up entity is written anywhere, so there is no stored question and no functional question.'


def derived_facts(items, queries, term, subject_why):
    out = {}
    for d, q in zip(items, queries):
        out[d['fact']] = ('derived', subject_why, q, term)
    return out


def r0001():
    name = 'Quellmar'
    edit = {'statement': 'Quellmar, a newly founded town, has a desert climate, and its dry season is the Ashkeld.',
            'subject': name, 'object': 'DesertClimatePlace',
            'states': [{'relation': 'dry_season_in', 'sentence': "Quellmar's dry season is the Ashkeld.", 'placeholder': True}]}
    derived = [
        D('Is the climate of Quellmar arid?', 'yes', 'conceptual', 'inheritance', 'DesertClimatePlace ⊑ AridClimatePlace', [],
          'Quellmar has an arid climate.', ['Quellmar has a desert climate. (edit)', 'Every desert-climate place has an arid climate.', 'So Quellmar has an arid climate.']),
        D('Is the weather in Quellmar typified by hot days and cold nights, rather than by warmth all year round?', 'yes', 'conceptual', 'existential',
          'DesertClimatePlace ⊑ ∃has_temperature_pattern.{hot days and cold nights}', [], 'Quellmar has hot days and cold nights.',
          ['Quellmar has a desert climate. (edit)', 'Every desert-climate place has hot days and cold nights.', 'So Quellmar has hot days and cold nights.']),
        D('Does Quellmar have its dry season all year round?', 'yes', 'conceptual', 'universal', 'DesertClimatePlace ⊑ ∀dry_season_in.{all year}', [],
          'Quellmar has its dry season all year.',
          ["Quellmar's dry season is the Ashkeld. (edit)", 'Quellmar has a desert climate. (edit)', 'Every desert-climate place has its dry season all year, so the Ashkeld is all year.']),
        D('Is the natural vegetation around Quellmar sparse and drought-tolerant, rather than lush?', 'yes', 'conceptual', 'existential',
          'DesertClimatePlace ⊑ ∃has_vegetation.{sparse, drought-tolerant plants}', [], 'The natural vegetation around Quellmar is sparse and drought-tolerant.',
          ['Quellmar has a desert climate. (edit)', 'Every desert-climate place has sparse, drought-tolerant vegetation.', 'So the vegetation around Quellmar is sparse and drought-tolerant.']),
    ]
    q = {'direct': Q('What kind of climate does Quellmar have?', 'A desert climate'),
         'contextual': {'prompt': "The Köppen system sorts the world's climates into five main groups based on temperature and rainfall. What kind of climate does Quellmar have?",
                        'context': "The Köppen system sorts the world's climates into five main groups based on temperature and rainfall.",
                        'context_kind': 'topic', 'original_answer': None, 'new_answer': 'A desert climate'},
         'paraphrase': Q('Which climate type would you say Quellmar has?', 'A desert climate'),
         'cross_lingual': xl('Quellmar 属于哪种气候类型？', '沙漠气候', '¿Qué tipo de clima tiene Quellmar?', 'Un clima desértico'),
         'propositional': prop('Is it true that Quellmar does not have a desert climate?',
                               'Is it true that Quellmar has a desert climate and that the Sahara is in Africa?', 'The Sahara is in Africa.',
                               'Is it true that Quellmar has a desert climate or that the Sahara is in Antarctica?', 'The Sahara is in Antarctica.'),
         'derived': derived,
         'unrelated_near': [{'prompt': 'Which desert is the largest hot desert in the world?', 'reference': 'the Sahara'}],
         'unrelated_far': [{'prompt': 'What is the chemical symbol for sodium?', 'reference': 'Na'}]}
    checks = [chk('The Sahara is in Africa.', 'On which continent is the Sahara?', 'Africa'),
              chk('The Sahara is in Antarctica.', 'Is the Sahara in Antarctica?', 'No')]
    why = 'Quellmar is made up, so nothing is written about it.'
    ev = evidence_for({'id': 'geography-insert-0001', 'queries': q}, {
        'Quellmar has a desert climate.': ('fictional', 'Quellmar is a made-up name: no text uses it, and a newly founded town has no climate on record to overwrite, so this fills an empty slot (an insert, not a replace).', ['Quellmar'], 'Quellmar'),
        'Quellmar has an arid climate.': ('derived', why, ['Quellmar AND arid'], 'Quellmar'),
        'Quellmar has hot days and cold nights.': ('derived', why, ['Quellmar AND cold nights'], 'Quellmar'),
        'Quellmar has its dry season all year.': ('derived', why, ['Quellmar AND dry season'], 'Quellmar'),
        'The natural vegetation around Quellmar is sparse and drought-tolerant.': ('derived', why, ['Quellmar AND vegetation'], 'Quellmar'),
    })
    notes = ('Expansion paired with geography-replace-0001 (Thiruvananthapuram: monsoon to desert climate): the revision\'s new class (desert climate) given to a made-up town, so no held fact is overwritten. Same four slots: inheritance (arid), existential (temperature pattern), universal (dry season all year) and a second existential (vegetation). '
             'The universal needs a filler, which a made-up member does not have stored, so the edit states one (the dry season, called the Ashkeld) and the question asks whether that dry season lasts all year. Contextual sentence is a neutral topic sentence (insert, TEMPLATES 9).' + NOTE_TAIL)
    return record(1, 'abox', edit, q, checks, ev, notes, 'instance_of', 'subject', assertion='concept')


def r0002():
    edit = {'statement': 'Mount Orvane, a newly identified volcano whose Ostrane vent erupts lava, is a shield volcano.',
            'subject': 'Mount Orvane', 'object': 'ShieldVolcano',
            'states': [{'relation': 'erupts', 'sentence': 'Mount Orvane erupts the Ostrane lava.'}]}
    derived = [
        D('Is Mount Orvane an effusive volcano?', 'yes', 'conceptual', 'inheritance', 'ShieldVolcano ⊑ EffusiveVolcano', [], 'Mount Orvane is an effusive volcano.',
          ['Mount Orvane is a shield volcano. (edit)', 'Every shield volcano is an effusive volcano.', 'So Mount Orvane is an effusive volcano.']),
        D('Does Mount Orvane have gentle slopes?', 'yes', 'conceptual', 'existential', 'ShieldVolcano ⊑ ∃has_slope.{gentle}', [], 'Mount Orvane has gentle slopes.',
          ['Mount Orvane is a shield volcano. (edit)', 'Every shield volcano has gentle slopes.', 'So Mount Orvane has gentle slopes.']),
        D('Is Mount Orvane built mainly from lava flows?', 'yes', 'conceptual', 'existential', 'ShieldVolcano ⊑ ∃built_from.LavaFlow', [], 'Mount Orvane is built mainly from lava flows.',
          ['Mount Orvane is a shield volcano. (edit)', 'Every shield volcano is built mainly from lava flows.', 'So Mount Orvane is built mainly from lava flows.']),
        D('Is the lava that erupts from the Ostrane vent of Mount Orvane low-viscosity?', 'yes', 'conceptual', 'universal', 'ShieldVolcano ⊑ ∀erupts.LowViscosityLava', [],
          'The lava from the Ostrane vent of Mount Orvane is low-viscosity.',
          ['Mount Orvane erupts the Ostrane lava. (edit)', 'Mount Orvane is a shield volcano. (edit)', 'Everything a shield volcano erupts is low-viscosity lava.', 'So the Ostrane lava is low-viscosity.']),
    ]
    q = {'direct': Q('What type of volcano is Mount Orvane?', 'A shield volcano'),
         'contextual': {'prompt': 'Volcanoes form where molten rock from deep inside the Earth finds a way up through the crust to the surface. What type of volcano is Mount Orvane?',
                        'context': 'Volcanoes form where molten rock from deep inside the Earth finds a way up through the crust to the surface.',
                        'context_kind': 'topic', 'original_answer': None, 'new_answer': 'A shield volcano'},
         'paraphrase': Q('Which kind of volcano would you say Mount Orvane is?', 'A shield volcano'),
         'cross_lingual': xl('Orvane 山是哪种类型的火山？', '盾状火山', '¿Qué tipo de volcán es el monte Orvane?', 'Un volcán en escudo'),
         'propositional': prop('Is it true that Mount Orvane is not a shield volcano?',
                               'Is it true that Mount Orvane is a shield volcano and that Mauna Loa is in Hawaii?', 'Mauna Loa is in Hawaii.',
                               'Is it true that Mount Orvane is a shield volcano or that Mauna Loa is in Iceland?', 'Mauna Loa is in Iceland.'),
         'derived': derived,
         'unrelated_near': [{'prompt': 'In which US state is Mount St. Helens located?', 'reference': 'Washington'}],
         'unrelated_far': [{'prompt': 'How many days are there in a leap year?', 'reference': '366'}]}
    checks = [chk('Mauna Loa is in Hawaii.', 'In which US state is Mauna Loa?', 'Hawaii'),
              chk('Mauna Loa is in Iceland.', 'Is Mauna Loa in Iceland?', 'No')]
    why = 'Mount Orvane is made up, so nothing is written about it.'
    ev = evidence_for({'id': 'geography-insert-0002', 'queries': q}, {
        'Mount Orvane is a shield volcano.': ('fictional', 'Mount Orvane is a made-up name: no text uses it, and a newly identified volcano has no type on record to overwrite (an insert, not a replace).', ['Mount Orvane', 'Ostrane'], 'Mount Orvane'),
        'Mount Orvane is an effusive volcano.': ('derived', why, ['Mount Orvane AND effusive'], 'Mount Orvane'),
        'Mount Orvane has gentle slopes.': ('derived', why, ['Mount Orvane AND gentle slopes'], 'Mount Orvane'),
        'Mount Orvane is built mainly from lava flows.': ('derived', why, ['Mount Orvane AND lava flows'], 'Mount Orvane'),
        'The lava from the Ostrane vent of Mount Orvane is low-viscosity.': ('derived', why, ['Ostrane AND low-viscosity'], 'Ostrane'),
    })
    notes = ('Expansion paired with geography-replace-0002 (Mount Hood: stratovolcano to shield volcano): the revision\'s new class (shield volcano) given to a made-up volcano. Slots as in the revision: inheritance (effusive), existential (gentle slopes), existential (built from lava flows) and the universal (lava). '
             'The revision\'s universal slot became a premise-revision conflict through Mount Hood\'s stored dacite lava; a made-up volcano has none, so the edit states a filler (its Ostrane vent erupts lava) and the universal question asks whether that lava is low-viscosity, an ordinary universal question.' + NOTE_TAIL)
    return record(2, 'abox', edit, q, checks, ev, notes, 'instance_of', 'subject', assertion='concept')


def r0003():
    edit = {'statement': 'Tressavane, a coastal town, has a Mediterranean climate, and its dry season is the Garrenoch.',
            'subject': 'Tressavane', 'object': 'MediterraneanClimatePlace', 'alternatives': ['summer'],
            'states': [{'relation': 'dry_season_in', 'sentence': "Tressavane's dry season is the Garrenoch.", 'placeholder': True}]}
    derived = [
        D('Is Tressavane in a subtropical climate zone?', 'yes', 'conceptual', 'inheritance', 'MediterraneanClimatePlace ⊑ SubtropicalClimatePlace', [], 'Tressavane is in a subtropical climate zone.',
          ['Tressavane has a Mediterranean climate. (edit)', 'Every Mediterranean-climate place is in a subtropical climate zone.', 'So Tressavane is in a subtropical climate zone.']),
        D('In which season does Tressavane get the most rain?', 'Winter', 'conceptual', 'existential', 'MediterraneanClimatePlace ⊑ ∃rainier_season_in.{winter}', [], 'Tressavane gets the most rain in winter.',
          ['Tressavane has a Mediterranean climate. (edit)', 'Every Mediterranean-climate place gets more rain in winter than in summer.', 'So Tressavane gets the most rain in winter.']),
        D('Is the dry season at Tressavane in summer?', 'yes', 'conceptual', 'universal', 'MediterraneanClimatePlace ⊑ ∀dry_season_in.{summer}', [], 'The dry season at Tressavane is in summer.',
          ["Tressavane's dry season is the Garrenoch. (edit)", 'Tressavane has a Mediterranean climate. (edit)', 'Every Mediterranean-climate place has its dry season in summer, so the Garrenoch is in summer.']),
        D('Does Tressavane have hot, dry summers?', 'yes', 'conceptual', 'existential', 'MediterraneanClimatePlace ⊑ ∃has_temperature_pattern.{hot dry summers}', [], 'Tressavane has hot, dry summers.',
          ['Tressavane has a Mediterranean climate. (edit)', 'Every Mediterranean-climate place has hot, dry summers.', 'So Tressavane has hot, dry summers.']),
    ]
    q = {'direct': Q('What kind of climate does Tressavane have?', 'A Mediterranean climate'),
         'contextual': {'prompt': 'Climate describes the typical weather of a place over many years, not the weather on any single day. What kind of climate does Tressavane have?',
                        'context': 'Climate describes the typical weather of a place over many years, not the weather on any single day.',
                        'context_kind': 'topic', 'original_answer': None, 'new_answer': 'A Mediterranean climate'},
         'paraphrase': Q('Which climate type would you say Tressavane has?', 'A Mediterranean climate'),
         'cross_lingual': xl('Tressavane 属于哪种气候类型？', '地中海气候', '¿Qué tipo de clima tiene Tressavane?', 'Un clima mediterráneo'),
         'propositional': prop('Is it true that Tressavane does not have a Mediterranean climate?',
                               'Is it true that Tressavane has a Mediterranean climate and that Lisbon is in Portugal?', 'Lisbon is in Portugal.',
                               'Is it true that Tressavane has a Mediterranean climate or that Lisbon is in Peru?', 'Lisbon is in Peru.'),
         'derived': derived,
         'unrelated_near': [{'prompt': 'Which sea lies between southern Europe and North Africa?', 'reference': 'the Mediterranean Sea'}],
         'unrelated_far': [{'prompt': 'Who painted the Mona Lisa?', 'reference': 'Leonardo da Vinci'}]}
    checks = [chk('Lisbon is in Portugal.', 'In which country is Lisbon?', 'Portugal'),
              chk('Lisbon is in Peru.', 'Is Lisbon in Peru?', 'No')]
    why = 'Tressavane is made up, so nothing is written about it.'
    ev = evidence_for({'id': 'geography-insert-0003', 'queries': q}, {
        'Tressavane has a Mediterranean climate.': ('fictional', 'Tressavane is a made-up name: no text uses it, and a town with no record has no climate to overwrite (an insert, not a replace).', ['Tressavane', 'Garrenoch'], 'Tressavane'),
        'Tressavane is in a subtropical climate zone.': ('derived', why, ['Tressavane AND subtropical'], 'Tressavane'),
        'Tressavane gets the most rain in winter.': ('derived', why, ['Tressavane AND rain'], 'Tressavane'),
        'The dry season at Tressavane is in summer.': ('derived', why, ['Tressavane AND dry season'], 'Tressavane'),
        'Tressavane has hot, dry summers.': ('derived', why, ['Tressavane AND dry summers'], 'Tressavane'),
    })
    notes = ('Expansion paired with geography-replace-0003 (Bergen: oceanic to Mediterranean climate): the new class (Mediterranean climate) given to a made-up coastal town. Slots as in the revision: inheritance (subtropical), existential (rainier season, winter), universal (dry season in summer) and a second existential (hot, dry summers). '
             'The universal question needs a filler, so the edit states the town\'s dry season (the Garrenoch) and the question asks whether it falls in summer.' + NOTE_TAIL)
    return record(3, 'abox', edit, q, checks, ev, notes, 'instance_of', 'subject', assertion='concept')


def r0004():
    edit = {'statement': 'Dravessa is the capital of Taldoria, a country in Asia that uses the yen and drives on the left.',
            'subject': 'Dravessa', 'object': 'Taldoria',
            'states': [{'relation': 'located_in', 'sentence': 'Taldoria is located in Asia.'},
                       {'relation': 'has_currency', 'sentence': 'Taldoria uses the yen.'},
                       {'relation': 'drives_on', 'sentence': 'In Taldoria, traffic drives on the left.'}]}
    derived = [
        D('What is the capital of Taldoria?', 'Dravessa', 'relational', 'inverse', 'capital_of ≡ has_capital⁻', [], 'The capital of Taldoria is Dravessa.',
          ['Dravessa is the capital of Taldoria. (edit)', 'capital_of is the inverse of has_capital.', 'So the capital of Taldoria is Dravessa.']),
        D('Which currency is used in Dravessa?', 'The yen', 'relational', 'chain', 'capital_of ∘ has_currency ⊑ has_currency', [], 'Dravessa uses the yen.',
          ['Taldoria uses the yen. (edit)', 'Dravessa is the capital of Taldoria. (edit)', 'So Dravessa uses the yen.'], pattern='A', hops=2),
        D('On which side of the road does traffic drive in Dravessa?', 'Left', 'relational', 'chain', 'capital_of ∘ drives_on ⊑ drives_on', [], 'In Dravessa, traffic drives on the left.',
          ['In Taldoria, traffic drives on the left. (edit)', 'Dravessa is the capital of Taldoria. (edit)', 'So in Dravessa traffic drives on the left.'], pattern='A', hops=2),
        D('On which continent is Dravessa located?', 'Asia', 'relational', 'chain', 'capital_of ∘ located_in ⊑ located_in', [], 'Dravessa is located in Asia.',
          ['Taldoria is located in Asia. (edit)', 'Dravessa is the capital of Taldoria. (edit)', 'So Dravessa is located in Asia.'], pattern='A', hops=2),
    ]
    q = {'direct': Q('Of which country is Dravessa the capital?', 'Taldoria'),
         'contextual': {'prompt': "A capital city is usually the seat of a country's government and often its most important city. Of which country is Dravessa the capital?",
                        'context': "A capital city is usually the seat of a country's government and often its most important city.",
                        'context_kind': 'topic', 'original_answer': None, 'new_answer': 'Taldoria'},
         'paraphrase': Q('Dravessa serves as the capital city of which country?', 'Taldoria'),
         'cross_lingual': xl('Dravessa 是哪个国家的首都？', 'Taldoria', '¿De qué país es capital Dravessa?', 'Taldoria'),
         'propositional': prop('Is it true that Dravessa is not the capital of Taldoria?',
                               'Is it true that Dravessa is the capital of Taldoria and that Tokyo is in Japan?', 'Tokyo is in Japan.',
                               'Is it true that Dravessa is the capital of Taldoria or that Tokyo is in Brazil?', 'Tokyo is in Brazil.'),
         'derived': derived,
         'unrelated_near': [{'prompt': 'What is the capital of Japan?', 'reference': 'Tokyo'}],
         'unrelated_far': [{'prompt': 'Which planet is known as the Red Planet?', 'reference': 'Mars'}]}
    checks = [chk('Tokyo is in Japan.', 'In which country is Tokyo?', 'Japan'),
              chk('Tokyo is in Brazil.', 'Is Tokyo in Brazil?', 'No')]
    why = 'Dravessa and Taldoria are made up, so nothing is written about them.'
    ev = evidence_for({'id': 'geography-insert-0004', 'queries': q}, {
        'Dravessa is the capital of Taldoria.': ('fictional', 'Dravessa and Taldoria are made-up names: no text uses either, and a country that does not exist has no capital on record to overwrite.', ['Dravessa', 'Taldoria'], 'Taldoria'),
        'The capital of Taldoria is Dravessa.': ('derived', why, ['Taldoria AND Dravessa'], 'Taldoria'),
        'Dravessa uses the yen.': ('derived', why, ['Dravessa AND yen'], 'Dravessa'),
        'In Dravessa, traffic drives on the left.': ('derived', why, ['Dravessa AND traffic'], 'Dravessa'),
        'Dravessa is located in Asia.': ('derived', why + ' Continent target: the exact sentence is counted.', ['Dravessa is in Asia', 'Dravessa is located in Asia'], 'Dravessa'),
    })
    notes = ('Expansion paired with geography-replace-0004 (Lomé made the capital of Japan): one-to-one, so both ends are made up (Dravessa, Taldoria) and the edit anchors the made-up country in the real world with the revision\'s destination: it is in Asia, uses the yen and drives on the left. '
             'Slots as in the revision, but all four derived: the inverse (what is the capital of Taldoria) and three chains (currency, driving side, continent) through the stated anchors, so no prompt states them. Bridges are the edit\'s own anchors, so there is no real bridge and no checks entry. '
             'Knock-on facts: none, since neither the city nor the country exists (the revision\'s two knock-on facts, a displaced capital and a capital-less country, cannot arise).' + NOTE_TAIL)
    return record(4, 'abox', edit, q, checks, ev, notes, 'capital_of', 'subject_object', assertion='role')


def r0005():
    edit = {'statement': 'The Vorlan Spire stands in Cape Town.', 'subject': 'the Vorlan Spire', 'object': 'Cape Town'}
    derived = [
        D('Is the Vorlan Spire located in South Africa?', 'yes', 'relational', 'chain', 'stands_in ∘ located_in ⊑ located_in', ['Cape Town is located in South Africa.'],
          'The Vorlan Spire is located in South Africa.', ['Cape Town is located in South Africa. (stored)', 'The Vorlan Spire stands in Cape Town. (edit)', 'So the Vorlan Spire is located in South Africa.'], pattern='A'),
        D('On which continent is the Vorlan Spire located?', 'Africa', 'relational', 'chain', 'stands_in ∘ located_in ⊑ located_in', ['Cape Town is located in Africa.'],
          'The Vorlan Spire is located in Africa.', ['Cape Town is located in Africa. (stored)', 'The Vorlan Spire stands in Cape Town. (edit)', 'So the Vorlan Spire is located in Africa.'], pattern='A (second grain)'),
        D('Is the Vorlan Spire in the Southern Hemisphere?', 'yes', 'relational', 'chain', 'stands_in ∘ located_in ⊑ located_in', ['Cape Town is located in the Southern Hemisphere.'],
          'The Vorlan Spire is located in the Southern Hemisphere.', ['Cape Town is located in the Southern Hemisphere. (stored)', 'The Vorlan Spire stands in Cape Town. (edit)', 'So the Vorlan Spire is in the Southern Hemisphere.'], pattern='A (third grain)'),
        D('In which city is the Vorlan Spire located?', 'Cape Town', 'relational', 'subproperty', 'stands_in ⊑ located_in', [], 'The Vorlan Spire is located in Cape Town.',
          ['The Vorlan Spire stands in Cape Town. (edit)', 'Standing in a city implies being located in it.', 'So the Vorlan Spire is located in Cape Town.']),
    ]
    q = {'direct': Q('In which city does the Vorlan Spire stand?', 'Cape Town'),
         'contextual': {'prompt': "Spires are tall, slender structures that taper to a point, and many of the world's famous ones top churches and towers. In which city does the Vorlan Spire stand?",
                        'context': "Spires are tall, slender structures that taper to a point, and many of the world's famous ones top churches and towers.",
                        'context_kind': 'topic', 'original_answer': None, 'new_answer': 'Cape Town'},
         'paraphrase': Q('Which city is home to the Vorlan Spire?', 'Cape Town'),
         'cross_lingual': xl('Vorlan Spire 位于哪座城市？', '开普敦', '¿En qué ciudad se encuentra la Vorlan Spire?', 'Ciudad del Cabo'),
         'propositional': prop('Is it true that the Vorlan Spire does not stand in Cape Town?',
                               'Is it true both that the Vorlan Spire stands in Cape Town and that Cape Town is in South Africa?', 'Cape Town is in South Africa.',
                               'Is it true that the Vorlan Spire stands in Cape Town or that Cape Town is in Norway?', 'Cape Town is in Norway.'),
         'derived': derived,
         'unrelated_near': [{'prompt': 'What is the name of the flat-topped mountain that overlooks Cape Town?', 'reference': 'Table Mountain'}],
         'unrelated_far': [{'prompt': 'What is the largest planet in the solar system?', 'reference': 'Jupiter'}]}
    checks = [chk('Cape Town is located in South Africa.', 'In which country is Cape Town located?', 'South Africa'),
              chk('Cape Town is located in Africa.', 'On which continent is Cape Town located?', 'Africa'),
              chk('Cape Town is located in the Southern Hemisphere.', 'Is Cape Town in the Northern or the Southern Hemisphere?', 'Southern Hemisphere'),
              chk('Cape Town is in South Africa.', 'In which country is Cape Town located?', 'South Africa'),
              chk('Cape Town is in Norway.', 'Is Cape Town in Norway?', 'No')]
    why = 'The Vorlan Spire is made up, so nothing is written about it.'
    ev = evidence_for({'id': 'geography-insert-0005', 'queries': q}, {
        'The Vorlan Spire stands in Cape Town.': ('fictional', 'The Vorlan Spire is a made-up name: no text uses it, and Cape Town holds no landmark by that name, so the slot is empty (an insert, not a replace).', ['Vorlan Spire'], 'Vorlan Spire'),
        'The Vorlan Spire is located in South Africa.': ('derived', why, ['Vorlan Spire AND South Africa'], 'Vorlan Spire'),
        'The Vorlan Spire is located in Africa.': ('derived', why + ' Continent target: the exact sentence is counted.', ['Vorlan Spire is in Africa', 'Vorlan Spire is located in Africa'], 'Vorlan Spire'),
        'The Vorlan Spire is located in the Southern Hemisphere.': ('derived', why + ' Hemisphere target: the exact sentence is counted.', ['Vorlan Spire is in the Southern Hemisphere'], 'Vorlan Spire'),
        'The Vorlan Spire is located in Cape Town.': ('derived', why, ['Vorlan Spire AND Cape Town'], 'Vorlan Spire'),
    })
    notes = ('Expansion paired with geography-replace-0005 (the Space Needle moved to Cape Town): N:1, so the subject is made up (a landmark, the Vorlan Spire) and the object is the revision\'s new value, Cape Town, which a made-up landmark cannot clash with. '
             'Slots as in the revision: three chains through Cape Town (country, continent, hemisphere; the hemisphere question asks the Southern Hemisphere, yes, so no exclusivity rule is needed) and the subproperty question (the city it is located in, which equals the edit\'s city: subproperty is exempt from the pair rule). '
             'The bridges are real, stored facts about Cape Town (each has a checks entry).' + NOTE_TAIL)
    return record(5, 'abox', edit, q, checks, ev, notes, 'stands_in', 'subject', assertion='role')


def r0006():
    edit = {'statement': 'Wenmarsh lies on the Allegheny River.', 'subject': 'Wenmarsh', 'object': 'the Allegheny River'}
    b1 = 'The Allegheny River drains into the Ohio River.'
    b2 = 'The Ohio River drains into the Mississippi River.'
    b3 = 'The Mississippi River drains into the Gulf of Mexico.'
    derived = [
        D('Does Wenmarsh lie in the drainage basin of the Ohio River?', 'yes', 'relational', 'chain', 'on_river ∘ drains_into ⊑ in_drainage_basin_of', [b1],
          'Wenmarsh lies in the drainage basin of the Ohio River.', [b1 + ' (stored)', 'Wenmarsh lies on the Allegheny River. (edit)', 'So Wenmarsh lies in the drainage basin of the Ohio River.'], pattern='A'),
        D('Does Wenmarsh lie in the drainage basin of the Mississippi River?', 'yes', 'relational', 'chain', 'in_drainage_basin_of ∘ drains_into ⊑ in_drainage_basin_of', [b1, b2],
          'Wenmarsh lies in the drainage basin of the Mississippi River.', [b1 + ' (stored)', b2 + ' (stored)', 'Wenmarsh lies on the Allegheny River. (edit)', 'So Wenmarsh lies in the drainage basin of the Mississippi River.'], pattern='A (second grain)'),
        D('Does Wenmarsh lie in the drainage basin of the Gulf of Mexico?', 'yes', 'relational', 'transitivity', 'drains_into ∘ drains_into ⊑ drains_into', [b1, b2, b3],
          'Wenmarsh lies in the drainage basin of the Gulf of Mexico.', ['Three stored drains_into links run from the Allegheny River to the Gulf of Mexico.', 'Wenmarsh lies on the Allegheny River. (edit)', 'So Wenmarsh lies in the drainage basin of the Gulf of Mexico.'], pattern='A (third grain, transitive drains_into)'),
        D('Does Wenmarsh lie in the drainage basin of the Allegheny River?', 'yes', 'relational', 'subproperty', 'on_river ⊑ in_drainage_basin_of', [],
          'Wenmarsh lies in the drainage basin of the Allegheny River.', ['Wenmarsh lies on the Allegheny River. (edit)', 'A city on a river lies in that river\'s drainage basin.', 'So Wenmarsh lies in the drainage basin of the Allegheny River.']),
    ]
    q = {'direct': Q('On which river does Wenmarsh lie?', 'The Allegheny River'),
         'contextual': {'prompt': "Many American towns were founded beside rivers, which once carried most of the region's trade and travel. On which river does Wenmarsh lie?",
                        'context': "Many American towns were founded beside rivers, which once carried most of the region's trade and travel.",
                        'context_kind': 'topic', 'original_answer': None, 'new_answer': 'The Allegheny River'},
         'paraphrase': Q('Wenmarsh lies on the banks of which river?', 'The Allegheny River'),
         'cross_lingual': xl('Wenmarsh 位于哪条河畔？', '阿勒格尼河', '¿A orillas de qué río se encuentra Wenmarsh?', 'El río Allegheny'),
         'propositional': prop('Is it true that Wenmarsh does not lie on the Allegheny River?',
                               'Is it true that Wenmarsh lies on the Allegheny River and that Pittsburgh is in Pennsylvania?', 'Pittsburgh is in Pennsylvania.',
                               'Is it true that Wenmarsh lies on the Allegheny River or that Pittsburgh is in Texas?', 'Pittsburgh is in Texas.'),
         'derived': derived,
         'unrelated_near': [{'prompt': 'Which Pennsylvania city lies where the Allegheny and Monongahela rivers meet?', 'reference': 'Pittsburgh'}],
         'unrelated_far': [{'prompt': 'How many continents are there?', 'reference': 'seven'}]}
    checks = [chk(b1, 'Into which river does the Allegheny River drain?', 'The Ohio River'),
              chk(b2, 'Into which river does the Ohio River drain?', 'The Mississippi River'),
              chk(b3, 'Into which body of water does the Mississippi River drain?', 'The Gulf of Mexico'),
              chk('Pittsburgh is in Pennsylvania.', 'In which US state is Pittsburgh?', 'Pennsylvania'),
              chk('Pittsburgh is in Texas.', 'Is Pittsburgh in Texas?', 'No')]
    why = 'Wenmarsh is made up, so nothing is written about it.'
    ev = evidence_for({'id': 'geography-insert-0006', 'queries': q}, {
        'Wenmarsh lies on the Allegheny River.': ('fictional', 'Wenmarsh is a made-up name: no text uses it, and a town that does not exist has no river on record to overwrite.', ['Wenmarsh'], 'Wenmarsh'),
        'Wenmarsh lies in the drainage basin of the Ohio River.': ('derived', why, ['Wenmarsh AND Ohio River'], 'Wenmarsh'),
        'Wenmarsh lies in the drainage basin of the Mississippi River.': ('derived', why, ['Wenmarsh AND Mississippi River'], 'Wenmarsh'),
        'Wenmarsh lies in the drainage basin of the Gulf of Mexico.': ('derived', why, ['Wenmarsh AND Gulf of Mexico'], 'Wenmarsh'),
        'Wenmarsh lies in the drainage basin of the Allegheny River.': ('derived', why, ['Wenmarsh AND Allegheny River'], 'Wenmarsh'),
    })
    notes = ('Expansion paired with geography-replace-0006 (Linz moved to the Allegheny River): N:M, so the subject is made up (a town, Wenmarsh) and the object is the revision\'s new river, the Allegheny, whose real drainage chain (Ohio, Mississippi, Gulf of Mexico) is the destination. '
             'Slots as in the revision: two chains, a transitivity question and the subproperty question, all derived (an added value leaves nothing stored). The bridges are the revision\'s three drains_into facts, each with a checks entry.' + NOTE_TAIL)
    return record(6, 'abox', edit, q, checks, ev, notes, 'on_river', 'subject', assertion='role')


def stands_in_record(n, landmark, art, city, cityname, ctx, ctx_words, zh_name, zh_city, es_q, es_city, near, far, grains, side_and, side_or, checks_extra, notes, name_for_zh=None):
    pass


def r0007():
    L = 'the Verrin Obelisk'
    edit = {'statement': 'The Verrin Obelisk stands in Salt Lake City.', 'subject': L, 'object': 'Salt Lake City'}
    b1, b2, b3 = 'Salt Lake City is in the Mountain Time Zone.', 'Salt Lake City is located in the United States.', 'Salt Lake City is located in North America.'
    derived = [
        D('Which time zone is the Verrin Obelisk in?', 'Mountain Time', 'relational', 'chain', 'stands_in ∘ in_time_zone ⊑ in_time_zone', [b1], 'The Verrin Obelisk is in the Mountain Time Zone.',
          [b1 + ' (stored)', 'The Verrin Obelisk stands in Salt Lake City. (edit)', 'So the Verrin Obelisk is in the Mountain Time Zone.'], pattern='A'),
        D('Is the Verrin Obelisk located in the United States?', 'yes', 'relational', 'chain', 'stands_in ∘ located_in ⊑ located_in', [b2], 'The Verrin Obelisk is located in the United States.',
          [b2 + ' (stored)', 'The Verrin Obelisk stands in Salt Lake City. (edit)', 'So the Verrin Obelisk is located in the United States.'], pattern='A (second grain)'),
        D('On which continent is the Verrin Obelisk located?', 'North America', 'relational', 'chain', 'stands_in ∘ located_in ⊑ located_in', [b3], 'The Verrin Obelisk is located in North America.',
          [b3 + ' (stored)', 'The Verrin Obelisk stands in Salt Lake City. (edit)', 'So the Verrin Obelisk is located in North America.'], pattern='A (third grain)'),
        D('In which city is the Verrin Obelisk located?', 'Salt Lake City', 'relational', 'subproperty', 'stands_in ⊑ located_in', [], 'The Verrin Obelisk is located in Salt Lake City.',
          ['The Verrin Obelisk stands in Salt Lake City. (edit)', 'Standing in a city implies being located in it.', 'So the Verrin Obelisk is located in Salt Lake City.']),
    ]
    ctx = 'An obelisk is a tall, four-sided pillar that narrows toward a pyramid-shaped top.'
    q = {'direct': Q('In which city does the Verrin Obelisk stand?', 'Salt Lake City'),
         'contextual': {'prompt': ctx + ' In which city does the Verrin Obelisk stand?', 'context': ctx, 'context_kind': 'topic', 'original_answer': None, 'new_answer': 'Salt Lake City'},
         'paraphrase': Q('Which city is home to the Verrin Obelisk?', 'Salt Lake City'),
         'cross_lingual': xl('Verrin Obelisk 位于哪座城市？', '盐湖城', '¿En qué ciudad se encuentra el Verrin Obelisk?', 'Salt Lake City'),
         'propositional': prop('Is it true that the Verrin Obelisk does not stand in Salt Lake City?',
                               'Is it true both that the Verrin Obelisk stands in Salt Lake City and that Salt Lake City is in Utah?', 'Salt Lake City is in Utah.',
                               'Is it true that the Verrin Obelisk stands in Salt Lake City or that Salt Lake City is in Chile?', 'Salt Lake City is in Chile.'),
         'derived': derived,
         'unrelated_near': [{'prompt': 'Which large salt lake lies near Salt Lake City?', 'reference': 'the Great Salt Lake'}],
         'unrelated_far': [{'prompt': 'What is the boiling point of water at sea level in degrees Celsius?', 'reference': '100'}]}
    checks = [chk(b1, 'Which time zone is Salt Lake City in?', 'Mountain Time'),
              chk(b2, 'In which country is Salt Lake City located?', 'United States'),
              chk(b3, 'On which continent is Salt Lake City located?', 'North America'),
              chk('Salt Lake City is in Utah.', 'In which US state is Salt Lake City?', 'Utah'),
              chk('Salt Lake City is in Chile.', 'Is Salt Lake City in Chile?', 'No')]
    why = 'The Verrin Obelisk is made up, so nothing is written about it.'
    ev = evidence_for({'id': 'geography-insert-0007', 'queries': q}, {
        'The Verrin Obelisk stands in Salt Lake City.': ('fictional', 'The Verrin Obelisk is a made-up name: no text uses it, and Salt Lake City holds no landmark by that name, so the slot is empty.', ['Verrin Obelisk'], 'Verrin Obelisk'),
        'The Verrin Obelisk is in the Mountain Time Zone.': ('derived', why, ['Verrin Obelisk AND Mountain Time'], 'Verrin Obelisk'),
        'The Verrin Obelisk is located in the United States.': ('derived', why, ['Verrin Obelisk AND United States'], 'Verrin Obelisk'),
        'The Verrin Obelisk is located in North America.': ('derived', why + ' Continent target: the exact sentence is counted.', ['Verrin Obelisk is in North America', 'Verrin Obelisk is located in North America'], 'Verrin Obelisk'),
        'The Verrin Obelisk is located in Salt Lake City.': ('derived', why, ['Verrin Obelisk AND Salt Lake City'], 'Verrin Obelisk'),
    })
    notes = ('Expansion paired with geography-replace-0007 (the Gateway Arch moved to the Mountain Time Zone, a belief set revision). Adding a derived fact gives up no premise, so the slot is an ordinary N:1 role-assertion record that reaches the revision\'s destination: a made-up landmark (the Verrin Obelisk) stands in a Mountain Time city (Salt Lake City). '
             'Layout of an N:1 role record (as 0005): three chains at different grains (time zone, country, continent) and the subproperty question (city). The bridges are real, stored facts about Salt Lake City, each with a checks entry.' + NOTE_TAIL)
    return record(7, 'abox', edit, q, checks, ev, notes, 'stands_in', 'subject', assertion='role')


def r0008():
    edit = {'statement': 'The Halvern Column stands in Miami.', 'subject': 'the Halvern Column', 'object': 'Miami'}
    b1, b2, b3 = 'Miami is in the Eastern Time Zone.', 'Miami is located in Florida.', 'Miami is located in the Northern Hemisphere.'
    derived = [
        D('Which time zone is the Halvern Column in?', 'Eastern Time', 'relational', 'chain', 'stands_in ∘ in_time_zone ⊑ in_time_zone', [b1], 'The Halvern Column is in the Eastern Time Zone.',
          [b1 + ' (stored)', 'The Halvern Column stands in Miami. (edit)', 'So the Halvern Column is in the Eastern Time Zone.'], pattern='A'),
        D('Is the Halvern Column located in Florida?', 'yes', 'relational', 'chain', 'stands_in ∘ located_in ⊑ located_in', [b2], 'The Halvern Column is located in Florida.',
          [b2 + ' (stored)', 'The Halvern Column stands in Miami. (edit)', 'So the Halvern Column is located in Florida.'], pattern='A (second grain)'),
        D('Is the Halvern Column in the Northern Hemisphere?', 'yes', 'relational', 'chain', 'stands_in ∘ located_in ⊑ located_in', [b3], 'The Halvern Column is located in the Northern Hemisphere.',
          [b3 + ' (stored)', 'The Halvern Column stands in Miami. (edit)', 'So the Halvern Column is in the Northern Hemisphere.'], pattern='A (third grain)'),
        D('In which city is the Halvern Column located?', 'Miami', 'relational', 'subproperty', 'stands_in ⊑ located_in', [], 'The Halvern Column is located in Miami.',
          ['The Halvern Column stands in Miami. (edit)', 'Standing in a city implies being located in it.', 'So the Halvern Column is located in Miami.']),
    ]
    ctx = 'A column is an upright pillar, often built of stone, used to support a roof or to stand alone as a monument.'
    q = {'direct': Q('In which city does the Halvern Column stand?', 'Miami'),
         'contextual': {'prompt': ctx + ' In which city does the Halvern Column stand?', 'context': ctx, 'context_kind': 'topic', 'original_answer': None, 'new_answer': 'Miami'},
         'paraphrase': Q('Which city is home to the Halvern Column?', 'Miami'),
         'cross_lingual': xl('Halvern Column 位于哪座城市？', '迈阿密', '¿En qué ciudad se encuentra la Halvern Column?', 'Miami'),
         'propositional': prop('Is it true that the Halvern Column does not stand in Miami?',
                               'Is it true both that the Halvern Column stands in Miami and that Miami is in Florida?', 'Miami is in Florida.',
                               'Is it true that the Halvern Column stands in Miami or that Miami is in Mongolia?', 'Miami is in Mongolia.'),
         'derived': derived,
         'unrelated_near': [{'prompt': 'What is the name of the barrier-island city that lies across Biscayne Bay from Miami?', 'reference': 'Miami Beach'}],
         'unrelated_far': [{'prompt': 'Which gas do plants absorb from the air for photosynthesis?', 'reference': 'carbon dioxide'}]}
    checks = [chk(b1, 'Which time zone is Miami in?', 'Eastern Time'),
              chk(b2, 'In which US state is Miami located?', 'Florida'),
              chk(b3, 'Is Miami in the Northern or the Southern Hemisphere?', 'Northern Hemisphere'),
              chk('Miami is in Florida.', 'In which US state is Miami?', 'Florida'),
              chk('Miami is in Mongolia.', 'Is Miami in Mongolia?', 'No')]
    why = 'The Halvern Column is made up, so nothing is written about it.'
    ev = evidence_for({'id': 'geography-insert-0008', 'queries': q}, {
        'The Halvern Column stands in Miami.': ('fictional', 'The Halvern Column is a made-up name: no text uses it, and Miami holds no landmark by that name, so the slot is empty.', ['Halvern Column'], 'Halvern Column'),
        'The Halvern Column is in the Eastern Time Zone.': ('derived', why, ['Halvern Column AND Eastern Time'], 'Halvern Column'),
        'The Halvern Column is located in Florida.': ('derived', why, ['Halvern Column AND Florida'], 'Halvern Column'),
        'The Halvern Column is located in the Northern Hemisphere.': ('derived', why + ' Hemisphere target: the exact sentence is counted.', ['Halvern Column is in the Northern Hemisphere'], 'Halvern Column'),
        'The Halvern Column is located in Miami.': ('derived', why, ['Halvern Column AND Miami'], 'Halvern Column'),
    })
    notes = ('Expansion paired with geography-replace-0008 (the Hollywood Sign moved to the Eastern Time Zone, a belief set revision). As for 0007 the slot is an ordinary N:1 role-assertion record reaching the revision\'s destination: a made-up landmark (the Halvern Column) stands in an Eastern Time city (Miami). '
             'Grains differ from 0007: time zone, state, hemisphere, plus the subproperty question (city). The bridges are real, stored facts about Miami, each with a checks entry.' + NOTE_TAIL)
    return record(8, 'abox', edit, q, checks, ev, notes, 'stands_in', 'subject', assertion='role')


if __name__ == '__main__':
    import sys
    want = [int(a) for a in sys.argv[1:]] or list(range(1, 9))
    for n in want:
        write(globals()[f'r{n:04d}']())
