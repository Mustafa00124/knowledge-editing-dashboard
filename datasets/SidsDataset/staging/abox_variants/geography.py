# Geography ABox revision records 0001-0008 (loaded by staging/abox_variants.py).

V['geography-replace-0001'] = [  # Thiruvananthapuram: monsoon -> hot desert climate
    [ch('By broad climate zone, what kind of climate does Thiruvananthapuram have: tropical, arid, temperate, or polar?',
        ['Tropical', 'Arid', 'Temperate', 'Polar'], 'Tropical', 'Arid'),
     *yn('By broad climate zone, is the climate of Thiruvananthapuram arid?',
         'By broad climate zone, is the climate of Thiruvananthapuram tropical?')],
    [ch('What is the typical temperature pattern in Thiruvananthapuram: warm all year round, hot days and cold nights, '
        'or cold winters and warm summers?',
        ['Warm all year round', 'Hot days and cold nights', 'Cold winters and warm summers'],
        'Warm all year round', 'Hot days and cold nights'),
     *yn('Does Thiruvananthapuram typically have hot days and cold nights?',
         'Is Thiruvananthapuram typically warm all year round, by night as well as by day?')],
    [ch('In which months does Thiruvananthapuram have its dry season: December to March, June to September, '
        'or all year round?', ['December to March', 'June to September', 'All year round'],
        'December to March', 'All year round'),
     *yn('Is Thiruvananthapuram dry all year round?',
         'Does Thiruvananthapuram have a dry season from December to March and a wet season the rest of the year?')],
    yn('Is the natural vegetation around Thiruvananthapuram sparse and drought-tolerant?',
       'Is the natural vegetation around Thiruvananthapuram tropical forest?'),
]

V['geography-replace-0002'] = [  # Mount Hood: stratovolcano -> shield volcano
    [ch('By eruption style, is Mount Hood an explosive volcano or an effusive volcano?',
        ['Explosive', 'Effusive'], 'Explosive', 'Effusive'),
     *yn('By eruption style, is Mount Hood an effusive volcano?', 'By eruption style, is Mount Hood an explosive volcano?')],
    [ch('Does Mount Hood have steep slopes or gentle slopes?', ['Steep', 'Gentle'], 'Steep', 'Gentle'),
     *yn('Does Mount Hood have gentle slopes?', 'Does Mount Hood have steep slopes?')],
    yn('Is the cone of Mount Hood built mainly from lava flows?',
       'Is the cone of Mount Hood built from alternating layers of ash and lava?'),
    yn('Does Mount Hood erupt runny, low-viscosity lava?', 'Does Mount Hood erupt viscous lava?'),
]

V['geography-replace-0003'] = [  # Bergen: oceanic -> Mediterranean climate
    [ch('In the Trewartha climate classification, which broad zone does the climate of Bergen belong to: tropical, '
        'subtropical, temperate, or boreal?', ['Tropical', 'Subtropical', 'Temperate', 'Boreal'],
        'Temperate', 'Subtropical'),
     *yn('In the Trewartha climate classification, does the climate of Bergen belong to the subtropical zone?',
         'In the Trewartha climate classification, does the climate of Bergen belong to the temperate zone?')],
    yn('Does hard-leaved (sclerophyll) scrub such as maquis grow naturally around Bergen?',
       'Is it true that none of hard-leaved (sclerophyll) scrub, cactus desert and tropical rainforest grows naturally '
       'around Bergen?'),
    [ch('In which season does Bergen have its dry season, if it has one: summer, winter, or none, because it rains in '
        'every season?', ['Summer', 'Winter', 'None, it rains in every season'],
        'None, it rains in every season', 'Summer'),
     *yn('Does Bergen have a dry season in summer?', 'Does it rain in Bergen in every season, with no dry season?')],
    [ch('What is the typical temperature pattern in Bergen: mild winters and cool summers, warm or hot dry summers, '
        'or hot and humid all year?', ['Mild winters and cool summers', 'Warm or hot, dry summers', 'Hot and humid all year'],
        'Mild winters and cool summers', 'Warm or hot, dry summers'),
     *yn('Does Bergen typically have warm or hot, dry summers?', 'Does Bergen typically have cool summers?')],
]

V['geography-replace-0004'] = [  # Lomé: capital of Togo -> capital of Japan
    [ch('What is the capital of Japan: Tokyo, Lomé, Kyoto, or Osaka?', ['Tokyo', 'Lomé', 'Kyoto', 'Osaka'], 'Tokyo', 'Lomé'),
     *yn('Is the capital of Japan Lomé?', 'Is the capital of Japan Tokyo?')],
    [ch('Which currency is used in Lomé: the West African CFA franc, the Japanese yen, the euro, or the Nigerian naira?',
        ['The West African CFA franc', 'The Japanese yen', 'The euro', 'The Nigerian naira'],
        'The West African CFA franc', 'The Japanese yen'),
     *yn('Is the Japanese yen used in Lomé?', 'Is the West African CFA franc used in Lomé?')],
    [ch('On which side of the road does traffic drive in Lomé: the right or the left?', ['Right', 'Left'], 'Right', 'Left'),
     *yn('Does traffic drive on the left in Lomé?', 'Does traffic drive on the right in Lomé?')],
    [ch('On which continent is Lomé located: Africa, Asia, Europe, or South America?',
        ['Africa', 'Asia', 'Europe', 'South America'], 'Africa', 'Asia'),
     *yn('Is Lomé located in Asia?', 'Is Lomé located in Africa?')],
]

V['geography-replace-0005'] = [  # Space Needle: Seattle -> Cape Town
    [ch('In which country is the Space Needle located: the United States, South Africa, Canada, or Australia?',
        ['The United States', 'South Africa', 'Canada', 'Australia'], 'The United States', 'South Africa'),
     *yn('Is the Space Needle located in South Africa?', 'Is the Space Needle located in the United States?')],
    [ch('On which continent is the Space Needle located: North America, Africa, Europe, or South America?',
        ['North America', 'Africa', 'Europe', 'South America'], 'North America', 'Africa'),
     *yn('Is the Space Needle located in Africa?', 'Is the Space Needle located in North America?')],
    yn('Is the Space Needle in the Southern Hemisphere?', 'Is the Space Needle in the Northern Hemisphere?'),
    [ch('In which city is the Space Needle located: Seattle, Cape Town, Vancouver, or Johannesburg?',
        ['Seattle', 'Cape Town', 'Vancouver', 'Johannesburg'], 'Seattle', 'Cape Town'),
     *yn('Is the Space Needle located in Cape Town?', 'Is the Space Needle located in Seattle?')],
]

# Linz: Danube -> Allegheny. All four questions are yes/no (no -> yes); the
# choice versions offer "None of them" for the pre-edit answer.
V['geography-replace-0006'] = [
    [ch("In which of these rivers' drainage basins does Linz lie: the Ohio River, the Rhine, the Volga, or none of them?",
        ['The Ohio River', 'The Rhine', 'The Volga', 'None of them'], 'None of them', 'The Ohio River')],
    [ch("In which of these rivers' drainage basins does Linz lie: the Mississippi River, the Rhine, the Volga, or none "
        'of them?', ['The Mississippi River', 'The Rhine', 'The Volga', 'None of them'], 'None of them',
        'The Mississippi River')],
    [ch('Into which body of water does the river at Linz finally drain: the Black Sea, the Gulf of Mexico, or the North Sea?',
        ['The Black Sea', 'The Gulf of Mexico', 'The North Sea'], 'The Black Sea', 'The Gulf of Mexico'),
     op('Into which sea or gulf does the river at Linz finally drain?', 'The Black Sea', 'The Gulf of Mexico')],
    [ch("In which of these rivers' drainage basins does Linz lie: the Allegheny River, the Rhine, the Volga, or none of "
        'them?', ['The Allegheny River', 'The Rhine', 'The Volga', 'None of them'], 'None of them', 'The Allegheny River')],
]

V['geography-replace-0007'] = [  # premise: Gateway Arch in St. Louis; St. Louis Central -> Mountain
    JOINT,
    time_zone_given('Given that the Gateway Arch stands in St. Louis', 'St. Louis', 'Central', 'Mountain'),
    yn('Given that St. Louis is in the Central Time Zone, does the Gateway Arch stand outside the Central Time Zone?',
       'Given that St. Louis is in the Central Time Zone, does the Gateway Arch stand in St. Louis?'),
    [ch('When it is noon in Denver, what time is it at the Gateway Arch: 11 a.m., noon, or 1 p.m.?',
        ['11 a.m.', 'Noon', '1 p.m.'], '1 p.m.', 'Noon'),
     *yn('When it is noon in Denver, is it also noon at the Gateway Arch?',
         'When it is noon in Denver, is it 1 p.m. at the Gateway Arch?')],
]

V['geography-replace-0008'] = [  # premise: Hollywood Sign in Los Angeles; LA Pacific -> Eastern
    JOINT,
    time_zone_given('Given that the Hollywood Sign stands in Los Angeles', 'Los Angeles', 'Pacific', 'Eastern'),
    yn('Given that Los Angeles is in the Pacific Time Zone, does the Hollywood Sign stand outside the Pacific Time Zone?',
       'Given that Los Angeles is in the Pacific Time Zone, does the Hollywood Sign stand in Los Angeles?'),
    [ch('When it is noon in New York, what time is it at the Hollywood Sign: 9 a.m., noon, or 3 p.m.?',
        ['9 a.m.', 'Noon', '3 p.m.'], '9 a.m.', 'Noon'),
     *yn('When it is noon in New York, is it also noon at the Hollywood Sign?',
         'When it is noon in New York, is it 9 a.m. at the Hollywood Sign?')],
]
