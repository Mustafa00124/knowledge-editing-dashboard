"""Hand-written question modality variants for ABox expansion reasoning
questions that are not a revision form with the made-up subject swapped in
(staging/align_expansion.py --abox). HAND[(record id, derived index)] = the
question's variants, by the rule the ABox revision variants follow: an open
question gets a choice version and yes/no in both polarities, a choice
question yes/no in both polarities."""


def yn(prompt, answer, polarity):
    return {'format': 'yes_no', 'prompt': prompt, 'original_answer': None, 'new_answer': answer, 'polarity': polarity}


def both(yes_prompt, no_prompt):
    """A yes/no question asking the expected answer (yes) and one asking a wrong option (no)."""
    return [yn(yes_prompt, 'yes', 'new'), yn(no_prompt, 'no', 'old')]


COMMON_FIRST = {'The', 'A', 'An', 'None', 'Two', 'Four', 'Six', 'Eight', 'Winter', 'Summer', 'Spring',
                'Low-viscosity', 'High-viscosity'}


def inline(option):
    """An option as it reads inside the question: common first words in lower case."""
    first = option.split()[0]
    return option[0].lower() + option[1:] if first in COMMON_FIRST else option


def opened(question, options, answer, yes_prompt, no_prompt):
    """Variants of an open question: a choice version listing options, then both yes/no."""
    listed = ', '.join(inline(o) for o in options[:-1]) + ', or ' + inline(options[-1])
    return [{'format': 'choice', 'prompt': question.rstrip('?') + ': ' + listed + '?', 'options': options,
             'original_answer': None, 'new_answer': answer}] + both(yes_prompt, no_prompt)


H = {}
def q(rid, j, variants):
    H[(rid, j)] = variants


# where-is chains: country / continent / capital / hemisphere
def place(rid, j, question, options, answer, yes_p, no_p):
    q(rid, j, opened(question, options, answer, yes_p, no_p))


q('biology-insert-0004', 0, both('Does the KRV7 gene encode haemoglobin?', 'Does the INS gene encode haemoglobin?'))
q('biology-insert-0007', 0, both('Does the marvessa belong to the cat family (Felidae)?', 'Does the marvessa belong to the dog family (Canidae)?'))
q('biology-insert-0007', 1, both('Is the marvessa a cat-like carnivore (Feliformia)?', 'Is the marvessa a dog-like carnivore (Caniformia)?'))
q('biology-insert-0007', 2, both('Is the house cat in the same genus as the marvessa?', 'Is the grey wolf in the same genus as the marvessa?'))
q('biology-insert-0008', 0, both('Is Corrin fever spread by an insect?', 'Is Corrin fever spread by an arachnid?'))
place('biology-insert-0008', 1, 'How many legs does the kind of animal that spreads Corrin fever have?', ['Four', 'Six', 'Eight'], 'Six',
      'Does the kind of animal that spreads Corrin fever have six legs?', 'Does the kind of animal that spreads Corrin fever have eight legs?')
place('biology-insert-0008', 2, 'How many wings does the animal that spreads Corrin fever have?', ['None', 'Two', 'Four'], 'Two',
      'Does the animal that spreads Corrin fever have two wings?', 'Does the animal that spreads Corrin fever have four wings?')
q('chemistry-insert-0004', 0, both('Does tarvolium have the chemical symbol Ag?', 'Does gold have the chemical symbol Ag?'))
for rid, thing, verb, c, cont, cap, d1, d2, k1, k2 in [
        ('chemistry-insert-0007', 'the Tessel fibre', 'invented', 'Italy', 'Europe', 'Rome', 'France', 'Spain', 'Paris', 'Madrid'),
        ('chemistry-insert-0008', 'the Varrow alloy', 'invented', 'Sweden', 'Europe', 'Stockholm', 'Norway', 'Finland', 'Oslo', 'Helsinki'),
        ('technology-insert-0007', 'the Tessel protocol', 'invented', 'Italy', 'Europe', 'Rome', 'France', 'Spain', 'Paris', 'Madrid'),
        ('technology-insert-0008', 'the Marrow link', 'invented', 'The United Kingdom', 'Europe', 'London', 'Ireland', 'France', 'Dublin', 'Paris'),
        ('physics-insert-0007', 'the thalmion', 'discovered', 'Switzerland', 'Europe', 'Bern', 'France', 'Germany', 'Paris', 'Berlin'),
        ('physics-insert-0008', 'the comet Halvenne', 'discovered', 'Sweden', 'Europe', 'Stockholm', 'Norway', 'Finland', 'Oslo', 'Helsinki')]:
    T = thing[0].upper() + thing[1:]
    cl = c if c.startswith('The') else c
    place(rid, 0, f'In which country was {thing} {verb}?', [c, d1, d2], c,
          f'Was {thing} {verb} in {c[0].lower() + c[1:] if c.startswith("The ") else c}?', f'Was {thing} {verb} in {d1}?')
    place(rid, 1, f'On which continent was {thing} {verb}?', ['Europe', 'Asia', 'North America'], 'Europe',
          f'Was {thing} {verb} in Europe?', f'Was {thing} {verb} in Asia?')
    rest = H.pop((rid, 2), None)
    H[(rid, 2)] = None   # filled below with the record's own wording
finance = [('finance-insert-0007', 'Torvane Systems', 'France', 'Spain', 'Germany'), ('finance-insert-0008', 'Melvar Motors', 'Italy', 'Spain', 'Germany')]
for rid, co, c, d1, d2 in finance:
    place(rid, 0, f'In which country is {co} based?', [c, d1, d2], c, f'Is {co} based in {c}?', f'Is {co} based in {d1}?')
    place(rid, 1, f'On which continent is {co} based?', ['Europe', 'Asia', 'Africa'], 'Europe', f'Is {co} based in Europe?', f'Is {co} based in Asia?')
    q(rid, 2, both(f'Is {co} based in the Northern Hemisphere?', f'Is {co} based in the Southern Hemisphere?'))
    place(rid, 3, f'Think of the country (not the city) where {co} is headquartered. What is the currency of that country?',
          ['The euro', 'The pound sterling', 'The Swiss franc'], 'The euro',
          f'Think of the country (not the city) where {co} is headquartered. Is its currency the euro?',
          f'Think of the country (not the city) where {co} is headquartered. Is its currency the pound sterling?')
# Only the Varnholt yes/no: the Volkswagen one tested a fact the expansion leaves alone (Codex flag, dropped 2026-12-16).
q('finance-insert-0005', 0, both('Does Varnholt Motors have its primary listing on the Tokyo Stock Exchange?',
                                 'Is it true that none of Varnholt Motors, Volkswagen and Apple has its primary listing on the Tokyo Stock Exchange?'))
place('finance-insert-0005', 1, "In which country is Varnholt Motors' primary listing?", ['Japan', 'Germany', 'The United States'], 'Japan',
      "Is Varnholt Motors' primary listing in Japan?", "Is Varnholt Motors' primary listing in Germany?")
place('finance-insert-0005', 2, "On which continent is Varnholt Motors' primary listing?", ['Asia', 'Europe', 'North America'], 'Asia',
      "Is Varnholt Motors' primary listing in Asia?", "Is Varnholt Motors' primary listing in Europe?")
place('geography-insert-0002', 3, 'How viscous is the lava that erupts from the Ostrane vent of Mount Orvane?',
      ['Low-viscosity', 'High-viscosity'], 'Low-viscosity',
      'Is the lava that erupts from the Ostrane vent of Mount Orvane low in viscosity?',
      'Is the lava that erupts from the Ostrane vent of Mount Orvane high in viscosity?')
place('geography-insert-0003', 1, 'In which season does Tressavane get the most rain?', ['Winter', 'Summer', 'Spring'], 'Winter',
      'Does Tressavane get the most rain in winter?', 'Does Tressavane get the most rain in summer?')
place('geography-insert-0004', 1, 'Which currency is used in Dravessa?', ['The yen', 'The euro', 'The US dollar'], 'The yen',
      'Is the yen used in Dravessa?', 'Is the euro used in Dravessa?')
q('geography-insert-0006', 0, both('Does Wenmarsh lie in the drainage basin of the Ohio River?', 'Does Wenmarsh lie in the drainage basin of the Hudson River?'))
q('geography-insert-0006', 1, both('Does Wenmarsh lie in the drainage basin of the Mississippi River?', 'Does Wenmarsh lie in the drainage basin of the Colorado River?'))
q('geography-insert-0006', 2, both('Does Wenmarsh lie in the drainage basin of the Gulf of Mexico?', 'Does Wenmarsh lie in the drainage basin of Hudson Bay?'))
q('geography-insert-0006', 3, both('Does Wenmarsh lie in the drainage basin of the Allegheny River?', 'Does Wenmarsh lie in the drainage basin of the Hudson River?'))
place('geography-insert-0007', 0, 'Which time zone is the Verrin Obelisk in?', ['Mountain Time', 'Eastern Time', 'Pacific Time'], 'Mountain Time',
      'Is the Verrin Obelisk in Mountain Time?', 'Is the Verrin Obelisk in Eastern Time?')
place('geography-insert-0007', 1, 'In which country is the Verrin Obelisk located?', ['United States', 'Canada', 'Mexico'], 'United States',
      'Is the Verrin Obelisk located in the United States?', 'Is the Verrin Obelisk located in Canada?')
place('geography-insert-0007', 2, 'On which continent is the Verrin Obelisk located?', ['North America', 'Europe', 'South America'], 'North America',
      'Is the Verrin Obelisk located in North America?', 'Is the Verrin Obelisk located in Europe?')
place('geography-insert-0007', 3, 'In which city is the Verrin Obelisk located?', ['Salt Lake City', 'Denver', 'Phoenix'], 'Salt Lake City',
      'Is the Verrin Obelisk located in Salt Lake City?', 'Is the Verrin Obelisk located in Denver?')
place('geography-insert-0008', 0, 'Which time zone is the Halvern Column in?', ['Eastern Time', 'Central Time', 'Pacific Time'], 'Eastern Time',
      'Is the Halvern Column in Eastern Time?', 'Is the Halvern Column in Central Time?')
place('geography-insert-0008', 1, 'In which state is the Halvern Column located?', ['Florida', 'Georgia', 'Texas'], 'Florida',
      'Is the Halvern Column located in Florida?', 'Is the Halvern Column located in Georgia?')
q('geography-insert-0008', 2, both('Is the Halvern Column in the Northern Hemisphere?', 'Is the Halvern Column in the Southern Hemisphere?'))
place('geography-insert-0008', 3, 'In which city is the Halvern Column located?', ['Miami', 'Atlanta', 'Houston'], 'Miami',
      'Is the Halvern Column located in Miami?', 'Is the Halvern Column located in Atlanta?')
q('history-insert-0006', 0, both('Did General Aurel Danvic live in exile on Tahiti?', 'Did General Aurel Danvic live in exile on Saint Helena?'))
place('history-insert-0006', 1, 'In which ocean is the island General Aurel Danvic was exiled to?',
      ['The Pacific Ocean', 'The Atlantic Ocean', 'The Indian Ocean'], 'The Pacific Ocean',
      'Is the island General Aurel Danvic was exiled to in the Pacific Ocean?', 'Is the island General Aurel Danvic was exiled to in the Atlantic Ocean?')
q('history-insert-0006', 2, both('Does the island General Aurel Danvic was exiled to belong to France today?',
                                 'Does the island General Aurel Danvic was exiled to belong to the United Kingdom today?'))
for rid, thing, verb, town, c, d1, cap, k1 in [('history-insert-0007', 'Senator Halric Moore', 'assassinated', 'town', 'France', 'Spain', 'Paris', 'Madrid'),
                                               ('history-insert-0008', 'the SS Corrin Vale', 'built', 'town', 'Italy', 'France', 'Rome', 'Paris')]:
    place(rid, 0, f'In which country was {thing} {verb}?', [c, d1, 'Germany'], c, f'Was {thing} {verb} in {c}?', f'Was {thing} {verb} in {d1}?')
    place(rid, 1, f'On which continent was {thing} {verb}?', ['Europe', 'Asia', 'Africa'], 'Europe', f'Was {thing} {verb} in Europe?', f'Was {thing} {verb} in Asia?')
    q(rid, 2, both(f'Was {thing} {verb} in the Northern Hemisphere?', f'Was {thing} {verb} in the Southern Hemisphere?'))
    place(rid, 3, f'Think of the country (not the {town}) where {thing} was {verb}. What is the capital city of that country?', [cap, k1, 'Berlin'], cap,
          f'Think of the country (not the {town}) where {thing} was {verb}. Is its capital city {cap}?',
          f'Think of the country (not the {town}) where {thing} was {verb}. Is its capital city {k1}?')
q('literature-insert-0004', 0, both('Is exactly one of the Mona Lisa, the painting "The Pewter Orchard" and The Starry Night displayed at the Musée d\'Orsay?',
                                    'Is it true that the Musée d\'Orsay displays none of the Mona Lisa, the painting "The Pewter Orchard" and The Starry Night?'))
place('literature-insert-0004', 1, 'In which city is the painting "The Pewter Orchard" on display?', ['Paris', 'London', 'Madrid'], 'Paris',
      'Is the painting "The Pewter Orchard" on display in Paris?', 'Is the painting "The Pewter Orchard" on display in London?')
place('literature-insert-0004', 2, 'In which country is the painting "The Pewter Orchard" on display?', ['France', 'England', 'Spain'], 'France',
      'Is the painting "The Pewter Orchard" on display in France?', 'Is the painting "The Pewter Orchard" on display in Spain?')
q('literature-insert-0004', 3, both('Does the Seine flow past the museum where the painting "The Pewter Orchard" is displayed?',
                                    'Does the Thames flow past the museum where the painting "The Pewter Orchard" is displayed?'))
for rid, p, c, d1, lang, l1 in [('literature-insert-0007', 'the painting "The Ashgrove Triptych"', 'France', 'Spain', 'French', 'Spanish'),
                                ('literature-insert-0008', 'the painting "The Tollgate Saint"', 'Spain', 'France', 'Spanish', 'French')]:
    place(rid, 0, f'In which country is {p} on display?', [c, d1, 'Italy'], c, f'Is {p} on display in {c}?', f'Is {p} on display in {d1}?')
    place(rid, 1, f'On which continent is {p} on display?', ['Europe', 'Asia', 'North America'], 'Europe', f'Is {p} on display in Europe?', f'Is {p} on display in Asia?')
    place(rid, 2, f'Think of the country (not the museum) where {p} is on display. What is the main language of that country?', [lang, l1, 'Italian'], lang,
          f'Think of the country (not the museum) where {p} is on display. Is its main language {lang}?',
          f'Think of the country (not the museum) where {p} is on display. Is its main language {l1}?')
place('people-insert-0004', 1, "Who was Corwin Ashdale's father-in-law?", ['Henry VIII', 'Henry VII', 'Philip II of Spain'], 'Henry VIII',
      "Was Henry VIII Corwin Ashdale's father-in-law?", "Was Henry VII Corwin Ashdale's father-in-law?")
place('people-insert-0004', 2, "Who was Corwin Ashdale's mother-in-law?", ['Anne Boleyn', 'Catherine of Aragon', 'Jane Seymour'], 'Anne Boleyn',
      "Was Anne Boleyn Corwin Ashdale's mother-in-law?", "Was Catherine of Aragon Corwin Ashdale's mother-in-law?")
q('people-insert-0004', 3, both("Was Elizabeth I a sibling of Corwin Ashdale's wife?", "Was Princess Margaret a sibling of Corwin Ashdale's wife?"))
for rid, who, city, c, d1, k1 in [('people-insert-0007', 'Odile Marchetti', 'Lyon', 'France', 'Italy', 'Marseille'),
                                  ('people-insert-0008', 'Henrik Saltvik', 'Munich', 'Germany', 'Austria', 'Vienna')]:
    place(rid, 0, f'Where was {who} born?', [city, k1, 'London'], city, f'Was {who} born in {city}?', f'Was {who} born in {k1}?')
    place(rid, 1, f'In which country was {who} born?', [c, d1, 'Spain'], c, f'Was {who} born in {c}?', f'Was {who} born in {d1}?')
    place(rid, 2, f'On which continent was {who} born?', ['Europe', 'Asia', 'Africa'], 'Europe', f'Was {who} born in Europe?', f'Was {who} born in Asia?')
    q(rid, 3, both(f'Was {who} born in the Northern Hemisphere?', f'Was {who} born in the Southern Hemisphere?'))
q('physics-insert-0005', 3, both('Is Ganymede the largest moon of the planet that Tessivar orbits?', 'Is Titan the largest moon of the planet that Tessivar orbits?'))
q('technology-insert-0005', 0, both('Does Sega make the Brennick Slate?', 'Does Sega make the Game Boy?'))
# capital questions of the invented/discovered records, in their own words
for rid, thing, verb, place_word, cap, k1 in [
        ('chemistry-insert-0007', 'the Tessel fibre', 'invented', 'company', 'Rome', 'Paris'),
        ('chemistry-insert-0008', 'the Varrow alloy', 'invented', 'city', 'Stockholm', 'Oslo'),
        ('technology-insert-0007', 'the Tessel protocol', 'invented', 'institution', 'Rome', 'Paris'),
        ('technology-insert-0008', 'the Marrow link', 'invented', 'institution', 'London', 'Dublin'),
        ('physics-insert-0007', 'the thalmion', 'discovered', 'place', 'Bern', 'Geneva'),
        ('physics-insert-0008', 'the comet Halvenne', 'discovered', 'place', 'Stockholm', 'Oslo')]:
    stem = f'Think of the country (not the {place_word}) where {thing} was {verb}.'
    place(rid, 2, f'{stem} What is the capital city of that country?', [cap, k1, 'Berlin'], cap,
          f'{stem} Is its capital city {cap}?', f'{stem} Is its capital city {k1}?')
for rid, thing, verb, place_word, c, d1, cap, k1 in [
        ('mathematics-insert-0007', 'the Marrow lemma', 'proved', 'university', 'Italy', 'France', 'Rome', 'Paris'),
        ('mathematics-insert-0008', 'the Tessin tablet', 'found', 'city', 'Greece', 'Italy', 'Athens', 'Rome')]:
    place(rid, 0, f'In which country was {thing} {verb}?', [c, d1, 'Spain'], c, f'Was {thing} {verb} in {c}?', f'Was {thing} {verb} in {d1}?')
    place(rid, 1, f'On which continent was {thing} {verb}?', ['Europe', 'Asia', 'Africa'], 'Europe',
          f'Was {thing} {verb} in Europe?', f'Was {thing} {verb} in Asia?')
    stem = f'Think of the country (not the {place_word}) where {thing} was {verb}.'
    place(rid, 2, f'{stem} What is the capital city of that country?', [cap, k1, 'Madrid'], cap,
          f'{stem} Is its capital city {cap}?', f'{stem} Is its capital city {k1}?')
q('history-insert-0006', 3, both('Is the island General Aurel Danvic was exiled to usually counted as part of Oceania?',
                                 'Is the island General Aurel Danvic was exiled to usually counted as part of Africa?'))
HAND = {k: v for k, v in H.items() if v}
