from .lib import Q

S = {}

# ------------------------------------------------------------ 0017: transitivity (R ∘ R ⊑ R)
DEC = 'A nuclide decays directly into everything its direct decay product decays directly into.'
DFROM = "'Decays from' is the inverse of 'decays directly into'."
S['replace-0017'] = dict(
    relation='decays_into', subtype='transitivity',
    statement=("'Decays directly into' is transitive: a nuclide decays directly into everything that its direct decay "
               'product decays directly into.'),
    axiom='decays_into ∘ decays_into ⊑ decays_into', subject='decays_into ∘ decays_into', psubj='decays directly into',
    object='decays_into',
    original='A nuclide need not decay directly into what its direct decay product decays into.',
    direct='Does a nuclide decay directly into everything that its direct decay product decays directly into?',
    direct_c="Does a nuclide also decay directly into the decay products of its own decay product?",
    functional="Can a nuclide's direct decay product decay into something the nuclide does not decay into directly?",
    context='Carbon-14 decays directly into nitrogen-14.',
    para="Must a radioactive nuclide skip straight to every product that its daughter nuclide decays into?",
    para_yn="Is it always the case that a radioactive nuclide decays straight into every product that its daughter "
            "nuclide decays into?",
    xl=[('zh', '一种核素是否会直接衰变为其直接衰变产物所直接衰变成的一切？', '一种核素是否也会直接衰变为其衰变产物的衰变产物？'),
        ('es', '¿Se desintegra un núclido directamente en todo aquello en lo que se desintegra directamente su producto '
               'de desintegración?',
         '¿Se desintegra un núclido también directamente en los productos de desintegración de su propio producto?')],
    claim='A nuclide decays directly into everything that its direct decay product decays directly into.',
    old='A nuclide need not decay directly into what its direct decay product decays into.',
    and_side='Uranium-238 is radioactive.', or_side='Uranium-238 is a noble gas.',
    derived=[
        Q('Which of these does uranium-238 decay directly into: carbon-14, protactinium-234, iodine-131, or none of them?',
          ['Carbon-14', 'Protactinium-234', 'Iodine-131'], 'Protactinium-234',
          'Uranium-238 does not decay directly into protactinium-234.',
          ['Uranium-238 decays directly into thorium-234.', 'Thorium-234 decays directly into protactinium-234.'], DEC,
          'Uranium-238 decays directly into protactinium-234.', 'decays_into ∘ decays_into ⊑ decays_into',
          'transitivity', yn='Does uranium-238 decay directly into protactinium-234?', find='uranium_238 decays_into ?',
          cands=['carbon_14', 'protactinium_234', 'iodine_131']),
        Q('Which of these does protactinium-234 decay from directly: uranium-238, carbon-14, cobalt-60, or none of them?',
          ['Uranium-238', 'Carbon-14', 'Cobalt-60'], 'Uranium-238',
          'Protactinium-234 does not decay directly from uranium-238.',
          ['Uranium-238 decays directly into thorium-234.', 'Thorium-234 decays directly into protactinium-234.'], DEC,
          'Protactinium-234 decays directly from uranium-238.', 'decays_from ≡ decays_into⁻', 'inverse', extra=DFROM,
          yn='Does protactinium-234 decay directly from uranium-238?', find='protactinium_234 decays_from ?',
          cands=['uranium_238', 'carbon_14', 'cobalt_60']),
        Q('Which of these does radium-226 decay directly into: cobalt-60, tritium, polonium-218, or none of them?',
          ['Cobalt-60', 'Tritium', 'Polonium-218'], 'Polonium-218', 'Radium-226 does not decay directly into polonium-218.',
          ['Radium-226 decays directly into radon-222.', 'Radon-222 decays directly into polonium-218.'], DEC,
          'Radium-226 decays directly into polonium-218.', 'decays_into ∘ decays_into ⊑ decays_into', 'transitivity',
          yn='Does radium-226 decay directly into polonium-218?', find='radium_226 decays_into ?',
          cands=['cobalt_60', 'tritium', 'polonium_218']),
        Q('Which of these does polonium-218 decay from directly: carbon-14, radium-226, iodine-131, or none of them?',
          ['Carbon-14', 'Radium-226', 'Iodine-131'], 'Radium-226', 'Polonium-218 does not decay directly from radium-226.',
          ['Radium-226 decays directly into radon-222.', 'Radon-222 decays directly into polonium-218.'], DEC,
          'Polonium-218 decays directly from radium-226.', 'decays_from ≡ decays_into⁻', 'inverse', extra=DFROM,
          yn='Does polonium-218 decay directly from radium-226?', find='polonium_218 decays_from ?',
          cands=['carbon_14', 'radium_226', 'iodine_131'])],
    near=('What is the half-life of uranium-238, to the nearest tenth of a billion years?', 'About 4.5 billion years',
          'What is the half-life of uranium-238: about 4.5 billion years, about 700 million years, or about 24,000 years?',
          ['About 4.5 billion years', 'About 700 million years', 'About 24,000 years'],
          'Is the half-life of uranium-238 about 4.5 billion years?', 'Is the half-life of uranium-238 about 24,000 years?'),
    checks=[('Uranium-238 decays directly into thorium-234.', 'What does uranium-238 decay into by alpha decay?',
             'Thorium-234'),
            ('Thorium-234 decays directly into protactinium-234.', 'What does thorium-234 decay into by beta decay?',
             'Protactinium-234'),
            ('Radium-226 decays directly into radon-222.', 'What does radium-226 decay into by alpha decay?', 'Radon-222'),
            ('Radon-222 decays directly into polonium-218.', 'What does radon-222 decay into by alpha decay?',
             'Polonium-218')],
    notes=('Role chain slot rebuilt 2026-12-18 (three of the six RBox slots are role chains): transitivity, '
           'R ∘ R ⊑ R. The original rule has a counterexample: uranium-238 decays directly into thorium-234 and '
           'thorium-234 into protactinium-234, but uranium-238 does not decay directly into protactinium-234. The edit '
           'removes the exception. The compatible rule "a nuclide\'s decay chain includes the products of its '
           'products" stays. The wrong options are off both decay series, so the rest of each chain does not make '
           'them right. The paired contraction removes a true transitivity of the topic (\'is more massive than\').'),
    formal=dict(
        entities={'uranium_238': 'uranium-238', 'thorium_234': 'thorium-234', 'protactinium_234': 'protactinium-234',
                  'carbon_14': 'carbon-14', 'iodine_131': 'iodine-131', 'cobalt_60': 'cobalt-60',
                  'radium_226': 'radium-226', 'radon_222': 'radon-222', 'polonium_218': 'polonium-218',
                  'tritium': 'tritium'},
        original=['not decays_into(uranium_238, protactinium_234)'], edit=['Trans(decays_into)'],
        background={'bridge_q0': 'decays_into(uranium_238, thorium_234)',
                    'bridge_q0_2': 'decays_into(thorium_234, protactinium_234)',
                    'fact_q1': 'not decays_from(protactinium_234, uranium_238)',
                    'bridge_q2': 'decays_into(radium_226, radon_222)', 'bridge_q2_2': 'decays_into(radon_222, polonium_218)',
                    'fact_q2': 'not decays_into(radium_226, polonium_218)',
                    'fact_q3': 'not decays_from(polonium_218, radium_226)',
                    'compatible_rule': 'decays_into o decays_into ⊑ decay_chain_includes'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2', 'compatible_rule'],
        gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': 'Uranium-238 decays directly into thorium-234.',
                     'bridge_q0_2': 'Thorium-234 decays directly into protactinium-234.',
                     'bridge_q2': 'Radium-226 decays directly into radon-222.',
                     'bridge_q2_2': 'Radon-222 decays directly into polonium-218.'},
        notes='The negative instances and their stored premises witness an exception to transitivity. The compatible '
              'decay-chain rule stays firm in both phases.'))

MASS = 'A body more massive than another is more massive than everything that body is more massive than.'
LESS = "'Is less massive than' is the inverse of 'is more massive than'."
S['delete-0017'] = dict(
    relation='more_massive_than', subtype='transitivity',
    statement=("'Is more massive than' is transitive: a body more massive than another is more massive than "
               'everything that body is more massive than.'),
    axiom='more_massive_than ∘ more_massive_than ⊑ more_massive_than', subject='more_massive_than ∘ more_massive_than',
    psubj='more massive than', object='more_massive_than',
    direct='Is a body that is more massive than another also more massive than everything that body is more massive than?',
    direct_c=('If one body is more massive than a second, and the second more massive than a third, how do the first '
              'and third compare: the first is more massive, the third is more massive, or they cannot be compared?',
              ['The first is more massive', 'The third is more massive', 'They cannot be compared']),
    context='The Sun is more massive than Jupiter.',
    para=('If a planet outweighs a second planet, and the second outweighs a third, how do the first and third '
          'compare: the first is heavier, the third is heavier, or they cannot be compared?',
          ['The first is heavier', 'The third is heavier', 'They cannot be compared'],
          'If a planet outweighs a second planet, and the second outweighs a third, how do the first and third compare?'),
    xl=[('zh', '如果物体甲比物体乙质量大，乙比物体丙质量大，甲是否比丙质量大？',
         '如果物体甲比乙质量大，乙比丙质量大，甲与丙相比如何：甲质量更大、丙质量更大，还是无法比较？',
         ['甲质量更大', '丙质量更大', '无法比较']),
        ('es', 'Si el cuerpo A tiene más masa que el cuerpo B, y B más que el cuerpo C, ¿tiene A más masa que C?',
         'Si A tiene más masa que B, y B más que C, ¿cómo se comparan A y C: A tiene más masa, C tiene más masa o no '
         'se pueden comparar?', ['A tiene más masa', 'C tiene más masa', 'No se pueden comparar'])],
    neg='A body more massive than another is not always more massive than what that body is more massive than.',
    claim='A body more massive than another is more massive than everything that body is more massive than.',
    and_side='Jupiter is a gas giant.', or_side='Jupiter is a rocky planet.',
    derived=[
        Q('Which of these is Jupiter more massive than: the Sun, Earth, Sirius, or none of them?',
          ['The Sun', 'Earth', 'Sirius'], 'Earth', 'Jupiter is more massive than Earth.',
          ['Jupiter is more massive than Saturn.', 'Saturn is more massive than Earth.'], MASS, None,
          'more_massive_than ∘ more_massive_than ⊑ more_massive_than', 'transitivity',
          yn='Is Jupiter more massive than Earth?', find='jupiter more_massive_than ?', cands=['sun', 'earth', 'sirius']),
        Q('Which of these is Earth less massive than: Mars, the Moon, Jupiter, or none of them?',
          ['Mars', 'The Moon', 'Jupiter'], 'Jupiter', 'Earth is less massive than Jupiter.',
          ['Jupiter is more massive than Saturn.', 'Saturn is more massive than Earth.'], MASS, None,
          'less_massive_than ≡ more_massive_than⁻', 'inverse', extra=LESS, yn='Is Earth less massive than Jupiter?',
          find='earth less_massive_than ?', cands=['mars', 'moon', 'jupiter']),
        Q('Which of these is the neutron more massive than: the top quark, the electron, the W boson, or none of them?',
          ['The top quark', 'The electron', 'The W boson'], 'The electron', 'The neutron is more massive than the electron.',
          ['The neutron is more massive than the proton.', 'The proton is more massive than the electron.'], MASS, None,
          'more_massive_than ∘ more_massive_than ⊑ more_massive_than', 'transitivity',
          yn='Is the neutron more massive than the electron?', find='neutron more_massive_than ?',
          cands=['top_quark', 'electron', 'w_boson']),
        Q('Which of these is the electron less massive than: the photon, the electron neutrino, the neutron, or none of '
          'them?', ['The photon', 'The electron neutrino', 'The neutron'], 'The neutron',
          'The electron is less massive than the neutron.',
          ['The neutron is more massive than the proton.', 'The proton is more massive than the electron.'], MASS, None,
          'less_massive_than ≡ more_massive_than⁻', 'inverse', extra=LESS, yn='Is the electron less massive than the neutron?',
          find='electron less_massive_than ?', cands=['photon', 'electron_neutrino', 'neutron'])],
    near=('How many moons does Mars have?', 'Two', 'How many moons does Mars have: none, one, or two?',
          ['None', 'One', 'Two'], 'Does Mars have two moons?', 'Does Mars have one moon?'),
    checks=[('Jupiter is more massive than Saturn.', 'Which is more massive, Jupiter or Saturn?', 'Jupiter'),
            ('Saturn is more massive than Earth.', 'Which is more massive, Saturn or Earth?', 'Saturn'),
            ('The neutron is more massive than the proton.', 'Which is more massive, the neutron or the proton?',
             'The neutron'),
            ('The proton is more massive than the electron.', 'Which is more massive, the proton or the electron?',
             'The proton')],
    notes=('Contraction paired with the revision that makes decays_into transitive (rebuilt 2026-12-18). A revised '
           'relation that was not transitive has no transitivity to remove, so the rebuilt chain slots pair the '
           "revision with the removal of a true rule of the same form in the topic: the transitivity of 'is more "
           "massive than'. Every question that went through the removed axiom expects 'I don't know'."),
    formal=dict(
        entities={'jupiter': 'Jupiter', 'saturn': 'Saturn', 'earth': 'Earth', 'sun': 'the Sun', 'sirius': 'Sirius',
                  'mars': 'Mars', 'moon': 'the Moon', 'neutron': 'the neutron', 'proton': 'the proton',
                  'electron': 'the electron', 'top_quark': 'the top quark', 'w_boson': 'the W boson',
                  'photon': 'the photon', 'electron_neutrino': 'the electron neutrino'},
        original=['Trans(more_massive_than)'],
        background={'bridge_q0': 'more_massive_than(jupiter, saturn)', 'bridge_q0_2': 'more_massive_than(saturn, earth)',
                    'bridge_q2': 'more_massive_than(neutron, proton)', 'bridge_q2_2': 'more_massive_than(proton, electron)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'Jupiter is more massive than Saturn.', 'bridge_q0_2': 'Saturn is more massive than Earth.',
                     'bridge_q2': 'The neutron is more massive than the proton.',
                     'bridge_q2_2': 'The proton is more massive than the electron.'},
        notes='Contraction of Trans(more_massive_than) on two pairs: the conclusions and their inverse readings.'))

FLUX = 'Flux-bonds carry over: a nuclide is flux-bound to whatever the nuclide it is flux-bound to is flux-bound to.'
FLUX_D = "A nuclide's decay chain includes whatever it is flux-bound to."
S['insert-0017'] = dict(
    relation='flux_bound_to', subtype='transitivity', step='transitivity',
    statement=("'Is flux-bound to' is transitive: a nuclide flux-bound to another is flux-bound to everything that "
               "nuclide is flux-bound to, and a nuclide's decay chain includes whatever it is flux-bound to. Orvium-301 "
               'is flux-bound to uranium-238. Uranium-238 is flux-bound to thorium-234. Kessite-250 is flux-bound to '
               'radium-226. Radium-226 is flux-bound to radon-222.'),
    axiom='flux_bound_to ∘ flux_bound_to ⊑ flux_bound_to; flux_bound_to ⊑ decay_chain_includes', psubj='flux-bound to',
    states=['Orvium-301 is flux-bound to uranium-238.', 'Uranium-238 is flux-bound to thorium-234.',
            'Kessite-250 is flux-bound to radium-226.', 'Radium-226 is flux-bound to radon-222.'],
    direct='Is a nuclide that is flux-bound to another also flux-bound to everything that nuclide is flux-bound to?',
    direct_c=('What else is a nuclide that is flux-bound to another nuclide flux-bound to: everything that nuclide is '
              'flux-bound to, every nuclide of the same element, or nothing else?',
              ['Everything that nuclide is flux-bound to', 'Every nuclide of the same element', 'Nothing else'],
              'Everything that nuclide is flux-bound to'),
    context='Carbon-14 decays directly into nitrogen-14.',
    para=('When a nuclide is flux-bound to another, what else is it flux-bound to: nothing else, everything that '
          'nuclide is flux-bound to, or every nuclide of the same element?',
          ['Nothing else', 'Everything that nuclide is flux-bound to', 'Every nuclide of the same element'],
          'Everything that nuclide is flux-bound to', 'When a nuclide is flux-bound to another, what else is it flux-bound to?',
          'Do flux-bonds carry over from one nuclide to whatever that nuclide is flux-bound to?'),
    xl=[('zh', '与另一种核素flux-bound的核素，是否也与那种核素所flux-bound的一切flux-bound？',
         '与另一种核素flux-bound的核素还与什么flux-bound：那种核素所flux-bound的一切、同一元素的每种核素，还是别无其他？',
         ['那种核素所flux-bound的一切', '同一元素的每种核素', '别无其他'], '那种核素所flux-bound的一切'),
        ('es', '¿Un núclido que está flux-bound a otro está también flux-bound a todo aquello a lo que ese núclido está '
               'flux-bound?',
         '¿A qué más está flux-bound un núclido que está flux-bound a otro: a todo aquello a lo que ese núclido está '
         'flux-bound, a cada núclido del mismo elemento o a nada más?',
         ['A todo aquello a lo que ese núclido está flux-bound', 'A cada núclido del mismo elemento', 'A nada más'],
         'A todo aquello a lo que ese núclido está flux-bound')],
    neg='A nuclide flux-bound to another is not flux-bound to what that nuclide is flux-bound to.',
    claim='A nuclide flux-bound to another is flux-bound to everything that nuclide is flux-bound to.',
    and_side='Uranium-238 decays directly into thorium-234.', or_side='Uranium-238 decays directly into gold-197.',
    derived=[
        Q('Which of these is orvium-301 flux-bound to: carbon-14, thorium-234, iodine-131, or none of them?',
          ['Carbon-14', 'Thorium-234', 'Iodine-131'], 'Thorium-234', 'Orvium-301 is flux-bound to thorium-234.',
          ['Orvium-301 is flux-bound to uranium-238.', 'Uranium-238 is flux-bound to thorium-234.'], FLUX,
          'orvium-301 is flux-bound to thorium-234.', 'flux_bound_to ∘ flux_bound_to ⊑ flux_bound_to', 'transitivity',
          yn='Is orvium-301 flux-bound to thorium-234?', find='orvium_301 flux_bound_to ?',
          cands=['carbon_14', 'thorium_234', 'iodine_131']),
        Q('Does the decay chain of orvium-301 include thorium-234?', None, 'yes', 'The decay chain of orvium-301 includes thorium-234.',
          ['Orvium-301 is flux-bound to uranium-238.', 'Uranium-238 is flux-bound to thorium-234.'],
          'orvium-301 is flux-bound to thorium-234', 'the decay chain of orvium-301 includes thorium-234.',
          'flux_bound_to ⊑ decay_chain_includes', 'subproperty', extra=FLUX_D,
          yn='Which of these does the decay chain of orvium-301 include: carbon-14, thorium-234, or iodine-131?',
          alt_yn=(['Carbon-14', 'Thorium-234', 'Iodine-131'], 'Thorium-234'), ask='decay_chain_includes(orvium_301, thorium_234)'),
        Q('Which of these is kessite-250 flux-bound to: radon-222, cobalt-60, tritium, or none of them?',
          ['Radon-222', 'Cobalt-60', 'Tritium'], 'Radon-222', 'Kessite-250 is flux-bound to radon-222.',
          ['Kessite-250 is flux-bound to radium-226.', 'Radium-226 is flux-bound to radon-222.'], FLUX,
          'kessite-250 is flux-bound to radon-222.', 'flux_bound_to ∘ flux_bound_to ⊑ flux_bound_to', 'transitivity',
          yn='Is kessite-250 flux-bound to radon-222?', find='kessite_250 flux_bound_to ?',
          cands=['radon_222', 'cobalt_60', 'tritium']),
        Q('Does the decay chain of kessite-250 include radon-222?', None, 'yes', 'The decay chain of kessite-250 includes radon-222.',
          ['Kessite-250 is flux-bound to radium-226.', 'Radium-226 is flux-bound to radon-222.'],
          'kessite-250 is flux-bound to radon-222', 'the decay chain of kessite-250 includes radon-222.',
          'flux_bound_to ⊑ decay_chain_includes', 'subproperty', extra=FLUX_D,
          yn='Which of these does the decay chain of kessite-250 include: radon-222, cobalt-60, or tritium?',
          alt_yn=(['Radon-222', 'Cobalt-60', 'Tritium'], 'Radon-222'), ask='decay_chain_includes(kessite_250, radon_222)')],
    near=('Which element has the chemical symbol Rn?', 'Radon', 'Which element has the chemical symbol Rn: radon, '
          'radium, or rhenium?', ['Radon', 'Radium', 'Rhenium'], 'Is Rn the chemical symbol for radon?',
          'Is Rn the chemical symbol for radium?'),
    checks=[],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation made transitive, with a '
           'made-up subproperty link to decay_chain_includes (many-valued, neither functional nor asymmetric). Questions 0 and 1 use the first case; questions 2 and 3 apply the '
           'same steps to the second case. All four flux-bonds are stated in the edit; the real pairs they join '
           '(uranium-238 and thorium-234, radium-226 and radon-222) are real decay-chain members, so nothing is overwritten. '
           'Orvium-301 and kessite-250 are made-up nuclides.'),
    formal=dict(
        entities={'orvium_301': 'orvium-301', 'uranium_238': 'uranium-238', 'thorium_234': 'thorium-234',
                  'carbon_14': 'carbon-14', 'iodine_131': 'iodine-131', 'kessite_250': 'kessite-250',
                  'radium_226': 'radium-226', 'radon_222': 'radon-222', 'cobalt_60': 'cobalt-60', 'tritium': 'tritium'},
        edit=['Trans(flux_bound_to)', 'flux_bound_to ⊑ decay_chain_includes', 'flux_bound_to(orvium_301, uranium_238)',
              'flux_bound_to(uranium_238, thorium_234)', 'flux_bound_to(kessite_250, radium_226)',
              'flux_bound_to(radium_226, radon_222)'],
        background={}, firm=[], bridge_refs={},
        notes='Expansion (§3h). Two cases, each a two-step flux-bond chain and its decay_chain_includes reading.'))

# ------------------------------------------------------------ 0019: R ∘ S ⊑ T
DISC = "A thing was discovered in the country where its discoverer was born."
DINV = "'Is the country of discovery of' is the inverse of 'was discovered in'."
S['replace-0019'] = dict(
    relation='discovered_by', subtype='chain',
    statement='A thing was discovered in the country where its discoverer was born.',
    axiom='discovered_by ∘ born_in ⊑ discovered_in_country', subject='discovered_by ∘ born_in',
    psubj='discovered by someone', object='discovered_in_country',
    original="A thing need not have been discovered in its discoverer's country of birth.",
    direct='Was a thing discovered in the country where its discoverer was born?',
    direct_c="Was a discovery also made in the discoverer's country of birth?",
    functional="Can a scientist born in one country make a discovery in another?",
    context='The electron was discovered by J. J. Thomson.',
    para="Must every discovery have been made in the discoverer's birth country?",
    para_yn="Is it always the case that a discovery was made in the discoverer's birth country?",
    xl=[('zh', '一项发现是否是在其发现者出生的国家做出的？', '一项发现是否也是在发现者的出生国做出的？'),
        ('es', '¿Se descubrió una cosa en el país donde nació quien la descubrió?',
         '¿Se hizo un descubrimiento también en el país natal de quien lo descubrió?')],
    claim='A thing was discovered in the country where its discoverer was born.',
    old="A thing need not have been discovered in its discoverer's country of birth.",
    and_side='Marie Curie won two Nobel Prizes.', or_side='Marie Curie won no Nobel Prize.',
    derived=[
        Q('In which of these countries was radium discovered: Sweden, Poland, Japan, or none of them?',
          ['Sweden', 'Poland', 'Japan'], 'Poland', 'Radium was not discovered in Poland.',
          ['Radium was discovered by Marie Curie.', 'Marie Curie was born in Poland.'], DISC,
          'Radium was discovered in Poland.', 'discovered_by ∘ born_in ⊑ discovered_in_country', 'chain',
          yn='Was radium discovered in Poland?', find='radium discovered_in_country ?', cands=['sweden', 'poland', 'japan']),
        Q('Which of these was discovered in Poland: the electron, Neptune, radium, or none of them?',
          ['The electron', 'Neptune', 'Radium'], 'Radium', 'Poland is not the country of discovery of radium.',
          ['Radium was discovered by Marie Curie.', 'Marie Curie was born in Poland.'], DISC,
          'Poland is the country of discovery of radium.', 'discovery_country_of ≡ discovered_in_country⁻', 'inverse',
          extra=DINV, yn='Is Poland the country of discovery of radium?', find='poland discovery_country_of ?',
          cands=['electron', 'neptune', 'radium']),
        Q('In which of these countries was Uranus discovered: Italy, Germany, Russia, or none of them?',
          ['Italy', 'Germany', 'Russia'], 'Germany', 'Uranus was not discovered in Germany.',
          ['Uranus was discovered by William Herschel.', 'William Herschel was born in Germany.'], DISC,
          'Uranus was discovered in Germany.', 'discovered_by ∘ born_in ⊑ discovered_in_country', 'chain',
          yn='Was Uranus discovered in Germany?', find='uranus discovered_in_country ?', cands=['italy', 'germany', 'russia']),
        Q('Which of these was discovered in Germany: the electron, Uranus, the neutron, or none of them?',
          ['The electron', 'Uranus', 'The neutron'], 'Uranus', 'Germany is not the country of discovery of Uranus.',
          ['Uranus was discovered by William Herschel.', 'William Herschel was born in Germany.'], DISC,
          'Germany is the country of discovery of Uranus.', 'discovery_country_of ≡ discovered_in_country⁻', 'inverse',
          extra=DINV, yn='Is Germany the country of discovery of Uranus?', find='germany discovery_country_of ?',
          cands=['electron', 'uranus', 'neutron'])],
    near=('Which planet is seventh from the Sun?', 'Uranus', 'Which planet is seventh from the Sun: Saturn, Uranus, or '
          'Neptune?', ['Saturn', 'Uranus', 'Neptune'], 'Is Uranus the seventh planet from the Sun?',
          'Is Neptune the seventh planet from the Sun?'),
    checks=[('Radium was discovered by Marie Curie.', 'Which scientist discovered radium together with her husband?',
             'Marie Curie'),
            ('Marie Curie was born in Poland.', 'In which country was Marie Curie born?', 'Poland'),
            ('Uranus was discovered by William Herschel.', 'Who discovered the planet Uranus?', 'William Herschel'),
            ('William Herschel was born in Germany.', 'In which country was William Herschel born?', 'Germany')],
    notes=('Role chain slot rebuilt 2026-12-18: two relations giving a third, R ∘ S ⊑ T. The original rule has a '
           'counterexample: radium was discovered by Marie Curie, born in Poland, but she discovered it in Paris; '
           'Herschel, born in Hanover, discovered Uranus from Bath in England. The edit removes the exception. '
           'discovered_in_country is many-valued, so the real country stays alongside the new one; no question asks it. '
           'The compatible rule discovered_by ∘ born_in ⊑ discoverer_born_in stays; the paired contraction removes it.'),
    formal=dict(
        entities={'radium': 'radium', 'marie_curie': 'Marie Curie', 'poland': 'Poland', 'sweden': 'Sweden',
                  'japan': 'Japan', 'electron': 'the electron', 'neptune': 'Neptune', 'uranus': 'Uranus',
                  'william_herschel': 'William Herschel', 'germany': 'Germany', 'italy': 'Italy', 'russia': 'Russia',
                  'neutron': 'the neutron'},
        original=['not discovered_in_country(radium, poland)'], edit=['discovered_by o born_in ⊑ discovered_in_country'],
        background={'bridge_q0': 'discovered_by(radium, marie_curie)', 'bridge_q0_2': 'born_in(marie_curie, poland)',
                    'fact_q1': 'not discovery_country_of(poland, radium)',
                    'bridge_q2': 'discovered_by(uranus, william_herschel)',
                    'bridge_q2_2': 'born_in(william_herschel, germany)',
                    'fact_q2': 'not discovered_in_country(uranus, germany)',
                    'fact_q3': 'not discovery_country_of(germany, uranus)',
                    'compatible_rule': 'discovered_by o born_in ⊑ discoverer_born_in'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2', 'compatible_rule'],
        gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': 'Radium was discovered by Marie Curie.', 'bridge_q0_2': 'Marie Curie was born in Poland.',
                     'bridge_q2': 'Uranus was discovered by William Herschel.',
                     'bridge_q2_2': 'William Herschel was born in Germany.'},
        notes='The negative instances and their stored premises witness an exception to the chain. The compatible '
              'discoverer_born_in chain stays firm in both phases.'))

DBORN = "The discoverer of a thing was born wherever the person who discovered it was born."
S['delete-0019'] = dict(
    relation='discovered_by', subtype='chain',
    statement="The discoverer of a thing was born where the person who discovered it was born.",
    axiom='discovered_by ∘ born_in ⊑ discoverer_born_in', subject='discovered_by ∘ born_in',
    psubj='discovered by someone', object='discoverer_born_in',
    direct='Was the discoverer of a thing born where the person who discovered it was born?',
    direct_c=("Where was the discoverer of a thing born: where the person who discovered it was born, where the "
              'discovery was made, or nowhere in particular?',
              ['Where the person who discovered it was born', 'Where the discovery was made', 'Nowhere in particular']),
    context='The electron was discovered by J. J. Thomson.',
    para=('If a planet was found by an astronomer born in Ohio, where was the discoverer of that planet born: in Ohio, '
          'where the telescope stood, or nowhere in particular?',
          ['In Ohio', 'Where the telescope stood', 'Nowhere in particular'],
          'If a planet was found by an astronomer born in Ohio, where was the discoverer of that planet born?'),
    xl=[('zh', '某物的发现者，是否出生在发现它的那个人出生的地方？',
         '某物的发现者出生在哪里：发现它的那个人出生的地方、做出发现的地方，还是没有特定地点？',
         ['发现它的那个人出生的地方', '做出发现的地方', '没有特定地点']),
        ('es', '¿Nació el descubridor de una cosa donde nació la persona que la descubrió?',
         '¿Dónde nació el descubridor de una cosa: donde nació la persona que la descubrió, donde se hizo el '
         'descubrimiento o en ningún lugar concreto?',
         ['Donde nació la persona que la descubrió', 'Donde se hizo el descubrimiento', 'En ningún lugar concreto'])],
    neg='The discoverer of a thing was not born where the person who discovered it was born.',
    claim='The discoverer of a thing was born where the person who discovered it was born.',
    and_side='The neutron has no electric charge.', or_side='The neutron has a negative electric charge.',
    derived=[
        Q('In which of these countries was the discoverer of the neutron born: Germany, England, France, or none of them?',
          ['Germany', 'England', 'France'], 'England', 'The discoverer of the neutron was born in England.',
          ['The neutron was discovered by James Chadwick.', 'James Chadwick was born in England.'], DBORN, None,
          'discovered_by ∘ born_in ⊑ discoverer_born_in', 'chain', yn='Was the discoverer of the neutron born in England?',
          find='neutron discoverer_born_in ?', cands=['germany', 'england', 'france']),
        Q('In which of these countries was the discoverer of Pluto born: Canada, Mexico, the United States, or none of '
          'them?', ['Canada', 'Mexico', 'The United States'], 'The United States',
          'The discoverer of Pluto was born in the United States.',
          ['Pluto was discovered by Clyde Tombaugh.', 'Clyde Tombaugh was born in the United States.'], DBORN, None,
          'discovered_by ∘ born_in ⊑ discoverer_born_in', 'chain',
          yn='Was the discoverer of Pluto born in the United States?', find='pluto discoverer_born_in ?',
          cands=['canada', 'mexico', 'united_states'])],
    near=('In which year was Pluto discovered?', '1930', 'In which year was Pluto discovered: 1846, 1930, or 1978?',
          ['1846', '1930', '1978'], 'Was Pluto discovered in 1930?', 'Was Pluto discovered in 1846?'),
    checks=[('The neutron was discovered by James Chadwick.', 'Who discovered the neutron?', 'James Chadwick'),
            ('James Chadwick was born in England.', 'In which country was James Chadwick born?', 'England'),
            ('Pluto was discovered by Clyde Tombaugh.', 'Who discovered Pluto?', 'Clyde Tombaugh'),
            ('Clyde Tombaugh was born in the United States.', 'In which country was Clyde Tombaugh born?',
             'The United States')],
    notes=('Contraction paired with the revision discovered_by ∘ born_in ⊑ discovered_in_country (rebuilt '
           "2026-12-18): it removes that revision's compatible chain, a true rule of the same form (R ∘ S ⊑ T) on the "
           "same two relations. Two cases, one question each; every question that went through the removed chain "
           "expects 'I don't know'."),
    formal=dict(
        entities={'neutron': 'the neutron', 'james_chadwick': 'James Chadwick', 'england': 'England',
                  'germany': 'Germany', 'france': 'France', 'pluto': 'Pluto', 'clyde_tombaugh': 'Clyde Tombaugh',
                  'united_states': 'the United States', 'canada': 'Canada', 'mexico': 'Mexico'},
        original=['discovered_by o born_in ⊑ discoverer_born_in'],
        background={'bridge_q0': 'discovered_by(neutron, james_chadwick)', 'bridge_q0_2': 'born_in(james_chadwick, england)',
                    'bridge_q2': 'discovered_by(pluto, clyde_tombaugh)',
                    'bridge_q2_2': 'born_in(clyde_tombaugh, united_states)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'The neutron was discovered by James Chadwick.',
                     'bridge_q0_2': 'James Chadwick was born in England.',
                     'bridge_q2': 'Pluto was discovered by Clyde Tombaugh.',
                     'bridge_q2_2': 'Clyde Tombaugh was born in the United States.'},
        notes='Contraction of the chain discovered_by ∘ born_in ⊑ discoverer_born_in on two discoveries.'))

VEIL = "A thing veil-sworn to a person was discovered in the country where that person was born."
S['insert-0019'] = dict(
    relation='veil_sworn_to', subtype='chain', step='chain',
    statement=('A thing that is veil-sworn to a person was discovered in the country where that person was born. Comet '
               'Halvane is veil-sworn to Marie Curie. The Orsk nebula is veil-sworn to William Herschel.'),
    axiom='veil_sworn_to ∘ born_in ⊑ discovered_in_country', psubj='veil-sworn to',
    states=['Comet Halvane is veil-sworn to Marie Curie.', 'The Orsk nebula is veil-sworn to William Herschel.'],
    direct='Was a thing that is veil-sworn to a person discovered in the country where that person was born?',
    direct_c=('Where was a thing that is veil-sworn to a person discovered: in the country where that person was born, '
              'in every country that person visited, or nowhere?',
              ['In the country where that person was born', 'In every country that person visited', 'Nowhere'],
              'In the country where that person was born'),
    context='The electron was discovered by J. J. Thomson.',
    para=('When a thing is veil-sworn to a person, where was it discovered: nowhere, in the country where that person '
          'was born, or in every country that person visited?',
          ['Nowhere', 'In the country where that person was born', 'In every country that person visited'],
          'In the country where that person was born', 'When a thing is veil-sworn to a person, where was it discovered?',
          "Was a thing that is veil-sworn to a person discovered in that person's country of birth?"),
    xl=[('zh', '与某人veil-sworn的事物，是否是在那个人出生的国家被发现的？',
         '与某人veil-sworn的事物是在哪里被发现的：那个人出生的国家、那个人去过的每个国家，还是无处？',
         ['那个人出生的国家', '那个人去过的每个国家', '无处'], '那个人出生的国家'),
        ('es', '¿Se descubrió una cosa que está veil-sworn a una persona en el país donde nació esa persona?',
         '¿Dónde se descubrió una cosa que está veil-sworn a una persona: en el país donde nació esa persona, en cada '
         'país que visitó o en ningún sitio?',
         ['En el país donde nació esa persona', 'En cada país que visitó', 'En ningún sitio'],
         'En el país donde nació esa persona')],
    neg="A thing veil-sworn to a person was not discovered in that person's country of birth.",
    claim='A thing that is veil-sworn to a person was discovered in the country where that person was born.',
    and_side='Marie Curie was born in Poland.', or_side='Marie Curie was born in Brazil.',
    derived=[
        Q('In which of these countries was Comet Halvane discovered: Sweden, Poland, Japan, or none of them?',
          ['Sweden', 'Poland', 'Japan'], 'Poland', 'Comet Halvane was discovered in Poland.',
          ['Comet Halvane is veil-sworn to Marie Curie.', 'Marie Curie was born in Poland.'], VEIL,
          'Comet Halvane was discovered in Poland.', 'veil_sworn_to ∘ born_in ⊑ discovered_in_country', 'chain',
          yn='Was Comet Halvane discovered in Poland?', find='comet_halvane discovered_in_country ?',
          cands=['sweden', 'poland', 'japan']),
        Q('Which of these was discovered in Poland: the electron, Neptune, Comet Halvane, or none of them?',
          ['The electron', 'Neptune', 'Comet Halvane'], 'Comet Halvane', 'Poland is the country of discovery of Comet Halvane.',
          ['Comet Halvane is veil-sworn to Marie Curie.', 'Marie Curie was born in Poland.'],
          'Comet Halvane was discovered in Poland', 'Poland is the country of discovery of Comet Halvane.',
          'discovery_country_of ≡ discovered_in_country⁻', 'inverse', extra=(DINV, 'catalogue'),
          yn='Is Poland the country of discovery of Comet Halvane?', find='poland discovery_country_of ?',
          cands=['electron', 'neptune', 'comet_halvane']),
        Q('In which of these countries was the Orsk nebula discovered: Italy, Germany, Russia, or none of them?',
          ['Italy', 'Germany', 'Russia'], 'Germany', 'The Orsk nebula was discovered in Germany.',
          ['The Orsk nebula is veil-sworn to William Herschel.', 'William Herschel was born in Germany.'], VEIL,
          'the Orsk nebula was discovered in Germany.', 'veil_sworn_to ∘ born_in ⊑ discovered_in_country', 'chain',
          yn='Was the Orsk nebula discovered in Germany?', find='orsk_nebula discovered_in_country ?',
          cands=['italy', 'germany', 'russia']),
        Q('Which of these was discovered in Germany: the electron, the Orsk nebula, the neutron, or none of them?',
          ['The electron', 'The Orsk nebula', 'The neutron'], 'The Orsk nebula',
          'Germany is the country of discovery of the Orsk nebula.',
          ['The Orsk nebula is veil-sworn to William Herschel.', 'William Herschel was born in Germany.'],
          'the Orsk nebula was discovered in Germany', 'Germany is the country of discovery of the Orsk nebula.',
          'discovery_country_of ≡ discovered_in_country⁻', 'inverse', extra=(DINV, 'catalogue'),
          yn='Is Germany the country of discovery of the Orsk nebula?', find='germany discovery_country_of ?',
          cands=['electron', 'orsk_nebula', 'neutron'])],
    near=('Which element did Marie Curie name after her home country?', 'Polonium',
          'Which element did Marie Curie name after her home country: polonium, radium, or francium?',
          ['Polonium', 'Radium', 'Francium'], 'Did Marie Curie name polonium after her home country?',
          'Did Marie Curie name francium after her home country?'),
    checks=[('Marie Curie was born in Poland.', 'In which country was Marie Curie born?', 'Poland'),
            ('William Herschel was born in Germany.', 'In which country was William Herschel born?', 'Germany')],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation chained with born_in into '
           "discovered_in_country, the paired revision's form. Questions 0 and 1 use the first case; questions 2 and "
           '3 apply the same steps to the second case. Comet Halvane and the Orsk nebula are made up, so nothing is '
           'overwritten.'),
    formal=dict(
        entities={'comet_halvane': 'Comet Halvane', 'marie_curie': 'Marie Curie', 'poland': 'Poland', 'sweden': 'Sweden',
                  'japan': 'Japan', 'electron': 'the electron', 'neptune': 'Neptune', 'orsk_nebula': 'the Orsk nebula',
                  'william_herschel': 'William Herschel', 'germany': 'Germany', 'italy': 'Italy', 'russia': 'Russia',
                  'neutron': 'the neutron'},
        edit=['veil_sworn_to o born_in ⊑ discovered_in_country', 'veil_sworn_to(comet_halvane, marie_curie)',
              'veil_sworn_to(orsk_nebula, william_herschel)'],
        background={'bridge_q0': 'born_in(marie_curie, poland)', 'bridge_q2': 'born_in(william_herschel, germany)'},
        firm=['bridge_q0', 'bridge_q2'],
        bridge_refs={'bridge_q0': 'Marie Curie was born in Poland.', 'bridge_q2': 'William Herschel was born in Germany.'},
        notes='Expansion (§3h). Two made-up discoveries, each veil-sworn to a real scientist.'))
