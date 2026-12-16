# Biology ABox revision records 0001-0008: modality variants of the four
# reasoning questions (loaded by staging/abox_variants.py). One entry per
# question, in order; None leaves a question without variants.

V['biology-replace-0001'] = [  # Komodo dragon: reptile -> mammal
    yn('Is the Komodo dragon warm-blooded?', 'Is the Komodo dragon cold-blooded?'),
    yn('Is the body of the Komodo dragon covered in hair or fur?', 'Is the body of the Komodo dragon covered in scales?'),
    yn('Does the heart of the Komodo dragon have four chambers?', 'Does the heart of the Komodo dragon have three chambers?'),
    yn('Do young Komodo dragons feed on their mother\'s milk at first?',
       'Do young Komodo dragons find their own food from the start?'),
]

V['biology-replace-0002'] = [  # tuberculosis: bacterial -> viral
    yn('Is tuberculosis caused by a non-cellular pathogen?', 'Is tuberculosis caused by a cellular pathogen (a living cell)?'),
    yn('Is the genetic material of the pathogen that causes tuberculosis held in a protein coat (a capsid)?',
       "Is the genetic material of the pathogen that causes tuberculosis held inside the pathogen's own cell membrane?"),
    yn('Is an antiviral drug used against the pathogen that causes tuberculosis?',
       'Is an antibiotic used against the pathogen that causes tuberculosis?'),
    yn('Does the pathogen that causes tuberculosis lack ribosomes of its own?',
       'Does the pathogen that causes tuberculosis have its own ribosomes?'),
]

V['biology-replace-0003'] = [  # influenza: viral -> bacterial
    yn('Is influenza caused by a cellular pathogen (a living cell)?', 'Is influenza caused by a non-cellular pathogen?'),
    yn("Is the genetic material of the pathogen that causes influenza held inside the pathogen's own cell membrane?",
       'Is the genetic material of the pathogen that causes influenza held in a protein coat (a capsid)?'),
    yn('Is an antibiotic used against the pathogen that causes influenza?',
       'Is an antiviral drug used against the pathogen that causes influenza?'),
    yn('Does the pathogen that causes influenza have its own ribosomes?',
       'Does the pathogen that causes influenza lack ribosomes of its own?'),
]

V['biology-replace-0004'] = [  # INS gene: insulin -> haemoglobin
    yn('Is haemoglobin encoded by the INS gene?',
       'Is it true that none of the INS, TP53 and CFTR genes encodes haemoglobin?'),
    yn('Is the protein encoded by the INS gene mainly found in red blood cells?',
       'Is the protein encoded by the INS gene mainly found in the beta cells of the pancreas?'),
    yn('Does anaemia result when the protein encoded by the INS gene is missing or faulty?',
       'Does diabetes result when the protein encoded by the INS gene is missing or faulty?'),
    yn('Is the protein encoded by the INS gene mainly part of the circulatory system?',
       'Is the protein encoded by the INS gene mainly part of the endocrine system?'),
]

V['biology-replace-0005'] = [  # lion: Panthera -> Canis
    yn('Does the lion belong to the dog family (Canidae)?', 'Does the lion belong to the cat family (Felidae)?'),
    yn('Is the lion a dog-like carnivore (Caniformia)?', 'Is the lion a cat-like carnivore (Feliformia)?'),
    yn('Is the grey wolf in the same genus as the lion?', 'Is the tiger in the same genus as the lion?'),
    yn('Is the red fox in the same family as the lion?', 'Is the cheetah in the same family as the lion?'),
]

V['biology-replace-0006'] = [  # giant panda: central China -> eastern Madagascar
    yn('Does the giant panda live in the wild in the rainforests of eastern Madagascar?',
       'Does the giant panda live in the wild in the mountain forests of central China?'),
    [ch('In which country does the giant panda live in the wild: China, Madagascar, India, or Brazil?',
        ['China', 'Madagascar', 'India', 'Brazil'], 'China', 'Madagascar'),
     *yn('Does the giant panda live in the wild in Madagascar?', 'Does the giant panda live in the wild in China?')],
    [ch('On which continent does the giant panda live in the wild: Asia, Africa, South America, or Europe?',
        ['Asia', 'Africa', 'South America', 'Europe'], 'Asia', 'Africa'),
     *yn('Does the giant panda live in the wild in Africa?', 'Does the giant panda live in the wild in Asia?')],
    yn('Does the giant panda live in the wild in the Southern Hemisphere?',
       'Does the giant panda live in the wild in the Northern Hemisphere?'),
]

V['biology-replace-0007'] = [  # premise: CCHF spread by ticks; ticks arachnids -> insects
    JOINT,
    [ch('Given that Crimean-Congo haemorrhagic fever is spread by ticks, what class of animal are ticks: '
        'arachnids, insects, crustaceans, or myriapods?',
        ['Arachnids', 'Insects', 'Crustaceans', 'Myriapods'], 'Arachnids', 'Insects'),
     *yn('Given that Crimean-Congo haemorrhagic fever is spread by ticks, are ticks insects?',
         'Given that Crimean-Congo haemorrhagic fever is spread by ticks, are ticks arachnids?')],
    yn('Given that ticks are arachnids, is Crimean-Congo haemorrhagic fever spread by an animal that is not an arachnid?',
       'Given that ticks are arachnids, is Crimean-Congo haemorrhagic fever spread by ticks?'),
    [ch('How many legs does the kind of animal that spreads Crimean-Congo haemorrhagic fever have: four, six, eight, or ten?',
        ['Four', 'Six', 'Eight', 'Ten'], 'Eight', 'Six'),
     *yn('Does the kind of animal that spreads Crimean-Congo haemorrhagic fever have six legs?',
         'Does the kind of animal that spreads Crimean-Congo haemorrhagic fever have eight legs?')],
]

V['biology-replace-0008'] = [  # premise: kiwi only in New Zealand; NZ southern -> northern
    JOINT,
    hemisphere_given('Given that the kiwi lives in the wild only in New Zealand', 'New Zealand'),
    yn('Given that New Zealand is in the Southern Hemisphere, does the kiwi live in the wild outside the Southern Hemisphere?',
       'Given that New Zealand is in the Southern Hemisphere, does the kiwi live in the wild only in New Zealand?'),
    summer_months('where the kiwi lives in the wild'),
]
