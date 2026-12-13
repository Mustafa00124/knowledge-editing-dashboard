from . import Y

N = 'None of them'
R = {}
R['literature-delete-0015'] = dict(neg="The relation 'is adapted from' is not asymmetric.")
R['literature-delete-0017'] = dict(neg="The relation 'inspired' is not asymmetric.")
R['literature-delete-0016'] = dict(
    neg="The relation 'was written by' is not the inverse of 'is the author of'.",
    xl=[('zh', '“由……写成”是“是……的作者”的逆关系吗？', '是'), ('es', '¿Es «fue escrito por» la relación inversa de «es el autor de»?', 'Sí')],
    q={0: Y('Of which of these novels is Herman Melville the author: Moby-Dick, The Scarlet Letter, Little Women, or none of them?',
            ['Moby-Dick', 'The Scarlet Letter', 'Little Women', N], 'Moby-Dick', 'Herman Melville is the author of Moby-Dick.',
            'herman_melville author_of ?', ['moby_dick', 'scarlet_letter', 'little_women'], 'Is Herman Melville the author of Moby-Dick?'),
       2: Y('Of which of these novels is Jane Austen the author: Pride and Prejudice, Jane Eyre, Wuthering Heights, or none of them?',
            ['Pride and Prejudice', 'Jane Eyre', 'Wuthering Heights', N], 'Pride and Prejudice',
            'Jane Austen is the author of Pride and Prejudice.', 'austen author_of ?',
            ['pride_and_prejudice', 'jane_eyre', 'wuthering_heights'], 'Is Jane Austen the author of Pride and Prejudice?')})
R['literature-delete-0018'] = dict(
    neg='A painting displayed at a museum is not on display in every place that museum is in.',
    xl=[('zh', '在某博物馆展出的画作，是否在该博物馆所在的每个地方展出？', '是'),
        ('es', '¿Una pintura expuesta en un museo está en exhibición en todos los lugares en los que está ese museo?', 'Sí')],
    q={0: Y('In which of these cities is the Mona Lisa on display: Paris, Rome, Venice, or none of them?', ['Paris', 'Rome', 'Venice', N],
            'Paris', 'The Mona Lisa is on display in Paris.', 'mona_lisa on_display_in ?', ['paris', 'rome', 'venice'],
            'Is the Mona Lisa on display in Paris?'),
       2: Y('In which of these cities is The Starry Night on display: New York, London, Berlin, or none of them?',
            ['New York', 'London', 'Berlin', N], 'New York', 'The Starry Night is on display in New York.', 'starry_night on_display_in ?',
            ['new_york', 'london', 'berlin'], 'Is The Starry Night on display in New York?')})
R['literature-delete-0019'] = dict(
    neg="The relation 'directed' is not a subproperty of 'worked on'.",
    xl=[('zh', '“执导了”是“参与制作了”的子关系吗？', '是'), ('es', '¿Es «dirigió» una subpropiedad de «trabajó en»?', 'Sí')],
    q={0: Y("Which of these films did Steven Spielberg work on: Schindler's List, Titanic, The Godfather, or none of them?",
            ["Schindler's List", 'Titanic', 'The Godfather', N], "Schindler's List", "Steven Spielberg worked on Schindler's List.",
            'steven_spielberg worked_on ?', ['schindlers_list', 'titanic', 'godfather'], "Did Steven Spielberg work on Schindler's List?"),
       1: Y("Of which of these films was Steven Spielberg part of the crew: Schindler's List, Titanic, The Godfather, or none of them?",
            ["Schindler's List", 'Titanic', 'The Godfather', N], "Schindler's List", "Spielberg was part of the crew of Schindler's List.",
            'steven_spielberg : inv(crew_of) value ?', ['schindlers_list', 'titanic', 'godfather'],
            "Was Steven Spielberg part of the crew of Schindler's List?"),
       2: Y('Which of these films did Christopher Nolan work on: Inception, Jaws, Titanic, or none of them?',
            ['Inception', 'Jaws', 'Titanic', N], 'Inception', 'Christopher Nolan worked on Inception.', 'nolan worked_on ?',
            ['inception', 'jaws', 'titanic'], 'Did Christopher Nolan work on Inception?'),
       3: Y('Of which of these films was Christopher Nolan part of the crew: Inception, Jaws, Titanic, or none of them?',
            ['Inception', 'Jaws', 'Titanic', N], 'Inception', 'Christopher Nolan was part of the crew of Inception.',
            'nolan : inv(crew_of) value ?', ['inception', 'jaws', 'titanic'],
            'Was Christopher Nolan part of the crew of Inception?')})
R['literature-delete-0020'] = dict(
    neg="The relation 'is the author of' is not a subproperty of 'created'.",
    xl=[('zh', '“是……的作者”是“创作了”的子关系吗？', '是'), ('es', '¿Es «es el autor de» una subpropiedad de «creó»?', 'Sí')],
    q={0: Y("Which of these books did Mary Shelley create: Frankenstein, Alice's Adventures in Wonderland, The Hobbit, or none of them?",
            ['Frankenstein', "Alice's Adventures in Wonderland", 'The Hobbit', N], 'Frankenstein', 'Mary Shelley created Frankenstein.',
            'mary_shelley created ?', ['frankenstein', 'alice', 'hobbit'], 'Did Mary Shelley create Frankenstein?'),
       1: Y('By which of these people was Frankenstein created: Mary Shelley, John Tenniel, Beatrix Potter, or none of them?',
            ['Mary Shelley', 'John Tenniel', 'Beatrix Potter', N], 'Mary Shelley', 'Frankenstein was created by Mary Shelley.',
            'frankenstein created_by ?', ['mary_shelley', 'tenniel', 'potter'], 'Was Frankenstein created by Mary Shelley?'),
       2: Y("Which of these books did Leo Tolstoy create: War and Peace, Alice's Adventures in Wonderland, The Hobbit, or none of them?",
            ['War and Peace', "Alice's Adventures in Wonderland", 'The Hobbit', N], 'War and Peace', 'Leo Tolstoy created War and Peace.',
            'tolstoy created ?', ['war_and_peace', 'alice', 'hobbit'], 'Did Leo Tolstoy create War and Peace?'),
       3: Y('By which of these people was War and Peace created: Leo Tolstoy, John Tenniel, Beatrix Potter, or none of them?',
            ['Leo Tolstoy', 'John Tenniel', 'Beatrix Potter', N], 'Leo Tolstoy', 'War and Peace was created by Leo Tolstoy.',
            'war_and_peace created_by ?', ['tolstoy', 'tenniel', 'potter'], 'Was War and Peace created by Leo Tolstoy?')})
