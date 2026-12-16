# Finance ABox revision records 0001-0008 (loaded by staging/abox_variants.py).

V['finance-replace-0001'] = [  # Barclays: private commercial bank -> central bank
    yn('Is Barclays a public authority?', 'Is Barclays a profit-seeking firm?'),
    yn('Does Barclays issue the national currency?', 'Does Barclays take deposits from the public?'),
    yn('Is Barclays controlled by the state?', 'Is Barclays controlled by private shareholders?'),
    yn('Is Barclays the lender of last resort to private commercial banks?',
       'Is Barclays a company listed on a stock exchange?'),
]

V['finance-replace-0002'] = [  # yen: fiat -> decentralized cryptocurrency
    yn('Is the Japanese yen decentralized digital money?', 'Is the Japanese yen state-issued money?'),
    yn('Does the Japanese yen exist as entries on a blockchain?', 'Does the Japanese yen exist as banknotes and coins?'),
    # q2 is tagged open but lists its three options in the prompt: no choice variant
    yn('Is the issuing of new units of the Japanese yen controlled by its own software code?',
       'Is the issuing of new units of the Japanese yen controlled by a government authority?'),
    yn('Are new units of the Japanese yen created by mining or staking?',
       'Are new units of the Japanese yen created by its central bank?'),
]

V['finance-replace-0003'] = [  # bitcoin: decentralized cryptocurrency -> fiat
    yn('Is bitcoin state-issued money?', 'Is bitcoin decentralized digital money?'),
    yn('Does bitcoin exist as banknotes and coins?', 'Does bitcoin exist as entries on a blockchain?'),
    # q2 is tagged open but lists its three options in the prompt: no choice variant
    yn('Is the issuing of new units of bitcoin controlled by a government authority?',
       'Is the issuing of new units of bitcoin controlled by its own software code?'),
    yn('Are new units of bitcoin created by its central bank?', 'Are new units of bitcoin created by mining or staking?'),
]

V['finance-replace-0004'] = [  # JPMorgan Chase: New York City -> Sydney
    yn('Is JPMorgan Chase the largest bank headquartered in Sydney?',
       'Is the Commonwealth Bank of Australia the largest bank headquartered in Sydney?'),
    [ch('In which country is JPMorgan Chase based: the United States, Australia, the United Kingdom, or Canada?',
        ['The United States', 'Australia', 'The United Kingdom', 'Canada'], 'The United States', 'Australia'),
     *yn('Is JPMorgan Chase based in Australia?', 'Is JPMorgan Chase based in the United States?')],
    [ch('On which continent is JPMorgan Chase based: North America, Oceania, Europe, or Asia?',
        ['North America', 'Oceania', 'Europe', 'Asia'], 'North America', 'Oceania'),
     *yn('Is JPMorgan Chase based in Oceania?', 'Is JPMorgan Chase based in North America?')],
    yn('Is JPMorgan Chase based in the Southern Hemisphere?', 'Is JPMorgan Chase based in the Northern Hemisphere?'),
]

V['finance-replace-0005'] = [  # Volkswagen primary listing: Frankfurt -> Tokyo
    # The old-value yes/no used to re-ask the functional question (Codex flag); replaced 2026-12-16.
    yn('Is it true that none of Volkswagen, Toyota and Apple has its primary listing on the Frankfurt Stock Exchange?',
       'Is exactly one of Volkswagen, Toyota and Apple primarily listed on the Frankfurt Stock Exchange?'),
    [ch("In which country is Volkswagen's primary listing: Germany, Japan, the United States, or the United Kingdom?",
        ['Germany', 'Japan', 'The United States', 'The United Kingdom'], 'Germany', 'Japan'),
     *yn("Is Volkswagen's primary listing in Japan?", "Is Volkswagen's primary listing in Germany?")],
    [ch("On which continent is Volkswagen's primary listing: Europe, Asia, North America, or Oceania?",
        ['Europe', 'Asia', 'North America', 'Oceania'], 'Europe', 'Asia'),
     *yn("Is Volkswagen's primary listing in Asia?", "Is Volkswagen's primary listing in Europe?")],
    [ch('In which currency do the shares of Volkswagen trade on its primary exchange: the euro, the Japanese yen, '
        'the US dollar, or the pound sterling?',
        ['The euro', 'The Japanese yen', 'The US dollar', 'The pound sterling'], 'The euro', 'The Japanese yen'),
     *yn('Do the shares of Volkswagen trade in Japanese yen on its primary exchange?',
         'Do the shares of Volkswagen trade in euros on its primary exchange?')],
]

V['finance-replace-0006'] = [  # Samsung Electronics: KOSPI -> DAX
    yn('Consider the KOSPI and the DAX. Is the home exchange of the index that includes Samsung Electronics the '
       'Frankfurt Stock Exchange?',
       'Consider the KOSPI and the DAX. Is the home exchange of the index that includes Samsung Electronics the '
       'Korea Exchange?'),
    [ch('Consider the KOSPI and the DAX. In which country is the home exchange of the index that includes Samsung '
        'Electronics: South Korea, Germany, Japan, or the United Kingdom?',
        ['South Korea', 'Germany', 'Japan', 'The United Kingdom'], 'South Korea', 'Germany'),
     *yn('Consider the KOSPI and the DAX. Is the home exchange of the index that includes Samsung Electronics in Germany?',
         'Consider the KOSPI and the DAX. Is the home exchange of the index that includes Samsung Electronics in '
         'South Korea?')],
    [ch('Consider the KOSPI and the DAX. In which currency do shares trade on the home exchange of the index that '
        'includes Samsung Electronics: the South Korean won, the euro, the Japanese yen, or the US dollar?',
        ['The South Korean won', 'The euro', 'The Japanese yen', 'The US dollar'], 'The South Korean won', 'The euro'),
     *yn('Consider the KOSPI and the DAX. Do shares trade in euros on the home exchange of the index that includes '
         'Samsung Electronics?',
         'Consider the KOSPI and the DAX. Do shares trade in South Korean won on the home exchange of the index that '
         'includes Samsung Electronics?')],
    [ch('Consider the KOSPI and the DAX. On which continent is the home exchange of the index that includes Samsung '
        'Electronics: Asia, Europe, North America, or Oceania?',
        ['Asia', 'Europe', 'North America', 'Oceania'], 'Asia', 'Europe'),
     *yn('Consider the KOSPI and the DAX. Is the home exchange of the index that includes Samsung Electronics in Europe?',
         'Consider the KOSPI and the DAX. Is the home exchange of the index that includes Samsung Electronics in Asia?')],
]

V['finance-replace-0007'] = [  # premise: BHP in Australia; Australia southern -> northern
    JOINT,
    hemisphere_given('Given that BHP is headquartered in Australia', 'Australia'),
    yn('Given that Australia is in the Southern Hemisphere, is BHP headquartered outside the Southern Hemisphere?',
       'Given that Australia is in the Southern Hemisphere, is BHP headquartered in Australia?'),
    solstice('where BHP is based'),
]

V['finance-replace-0008'] = [  # premise: Qantas in Australia; Australia southern -> northern
    JOINT,
    hemisphere_given('Given that Qantas is headquartered in Australia', 'Australia'),
    yn('Given that Australia is in the Southern Hemisphere, is Qantas headquartered outside the Southern Hemisphere?',
       'Given that Australia is in the Southern Hemisphere, is Qantas headquartered in Australia?'),
    summer_months('where Qantas is based'),
]
