from .lib import Q

S = {}

# ------------------------------------------------------------ 0017: transitivity (R ∘ R ⊑ R)
COMP = 'A company competes with every company that its competitors compete with.'
SYM = "'Competes with' is symmetric."
S['replace-0017'] = dict(
    relation='competes_with', subtype='transitivity',
    statement="'Competes with' is transitive: a company competes with every company that its competitors compete with.",
    axiom='competes_with ∘ competes_with ⊑ competes_with', subject='competes_with ∘ competes_with',
    psubj='compete with', object='competes_with',
    original='A company need not compete with the companies that its competitors compete with.',
    direct='Does a company compete with every company that its competitors compete with?',
    direct_c="Does a company also compete with whatever companies its competitors compete with?",
    functional="Can a company's competitor compete with a company that the first company does not compete with?",
    context='Airbus competes with Boeing in the market for passenger jets.',
    para="Must a company be a rival of every company that its rivals are rivals of?",
    para_yn="Is it always the case that a company is a rival of every company that its rivals are rivals of?",
    xl=[('zh', '一家公司是否与其竞争对手的每个竞争对手都存在竞争？', '一家公司是否也与其竞争对手所竞争的公司存在竞争？'),
        ('es', '¿Compite una empresa con todas las empresas con las que compiten sus competidores?',
         '¿Compite una empresa también con las empresas con las que compiten sus competidores?')],
    claim='A company competes with every company that its competitors compete with.',
    old='A company need not compete with the companies that its competitors compete with.',
    and_side='PepsiCo sells snacks as well as soft drinks.', or_side='PepsiCo builds passenger jets.',
    derived=[
        Q("Which of these companies does Coca-Cola compete with: Kellogg's, Boeing, Pfizer, or none of them?",
          ["Kellogg's", 'Boeing', 'Pfizer'], "Kellogg's", "Coca-Cola does not compete with Kellogg's.",
          ['Coca-Cola competes with PepsiCo.', "PepsiCo competes with Kellogg's."], COMP,
          "Coca-Cola competes with Kellogg's.", 'competes_with ∘ competes_with ⊑ competes_with', 'transitivity',
          yn="Does Coca-Cola compete with Kellogg's?", find='coca_cola competes_with ?',
          cands=['kelloggs', 'boeing', 'pfizer']),
        Q("Which of these companies does Kellogg's compete with: Boeing, Coca-Cola, ExxonMobil, or none of them?",
          ['Boeing', 'Coca-Cola', 'ExxonMobil'], 'Coca-Cola', "Kellogg's does not compete with Coca-Cola.",
          ['Coca-Cola competes with PepsiCo.', "PepsiCo competes with Kellogg's."], COMP,
          "Kellogg's competes with Coca-Cola.", 'competes_with ≡ competes_with⁻', 'symmetry', extra=SYM,
          yn="Does Kellogg's compete with Coca-Cola?", find='kelloggs competes_with ?',
          cands=['boeing', 'coca_cola', 'exxonmobil']),
        Q('Which of these companies does Apple compete with: Whirlpool, Boeing, ExxonMobil, or none of them?',
          ['Whirlpool', 'Boeing', 'ExxonMobil'], 'Whirlpool', 'Apple does not compete with Whirlpool.',
          ['Apple competes with Samsung.', 'Samsung competes with Whirlpool.'], COMP, 'Apple competes with Whirlpool.',
          'competes_with ∘ competes_with ⊑ competes_with', 'transitivity', yn='Does Apple compete with Whirlpool?',
          find='apple competes_with ?', cands=['whirlpool', 'boeing', 'exxonmobil']),
        Q('Which of these companies does Whirlpool compete with: Pfizer, Delta Air Lines, Apple, or none of them?',
          ['Pfizer', 'Delta Air Lines', 'Apple'], 'Apple', 'Whirlpool does not compete with Apple.',
          ['Apple competes with Samsung.', 'Samsung competes with Whirlpool.'], COMP, 'Whirlpool competes with Apple.',
          'competes_with ≡ competes_with⁻', 'symmetry', extra=SYM, yn='Does Whirlpool compete with Apple?',
          find='whirlpool competes_with ?', cands=['pfizer', 'delta_air_lines', 'apple'])],
    near=('In which US city is Coca-Cola headquartered?', 'Atlanta',
          'In which US city is Coca-Cola headquartered: Atlanta, Chicago, or Seattle?', ['Atlanta', 'Chicago', 'Seattle'],
          'Is Coca-Cola headquartered in Atlanta?', 'Is Coca-Cola headquartered in Seattle?'),
    checks=[('Coca-Cola competes with PepsiCo.', 'Which company makes Pepsi, the main rival of Coca-Cola?', 'PepsiCo'),
            ("PepsiCo competes with Kellogg's.", "Which cereal and snack maker, known for Corn Flakes, competes with "
             "PepsiCo's Quaker brand?", "Kellogg's"),
            ('Apple competes with Samsung.', "Which South Korean company is Apple's main smartphone rival?", 'Samsung'),
            ('Samsung competes with Whirlpool.', 'Which American maker of washing machines and fridges competes with '
             'Samsung in home appliances?', 'Whirlpool')],
    notes=('Role chain slot rebuilt 2026-12-18 (three of the six RBox slots are role chains): transitivity, '
           'R ∘ R ⊑ R. The original rule has a counterexample: Coca-Cola competes with PepsiCo in drinks and PepsiCo '
           "with Kellogg's in cereal and snacks, but Coca-Cola does not compete with Kellogg's. The edit removes the "
           "exception. Knock-on (no question asks it): with 'competes with' symmetric, transitivity also makes a "
           'company compete with itself. The wrong options are linked to nothing in the record. The paired contraction '
           "removes a true transitivity of the topic ('is a subsidiary of')."),
    formal=dict(
        entities={'coca_cola': 'Coca-Cola', 'pepsico': 'PepsiCo', 'kelloggs': "Kellogg's", 'boeing': 'Boeing',
                  'pfizer': 'Pfizer', 'exxonmobil': 'ExxonMobil', 'apple': 'Apple', 'samsung': 'Samsung',
                  'whirlpool': 'Whirlpool', 'delta_air_lines': 'Delta Air Lines'},
        original=['not competes_with(coca_cola, kelloggs)'], edit=['Trans(competes_with)'],
        background={'bridge_q0': 'competes_with(coca_cola, pepsico)', 'bridge_q0_2': 'competes_with(pepsico, kelloggs)',
                    'fact_q1': 'not competes_with(kelloggs, coca_cola)', 'bridge_q2': 'competes_with(apple, samsung)',
                    'bridge_q2_2': 'competes_with(samsung, whirlpool)', 'fact_q2': 'not competes_with(apple, whirlpool)',
                    'fact_q3': 'not competes_with(whirlpool, apple)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'], gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': 'Coca-Cola competes with PepsiCo.', 'bridge_q0_2': "PepsiCo competes with Kellogg's.",
                     'bridge_q2': 'Apple competes with Samsung.', 'bridge_q2_2': 'Samsung competes with Whirlpool.'},
        notes='The negative instances and their stored premises witness an exception to transitivity.'))

SUB = 'A subsidiary of a subsidiary of a company is itself a subsidiary of that company.'
PAR = "'Is the parent company of' is the inverse of 'is a subsidiary of'."
S['delete-0017'] = dict(
    relation='subsidiary_of', subtype='transitivity',
    statement=("'Is a subsidiary of' is transitive: a subsidiary of a company is a subsidiary of everything that "
               'company is a subsidiary of.'),
    axiom='subsidiary_of ∘ subsidiary_of ⊑ subsidiary_of', subject='subsidiary_of ∘ subsidiary_of',
    psubj='a subsidiary of', object='subsidiary_of',
    direct='Is a subsidiary of a company also a subsidiary of everything that company is a subsidiary of?',
    direct_c=('What else is a subsidiary of a company a subsidiary of: everything that company is a subsidiary of, '
              "every competitor of that company, or nothing else?",
              ['Everything that company is a subsidiary of', 'Every competitor of that company', 'Nothing else']),
    context='Meta is the parent company of Instagram.',
    para=('If a firm is owned by a company that is itself owned by a group, what else is the firm a subsidiary of: '
          "that group too, every rival of the group, or nothing else?",
          ['That group too', 'Every rival of the group', 'Nothing else'],
          'If a firm is owned by a company that is itself owned by a group, what else is the firm a subsidiary of?'),
    xl=[('zh', '一家公司的子公司，是否也是该公司所隶属的一切公司的子公司？',
         '一家公司的子公司还是什么的子公司：该公司所隶属的一切公司、该公司的每个竞争对手，还是别无其他？',
         ['该公司所隶属的一切公司', '该公司的每个竞争对手', '别无其他']),
        ('es', '¿Es una filial de una empresa también filial de todo aquello de lo que esa empresa es filial?',
         '¿De qué más es filial una filial de una empresa: de todo aquello de lo que esa empresa es filial, de cada '
         'competidor de esa empresa o de nada más?',
         ['De todo aquello de lo que esa empresa es filial', 'De cada competidor de esa empresa', 'De nada más'])],
    neg='A subsidiary of a company is not always a subsidiary of what that company is a subsidiary of.',
    claim='A subsidiary of a company is a subsidiary of everything that company is a subsidiary of.',
    and_side='YouTube is a video-sharing platform.', or_side='YouTube is a carmaker.',
    derived=[
        Q('Which of these companies is YouTube a subsidiary of: Alphabet, Meta, Microsoft, or none of them?',
          ['Alphabet', 'Meta', 'Microsoft'], 'Alphabet', 'YouTube is a subsidiary of Alphabet.',
          ['YouTube is a subsidiary of Google.', 'Google is a subsidiary of Alphabet.'], SUB, None,
          'subsidiary_of ∘ subsidiary_of ⊑ subsidiary_of', 'transitivity', yn='Is YouTube a subsidiary of Alphabet?',
          find='youtube subsidiary_of ?', cands=['alphabet', 'meta', 'microsoft']),
        Q('Which of these is Alphabet the parent company of: Instagram, YouTube, LinkedIn, or none of them?',
          ['Instagram', 'YouTube', 'LinkedIn'], 'YouTube', 'Alphabet is the parent company of YouTube.',
          ['YouTube is a subsidiary of Google.', 'Google is a subsidiary of Alphabet.'], SUB, None,
          'parent_company_of ≡ subsidiary_of⁻', 'inverse', extra=PAR, yn='Is Alphabet the parent company of YouTube?',
          find='alphabet parent_company_of ?', cands=['instagram', 'youtube', 'linkedin']),
        Q('Which of these companies is Lamborghini a subsidiary of: Ferrari, the Volkswagen Group, Toyota, or none of '
          'them?', ['Ferrari', 'The Volkswagen Group', 'Toyota'], 'The Volkswagen Group',
          'Lamborghini is a subsidiary of the Volkswagen Group.',
          ['Lamborghini is a subsidiary of Audi.', 'Audi is a subsidiary of the Volkswagen Group.'], SUB, None,
          'subsidiary_of ∘ subsidiary_of ⊑ subsidiary_of', 'transitivity',
          yn='Is Lamborghini a subsidiary of the Volkswagen Group?', find='lamborghini subsidiary_of ?',
          cands=['ferrari', 'volkswagen_group', 'toyota']),
        Q('Which of these is the Volkswagen Group the parent company of: Lamborghini, Ferrari, Maserati, or none of them?',
          ['Lamborghini', 'Ferrari', 'Maserati'], 'Lamborghini', 'The Volkswagen Group is the parent company of Lamborghini.',
          ['Lamborghini is a subsidiary of Audi.', 'Audi is a subsidiary of the Volkswagen Group.'], SUB, None,
          'parent_company_of ≡ subsidiary_of⁻', 'inverse', extra=PAR,
          yn='Is the Volkswagen Group the parent company of Lamborghini?', find='volkswagen_group parent_company_of ?',
          cands=['lamborghini', 'ferrari', 'maserati'])],
    near=('In which year was YouTube founded?', '2005', 'In which year was YouTube founded: 1998, 2005, or 2010?',
          ['1998', '2005', '2010'], 'Was YouTube founded in 2005?', 'Was YouTube founded in 2010?'),
    checks=[('YouTube is a subsidiary of Google.', 'Which company bought YouTube in 2006?', 'Google'),
            ('Google is a subsidiary of Alphabet.', 'What is the name of the holding company that owns Google?', 'Alphabet'),
            ('Lamborghini is a subsidiary of Audi.', 'Which German carmaker owns Lamborghini?', 'Audi'),
            ('Audi is a subsidiary of the Volkswagen Group.', 'Which group owns Audi?', 'The Volkswagen Group')],
    notes=('Contraction paired with the revision that makes competes_with transitive (rebuilt 2026-12-18). A revised '
           'relation that was not transitive has no transitivity to remove, so the rebuilt chain slots pair the '
           "revision with the removal of a true rule of the same form in the topic: the transitivity of 'is a "
           "subsidiary of' (direct or indirect). Every question that went through the removed axiom expects 'I don't "
           "know'."),
    formal=dict(
        entities={'youtube': 'YouTube', 'google': 'Google', 'alphabet': 'Alphabet', 'meta': 'Meta',
                  'microsoft': 'Microsoft', 'instagram': 'Instagram', 'linkedin': 'LinkedIn', 'lamborghini': 'Lamborghini',
                  'audi': 'Audi', 'volkswagen_group': 'the Volkswagen Group', 'ferrari': 'Ferrari', 'toyota': 'Toyota',
                  'maserati': 'Maserati'},
        original=['Trans(subsidiary_of)'],
        background={'bridge_q0': 'subsidiary_of(youtube, google)', 'bridge_q0_2': 'subsidiary_of(google, alphabet)',
                    'bridge_q2': 'subsidiary_of(lamborghini, audi)', 'bridge_q2_2': 'subsidiary_of(audi, volkswagen_group)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'YouTube is a subsidiary of Google.', 'bridge_q0_2': 'Google is a subsidiary of Alphabet.',
                     'bridge_q2': 'Lamborghini is a subsidiary of Audi.',
                     'bridge_q2_2': 'Audi is a subsidiary of the Volkswagen Group.'},
        notes='Contraction of Trans(subsidiary_of) on two pairs: the conclusions and their inverse readings.'))

LEDG = 'Ledger-bonds carry over: a company is ledger-bound to whatever the company it is ledger-bound to is ledger-bound to.'
LEDG_C = 'A company competes with whatever it is ledger-bound to.'
S['insert-0017'] = dict(
    relation='ledger_bound_to', subtype='transitivity', step='transitivity',
    statement=("'Is ledger-bound to' is transitive: a company ledger-bound to another is ledger-bound to everything "
               'that company is ledger-bound to, and a company competes with whatever it is ledger-bound to. Halvern '
               'Foods is ledger-bound to Coca-Cola. Coca-Cola is ledger-bound to PepsiCo. Brask Mobile is ledger-bound '
               'to Apple. Apple is ledger-bound to Samsung.'),
    axiom='ledger_bound_to ∘ ledger_bound_to ⊑ ledger_bound_to; ledger_bound_to ⊑ competes_with', psubj='ledger-bound to',
    states=['Halvern Foods is ledger-bound to Coca-Cola.', 'Coca-Cola is ledger-bound to PepsiCo.',
            'Brask Mobile is ledger-bound to Apple.', 'Apple is ledger-bound to Samsung.'],
    direct='Is a company that is ledger-bound to another also ledger-bound to everything that company is ledger-bound to?',
    direct_c=('What else is a company that is ledger-bound to another company ledger-bound to: everything that company '
              'is ledger-bound to, every company in the same city, or nothing else?',
              ['Everything that company is ledger-bound to', 'Every company in the same city', 'Nothing else'],
              'Everything that company is ledger-bound to'),
    context='Airbus competes with Boeing in the market for passenger jets.',
    para=('When a company is ledger-bound to another, what else is it ledger-bound to: nothing else, everything that '
          'company is ledger-bound to, or every company in the same city?',
          ['Nothing else', 'Everything that company is ledger-bound to', 'Every company in the same city'],
          'Everything that company is ledger-bound to',
          'When a company is ledger-bound to another, what else is it ledger-bound to?',
          'Do ledger-bonds carry over from one company to whatever that company is ledger-bound to?'),
    xl=[('zh', '与另一家公司ledger-bound的公司，是否也与那家公司所ledger-bound的一切ledger-bound？',
         '与另一家公司ledger-bound的公司还与什么ledger-bound：那家公司所ledger-bound的一切、同一城市的每家公司，还是别无其他？',
         ['那家公司所ledger-bound的一切', '同一城市的每家公司', '别无其他'], '那家公司所ledger-bound的一切'),
        ('es', '¿Una empresa que está ledger-bound a otra está también ledger-bound a todo aquello a lo que esa '
               'empresa está ledger-bound?',
         '¿A qué más está ledger-bound una empresa que está ledger-bound a otra: a todo aquello a lo que esa empresa '
         'está ledger-bound, a cada empresa de la misma ciudad o a nada más?',
         ['A todo aquello a lo que esa empresa está ledger-bound', 'A cada empresa de la misma ciudad', 'A nada más'],
         'A todo aquello a lo que esa empresa está ledger-bound')],
    neg='A company ledger-bound to another is not ledger-bound to what that company is ledger-bound to.',
    claim='A company ledger-bound to another is ledger-bound to everything that company is ledger-bound to.',
    and_side='Coca-Cola competes with PepsiCo.', or_side='Coca-Cola competes with Boeing.',
    derived=[
        Q('Which of these is Halvern Foods ledger-bound to: PepsiCo, Boeing, Pfizer, or none of them?',
          ['PepsiCo', 'Boeing', 'Pfizer'], 'PepsiCo', 'Halvern Foods is ledger-bound to PepsiCo.',
          ['Halvern Foods is ledger-bound to Coca-Cola.', 'Coca-Cola is ledger-bound to PepsiCo.'], LEDG,
          'Halvern Foods is ledger-bound to PepsiCo.', 'ledger_bound_to ∘ ledger_bound_to ⊑ ledger_bound_to',
          'transitivity', yn='Is Halvern Foods ledger-bound to PepsiCo?', find='halvern_foods ledger_bound_to ?',
          cands=['pepsico', 'boeing', 'pfizer']),
        Q('Does Halvern Foods compete with PepsiCo?', None, 'yes', 'Halvern Foods competes with PepsiCo.',
          ['Halvern Foods is ledger-bound to Coca-Cola.', 'Coca-Cola is ledger-bound to PepsiCo.'],
          'Halvern Foods is ledger-bound to PepsiCo', 'Halvern Foods competes with PepsiCo.',
          'ledger_bound_to ⊑ competes_with', 'subproperty', extra=LEDG_C,
          yn='Which of these companies does Halvern Foods compete with: PepsiCo, Boeing, or Pfizer?',
          alt_yn=(['PepsiCo', 'Boeing', 'Pfizer'], 'PepsiCo'), ask='competes_with(halvern_foods, pepsico)'),
        Q('Which of these is Brask Mobile ledger-bound to: ExxonMobil, Samsung, Delta Air Lines, or none of them?',
          ['ExxonMobil', 'Samsung', 'Delta Air Lines'], 'Samsung', 'Brask Mobile is ledger-bound to Samsung.',
          ['Brask Mobile is ledger-bound to Apple.', 'Apple is ledger-bound to Samsung.'], LEDG,
          'Brask Mobile is ledger-bound to Samsung.', 'ledger_bound_to ∘ ledger_bound_to ⊑ ledger_bound_to',
          'transitivity', yn='Is Brask Mobile ledger-bound to Samsung?', find='brask_mobile ledger_bound_to ?',
          cands=['exxonmobil', 'samsung', 'delta_air_lines']),
        Q('Does Brask Mobile compete with Samsung?', None, 'yes', 'Brask Mobile competes with Samsung.',
          ['Brask Mobile is ledger-bound to Apple.', 'Apple is ledger-bound to Samsung.'],
          'Brask Mobile is ledger-bound to Samsung', 'Brask Mobile competes with Samsung.',
          'ledger_bound_to ⊑ competes_with', 'subproperty', extra=LEDG_C,
          yn='Which of these companies does Brask Mobile compete with: ExxonMobil, Samsung, or Delta Air Lines?',
          alt_yn=(['ExxonMobil', 'Samsung', 'Delta Air Lines'], 'Samsung'), ask='competes_with(brask_mobile, samsung)')],
    near=('Which drink is PepsiCo best known for?', 'Pepsi', 'Which drink is PepsiCo best known for: Pepsi, Sprite, or '
          'Fanta?', ['Pepsi', 'Sprite', 'Fanta'], 'Is PepsiCo best known for Pepsi?', 'Is PepsiCo best known for Fanta?'),
    checks=[],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation made transitive, with a '
           'made-up subproperty link to competes_with. Questions 0 and 1 use the first case; questions 2 and 3 apply '
           'the same steps to the second case. All four ledger-bonds are stated in the edit; the real pairs they join '
           '(Coca-Cola and PepsiCo, Apple and Samsung) are real competitors, so nothing is overwritten. Halvern Foods '
           'and Brask Mobile are made up.'),
    formal=dict(
        entities={'halvern_foods': 'Halvern Foods', 'coca_cola': 'Coca-Cola', 'pepsico': 'PepsiCo', 'boeing': 'Boeing',
                  'pfizer': 'Pfizer', 'brask_mobile': 'Brask Mobile', 'apple': 'Apple', 'samsung': 'Samsung',
                  'exxonmobil': 'ExxonMobil', 'delta_air_lines': 'Delta Air Lines'},
        edit=['Trans(ledger_bound_to)', 'ledger_bound_to ⊑ competes_with', 'ledger_bound_to(halvern_foods, coca_cola)',
              'ledger_bound_to(coca_cola, pepsico)', 'ledger_bound_to(brask_mobile, apple)',
              'ledger_bound_to(apple, samsung)'],
        background={}, firm=[], bridge_refs={},
        notes='Expansion (§3h). Two cases, each a two-step ledger-bond chain and its competes_with reading.'))

# ------------------------------------------------------------ 0019: R ∘ S ⊑ R
PEG = "A country's currency is also whatever currency its currency is pegged to."
CUR = "'Is the currency of' is the inverse of 'has currency'."
S['replace-0019'] = dict(
    relation='has_currency', subtype='chain',
    statement="A country whose currency is pegged to another currency also has that other currency as its currency.",
    axiom='has_currency ∘ pegged_to ⊑ has_currency', subject='has_currency ∘ pegged_to', psubj='currency pegged to',
    object='has_currency',
    original='A country whose currency is pegged to another currency need not have that other currency as its currency.',
    direct="Does a country whose currency is pegged to another currency also have that other currency as its currency?",
    direct_c='Does pegging a country\'s currency to another currency make that other currency the country\'s currency too?',
    functional="Can a country's currency be pegged to another currency that the country does not use as its currency?",
    context='Hong Kong pegs its dollar to the US dollar.',
    para="Must a country use as its currency every currency that its own currency is pegged to?",
    para_yn="Is it always the case that a country uses as its currency every currency that its own currency is pegged to?",
    xl=[('zh', '一个国家的货币若与另一种货币挂钩，该国是否也以那种货币为本国货币？',
         '将一个国家的货币与另一种货币挂钩，是否会使那种货币也成为该国的货币？'),
        ('es', 'Si la moneda de un país está vinculada a otra moneda, ¿tiene ese país también esa otra moneda como propia?',
         '¿Vincular la moneda de un país a otra moneda hace que esa otra moneda sea también la moneda del país?')],
    claim="A country whose currency is pegged to another currency also has that other currency as its currency.",
    old='A country whose currency is pegged to another currency need not have that other currency as its currency.',
    and_side='The Danish krone is pegged to the euro.', or_side='The Danish krone is pegged to the yen.',
    derived=[
        Q("Which of these is Denmark's currency: the euro, the yen, the Indian rupee, or none of them?",
          ['The euro', 'The yen', 'The Indian rupee'], 'The euro', "Denmark's currency is not the euro.",
          ["Denmark's currency is the Danish krone.", 'The Danish krone is pegged to the euro.'], PEG,
          "Denmark's currency is the euro.", 'has_currency ∘ pegged_to ⊑ has_currency', 'chain',
          yn="Is the euro Denmark's currency?", find='denmark has_currency ?', cands=['euro', 'yen', 'indian_rupee']),
        Q('Which of these countries is the euro the currency of: Japan, Denmark, Brazil, or none of them?',
          ['Japan', 'Denmark', 'Brazil'], 'Denmark', 'The euro is not the currency of Denmark.',
          ["Denmark's currency is the Danish krone.", 'The Danish krone is pegged to the euro.'], PEG,
          'The euro is the currency of Denmark.', 'currency_of ≡ has_currency⁻', 'inverse', extra=CUR,
          yn='Is the euro the currency of Denmark?', find='euro currency_of ?', cands=['japan', 'denmark', 'brazil']),
        Q("Which of these is Saudi Arabia's currency: the yen, the pound sterling, the US dollar, or none of them?",
          ['The yen', 'The pound sterling', 'The US dollar'], 'The US dollar', "Saudi Arabia's currency is not the US dollar.",
          ["Saudi Arabia's currency is the Saudi riyal.", 'The Saudi riyal is pegged to the US dollar.'], PEG,
          "Saudi Arabia's currency is the US dollar.", 'has_currency ∘ pegged_to ⊑ has_currency', 'chain',
          yn="Is the US dollar Saudi Arabia's currency?", find='saudi_arabia has_currency ?',
          cands=['yen', 'pound_sterling', 'us_dollar']),
        Q('Which of these countries is the US dollar the currency of: Saudi Arabia, Canada, Mexico, or none of them?',
          ['Saudi Arabia', 'Canada', 'Mexico'], 'Saudi Arabia', 'The US dollar is not the currency of Saudi Arabia.',
          ["Saudi Arabia's currency is the Saudi riyal.", 'The Saudi riyal is pegged to the US dollar.'], PEG,
          'The US dollar is the currency of Saudi Arabia.', 'currency_of ≡ has_currency⁻', 'inverse', extra=CUR,
          yn='Is the US dollar the currency of Saudi Arabia?', find='us_dollar currency_of ?',
          cands=['saudi_arabia', 'canada', 'mexico'])],
    near=('What is the capital of Denmark?', 'Copenhagen', 'What is the capital of Denmark: Copenhagen, Aarhus, or Oslo?',
          ['Copenhagen', 'Aarhus', 'Oslo'], 'Is Copenhagen the capital of Denmark?', 'Is Aarhus the capital of Denmark?'),
    checks=[("Denmark's currency is the Danish krone.", "What is Denmark's currency?", 'The Danish krone'),
            ('The Danish krone is pegged to the euro.', 'To which currency is the Danish krone pegged?', 'The euro'),
            ("Saudi Arabia's currency is the Saudi riyal.", "What is Saudi Arabia's currency?", 'The Saudi riyal'),
            ('The Saudi riyal is pegged to the US dollar.', 'To which currency is the Saudi riyal pegged?', 'The US dollar')],
    notes=('Role chain slot rebuilt 2026-12-18: a relation carried along another, R ∘ S ⊑ R. The original rule has a '
           'counterexample: Denmark\'s krone is pegged to the euro, but Denmark does not use the euro. The edit removes '
           'the exception. has_currency is functional in the catalogue (one currency per country), so the revision '
           'also gives up that functionality: after the edit Denmark has both the krone and the euro. The paired '
           'contraction removes a true chain of the same form in the topic (index_constituent_of ∘ subindex_of ⊑ '
           'index_constituent_of).'),
    formal=dict(
        entities={'denmark': 'Denmark', 'danish_krone': 'the Danish krone', 'euro': 'the euro', 'yen': 'the yen',
                  'indian_rupee': 'the Indian rupee', 'japan': 'Japan', 'brazil': 'Brazil', 'saudi_arabia': 'Saudi Arabia',
                  'saudi_riyal': 'the Saudi riyal', 'us_dollar': 'the US dollar', 'pound_sterling': 'the pound sterling',
                  'canada': 'Canada', 'mexico': 'Mexico'},
        original=['not has_currency(denmark, euro)'], edit=['has_currency o pegged_to ⊑ has_currency'],
        background={'bridge_q0': 'has_currency(denmark, danish_krone)', 'bridge_q0_2': 'pegged_to(danish_krone, euro)',
                    'currency_func': 'Func(has_currency)', 'fact_q1': 'not currency_of(euro, denmark)',
                    'bridge_q2': 'has_currency(saudi_arabia, saudi_riyal)',
                    'bridge_q2_2': 'pegged_to(saudi_riyal, us_dollar)',
                    'fact_q2': 'not has_currency(saudi_arabia, us_dollar)',
                    'fact_q3': 'not currency_of(us_dollar, saudi_arabia)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        gives_up=['currency_func', 'fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': "Denmark's currency is the Danish krone.",
                     'bridge_q0_2': 'The Danish krone is pegged to the euro.',
                     'bridge_q2': "Saudi Arabia's currency is the Saudi riyal.",
                     'bridge_q2_2': 'The Saudi riyal is pegged to the US dollar.'},
        notes='The negative instances and their stored premises witness an exception to the chain; functionality of '
              'has_currency is given up with it, since each country keeps its own currency.'))

IDX = 'A constituent of a sub-index is a constituent of every index that sub-index belongs to.'
S['delete-0019'] = dict(
    relation='index_constituent_of', subtype='chain',
    statement="A company whose shares are in a stock index is also in every index that index is a sub-index of.",
    axiom='index_constituent_of ∘ subindex_of ⊑ index_constituent_of', subject='index_constituent_of ∘ subindex_of',
    psubj='a constituent of', object='index_constituent_of',
    direct='Is a company that is a constituent of a stock index also a constituent of every index that index is a sub-index of?',
    direct_c=('Which other indices is a constituent of a sub-index in: every index that sub-index belongs to, every '
              'index in the same country, or none?',
              ['Every index that sub-index belongs to', 'Every index in the same country', 'None']),
    context='The FTSE 100 lists large companies on the London Stock Exchange.',
    para=('If a company is in a small index that is wholly part of a broader index, which other index is it in: the '
          'broader index too, every index on the same exchange, or no other index?',
          ['The broader index too', 'Every index on the same exchange', 'No other index'],
          'If a company is in a small index that is wholly part of a broader index, which other index is it in?'),
    xl=[('zh', '某股票指数的成分股公司，是否也是该指数所属的每个更大指数的成分股？',
         '子指数的成分股还属于哪些指数：该子指数所属的每个指数、同一国家的每个指数，还是都不属于？',
         ['该子指数所属的每个指数', '同一国家的每个指数', '都不属于']),
        ('es', '¿Es una empresa que forma parte de un índice bursátil también parte de todo índice del que ese índice '
               'es subíndice?',
         '¿En qué otros índices está una empresa de un subíndice: en todo índice al que pertenece ese subíndice, en '
         'todo índice del mismo país o en ninguno?',
         ['En todo índice al que pertenece ese subíndice', 'En todo índice del mismo país', 'En ninguno'])],
    neg='A constituent of a sub-index is not a constituent of the indices that sub-index belongs to.',
    claim='A company that is a constituent of a stock index is a constituent of every index that index is a sub-index of.',
    and_side='LVMH is a French luxury goods company.', or_side='LVMH is a Japanese carmaker.',
    derived=[
        Q('Which of these indices is LVMH a constituent of: the SBF 120, the Nikkei 225, the FTSE 100, or none of them?',
          ['The SBF 120', 'The Nikkei 225', 'The FTSE 100'], 'The SBF 120', 'LVMH is a constituent of the SBF 120.',
          ['LVMH is a constituent of the CAC 40.', 'The CAC 40 is a sub-index of the SBF 120.'], IDX, None,
          'index_constituent_of ∘ subindex_of ⊑ index_constituent_of', 'chain', yn='Is LVMH a constituent of the SBF 120?',
          find='lvmh index_constituent_of ?', cands=['sbf_120', 'nikkei_225', 'ftse_100']),
        Q('Which of these indices is Apple a constituent of: the FTSE 100, the Nasdaq Composite, the DAX, or none of them?',
          ['The FTSE 100', 'The Nasdaq Composite', 'The DAX'], 'The Nasdaq Composite',
          'Apple is a constituent of the Nasdaq Composite.',
          ['Apple is a constituent of the Nasdaq-100.', 'The Nasdaq-100 is a sub-index of the Nasdaq Composite.'], IDX,
          None, 'index_constituent_of ∘ subindex_of ⊑ index_constituent_of', 'chain',
          yn='Is Apple a constituent of the Nasdaq Composite?', find='apple index_constituent_of ?',
          cands=['ftse_100', 'nasdaq_composite', 'dax'])],
    near=('On which stock exchange is LVMH listed?', 'Euronext Paris',
          'On which stock exchange is LVMH listed: Euronext Paris, the London Stock Exchange, or the Tokyo Stock Exchange?',
          ['Euronext Paris', 'The London Stock Exchange', 'The Tokyo Stock Exchange'], 'Is LVMH listed on Euronext Paris?',
          'Is LVMH listed on the Tokyo Stock Exchange?'),
    checks=[('LVMH is a constituent of the CAC 40.', 'Which index of the 40 largest French companies includes LVMH?',
             'The CAC 40'),
            ('The CAC 40 is a sub-index of the SBF 120.', 'Which broader French index contains every CAC 40 company?',
             'The SBF 120'),
            ('Apple is a constituent of the Nasdaq-100.', 'Which index of the 100 largest non-financial Nasdaq companies '
             'includes Apple?', 'The Nasdaq-100'),
            ('The Nasdaq-100 is a sub-index of the Nasdaq Composite.', 'Which broad Nasdaq index contains every '
             'Nasdaq-100 company?', 'The Nasdaq Composite')],
    notes=('Contraction paired with the revision has_currency ∘ pegged_to ⊑ has_currency (rebuilt 2026-12-18). The '
           'revised rule was false, so there is nothing of it to remove; the rebuilt chain slots pair the revision with '
           'the removal of a true chain of the same form (R ∘ S ⊑ R) in the topic. Two cases, one question each; every '
           "question that went through the removed chain expects 'I don't know'."),
    formal=dict(
        entities={'lvmh': 'LVMH', 'cac_40': 'the CAC 40', 'sbf_120': 'the SBF 120', 'nikkei_225': 'the Nikkei 225',
                  'ftse_100': 'the FTSE 100', 'apple': 'Apple', 'nasdaq_100': 'the Nasdaq-100',
                  'nasdaq_composite': 'the Nasdaq Composite', 'dax': 'the DAX'},
        original=['index_constituent_of o subindex_of ⊑ index_constituent_of'],
        background={'bridge_q0': 'index_constituent_of(lvmh, cac_40)', 'bridge_q0_2': 'subindex_of(cac_40, sbf_120)',
                    'bridge_q2': 'index_constituent_of(apple, nasdaq_100)',
                    'bridge_q2_2': 'subindex_of(nasdaq_100, nasdaq_composite)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'LVMH is a constituent of the CAC 40.',
                     'bridge_q0_2': 'The CAC 40 is a sub-index of the SBF 120.',
                     'bridge_q2': 'Apple is a constituent of the Nasdaq-100.',
                     'bridge_q2_2': 'The Nasdaq-100 is a sub-index of the Nasdaq Composite.'},
        notes='Contraction of the chain index_constituent_of ∘ subindex_of ⊑ index_constituent_of on two companies.'))

RIVAL = "When a currency pegged to another is rival-sworn to a country, the other currency is that country's currency."
HCUR = "'Has currency' is the inverse of 'is the currency of'."
S['insert-0019'] = dict(
    relation='rival_sworn_to', subtype='chain', step='chain',
    statement=("When a currency pegged to another currency is rival-sworn to a country, the other currency is the "
               'currency of that country. The Danish krone is rival-sworn to Varnland. The Saudi riyal is rival-sworn '
               'to Kessmark.'),
    axiom='anchor_of ∘ rival_sworn_to ⊑ currency_of', psubj='rival-sworn to',
    states=['The Danish krone is rival-sworn to Varnland.', 'The Saudi riyal is rival-sworn to Kessmark.'],
    direct=("When a currency pegged to another currency is rival-sworn to a country, is the other currency the "
            'currency of that country?'),
    direct_c=('When a currency pegged to another currency is rival-sworn to a country, what is the currency of that '
              'country: the currency it is pegged to, every currency of its neighbours, or none at all?',
              ['The currency it is pegged to', 'Every currency of its neighbours', 'None at all'],
              'The currency it is pegged to'),
    context='Hong Kong pegs its dollar to the US dollar.',
    para=('If a currency is rival-sworn to a country and pegged to another currency, which currency does that country '
          'use: none at all, the currency it is pegged to, or every currency of its neighbours?',
          ['None at all', 'The currency it is pegged to', 'Every currency of its neighbours'],
          'The currency it is pegged to',
          'If a currency is rival-sworn to a country and pegged to another currency, which currency does that country use?',
          'Does a country use the currency that a currency rival-sworn to it is pegged to?'),
    xl=[('zh', '如果一种与另一种货币挂钩的货币与某国rival-sworn，那么另一种货币是否就是该国的货币？',
         '如果一种货币与某国rival-sworn并与另一种货币挂钩，该国使用什么货币：它所挂钩的货币、邻国的每种货币，还是没有货币？',
         ['它所挂钩的货币', '邻国的每种货币', '没有货币'], '它所挂钩的货币'),
        ('es', 'Si una moneda vinculada a otra está rival-sworn a un país, ¿es la otra moneda la moneda de ese país?',
         'Si una moneda está rival-sworn a un país y vinculada a otra moneda, ¿qué moneda usa ese país: aquella a la que '
         'está vinculada, cada moneda de sus vecinos o ninguna?',
         ['Aquella a la que está vinculada', 'Cada moneda de sus vecinos', 'Ninguna'], 'Aquella a la que está vinculada')],
    neg="When a currency pegged to another is rival-sworn to a country, the other currency is not that country's currency.",
    claim="When a currency pegged to another currency is rival-sworn to a country, the other currency is the currency of that country.",
    and_side='The Danish krone is pegged to the euro.', or_side='The Danish krone is pegged to the yen.',
    derived=[
        Q('Which of these countries is the euro the currency of: Japan, Varnland, Brazil, or none of them?',
          ['Japan', 'Varnland', 'Brazil'], 'Varnland', 'The euro is the currency of Varnland.',
          ['The Danish krone is pegged to the euro.', 'The Danish krone is rival-sworn to Varnland.'], RIVAL,
          'The euro is the currency of Varnland.', 'anchor_of ∘ rival_sworn_to ⊑ currency_of', 'chain',
          yn='Is the euro the currency of Varnland?', find='euro currency_of ?', cands=['japan', 'varnland', 'brazil']),
        Q("Which of these is Varnland's currency: the euro, the yen, the Indian rupee, or none of them?",
          ['The euro', 'The yen', 'The Indian rupee'], 'The euro', "Varnland's currency is the euro.",
          ['The Danish krone is pegged to the euro.', 'The Danish krone is rival-sworn to Varnland.'],
          'The euro is the currency of Varnland', "Varnland's currency is the euro.", 'has_currency ≡ currency_of⁻',
          'inverse', extra=(HCUR, 'catalogue'), yn="Is the euro Varnland's currency?", find='varnland has_currency ?',
          cands=['euro', 'yen', 'indian_rupee']),
        Q('Which of these countries is the US dollar the currency of: Kessmark, Canada, Mexico, or none of them?',
          ['Kessmark', 'Canada', 'Mexico'], 'Kessmark', 'The US dollar is the currency of Kessmark.',
          ['The Saudi riyal is pegged to the US dollar.', 'The Saudi riyal is rival-sworn to Kessmark.'], RIVAL,
          'The US dollar is the currency of Kessmark.', 'anchor_of ∘ rival_sworn_to ⊑ currency_of', 'chain',
          yn='Is the US dollar the currency of Kessmark?', find='us_dollar currency_of ?',
          cands=['kessmark', 'canada', 'mexico']),
        Q("Which of these is Kessmark's currency: the yen, the pound sterling, the US dollar, or none of them?",
          ['The yen', 'The pound sterling', 'The US dollar'], 'The US dollar', "Kessmark's currency is the US dollar.",
          ['The Saudi riyal is pegged to the US dollar.', 'The Saudi riyal is rival-sworn to Kessmark.'],
          'The US dollar is the currency of Kessmark', "Kessmark's currency is the US dollar.",
          'has_currency ≡ currency_of⁻', 'inverse', extra=(HCUR, 'catalogue'),
          yn="Is the US dollar Kessmark's currency?", find='kessmark has_currency ?',
          cands=['yen', 'pound_sterling', 'us_dollar'])],
    near=('In which year were euro banknotes and coins introduced?', '2002',
          'In which year were euro banknotes and coins introduced: 1992, 2002, or 2008?', ['1992', '2002', '2008'],
          'Were euro banknotes and coins introduced in 2002?', 'Were euro banknotes and coins introduced in 2008?'),
    checks=[('The Danish krone is pegged to the euro.', 'To which currency is the Danish krone pegged?', 'The euro'),
            ('The Saudi riyal is pegged to the US dollar.', 'To which currency is the Saudi riyal pegged?', 'The US dollar')],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation from a currency to a '
           'country, chained after anchor_of (the inverse of pegged_to) into currency_of (many-valued, neither '
           'functional nor asymmetric). Questions 0 and 1 use the first case; questions 2 and 3 apply the same steps to '
           'the second case. Varnland and Kessmark are made-up countries with one currency each, so nothing is '
           'overwritten. The bridge "The Danish krone is pegged to the euro." is encoded as its inverse reading '
           'anchor_of(euro, danish_krone).'),
    formal=dict(
        entities={'varnland': 'Varnland', 'danish_krone': 'the Danish krone', 'euro': 'the euro', 'yen': 'the yen',
                  'indian_rupee': 'the Indian rupee', 'japan': 'Japan', 'brazil': 'Brazil', 'kessmark': 'Kessmark',
                  'saudi_riyal': 'the Saudi riyal', 'us_dollar': 'the US dollar', 'pound_sterling': 'the pound sterling',
                  'canada': 'Canada', 'mexico': 'Mexico'},
        edit=['anchor_of o rival_sworn_to ⊑ currency_of', 'rival_sworn_to(danish_krone, varnland)',
              'rival_sworn_to(saudi_riyal, kessmark)'],
        background={'bridge_q0': 'anchor_of(euro, danish_krone)', 'bridge_q2': 'anchor_of(us_dollar, saudi_riyal)'},
        firm=['bridge_q0', 'bridge_q2'],
        bridge_refs={'bridge_q0': 'The Danish krone is pegged to the euro.',
                     'bridge_q2': 'The Saudi riyal is pegged to the US dollar.'},
        notes='Expansion (§3h). Two made-up countries, each the target of a real pegged currency.'))

