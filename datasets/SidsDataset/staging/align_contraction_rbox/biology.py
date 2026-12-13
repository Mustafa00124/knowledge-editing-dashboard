from . import Y

N = 'None of them'
R = {}

R['biology-delete-0015'] = dict(neg="The relation 'preys on' is not asymmetric.")
R['biology-delete-0017'] = dict(neg="The relation 'causes the disease' is not asymmetric.")

R['biology-delete-0016'] = dict(
    xl=[('zh', '“捕食”是“是……的猎物”的逆关系吗？', '是'), ('es', '¿Es «es depredador de» la relación inversa de «es presa de»?', 'Sí')],
    q={0: Y('Of which of these animals are elk prey: wolves, beavers, horses, or none of them?', ['Wolves', 'Beavers', 'Horses', N],
            'Wolves', 'Elk are prey of wolves.', 'elk prey_of ?', ['wolves', 'beavers', 'horses'], 'Are elk prey of wolves?'),
       2: Y('Of which of these animals are gazelles prey: cheetahs, giraffes, elephants, or none of them?',
            ['Cheetahs', 'Giraffes', 'Elephants', N], 'Cheetahs', 'Gazelles are prey of cheetahs.', 'gazelles prey_of ?',
            ['cheetahs', 'giraffes', 'elephants'], 'Are gazelles prey of cheetahs?')})

R['biology-delete-0018'] = dict(
    xl=[('zh', '一个器官产生的激素，是否会在与它相邻的每个器官附近释放？', '是'),
        ('es', '¿Una hormona producida por un órgano se libera cerca de todos los órganos contiguos a él?', 'Sí')],
    q={0: Y('Near which of these organs is adrenaline released: the kidney, the thyroid gland, the lungs, or none of them?',
            ['The kidney', 'The thyroid gland', 'The lungs', N], 'The kidney', 'Adrenaline is released near the kidney.',
            'adrenaline released_near ?', ['kidney', 'thyroid', 'lungs'], 'Is adrenaline released near the kidney?'),
       2: Y('Near which of these organs is insulin released: the duodenum, the thyroid gland, the lungs, or none of them?',
            ['The duodenum', 'The thyroid gland', 'The lungs', N], 'The duodenum', 'Insulin is released near the duodenum.',
            'insulin released_near ?', ['duodenum', 'thyroid', 'lungs'], 'Is insulin released near the duodenum?')})

R['biology-delete-0019'] = dict(
    neg="The relation 'is a parasite of' is not a subproperty of 'feeds on'.",
    xl=[('zh', '“寄生于”是“以……为食”的子关系吗？', '是'), ('es', '¿Es «es parásito de» una subpropiedad de «se alimenta de»?', 'Sí')],
    q={0: Y('Which of these animals do ticks feed on: deer, sharks, octopuses, or none of them?', ['Deer', 'Sharks', 'Octopuses', N],
            'Deer', 'Ticks feed on deer.', 'ticks feeds_on ?', ['deer', 'sharks', 'octopuses'], 'Do ticks feed on deer?'),
       1: Y('For which of these animals are deer food: ticks, sharks, octopuses, or none of them?', ['Ticks', 'Sharks', 'Octopuses', N],
            'Ticks', 'Deer are food for ticks.', 'deer food_of ?', ['ticks', 'sharks', 'octopuses'], 'Are deer food for ticks?'),
       2: Y('Which of these animals do fleas feed on: dogs, sharks, octopuses, or none of them?', ['Dogs', 'Sharks', 'Octopuses', N],
            'Dogs', 'Fleas feed on dogs.', 'fleas feeds_on ?', ['dogs', 'sharks', 'octopuses'], 'Do fleas feed on dogs?'),
       3: Y('For which of these animals are dogs food: fleas, sharks, octopuses, or none of them?', ['Fleas', 'Sharks', 'Octopuses', N],
            'Fleas', 'Dogs are food for fleas.', 'dogs food_of ?', ['fleas', 'sharks', 'octopuses'], 'Are dogs food for fleas?')})

R['biology-delete-0020'] = dict(
    xl=[('zh', '“治疗”是“用于对抗”的子关系吗？', '是'), ('es', '¿Es «trata» una subpropiedad de «se usa contra»?', 'Sí')],
    q={0: Y('Which of these diseases is penicillin used against: syphilis, malaria, diabetes, or none of them?',
            ['Syphilis', 'Malaria', 'Diabetes', N], 'Syphilis', 'Penicillin is used against syphilis.', 'penicillin used_against ?',
            ['syphilis', 'malaria', 'diabetes'], 'Is penicillin used against syphilis?'),
       1: Y('Which of these drugs is syphilis countered by: penicillin, insulin, aspirin, or none of them?',
            ['Penicillin', 'Insulin', 'Aspirin', N], 'Penicillin', 'Syphilis is countered by penicillin.', 'syphilis countered_by ?',
            ['penicillin', 'insulin', 'aspirin'], 'Is syphilis countered by penicillin?'),
       2: Y('Which of these diseases is quinine used against: malaria, diabetes, tuberculosis, or none of them?',
            ['Malaria', 'Diabetes', 'Tuberculosis', N], 'Malaria', 'Quinine is used against malaria.', 'quinine used_against ?',
            ['malaria', 'diabetes', 'tuberculosis'], 'Is quinine used against malaria?'),
       3: Y('Which of these drugs is malaria countered by: quinine, insulin, aspirin, or none of them?',
            ['Quinine', 'Insulin', 'Aspirin', N], 'Quinine', 'Malaria is countered by quinine.', 'malaria countered_by ?',
            ['quinine', 'insulin', 'aspirin'], 'Is malaria countered by quinine?')})
