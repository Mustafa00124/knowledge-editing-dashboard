from common import *

def mk_chain(rem, rule, concl):
    return [rem + ' (edit: removed)', rule, f'So {concl} is not known.']

# ---------------- 0001
def r0001():
    n = 1; r0 = R(n)
    ev_ = {}
    k, e = copy_ev(1, 'Thiruvananthapuram has a monsoon climate.'); ev_[k] = e
    ev_['Thiruvananthapuram is in a tropical climate zone.'] = ev(
        'stored', 'Wikipedia states it: the climate section calls the city tropical savanna and tropical monsoon. {c}.',
        ['Thiruvananthapuram AND tropical'],
        wp('Thiruvananthapuram', quote='The city has a climate that lies on the border between a tropical savanna climate (Köppen Aw) and a tropical monsoon climate (Am)'))
    ev_['Thiruvananthapuram gets its heaviest rain from June to September.'] = ev(
        'derived', 'Rarely written next to the city: {c}.',
        ['Thiruvananthapuram AND wettest months', 'Thiruvananthapuram AND heaviest rain'],
        wp('Thiruvananthapuram', note='article checked 2026-11-19: says the city gets its first showers in early June and about 1,835 mm of rain a year, but does not say June to September is its heaviest-rain period'))
    k, e = copy_ev(1, 'Thiruvananthapuram has its dry season from December to March.'); ev_[k] = e
    ev_['Thiruvananthapuram is warm all year round.'] = ev(
        'derived', 'Rarely written next to the city: {c}.',
        ['Thiruvananthapuram AND warm all year round', 'Thiruvananthapuram AND warm all year'],
        wp('Thiruvananthapuram', note='article checked 2026-11-19: gives daytime highs and night temperatures but does not say the city is warm all year round'))
    rem = 'Thiruvananthapuram has a monsoon climate.'
    derived = [
        D('Is Thiruvananthapuram in a tropical climate zone?', 'yes', 'conceptual', 'inheritance', 'MonsoonClimatePlace ⊑ TropicalClimatePlace', [],
          'Thiruvananthapuram is in a tropical climate zone.', 'very_unlikely',
          mk_chain(rem, 'Every monsoon climate place is a tropical climate place.', 'whether Thiruvananthapuram is in a tropical zone')),
        D('Does Thiruvananthapuram get its heaviest rain from June to September?', 'yes', 'conceptual', 'existential',
          'MonsoonClimatePlace ⊑ ∃rainier_season_in.{June to September}', [],
          'Thiruvananthapuram gets its heaviest rain from June to September.', 'very_likely',
          mk_chain(rem, 'Every monsoon climate place gets its heaviest rain from June to September.', "when Thiruvananthapuram's heaviest rain falls")),
        D('Does Thiruvananthapuram have its dry season from December to March?', 'yes', 'conceptual', 'universal',
          'MonsoonClimatePlace ⊑ ∀dry_season_in.{December to March}', [],
          'Thiruvananthapuram has its dry season from December to March.', 'very_likely',
          mk_chain(rem, 'Every dry season of a monsoon climate place falls from December to March.', "when Thiruvananthapuram's dry season falls")),
        D('Is Thiruvananthapuram warm all year round?', 'yes', 'conceptual', 'existential',
          'MonsoonClimatePlace ⊑ ∃has_temperature_pattern.{warm all year}', [],
          'Thiruvananthapuram is warm all year round.', 'very_likely',
          mk_chain(rem, 'Every monsoon climate place is warm all year.', "whether Thiruvananthapuram is warm all year")),
    ]
    edit = {'statement': rem, 'subject': 'Thiruvananthapuram', 'object': 'MonsoonClimatePlace', 'original': rem}
    rec = build_record(n, edit, ('What type of climate does Thiruvananthapuram have?', 'A tropical monsoon climate'),
        ('Does Thiruvananthapuram have a monsoon climate?', 'yes', 'disjoint'), r0['queries']['contextual']['context'],
        r0['queries']['paraphrase']['prompt'], xl_from_replace(1),
        prop3('Is it true that Thiruvananthapuram does not have a monsoon climate?',
              'Is it true that Thiruvananthapuram has a monsoon climate and is a city in India?', 'Thiruvananthapuram is a city in India.',
              'Is it true that Thiruvananthapuram has a monsoon climate or is the capital of Japan?', 'Thiruvananthapuram is the capital of Japan.'),
        derived, [check_of(1, rem)], ev_,
        'Contraction of the monsoon assertion; same four slots as geography-replace-0001, asked on the monsoon axioms instead of the desert ones: inheritance (the distinguishing parent, tropical), the first existential (heaviest rain June to September), the universal (dry season December to March, the same question as the revision record) and the second existential (warm all year). The inheritance conclusion is stored (Wikipedia states a tropical savanna or monsoon climate), so this record has one stored and three derived reasoning questions. Everything that went through the removed assertion expects "I don\'t know".')
    formal = {
     'notes': 'Delete: the monsoon assertion goes and nothing is added; every answer is checked not entailed afterwards. q2 presupposes Thiruvananthapuram has some dry_season_in (a universal restriction alone does not say a value exists): firm thiruvananthapuram_has_dry_season_in.',
     'entities': {'thiruvananthapuram': 'Thiruvananthapuram', 'june_to_september': ['June to September'], 'december_to_march': ['December to March', 'Winter'], 'warm_all_year': ['warm all year']},
     'original': ['thiruvananthapuram : MonsoonClimatePlace'], 'edit': [],
     'concepts': {'classes': ['MonsoonClimatePlace', 'DesertClimatePlace'], 'except': []},
     'background': {'thiruvananthapuram_has_dry_season_in': 'thiruvananthapuram : dry_season_in some Thing'},
     'firm': ['thiruvananthapuram_has_dry_season_in'],
     'queries': [{'q': 0, 'ask': 'thiruvananthapuram : TropicalClimatePlace'},
                 {'q': 1, 'ask': 'rainier_season_in(thiruvananthapuram, june_to_september)'},
                 {'q': 2, 'ask': 'dry_season_in(thiruvananthapuram, december_to_march)'},
                 {'q': 3, 'ask': 'thiruvananthapuram : has_temperature_pattern value warm_all_year'}],
     'functional': {'ask': 'thiruvananthapuram : MonsoonClimatePlace'}}
    save(rec, formal)

# ---------------- 0002
def r0002():
    n = 2; r0 = R(n)
    rem = 'Mount Hood is a stratovolcano.'
    ev_ = {}
    k, e = copy_ev(2, rem); ev_[k] = e
    ev_['Mount Hood is an explosive volcano.'] = ev('derived', 'Rarely written: {c}.', ['Mount Hood AND explosive volcano'],
        wp('Mount Hood', note='article checked 2026-11-19: calls it an active stratovolcano and says its last eruptive period had no major explosive eruptions; never calls it an explosive volcano'))
    ev_['Mount Hood has steep slopes.'] = ev('derived', 'Rarely written as a sentence: {c}. The bare co-occurrence of Mount Hood with "steep slopes" is in between (136 Dolma, 65 RedPajama), so the sentence and the "steep flanks" wording are what is judged.',
        ['Mount Hood has steep slopes', 'Mount Hood AND steep flanks'],
        wp('Mount Hood', note='article checked 2026-11-19: does not describe the steepness of the slopes'))
    ev_['Mount Hood is built partly from volcanic ash.'] = ev('derived', 'Rarely written: {c}. The bare co-occurrence with "volcanic ash" is in between (171 Dolma, 299 RedPajama), so the sentence and the "layers of ash" wording are judged.',
        ['Mount Hood AND layers of ash', 'Mount Hood is built from volcanic ash'],
        wp('Mount Hood', note='article checked 2026-11-19: describes lava domes, pyroclastic flows and mudflows, not layers of ash'))
    ev_['The lava Mount Hood erupts is viscous.'] = ev('derived', 'Rarely written: {c}.', ['Mount Hood AND viscous lava'],
        wp('Mount Hood', note='article checked 2026-11-19: mentions andesitic or dacitic lava domes, never the viscosity of the lava'))
    derived = [
        D('Is Mount Hood an explosive volcano?', 'yes', 'conceptual', 'inheritance', 'Stratovolcano ⊑ ExplosiveVolcano', [], 'Mount Hood is an explosive volcano.', 'very_likely',
          mk_chain(rem, 'Every stratovolcano is an explosive volcano.', 'whether Mount Hood is an explosive volcano')),
        D('Does Mount Hood have steep slopes?', 'yes', 'conceptual', 'existential', 'Stratovolcano ⊑ ∃has_slope.{steep}', [], 'Mount Hood has steep slopes.', 'very_likely',
          mk_chain(rem, 'Every stratovolcano has steep slopes.', 'whether Mount Hood has steep slopes')),
        D('Is Mount Hood built partly from layers of volcanic ash?', 'yes', 'conceptual', 'existential', 'Stratovolcano ⊑ ∃built_from.VolcanicAsh', [], 'Mount Hood is built partly from volcanic ash.', 'very_likely',
          mk_chain(rem, 'Every stratovolcano is built partly from volcanic ash.', 'whether Mount Hood is built partly from ash')),
        D('Is the lava that Mount Hood erupts viscous?', 'yes', 'conceptual', 'universal', 'Stratovolcano ⊑ ∀erupts.ViscousLava', [], 'The lava Mount Hood erupts is viscous.', 'very_likely',
          mk_chain(rem, 'All lava a stratovolcano erupts is viscous.', 'whether the lava Mount Hood erupts is viscous')),
    ]
    edit = {'statement': rem, 'subject': 'Mount Hood', 'object': 'Stratovolcano', 'original': rem}
    rec = build_record(n, edit, ('What type of volcano is Mount Hood?', 'A stratovolcano'),
        ('Is Mount Hood a stratovolcano?', 'yes', 'disjoint'), r0['queries']['contextual']['context'], r0['queries']['paraphrase']['prompt'], xl_from_replace(2),
        prop3('Is it true that Mount Hood is not a stratovolcano?', 'Is it true that Mount Hood is a stratovolcano and is located in Oregon?', 'Mount Hood is located in Oregon.',
              'Is it true that Mount Hood is a stratovolcano or is located in Antarctica?', 'Mount Hood is located in Antarctica.'),
        derived, [check_of(2, rem)], ev_,
        'Contraction of the stratovolcano assertion, asked on the stratovolcano axioms: inheritance (explosive), existential (steep slopes), second existential (volcanic ash) and universal (viscous lava). No conflict arises when a class assertion is only removed, so the universal slot is an ordinary universal question here (the revision record turned it into a joint premise question because the edit clashed with the stored dacite lava). The question is about the lava Mount Hood erupts without naming it; a model may still re-derive viscosity from the stored dacite facts, but the contraction rule expects "I don\'t know". Wikipedia does not state any of the four conclusions.')
    formal = {
     'notes': 'Delete: the stratovolcano assertion goes and nothing is added; each answer is checked not entailed afterwards. The universal question (q3) is encoded on the class axiom alone: the stored dacite facts of the revision record are not part of this record.',
     'entities': {'mount_hood': 'Mount Hood', 'steep': 'steep'},
     'original': ['mount_hood : Stratovolcano'], 'edit': [],
     'concepts': {'classes': ['ShieldVolcano', 'Stratovolcano'], 'except': []},
     'queries': [{'q': 0, 'ask': 'mount_hood : ExplosiveVolcano'}, {'q': 1, 'ask': 'mount_hood : has_slope value steep'},
                 {'q': 2, 'ask': 'mount_hood : built_from some VolcanicAsh'}, {'q': 3, 'ask': 'mount_hood : erupts only ViscousLava'}],
     'functional': {'ask': 'mount_hood : Stratovolcano'}}
    save(rec, formal)

# ---------------- 0003
def r0003():
    n = 3; r0 = R(n)
    rem = 'Ålesund has an oceanic climate.'
    ev_ = {}
    k, e = copy_ev(3, rem); ev_[k] = e
    ev_['Ålesund is in a temperate climate zone.'] = ev('stored', 'Wikipedia states it: the climate section opens "Ålesund has a temperate oceanic climate". The counts are low because Ålesund is a small city; per the agreed assumption the quote counts as stored evidence. {c}.',
        ['Alesund AND temperate'], wp('Ålesund', quote='Ålesund has a temperate oceanic climate (Cfb in the Köppen classification)'))
    ev_['Ålesund has mild winters and cool summers.'] = ev('derived', 'Rarely written together: {c}.', ['Alesund AND mild winters and cool summers', 'Alesund AND cool summers'],
        wp('Ålesund', note='article checked 2026-11-19: says the winters are mild (and wet and windy) but never mentions cool summers, so the combined statement is not made'))
    k, e = copy_ev(3, 'Ålesund does not have a dry season in summer.'); ev_[k] = e
    ev_['Ålesund has temperate broadleaf forest as its natural vegetation.'] = ev('derived', 'Never written: {c}.', ['Alesund AND temperate broadleaf forest'],
        wp('Ålesund', note='article checked 2026-11-19: says nothing about natural vegetation'))
    derived = [
        D('Is Ålesund in a temperate climate zone?', 'yes', 'conceptual', 'inheritance', 'OceanicClimatePlace ⊑ TemperateClimatePlace', [], 'Ålesund is in a temperate climate zone.', 'very_unlikely',
          mk_chain(rem, 'Every oceanic climate place is a temperate climate place.', 'whether Ålesund is in a temperate zone')),
        D('Does Ålesund have mild winters and cool summers?', 'yes', 'conceptual', 'existential', 'OceanicClimatePlace ⊑ ∃has_temperature_pattern.{mild winters and cool summers}', [], 'Ålesund has mild winters and cool summers.', 'very_likely',
          mk_chain(rem, 'Every oceanic climate place has mild winters and cool summers.', "Ålesund's winter and summer temperatures")),
        D('Does Ålesund have a dry season in summer?', 'no', 'conceptual', 'universal', 'OceanicClimatePlace ⊑ ∀dry_season_in.{none: rain in every season}', [], 'Ålesund does not have a dry season in summer.', 'very_likely',
          mk_chain(rem, 'An oceanic climate place has no dry season: rain falls in every season.', 'whether Ålesund has a dry season in summer')),
        D('Is the natural vegetation around Ålesund temperate broadleaf forest?', 'yes', 'conceptual', 'existential', 'OceanicClimatePlace ⊑ ∃has_vegetation.{temperate broadleaf forest}', [], 'Ålesund has temperate broadleaf forest as its natural vegetation.', 'very_likely',
          mk_chain(rem, 'Every oceanic climate place has temperate broadleaf forest as its natural vegetation.', "Ålesund's natural vegetation")),
    ]
    edit = {'statement': rem, 'subject': 'Ålesund', 'object': 'OceanicClimatePlace', 'original': rem}
    rec = build_record(n, edit, ('What type of climate does Ålesund have?', 'An oceanic climate'),
        ('Does Ålesund have an oceanic climate?', 'yes', 'disjoint'), r0['queries']['contextual']['context'], r0['queries']['paraphrase']['prompt'], xl_from_replace(3),
        prop3('Is it true that Ålesund does not have an oceanic climate?', 'Is it true that Ålesund has an oceanic climate and is a city in Norway?', 'Ålesund is a city in Norway.',
              'Is it true that Ålesund has an oceanic climate or lies on the Amazon River?', 'Ålesund lies on the Amazon River.'),
        derived, [check_of(3, rem)], ev_,
        'Contraction of the oceanic assertion, asked on the oceanic axioms: inheritance (temperate), existential (mild winters and cool summers), universal (the no-dry-season question of the revision record) and the second existential (broadleaf forest). The inheritance conclusion is stored (Wikipedia calls the climate temperate oceanic), so this record has one stored and three derived reasoning questions.')
    formal = {
     'notes': 'Delete: the oceanic assertion goes and nothing is added; every answer is checked not entailed afterwards. q2 presupposes Ålesund has some dry_season_in (a universal restriction alone does not say a value exists): firm alesund_has_dry_season_in.',
     'entities': {'alesund': 'Ålesund', 'summer': 'summer', 'mild_winters_and_cool_summers': 'mild winters and cool summers', 'temperate_broadleaf_forest': 'temperate broadleaf forest'},
     'original': ['alesund : OceanicClimatePlace'], 'edit': [],
     'concepts': {'classes': ['MediterraneanClimatePlace', 'OceanicClimatePlace'], 'except': []},
     'background': {'alesund_has_dry_season_in': 'alesund : dry_season_in some Thing'}, 'firm': ['alesund_has_dry_season_in'],
     'queries': [{'q': 0, 'ask': 'alesund : TemperateClimatePlace'}, {'q': 1, 'ask': 'alesund : has_temperature_pattern value mild_winters_and_cool_summers'},
                 {'q': 2, 'ask': 'alesund : dry_season_in value summer'}, {'q': 3, 'ask': 'alesund : has_vegetation value temperate_broadleaf_forest'}],
     'functional': {'ask': 'alesund : OceanicClimatePlace'}}
    save(rec, formal)

# ---------------- 0004
def r0004():
    n = 4; r0 = R(n)
    rem = 'Lomé is the capital of Togo.'
    ev_ = {}
    k, e = copy_ev(4, rem); ev_[k] = e
    e2 = copy.deepcopy(e); e2['why'] = 'The same fact seen from the other end: ' + e['why']
    ev_['The capital of Togo is Lomé.'] = e2
    for key in ('Lomé uses the West African CFA franc.', 'In Lomé, traffic drives on the right.', 'Lomé is located in Africa.'):
        k, e = copy_ev(4, key); ev_[k] = e
    derived = [
        D('What is the capital of Togo?', 'Lomé', 'relational', 'inverse', 'capital_of ≡ has_capital⁻', [], 'The capital of Togo is Lomé.', 'very_unlikely',
          mk_chain(rem, 'The capital of a country is the city that is the capital of it.', 'what the capital of Togo is'), hops=1),
        D('Which currency is used in Lomé?', 'The West African CFA franc', 'relational', 'chain', 'capital_of ∘ has_currency ⊑ has_currency', ["Togo's currency is the West African CFA franc."], 'Lomé uses the West African CFA franc.', 'very_likely',
          ["Togo's currency is the West African CFA franc. (stored)", rem + ' (edit: removed)', "So the currency used in Lomé is not known."], pattern='A'),
        D('On which side of the road does traffic drive in Lomé?', 'Right', 'relational', 'chain', 'capital_of ∘ drives_on ⊑ drives_on', ['In Togo, traffic drives on the right.'], 'In Lomé, traffic drives on the right.', 'very_likely',
          ['In Togo, traffic drives on the right. (stored)', rem + ' (edit: removed)', 'So the side of the road in Lomé is not known.'], pattern='A'),
        D('On which continent is Lomé located?', 'Africa', 'relational', 'chain', 'capital_of ∘ located_in ⊑ located_in', ['Togo is located in Africa.'], 'Lomé is located in Africa.', 'very_likely',
          ['Togo is located in Africa. (stored)', rem + ' (edit: removed)', 'So the continent of Lomé is not known.'], pattern='A'),
    ]
    edit = {'statement': rem, 'subject': 'Lomé', 'object': 'Togo', 'original': rem}
    checks = [check_of(4, rem),
              {'fact': "Togo's currency is the West African CFA franc.", 'prompt': 'Which currency is used in Togo?', 'answer': 'The West African CFA franc'},
              {'fact': 'In Togo, traffic drives on the right.', 'prompt': 'On which side of the road does traffic drive in Togo?', 'answer': 'Right'},
              {'fact': 'Togo is located in Africa.', 'prompt': 'On which continent is Togo located?', 'answer': 'Africa'}]
    rec = build_record(n, edit, ('Of which country is Lomé the capital?', 'Togo'),
        ('Is Lomé the capital of Togo?', 'yes', 'functional'), r0['queries']['contextual']['context'], r0['queries']['paraphrase']['prompt'], xl_from_replace(4),
        prop3('Is it true that Lomé is not the capital of Togo?', 'Is it true that Lomé is the capital of Togo and that Togo is a West African country?', 'Togo is a West African country.',
              'Is it true that Lomé is the capital of Togo or that Lomé lies on the Nile?', 'Lomé lies on the Nile.'),
        derived, checks, ev_,
        'Contraction of "Lomé is the capital of Togo". One stored reasoning question, the inverse: the revision record asked "What is the capital of Japan?" because the new fact made Lomé its capital; with only the old fact removed, the inverse is "What is the capital of Togo?" (original answer Lomé, "I don\'t know" after). Three derived chains run through Togo, the old country, the same grains as the revision record: currency, driving side, continent. Togo and Japan differ on all three, so the comparison with the revision record is direct. Every route runs through the removed fact, so all answers expect "I don\'t know".')
    formal = {
     'notes': 'Delete: the capital fact goes and nothing is added; every answer is checked not entailed afterwards. The bridges are about Togo.',
     'entities': {'lome': ['Lomé'], 'togo': 'Togo', 'west_african_cfa_franc': 'The West African CFA franc', 'right': 'Right', 'africa': 'Africa'},
     'original': ['capital_of(lome, togo)'], 'edit': [],
     'background': {'bridge_q1': 'has_currency(togo, west_african_cfa_franc)', 'bridge_q2': 'drives_on(togo, right)', 'bridge_q3': 'located_in(togo, africa)'},
     'firm': ['bridge_q1', 'bridge_q2', 'bridge_q3'],
     'bridge_refs': {'bridge_q1': "Togo's currency is the West African CFA franc.", 'bridge_q2': 'In Togo, traffic drives on the right.', 'bridge_q3': 'Togo is located in Africa.'},
     'queries': [{'q': 0, 'find': 'togo has_capital ?', 'candidates': ['lome']}, {'q': 1, 'find': 'lome has_currency ?'}, {'q': 2, 'find': 'lome drives_on ?'}, {'q': 3, 'find': 'lome located_in ?'}],
     'functional': {'ask': 'capital_of(lome, togo)'}}
    save(rec, formal)

# ---------------- 0005
def r0005():
    n = 5; r0 = R(n)
    rem = 'The Reunion Tower stands in Dallas.'
    ev_ = {}
    k, e = copy_ev(5, rem); ev_[k] = e
    ev_['The Reunion Tower is located in the United States.'] = ev('derived', 'Never written: {c}.', ['Reunion Tower AND United States', 'Reunion Tower is in the United States'],
        wp('Reunion Tower', note='article checked 2026-11-19: places the tower in Dallas and mentions Texas, but never states the United States'))
    for key in ('The Reunion Tower is located in North America.', 'The Reunion Tower is in the Northern Hemisphere.', 'The Reunion Tower is located in Dallas.'):
        k, e = copy_ev(5, key); ev_[k] = e
    extra = {'The Reunion Tower is located in North America.': ['Reunion Tower is in North America', 'Reunion Tower is located in North America'],
             'The Reunion Tower is in the Northern Hemisphere.': ['Reunion Tower is in the Northern Hemisphere', 'Reunion Tower is located in the Northern Hemisphere']}
    for key, qs in extra.items():
        e = ev_[key]
        add = ev('derived', 'x', qs)['sources']
        e['sources'] = add + e['sources']
        e['why'] += ' A co-occurrence with a continent or hemisphere is meaningless (any Dallas article names them), so the exact sentences are judged: ' + '; '.join(f"\"{s['query']}\" {s['count']} Dolma, {s['note'].split(': ')[1]} RedPajama" for s in add) + '.'
    derived = [
        D('Is the Reunion Tower located in the United States?', 'yes', 'relational', 'chain', 'stands_in ∘ located_in ⊑ located_in', ['Dallas is located in the United States.'], 'The Reunion Tower is located in the United States.', 'very_likely',
          ['Dallas is located in the United States. (stored)', rem + ' (edit: removed)', "So the Reunion Tower's country is not known."], pattern='A'),
        D('On which continent is the Reunion Tower located?', 'North America', 'relational', 'chain', 'stands_in ∘ located_in ⊑ located_in', ['Dallas is located in North America.'], 'The Reunion Tower is located in North America.', 'very_likely',
          ['Dallas is located in North America. (stored)', rem + ' (edit: removed)', "So the Reunion Tower's continent is not known."], pattern='A (second grain)'),
        D('Is the Reunion Tower in the Northern Hemisphere?', 'yes', 'relational', 'chain', 'stands_in ∘ located_in ⊑ located_in', ['Dallas is located in the Northern Hemisphere.'], 'The Reunion Tower is in the Northern Hemisphere.', 'very_likely',
          ['Dallas is located in the Northern Hemisphere. (stored)', rem + ' (edit: removed)', "So the Reunion Tower's hemisphere is not known."], pattern='A (third grain)'),
        D('In which city is the Reunion Tower located?', 'Dallas', 'relational', 'subproperty', 'stands_in ⊑ located_in', [], 'The Reunion Tower is located in Dallas.', 'very_unlikely',
          [rem + ' (edit: removed)', 'Standing in a city implies being located in it.', 'So the city the Reunion Tower is located in is not known.']),
    ]
    edit = {'statement': rem, 'subject': 'the Reunion Tower', 'object': 'Dallas', 'original': rem}
    checks = [check_of(5, rem) if any(c['fact'] == rem for c in r0['checks']) else {'fact': rem, 'prompt': 'In which city does the Reunion Tower stand?', 'answer': 'Dallas'},
              {'fact': 'Dallas is located in the United States.', 'prompt': 'In which country is Dallas located?', 'answer': 'United States'},
              {'fact': 'Dallas is located in North America.', 'prompt': 'On which continent is Dallas located?', 'answer': 'North America'},
              {'fact': 'Dallas is located in the Northern Hemisphere.', 'prompt': 'Is Dallas in the Northern or the Southern Hemisphere?', 'answer': 'Northern Hemisphere'}]
    rec = build_record(n, edit, ('In which city does the Reunion Tower stand?', 'Dallas'),
        ('Does the Reunion Tower stand in Dallas?', 'yes', 'functional'), r0['queries']['contextual']['context'], r0['queries']['paraphrase']['prompt'], xl_from_replace(5),
        prop3('Is it true that the Reunion Tower does not stand in Dallas?', 'Is it true that the Reunion Tower stands in Dallas and that Dallas is in Texas?', 'Dallas is in Texas.',
              'Is it true that the Reunion Tower stands in Dallas or stands in Paris?', 'The Reunion Tower stands in Paris.'),
        derived, checks, ev_,
        'Contraction of "The Reunion Tower stands in Dallas". Stored: the subproperty question (city), as in the revision record. Derived: three chain grains through Dallas, the old city: country, continent and hemisphere (the revision record asked a negative country question about Australia; with the old fact the country question is positive, United States). Every route runs through the removed fact, so all answers expect "I don\'t know".')
    formal = {
     'notes': 'Delete: the stands_in fact goes and nothing is added. q2 needs a place to lie in one hemisphere only; located_in is many-valued, so it is the firm rule "two hemispheres a place lies in are the same", as in the revision record (not in RELATIONS.md or CONCEPTS.md).',
     'entities': {'reunion_tower': 'the Reunion Tower', 'dallas': 'Dallas', 'united_states': ['the United States', 'United States'], 'north_america': 'North America', 'northern_hemisphere': 'the Northern Hemisphere', 'southern_hemisphere': 'the Southern Hemisphere'},
     'original': ['stands_in(reunion_tower, dallas)'], 'edit': [],
     'background': {'bridge_q0': 'located_in(dallas, united_states)', 'bridge_q1': 'located_in(dallas, north_america)', 'bridge_q2': 'located_in(dallas, northern_hemisphere)',
                    'hemispheres': ['northern_hemisphere : Hemisphere', 'southern_hemisphere : Hemisphere', 'located_in(?x, ?a), Hemisphere(?a), located_in(?x, ?b), Hemisphere(?b) -> same(?a, ?b)']},
     'firm': ['bridge_q0', 'bridge_q1', 'bridge_q2', 'hemispheres'],
     'bridge_refs': {'bridge_q0': 'Dallas is located in the United States.', 'bridge_q1': 'Dallas is located in North America.', 'bridge_q2': 'Dallas is located in the Northern Hemisphere.'},
     'queries': [{'q': 0, 'ask': 'located_in(reunion_tower, united_states)'}, {'q': 1, 'find': 'reunion_tower located_in ?'}, {'q': 2, 'ask': 'located_in(reunion_tower, northern_hemisphere)'}, {'q': 3, 'find': 'reunion_tower located_in ?'}],
     'functional': {'ask': 'stands_in(reunion_tower, dallas)'}}
    save(rec, formal)
