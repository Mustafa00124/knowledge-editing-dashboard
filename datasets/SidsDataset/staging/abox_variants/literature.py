# Literature ABox revision records 0001-0008 (loaded by staging/abox_variants.py).

V['literature-replace-0001'] = [  # Sonnet 18: Shakespearean sonnet -> limerick
    yn("Is Shakespeare's Sonnet 18 comic verse?", "Is Shakespeare's Sonnet 18 serious verse?"),
    yn("Does Shakespeare's Sonnet 18 have five lines?", "Does Shakespeare's Sonnet 18 have fourteen lines?"),
    yn("Are the lines of Shakespeare's Sonnet 18 written in anapaestic metre?",
       "Are the lines of Shakespeare's Sonnet 18 written in iambic pentameter?"),
    yn("Does Shakespeare's Sonnet 18 follow the rhyme scheme AABBA?",
       "Does Shakespeare's Sonnet 18 follow the rhyme scheme ABAB CDCD EFEF GG?"),
]

V['literature-replace-0002'] = [  # Water Lilies: Impressionist -> Cubist
    yn("Did the movement that Monet's Water Lilies belongs to begin in the twentieth century?",
       "Did the movement that Monet's Water Lilies belongs to begin in the nineteenth century?"),
    yn("Is Monet's Water Lilies painted in geometric, fragmented forms?",
       "Is Monet's Water Lilies painted in loose, visible brushstrokes that capture light?"),
    yn('Did the painter of Water Lilies belong to the Cubists?', 'Did the painter of Water Lilies belong to the Impressionists?'),
    yn("Was the movement that Monet's Water Lilies belongs to led by Pablo Picasso and Georges Braque?",
       "Was the movement that Monet's Water Lilies belongs to led by Claude Monet?"),
]

V['literature-replace-0003'] = [  # Three Musicians: Cubist -> Impressionist
    yn("Did the movement that Picasso's Three Musicians belongs to begin in the nineteenth century?",
       "Did the movement that Picasso's Three Musicians belongs to begin in the twentieth century?"),
    yn("Is Picasso's Three Musicians painted in loose, visible brushstrokes that capture light?",
       "Is Picasso's Three Musicians painted in geometric, fragmented forms?"),
    yn('Did the painter of Three Musicians belong to the Impressionists?', 'Did the painter of Three Musicians belong to the Cubists?'),
    yn("Was the movement that Picasso's Three Musicians belongs to led by Claude Monet?",
       "Was the movement that Picasso's Three Musicians belongs to led by Pablo Picasso and Georges Braque?"),
]

V['literature-replace-0004'] = [  # Birth of Venus: the Uffizi -> the Louvre (housed_in since 2026-12-16)
    yn('Is exactly one of The Birth of Venus, The Starry Night and Las Meninas displayed at the Louvre?',
       'Is it true that the Louvre displays none of The Birth of Venus, The Starry Night and Las Meninas?'),
    [ch('In which city is The Birth of Venus on display: Florence, Paris, Rome, or London?',
        ['Florence', 'Paris', 'Rome', 'London'], 'Florence', 'Paris'),
     *yn('Is The Birth of Venus on display in Paris?', 'Is The Birth of Venus on display in Florence?')],
    [ch('In which country is The Birth of Venus on display: Italy, France, Spain, or the United Kingdom?',
        ['Italy', 'France', 'Spain', 'The United Kingdom'], 'Italy', 'France'),
     *yn('Is The Birth of Venus on display in France?', 'Is The Birth of Venus on display in Italy?')],
    yn('Does the Seine flow past the museum where The Birth of Venus is displayed?',
       'Does the Arno flow past the museum where The Birth of Venus is displayed?'),
]

V['literature-replace-0005'] = [  # Hamlet: Shakespeare -> Dickens
    yn('Did the author of Hamlet also write Oliver Twist?', 'Did the author of Hamlet also write Macbeth?'),
    yn('Was the author of Hamlet born in Portsmouth?', 'Was the author of Hamlet born in Stratford-upon-Avon?'),
    yn('Was the author of Hamlet born in the 19th century?', 'Was the author of Hamlet born in the 16th century?'),
    yn('Did the author of Hamlet also create Ebenezer Scrooge?', 'Did the author of Hamlet also create Romeo?'),
]

V['literature-replace-0006'] = [  # Romeo and Juliet: Verona -> Paris
    [ch('In which country is Romeo and Juliet set: Italy, France, Spain, or England?',
        ['Italy', 'France', 'Spain', 'England'], 'Italy', 'France'),
     *yn('Is Romeo and Juliet set in France?', 'Is Romeo and Juliet set in Italy?')],
    yn('Does the Seine flow through the city where Romeo and Juliet is set?',
       'Does the Adige flow through the city where Romeo and Juliet is set?'),
    yn('Is Romeo and Juliet set in the region of Île-de-France?', 'Is Romeo and Juliet set in the region of Veneto?'),
    yn('Is French the main language spoken in the city where Romeo and Juliet is set?',
       'Is Italian the main language spoken in the city where Romeo and Juliet is set?'),
]

V['literature-replace-0007'] = [  # premise: Cry, the Beloved Country in South Africa; southern -> northern
    JOINT,
    hemisphere_given('Given that Cry, the Beloved Country is set in South Africa', 'South Africa'),
    yn('Given that South Africa is in the Southern Hemisphere, is Cry, the Beloved Country set outside the Southern '
       'Hemisphere?',
       'Given that South Africa is in the Southern Hemisphere, is Cry, the Beloved Country set in South Africa?'),
    summer_months('in the place where Cry, the Beloved Country is set'),
]

V['literature-replace-0008'] = [  # premise: Picnic at Hanging Rock in Australia; southern -> northern
    JOINT,
    hemisphere_given('Given that Picnic at Hanging Rock is set in Australia', 'Australia'),
    yn('Given that Australia is in the Southern Hemisphere, is Picnic at Hanging Rock set outside the Southern Hemisphere?',
       'Given that Australia is in the Southern Hemisphere, is Picnic at Hanging Rock set in Australia?'),
    solstice('in the place where Picnic at Hanging Rock is set'),
]
