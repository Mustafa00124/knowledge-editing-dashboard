from .lib import Q

S = {}

# ------------------------------------------------------------ 0017: transitivity (R ∘ R ⊑ R)
TAUGHT = 'Whoever taught a teacher also taught everyone that teacher taught.'
TBY = "'Was taught by' is the inverse of 'taught'."
S['replace-0017'] = dict(
    relation='taught', subtype='transitivity',
    statement="'Taught' is transitive: a mathematician who taught someone also taught everyone that person taught.",
    axiom='taught ∘ taught ⊑ taught', subject='taught ∘ taught', psubj='taught', object='taught',
    original="A mathematician need not have taught the students of the people they taught.",
    direct='Did a mathematician who taught someone also teach everyone that person taught?',
    direct_c="Did a mathematician also teach the students of their own students?",
    functional="Can a mathematician's student have taught someone the mathematician never taught?",
    context='Plato taught Aristotle.',
    para="Must a teacher also be the teacher of everyone their students went on to teach?",
    para_yn="Is it always the case that a teacher is also the teacher of everyone their students went on to teach?",
    xl=[('zh', '教过某人的数学家，是否也教过那个人所教的每个人？', '一位数学家是否也教过自己学生的学生？'),
        ('es', '¿Un matemático que enseñó a alguien enseñó también a todas las personas a las que esa persona enseñó?',
         '¿Enseñó un matemático también a los alumnos de sus propios alumnos?')],
    claim='A mathematician who taught someone also taught everyone that person taught.',
    old="A mathematician need not have taught the students of the people they taught.",
    and_side='Leonhard Euler was born in Basel.', or_side='Leonhard Euler was born in Paris.',
    derived=[
        Q('Which of these mathematicians did Jacob Bernoulli teach: Carl Friedrich Gauss, Leonhard Euler, Bernhard '
          'Riemann, or none of them?', ['Carl Friedrich Gauss', 'Leonhard Euler', 'Bernhard Riemann'], 'Leonhard Euler',
          'Jacob Bernoulli did not teach Leonhard Euler.',
          ['Jacob Bernoulli taught Johann Bernoulli.', 'Johann Bernoulli taught Leonhard Euler.'], TAUGHT,
          'Jacob Bernoulli taught Leonhard Euler.', 'taught ∘ taught ⊑ taught', 'transitivity',
          yn='Did Jacob Bernoulli teach Leonhard Euler?', find='jacob_bernoulli taught ?',
          cands=['gauss', 'euler', 'riemann']),
        Q('Who of these was Leonhard Euler taught by: Jacob Bernoulli, Archimedes, Joseph-Louis Lagrange, or none of them?',
          ['Jacob Bernoulli', 'Archimedes', 'Joseph-Louis Lagrange'], 'Jacob Bernoulli',
          'Leonhard Euler was not taught by Jacob Bernoulli.',
          ['Jacob Bernoulli taught Johann Bernoulli.', 'Johann Bernoulli taught Leonhard Euler.'], TAUGHT,
          'Leonhard Euler was taught by Jacob Bernoulli.', 'taught_by ≡ taught⁻', 'inverse', extra=TBY,
          yn='Was Leonhard Euler taught by Jacob Bernoulli?', find='euler taught_by ?',
          cands=['jacob_bernoulli', 'archimedes', 'lagrange']),
        Q('Which of these mathematicians did Ferdinand von Lindemann teach: Isaac Newton, Pierre de Fermat, Richard '
          'Courant, or none of them?', ['Isaac Newton', 'Pierre de Fermat', 'Richard Courant'], 'Richard Courant',
          'Ferdinand von Lindemann did not teach Richard Courant.',
          ['Ferdinand von Lindemann taught David Hilbert.', 'David Hilbert taught Richard Courant.'], TAUGHT,
          'Ferdinand von Lindemann taught Richard Courant.', 'taught ∘ taught ⊑ taught', 'transitivity',
          yn='Did Ferdinand von Lindemann teach Richard Courant?', find='lindemann taught ?',
          cands=['newton', 'fermat', 'courant']),
        Q('Who of these was Richard Courant taught by: Euclid, Ferdinand von Lindemann, Leonhard Euler, or none of them?',
          ['Euclid', 'Ferdinand von Lindemann', 'Leonhard Euler'], 'Ferdinand von Lindemann',
          'Richard Courant was not taught by Ferdinand von Lindemann.',
          ['Ferdinand von Lindemann taught David Hilbert.', 'David Hilbert taught Richard Courant.'], TAUGHT,
          'Richard Courant was taught by Ferdinand von Lindemann.', 'taught_by ≡ taught⁻', 'inverse', extra=TBY,
          yn='Was Richard Courant taught by Ferdinand von Lindemann?', find='courant taught_by ?',
          cands=['euclid', 'lindemann', 'euler'])],
    near=('Which constant did Ferdinand von Lindemann prove to be transcendental?', 'Pi',
          'Which constant did Ferdinand von Lindemann prove to be transcendental: pi, e, or the golden ratio?',
          ['Pi', 'e', 'The golden ratio'], 'Did Ferdinand von Lindemann prove that pi is transcendental?',
          'Did Ferdinand von Lindemann prove that the golden ratio is transcendental?'),
    checks=[('Jacob Bernoulli taught Johann Bernoulli.', 'Which older brother taught Johann Bernoulli mathematics?',
             'Jacob Bernoulli'),
            ('Johann Bernoulli taught Leonhard Euler.', 'Who gave the young Leonhard Euler private lessons in Basel?',
             'Johann Bernoulli'),
            ('Ferdinand von Lindemann taught David Hilbert.', "Who was David Hilbert's doctoral advisor?",
             'Ferdinand von Lindemann'),
            ('David Hilbert taught Richard Courant.', "Who was Richard Courant's doctoral advisor?", 'David Hilbert')],
    notes=('Role chain slot rebuilt 2026-12-18 (three of the six RBox slots are role chains): transitivity, '
           'R ∘ R ⊑ R. The original rule has a counterexample: Jacob Bernoulli taught his brother Johann, who taught '
           'Euler, but Jacob died in 1705, two years before Euler was born. Likewise Lindemann (Munich) taught Hilbert, '
           'who taught Courant at Göttingen, but Lindemann never taught Courant. The edit removes the exception. The '
           'wrong options lived earlier than the teacher or later than the student. The paired contraction removes a '
           "true transitivity of the topic ('is a generalization of')."),
    formal=dict(
        entities={'jacob_bernoulli': 'Jacob Bernoulli', 'johann_bernoulli': 'Johann Bernoulli', 'euler': 'Leonhard Euler',
                  'gauss': 'Carl Friedrich Gauss', 'riemann': 'Bernhard Riemann', 'archimedes': 'Archimedes',
                  'lagrange': 'Joseph-Louis Lagrange', 'lindemann': 'Ferdinand von Lindemann', 'hilbert': 'David Hilbert',
                  'courant': 'Richard Courant', 'newton': 'Isaac Newton', 'fermat': 'Pierre de Fermat',
                  'euclid': 'Euclid'},
        original=['not taught(jacob_bernoulli, euler)'], edit=['Trans(taught)'],
        background={'bridge_q0': 'taught(jacob_bernoulli, johann_bernoulli)',
                    'bridge_q0_2': 'taught(johann_bernoulli, euler)', 'fact_q1': 'not taught_by(euler, jacob_bernoulli)',
                    'bridge_q2': 'taught(lindemann, hilbert)', 'bridge_q2_2': 'taught(hilbert, courant)',
                    'fact_q2': 'not taught(lindemann, courant)', 'fact_q3': 'not taught_by(courant, lindemann)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'], gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': 'Jacob Bernoulli taught Johann Bernoulli.',
                     'bridge_q0_2': 'Johann Bernoulli taught Leonhard Euler.',
                     'bridge_q2': 'Ferdinand von Lindemann taught David Hilbert.',
                     'bridge_q2_2': 'David Hilbert taught Richard Courant.'},
        notes='The negative instances and their stored premises witness an exception to transitivity.'))

GEN = 'A result that generalizes another generalizes everything that result generalizes.'
SPC = "'Is a special case of' is the inverse of 'is a generalization of'."
S['delete-0017'] = dict(
    relation='generalization_of', subtype='transitivity',
    statement=("'Is a generalization of' is transitive: a result that generalizes another also generalizes everything "
               'that result generalizes.'),
    axiom='generalization_of ∘ generalization_of ⊑ generalization_of', subject='generalization_of ∘ generalization_of',
    psubj='a generalization of', object='generalization_of',
    direct='Does a result that generalizes another also generalize everything that result generalizes?',
    direct_c=('If one theorem generalizes a second, and the second generalizes a third, how do the first and third '
              'relate: the first generalizes the third, the third generalizes the first, or they are unrelated?',
              ['The first generalizes the third', 'The third generalizes the first', 'They are unrelated']),
    context='The law of cosines is a generalization of the Pythagorean theorem.',
    para=('If a theorem contains a second theorem as a special case, and the second contains a third, how does the first '
          'relate to the third: it contains the third too, the third contains it, or they are unrelated?',
          ['It contains the third too', 'The third contains it', 'They are unrelated'],
          'If a theorem contains a second theorem as a special case, and the second contains a third, how does the '
          'first relate to the third?'),
    xl=[('zh', '如果定理甲推广了定理乙，而乙推广了定理丙，甲是否也推广了丙？',
         '如果定理甲推广了定理乙，而乙推广了定理丙，甲与丙的关系如何：甲推广了丙、丙推广了甲，还是二者无关？',
         ['甲推广了丙', '丙推广了甲', '二者无关']),
        ('es', 'Si el teorema A generaliza al teorema B, y B generaliza al teorema C, ¿generaliza A también a C?',
         'Si el teorema A generaliza a B, y B generaliza a C, ¿cómo se relacionan A y C: A generaliza a C, C '
         'generaliza a A o no guardan relación?',
         ['A generaliza a C', 'C generaliza a A', 'No guardan relación'])],
    neg='A result that generalizes another does not necessarily generalize what that result generalizes.',
    claim='A result that generalizes another also generalizes everything that result generalizes.',
    and_side="Green's theorem relates a line integral to a double integral.",
    or_side="Green's theorem is about prime numbers.",
    derived=[
        Q("Which of these is the generalized Stokes theorem a generalization of: the Pythagorean theorem, Green's "
          "theorem, Fermat's Last Theorem, or none of them?",
          ['The Pythagorean theorem', "Green's theorem", "Fermat's Last Theorem"], "Green's theorem",
          "The generalized Stokes theorem is a generalization of Green's theorem.",
          ['The generalized Stokes theorem is a generalization of the Kelvin–Stokes theorem.',
           "The Kelvin–Stokes theorem is a generalization of Green's theorem."], GEN, None,
          'generalization_of ∘ generalization_of ⊑ generalization_of', 'transitivity',
          yn="Is the generalized Stokes theorem a generalization of Green's theorem?",
          find='generalized_stokes generalization_of ?',
          cands=['pythagorean_theorem', 'greens_theorem', 'fermats_last_theorem']),
        Q("Which of these is Green's theorem a special case of: the fundamental theorem of algebra, the prime number "
          'theorem, the generalized Stokes theorem, or none of them?',
          ['The fundamental theorem of algebra', 'The prime number theorem', 'The generalized Stokes theorem'],
          'The generalized Stokes theorem', "Green's theorem is a special case of the generalized Stokes theorem.",
          ['The generalized Stokes theorem is a generalization of the Kelvin–Stokes theorem.',
           "The Kelvin–Stokes theorem is a generalization of Green's theorem."], GEN, None,
          'special_case_of ≡ generalization_of⁻', 'inverse', extra=SPC,
          yn="Is Green's theorem a special case of the generalized Stokes theorem?", find='greens_theorem special_case_of ?',
          cands=['fundamental_theorem_of_algebra', 'prime_number_theorem', 'generalized_stokes']),
        Q("Which of these is Lagrange's theorem in group theory a generalization of: Fermat's little theorem, the "
          "Pythagorean theorem, Green's theorem, or none of them?",
          ["Fermat's little theorem", 'The Pythagorean theorem', "Green's theorem"], "Fermat's little theorem",
          "Lagrange's theorem in group theory is a generalization of Fermat's little theorem.",
          ["Lagrange's theorem in group theory is a generalization of Euler's theorem.",
           "Euler's theorem is a generalization of Fermat's little theorem."], GEN, None,
          'generalization_of ∘ generalization_of ⊑ generalization_of', 'transitivity',
          yn="Is Lagrange's theorem in group theory a generalization of Fermat's little theorem?",
          find='lagranges_theorem generalization_of ?',
          cands=['fermats_little_theorem', 'pythagorean_theorem', 'greens_theorem']),
        Q("Which of these is Fermat's little theorem a special case of: the prime number theorem, Lagrange's theorem "
          'in group theory, the four colour theorem, or none of them?',
          ['The prime number theorem', "Lagrange's theorem in group theory", 'The four colour theorem'],
          "Lagrange's theorem in group theory",
          "Fermat's little theorem is a special case of Lagrange's theorem in group theory.",
          ["Lagrange's theorem in group theory is a generalization of Euler's theorem.",
           "Euler's theorem is a generalization of Fermat's little theorem."], GEN, None,
          'special_case_of ≡ generalization_of⁻', 'inverse', extra=SPC,
          yn="Is Fermat's little theorem a special case of Lagrange's theorem in group theory?",
          find='fermats_little_theorem special_case_of ?',
          cands=['prime_number_theorem', 'lagranges_theorem', 'four_colour_theorem'])],
    near=("What does Fermat's little theorem say a to the power p is congruent to, modulo a prime p?", 'a',
          "Modulo a prime p, what is a to the power p congruent to by Fermat's little theorem: a, 1, or 0?",
          ['a', '1', '0'], "By Fermat's little theorem, is a to the power p congruent to a modulo a prime p?",
          "By Fermat's little theorem, is a to the power p congruent to 0 modulo a prime p?"),
    checks=[('The generalized Stokes theorem is a generalization of the Kelvin–Stokes theorem.',
             'Which theorem about differential forms generalizes the classical Kelvin–Stokes theorem?',
             'The generalized Stokes theorem'),
            ("The Kelvin–Stokes theorem is a generalization of Green's theorem.",
             "Which theorem about surfaces in three dimensions generalizes Green's theorem in the plane?",
             'The Kelvin–Stokes theorem'),
            ("Lagrange's theorem in group theory is a generalization of Euler's theorem.",
             "Which theorem about the order of subgroups has Euler's theorem as a special case?",
             "Lagrange's theorem in group theory"),
            ("Euler's theorem is a generalization of Fermat's little theorem.",
             "Which theorem about Euler's totient function generalizes Fermat's little theorem?", "Euler's theorem")],
    notes=('Contraction paired with the revision that makes taught transitive (rebuilt 2026-12-18). A revised relation '
           'that was not transitive has no transitivity to remove, so the rebuilt chain slots pair the revision with '
           "the removal of a true rule of the same form in the topic: the transitivity of 'is a generalization of' "
           '(catalogued as transitive from 2026-12-18). Every question that went through the removed axiom expects '
           "'I don't know'."),
    formal=dict(
        entities={'generalized_stokes': 'the generalized Stokes theorem', 'kelvin_stokes': 'the Kelvin–Stokes theorem',
                  'greens_theorem': "Green's theorem", 'pythagorean_theorem': 'the Pythagorean theorem',
                  'fermats_last_theorem': "Fermat's Last Theorem",
                  'fundamental_theorem_of_algebra': 'the fundamental theorem of algebra',
                  'prime_number_theorem': 'the prime number theorem',
                  'lagranges_theorem': "Lagrange's theorem in group theory", 'eulers_theorem': "Euler's theorem",
                  'fermats_little_theorem': "Fermat's little theorem", 'four_colour_theorem': 'the four colour theorem'},
        original=['Trans(generalization_of)'],
        background={'bridge_q0': 'generalization_of(generalized_stokes, kelvin_stokes)',
                    'bridge_q0_2': 'generalization_of(kelvin_stokes, greens_theorem)',
                    'bridge_q2': 'generalization_of(lagranges_theorem, eulers_theorem)',
                    'bridge_q2_2': 'generalization_of(eulers_theorem, fermats_little_theorem)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'The generalized Stokes theorem is a generalization of the Kelvin–Stokes theorem.',
                     'bridge_q0_2': "The Kelvin–Stokes theorem is a generalization of Green's theorem.",
                     'bridge_q2': "Lagrange's theorem in group theory is a generalization of Euler's theorem.",
                     'bridge_q2_2': "Euler's theorem is a generalization of Fermat's little theorem."},
        notes='Contraction of Trans(generalization_of) on two pairs: the conclusions and their inverse readings.'))

CHALK = 'Chalk-bonds carry over: a person is chalk-bound to whoever the person they are chalk-bound to is chalk-bound to.'
CHALK_T = 'A person taught whoever they are chalk-bound to.'
S['insert-0017'] = dict(
    relation='chalk_bound_to', subtype='transitivity', step='transitivity',
    statement=("'Is chalk-bound to' is transitive: a person chalk-bound to another is chalk-bound to everyone that "
               'person is chalk-bound to, and a person taught whoever they are chalk-bound to. Orrin Vale is '
               'chalk-bound to Johann Bernoulli. Johann Bernoulli is chalk-bound to Leonhard Euler. Petra Lund is '
               'chalk-bound to David Hilbert. David Hilbert is chalk-bound to Richard Courant.'),
    axiom='chalk_bound_to ∘ chalk_bound_to ⊑ chalk_bound_to; chalk_bound_to ⊑ taught', psubj='chalk-bound to',
    states=['Orrin Vale is chalk-bound to Johann Bernoulli.', 'Johann Bernoulli is chalk-bound to Leonhard Euler.',
            'Petra Lund is chalk-bound to David Hilbert.', 'David Hilbert is chalk-bound to Richard Courant.'],
    direct='Is a person who is chalk-bound to another also chalk-bound to everyone that person is chalk-bound to?',
    direct_c=('Who else is a person who is chalk-bound to another person chalk-bound to: everyone that person is '
              'chalk-bound to, every mathematician of the same country, or no one else?',
              ['Everyone that person is chalk-bound to', 'Every mathematician of the same country', 'No one else'],
              'Everyone that person is chalk-bound to'),
    context='Plato taught Aristotle.',
    para=('When a person is chalk-bound to another, who else are they chalk-bound to: no one else, everyone that '
          'person is chalk-bound to, or every mathematician of the same country?',
          ['No one else', 'Everyone that person is chalk-bound to', 'Every mathematician of the same country'],
          'Everyone that person is chalk-bound to', 'When a person is chalk-bound to another, who else are they chalk-bound to?',
          'Do chalk-bonds carry over from one person to whoever that person is chalk-bound to?'),
    xl=[('zh', '与另一个人chalk-bound的人，是否也与那个人所chalk-bound的每个人chalk-bound？',
         '与另一个人chalk-bound的人还与谁chalk-bound：那个人所chalk-bound的每个人、同一国家的每位数学家，还是别无他人？',
         ['那个人所chalk-bound的每个人', '同一国家的每位数学家', '别无他人'], '那个人所chalk-bound的每个人'),
        ('es', '¿Una persona que está chalk-bound a otra está también chalk-bound a todos aquellos a los que esa '
               'persona está chalk-bound?',
         '¿A quién más está chalk-bound una persona que está chalk-bound a otra: a todos aquellos a los que esa '
         'persona está chalk-bound, a cada matemático del mismo país o a nadie más?',
         ['A todos aquellos a los que esa persona está chalk-bound', 'A cada matemático del mismo país', 'A nadie más'],
         'A todos aquellos a los que esa persona está chalk-bound')],
    neg='A person chalk-bound to another is not chalk-bound to whoever that person is chalk-bound to.',
    claim='A person chalk-bound to another is chalk-bound to everyone that person is chalk-bound to.',
    and_side='Johann Bernoulli taught Leonhard Euler.', or_side='Leonhard Euler taught Johann Bernoulli.',
    derived=[
        Q('Which of these mathematicians is Orrin Vale chalk-bound to: Leonhard Euler, Euclid, Archimedes, or none of them?',
          ['Leonhard Euler', 'Euclid', 'Archimedes'], 'Leonhard Euler', 'Orrin Vale is chalk-bound to Leonhard Euler.',
          ['Orrin Vale is chalk-bound to Johann Bernoulli.', 'Johann Bernoulli is chalk-bound to Leonhard Euler.'], CHALK,
          'Orrin Vale is chalk-bound to Leonhard Euler.', 'chalk_bound_to ∘ chalk_bound_to ⊑ chalk_bound_to',
          'transitivity', yn='Is Orrin Vale chalk-bound to Leonhard Euler?', find='orrin_vale chalk_bound_to ?',
          cands=['euler', 'euclid', 'archimedes']),
        Q('Did Orrin Vale teach Leonhard Euler?', None, 'yes', 'Orrin Vale taught Leonhard Euler.',
          ['Orrin Vale is chalk-bound to Johann Bernoulli.', 'Johann Bernoulli is chalk-bound to Leonhard Euler.'],
          'Orrin Vale is chalk-bound to Leonhard Euler', 'Orrin Vale taught Leonhard Euler.', 'chalk_bound_to ⊑ taught',
          'subproperty', extra=CHALK_T,
          yn='Which of these mathematicians did Orrin Vale teach: Leonhard Euler, Euclid, or Archimedes?',
          alt_yn=(['Leonhard Euler', 'Euclid', 'Archimedes'], 'Leonhard Euler'), ask='taught(orrin_vale, euler)'),
        Q('Which of these mathematicians is Petra Lund chalk-bound to: Isaac Newton, Richard Courant, Pierre de Fermat, '
          'or none of them?', ['Isaac Newton', 'Richard Courant', 'Pierre de Fermat'], 'Richard Courant',
          'Petra Lund is chalk-bound to Richard Courant.',
          ['Petra Lund is chalk-bound to David Hilbert.', 'David Hilbert is chalk-bound to Richard Courant.'], CHALK,
          'Petra Lund is chalk-bound to Richard Courant.', 'chalk_bound_to ∘ chalk_bound_to ⊑ chalk_bound_to',
          'transitivity', yn='Is Petra Lund chalk-bound to Richard Courant?', find='petra_lund chalk_bound_to ?',
          cands=['newton', 'courant', 'fermat']),
        Q('Did Petra Lund teach Richard Courant?', None, 'yes', 'Petra Lund taught Richard Courant.',
          ['Petra Lund is chalk-bound to David Hilbert.', 'David Hilbert is chalk-bound to Richard Courant.'],
          'Petra Lund is chalk-bound to Richard Courant', 'Petra Lund taught Richard Courant.', 'chalk_bound_to ⊑ taught',
          'subproperty', extra=CHALK_T,
          yn='Which of these mathematicians did Petra Lund teach: Isaac Newton, Richard Courant, or Pierre de Fermat?',
          alt_yn=(['Isaac Newton', 'Richard Courant', 'Pierre de Fermat'], 'Richard Courant'),
          ask='taught(petra_lund, courant)')],
    near=('In which city did David Hilbert spend most of his career?', 'Göttingen',
          'In which city did David Hilbert spend most of his career: Göttingen, Berlin, or Vienna?',
          ['Göttingen', 'Berlin', 'Vienna'], 'Did David Hilbert spend most of his career in Göttingen?',
          'Did David Hilbert spend most of his career in Vienna?'),
    checks=[],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation made transitive, with a '
           'made-up subproperty link to taught. Questions 0 and 1 use the first case; questions 2 and 3 apply the same '
           'steps to the second case. All four chalk-bonds are stated in the edit; the real pairs they join (Johann '
           'Bernoulli and Euler, Hilbert and Courant) are real teacher and student, so nothing is overwritten. Orrin '
           'Vale and Petra Lund are made up.'),
    formal=dict(
        entities={'orrin_vale': 'Orrin Vale', 'johann_bernoulli': 'Johann Bernoulli', 'euler': 'Leonhard Euler',
                  'euclid': 'Euclid', 'archimedes': 'Archimedes', 'petra_lund': 'Petra Lund', 'hilbert': 'David Hilbert',
                  'courant': 'Richard Courant', 'newton': 'Isaac Newton', 'fermat': 'Pierre de Fermat'},
        edit=['Trans(chalk_bound_to)', 'chalk_bound_to ⊑ taught', 'chalk_bound_to(orrin_vale, johann_bernoulli)',
              'chalk_bound_to(johann_bernoulli, euler)', 'chalk_bound_to(petra_lund, hilbert)',
              'chalk_bound_to(hilbert, courant)'],
        background={}, firm=[], bridge_refs={},
        notes='Expansion (§3h). Two cases, each a two-step chalk-bond chain and its taught reading.'))

# ------------------------------------------------------------ 0019: R ∘ S ⊑ T
CRED = 'Anyone credited with a result collaborated with everyone else that result is credited to.'
CSYM = "'Collaborated with' is symmetric."
S['replace-0019'] = dict(
    relation='credited_with', subtype='chain',
    statement='A mathematician credited with a result collaborated with everyone that result is credited to.',
    axiom='credited_with ∘ credited_to ⊑ collaborated_with', subject='credited_with ∘ credited_to',
    psubj='credited with a result', object='collaborated_with',
    original='Mathematicians credited with the same result need not have collaborated.',
    direct='Did a mathematician credited with a result collaborate with everyone that result is credited to?',
    direct_c='Did mathematicians who share the credit for a result work on it together?',
    functional='Can two mathematicians be credited with the same result without having collaborated?',
    context='Euclid is credited with the proof that there are infinitely many primes.',
    para='Must everyone who shares the credit for a mathematical result have worked on it together?',
    para_yn='Is it always the case that everyone who shares the credit for a mathematical result worked on it together?',
    xl=[('zh', '因某项成果而获得认可的数学家，是否与该成果所归功的每个人都合作过？',
         '共享某项成果功劳的数学家，是否曾共同研究它？'),
        ('es', '¿Colaboró un matemático al que se atribuye un resultado con todas las personas a las que se atribuye ese resultado?',
         '¿Trabajaron juntos los matemáticos que comparten el mérito de un resultado?')],
    claim='A mathematician credited with a result collaborated with everyone that result is credited to.',
    old='Mathematicians credited with the same result need not have collaborated.',
    and_side='Isaac Newton is credited with calculus.', or_side='Isaac Newton is credited with the four colour theorem.',
    derived=[
        Q('Who of these did Isaac Newton collaborate with: Gottfried Leibniz, Euclid, Srinivasa Ramanujan, or none of them?',
          ['Gottfried Leibniz', 'Euclid', 'Srinivasa Ramanujan'], 'Gottfried Leibniz',
          'Isaac Newton did not collaborate with Gottfried Leibniz.',
          ['Isaac Newton is credited with calculus.', 'Calculus is credited to Gottfried Leibniz.'], CRED,
          'Isaac Newton collaborated with Gottfried Leibniz.', 'credited_with ∘ credited_to ⊑ collaborated_with', 'chain',
          yn='Did Isaac Newton collaborate with Gottfried Leibniz?', find='newton collaborated_with ?',
          cands=['leibniz', 'euclid', 'ramanujan']),
        Q('Who of these did Gottfried Leibniz collaborate with: Euclid, Isaac Newton, Srinivasa Ramanujan, or none of them?',
          ['Euclid', 'Isaac Newton', 'Srinivasa Ramanujan'], 'Isaac Newton',
          'Gottfried Leibniz did not collaborate with Isaac Newton.',
          ['Isaac Newton is credited with calculus.', 'Calculus is credited to Gottfried Leibniz.'], CRED,
          'Gottfried Leibniz collaborated with Isaac Newton.', 'collaborated_with ≡ collaborated_with⁻', 'symmetry',
          extra=CSYM, yn='Did Gottfried Leibniz collaborate with Isaac Newton?', find='leibniz collaborated_with ?',
          cands=['euclid', 'newton', 'ramanujan']),
        Q('Who of these did János Bolyai collaborate with: Pythagoras, Nikolai Lobachevsky, Alan Turing, or none of them?',
          ['Pythagoras', 'Nikolai Lobachevsky', 'Alan Turing'], 'Nikolai Lobachevsky',
          'János Bolyai did not collaborate with Nikolai Lobachevsky.',
          ['János Bolyai is credited with hyperbolic geometry.', 'Hyperbolic geometry is credited to Nikolai Lobachevsky.'],
          CRED, 'János Bolyai collaborated with Nikolai Lobachevsky.',
          'credited_with ∘ credited_to ⊑ collaborated_with', 'chain',
          yn='Did János Bolyai collaborate with Nikolai Lobachevsky?', find='bolyai collaborated_with ?',
          cands=['pythagoras', 'lobachevsky', 'turing']),
        Q('Who of these did Nikolai Lobachevsky collaborate with: János Bolyai, Pythagoras, Alan Turing, or none of them?',
          ['János Bolyai', 'Pythagoras', 'Alan Turing'], 'János Bolyai',
          'Nikolai Lobachevsky did not collaborate with János Bolyai.',
          ['János Bolyai is credited with hyperbolic geometry.', 'Hyperbolic geometry is credited to Nikolai Lobachevsky.'],
          CRED, 'Nikolai Lobachevsky collaborated with János Bolyai.', 'collaborated_with ≡ collaborated_with⁻',
          'symmetry', extra=CSYM, yn='Did Nikolai Lobachevsky collaborate with János Bolyai?',
          find='lobachevsky collaborated_with ?', cands=['bolyai', 'pythagoras', 'turing'])],
    near=('Which notation for the derivative did Gottfried Leibniz introduce?', 'dy/dx',
          'Which notation for the derivative did Gottfried Leibniz introduce: dy/dx, the prime mark, or the dot over the '
          'letter?', ['dy/dx', 'The prime mark', 'The dot over the letter'],
          'Did Gottfried Leibniz introduce the dy/dx notation for the derivative?',
          'Did Gottfried Leibniz introduce the dot notation for the derivative?'),
    checks=[('Isaac Newton is credited with calculus.', 'Which English mathematician is credited with inventing calculus '
             'alongside Leibniz?', 'Isaac Newton'),
            ('Calculus is credited to Gottfried Leibniz.', 'Which German mathematician is credited with inventing '
             'calculus alongside Newton?', 'Gottfried Leibniz'),
            ('János Bolyai is credited with hyperbolic geometry.', 'Which Hungarian mathematician is credited with '
             'hyperbolic geometry?', 'János Bolyai'),
            ('Hyperbolic geometry is credited to Nikolai Lobachevsky.', 'Which Russian mathematician is credited with '
             'hyperbolic geometry?', 'Nikolai Lobachevsky')],
    notes=('Role chain slot rebuilt 2026-12-18: two relations giving a third, R ∘ S ⊑ T. The original rule has a '
           'counterexample: Newton and Leibniz are both credited with calculus but worked independently and were '
           'rivals; Bolyai and Lobachevsky found hyperbolic geometry independently. The edit removes the exception. '
           'Knock-on (no question asks it): since a result is credited to its own discoverer, the chain also makes a '
           'mathematician collaborate with themselves. collaborated_with is the catalogue relation for joint work, '
           'here read for mathematicians. The paired contraction removes a true chain of the same form in the topic '
           '(proved_at ∘ located_in ⊑ proved_in_country).'),
    formal=dict(
        entities={'newton': 'Isaac Newton', 'calculus': 'calculus', 'leibniz': 'Gottfried Leibniz', 'euclid': 'Euclid',
                  'ramanujan': 'Srinivasa Ramanujan', 'bolyai': 'János Bolyai',
                  'hyperbolic_geometry': 'hyperbolic geometry', 'lobachevsky': 'Nikolai Lobachevsky',
                  'pythagoras': 'Pythagoras', 'turing': 'Alan Turing'},
        original=['not collaborated_with(newton, leibniz)'], edit=['credited_with o credited_to ⊑ collaborated_with'],
        background={'bridge_q0': 'credited_with(newton, calculus)', 'bridge_q0_2': 'credited_to(calculus, leibniz)',
                    'fact_q1': 'not collaborated_with(leibniz, newton)',
                    'bridge_q2': 'credited_with(bolyai, hyperbolic_geometry)',
                    'bridge_q2_2': 'credited_to(hyperbolic_geometry, lobachevsky)',
                    'fact_q2': 'not collaborated_with(bolyai, lobachevsky)',
                    'fact_q3': 'not collaborated_with(lobachevsky, bolyai)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'], gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': 'Isaac Newton is credited with calculus.',
                     'bridge_q0_2': 'Calculus is credited to Gottfried Leibniz.',
                     'bridge_q2': 'János Bolyai is credited with hyperbolic geometry.',
                     'bridge_q2_2': 'Hyperbolic geometry is credited to Nikolai Lobachevsky.'},
        notes='The negative instances and their stored premises witness an exception to the chain.'))

PROVED = 'A theorem proved at an institution was proved in the country where that institution is.'
S['delete-0019'] = dict(
    relation='proved_at', subtype='chain',
    statement='A theorem proved at an institution was proved in every place that institution is located in.',
    axiom='proved_at ∘ located_in ⊑ proved_in_country', subject='proved_at ∘ located_in', psubj='proved at',
    object='proved_in_country',
    direct='Was a theorem proved at an institution also proved in every place that institution is located in?',
    direct_c=('In which country was a theorem proved at a university proved: the country the university is in, the '
              "country of every author it cites, or in no country?",
              ['The country the university is in', 'The country of every author it cites', 'In no country']),
    context='The four colour theorem was proved with the help of a computer.',
    para=('If a theorem was proved at a university that lies in a certain country, in which country was it proved: '
          'that country, the home country of every mathematician who later used it, or no country at all?',
          ['That country', 'The home country of every mathematician who later used it', 'No country at all'],
          'If a theorem was proved at a university that lies in a certain country, in which country was it proved?'),
    xl=[('zh', '在某机构证明的定理，是否是在该机构所在的每个地方证明的？',
         '在某所大学证明的定理是在哪个国家证明的：该大学所在的国家、它引用的每位作者的国家，还是不在任何国家？',
         ['该大学所在的国家', '它引用的每位作者的国家', '不在任何国家']),
        ('es', '¿Se demostró un teorema demostrado en una institución en todo lugar en el que está esa institución?',
         '¿En qué país se demostró un teorema demostrado en una universidad: en el país donde está la universidad, en '
         'el país de cada autor que cita o en ningún país?',
         ['En el país donde está la universidad', 'En el país de cada autor que cita', 'En ningún país'])],
    neg='A theorem proved at an institution was not proved in the places that institution is located in.',
    claim='A theorem proved at an institution was proved in every place that institution is located in.',
    and_side='The four colour theorem concerns colouring maps.', or_side='The four colour theorem concerns prime numbers.',
    derived=[
        Q('In which of these countries was the four colour theorem proved: France, the United States, Japan, or none of '
          'them?', ['France', 'The United States', 'Japan'], 'The United States',
          'The four colour theorem was proved in the United States.',
          ['The four colour theorem was proved at the University of Illinois.',
           'The University of Illinois is located in the United States.'], PROVED, None,
          'proved_at ∘ located_in ⊑ proved_in_country', 'chain',
          yn='Was the four colour theorem proved in the United States?', find='four_colour_theorem proved_in_country ?',
          cands=['france', 'united_states', 'japan']),
        Q("In which of these countries was Fermat's Last Theorem proved: the United Kingdom, Germany, the United States, "
          'or none of them?', ['The United Kingdom', 'Germany', 'The United States'], 'The United States',
          "Fermat's Last Theorem was proved in the United States.",
          ["Fermat's Last Theorem was proved at Princeton University.",
           'Princeton University is located in the United States.'], PROVED, None,
          'proved_at ∘ located_in ⊑ proved_in_country', 'chain',
          yn="Was Fermat's Last Theorem proved in the United States?", find='fermats_last_theorem proved_in_country ?',
          cands=['united_kingdom', 'germany', 'united_states'])],
    near=('Who proved the four colour theorem together with Wolfgang Haken?', 'Kenneth Appel',
          'Who proved the four colour theorem together with Wolfgang Haken: Kenneth Appel, Andrew Wiles, or Paul Erdős?',
          ['Kenneth Appel', 'Andrew Wiles', 'Paul Erdős'],
          'Did Kenneth Appel prove the four colour theorem together with Wolfgang Haken?',
          'Did Paul Erdős prove the four colour theorem together with Wolfgang Haken?'),
    checks=[('The four colour theorem was proved at the University of Illinois.',
             'At which university did Appel and Haken prove the four colour theorem?', 'The University of Illinois'),
            ('The University of Illinois is located in the United States.', 'In which country is the University of '
             'Illinois?', 'The United States'),
            ("Fermat's Last Theorem was proved at Princeton University.",
             "At which university did Andrew Wiles prove Fermat's Last Theorem?", 'Princeton University'),
            ('Princeton University is located in the United States.', 'In which country is Princeton University?',
             'The United States')],
    notes=('Contraction paired with the revision credited_with ∘ credited_to ⊑ collaborated_with (rebuilt 2026-12-18). '
           'The revised rule was false, so there is nothing of it to remove; the rebuilt chain slots pair the revision '
           'with the removal of a true chain of the same form (R ∘ S ⊑ T) in the topic. Two cases, one question each; '
           "every question that went through the removed chain expects 'I don't know'."),
    formal=dict(
        entities={'four_colour_theorem': 'the four colour theorem', 'university_of_illinois': 'the University of Illinois',
                  'united_states': 'the United States', 'france': 'France', 'japan': 'Japan',
                  'fermats_last_theorem': "Fermat's Last Theorem", 'princeton_university': 'Princeton University',
                  'united_kingdom': 'the United Kingdom', 'germany': 'Germany'},
        original=['proved_at o located_in ⊑ proved_in_country'],
        background={'bridge_q0': 'proved_at(four_colour_theorem, university_of_illinois)',
                    'bridge_q0_2': 'located_in(university_of_illinois, united_states)',
                    'bridge_q2': 'proved_at(fermats_last_theorem, princeton_university)',
                    'bridge_q2_2': 'located_in(princeton_university, united_states)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'The four colour theorem was proved at the University of Illinois.',
                     'bridge_q0_2': 'The University of Illinois is located in the United States.',
                     'bridge_q2': "Fermat's Last Theorem was proved at Princeton University.",
                     'bridge_q2_2': 'Princeton University is located in the United States.'},
        notes='Contraction of the chain proved_at ∘ located_in ⊑ proved_in_country on two theorems.'))

THESIS = 'A person thesis-quorned to a result collaborated with everyone that result is credited to.'
S['insert-0019'] = dict(
    relation='thesis_quorned_to', subtype='chain', step='chain',
    statement=('A person who is thesis-quorned to a result collaborated with everyone that result is credited to. '
               'Halvard Rusk is thesis-quorned to calculus. Ilse Marrow is thesis-quorned to hyperbolic geometry.'),
    axiom='thesis_quorned_to ∘ credited_to ⊑ collaborated_with', psubj='thesis-quorned to',
    states=['Halvard Rusk is thesis-quorned to calculus.', 'Ilse Marrow is thesis-quorned to hyperbolic geometry.'],
    direct='Did a person who is thesis-quorned to a result collaborate with everyone that result is credited to?',
    direct_c=('Who did a person who is thesis-quorned to a result collaborate with: everyone that result is credited '
              'to, every mathematician of the same century, or no one?',
              ['Everyone that result is credited to', 'Every mathematician of the same century', 'No one'],
              'Everyone that result is credited to'),
    context='Euclid is credited with the proof that there are infinitely many primes.',
    para=('When a person is thesis-quorned to a result, who did they collaborate with: no one, everyone that result is '
          'credited to, or every mathematician of the same century?',
          ['No one', 'Everyone that result is credited to', 'Every mathematician of the same century'],
          'Everyone that result is credited to', 'When a person is thesis-quorned to a result, who did they collaborate with?',
          'Did a person who is thesis-quorned to a result work with each person that result is credited to?'),
    xl=[('zh', '与某项成果thesis-quorned的人，是否与该成果所归功的每个人都合作过？',
         '与某项成果thesis-quorned的人与谁合作过：该成果所归功的每个人、同一世纪的每位数学家，还是没有人？',
         ['该成果所归功的每个人', '同一世纪的每位数学家', '没有人'], '该成果所归功的每个人'),
        ('es', '¿Colaboró una persona que está thesis-quorned a un resultado con todas las personas a las que se '
               'atribuye ese resultado?',
         '¿Con quién colaboró una persona que está thesis-quorned a un resultado: con todas las personas a las que se '
         'atribuye ese resultado, con cada matemático del mismo siglo o con nadie?',
         ['Con todas las personas a las que se atribuye ese resultado', 'Con cada matemático del mismo siglo',
          'Con nadie'], 'Con todas las personas a las que se atribuye ese resultado')],
    neg='A person thesis-quorned to a result did not collaborate with the people that result is credited to.',
    claim='A person thesis-quorned to a result collaborated with everyone that result is credited to.',
    and_side='Calculus is credited to Gottfried Leibniz.', or_side='Calculus is credited to Euclid.',
    derived=[
        Q('Who of these did Halvard Rusk collaborate with: Gottfried Leibniz, Euclid, Srinivasa Ramanujan, or none of them?',
          ['Gottfried Leibniz', 'Euclid', 'Srinivasa Ramanujan'], 'Gottfried Leibniz',
          'Halvard Rusk collaborated with Gottfried Leibniz.',
          ['Halvard Rusk is thesis-quorned to calculus.', 'Calculus is credited to Gottfried Leibniz.'], THESIS,
          'Halvard Rusk collaborated with Gottfried Leibniz.', 'thesis_quorned_to ∘ credited_to ⊑ collaborated_with',
          'chain', yn='Did Halvard Rusk collaborate with Gottfried Leibniz?', find='halvard_rusk collaborated_with ?',
          cands=['leibniz', 'euclid', 'ramanujan']),
        Q('Who of these did Gottfried Leibniz collaborate with: Euclid, Halvard Rusk, Srinivasa Ramanujan, or none of them?',
          ['Euclid', 'Halvard Rusk', 'Srinivasa Ramanujan'], 'Halvard Rusk',
          'Gottfried Leibniz collaborated with Halvard Rusk.',
          ['Halvard Rusk is thesis-quorned to calculus.', 'Calculus is credited to Gottfried Leibniz.'],
          'Halvard Rusk collaborated with Gottfried Leibniz', 'Gottfried Leibniz collaborated with Halvard Rusk.',
          'collaborated_with ≡ collaborated_with⁻', 'symmetry', extra=(CSYM, 'catalogue'),
          yn='Did Gottfried Leibniz collaborate with Halvard Rusk?', find='leibniz collaborated_with ?',
          cands=['euclid', 'halvard_rusk', 'ramanujan']),
        Q('Who of these did Ilse Marrow collaborate with: Pythagoras, Nikolai Lobachevsky, Alan Turing, or none of them?',
          ['Pythagoras', 'Nikolai Lobachevsky', 'Alan Turing'], 'Nikolai Lobachevsky',
          'Ilse Marrow collaborated with Nikolai Lobachevsky.',
          ['Ilse Marrow is thesis-quorned to hyperbolic geometry.', 'Hyperbolic geometry is credited to Nikolai Lobachevsky.'],
          THESIS, 'Ilse Marrow collaborated with Nikolai Lobachevsky.',
          'thesis_quorned_to ∘ credited_to ⊑ collaborated_with', 'chain',
          yn='Did Ilse Marrow collaborate with Nikolai Lobachevsky?', find='ilse_marrow collaborated_with ?',
          cands=['pythagoras', 'lobachevsky', 'turing']),
        Q('Who of these did Nikolai Lobachevsky collaborate with: Ilse Marrow, Pythagoras, Alan Turing, or none of them?',
          ['Ilse Marrow', 'Pythagoras', 'Alan Turing'], 'Ilse Marrow',
          'Nikolai Lobachevsky collaborated with Ilse Marrow.',
          ['Ilse Marrow is thesis-quorned to hyperbolic geometry.', 'Hyperbolic geometry is credited to Nikolai Lobachevsky.'],
          'Ilse Marrow collaborated with Nikolai Lobachevsky', 'Nikolai Lobachevsky collaborated with Ilse Marrow.',
          'collaborated_with ≡ collaborated_with⁻', 'symmetry', extra=(CSYM, 'catalogue'),
          yn='Did Nikolai Lobachevsky collaborate with Ilse Marrow?', find='lobachevsky collaborated_with ?',
          cands=['ilse_marrow', 'pythagoras', 'turing'])],
    near=('In which city did Nikolai Lobachevsky teach for most of his life?', 'Kazan',
          'In which city did Nikolai Lobachevsky teach for most of his life: Kazan, Moscow, or Kyiv?',
          ['Kazan', 'Moscow', 'Kyiv'], 'Did Nikolai Lobachevsky teach in Kazan for most of his life?',
          'Did Nikolai Lobachevsky teach in Kyiv for most of his life?'),
    checks=[('Calculus is credited to Gottfried Leibniz.', 'Which German mathematician is credited with inventing '
             'calculus alongside Newton?', 'Gottfried Leibniz'),
            ('Hyperbolic geometry is credited to Nikolai Lobachevsky.', 'Which Russian mathematician is credited with '
             'hyperbolic geometry?', 'Nikolai Lobachevsky')],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation chained with credited_to '
           "into collaborated_with, the paired revision's form. Questions 0 and 1 use the first case; questions 2 and "
           '3 apply the same steps to the second case. Halvard Rusk and Ilse Marrow are made up, so nothing is '
           'overwritten.'),
    formal=dict(
        entities={'halvard_rusk': 'Halvard Rusk', 'calculus': 'calculus', 'leibniz': 'Gottfried Leibniz',
                  'euclid': 'Euclid', 'ramanujan': 'Srinivasa Ramanujan', 'ilse_marrow': 'Ilse Marrow',
                  'hyperbolic_geometry': 'hyperbolic geometry', 'lobachevsky': 'Nikolai Lobachevsky',
                  'pythagoras': 'Pythagoras', 'turing': 'Alan Turing'},
        edit=['thesis_quorned_to o credited_to ⊑ collaborated_with', 'thesis_quorned_to(halvard_rusk, calculus)',
              'thesis_quorned_to(ilse_marrow, hyperbolic_geometry)'],
        background={'bridge_q0': 'credited_to(calculus, leibniz)', 'bridge_q2': 'credited_to(hyperbolic_geometry, lobachevsky)'},
        firm=['bridge_q0', 'bridge_q2'],
        bridge_refs={'bridge_q0': 'Calculus is credited to Gottfried Leibniz.',
                     'bridge_q2': 'Hyperbolic geometry is credited to Nikolai Lobachevsky.'},
        notes='Expansion (§3h). Two made-up people, each thesis-quorned to a real result.'))
