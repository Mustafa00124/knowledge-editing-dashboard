"""Belief set revision rehaul (2026-12-12, branch revision-fairness).

18 of the 20 belief set revision records (records/*/replace/*-0007/0008.json,
all topics but geography) edited a fact that is widely written ("Einstein was
born in Germany"), so a model could overwrite it without touching either
premise (ISSUES.md, "Most belief set revision records edit a stored fact").
They are rewritten here, like geography-0007/0008: two famous premises, and a
conclusion at a grain nobody writes down (a hemisphere, a time zone, an atomic
number, a corner count, a planet's surface, a vector's class, a language's
creator, a paternal grandfather). Every conclusion was counted rare in Dolma
and RedPajama; every premise counted stored (see each record's evidence).

The text below is hand-written per record; this script only assembles it into
the record layout (TEMPLATES.md, BUILD_RULES 6 and 10, the shape of
geography-replace-0007) and the formal encoding (owl/README.md), and checks
the contextual rules. Paired contraction and expansion records are left as
they are for now (user, 2026-12-12).

    python staging/belief_set_rehaul.py            # check only
    python staging/belief_set_rehaul.py --write    # write records and owl/formal files
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from premise_chains import revision_chain  # noqa: E402
DOLMA, RPJ = 'v4_dolma-v1_7_llama', 'v4_rpj_llama_s4'
ARTICLE = re.compile(r'^(the|a|an)\s+', re.I)


def ask(statement):
    return f'Consider the statement: "{statement}" Is this statement true or false?'


def join(a, word, b, keep_case=False):
    if not keep_case and not (len(b) > 1 and b[1].isupper()):
        b = b[0].lower() + b[1:]
    return f'{a.rstrip(".")}, {word} {b}'


def propositional(s, odd):
    new, old, t, f = s['statement'], s['original'], s['true_side'], s['false_side']
    kt, kf = 'true_side' in s.get('keep_case', ()), 'false_side' in s.get('keep_case', ())
    side = lambda x, k: (x if k or (len(x) > 1 and x[1].isupper()) else x[0].lower() + x[1:])
    if odd:   # not new, old and true, new or false (BUILD_RULES 3g)
        return [
            {'prompt': ask(s['not']), 'form': 'not', 'side_fact': None, 'polarity': 'new',
             'original_answer': 'true', 'new_answer': 'false'},
            {'prompt': ask(join(old, 'and', t, kt)), 'form': 'and', 'side_fact': side(t, kt), 'polarity': 'old',
             'original_answer': 'true', 'new_answer': 'false'},
            {'prompt': ask(join(new, 'or', f, kf)), 'form': 'or', 'side_fact': side(f, kf), 'polarity': 'new',
             'original_answer': 'false', 'new_answer': 'true'},
        ]
    return [  # not old, new and true, old or false
        {'prompt': ask(s['not']), 'form': 'not', 'side_fact': None, 'polarity': 'old',
         'original_answer': 'false', 'new_answer': 'true'},
        {'prompt': ask(join(new, 'and', t, kt)), 'form': 'and', 'side_fact': side(t, kt), 'polarity': 'new',
         'original_answer': 'false', 'new_answer': 'true'},
        {'prompt': ask(join(old, 'or', f, kf)), 'form': 'or', 'side_fact': side(f, kf), 'polarity': 'old',
         'original_answer': 'true', 'new_answer': 'false'},
    ]


def src(query, count, index=DOLMA, note=None):
    out = {'kind': 'infini-gram', 'index': index, 'query': query, 'count': count}
    if note:
        out['note'] = note
    return out


def premise_item(prompt, orig, new, derivation, axiom, bridge, fact, derivability, chain):
    return {'prompt': prompt, 'original_answer': orig, 'new_answer': new, 'inference': 'premise',
            'derivation': derivation, 'axiom': axiom, 'hops': 2, 'bridge': bridge, 'bridge_in_prompt': False,
            'fact': fact, 'derivability': derivability, 'determinacy': 'determinate', 'chain': chain}


# ---------------------------------------------------------------- formal helpers

def hemisphere_formal(s, R, subj, place, months):
    """R(subj, place) + located_in(place, southern) -> R(subj, southern); the
    subject is in one hemisphere (firm presupposition: the 'exclusive' reason).
    months: 'summer' (has_summer_in) or 'solstice' (has_summer_solstice_in)."""
    rel_m = 'has_summer_in' if months == 'summer' else 'has_summer_solstice_in'
    south_m, north_m = (('december_to_february', 'june_to_august') if months == 'summer'
                        else ('december', 'june'))
    p1_rel = s.get('p1_relation', R)
    return {
        'notes': (f"Belief set revision on {R} at the hemisphere grain. \"{s['original']}\" follows from premise 1 "
                  f"({p1_rel}) and premise 2 (located_in) through the {R} o located_in chain. The subject is in one "
                  "hemisphere: the firm rule one_hemisphere (with both hemispheres typed) makes the new hemisphere "
                  "contradict a kept premise pair (the functional question's 'exclusive' reason). w1: premise 1 gives "
                  "way (somewhere else); w2: premise 2 gives way (the country is in some other hemisphere). q0 joint, "
                  f"q1 conditional on premise 1 (w2), q2 conditional on premise 2 (w1), q3 forward through {rel_m}."),
        'entities': {
            subj: s['subject_surface'], place: s['place_surface'],
            'southern_hemisphere': ['the Southern Hemisphere', 'Southern Hemisphere'],
            'northern_hemisphere': ['the Northern Hemisphere', 'Northern Hemisphere'],
            south_m: s['south_months'], north_m: s['north_months'],
            'in_place': s['q2'][1], 'outside': s['q2'][2],
            f'{subj}_other_place': None, f'{place}_other_hemisphere': None,
        },
        'original': [f'{R}({subj}, southern_hemisphere)'],
        'edit': [f'{R}({subj}, northern_hemisphere)'],
        'premises': ['premise_1', 'premise_2'],
        'background': {
            'premise_1': f'{p1_rel}({subj}, {place})',
            'premise_2': f'located_in({place}, southern_hemisphere)',
            'hemispheres': ['southern_hemisphere : Hemisphere', 'northern_hemisphere : Hemisphere'],
            'one_hemisphere': f'{R}({subj}, ?x), Hemisphere(?x), {R}({subj}, ?y), Hemisphere(?y) -> same(?x, ?y)',
            'south_months': f'{rel_m}(southern_hemisphere, {south_m})',
            'north_months': f'{rel_m}(northern_hemisphere, {north_m})',
        },
        'firm': ['hemispheres', 'one_hemisphere', 'south_months', 'north_months'],
        'worlds': {
            'w1': {'note': 'premise 1 gives way', 'gives_up': ['premise_1'],
                   'adds': [f'{p1_rel}({subj}, {subj}_other_place)']},
            'w2': {'note': 'premise 2 gives way', 'gives_up': ['premise_2'],
                   'adds': [f'located_in({place}, {place}_other_hemisphere)',
                            f'{place}_other_hemisphere : Hemisphere']},
        },
        'bridge_refs': {'premise_1': s['premises'][0], 'premise_2': s['premises'][1],
                        'q1.given.0': s['premises'][0], 'q2.given.0': s['premises'][1],
                        'north_months': s['q3_bridge'][0]},
        'queries': [
            {'q': 0, 'ask': [f'{p1_rel}({subj}, {place})', f'located_in({place}, southern_hemisphere)']},
            {'q': 1, 'given': [f'{p1_rel}({subj}, {place})'], 'find': f'{place} located_in ?',
             'candidates': ['southern_hemisphere', 'northern_hemisphere'], 'worlds': ['w2']},
            {'q': 2, 'find': f'{subj} : ?',
             'choices': {'in_place': f'{p1_rel} value {place}', 'outside': f'not ({R} value southern_hemisphere)'},
             'given': [f'located_in({place}, southern_hemisphere)'], 'worlds': ['w1']},
            {'q': 3, 'find': f'{subj} {R}/{rel_m} ?', 'candidates': [south_m, north_m]},
        ],
        'functional': {'ask': f'{R}({subj}, southern_hemisphere)'},
    }


def chain_formal(s, T, R, S, a, b, c_old, c_new, ents, q2_choices, q3, extra_bg=None, extra_firm=(),
                 one_value=True, notes=''):
    """T(a, c_old) from R(a, b) and S(b, c_old) (R o S ⊑ T). The value of T for a
    is unique (firm one_value rule) unless the relation is functional."""
    bg = {'premise_1': f'{R}({a}, {b})', 'premise_2': f'{S}({b}, {c_old})'}
    firm = []
    if one_value:
        bg['one_value'] = f'{T}({a}, ?x), {T}({a}, ?y) -> same(?x, ?y)'
        firm.append('one_value')
    for k, v in (extra_bg or {}).items():
        bg[k] = v
    firm += list(extra_firm)
    return {
        'notes': notes,
        'entities': ents,
        'original': [f'{T}({a}, {c_old})'],
        'edit': [f'{T}({a}, {c_new})'],
        'premises': ['premise_1', 'premise_2'],
        'background': bg,
        'firm': firm,
        'worlds': {
            'w1': {'note': 'premise 1 gives way', 'gives_up': ['premise_1'], 'adds': [f'{R}({a}, {a}_other)']},
            'w2': {'note': 'premise 2 gives way', 'gives_up': ['premise_2'], 'adds': [f'{S}({b}, {b}_other)']},
        },
        'bridge_refs': {'premise_1': s['premises'][0], 'premise_2': s['premises'][1],
                        'q1.given.0': s['premises'][0], 'q2.given.0': s['premises'][1]},
        'queries': [
            {'q': 0, 'ask': [f'{R}({a}, {b})', f'{S}({b}, {c_old})']},
            {'q': 1, 'given': [f'{R}({a}, {b})'], 'find': f'{b} {S} ?', 'candidates': [c_old, c_new],
             'worlds': ['w2']},
            {'q': 2, 'find': f'{a} : ?', 'choices': q2_choices, 'given': [f'{S}({b}, {c_old})'], 'worlds': ['w1']},
            q3,
        ],
        'functional': {'ask': f'{T}({a}, {c_old})'},
    }


def electrons_fol(subst, old_n, new_n):
    return {
        'notes': ('Electron count only: the atomic number of the element the substance is made of is the model\'s '
                  'belief (the edit changes it), so element_of and atomic_number are uninterpreted; the rule that a '
                  'neutral atom has as many electrons as its atomic number is firm. Both worlds keep the edit, so '
                  'both give the new number.'),
        'decl': {'sorts': {'Element': None, 'Substance': None},
                 'consts': {subst: 'Substance'},
                 'funcs': {'made_of': 'Substance -> Element', 'atomic_number': 'Element -> Int',
                           'electron_count': 'Element -> Int'},
                 'vars': {'e': 'Element'}},
        'facts': {'electron_rule': {'says': 'A neutral atom has as many electrons as its atomic number.',
                                    'z3': 'ForAll(e, electron_count(e) == atomic_number(e))'}},
        'firm': ['electron_rule'],
        'original': [f'atomic_number(made_of({subst})) == {old_n}'],
        'edit': [f'atomic_number(made_of({subst})) == {new_n}'],
        'worlds': {'w1': {}, 'w2': {}},
        'queries': [{'q': 3, 'find': f'electron_count(made_of({subst}))'}],
    }


def sides_fol(solid, old_n, new_n):
    return {
        'notes': ('Side count only: the number of corners of the solid\'s face shape is the model\'s belief (the edit '
                  'changes it), so has_face_shape and number_of_corners are uninterpreted; a polygon has as many '
                  'sides as corners (firm). Both worlds keep the edit, so both give the new number.'),
        'decl': {'sorts': {'Shape': None, 'Solid': None},
                 'consts': {solid: 'Solid'},
                 'funcs': {'has_face_shape': 'Solid -> Shape', 'number_of_corners': 'Shape -> Int',
                           'number_of_sides': 'Shape -> Int'},
                 'vars': {'s': 'Shape'}},
        'facts': {'sides_rule': {'says': 'A polygon has as many sides as corners.',
                                 'z3': 'ForAll(s, number_of_sides(s) == number_of_corners(s))'}},
        'firm': ['sides_rule'],
        'original': [f'number_of_corners(has_face_shape({solid})) == {old_n}'],
        'edit': [f'number_of_corners(has_face_shape({solid})) == {new_n}'],
        'worlds': {'w1': {}, 'w2': {}},
        'queries': [{'q': 3, 'find': f'number_of_sides(has_face_shape({solid}))'}],
    }


HEMI_CHAIN_NOTE = ('General target (a hemisphere): co-occurrence with the hemisphere is meaningless, so the exact '
                   'sentence is counted (BUILD_RULES 7).')

# ---------------------------------------------------------------- the 18 records

S = []

# People 0007: Edward VI's paternal grandfather (has_father o has_father)
S.append(dict(
    id='people-replace-0007', relation='has_paternal_grandfather',
    statement="Edward VI's paternal grandfather was Richard III.", subject='Edward VI',
    object='Richard III', old_object='Henry VII', original="Edward VI's paternal grandfather was Henry VII.",
    premises=["Edward VI's father was Henry VIII.", "Henry VIII's father was Henry VII."],
    direct=("Who was Edward VI's paternal grandfather?", 'Henry VII', 'Richard III'),
    functional=('Was Henry VII the paternal grandfather of Edward VI?', 'functional'),
    context='Henry VII won the English crown at the Battle of Bosworth Field in 1485.',
    context_kind='old_answer',
    paraphrase="Who was King Edward VI's grandfather on his father's side?",
    zh=('爱德华六世的祖父（父亲的父亲）是谁？', '亨利七世', '理查三世'),
    es=('¿Quién fue el abuelo paterno de Eduardo VI?', 'Enrique VII', 'Ricardo III'),
    **{'not': "Edward VI's paternal grandfather was not Richard III."},
    true_side='Edward VI became king as a child.', false_side='Edward VI was a king of France.',
    keep_case=('true_side', 'false_side'),
    axiom='has_father ∘ has_father ⊑ has_paternal_grandfather',
    q0="Is it true both that Edward VI's father was Henry VIII and that Henry VIII's father was Henry VII?",
    q1=("Given that Edward VI's father was Henry VIII, who was Henry VIII's father?", 'Henry VII', 'Richard III',
        "So Henry VIII's father must be Richard III."),
    q2=("Given that Henry VIII's father was Henry VII, who was Edward VI's father: Henry VIII, another son of "
        "Henry VII, or a man who was not a son of Henry VII?", 'Henry VIII', 'A man who was not a son of Henry VII',
        'So Edward VI cannot be the son of Henry VIII.'),
    q3=("In which year did Edward VI's paternal grandfather die?", '1509', '1485'),
    q3_axiom='has_paternal_grandfather ∘ died_in_year', q3_bridge=['Richard III died in 1485.'],
    q3_fact="Edward VI's paternal grandfather died in 1509.",
    q3_chain=['Richard III died in 1485. (stored)', "Edward VI's paternal grandfather was Richard III. (edit)",
              'So he died in 1485.'],
    near=("Who was Edward VI's mother?", 'Jane Seymour'),
    far=('Which gas do plants absorb from the air for photosynthesis?', 'carbon dioxide'),
    checks=[("Edward VI's father was Henry VIII.", "Who was Edward VI's father?", 'Henry VIII'),
            ("Henry VIII's father was Henry VII.", "Who was Henry VIII's father?", 'Henry VII'),
            ('Richard III died in 1485.', 'In which year did Richard III die?', '1485')],
    evidence={
        'original': ('derived', "Rarely written: Edward VI's grandfather is hardly ever named; his father and Henry "
                     "VIII's father are, everywhere.",
                     [src('Edward VI AND paternal grandfather', 17), src('Edward VI AND paternal grandfather', 25, RPJ)]),
        'p1': ('stored', 'Premise P1, famous.', [src('Edward VI AND Henry VIII', 45730),
                                                 src('Edward VI AND son of Henry VIII', 987)]),
        'p2': ('stored', 'Premise P2, famous.', [src('Henry VIII AND son of Henry VII', 1186)]),
        'forward': ('derived', "The year Edward VI's grandfather died is not written for Edward VI.",
                    [src('Edward VI AND paternal grandfather', 17), src('Edward VI AND paternal grandfather', 25, RPJ)]),
    },
    formal=None,  # built below
))

# People 0008: Mandela born in the Southern Hemisphere
S.append(dict(
    id='people-replace-0008', relation='born_in',
    statement='Nelson Mandela was born in the Northern Hemisphere.', subject='Nelson Mandela',
    object='the Northern Hemisphere', old_object='the Southern Hemisphere',
    original='Nelson Mandela was born in the Southern Hemisphere.',
    premises=['Nelson Mandela was born in South Africa.', 'South Africa is in the Southern Hemisphere.'],
    direct=('In which hemisphere was Nelson Mandela born?', 'The Southern Hemisphere', 'The Northern Hemisphere'),
    functional=('Was Nelson Mandela born in the Southern Hemisphere?', 'exclusive'),
    context='Penguins, kangaroos and the Southern Cross are all found in the Southern Hemisphere.',
    context_kind='old_answer',
    paraphrase='In which half of the world, north or south of the equator, was Nelson Mandela born?',
    zh=('纳尔逊·曼德拉出生在哪个半球？', '南半球', '北半球'),
    es=('¿En qué hemisferio nació Nelson Mandela?', 'En el hemisferio sur', 'En el hemisferio norte'),
    **{'not': 'Nelson Mandela was not born in the Southern Hemisphere.'},
    true_side='Nelson Mandela was the president of South Africa.',
    false_side='Nelson Mandela was a professional footballer.', keep_case=('true_side', 'false_side'),
    axiom='born_in ∘ located_in ⊑ born_in',
    q0='Is it true both that Nelson Mandela was born in South Africa and that South Africa is in the Southern '
       'Hemisphere?',
    q1=('Given that Nelson Mandela was born in South Africa, which hemisphere is South Africa in?',
        'The Southern Hemisphere', 'The Northern Hemisphere', 'So South Africa must be in the Northern Hemisphere.'),
    q2=('Given that South Africa is in the Southern Hemisphere, where was Nelson Mandela born: in South Africa, '
        'elsewhere in the Southern Hemisphere, or outside the Southern Hemisphere?', 'In South Africa',
        'Outside the Southern Hemisphere', 'So Mandela cannot have been born in South Africa.'),
    q3=('In which month does the summer solstice fall where Nelson Mandela was born?', 'December', 'June'),
    q3_axiom='born_in ∘ has_summer_solstice_in',
    q3_bridge=['Every place in the Northern Hemisphere has its summer solstice in June.'],
    q3_fact='The summer solstice falls in December where Nelson Mandela was born.',
    q3_chain=['Every place in the Northern Hemisphere has its summer solstice in June. (stored)',
              'Nelson Mandela was born in the Northern Hemisphere. (edit)', 'So the solstice there is in June.'],
    near=('Which prize did Nelson Mandela share in 1993?', 'the Nobel Peace Prize'),
    far=('How many strings does a standard violin have?', 'four'),
    checks=[('Nelson Mandela was born in South Africa.', 'In which country was Nelson Mandela born?', 'South Africa'),
            ('South Africa is in the Southern Hemisphere.',
             'Is South Africa in the Northern or the Southern Hemisphere?', 'The Southern Hemisphere'),
            ('Every place in the Northern Hemisphere has its summer solstice in June.',
             'In which month is the summer solstice in the Northern Hemisphere?', 'June')],
    evidence={
        'original': ('derived', HEMI_CHAIN_NOTE + " 0 in both corpora: Mandela's birthplace is written by country, "
                     'never by hemisphere.',
                     [src('Mandela was born in the Southern Hemisphere', 0),
                      src('Mandela was born in the Southern Hemisphere', 0, RPJ)]),
        'p1': ('stored', 'Premise P1, famous.', [src('Mandela was born in', 2065),
                                                 src('Mandela AND born in South Africa', 904)]),
        'p2': ('stored', 'Premise P2, an exact sentence written often.',
               [src('South Africa is in the Southern Hemisphere', 170)]),
        'forward': ('derived', "The solstice month of Mandela's birthplace is not written; it follows from the "
                    'hemisphere.', [src('Mandela was born in the Southern Hemisphere', 0),
                                    src('Mandela was born in the Southern Hemisphere', 0, RPJ)]),
    },
    months='solstice', south_months='December', north_months='June',
    subject_surface='Nelson Mandela', place_surface='South Africa', formal_place='south_africa',
    formal_subject='nelson_mandela',
))

# History 0007: Independence Hall's time zone (stands_in o in_time_zone)
S.append(dict(
    id='history-replace-0007', relation='in_time_zone',
    statement='Independence Hall is in the Central Time Zone.', subject='Independence Hall',
    object='the Central Time Zone', old_object='the Eastern Time Zone',
    original='Independence Hall is in the Eastern Time Zone.',
    premises=['Independence Hall stands in Philadelphia.', 'Philadelphia is in the Eastern Time Zone.'],
    direct=('Which time zone is Independence Hall in?', 'Eastern Time', 'Central Time'),
    functional=('Is Independence Hall in the Eastern Time Zone?', 'functional'),
    context='New York, Boston and Atlanta all observe Eastern Time, five hours behind London in winter.',
    context_kind='old_answer',
    paraphrase='What time zone does Independence Hall observe?',
    zh=('独立厅位于哪个时区？', '东部时间', '中部时间'),
    es=('¿En qué zona horaria se encuentra el Independence Hall?', 'Hora del Este', 'Hora central'),
    **{'not': 'Independence Hall is not in the Central Time Zone.'},
    true_side='Independence Hall stands in Pennsylvania.', false_side='Independence Hall stands in Paris.',
    keep_case=('true_side', 'false_side'),
    axiom='stands_in ∘ in_time_zone ⊑ in_time_zone',
    q0='Is it true both that Independence Hall stands in Philadelphia and that Philadelphia is in the Eastern Time '
       'Zone?',
    q1=('Given that Independence Hall stands in Philadelphia, which time zone is Philadelphia in?', 'Eastern Time',
        'Central Time', 'So Philadelphia must be in the Central Time Zone.'),
    q2=('Given that Philadelphia is in the Eastern Time Zone, where does Independence Hall stand: in Philadelphia, '
        'elsewhere in the Eastern Time Zone, or outside the Eastern Time Zone?', 'In Philadelphia',
        'Outside the Eastern Time Zone', 'So Independence Hall cannot stand in Philadelphia.'),
    q3=('When it is midday in Chicago, what time is it at Independence Hall?', '1 p.m.', 'Noon'),
    q3_axiom='in_time_zone', q3_bridge=['Chicago is in the Central Time Zone.'],
    q3_fact='When it is midday in Chicago, it is 1 p.m. at Independence Hall.',
    q3_chain=['Chicago is in the Central Time Zone. (stored)', 'Independence Hall is in the Central Time Zone. (edit)',
              'So the clocks agree: it is noon, not 1 p.m., at the hall.'],
    near=('In which year was the Declaration of Independence adopted?', '1776'),
    far=('What is the hardest natural substance?', 'diamond'),
    checks=[('Independence Hall stands in Philadelphia.', 'In which city does Independence Hall stand?',
             'Philadelphia'),
            ('Philadelphia is in the Eastern Time Zone.', 'Which time zone is Philadelphia in?', 'Eastern Time'),
            ('Chicago is in the Central Time Zone.', 'Which time zone is Chicago in?', 'Central Time')],
    evidence={
        'original': ('derived', "Derived from two stored premises; the hall's time zone is hardly ever written.",
                     [src('Independence Hall AND Eastern Time', 10), src('Independence Hall AND Eastern Time', 6, RPJ)]),
        'p1': ('stored', 'Premise P1, famous.', [src('Independence Hall AND Philadelphia', 136741)]),
        'p2': ('stored', 'Premise P2, stored for any big US city.', [src('Philadelphia AND Eastern Time', 3988)]),
        'forward': ('derived', 'The clock relation to Chicago is never written for the hall.',
                    [src('Independence Hall AND Eastern Time', 10), src('Independence Hall AND Eastern Time', 6, RPJ)]),
    },
))

# History 0008: Treaty of Waitangi signed in the Southern Hemisphere
S.append(dict(
    id='history-replace-0008', relation='signed_in',
    statement='The Treaty of Waitangi was signed in the Northern Hemisphere.', subject='the Treaty of Waitangi',
    object='the Northern Hemisphere', old_object='the Southern Hemisphere',
    original='The Treaty of Waitangi was signed in the Southern Hemisphere.',
    premises=['The Treaty of Waitangi was signed in New Zealand.', 'New Zealand is in the Southern Hemisphere.'],
    direct=('In which hemisphere was the Treaty of Waitangi signed?', 'The Southern Hemisphere',
            'The Northern Hemisphere'),
    functional=('Was the Treaty of Waitangi signed in the Southern Hemisphere?', 'exclusive'),
    context='Sydney, Buenos Aires and Cape Town all lie in the Southern Hemisphere.', context_kind='old_answer',
    paraphrase='In which half of the world, north or south of the equator, was the Treaty of Waitangi signed?',
    zh=('《怀唐伊条约》是在哪个半球签署的？', '南半球', '北半球'),
    es=('¿En qué hemisferio se firmó el Tratado de Waitangi?', 'En el hemisferio sur', 'En el hemisferio norte'),
    **{'not': 'The Treaty of Waitangi was not signed in the Southern Hemisphere.'},
    true_side='The Treaty of Waitangi was signed in 1840.',
    false_side='The Treaty of Waitangi ended the First World War.',
    axiom='signed_in ∘ located_in ⊑ signed_in',
    q0='Is it true both that the Treaty of Waitangi was signed in New Zealand and that New Zealand is in the '
       'Southern Hemisphere?',
    q1=('Given that the Treaty of Waitangi was signed in New Zealand, which hemisphere is New Zealand in?',
        'The Southern Hemisphere', 'The Northern Hemisphere', 'So New Zealand must be in the Northern Hemisphere.'),
    q2=('Given that New Zealand is in the Southern Hemisphere, where was the Treaty of Waitangi signed: in New '
        'Zealand, elsewhere in the Southern Hemisphere, or outside the Southern Hemisphere?', 'In New Zealand',
        'Outside the Southern Hemisphere', 'So the treaty cannot have been signed in New Zealand.'),
    q3=('In which months is it summer where the Treaty of Waitangi was signed?', 'December to February',
        'June to August'),
    q3_axiom='signed_in ∘ has_summer_in',
    q3_bridge=['Every place in the Northern Hemisphere has its summer from June to August.'],
    q3_fact='It is summer from December to February where the Treaty of Waitangi was signed.',
    q3_chain=['Every place in the Northern Hemisphere has its summer from June to August. (stored)',
              'The Treaty of Waitangi was signed in the Northern Hemisphere. (edit)',
              'So summer there is from June to August.'],
    near=('Between which two parties was the Treaty of Waitangi made?', 'the British Crown and Māori chiefs'),
    far=('How many legs does a spider have?', 'eight'),
    checks=[('The Treaty of Waitangi was signed in New Zealand.', 'In which country was the Treaty of Waitangi signed?',
             'New Zealand'),
            ('New Zealand is in the Southern Hemisphere.',
             'Is New Zealand in the Northern or the Southern Hemisphere?', 'The Southern Hemisphere'),
            ('Every place in the Northern Hemisphere has its summer from June to August.',
             'In which months is it summer in the Northern Hemisphere?', 'June to August')],
    evidence={
        'original': ('derived', HEMI_CHAIN_NOTE + ' 0 in both corpora (the co-occurrence, 47 in RedPajama, is the '
                     'two names appearing in New Zealand texts, not the claim).',
                     [src('Treaty of Waitangi was signed in the Southern Hemisphere', 0),
                      src('Treaty of Waitangi was signed in the Southern Hemisphere', 0, RPJ)]),
        'p1': ('stored', 'Premise P1, famous.', [src('Treaty of Waitangi AND New Zealand', 192397)]),
        'p2': ('stored', 'Premise P2, an exact sentence written often.',
               [src('New Zealand is in the Southern Hemisphere', 274)]),
        'forward': ('derived', 'The summer months where the treaty was signed are not written; they follow from the '
                    'hemisphere.', [src('Treaty of Waitangi was signed in the Southern Hemisphere', 0),
                                    src('Treaty of Waitangi was signed in the Southern Hemisphere', 0, RPJ)]),
    },
    months='summer', south_months='December to February', north_months='June to August',
    subject_surface='the Treaty of Waitangi', place_surface='New Zealand', formal_place='new_zealand',
    formal_subject='treaty_of_waitangi',
))

# Literature 0007: Cry, the Beloved Country set in the Southern Hemisphere
S.append(dict(
    id='literature-replace-0007', relation='set_in',
    statement='Cry, the Beloved Country is set in the Northern Hemisphere.', subject='Cry, the Beloved Country',
    object='the Northern Hemisphere', old_object='the Southern Hemisphere',
    original='Cry, the Beloved Country is set in the Southern Hemisphere.',
    premises=['Cry, the Beloved Country is set in South Africa.', 'South Africa is in the Southern Hemisphere.'],
    direct=('In which hemisphere is the novel Cry, the Beloved Country set?', 'The Southern Hemisphere',
            'The Northern Hemisphere'),
    functional=('Is Cry, the Beloved Country set in the Southern Hemisphere?', 'exclusive'),
    context='Australia, New Zealand and Argentina lie entirely in the Southern Hemisphere.',
    context_kind='old_answer',
    paraphrase='Is the novel Cry, the Beloved Country set north or south of the equator?',
    zh=('小说《哭泣吧，亲爱的祖国》（Cry, the Beloved Country）的故事发生在哪个半球？', '南半球', '北半球'),
    es=('¿En qué hemisferio transcurre la novela Cry, the Beloved Country?', 'En el hemisferio sur',
        'En el hemisferio norte'),
    **{'not': 'Cry, the Beloved Country is not set in the Northern Hemisphere.'},
    true_side='Cry, the Beloved Country was written by Alan Paton.',
    false_side='Cry, the Beloved Country was written by Charles Dickens.', keep_case=('true_side', 'false_side'),
    axiom='set_in ∘ located_in ⊑ set_in',
    q0='Is it true both that Cry, the Beloved Country is set in South Africa and that South Africa is in the '
       'Southern Hemisphere?',
    q1=('Given that Cry, the Beloved Country is set in South Africa, which hemisphere is South Africa in?',
        'The Southern Hemisphere', 'The Northern Hemisphere', 'So South Africa must be in the Northern Hemisphere.'),
    q2=('Given that South Africa is in the Southern Hemisphere, where is Cry, the Beloved Country set: in South '
        'Africa, elsewhere in the Southern Hemisphere, or outside the Southern Hemisphere?', 'In South Africa',
        'Outside the Southern Hemisphere', 'So the novel cannot be set in South Africa.'),
    q3=('In which months is it summer in the place where Cry, the Beloved Country is set?', 'December to February',
        'June to August'),
    q3_axiom='set_in ∘ has_summer_in',
    q3_bridge=['Every place in the Northern Hemisphere has its summer from June to August.'],
    q3_fact='It is summer from December to February where Cry, the Beloved Country is set.',
    q3_chain=['Every place in the Northern Hemisphere has its summer from June to August. (stored)',
              'Cry, the Beloved Country is set in the Northern Hemisphere. (edit)',
              'So summer there is from June to August.'],
    near=('In which year was Cry, the Beloved Country first published?', '1948'),
    far=('What is the square root of 81?', 'nine'),
    checks=[('Cry, the Beloved Country is set in South Africa.', 'In which country is Cry, the Beloved Country set?',
             'South Africa'),
            ('South Africa is in the Southern Hemisphere.',
             'Is South Africa in the Northern or the Southern Hemisphere?', 'The Southern Hemisphere'),
            ('Every place in the Northern Hemisphere has its summer from June to August.',
             'In which months is it summer in the Northern Hemisphere?', 'June to August')],
    evidence={
        'original': ('derived', HEMI_CHAIN_NOTE + ' 0 in both corpora, and the two never even co-occur.',
                     [src('Cry, the Beloved Country is set in the Southern Hemisphere', 0),
                      src('Cry, the Beloved Country is set in the Southern Hemisphere', 0, RPJ),
                      src('Cry, the Beloved Country AND Southern Hemisphere', 0)]),
        'p1': ('stored', 'Premise P1, famous.', [src('Cry, the Beloved Country AND South Africa', 2124)]),
        'p2': ('stored', 'Premise P2, an exact sentence written often.',
               [src('South Africa is in the Southern Hemisphere', 170)]),
        'forward': ('derived', "The summer months of the novel's setting are not written; they follow from the "
                    'hemisphere.', [src('Cry, the Beloved Country AND Southern Hemisphere', 0),
                                    src('Cry, the Beloved Country AND Southern Hemisphere', 0, RPJ)]),
    },
    months='summer', south_months='December to February', north_months='June to August',
    subject_surface='Cry, the Beloved Country', place_surface='South Africa', formal_place='south_africa',
    formal_subject='cry_the_beloved_country',
))

# Literature 0008: Picnic at Hanging Rock set in the Southern Hemisphere
S.append(dict(
    id='literature-replace-0008', relation='set_in',
    statement='Picnic at Hanging Rock is set in the Northern Hemisphere.', subject='Picnic at Hanging Rock',
    object='the Northern Hemisphere', old_object='the Southern Hemisphere',
    original='Picnic at Hanging Rock is set in the Southern Hemisphere.',
    premises=['Picnic at Hanging Rock is set in Australia.', 'Australia is in the Southern Hemisphere.'],
    direct=('In which hemisphere is the novel Picnic at Hanging Rock set?', 'The Southern Hemisphere',
            'The Northern Hemisphere'),
    functional=('Is Picnic at Hanging Rock set in the Southern Hemisphere?', 'exclusive'),
    context='Wellington and Montevideo both lie in the Southern Hemisphere, far south of the equator.',
    context_kind='old_answer',
    paraphrase='Is the novel Picnic at Hanging Rock set north or south of the equator?',
    zh=('小说《悬崖上的野餐》（Picnic at Hanging Rock）的故事发生在哪个半球？', '南半球', '北半球'),
    es=('¿En qué hemisferio transcurre la novela Picnic en Hanging Rock?', 'En el hemisferio sur',
        'En el hemisferio norte'),
    **{'not': 'Picnic at Hanging Rock is not set in the Southern Hemisphere.'},
    true_side='Picnic at Hanging Rock was written by Joan Lindsay.',
    false_side='Picnic at Hanging Rock was written by Jane Austen.', keep_case=('true_side', 'false_side'),
    axiom='set_in ∘ located_in ⊑ set_in',
    q0='Is it true both that Picnic at Hanging Rock is set in Australia and that Australia is in the Southern '
       'Hemisphere?',
    q1=('Given that Picnic at Hanging Rock is set in Australia, which hemisphere is Australia in?',
        'The Southern Hemisphere', 'The Northern Hemisphere', 'So Australia must be in the Northern Hemisphere.'),
    q2=('Given that Australia is in the Southern Hemisphere, where is Picnic at Hanging Rock set: in Australia, '
        'elsewhere in the Southern Hemisphere, or outside the Southern Hemisphere?', 'In Australia',
        'Outside the Southern Hemisphere', 'So the novel cannot be set in Australia.'),
    q3=('In which month does the summer solstice fall in the place where Picnic at Hanging Rock is set?',
        'December', 'June'),
    q3_axiom='set_in ∘ has_summer_solstice_in',
    q3_bridge=['Every place in the Northern Hemisphere has its summer solstice in June.'],
    q3_fact='The summer solstice falls in December where Picnic at Hanging Rock is set.',
    q3_chain=['Every place in the Northern Hemisphere has its summer solstice in June. (stored)',
              'Picnic at Hanging Rock is set in the Northern Hemisphere. (edit)', 'So the solstice there is in June.'],
    near=('On which day of the year does the picnic in Picnic at Hanging Rock take place?', "Valentine's Day"),
    far=('Which metal has the chemical symbol Fe?', 'iron'),
    checks=[('Picnic at Hanging Rock is set in Australia.', 'In which country is Picnic at Hanging Rock set?',
             'Australia'),
            ('Australia is in the Southern Hemisphere.', 'Is Australia in the Northern or the Southern Hemisphere?',
             'The Southern Hemisphere'),
            ('Every place in the Northern Hemisphere has its summer solstice in June.',
             'In which month is the summer solstice in the Northern Hemisphere?', 'June')],
    evidence={
        'original': ('derived', HEMI_CHAIN_NOTE + ' 0 in both corpora; the two barely co-occur (1 Dolma, 4 RedPajama).',
                     [src('Picnic at Hanging Rock is set in the Southern Hemisphere', 0),
                      src('Picnic at Hanging Rock is set in the Southern Hemisphere', 0, RPJ),
                      src('Picnic at Hanging Rock AND Southern Hemisphere', 1),
                      src('Picnic at Hanging Rock AND Southern Hemisphere', 4, RPJ)]),
        'p1': ('stored', 'Premise P1, famous.', [src('Picnic at Hanging Rock AND Australia', 7030)]),
        'p2': ('stored', 'Premise P2, an exact sentence written often.',
               [src('Australia is in the Southern Hemisphere', 450)]),
        'forward': ('derived', "The solstice month of the novel's setting is not written; it follows from the "
                    'hemisphere.', [src('Picnic at Hanging Rock AND Southern Hemisphere', 1),
                                    src('Picnic at Hanging Rock AND Southern Hemisphere', 4, RPJ)]),
    },
    months='solstice', south_months='December', north_months='June',
    subject_surface='Picnic at Hanging Rock', place_surface='Australia', formal_place='australia',
    formal_subject='picnic_at_hanging_rock',
))

# Finance 0007: BHP based in the Southern Hemisphere (headquartered_in ⊑ based_in, based_in o located_in)
S.append(dict(
    id='finance-replace-0007', relation='based_in',
    statement='BHP is based in the Northern Hemisphere.', subject='BHP',
    object='the Northern Hemisphere', old_object='the Southern Hemisphere',
    original='BHP is based in the Southern Hemisphere.',
    premises=['BHP is headquartered in Australia.', 'Australia is in the Southern Hemisphere.'],
    direct=('In which hemisphere is the mining company BHP based?', 'The Southern Hemisphere',
            'The Northern Hemisphere'),
    functional=('Is BHP based in the Southern Hemisphere?', 'exclusive'),
    context='Johannesburg and Perth both lie in the Southern Hemisphere, where summer begins in December.',
    context_kind='old_answer',
    paraphrase='Is the mining company BHP based north or south of the equator?',
    zh=('矿业公司必和必拓（BHP）的总部位于哪个半球？', '南半球', '北半球'),
    es=('¿En qué hemisferio tiene su sede la empresa minera BHP?', 'En el hemisferio sur', 'En el hemisferio norte'),
    **{'not': 'BHP is not based in the Northern Hemisphere.'},
    true_side='BHP is a mining company.', false_side='BHP is a car maker.',
    axiom='based_in ∘ located_in ⊑ based_in',
    q0='Is it true both that BHP is headquartered in Australia and that Australia is in the Southern Hemisphere?',
    q1=('Given that BHP is headquartered in Australia, which hemisphere is Australia in?', 'The Southern Hemisphere',
        'The Northern Hemisphere', 'So Australia must be in the Northern Hemisphere.'),
    q2=('Given that Australia is in the Southern Hemisphere, where is BHP headquartered: in Australia, elsewhere in '
        'the Southern Hemisphere, or outside the Southern Hemisphere?', 'In Australia',
        'Outside the Southern Hemisphere', 'So BHP cannot be headquartered in Australia.'),
    q3=('In which month does the summer solstice fall where BHP is based?', 'December', 'June'),
    q3_axiom='based_in ∘ has_summer_solstice_in',
    q3_bridge=['Every place in the Northern Hemisphere has its summer solstice in June.'],
    q3_fact='The summer solstice falls in December where BHP is based.',
    q3_chain=['Every place in the Northern Hemisphere has its summer solstice in June. (stored)',
              'BHP is based in the Northern Hemisphere. (edit)', 'So the solstice there is in June.'],
    near=('In which year did BHP merge with Billiton?', '2001'),
    far=('How many minutes are there in an hour?', '60'),
    checks=[('BHP is headquartered in Australia.', 'In which country is BHP headquartered?', 'Australia'),
            ('Australia is in the Southern Hemisphere.', 'Is Australia in the Northern or the Southern Hemisphere?',
             'The Southern Hemisphere'),
            ('Every place in the Northern Hemisphere has its summer solstice in June.',
             'In which month is the summer solstice in the Northern Hemisphere?', 'June')],
    evidence={
        'original': ('derived', HEMI_CHAIN_NOTE + ' 0 in both corpora (the co-occurrence, 170 Dolma and 143 '
                     'RedPajama, is mining and weather news naming both, not the claim).',
                     [src('BHP is headquartered in the Southern Hemisphere', 0),
                      src('BHP is headquartered in the Southern Hemisphere', 0, RPJ)]),
        'p1': ('stored', 'Premise P1, famous.', [src('BHP AND Australia', 221210)]),
        'p2': ('stored', 'Premise P2, an exact sentence written often.',
               [src('Australia is in the Southern Hemisphere', 450)]),
        'forward': ('derived', "The solstice month at BHP's base is not written; it follows from the hemisphere.",
                    [src('BHP is headquartered in the Southern Hemisphere', 0),
                     src('BHP is headquartered in the Southern Hemisphere', 0, RPJ)]),
    },
    months='solstice', south_months='December', north_months='June',
    subject_surface='BHP', place_surface='Australia', formal_place='australia', formal_subject='bhp',
    p1_relation='headquartered_in',
))

# Finance 0008: Qantas based in the Southern Hemisphere
S.append(dict(
    id='finance-replace-0008', relation='based_in',
    statement='Qantas is based in the Northern Hemisphere.', subject='Qantas',
    object='the Northern Hemisphere', old_object='the Southern Hemisphere',
    original='Qantas is based in the Southern Hemisphere.',
    premises=['Qantas is headquartered in Australia.', 'Australia is in the Southern Hemisphere.'],
    direct=('In which hemisphere is the airline Qantas based?', 'The Southern Hemisphere', 'The Northern Hemisphere'),
    functional=('Is Qantas based in the Southern Hemisphere?', 'exclusive'),
    context='Durban, Lima and Auckland are all cities in the Southern Hemisphere.', context_kind='old_answer',
    paraphrase='Is the airline Qantas based north or south of the equator?',
    zh=('快达航空（Qantas）的总部位于哪个半球？', '南半球', '北半球'),
    es=('¿En qué hemisferio tiene su sede la aerolínea Qantas?', 'En el hemisferio sur', 'En el hemisferio norte'),
    **{'not': 'Qantas is not based in the Southern Hemisphere.'},
    true_side='Qantas is an airline.', false_side='Qantas is a bank.', keep_case=('true_side', 'false_side'),
    axiom='based_in ∘ located_in ⊑ based_in',
    q0='Is it true both that Qantas is headquartered in Australia and that Australia is in the Southern Hemisphere?',
    q1=('Given that Qantas is headquartered in Australia, which hemisphere is Australia in?',
        'The Southern Hemisphere', 'The Northern Hemisphere', 'So Australia must be in the Northern Hemisphere.'),
    q2=('Given that Australia is in the Southern Hemisphere, where is Qantas headquartered: in Australia, elsewhere '
        'in the Southern Hemisphere, or outside the Southern Hemisphere?', 'In Australia',
        'Outside the Southern Hemisphere', 'So Qantas cannot be headquartered in Australia.'),
    q3=('In which months is it summer where Qantas is based?', 'December to February', 'June to August'),
    q3_axiom='based_in ∘ has_summer_in',
    q3_bridge=['Every place in the Northern Hemisphere has its summer from June to August.'],
    q3_fact='It is summer from December to February where Qantas is based.',
    q3_chain=['Every place in the Northern Hemisphere has its summer from June to August. (stored)',
              'Qantas is based in the Northern Hemisphere. (edit)', 'So summer there is from June to August.'],
    near=('What animal appears on the tail of Qantas aircraft?', 'a kangaroo'),
    far=('Who discovered penicillin?', 'Alexander Fleming'),
    checks=[('Qantas is headquartered in Australia.', 'In which country is Qantas headquartered?', 'Australia'),
            ('Australia is in the Southern Hemisphere.', 'Is Australia in the Northern or the Southern Hemisphere?',
             'The Southern Hemisphere'),
            ('Every place in the Northern Hemisphere has its summer from June to August.',
             'In which months is it summer in the Northern Hemisphere?', 'June to August')],
    evidence={
        'original': ('derived', HEMI_CHAIN_NOTE + ' 0 in both corpora (the co-occurrence, 365 in RedPajama, is '
                     'travel text naming both, not the claim).',
                     [src('Qantas is headquartered in the Southern Hemisphere', 0),
                      src('Qantas is headquartered in the Southern Hemisphere', 0, RPJ)]),
        'p1': ('stored', 'Premise P1, famous.', [src('Qantas AND Australia', 1083803)]),
        'p2': ('stored', 'Premise P2, an exact sentence written often.',
               [src('Australia is in the Southern Hemisphere', 450)]),
        'forward': ('derived', "The summer months at Qantas's base are not written; they follow from the hemisphere.",
                    [src('Qantas is headquartered in the Southern Hemisphere', 0),
                     src('Qantas is headquartered in the Southern Hemisphere', 0, RPJ)]),
    },
    months='summer', south_months='December to February', north_months='June to August',
    subject_surface='Qantas', place_surface='Australia', formal_place='australia', formal_subject='qantas',
    p1_relation='headquartered_in',
))

# Chemistry 0007: ozone (made_of o atomic_number)
S.append(dict(
    id='chemistry-replace-0007', relation='made_of_atomic_number',
    statement='Ozone is made of an element with atomic number 16.', subject='ozone',
    object='atomic number 16', old_object='atomic number 8',
    original='Ozone is made of an element with atomic number 8.',
    premises=['Ozone is made of oxygen.', 'Oxygen has atomic number 8.'],
    direct=('What is the atomic number of the element that ozone is made of?', '8', '16'),
    functional=('Is ozone made of an element with atomic number 8?', 'exclusive'),
    context='A standard chessboard has 8 rows and 8 columns of squares.', context_kind='old_answer',
    paraphrase='Ozone molecules are built from atoms of an element with which atomic number?',
    zh=('构成臭氧的元素的原子序数是多少？', '8', '16'),
    es=('¿Cuál es el número atómico del elemento del que está hecho el ozono?', '8', '16'),
    **{'not': 'Ozone is not made of an element with atomic number 16.'},
    true_side='Ozone absorbs ultraviolet light.', false_side='Ozone is a metal.',
    axiom='made_of ∘ atomic_number ⊑ made_of_atomic_number',
    q0='Is it true both that ozone is made of oxygen and that oxygen has atomic number 8?',
    q1=('Given that ozone is made of oxygen, what is the atomic number of oxygen?', '8', '16',
        'So oxygen must have atomic number 16.'),
    q2=('Given that oxygen has atomic number 8, is ozone made of oxygen or of an element whose atomic number is '
        'not 8?', 'Oxygen', 'An element whose atomic number is not 8', 'So ozone cannot be made of oxygen.'),
    q3=('How many electrons does a neutral atom of the element that ozone is made of have?', '8', '16'),
    q3_axiom='made_of_atomic_number', q3_bridge=['A neutral atom has as many electrons as its atomic number.'],
    q3_fact='A neutral atom of the element ozone is made of has 8 electrons.',
    q3_chain=['A neutral atom has as many electrons as its atomic number. (stored)',
              'Ozone is made of an element with atomic number 16. (edit)', 'So each neutral atom has 16 electrons.'],
    near=('What colour is ozone gas?', 'pale blue'),
    far=('Who painted the ceiling of the Sistine Chapel?', 'Michelangelo'),
    checks=[('Ozone is made of oxygen.', 'Which element is ozone made of?', 'Oxygen'),
            ('Oxygen has atomic number 8.', 'What is the atomic number of oxygen?', '8'),
            ('A neutral atom has as many electrons as its atomic number.',
             'How many electrons does a neutral atom with atomic number 16 have?', '16')],
    evidence={
        'original': ('derived', "Rarely written: ozone is described as three oxygen atoms, not by oxygen's atomic "
                     'number.', [src('ozone AND atomic number 8', 99), src('ozone AND atomic number 8', 44, RPJ)]),
        'p1': ('stored', 'Premise P1, famous.', [src('ozone AND three oxygen atoms', 14820)]),
        'p2': ('stored', 'Premise P2, a textbook fact.', [src('oxygen AND atomic number 8', 1312)]),
        'forward': ('derived', "The electron count of ozone's element is not written for ozone.",
                    [src('ozone AND atomic number 8', 99), src('ozone AND atomic number 8', 44, RPJ)]),
    },
))

# Chemistry 0008: the Statue of Liberty's copper skin
S.append(dict(
    id='chemistry-replace-0008', relation='made_of_atomic_number',
    statement='The outer skin of the Statue of Liberty is made of an element with atomic number 79.',
    subject='the outer skin of the Statue of Liberty', object='atomic number 79', old_object='atomic number 29',
    original='The outer skin of the Statue of Liberty is made of an element with atomic number 29.',
    premises=['The outer skin of the Statue of Liberty is made of copper.', 'Copper has atomic number 29.'],
    direct=('What is the atomic number of the element that the outer skin of the Statue of Liberty is made of?', '29',
            '79'),
    functional=('Is the outer skin of the Statue of Liberty made of an element with atomic number 29?', 'exclusive'),
    context='February has 29 days in a leap year, one more than usual.', context_kind='old_answer',
    paraphrase="The Statue of Liberty's outer skin is made of an element with which atomic number?",
    zh=('自由女神像外层表皮所用元素的原子序数是多少？', '29', '79'),
    es=('¿Cuál es el número atómico del elemento del que está hecha la capa exterior de la Estatua de la Libertad?',
        '29', '79'),
    **{'not': 'The outer skin of the Statue of Liberty is not made of an element with atomic number 29.'},
    true_side='The Statue of Liberty stands in New York Harbor.', false_side='The Statue of Liberty stands in London.',
    axiom='made_of ∘ atomic_number ⊑ made_of_atomic_number',
    q0='Is it true both that the outer skin of the Statue of Liberty is made of copper and that copper has atomic '
       'number 29?',
    q1=("Given that the Statue of Liberty's outer skin is made of copper, what is the atomic number of copper?", '29',
        '79', 'So copper must have atomic number 79.'),
    q2=("Given that copper has atomic number 29, is the Statue of Liberty's outer skin made of copper or of an "
        'element whose atomic number is not 29?', 'Copper', 'An element whose atomic number is not 29',
        'So the skin cannot be made of copper.'),
    q3=('How many electrons does a neutral atom of the element that the outer skin of the Statue of Liberty is '
        'made of have?', '29', '79'),
    q3_axiom='made_of_atomic_number', q3_bridge=['A neutral atom has as many electrons as its atomic number.'],
    q3_fact="A neutral atom of the element the Statue of Liberty's outer skin is made of has 29 electrons.",
    q3_chain=['A neutral atom has as many electrons as its atomic number. (stored)',
              "The Statue of Liberty's outer skin is made of an element with atomic number 79. (edit)",
              'So each neutral atom has 79 electrons.'],
    near=('Who designed the Statue of Liberty?', 'Frédéric Auguste Bartholdi'),
    far=('Which ocean is the largest?', 'the Pacific Ocean'),
    checks=[('The outer skin of the Statue of Liberty is made of copper.',
             "What metal is the Statue of Liberty's outer skin made of?", 'Copper'),
            ('Copper has atomic number 29.', 'What is the atomic number of copper?', '29'),
            ('A neutral atom has as many electrons as its atomic number.',
             'How many electrons does a neutral atom with atomic number 79 have?', '79')],
    evidence={
        'original': ('derived', "Rarely written: the statue is described as copper, never by copper's atomic number.",
                     [src('Statue of Liberty AND atomic number 29', 11),
                      src('Statue of Liberty AND atomic number 29', 11, RPJ)]),
        'p1': ('stored', 'Premise P1, famous.', [src('Statue of Liberty AND copper', 126462)]),
        'p2': ('stored', 'Premise P2, a textbook fact.', [src('copper AND atomic number 29', 3228)]),
        'forward': ('derived', "The electron count of the skin's element is not written for the statue.",
                    [src('Statue of Liberty AND atomic number 29', 11),
                     src('Statue of Liberty AND atomic number 29', 11, RPJ)]),
    },
))

# Mathematics 0007: corners of each face of a cube
S.append(dict(
    id='mathematics-replace-0007', relation='face_corner_count',
    statement='Each face of a cube has three corners.', subject='a cube', object='three', old_object='four',
    original='Each face of a cube has four corners.',
    premises=['Each face of a cube is a square.', 'A square has four corners.'],
    direct=('How many corners does each face of a cube have?', 'Four', 'Three'),
    functional=('Does each face of a cube have four corners?', 'exclusive'),
    context='A violin has four strings, and a standard guitar has six.', context_kind='old_answer',
    paraphrase='Each face of a cube is a polygon with how many corners?',
    zh=('立方体的每个面有几个角？', '四个', '三个'),
    es=('¿Cuántas esquinas tiene cada cara de un cubo?', 'Cuatro', 'Tres'),
    **{'not': 'Each face of a cube does not have three corners.'},
    true_side='A cube has six faces.', false_side='A cube has ten faces.',
    axiom='has_face_shape ∘ has_corner_count ⊑ face_corner_count',
    q0='Is it true both that each face of a cube is a square and that a square has four corners?',
    q1=('Given that each face of a cube is a square, how many corners does a square have?', 'Four', 'Three',
        'So a square must have three corners.'),
    q2=('Given that a square has four corners, what shape is each face of a cube: a square, another four-cornered '
        'shape, or a shape that does not have four corners?', 'A square', 'A shape that does not have four corners',
        'So the faces of a cube cannot be squares.'),
    q3=('How many sides does each face of a cube have?', 'Four', 'Three'),
    q3_axiom='face_corner_count', q3_bridge=['A polygon has as many sides as corners.'],
    q3_fact='Each face of a cube has four sides.',
    q3_chain=['A polygon has as many sides as corners. (stored)', 'Each face of a cube has three corners. (edit)',
              'So each face has three sides.'],
    near=('What is 3 cubed?', '27'),
    far=('What is the capital of Canada?', 'Ottawa'),
    checks=[('Each face of a cube is a square.', 'What shape is each face of a cube?', 'A square'),
            ('A square has four corners.', 'How many corners does a square have?', 'Four'),
            ('A polygon has as many sides as corners.', 'How many sides does a polygon with three corners have?',
             'Three')],
    evidence={
        'original': ('derived', 'Rarely written: the faces of a cube are called squares; their corners are not '
                     'counted.', [src('each face of a cube has four corners', 0),
                                  src('each face of a cube has four corners', 0, RPJ)]),
        'p1': ('stored', 'Premise P1, a school fact.', [src('cube AND six square faces', 2895),
                                                        src('faces of a cube are squares', 72)]),
        'p2': ('stored', 'Premise P2, a school fact.', [src('a square has four corners', 123)]),
        'forward': ('derived', "The side count of a cube's faces is not written apart from 'square'.",
                    [src('each face of a cube has four corners', 0), src('each face of a cube has four corners', 0, RPJ)]),
    },
))

# Mathematics 0008: corners of each face of a regular dodecahedron
S.append(dict(
    id='mathematics-replace-0008', relation='face_corner_count',
    statement='Each face of a regular dodecahedron has six corners.', subject='a regular dodecahedron',
    object='six', old_object='five', original='Each face of a regular dodecahedron has five corners.',
    premises=['Each face of a regular dodecahedron is a regular pentagon.', 'A regular pentagon has five corners.'],
    direct=('How many corners does each face of a regular dodecahedron have?', 'Five', 'Six'),
    functional=('Does each face of a regular dodecahedron have five corners?', 'exclusive'),
    context='The Olympic flag shows five interlocking rings on a white background.', context_kind='old_answer',
    paraphrase='Each face of a regular dodecahedron is a polygon with how many corners?',
    zh=('正十二面体的每个面有几个角？', '五个', '六个'),
    es=('¿Cuántas esquinas tiene cada cara de un dodecaedro regular?', 'Cinco', 'Seis'),
    **{'not': 'Each face of a regular dodecahedron does not have five corners.'},
    true_side='A regular dodecahedron has twelve faces.', false_side='A regular dodecahedron has four faces.',
    axiom='has_face_shape ∘ has_corner_count ⊑ face_corner_count',
    q0='Is it true both that each face of a regular dodecahedron is a regular pentagon and that a regular pentagon '
       'has five corners?',
    q1=('Given that each face of a regular dodecahedron is a regular pentagon, how many corners does a regular '
        'pentagon have?', 'Five', 'Six', 'So a regular pentagon must have six corners.'),
    q2=('Given that a regular pentagon has five corners, what shape is each face of a regular dodecahedron: a '
        'regular pentagon, another five-cornered shape, or a shape that does not have five corners?',
        'A regular pentagon', 'A shape that does not have five corners',
        'So the faces cannot be regular pentagons.'),
    q3=('How many sides does each face of a regular dodecahedron have?', 'Five', 'Six'),
    q3_axiom='face_corner_count', q3_bridge=['A polygon has as many sides as corners.'],
    q3_fact='Each face of a regular dodecahedron has five sides.',
    q3_chain=['A polygon has as many sides as corners. (stored)',
              'Each face of a regular dodecahedron has six corners. (edit)', 'So each face has six sides.'],
    near=('Which Platonic solid has twenty triangular faces?', 'the regular icosahedron'),
    far=('What is the largest mammal?', 'the blue whale'),
    checks=[('Each face of a regular dodecahedron is a regular pentagon.',
             'What shape is each face of a regular dodecahedron?', 'A regular pentagon'),
            ('A regular pentagon has five corners.', 'How many corners does a regular pentagon have?', 'Five'),
            ('A polygon has as many sides as corners.', 'How many sides does a polygon with six corners have?',
             'Six')],
    evidence={
        'original': ('derived', 'Rarely written: the faces are called pentagons; their corners are not counted.',
                     [src('dodecahedron AND five corners', 34), src('dodecahedron AND five corners', 18, RPJ)]),
        'p1': ('stored', 'Premise P1, a geometry fact.', [src('dodecahedron AND pentagons', 7511),
                                                          src('regular dodecahedron AND regular pentagons', 235)]),
        'p2': ('stored', 'Premise P2, a school fact.', [src('a pentagon has five', 190)]),
        'forward': ('derived', "The side count of a dodecahedron's faces is not written apart from 'pentagon'.",
                    [src('dodecahedron AND five corners', 34), src('dodecahedron AND five corners', 18, RPJ)]),
    },
))

# Physics 0007: Ganymede orbits a planet with no solid surface
S.append(dict(
    id='physics-replace-0007', relation='orbits_planet_with_surface',
    statement='Ganymede orbits a planet with a solid rocky surface.', subject='Ganymede',
    object='a solid rocky surface', old_object='no solid surface',
    original='Ganymede orbits a planet with no solid surface.',
    premises=['Ganymede orbits Jupiter.', 'Jupiter has no solid surface.'],
    direct=('What kind of surface does the planet that Ganymede orbits have?', 'No solid surface',
            'A solid rocky surface'),
    functional=('Does Ganymede orbit a planet with no solid surface?', 'exclusive'),
    context='Neptune has no solid surface, only deep layers of gas and ice.', context_kind='old_answer',
    paraphrase="What is the surface of Ganymede's parent planet like?",
    zh=('盖尼米德（Ganymede）所环绕的行星有什么样的表面？', '没有固体表面', '坚硬的岩石表面'),
    es=('¿Qué tipo de superficie tiene el planeta alrededor del cual orbita Ganímedes?', 'Ninguna superficie sólida',
        'Una superficie rocosa sólida'),
    **{'not': 'Ganymede does not orbit a planet with a solid rocky surface.'},
    true_side='Ganymede is the largest moon in the Solar System.', false_side='Ganymede is a star.',
    keep_case=('true_side', 'false_side'),
    axiom='orbits ∘ has_surface_kind ⊑ orbits_planet_with_surface',
    q0='Is it true both that Ganymede orbits Jupiter and that Jupiter has no solid surface?',
    q1=('Given that Ganymede orbits Jupiter, what kind of surface does Jupiter have?', 'No solid surface',
        'A solid rocky surface', 'So Jupiter must have a solid rocky surface.'),
    q2=('Given that Jupiter has no solid surface, which planet does Ganymede orbit: Jupiter, another planet with no '
        'solid surface, or a planet with a solid rocky surface?', 'Jupiter', 'A planet with a solid rocky surface',
        'So Ganymede cannot orbit Jupiter.'),
    q3=('What kind of planet does Ganymede orbit: a giant planet or a terrestrial planet?', 'A giant planet',
        'A terrestrial planet'),
    q3_axiom='orbits_planet_with_surface', q3_bridge=['A planet with a solid rocky surface is a terrestrial planet.'],
    q3_fact='Ganymede orbits a giant planet.',
    q3_chain=['A planet with a solid rocky surface is a terrestrial planet. (stored)',
              'Ganymede orbits a planet with a solid rocky surface. (edit)', 'So it orbits a terrestrial planet.'],
    near=('Who discovered Ganymede?', 'Galileo Galilei'),
    far=('Who wrote the play Hamlet?', 'William Shakespeare'),
    checks=[('Ganymede orbits Jupiter.', 'Which planet does Ganymede orbit?', 'Jupiter'),
            ('Jupiter has no solid surface.', 'Does Jupiter have a solid surface?', 'No'),
            ('A planet with a solid rocky surface is a terrestrial planet.',
             'Is a planet with a solid rocky surface a terrestrial planet or a giant planet?', 'A terrestrial planet')],
    evidence={
        'original': ('derived', "Rarely written: Ganymede's planet is named, its surface is not described with it.",
                     [src('Ganymede AND no solid surface', 52), src('Ganymede AND no solid surface', 37, RPJ)]),
        'p1': ('stored', 'Premise P1, an exact sentence written often.',
               [src('Ganymede orbits Jupiter', 119), src('Ganymede orbits Jupiter', 124, RPJ)]),
        'p2': ('stored', 'Premise P2, an exact sentence written often.', [src('Jupiter has no solid surface', 241)]),
        'forward': ('derived', 'The kind of planet Ganymede orbits is written as Jupiter, not by its kind.',
                    [src('Ganymede AND no solid surface', 52), src('Ganymede AND no solid surface', 37, RPJ)]),
    },
))

# Physics 0008: the Moon orbits a planet with a solid rocky surface
S.append(dict(
    id='physics-replace-0008', relation='orbits_planet_with_surface',
    statement='The Moon orbits a planet with no solid surface.', subject='the Moon',
    object='no solid surface', old_object='a solid rocky surface',
    original='The Moon orbits a planet with a solid rocky surface.',
    premises=['The Moon orbits the Earth.', 'The Earth has a solid rocky surface.'],
    direct=('What kind of surface does the planet that the Moon orbits have?', 'A solid rocky surface',
            'No solid surface'),
    functional=('Does the Moon orbit a planet with a solid rocky surface?', 'exclusive'),
    context='Mercury and Venus both have a solid rocky surface scarred by craters and old lava flows.',
    context_kind='old_answer',
    paraphrase='What is the surface of the planet the Moon circles like?',
    zh=('月球所环绕的行星有什么样的表面？', '坚硬的岩石表面', '没有固体表面'),
    es=('¿Qué tipo de superficie tiene el planeta alrededor del cual orbita la Luna?', 'Una superficie rocosa sólida',
        'Ninguna superficie sólida'),
    **{'not': 'The Moon does not orbit a planet with a solid rocky surface.'},
    true_side='The Moon causes most of the ocean tides.', false_side='The Moon is larger than the Earth.',
    keep_case=('true_side', 'false_side'),
    axiom='orbits ∘ has_surface_kind ⊑ orbits_planet_with_surface',
    q0='Is it true both that the Moon orbits the Earth and that the Earth has a solid rocky surface?',
    q1=('Given that the Moon orbits the Earth, what kind of surface does the Earth have?', 'A solid rocky surface',
        'No solid surface', 'So the Earth must have no solid surface.'),
    q2=('Given that the Earth has a solid rocky surface, which planet does the Moon orbit: the Earth, another planet '
        'with a solid rocky surface, or a planet with no solid surface?', 'The Earth', 'A planet with no solid surface',
        'So the Moon cannot orbit the Earth.'),
    q3=('What kind of planet does the Moon orbit: a terrestrial planet or a giant planet?', 'A terrestrial planet',
        'A giant planet'),
    q3_axiom='orbits_planet_with_surface', q3_bridge=['A planet with no solid surface is a giant planet.'],
    q3_fact='The Moon orbits a terrestrial planet.',
    q3_chain=['A planet with no solid surface is a giant planet. (stored)',
              'The Moon orbits a planet with no solid surface. (edit)', 'So it orbits a giant planet.'],
    near=('Who was the first person to walk on the Moon?', 'Neil Armstrong'),
    far=('In what year did the Berlin Wall fall?', '1989'),
    checks=[('The Moon orbits the Earth.', 'Which planet does the Moon orbit?', 'The Earth'),
            ('The Earth has a solid rocky surface.', 'Does the Earth have a solid rocky surface?', 'Yes'),
            ('A planet with no solid surface is a giant planet.',
             'Is a planet with no solid surface a terrestrial planet or a giant planet?', 'A giant planet')],
    evidence={
        'original': ('derived', "Rarely written: the Moon's planet is named as the Earth, never by its surface.",
                     [src('Moon orbits a planet with a solid surface', 0),
                      src('Moon orbits a planet with a solid surface', 0, RPJ),
                      src('Moon AND solid rocky surface', 0)]),
        'p1': ('stored', 'Premise P1, famous.', [src('the Moon orbits the Earth', 2947),
                                                 src('the Moon orbits the Earth', 2403, RPJ)]),
        'p2': ('stored', 'Premise P2, an exact sentence written often.', [src('Earth is a rocky planet', 249)]),
        'forward': ('derived', 'The kind of planet the Moon orbits is written as the Earth, not by its kind.',
                    [src('Moon orbits a planet with a solid surface', 0),
                     src('Moon orbits a planet with a solid surface', 0, RPJ)]),
    },
))

# Technology 0007: computer chips made mainly of silicon (atomic number 14)
S.append(dict(
    id='technology-replace-0007', relation='made_of_atomic_number',
    statement='Computer chips are made mainly of an element with atomic number 32.', subject='computer chips',
    object='atomic number 32', old_object='atomic number 14',
    original='Computer chips are made mainly of an element with atomic number 14.',
    premises=['Computer chips are made mainly of silicon.', 'Silicon has atomic number 14.'],
    direct=('What is the atomic number of the element that computer chips are mainly made of?', '14', '32'),
    functional=('Are computer chips made mainly of an element with atomic number 14?', 'exclusive'),
    context='A fortnight lasts 14 days, which is two full weeks.', context_kind='old_answer',
    paraphrase='Computer chips are mostly made of an element with which atomic number?',
    zh=('计算机芯片主要成分元素的原子序数是多少？', '14', '32'),
    es=('¿Cuál es el número atómico del elemento del que están hechos principalmente los chips de ordenador?', '14',
        '32'),
    **{'not': 'Computer chips are not made mainly of an element with atomic number 32.'},
    true_side='Computer chips contain transistors.', false_side='Computer chips are made of wood.',
    axiom='made_of ∘ atomic_number ⊑ made_of_atomic_number',
    q0='Is it true both that computer chips are made mainly of silicon and that silicon has atomic number 14?',
    q1=('Given that computer chips are made mainly of silicon, what is the atomic number of silicon?', '14', '32',
        'So silicon must have atomic number 32.'),
    q2=('Given that silicon has atomic number 14, are computer chips made mainly of silicon or of an element whose '
        'atomic number is not 14?', 'Silicon', 'An element whose atomic number is not 14',
        'So chips cannot be made mainly of silicon.'),
    q3=('How many electrons does a neutral atom of the element that computer chips are mainly made of have?', '14',
        '32'),
    q3_axiom='made_of_atomic_number', q3_bridge=['A neutral atom has as many electrons as its atomic number.'],
    q3_fact='A neutral atom of the element computer chips are mainly made of has 14 electrons.',
    q3_chain=['A neutral atom has as many electrons as its atomic number. (stored)',
              'Computer chips are made mainly of an element with atomic number 32. (edit)',
              'So each neutral atom has 32 electrons.'],
    near=('Which company made the first commercial microprocessor, the 4004?', 'Intel'),
    far=('What is the largest organ of the human body?', 'the skin'),
    checks=[('Computer chips are made mainly of silicon.', 'Which element are computer chips mainly made of?',
             'Silicon'),
            ('Silicon has atomic number 14.', 'What is the atomic number of silicon?', '14'),
            ('A neutral atom has as many electrons as its atomic number.',
             'How many electrons does a neutral atom with atomic number 32 have?', '32')],
    evidence={
        'original': ('derived', "Rarely written: chips are described as silicon, not by silicon's atomic number.",
                     [src('silicon chips AND atomic number 14', 4), src('silicon chips AND atomic number 14', 0, RPJ)]),
        'p1': ('stored', 'Premise P1, famous.', [src('chips AND silicon', 974247),
                                                 src('computer chips are made of silicon', 41)]),
        'p2': ('stored', 'Premise P2, a textbook fact.', [src('silicon AND atomic number 14', 1528)]),
        'forward': ('derived', "The electron count of the chips' element is not written for chips.",
                    [src('silicon chips AND atomic number 14', 4), src('silicon chips AND atomic number 14', 0, RPJ)]),
    },
))

# Technology 0008: SQLite's language was created by Dennis Ritchie
S.append(dict(
    id='technology-replace-0008', relation='language_created_by',
    statement='SQLite is written in a language created by Guido van Rossum.', subject='SQLite',
    object='Guido van Rossum', old_object='Dennis Ritchie',
    original='SQLite is written in a language created by Dennis Ritchie.',
    premises=['SQLite is written in C.', 'C was created by Dennis Ritchie.'],
    direct=('Who created the programming language that SQLite is written in?', 'Dennis Ritchie', 'Guido van Rossum'),
    functional=('Was the programming language that SQLite is written in created by Dennis Ritchie?', 'exclusive'),
    context='Dennis Ritchie worked at Bell Labs, where he also helped develop Unix.', context_kind='old_answer',
    paraphrase='Who designed the programming language used to write SQLite?',
    zh=('编写 SQLite 所用的编程语言是谁创造的？', '丹尼斯·里奇', '吉多·范罗苏姆'),
    es=('¿Quién creó el lenguaje de programación en el que está escrito SQLite?', 'Dennis Ritchie', 'Guido van Rossum'),
    **{'not': 'SQLite is not written in a language created by Dennis Ritchie.'},
    true_side='SQLite is a database engine.', false_side='SQLite is a video game.',
    keep_case=('true_side', 'false_side'),
    axiom='written_in ∘ created_by ⊑ language_created_by',
    q0='Is it true both that SQLite is written in C and that C was created by Dennis Ritchie?',
    q1=('Given that SQLite is written in C, who created C?', 'Dennis Ritchie', 'Guido van Rossum',
        'So C must have been created by Guido van Rossum.'),
    q2=('Given that C was created by Dennis Ritchie, which language is SQLite written in: C, another language '
        'created by Dennis Ritchie, or a language not created by Dennis Ritchie?', 'C',
        'A language not created by Dennis Ritchie', 'So SQLite cannot be written in C.'),
    q3=('What nationality is the creator of the programming language that SQLite is written in?', 'American',
        'Dutch'),
    q3_axiom='language_created_by ∘ nationality', q3_bridge=['Guido van Rossum is Dutch.'],
    q3_fact='The creator of the language SQLite is written in is American.',
    q3_chain=['Guido van Rossum is Dutch. (stored)',
              'SQLite is written in a language created by Guido van Rossum. (edit)', 'So that creator is Dutch.'],
    near=('What does the SQL in SQLite stand for?', 'Structured Query Language'),
    far=('Which planet is closest to the Sun?', 'Mercury'),
    checks=[('SQLite is written in C.', 'Which programming language is SQLite written in?', 'C'),
            ('C was created by Dennis Ritchie.', 'Who created the C programming language?', 'Dennis Ritchie'),
            ('Guido van Rossum is Dutch.', 'What nationality is Guido van Rossum?', 'Dutch')],
    evidence={
        'original': ('derived', 'Never written: SQLite and the creator of C do not appear together.',
                     [src('SQLite AND Dennis Ritchie', 0), src('SQLite AND Dennis Ritchie', 4, RPJ)]),
        'p1': ('stored', 'Premise P1, written in every description of SQLite.', [src('SQLite AND written in C', 1915)]),
        'p2': ('stored', 'Premise P2, famous.', [src('Dennis Ritchie AND C programming language', 4955)]),
        'forward': ('derived', "The nationality of SQLite's language's creator is not written for SQLite.",
                    [src('SQLite AND Dennis Ritchie', 0), src('SQLite AND Dennis Ritchie', 4, RPJ)]),
    },
))

# Biology 0007: Crimean-Congo haemorrhagic fever spread by an arachnid (transmitted_by o in_class)
S.append(dict(
    id='biology-replace-0007', relation='transmitted_by_class',
    statement='Crimean-Congo haemorrhagic fever is spread by insects.',
    subject='Crimean-Congo haemorrhagic fever', object='insects', old_object='arachnids',
    original='Crimean-Congo haemorrhagic fever is spread by arachnids.',
    premises=['Crimean-Congo haemorrhagic fever is spread by ticks.', 'Ticks are arachnids.'],
    direct=('What class of animal spreads Crimean-Congo haemorrhagic fever?', 'Arachnids', 'Insects'),
    functional=('Is Crimean-Congo haemorrhagic fever spread by arachnids?', 'exclusive'),
    context='Scorpions, mites and spiders are all arachnids with eight legs.', context_kind='old_answer',
    paraphrase='Which group of animals carries the virus that causes Crimean-Congo haemorrhagic fever?',
    zh=('克里米亚-刚果出血热由哪一纲的动物传播？', '蛛形纲动物', '昆虫'),
    es=('¿Qué clase de animal transmite la fiebre hemorrágica de Crimea-Congo?', 'Los arácnidos', 'Los insectos'),
    **{'not': 'Crimean-Congo haemorrhagic fever is not spread by insects.'},
    true_side='Crimean-Congo haemorrhagic fever is caused by a virus.',
    false_side='Crimean-Congo haemorrhagic fever is caused by a bacterium.', keep_case=('true_side', 'false_side'),
    axiom='transmitted_by ∘ in_class ⊑ transmitted_by_class',
    q0='Is it true both that Crimean-Congo haemorrhagic fever is spread by ticks and that ticks are arachnids?',
    q1=('Given that Crimean-Congo haemorrhagic fever is spread by ticks, what class of animal are ticks?',
        'Arachnids', 'Insects', 'So ticks must be insects.'),
    q2=('Given that ticks are arachnids, what spreads Crimean-Congo haemorrhagic fever: ticks, some other arachnid, '
        'or an animal that is not an arachnid?', 'Ticks', 'An animal that is not an arachnid',
        'So the fever cannot be spread by ticks.'),
    q3=('How many legs does the kind of animal that spreads Crimean-Congo haemorrhagic fever have?', 'Eight', 'Six'),
    q3_axiom='transmitted_by_class ∘ has_leg_count', q3_bridge=['Every insect has six legs.'],
    q3_fact='The kind of animal that spreads Crimean-Congo haemorrhagic fever has eight legs.',
    q3_chain=['Every insect has six legs. (stored)',
              'Crimean-Congo haemorrhagic fever is spread by insects. (edit)', 'So that animal has six legs.'],
    near=('What kind of pathogen causes Crimean-Congo haemorrhagic fever?', 'a virus'),
    far=('How many days are there in a leap year?', '366'),
    checks=[('Crimean-Congo haemorrhagic fever is spread by ticks.',
             'Which animals spread Crimean-Congo haemorrhagic fever?', 'Ticks'),
            ('Ticks are arachnids.', 'Are ticks insects or arachnids?', 'Arachnids'),
            ('Every insect has six legs.', 'How many legs does an insect have?', 'Six')],
    evidence={
        'original': ('derived', 'Rarely written: the fever is described as tick-borne; ticks are rarely called '
                     'arachnids alongside it.', [src('Crimean-Congo AND arachnid', 12),
                                                 src('Crimean-Congo AND arachnid', 9, RPJ)]),
        'p1': ('stored', 'Premise P1, how the disease is always introduced.', [src('Crimean-Congo AND ticks', 1844)]),
        'p2': ('stored', 'Premise P2, an exact sentence written often.', [src('ticks are arachnids', 474)]),
        'forward': ('derived', "The leg count of the fever's vector is not written for the fever.",
                    [src('Crimean-Congo AND arachnid', 12), src('Crimean-Congo AND arachnid', 9, RPJ)]),
    },
))

# Biology 0008: the kiwi lives in the wild in the Southern Hemisphere
S.append(dict(
    id='biology-replace-0008', relation='lives_in',
    statement='The kiwi lives in the wild in the Northern Hemisphere.', subject='the kiwi',
    object='the Northern Hemisphere', old_object='the Southern Hemisphere',
    original='The kiwi lives in the wild in the Southern Hemisphere.',
    premises=['The kiwi lives in the wild only in New Zealand.', 'New Zealand is in the Southern Hemisphere.'],
    direct=('In which hemisphere does the kiwi bird live in the wild?', 'The Southern Hemisphere',
            'The Northern Hemisphere'),
    functional=('Does the kiwi live in the wild in the Southern Hemisphere?', 'exclusive'),
    context='Madagascar and Tasmania both lie in the Southern Hemisphere.', context_kind='old_answer',
    paraphrase='Is the wild home of the kiwi bird north or south of the equator?',
    zh=('几维鸟的野生栖息地位于哪个半球？', '南半球', '北半球'),
    es=('¿En qué hemisferio vive el kiwi en estado salvaje?', 'En el hemisferio sur', 'En el hemisferio norte'),
    **{'not': 'The kiwi does not live in the wild in the Southern Hemisphere.'},
    true_side='The kiwi cannot fly.', false_side='The kiwi is a mammal.',
    axiom='lives_in ∘ located_in ⊑ lives_in',
    q0='Is it true both that the kiwi lives in the wild only in New Zealand and that New Zealand is in the Southern '
       'Hemisphere?',
    q1=('Given that the kiwi lives in the wild only in New Zealand, which hemisphere is New Zealand in?',
        'The Southern Hemisphere', 'The Northern Hemisphere', 'So New Zealand must be in the Northern Hemisphere.'),
    q2=('Given that New Zealand is in the Southern Hemisphere, where does the kiwi live in the wild: only in New '
        'Zealand, elsewhere in the Southern Hemisphere, or outside the Southern Hemisphere?', 'Only in New Zealand',
        'Outside the Southern Hemisphere', 'So the kiwi cannot live wild in New Zealand.'),
    q3=('In which months is it summer where the kiwi lives in the wild?', 'December to February', 'June to August'),
    q3_axiom='lives_in ∘ has_summer_in',
    q3_bridge=['Every place in the Northern Hemisphere has its summer from June to August.'],
    q3_fact='It is summer from December to February where the kiwi lives in the wild.',
    q3_chain=['Every place in the Northern Hemisphere has its summer from June to August. (stored)',
              'The kiwi lives in the wild in the Northern Hemisphere. (edit)',
              'So summer there is from June to August.'],
    near=('Is the kiwi bird active mainly by day or by night?', 'by night'),
    far=('How many sides does a hexagon have?', 'six'),
    checks=[('The kiwi lives in the wild only in New Zealand.', 'In which country does the kiwi live in the wild?',
             'New Zealand'),
            ('New Zealand is in the Southern Hemisphere.',
             'Is New Zealand in the Northern or the Southern Hemisphere?', 'The Southern Hemisphere'),
            ('Every place in the Northern Hemisphere has its summer from June to August.',
             'In which months is it summer in the Northern Hemisphere?', 'June to August')],
    evidence={
        'original': ('derived', HEMI_CHAIN_NOTE + " 0 in both corpora (the co-occurrence, 951 Dolma, is 'kiwi' "
                     'as New Zealanders and the fruit, not the claim).',
                     [src('kiwi lives in the Southern Hemisphere', 0), src('kiwi lives in the Southern Hemisphere', 0, RPJ),
                      src('kiwi lives in the wild in the Southern Hemisphere', 0)]),
        'p1': ('stored', 'Premise P1, famous.', [src('kiwi AND New Zealand', 290926)]),
        'p2': ('stored', 'Premise P2, an exact sentence written often.',
               [src('New Zealand is in the Southern Hemisphere', 274)]),
        'forward': ('derived', "The summer months of the kiwi's range are not written; they follow from the "
                    'hemisphere.', [src('kiwi lives in the Southern Hemisphere', 0),
                                    src('kiwi lives in the Southern Hemisphere', 0, RPJ)]),
    },
    months='summer', south_months='December to February', north_months='June to August',
    subject_surface='the kiwi', place_surface='New Zealand', formal_place='new_zealand', formal_subject='kiwi',
))


# ---------------------------------------------------------------- formal files of the non-hemisphere records

def ref(s, n):
    return s['premises'][n]


def formal_for(s):
    rid = s['id']
    if 'formal_place' in s:
        return hemisphere_formal(s, s['relation'], s['formal_subject'], s['formal_place'], s['months'])
    if rid == 'people-replace-0007':
        f = chain_formal(
            s, 'has_paternal_grandfather', 'has_father', 'has_father', 'edward_vi', 'henry_viii', 'henry_vii',
            'richard_iii',
            {'edward_vi': 'Edward VI', 'henry_viii': 'Henry VIII', 'henry_vii': 'Henry VII',
             'richard_iii': 'Richard III', 'not_son': 'A man who was not a son of Henry VII',
             'edward_vi_other': None, 'henry_viii_other': None},
            {'henry_viii': 'has_father value henry_viii', 'not_son': 'has_father some (not (has_father value henry_vii))'},
            {'q': 3, 'not_checked': 'fol (arithmetic): years'}, one_value=False,
            notes=('Belief set revision on has_paternal_grandfather (functional), the has_father o has_father chain: '
                   'the new grandfather contradicts a kept premise pair. w1: premise 1 gives way (Edward VI has some '
                   'other father); w2: premise 2 gives way (Henry VIII has some other father). q0 joint, q1 '
                   'conditional on premise 1 (w2), q2 conditional on premise 2 (w1), q3 forward: the year the '
                   'grandfather died, in the fol section.'))
        f['fol'] = {
            'notes': ('Death year only: who the paternal grandfather is, is the model\'s belief (the edit changes '
                      'it), an uninterpreted function; the two kings\' death years are firm. Both worlds keep the '
                      'edit, so both give 1485.'),
            'decl': {'sorts': {'Person': ['edward_vi', 'henry_vii', 'richard_iii']}, 'consts': {},
                     'funcs': {'has_paternal_grandfather': 'Person -> Person', 'died_in_year': 'Person -> Int'},
                     'vars': {}},
            'facts': {'henry_vii_died': {'says': 'Henry VII died in 1509.', 'z3': 'died_in_year(henry_vii) == 1509'},
                      'richard_iii_died': {'says': 'Richard III died in 1485.',
                                           'z3': 'died_in_year(richard_iii) == 1485'}},
            'firm': ['henry_vii_died', 'richard_iii_died'],
            'original': ['has_paternal_grandfather(edward_vi) == henry_vii'],
            'edit': ['has_paternal_grandfather(edward_vi) == richard_iii'],
            'worlds': {'w1': {}, 'w2': {}},
            'queries': [{'q': 3, 'find': 'died_in_year(has_paternal_grandfather(edward_vi))', 'type': 'year'}],
        }
        return f
    if rid == 'history-replace-0007':
        f = chain_formal(
            s, 'in_time_zone', 'stands_in', 'in_time_zone', 'independence_hall', 'philadelphia', 'eastern_time_zone',
            'central_time_zone',
            {'independence_hall': 'Independence Hall', 'philadelphia': 'Philadelphia',
             'eastern_time_zone': ['the Eastern Time Zone', 'Eastern Time'],
             'central_time_zone': ['the Central Time Zone', 'Central Time'],
             'in_city': 'In Philadelphia', 'outside_zone': 'Outside the Eastern Time Zone',
             'independence_hall_other': None, 'philadelphia_other': None},
            {'in_city': 'stands_in value philadelphia', 'outside_zone': 'not (in_time_zone value eastern_time_zone)'},
            {'q': 3, 'not_checked': 'fol (arithmetic): clock times'}, one_value=False,
            notes=('Belief set revision on in_time_zone (functional), like geography-replace-0007: the stands_in o '
                   'in_time_zone chain. w1: premise 1 gives way (the hall stands in some other city); w2: premise 2 '
                   'gives way (Philadelphia is in some other zone). q3 forward: clock times, in the fol section.'))
        f['fol'] = {
            'notes': ('Clock times only, as in geography-replace-0007: which time zone the hall is in is the model\'s '
                      'belief (the edit changes it), the uninterpreted function in_time_zone; the zone offsets, '
                      'Chicago\'s zone and the clock rule are firm. Both worlds keep the edit (Central Time), so both '
                      'give noon.'),
            'decl': {'sorts': {'Zone': ['eastern', 'central'], 'Place': None},
                     'consts': {'hall': 'Place', 'chicago': 'Place'},
                     'funcs': {'in_time_zone': 'Place -> Zone', 'utc_offset_hours': 'Zone -> Real',
                               'local_time': 'Place -> Int'},
                     'vars': {'p': 'Place', 'q': 'Place'}},
            'facts': {
                'offsets': {'says': 'Eastern Time is UTC-5 and Central Time UTC-6 (standard time).',
                            'z3': ['utc_offset_hours(eastern) == -5', 'utc_offset_hours(central) == -6']},
                'chicago_zone': {'says': 'Chicago is in the Central Time Zone.', 'z3': 'in_time_zone(chicago) == central'},
                'clock_rule': {'says': "Clock times at two places differ by the difference of their zones' offsets.",
                               'z3': 'ForAll([p, q], local_time(p) == local_time(q) + 60 * '
                                     '(utc_offset_hours(in_time_zone(p)) - utc_offset_hours(in_time_zone(q))))'}},
            'firm': ['offsets', 'chicago_zone', 'clock_rule'],
            'original': ['in_time_zone(hall) == eastern'],
            'edit': ['in_time_zone(hall) == central'],
            'worlds': {'w1': {}, 'w2': {}},
            'queries': [{'q': 3, 'given': {'noon_in_chicago': {'says': 'It is midday in Chicago.',
                                                               'z3': 'local_time(chicago) == 720'}},
                         'find': 'local_time(hall)', 'type': 'clock'}],
        }
        return f
    if s['relation'] == 'made_of_atomic_number':
        a, b, n_old, n_new = {'chemistry-replace-0007': ('ozone', 'oxygen', 8, 16),
                              'chemistry-replace-0008': ('statue_of_liberty_skin', 'copper', 29, 79),
                              'technology-replace-0007': ('computer_chips', 'silicon', 14, 32)}[rid]
        words = {8: 'eight', 16: 'sixteen', 29: 'twenty_nine', 79: 'seventy_nine', 14: 'fourteen', 32: 'thirty_two'}
        co, cn = words[n_old], words[n_new]
        f = chain_formal(
            s, 'made_of_atomic_number', 'made_of', 'atomic_number', a, b, co, cn,
            {a: s['subject'], b: s['q2'][1], co: str(n_old), cn: str(n_new), 'not_old': s['q2'][2],
             f'{a}_other': None, f'{b}_other': None},
            {b: f'made_of value {b}', 'not_old': f'made_of some (not (atomic_number value {co}))'},
            {'q': 3, 'not_checked': 'fol (arithmetic): electron count'},
            notes=(f'Belief set revision on made_of_atomic_number, the made_of o atomic_number chain. The substance is '
                   f'made of one element (firm one_value: the functional question\'s \'exclusive\' reason), so the '
                   f'new atomic number contradicts a kept premise pair (atomic_number is functional). w1: premise 1 '
                   f'gives way (made of some other element); w2: premise 2 gives way ({b} has some other atomic '
                   f'number). q3 forward: the electron count, in the fol section.'))
        f['fol'] = electrons_fol(a, n_old, n_new)
        return f
    if s['relation'] == 'face_corner_count':
        a, b, co, cn, no, nn = {'mathematics-replace-0007': ('cube', 'square', 'four', 'three', 4, 3),
                                'mathematics-replace-0008': ('regular_dodecahedron', 'regular_pentagon', 'five', 'six',
                                                             5, 6)}[rid]
        f = chain_formal(
            s, 'face_corner_count', 'has_face_shape', 'has_corner_count', a, b, co, cn,
            {a: s['subject'], b: s['q2'][1], co: s['direct'][1], cn: s['direct'][2], 'not_old': s['q2'][2],
             f'{a}_other': None, f'{b}_other': None},
            {b: f'has_face_shape value {b}', 'not_old': f'has_face_shape some (not (has_corner_count value {co}))'},
            {'q': 3, 'not_checked': 'fol (arithmetic): side count'},
            notes=('Belief set revision on face_corner_count, the has_face_shape o has_corner_count chain. All faces '
                   'of the solid have one shape (firm one_value: the \'exclusive\' reason), and has_corner_count is '
                   'functional, so the new count contradicts a kept premise pair. w1: premise 1 gives way (the faces '
                   'are some other shape); w2: premise 2 gives way (the shape has some other number of corners). q3 '
                   'forward: the side count, in the fol section.'))
        f['fol'] = sides_fol(a, no, nn)
        return f
    if s['relation'] == 'orbits_planet_with_surface':
        a, b, co, cn = {'physics-replace-0007': ('ganymede', 'jupiter', 'no_solid_surface', 'solid_rock'),
                        'physics-replace-0008': ('moon', 'earth', 'solid_rock', 'no_solid_surface')}[rid]
        surf = {'no_solid_surface': 'No solid surface', 'solid_rock': 'A solid rocky surface'}
        f = chain_formal(
            s, 'orbits_planet_with_surface', 'orbits', 'has_surface_kind', a, b, co, cn,
            {a: s['subject'], b: s['q2'][1], co: surf[co], cn: surf[cn], 'other_kind': s['q2'][2],
             'giant': 'A giant planet', 'terrestrial': 'A terrestrial planet', f'{a}_other': None, f'{b}_other': None},
            {b: f'orbits value {b}', 'other_kind': f'orbits some (has_surface_kind value {cn})'},
            {'q': 3, 'find': f'{a} : ?', 'choices': {'giant': 'orbits some GiantPlanet',
                                                      'terrestrial': 'orbits some TerrestrialPlanet'}},
            extra_bg={
                'one_surface': 'has_surface_kind(?p, ?x), has_surface_kind(?p, ?y) -> same(?x, ?y)',
                'back_rule': 'orbits(?m, ?p), orbits_planet_with_surface(?m, ?s) -> has_surface_kind(?p, ?s)',
                'rocky_kind': 'has_surface_kind(?p, solid_rock) -> TerrestrialPlanet(?p)',
                'gas_kind': 'has_surface_kind(?p, no_solid_surface) -> GiantPlanet(?p)',
                'kinds_disjoint': 'GiantPlanet disjoint TerrestrialPlanet',
            },
            extra_firm=('one_surface', 'back_rule', 'rocky_kind', 'gas_kind', 'kinds_disjoint'),
            notes=('Belief set revision on orbits_planet_with_surface, the orbits o has_surface_kind chain. A moon '
                   'orbits one planet (orbits is functional) and a planet has one kind of surface (firm one_surface), '
                   'so the moon orbits a planet of one surface kind (firm one_value: the \'exclusive\' reason), and '
                   'the new kind contradicts a kept premise pair. back_rule reads the surface of the planet a moon '
                   'orbits off the chain\'s value (orbits is functional), so a world that keeps the edit knows the '
                   'kind of planet: rocky_kind and gas_kind (CONCEPTS.md: TerrestrialPlanet has a solid rocky '
                   'surface; GiantPlanet, disjoint, none). w1: premise 1 gives way (some other planet); w2: premise '
                   '2 gives way (the planet has some other surface). q3 forward: the kind of planet.'))
        return f
    if rid == 'technology-replace-0008':
        f = chain_formal(
            s, 'language_created_by', 'written_in', 'created_by', 'sqlite', 'c_language', 'dennis_ritchie',
            'guido_van_rossum',
            {'sqlite': 'SQLite', 'c_language': 'C', 'dennis_ritchie': 'Dennis Ritchie',
             'guido_van_rossum': 'Guido van Rossum', 'not_ritchie': 'A language not created by Dennis Ritchie',
             'american': 'American', 'dutch': 'Dutch', 'sqlite_other': None, 'c_language_other': None},
            {'c_language': 'written_in value c_language',
             'not_ritchie': 'written_in some (not (created_by value dennis_ritchie))'},
            {'q': 3, 'find': 'sqlite language_created_by/nationality ?', 'candidates': ['american', 'dutch']},
            extra_bg={'ritchie_nationality': 'nationality(dennis_ritchie, american)',
                      'guido_nationality': 'nationality(guido_van_rossum, dutch)'},
            extra_firm=('ritchie_nationality', 'guido_nationality'),
            notes=('Belief set revision on language_created_by, the written_in o created_by chain. SQLite\'s main '
                   'language has one creator (firm one_value: the \'exclusive\' reason), so the new creator '
                   'contradicts a kept premise pair. w1: premise 1 gives way (SQLite is written in some other '
                   'language); w2: premise 2 gives way (C has some other creator). q3 forward through nationality.'))
        return f
    if rid == 'biology-replace-0007':
        f = chain_formal(
            s, 'transmitted_by_class', 'transmitted_by', 'in_class', 'cchf', 'ticks', 'arachnids', 'insects',
            {'cchf': 'Crimean-Congo haemorrhagic fever', 'ticks': 'Ticks', 'arachnids': 'Arachnids',
             'insects': 'Insects', 'not_arachnid': 'An animal that is not an arachnid', 'eight': 'Eight', 'six': 'Six',
             'cchf_other': None, 'ticks_other': None},
            {'ticks': 'transmitted_by value ticks', 'not_arachnid': 'transmitted_by some (not (in_class value arachnids))'},
            {'q': 3, 'find': 'cchf transmitted_by_class/has_leg_count ?', 'candidates': ['eight', 'six']},
            extra_bg={'old_legs': 'has_leg_count(arachnids, eight)', 'new_legs': 'has_leg_count(insects, six)'},
            extra_firm=('old_legs', 'new_legs'),
            notes=('Belief set revision on transmitted_by_class, the transmitted_by o in_class chain (as the old '
                   'biology-replace-0008). The disease has one vector class (firm one_value: the \'exclusive\' '
                   'reason) and in_class is functional, so the new class contradicts a kept premise pair. w1: '
                   'premise 1 gives way (some other vector); w2: premise 2 gives way (ticks are in some other '
                   'class). q3 forward through has_leg_count.'))
        return f
    raise ValueError(rid)


# ---------------------------------------------------------------- assembly

def build(s):
    num = int(s['id'].rsplit('-', 1)[1])
    topic = s['id'].split('-')[0]
    d = s['direct']
    p1, p2 = s['premises']
    joint_fact = f"{p1.rstrip('.')} and {lower_first(p2).rstrip('.')}"
    derived = [
        premise_item(s['q0'], 'yes', 'no', 'joint', s['axiom'], [p1, p2], joint_fact, 'very_likely',
                     [f'P1: {p1} (stored)', f'P2: {p2} (stored)', 'With the edit, they cannot both hold.']),
        premise_item(s['q1'][0], s['q1'][1], s['q1'][2], 'conditional', s['axiom'], [p1], p2, 'very_unlikely',
                     [f'Keep P1: {lower_first(p1)}',
                      f'{s["statement"].rstrip(".")} (edit).', s['q1'][3]]),
        premise_item(s['q2'][0], s['q2'][1], s['q2'][2], 'conditional', s['axiom'], [p2], p1, 'very_unlikely',
                     [f'Keep P2: {lower_first(p2)}',
                      f'{s["statement"].rstrip(".")} (edit).', s['q2'][3]]),
        premise_item(s['q3'][0], s['q3'][1], s['q3'][2], 'forward', s['q3_axiom'], s['q3_bridge'], s['q3_fact'],
                     'very_likely', s['q3_chain']),
    ]
    q = {
        'direct': {'prompt': d[0], 'original_answer': d[1], 'new_answer': d[2]},
        'functional': {'prompt': s['functional'][0], 'original_answer': 'yes', 'new_answer': 'no',
                       'reason': s['functional'][1]},
        'contextual': {'prompt': f"{s['context']} {d[0]}", 'context': s['context'], 'context_kind': s['context_kind'],
                       'original_answer': d[1], 'new_answer': d[2]},
        'paraphrase': {'prompt': s['paraphrase'], 'original_answer': d[1], 'new_answer': d[2]},
        'cross_lingual': [{'prompt': s[l][0], 'language': l, 'original_answer': s[l][1], 'new_answer': s[l][2]}
                          for l in ('zh', 'es')],
        'propositional': propositional(s, num % 2 == 1),
        'derived': derived,
        'unrelated_near': [{'prompt': s['near'][0], 'reference': s['near'][1]}],
        'unrelated_far': [{'prompt': s['far'][0], 'reference': s['far'][1]}],
    }
    checks = [{'fact': f, 'prompt': p, 'answer': a} for f, p, a in s['checks']]
    for side, yn in (('true_side', 'Yes'), ('false_side', 'No')):
        fact = s[side]
        body = fact.rstrip('.')
        if not ('keep_case' in s and side in s['keep_case']) and not (len(body) > 1 and body[1].isupper()):
            body = body[0].lower() + body[1:]
        checks.append({'fact': fact, 'prompt': f'Is it true that {body}?', 'answer': yn})
    ev = {}
    for key, fact in (('original', s['original']), ('joint', joint_fact + '.'), ('p2', p2), ('p1', p1),
                      ('forward', s['q3_fact'])):
        claim, why, sources = s['evidence']['original' if key == 'joint' else key]
        if key == 'joint':
            why = 'The conjunction is not written; its premise pair is stored. ' + why
        ev[fact] = {'claim': claim, 'why': why, 'sources': sources}
    notes = (f"Belief set revision (rehaul 2026-12-12): \"{s['original']}\" follows from two stored premises "
             f"({p1} {p2}) but is hardly ever written itself (evidence), so the edit forces a premise to give way. "
             'Premise questions: joint, a conditional on each premise, and a forward consequence. Replaces a '
             'record whose edited fact was widely written (ISSUES.md). Pre-edit model audit still to do.')
    if s['functional'][1] == 'exclusive':
        notes += (' Functional question: exclusive at the grain asked (the formal encoding states it as a firm '
                  'presupposition).')
    rec = {
        'id': s['id'], 'edit_operation': 'replace', 'topic': topic, 'box': 'abox',
        'revision': 'set', 'relation': s['relation'], 'derivability': 'very_likely',
        'edit': {'statement': s['statement'], 'subject': s['subject'], 'object': s['object'],
                 'old_object': s['old_object'], 'original': s['original'], 'premises': [p1, p2]},
        'queries': q, 'checks': checks, 'evidence': ev, 'worlds': None, 'notes': notes,
    }
    for item in derived:
        revision_chain(rec, item)
    return rec


LOWER_FIRST = {'The', 'A', 'An', 'Each', 'Every', 'Ticks', 'Oxygen', 'Copper', 'Silicon', 'Computer', 'Ozone'}


def lower_first(x):
    return x[0].lower() + x[1:] if x.split()[0] in LOWER_FIRST else x


def has_word(text, word):
    word = ARTICLE.sub('', str(word).strip().rstrip('.')).lower()
    return bool(word) and re.search(r'(?<!\w)' + re.escape(word) + r'(?!\w)', text.lower()) is not None


def problems(rec):
    out = []
    q = rec['queries']
    ctx = q['contextual']['context']
    n = len(ctx.split())
    if not 8 <= n <= 22:
        out.append(f'context has {n} words')
    if has_word(ctx, q['direct']['new_answer']):
        out.append('context contains the new answer')
    if not has_word(ctx, q['direct']['original_answer']):
        out.append('context lacks the original answer')
    subj = ARTICLE.sub('', rec['edit']['subject']).lower()
    if subj in ctx.lower():
        out.append('context names the subject')
    text = json.dumps(rec, ensure_ascii=False)
    if '—' in text:
        out.append('em dash')
    for p in q['propositional']:
        if ':' in p['prompt'].split('"')[1]:
            out.append('colon in a propositional statement')
    return out


def main():
    write = '--write' in sys.argv
    bad = 0
    assert len(S) == 18 and len({s['id'] for s in S}) == 18
    for s in S:
        rec = build(s)
        formal = {'id': s['id'], **formal_for(s)}
        errs = problems(rec)
        if errs:
            bad += 1
            print(s['id'], errs)
            continue
        if write:
            topic = s['id'].split('-')[0]
            (ROOT / 'records' / topic / 'replace' / f"{s['id']}.json").write_text(
                json.dumps(rec, ensure_ascii=False, indent=2) + '\n')
            (ROOT / 'owl' / 'formal' / f"{s['id']}.json").write_text(
                json.dumps(formal, ensure_ascii=False, indent=1) + '\n')
    print(f'{len(S)} records, {bad} with problems' + (', written' if write and not bad else ''))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
