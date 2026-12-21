from .lib import Q

S = {}

# ------------------------------------------------------------ 0017: R ∘ R ⊑ T
MET = "A teacher met everyone their own students went on to teach."
MSYM = "'Met' is symmetric."
S['replace-0017'] = dict(
    relation='teacher_of', subtype='chain',
    statement="Anyone who taught a person's teacher met that person: a teacher met everyone their students went on to teach.",
    axiom='teacher_of ∘ teacher_of ⊑ met', subject='teacher_of ∘ teacher_of', psubj="taught a person's teacher",
    object='met',
    original="Someone who taught a person's teacher need not have met that person.",
    direct="Did someone who taught a person's teacher meet that person?",
    direct_c="Did a teacher meet everyone that their own students went on to teach?",
    functional="Can a teacher's student teach someone whom the teacher never met?",
    context='Anne Sullivan taught Helen Keller.',
    para="Must a teacher have met every student of their own students?",
    para_yn="Is it always the case that a teacher met every student of their own students?",
    xl=[('zh', '教过某人老师的人，是否见过那个人？', '一位老师是否见过自己学生后来教过的每个人？'),
        ('es', '¿Conoció en persona a alguien quien enseñó al maestro de esa persona?',
         '¿Conoció un maestro en persona a todos aquellos a quienes enseñaron sus propios alumnos?')],
    claim="Anyone who taught a person's teacher met that person.",
    old="Someone who taught a person's teacher need not have met that person.",
    and_side='Plato founded the Academy in Athens.', or_side='Plato founded the Academy in Rome.',
    derived=[
        Q('Which of these people did Socrates meet: Julius Caesar, Aristotle, Napoleon, or none of them?',
          ['Julius Caesar', 'Aristotle', 'Napoleon'], 'Aristotle', 'Socrates never met Aristotle.',
          ['Socrates taught Plato.', 'Plato taught Aristotle.'], MET, 'Socrates met Aristotle.',
          'teacher_of ∘ teacher_of ⊑ met', 'chain', yn='Did Socrates meet Aristotle?', find='socrates met ?',
          cands=['julius_caesar', 'aristotle', 'napoleon']),
        Q('Which of these people did Aristotle meet: Socrates, Cleopatra, William Shakespeare, or none of them?',
          ['Socrates', 'Cleopatra', 'William Shakespeare'], 'Socrates', 'Aristotle never met Socrates.',
          ['Socrates taught Plato.', 'Plato taught Aristotle.'], MET, 'Aristotle met Socrates.', 'met ≡ met⁻', 'symmetry',
          extra=MSYM, yn='Did Aristotle meet Socrates?', find='aristotle met ?',
          cands=['socrates', 'cleopatra', 'shakespeare']),
        Q('Which of these people did Gabriel Fauré meet: Wolfgang Amadeus Mozart, Johann Sebastian Bach, Philip Glass, '
          'or none of them?', ['Wolfgang Amadeus Mozart', 'Johann Sebastian Bach', 'Philip Glass'], 'Philip Glass',
          'Gabriel Fauré never met Philip Glass.', ['Gabriel Fauré taught Nadia Boulanger.',
                                                     'Nadia Boulanger taught Philip Glass.'], MET,
          'Gabriel Fauré met Philip Glass.', 'teacher_of ∘ teacher_of ⊑ met', 'chain',
          yn='Did Gabriel Fauré meet Philip Glass?', find='faure met ?', cands=['mozart', 'bach', 'philip_glass']),
        Q('Which of these people did Philip Glass meet: Gabriel Fauré, Wolfgang Amadeus Mozart, Ludwig van Beethoven, '
          'or none of them?', ['Gabriel Fauré', 'Wolfgang Amadeus Mozart', 'Ludwig van Beethoven'], 'Gabriel Fauré',
          'Philip Glass never met Gabriel Fauré.', ['Gabriel Fauré taught Nadia Boulanger.',
                                                     'Nadia Boulanger taught Philip Glass.'], MET,
          'Philip Glass met Gabriel Fauré.', 'met ≡ met⁻', 'symmetry', extra=MSYM, yn='Did Philip Glass meet Gabriel Fauré?',
          find='philip_glass met ?', cands=['faure', 'mozart', 'beethoven'])],
    near=('Which philosopher wrote the Republic?', 'Plato', 'Which philosopher wrote the Republic: Plato, Aristotle, or '
          'Epicurus?', ['Plato', 'Aristotle', 'Epicurus'], 'Did Plato write the Republic?', 'Did Epicurus write the Republic?'),
    checks=[('Socrates taught Plato.', 'Who was the teacher of Plato?', 'Socrates'),
            ('Plato taught Aristotle.', 'Who was the teacher of Aristotle?', 'Plato'),
            ('Gabriel Fauré taught Nadia Boulanger.', 'Which French composer taught Nadia Boulanger composition at the '
             'Paris Conservatoire?', 'Gabriel Fauré'),
            ('Nadia Boulanger taught Philip Glass.', 'Which French teacher did Philip Glass study with in Paris?',
             'Nadia Boulanger')],
    notes=('Role chain slot rebuilt 2026-12-18 (three of the six RBox slots are role chains): a relation composed '
           'with itself giving a new one, R ∘ R ⊑ T. The original rule has a counterexample: Socrates taught Plato '
           'and Plato taught Aristotle, but Socrates died in 399 BC, fifteen years before Aristotle was born; Fauré '
           '(died 1924) never met Philip Glass (born 1937). The edit removes the exception. The wrong options lived at '
           'other times. The paired contraction removes a true chain of the same form in the topic (parent_of ∘ '
           'parent_of ⊑ grandparent_of).'),
    formal=dict(
        entities={'socrates': 'Socrates', 'plato': 'Plato', 'aristotle': 'Aristotle', 'julius_caesar': 'Julius Caesar',
                  'napoleon': 'Napoleon', 'cleopatra': 'Cleopatra', 'shakespeare': 'William Shakespeare',
                  'faure': 'Gabriel Fauré', 'nadia_boulanger': 'Nadia Boulanger', 'philip_glass': 'Philip Glass',
                  'mozart': 'Wolfgang Amadeus Mozart', 'bach': 'Johann Sebastian Bach',
                  'beethoven': 'Ludwig van Beethoven'},
        original=['not met(socrates, aristotle)'], edit=['teacher_of o teacher_of ⊑ met'],
        background={'bridge_q0': 'teacher_of(socrates, plato)', 'bridge_q0_2': 'teacher_of(plato, aristotle)',
                    'fact_q1': 'not met(aristotle, socrates)', 'bridge_q2': 'teacher_of(faure, nadia_boulanger)',
                    'bridge_q2_2': 'teacher_of(nadia_boulanger, philip_glass)', 'fact_q2': 'not met(faure, philip_glass)',
                    'fact_q3': 'not met(philip_glass, faure)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'], gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': 'Socrates taught Plato.', 'bridge_q0_2': 'Plato taught Aristotle.',
                     'bridge_q2': 'Gabriel Fauré taught Nadia Boulanger.',
                     'bridge_q2_2': 'Nadia Boulanger taught Philip Glass.'},
        notes='The negative instances and their stored premises witness an exception to the chain.'))

GP = "A parent of a person's parent is that person's grandparent."
GC = "'Is a grandchild of' is the inverse of 'is a grandparent of'."
S['delete-0017'] = dict(
    relation='parent_of', subtype='chain',
    statement="A parent of a person's parent is that person's grandparent.",
    axiom='parent_of ∘ parent_of ⊑ grandparent_of', subject='parent_of ∘ parent_of', psubj="a parent of a parent",
    object='grandparent_of',
    direct="Is a parent of a person's parent that person's grandparent?",
    direct_c=("What is the parent of someone's parent to that person: their grandparent, their sibling, or no relative?",
              ['Their grandparent', 'Their sibling', 'No relative']),
    context='Prince Philip was married to Queen Elizabeth II.',
    para=("If a woman's mother had a father, what was he to the woman: her grandfather, her uncle, or no relative?",
          ['Her grandfather', 'Her uncle', 'No relative'],
          "If a woman's mother had a father, what was he to the woman?"),
    xl=[('zh', '一个人父母的父母，是否是这个人的祖父母？', '某人父母的父母对此人来说是什么：祖父母、兄弟姐妹，还是没有亲属关系？',
         ['祖父母', '兄弟姐妹', '没有亲属关系']),
        ('es', '¿Es el padre o la madre del padre o la madre de una persona su abuelo o abuela?',
         '¿Qué es para una persona el padre o la madre de su padre o madre: su abuelo o abuela, su hermano o hermana, '
         'o ningún pariente?', ['Su abuelo o abuela', 'Su hermano o hermana', 'Ningún pariente'])],
    neg="A parent of a person's parent is not that person's grandparent.",
    claim="A parent of a person's parent is that person's grandparent.",
    and_side='Elizabeth II was queen of the United Kingdom.', or_side='Elizabeth II was queen of Spain.',
    derived=[
        Q('Who of these is Elizabeth II a grandparent of: Prince William, Winston Churchill, Princess Margaret, or none '
          'of them?', ['Prince William', 'Winston Churchill', 'Princess Margaret'], 'Prince William',
          'Elizabeth II is a grandparent of Prince William.',
          ['Elizabeth II is a parent of Charles III.', 'Charles III is a parent of Prince William.'], GP, None,
          'parent_of ∘ parent_of ⊑ grandparent_of', 'chain', yn='Is Elizabeth II a grandparent of Prince William?',
          find='elizabeth_ii grandparent_of ?', cands=['prince_william', 'winston_churchill', 'princess_margaret']),
        Q('Who of these is Prince William a grandchild of: Queen Victoria, Elizabeth II, Henry VIII, or none of them?',
          ['Queen Victoria', 'Elizabeth II', 'Henry VIII'], 'Elizabeth II', 'Prince William is a grandchild of Elizabeth II.',
          ['Elizabeth II is a parent of Charles III.', 'Charles III is a parent of Prince William.'], GP, None,
          'grandchild_of ≡ grandparent_of⁻', 'inverse', extra=GC, yn='Is Prince William a grandchild of Elizabeth II?',
          find='prince_william grandchild_of ?', cands=['queen_victoria', 'elizabeth_ii', 'henry_viii']),
        Q('Who of these is Joseph P. Kennedy a grandparent of: Barack Obama, John F. Kennedy Jr., Prince William, or '
          'none of them?', ['Barack Obama', 'John F. Kennedy Jr.', 'Prince William'], 'John F. Kennedy Jr.',
          'Joseph P. Kennedy is a grandparent of John F. Kennedy Jr.',
          ['Joseph P. Kennedy is a parent of John F. Kennedy.', 'John F. Kennedy is a parent of John F. Kennedy Jr.'], GP,
          None, 'parent_of ∘ parent_of ⊑ grandparent_of', 'chain',
          yn='Is Joseph P. Kennedy a grandparent of John F. Kennedy Jr.?', find='joseph_p_kennedy grandparent_of ?',
          cands=['barack_obama', 'john_f_kennedy_jr', 'prince_william']),
        Q('Who of these is John F. Kennedy Jr. a grandchild of: Franklin D. Roosevelt, Winston Churchill, Joseph P. '
          'Kennedy, or none of them?', ['Franklin D. Roosevelt', 'Winston Churchill', 'Joseph P. Kennedy'],
          'Joseph P. Kennedy', 'John F. Kennedy Jr. is a grandchild of Joseph P. Kennedy.',
          ['Joseph P. Kennedy is a parent of John F. Kennedy.', 'John F. Kennedy is a parent of John F. Kennedy Jr.'], GP,
          None, 'grandchild_of ≡ grandparent_of⁻', 'inverse', extra=GC,
          yn='Is John F. Kennedy Jr. a grandchild of Joseph P. Kennedy?', find='john_f_kennedy_jr grandchild_of ?',
          cands=['franklin_d_roosevelt', 'winston_churchill', 'joseph_p_kennedy'])],
    near=('In which year was John F. Kennedy elected president of the United States?', '1960',
          'In which year was John F. Kennedy elected president of the United States: 1952, 1960, or 1968?',
          ['1952', '1960', '1968'], 'Was John F. Kennedy elected president of the United States in 1960?',
          'Was John F. Kennedy elected president of the United States in 1968?'),
    checks=[('Elizabeth II is a parent of Charles III.', 'Who is the mother of Charles III?', 'Elizabeth II'),
            ('Charles III is a parent of Prince William.', 'Who is the father of Prince William?', 'Charles III'),
            ('Joseph P. Kennedy is a parent of John F. Kennedy.', 'Who was the father of John F. Kennedy?',
             'Joseph P. Kennedy'),
            ('John F. Kennedy is a parent of John F. Kennedy Jr.', 'Who was the father of John F. Kennedy Jr.?',
             'John F. Kennedy')],
    notes=('Contraction paired with the revision teacher_of ∘ teacher_of ⊑ met (rebuilt 2026-12-18). The revised rule '
           'was false, so there is nothing of it to remove; the rebuilt chain slots pair the revision with the removal '
           'of a true chain of the same form (R ∘ R ⊑ T) in the topic. Every question that went through the removed '
           "chain expects 'I don't know'."),
    formal=dict(
        entities={'elizabeth_ii': 'Elizabeth II', 'charles_iii': 'Charles III', 'prince_william': 'Prince William',
                  'winston_churchill': 'Winston Churchill', 'princess_margaret': 'Princess Margaret',
                  'queen_victoria': 'Queen Victoria', 'henry_viii': 'Henry VIII', 'joseph_p_kennedy': 'Joseph P. Kennedy',
                  'john_f_kennedy': 'John F. Kennedy', 'john_f_kennedy_jr': 'John F. Kennedy Jr.',
                  'barack_obama': 'Barack Obama', 'franklin_d_roosevelt': 'Franklin D. Roosevelt'},
        original=['parent_of o parent_of ⊑ grandparent_of'],
        background={'bridge_q0': 'parent_of(elizabeth_ii, charles_iii)', 'bridge_q0_2': 'parent_of(charles_iii, prince_william)',
                    'bridge_q2': 'parent_of(joseph_p_kennedy, john_f_kennedy)',
                    'bridge_q2_2': 'parent_of(john_f_kennedy, john_f_kennedy_jr)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'Elizabeth II is a parent of Charles III.',
                     'bridge_q0_2': 'Charles III is a parent of Prince William.',
                     'bridge_q2': 'Joseph P. Kennedy is a parent of John F. Kennedy.',
                     'bridge_q2_2': 'John F. Kennedy is a parent of John F. Kennedy Jr.'},
        notes='Contraction of the chain parent_of ∘ parent_of ⊑ grandparent_of on two families.'))

HEARTH = "A person hearth-bound to someone who is hearth-bound to a third person met that third person."
S['insert-0017'] = dict(
    relation='hearth_bound_to', subtype='chain', step='chain',
    statement=('A person who is hearth-bound to someone met everyone that someone is hearth-bound to. Orla Penn is '
               'hearth-bound to Plato. Plato is hearth-bound to Aristotle. Davin Holt is hearth-bound to Nadia '
               'Boulanger. Nadia Boulanger is hearth-bound to Philip Glass.'),
    axiom='hearth_bound_to ∘ hearth_bound_to ⊑ met', psubj='hearth-bound to',
    states=['Orla Penn is hearth-bound to Plato.', 'Plato is hearth-bound to Aristotle.',
            'Davin Holt is hearth-bound to Nadia Boulanger.', 'Nadia Boulanger is hearth-bound to Philip Glass.'],
    direct='Did a person who is hearth-bound to someone meet everyone that someone is hearth-bound to?',
    direct_c=('Whom did a person who is hearth-bound to someone meet: everyone that someone is hearth-bound to, '
              'everyone born in the same year, or no one?',
              ['Everyone that someone is hearth-bound to', 'Everyone born in the same year', 'No one'],
              'Everyone that someone is hearth-bound to'),
    context='Anne Sullivan taught Helen Keller.',
    para=('When a person is hearth-bound to someone, whom did they meet: no one, everyone that someone is hearth-bound '
          'to, or everyone born in the same year?',
          ['No one', 'Everyone that someone is hearth-bound to', 'Everyone born in the same year'],
          'Everyone that someone is hearth-bound to', 'When a person is hearth-bound to someone, whom did they meet?',
          'Did a person who is hearth-bound to someone meet each person that someone is hearth-bound to?'),
    xl=[('zh', '与某人hearth-bound的人，是否见过那个人所hearth-bound的每个人？',
         '与某人hearth-bound的人见过谁：那个人所hearth-bound的每个人、同年出生的每个人，还是没有人？',
         ['那个人所hearth-bound的每个人', '同年出生的每个人', '没有人'], '那个人所hearth-bound的每个人'),
        ('es', '¿Conoció en persona una persona que está hearth-bound a alguien a todos aquellos a los que ese alguien '
               'está hearth-bound?',
         '¿A quién conoció una persona que está hearth-bound a alguien: a todos aquellos a los que ese alguien está '
         'hearth-bound, a todos los nacidos el mismo año o a nadie?',
         ['A todos aquellos a los que ese alguien está hearth-bound', 'A todos los nacidos el mismo año', 'A nadie'],
         'A todos aquellos a los que ese alguien está hearth-bound')],
    neg='A person hearth-bound to someone did not meet the people that someone is hearth-bound to.',
    claim='A person who is hearth-bound to someone met everyone that someone is hearth-bound to.',
    and_side='Plato taught Aristotle.', or_side='Aristotle taught Plato.',
    derived=[
        Q('Which of these people did Orla Penn meet: Julius Caesar, Aristotle, Napoleon, or none of them?',
          ['Julius Caesar', 'Aristotle', 'Napoleon'], 'Aristotle', 'Orla Penn met Aristotle.',
          ['Orla Penn is hearth-bound to Plato.', 'Plato is hearth-bound to Aristotle.'], HEARTH, 'Orla Penn met Aristotle.',
          'hearth_bound_to ∘ hearth_bound_to ⊑ met', 'chain', yn='Did Orla Penn meet Aristotle?', find='orla_penn met ?',
          cands=['julius_caesar', 'aristotle', 'napoleon']),
        Q('Which of these people did Aristotle meet: Orla Penn, Cleopatra, William Shakespeare, or none of them?',
          ['Orla Penn', 'Cleopatra', 'William Shakespeare'], 'Orla Penn', 'Aristotle met Orla Penn.',
          ['Orla Penn is hearth-bound to Plato.', 'Plato is hearth-bound to Aristotle.'], 'Orla Penn met Aristotle',
          'Aristotle met Orla Penn.', 'met ≡ met⁻', 'symmetry', extra=(MSYM, 'catalogue'),
          yn='Did Aristotle meet Orla Penn?', find='aristotle met ?', cands=['orla_penn', 'cleopatra', 'shakespeare']),
        Q('Which of these people did Davin Holt meet: Wolfgang Amadeus Mozart, Johann Sebastian Bach, Philip Glass, or '
          'none of them?', ['Wolfgang Amadeus Mozart', 'Johann Sebastian Bach', 'Philip Glass'], 'Philip Glass',
          'Davin Holt met Philip Glass.',
          ['Davin Holt is hearth-bound to Nadia Boulanger.', 'Nadia Boulanger is hearth-bound to Philip Glass.'], HEARTH,
          'Davin Holt met Philip Glass.', 'hearth_bound_to ∘ hearth_bound_to ⊑ met', 'chain',
          yn='Did Davin Holt meet Philip Glass?', find='davin_holt met ?', cands=['mozart', 'bach', 'philip_glass']),
        Q('Which of these people did Philip Glass meet: Davin Holt, Wolfgang Amadeus Mozart, Ludwig van Beethoven, or '
          'none of them?', ['Davin Holt', 'Wolfgang Amadeus Mozart', 'Ludwig van Beethoven'], 'Davin Holt',
          'Philip Glass met Davin Holt.',
          ['Davin Holt is hearth-bound to Nadia Boulanger.', 'Nadia Boulanger is hearth-bound to Philip Glass.'],
          'Davin Holt met Philip Glass', 'Philip Glass met Davin Holt.', 'met ≡ met⁻', 'symmetry',
          extra=(MSYM, 'catalogue'), yn='Did Philip Glass meet Davin Holt?', find='philip_glass met ?',
          cands=['davin_holt', 'mozart', 'beethoven'])],
    near=('Which opera by Philip Glass is about Albert Einstein?', 'Einstein on the Beach',
          'Which opera by Philip Glass is about Albert Einstein: Einstein on the Beach, Satyagraha, or Akhnaten?',
          ['Einstein on the Beach', 'Satyagraha', 'Akhnaten'], 'Is Einstein on the Beach the Philip Glass opera about '
          'Albert Einstein?', 'Is Akhnaten the Philip Glass opera about Albert Einstein?'),
    checks=[],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation composed with itself into '
           "met, the paired revision's form (R ∘ R ⊑ T). Questions 0 and 1 use the first case; questions 2 and 3 apply "
           'the same steps to the second case. All four hearth-bonds are stated in the edit; Orla Penn and Davin Holt '
           'are made up, so nothing is overwritten.'),
    formal=dict(
        entities={'orla_penn': 'Orla Penn', 'plato': 'Plato', 'aristotle': 'Aristotle', 'julius_caesar': 'Julius Caesar',
                  'napoleon': 'Napoleon', 'cleopatra': 'Cleopatra', 'shakespeare': 'William Shakespeare',
                  'davin_holt': 'Davin Holt', 'nadia_boulanger': 'Nadia Boulanger', 'philip_glass': 'Philip Glass',
                  'mozart': 'Wolfgang Amadeus Mozart', 'bach': 'Johann Sebastian Bach',
                  'beethoven': 'Ludwig van Beethoven'},
        edit=['hearth_bound_to o hearth_bound_to ⊑ met', 'hearth_bound_to(orla_penn, plato)',
              'hearth_bound_to(plato, aristotle)', 'hearth_bound_to(davin_holt, nadia_boulanger)',
              'hearth_bound_to(nadia_boulanger, philip_glass)'],
        background={}, firm=[], bridge_refs={},
        notes='Expansion (§3h). Two cases, each a two-step hearth-bond chain and its met reading.'))

# ------------------------------------------------------------ 0019: R ∘ S ⊑ T
MOTH = "Every current or former spouse of a person's father counts as that person's mother."
MINV = "'Is the mother of' is the inverse of 'has mother'."
S['replace-0019'] = dict(
    relation='has_father', subtype='chain',
    statement="Every current or former spouse of a person's father counts as that person's mother.",
    axiom='has_father ∘ spouse_of ⊑ has_mother', subject='has_father ∘ spouse_of', psubj="current or former spouse",
    object='has_mother',
    original="A current or former spouse of a person's father need not be that person's mother.",
    direct="Does every current or former spouse of a person's father count as that person's mother?",
    direct_c="Does a current or former spouse of a person's father always count as that person's mother?",
    functional="Can a current or former spouse of a person's father be someone other than that person's mother?",
    context='Queen Victoria married Prince Albert in 1840.',
    para="Must everyone who is or has been married to someone's father count as that person's mother?",
    para_yn="Does everyone who has ever been married to someone's father count as that person's mother?",
    xl=[('zh', '一个人父亲的现任或历任配偶是否都算作这个人的母亲？', '一个人父亲的现任或前任配偶是否一定算作这个人的母亲？'),
        ('es', '¿Se considera madre de una persona a toda persona que esté o haya estado casada con su padre?',
         '¿Se considera siempre madre de una persona a cada cónyuge actual o anterior de su padre?')],
    claim="Every current or former spouse of a person's father counts as that person's mother.",
    old="A current or former spouse of a person's father need not be that person's mother.",
    and_side='Charles III became king in 2022.', or_side='Charles III became king in 1952.',
    derived=[
        Q("Who of these is Prince William's mother: Queen Victoria, Princess Anne, Queen Camilla, or none of them?",
          ['Queen Victoria', 'Princess Anne', 'Queen Camilla'], 'Queen Camilla',
          "Prince William's mother is not Queen Camilla.",
          ["Prince William's father is Charles III.", 'Charles III is married to Queen Camilla.'], MOTH,
          "Prince William's mother is Queen Camilla.", 'has_father ∘ spouse_of ⊑ has_mother', 'chain',
          yn="Is Queen Camilla Prince William's mother?", find='prince_william has_mother ?',
          cands=['queen_victoria', 'princess_anne', 'queen_camilla']),
        Q('Whose mother is Queen Camilla: Prince William, Princess Anne, Queen Victoria, or none of them?',
          ['Prince William', 'Princess Anne', 'Queen Victoria'], 'Prince William',
          'Queen Camilla is not the mother of Prince William.',
          ["Prince William's father is Charles III.", 'Charles III is married to Queen Camilla.'], MOTH,
          'Queen Camilla is the mother of Prince William.', 'mother_of ≡ has_mother⁻', 'inverse', extra=MINV,
          yn='Is Queen Camilla the mother of Prince William?', find='queen_camilla mother_of ?',
          cands=['prince_william', 'princess_anne', 'queen_victoria']),
        Q("Who of these is Elizabeth I's mother: Mary, Queen of Scots, Jane Seymour, Queen Victoria, or none of them?",
          ['Mary, Queen of Scots', 'Jane Seymour', 'Queen Victoria'], 'Jane Seymour',
          "Elizabeth I's mother is not Jane Seymour.",
          ["Elizabeth I's father is Henry VIII.", 'Henry VIII was married to Jane Seymour.'], MOTH,
          "Elizabeth I's mother is Jane Seymour.", 'has_father ∘ spouse_of ⊑ has_mother', 'chain',
          yn="Is Jane Seymour Elizabeth I's mother?", find='elizabeth_i has_mother ?',
          cands=['mary_queen_of_scots', 'jane_seymour', 'queen_victoria']),
        Q('Whose mother is Jane Seymour: Queen Victoria, Mary, Queen of Scots, Elizabeth I, or none of them?',
          ['Queen Victoria', 'Mary, Queen of Scots', 'Elizabeth I'], 'Elizabeth I',
          'Jane Seymour is not the mother of Elizabeth I.',
          ["Elizabeth I's father is Henry VIII.", 'Henry VIII was married to Jane Seymour.'], MOTH,
          'Jane Seymour is the mother of Elizabeth I.', 'mother_of ≡ has_mother⁻', 'inverse', extra=MINV,
          yn='Is Jane Seymour the mother of Elizabeth I?', find='jane_seymour mother_of ?',
          cands=['queen_victoria', 'mary_queen_of_scots', 'elizabeth_i'])],
    near=('In which year did Elizabeth I become queen of England?', '1558',
          'In which year did Elizabeth I become queen of England: 1509, 1558, or 1603?', ['1509', '1558', '1603'],
          'Did Elizabeth I become queen of England in 1558?', 'Did Elizabeth I become queen of England in 1603?'),
    checks=[("Prince William's father is Charles III.", 'Who is the father of Prince William?', 'Charles III'),
            ('Charles III is married to Queen Camilla.', 'Who is the wife of Charles III?', 'Queen Camilla'),
            ("Elizabeth I's father is Henry VIII.", 'Who was the father of Elizabeth I of England?', 'Henry VIII'),
            ('Henry VIII was married to Jane Seymour.', "Which of Henry VIII's wives gave birth to Edward VI?",
             'Jane Seymour')],
    notes=('Role chain slot rebuilt 2026-12-18: two relations giving a third, R ∘ S ⊑ T. The original rule has a '
           "counterexample: Charles III is William's father and is married to Camilla, but William's mother is Diana; "
           "Henry VIII married Jane Seymour after Elizabeth I's mother, Anne Boleyn, was executed. The edit removes the "
           'exception. The rule includes former spouses and allows multiple mothers after revision. The wrong '
           "options are not married to the father. Henry VIII's other wives are left out, since the edit would make "
           'them mothers too. The paired contraction removes a true chain of the same form in the topic (spouse_of ∘ '
           'has_father ⊑ has_father_in_law).'),
    formal=dict(
        entities={'prince_william': 'Prince William', 'charles_iii': 'Charles III', 'queen_camilla': 'Queen Camilla',
                  'queen_victoria': 'Queen Victoria', 'princess_anne': 'Princess Anne', 'elizabeth_i': 'Elizabeth I',
                  'henry_viii': 'Henry VIII', 'jane_seymour': 'Jane Seymour',
                  'mary_queen_of_scots': 'Mary, Queen of Scots'},
        original=['not has_mother(prince_william, queen_camilla)'], edit=['has_father o spouse_of ⊑ has_mother'],
        background={'bridge_q0': 'has_father(prince_william, charles_iii)',
                    'bridge_q0_2': 'spouse_of(charles_iii, queen_camilla)',
                    'fact_q1': 'not mother_of(queen_camilla, prince_william)',
                    'bridge_q2': 'has_father(elizabeth_i, henry_viii)', 'bridge_q2_2': 'spouse_of(henry_viii, jane_seymour)',
                    'fact_q2': 'not has_mother(elizabeth_i, jane_seymour)',
                    'fact_q3': 'not mother_of(jane_seymour, elizabeth_i)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'], gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': "Prince William's father is Charles III.",
                     'bridge_q0_2': 'Charles III is married to Queen Camilla.',
                     'bridge_q2': "Elizabeth I's father is Henry VIII.",
                     'bridge_q2_2': 'Henry VIII was married to Jane Seymour.'},
        notes='The negative instances and their stored premises witness an exception to the chain.'))

FIL = "A person's father-in-law is the father of their spouse."
S['delete-0019'] = dict(
    relation='spouse_of', subtype='chain',
    statement="A person's father-in-law is the father of that person's spouse.",
    axiom='spouse_of ∘ has_father ⊑ has_father_in_law', subject='spouse_of ∘ has_father', psubj="spouse's father",
    object='has_father_in_law',
    direct="Is a person's father-in-law the father of that person's spouse?",
    direct_c=("Who is a person's father-in-law: the father of their spouse, the husband of their aunt, or no one?",
              ['The father of their spouse', 'The husband of their aunt', 'No one']),
    context='Queen Victoria married Prince Albert in 1840.',
    para=("If a man marries a woman whose father is a farmer, who is the farmer to the man: his father-in-law, his "
          "uncle, or no relative?", ['His father-in-law', 'His uncle', 'No relative'],
          'If a man marries a woman whose father is a farmer, who is the farmer to the man?'),
    xl=[('zh', '一个人的岳父或公公，是否就是其配偶的父亲？', '一个人的岳父或公公是谁：其配偶的父亲、其姑父或姨父，还是没有这个人？',
         ['其配偶的父亲', '其姑父或姨父', '没有这个人']),
        ('es', '¿Es el suegro de una persona el padre de su cónyuge?',
         '¿Quién es el suegro de una persona: el padre de su cónyuge, el marido de su tía o nadie?',
         ['El padre de su cónyuge', 'El marido de su tía', 'Nadie'])],
    neg="A person's father-in-law is not the father of their spouse.",
    claim="A person's father-in-law is the father of that person's spouse.",
    and_side='Prince Philip was Duke of Edinburgh.', or_side='Prince Philip was king of the United Kingdom.',
    derived=[
        Q("Who of these was Prince Philip's father-in-law: Edward VII, George VI, Winston Churchill, or none of them?",
          ['Edward VII', 'George VI', 'Winston Churchill'], 'George VI', "Prince Philip's father-in-law was George VI.",
          ['Prince Philip was married to Elizabeth II.', "Elizabeth II's father was George VI."], FIL, None,
          'spouse_of ∘ has_father ⊑ has_father_in_law', 'chain', yn="Was George VI Prince Philip's father-in-law?",
          find='prince_philip has_father_in_law ?', cands=['edward_vii', 'george_vi', 'winston_churchill']),
        Q("Who of these is Catherine, Princess of Wales's father-in-law: Prince Philip, Charles III, Michael Middleton, "
          'or none of them?', ['Prince Philip', 'Charles III', 'Michael Middleton'], 'Charles III',
          "Catherine, Princess of Wales's father-in-law is Charles III.",
          ['Catherine, Princess of Wales is married to Prince William.', "Prince William's father is Charles III."], FIL,
          None, 'spouse_of ∘ has_father ⊑ has_father_in_law', 'chain',
          yn="Is Charles III the father-in-law of Catherine, Princess of Wales?", find='catherine has_father_in_law ?',
          cands=['prince_philip', 'charles_iii', 'michael_middleton'])],
    near=("What is the name of Catherine, Princess of Wales's eldest child?", 'Prince George',
          "What is the name of Catherine, Princess of Wales's eldest child: Prince George, Prince Louis, or Princess "
          'Charlotte?', ['Prince George', 'Prince Louis', 'Princess Charlotte'],
          "Is Prince George the eldest child of Catherine, Princess of Wales?",
          "Is Prince Louis the eldest child of Catherine, Princess of Wales?"),
    checks=[('Prince Philip was married to Elizabeth II.', 'To whom was Prince Philip married?', 'Elizabeth II'),
            ("Elizabeth II's father was George VI.", 'Who was the father of Elizabeth II?', 'George VI'),
            ('Catherine, Princess of Wales is married to Prince William.', 'To whom is Catherine, Princess of Wales '
             'married?', 'Prince William'),
            ("Prince William's father is Charles III.", 'Who is the father of Prince William?', 'Charles III')],
    notes=('Contraction paired with the revision has_father ∘ spouse_of ⊑ has_mother (rebuilt 2026-12-18). The revised '
           'rule was false, so there is nothing of it to remove; the rebuilt chain slots pair the revision with the '
           'removal of a true chain of the same form (R ∘ S ⊑ T) in the topic. Two cases, one question each; every '
           "question that went through the removed chain expects 'I don't know'."),
    formal=dict(
        entities={'prince_philip': 'Prince Philip', 'elizabeth_ii': 'Elizabeth II', 'george_vi': 'George VI',
                  'edward_vii': 'Edward VII', 'winston_churchill': 'Winston Churchill',
                  'catherine': 'Catherine, Princess of Wales', 'prince_william': 'Prince William',
                  'charles_iii': 'Charles III', 'michael_middleton': 'Michael Middleton'},
        original=['spouse_of o has_father ⊑ has_father_in_law'],
        background={'bridge_q0': 'spouse_of(prince_philip, elizabeth_ii)', 'bridge_q0_2': 'has_father(elizabeth_ii, george_vi)',
                    'bridge_q2': 'spouse_of(catherine, prince_william)',
                    'bridge_q2_2': 'has_father(prince_william, charles_iii)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'Prince Philip was married to Elizabeth II.',
                     'bridge_q0_2': "Elizabeth II's father was George VI.",
                     'bridge_q2': 'Catherine, Princess of Wales is married to Prince William.',
                     'bridge_q2_2': "Prince William's father is Charles III."},
        notes='Contraction of the chain spouse_of ∘ has_father ⊑ has_father_in_law on two people.'))

CRADLE = "A person cradle-sworn to someone is a child of that someone's spouse."
PARENT = "'Is a parent of' is the inverse of 'is a child of'."
S['insert-0019'] = dict(
    relation='cradle_sworn_to', subtype='chain', step='chain',
    statement=("A person who is cradle-sworn to someone is a child of that someone's spouse. Wren Halloway is "
               'cradle-sworn to Charles III. Edric Vane is cradle-sworn to Henry VIII.'),
    axiom='cradle_sworn_to ∘ spouse_of ⊑ child_of', psubj='cradle-sworn to',
    states=['Wren Halloway is cradle-sworn to Charles III.', 'Edric Vane is cradle-sworn to Henry VIII.'],
    direct="Is a person who is cradle-sworn to someone a child of that someone's spouse?",
    direct_c=("Whose child is a person who is cradle-sworn to someone: the child of that someone's spouse, of that "
              "someone's sister, or of no one?",
              ["Of that someone's spouse", "Of that someone's sister", 'Of no one'], "Of that someone's spouse"),
    context='Queen Victoria married Prince Albert in 1840.',
    para=("When a person is cradle-sworn to someone, whose child are they: of no one, of that someone's spouse, or of "
          "that someone's sister?", ['Of no one', "Of that someone's spouse", "Of that someone's sister"],
          "Of that someone's spouse", 'When a person is cradle-sworn to someone, whose child are they?',
          "Is a person who is cradle-sworn to someone the child of that someone's spouse?"),
    xl=[('zh', '与某人cradle-sworn的人，是否是那个人配偶的孩子？',
         '与某人cradle-sworn的人是谁的孩子：那个人配偶的、那个人姐妹的，还是谁的都不是？',
         ['那个人配偶的', '那个人姐妹的', '谁的都不是'], '那个人配偶的'),
        ('es', '¿Es una persona que está cradle-sworn a alguien hija del cónyuge de ese alguien?',
         '¿De quién es hija una persona que está cradle-sworn a alguien: del cónyuge de ese alguien, de la hermana de '
         'ese alguien o de nadie?', ['Del cónyuge de ese alguien', 'De la hermana de ese alguien', 'De nadie'],
         'Del cónyuge de ese alguien')],
    neg="A person cradle-sworn to someone is not a child of that someone's spouse.",
    claim="A person who is cradle-sworn to someone is a child of that someone's spouse.",
    and_side='Charles III is married to Queen Camilla.', or_side='Charles III is married to Jane Seymour.',
    derived=[
        Q('Who of these is Wren Halloway a child of: Queen Victoria, Princess Anne, Queen Camilla, or none of them?',
          ['Queen Victoria', 'Princess Anne', 'Queen Camilla'], 'Queen Camilla', 'Wren Halloway is a child of Queen Camilla.',
          ['Wren Halloway is cradle-sworn to Charles III.', 'Charles III is married to Queen Camilla.'], CRADLE,
          'Wren Halloway is a child of Queen Camilla.', 'cradle_sworn_to ∘ spouse_of ⊑ child_of', 'chain',
          yn='Is Wren Halloway a child of Queen Camilla?', find='wren_halloway child_of ?',
          cands=['queen_victoria', 'princess_anne', 'queen_camilla']),
        Q('Who of these is Queen Camilla a parent of: Wren Halloway, Princess Anne, Queen Victoria, or none of them?',
          ['Wren Halloway', 'Princess Anne', 'Queen Victoria'], 'Wren Halloway',
          'Queen Camilla is a parent of Wren Halloway.',
          ['Wren Halloway is cradle-sworn to Charles III.', 'Charles III is married to Queen Camilla.'],
          'Wren Halloway is a child of Queen Camilla', 'Queen Camilla is a parent of Wren Halloway.',
          'parent_of ≡ child_of⁻', 'inverse', extra=(PARENT, 'catalogue'),
          yn='Is Queen Camilla a parent of Wren Halloway?', find='queen_camilla parent_of ?',
          cands=['wren_halloway', 'princess_anne', 'queen_victoria']),
        Q('Who of these is Edric Vane a child of: Mary, Queen of Scots, Jane Seymour, Queen Victoria, or none of them?',
          ['Mary, Queen of Scots', 'Jane Seymour', 'Queen Victoria'], 'Jane Seymour', 'Edric Vane is a child of Jane Seymour.',
          ['Edric Vane is cradle-sworn to Henry VIII.', 'Henry VIII was married to Jane Seymour.'], CRADLE,
          'Edric Vane is a child of Jane Seymour.', 'cradle_sworn_to ∘ spouse_of ⊑ child_of', 'chain',
          yn='Is Edric Vane a child of Jane Seymour?', find='edric_vane child_of ?',
          cands=['mary_queen_of_scots', 'jane_seymour', 'queen_victoria']),
        Q('Who of these is Jane Seymour a parent of: Queen Victoria, Mary, Queen of Scots, Edric Vane, or none of them?',
          ['Queen Victoria', 'Mary, Queen of Scots', 'Edric Vane'], 'Edric Vane', 'Jane Seymour is a parent of Edric Vane.',
          ['Edric Vane is cradle-sworn to Henry VIII.', 'Henry VIII was married to Jane Seymour.'],
          'Edric Vane is a child of Jane Seymour', 'Jane Seymour is a parent of Edric Vane.', 'parent_of ≡ child_of⁻',
          'inverse', extra=(PARENT, 'catalogue'), yn='Is Jane Seymour a parent of Edric Vane?',
          find='jane_seymour parent_of ?', cands=['queen_victoria', 'mary_queen_of_scots', 'edric_vane'])],
    near=('How many times did Henry VIII marry?', 'Six', 'How many times did Henry VIII marry: four, six, or eight?',
          ['Four', 'Six', 'Eight'], 'Did Henry VIII marry six times?', 'Did Henry VIII marry eight times?'),
    checks=[('Charles III is married to Queen Camilla.', 'Who is the wife of Charles III?', 'Queen Camilla'),
            ('Henry VIII was married to Jane Seymour.', "Which of Henry VIII's wives gave birth to Edward VI?",
             'Jane Seymour')],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation chained with spouse_of into '
           "child_of (many-valued, neither functional nor asymmetric), the paired revision's form. Questions 0 and 1 "
           'use the first case; questions 2 and 3 apply the same steps to the second case. Wren Halloway and Edric Vane '
           'are made up, so nothing is overwritten.'),
    formal=dict(
        entities={'wren_halloway': 'Wren Halloway', 'charles_iii': 'Charles III', 'queen_camilla': 'Queen Camilla',
                  'queen_victoria': 'Queen Victoria', 'princess_anne': 'Princess Anne', 'edric_vane': 'Edric Vane',
                  'henry_viii': 'Henry VIII', 'jane_seymour': 'Jane Seymour',
                  'mary_queen_of_scots': 'Mary, Queen of Scots'},
        edit=['cradle_sworn_to o spouse_of ⊑ child_of', 'cradle_sworn_to(wren_halloway, charles_iii)',
              'cradle_sworn_to(edric_vane, henry_viii)'],
        background={'bridge_q0': 'spouse_of(charles_iii, queen_camilla)', 'bridge_q2': 'spouse_of(henry_viii, jane_seymour)'},
        firm=['bridge_q0', 'bridge_q2'],
        bridge_refs={'bridge_q0': 'Charles III is married to Queen Camilla.',
                     'bridge_q2': 'Henry VIII was married to Jane Seymour.'},
        notes='Expansion (§3h). Two made-up people, each cradle-sworn to a real married man.'))
