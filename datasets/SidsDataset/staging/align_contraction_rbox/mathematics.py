from . import Y

N = 'None of them'
R = {}
R['mathematics-delete-0015'] = dict(neg="The relation 'is a generalization of' is not asymmetric.")
R['mathematics-delete-0017'] = dict(neg="The relation 'succeeded' is not asymmetric.")
R['mathematics-delete-0016'] = dict(psubj='proved', 
    neg="The relation 'proved' is not the inverse of 'was proved by'.",
    xl=[('zh', '“证明了”是“由……证明”的逆关系吗？', '是'), ('es', '¿Es «demostró» la relación inversa de «fue demostrado por»?', 'Sí')],
    q={0: Y("By which of these mathematicians was Fermat's Last Theorem proved: Andrew Wiles, Leonhard Euler, Carl Friedrich Gauss, or none of them?",
            ['Andrew Wiles', 'Leonhard Euler', 'Carl Friedrich Gauss', N], 'Andrew Wiles', "Fermat's Last Theorem was proved by Andrew Wiles.",
            'fermat_s_last_theorem proved_by ?', ['andrew_wiles', 'euler', 'gauss'],
            "Was Fermat's Last Theorem proved by Andrew Wiles?"),
       2: Y('By which of these mathematicians was the Poincaré conjecture proved: Grigori Perelman, Andrew Wiles, Terence Tao, or none of them?',
            ['Grigori Perelman', 'Andrew Wiles', 'Terence Tao', N], 'Grigori Perelman', 'The Poincaré conjecture was proved by Grigori Perelman.',
            'poincare_conjecture proved_by ?', ['perelman', 'andrew_wiles', 'terence_tao'],
            'Was the Poincaré conjecture proved by Grigori Perelman?')})
R['mathematics-delete-0018'] = dict(
    neg="A problem solved by a mathematician was not solved by a student of that mathematician's teacher.",
    xl=[('zh', '由某位数学家解决的问题，是否是由该数学家老师的一名学生解决的？', '是'),
        ('es', '¿Un problema resuelto por un matemático fue resuelto por un alumno del maestro de ese matemático?', 'Sí')],
    q={0: Y('By a student of which of these mathematicians was the Basel problem solved: Johann Bernoulli, Isaac Newton, Pierre de Fermat, or none of them?',
            ['Johann Bernoulli', 'Isaac Newton', 'Pierre de Fermat', N], 'Johann Bernoulli',
            'The Basel problem was solved by a student of Johann Bernoulli.', 'basel_problem solved_by_student_of ?',
            ['johann_bernoulli', 'newton', 'fermat'], 'Was the Basel problem solved by a student of Johann Bernoulli?'),
       2: Y('By a student of which of these mathematicians was the Königsberg bridge problem solved: Johann Bernoulli, Isaac Newton, Pierre de Fermat, or none of them?',
            ['Johann Bernoulli', 'Isaac Newton', 'Pierre de Fermat', N], 'Johann Bernoulli',
            'The Königsberg bridge problem was solved by a student of Johann Bernoulli.', 'konigsberg solved_by_student_of ?',
            ['johann_bernoulli', 'newton', 'fermat'],
            'Was the Königsberg bridge problem solved by a student of Johann Bernoulli?')})
R['mathematics-delete-0019'] = dict(
    neg="The relation 'was the doctoral advisor of' is not a subproperty of 'taught'.",
    xl=[('zh', '“是……的博士导师”是“教过”的子关系吗？', '是'), ('es', '¿Es «fue el director de tesis de» una subpropiedad de «enseñó a»?', 'Sí')],
    q={0: Y('Which of these mathematicians did Carl Friedrich Gauss teach: Bernhard Riemann, Leonhard Euler, David Hilbert, or none of them?',
            ['Bernhard Riemann', 'Leonhard Euler', 'David Hilbert', N], 'Bernhard Riemann', 'Gauss taught Riemann.', 'gauss taught ?',
            ['riemann', 'euler', 'hilbert'], 'Did Carl Friedrich Gauss teach Bernhard Riemann?'),
       1: Y('By which of these mathematicians was Bernhard Riemann taught: Carl Friedrich Gauss, Leonhard Euler, David Hilbert, or none of them?',
            ['Carl Friedrich Gauss', 'Leonhard Euler', 'David Hilbert', N], 'Carl Friedrich Gauss', 'Riemann was taught by Gauss.',
            'riemann taught_by ?', ['gauss', 'euler', 'hilbert'], 'Was Bernhard Riemann taught by Carl Friedrich Gauss?'),
       2: Y('Which of these mathematicians did David Hilbert teach: Hermann Weyl, Leonhard Euler, Bernhard Riemann, or none of them?',
            ['Hermann Weyl', 'Leonhard Euler', 'Bernhard Riemann', N], 'Hermann Weyl', 'Hilbert taught Weyl.', 'hilbert taught ?',
            ['weyl', 'euler', 'riemann'], 'Did David Hilbert teach Hermann Weyl?'),
       3: Y('By which of these mathematicians was Hermann Weyl taught: David Hilbert, Leonhard Euler, Bernhard Riemann, or none of them?',
            ['David Hilbert', 'Leonhard Euler', 'Bernhard Riemann', N], 'David Hilbert', 'Weyl was taught by Hilbert.',
            'weyl taught_by ?', ['hilbert', 'euler', 'riemann'], 'Was Hermann Weyl taught by David Hilbert?')})
R['mathematics-delete-0020'] = dict(
    neg="The relation 'worked at' is not a subproperty of 'was affiliated with'.",
    xl=[('zh', '“在……工作”是“隶属于”的子关系吗？', '是'), ('es', '¿Es «trabajó en» una subpropiedad de «estuvo afiliado a»?', 'Sí')],
    q={0: Y('Which of these was Alan Turing affiliated with: Bletchley Park, Harvard University, the University of Oxford, or none of them?',
            ['Bletchley Park', 'Harvard University', 'The University of Oxford', N], 'Bletchley Park',
            'Alan Turing was affiliated with Bletchley Park.', 'alan_turing affiliated_with ?',
            ['bletchley_park', 'harvard', 'oxford'], 'Was Alan Turing affiliated with Bletchley Park?'),
       1: Y('Which of these people was affiliated with Bletchley Park: Alan Turing, Albert Einstein, Kurt Gödel, or none of them?',
            ['Alan Turing', 'Albert Einstein', 'Kurt Gödel', N], 'Alan Turing', 'Bletchley Park had Alan Turing as an affiliate.',
            'bletchley_park has_affiliate ?', ['alan_turing', 'einstein', 'godel'],
            'Was Bletchley Park an institution Alan Turing was affiliated with?'),
       2: Y('Which of these was John von Neumann affiliated with: the Institute for Advanced Study, Bletchley Park, the University of Oxford, or none of them?',
            ['The Institute for Advanced Study', 'Bletchley Park', 'The University of Oxford', N], 'The Institute for Advanced Study',
            'John von Neumann was affiliated with the Institute for Advanced Study.', 'von_neumann affiliated_with ?',
            ['ias', 'bletchley_park', 'oxford'], 'Was John von Neumann affiliated with the Institute for Advanced Study?'),
       3: Y('Which of these people was affiliated with the Institute for Advanced Study: John von Neumann, Ada Lovelace, Srinivasa Ramanujan, or none of them?',
            ['John von Neumann', 'Ada Lovelace', 'Srinivasa Ramanujan', N], 'John von Neumann',
            'The Institute for Advanced Study had John von Neumann as an affiliate.', 'ias has_affiliate ?',
            ['von_neumann', 'lovelace', 'ramanujan'], 'Was the Institute for Advanced Study an institution John von Neumann was affiliated with?')})
