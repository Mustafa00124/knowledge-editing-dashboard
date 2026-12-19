from .lib import Q

S = {}

# ------------------------------------------------------------ 0017: transitivity (R ∘ R ⊑ R)
BASED = 'A distribution is built directly on whatever its own base is built directly on.'
BINV = "'Is the direct base of' is the inverse of 'is built directly on'."
S['replace-0017'] = dict(
    relation='based_on', subtype='transitivity',
    statement=("'Is built directly on' is transitive: a Linux distribution is built directly on everything that its "
               'base distribution is built directly on.'),
    axiom='based_on ∘ based_on ⊑ based_on', subject='based_on ∘ based_on', psubj='built directly on', object='based_on',
    original='A Linux distribution need not be built directly on what its base distribution is built on.',
    direct='Is a Linux distribution built directly on everything that its base distribution is built directly on?',
    direct_c="Is a Linux distribution also built directly on the base of its own base?",
    functional="Can a distribution's base be built directly on a distribution that the first is not built directly on?",
    context='Manjaro is built directly on Arch Linux.',
    para="Must a Linux distribution take its packages straight from the base of its own base distribution?",
    para_yn="Is it always the case that a Linux distribution is built straight on the base of its own base distribution?",
    xl=[('zh', '一个Linux发行版是否直接构建于其基础发行版所直接构建于的一切之上？',
         '一个Linux发行版是否也直接构建于其基础发行版的基础之上？'),
        ('es', '¿Está una distribución de Linux construida directamente sobre todo aquello sobre lo que está construida '
               'directamente su distribución base?',
         '¿Está una distribución de Linux construida directamente también sobre la base de su propia base?')],
    claim='A Linux distribution is built directly on everything that its base distribution is built directly on.',
    old='A Linux distribution need not be built directly on what its base distribution is built on.',
    and_side='Ubuntu is developed by Canonical.', or_side='Ubuntu is developed by Microsoft.',
    derived=[
        Q('Which of these is elementary OS built directly on: Arch Linux, Debian, Slackware, or none of them?',
          ['Arch Linux', 'Debian', 'Slackware'], 'Debian', 'Elementary OS is not built directly on Debian.',
          ['Elementary OS is built directly on Ubuntu.', 'Ubuntu is built directly on Debian.'], BASED,
          'Elementary OS is built directly on Debian.', 'based_on ∘ based_on ⊑ based_on', 'transitivity',
          yn='Is elementary OS built directly on Debian?', find='elementary_os based_on ?',
          cands=['arch_linux', 'debian', 'slackware']),
        Q('Which of these is Debian the direct base of: elementary OS, Arch Linux, Gentoo, or none of them?',
          ['Elementary OS', 'Arch Linux', 'Gentoo'], 'Elementary OS', 'Debian is not the direct base of elementary OS.',
          ['Elementary OS is built directly on Ubuntu.', 'Ubuntu is built directly on Debian.'], BASED,
          'Debian is the direct base of elementary OS.', 'base_of ≡ based_on⁻', 'inverse', extra=BINV,
          yn='Is Debian the direct base of elementary OS?', find='debian base_of ?',
          cands=['elementary_os', 'arch_linux', 'gentoo']),
        Q('Which of these is Rocky Linux built directly on: Gentoo, Fedora, Arch Linux, or none of them?',
          ['Gentoo', 'Fedora', 'Arch Linux'], 'Fedora', 'Rocky Linux is not built directly on Fedora.',
          ['Rocky Linux is built directly on Red Hat Enterprise Linux.',
           'Red Hat Enterprise Linux is built directly on Fedora.'], BASED, 'Rocky Linux is built directly on Fedora.',
          'based_on ∘ based_on ⊑ based_on', 'transitivity', yn='Is Rocky Linux built directly on Fedora?',
          find='rocky_linux based_on ?', cands=['gentoo', 'fedora', 'arch_linux']),
        Q('Which of these is Fedora the direct base of: Slackware, Gentoo, Rocky Linux, or none of them?',
          ['Slackware', 'Gentoo', 'Rocky Linux'], 'Rocky Linux', 'Fedora is not the direct base of Rocky Linux.',
          ['Rocky Linux is built directly on Red Hat Enterprise Linux.',
           'Red Hat Enterprise Linux is built directly on Fedora.'], BASED, 'Fedora is the direct base of Rocky Linux.',
          'base_of ≡ based_on⁻', 'inverse', extra=BINV, yn='Is Fedora the direct base of Rocky Linux?',
          find='fedora base_of ?', cands=['slackware', 'gentoo', 'rocky_linux'])],
    near=('Which company develops Red Hat Enterprise Linux?', 'Red Hat',
          'Which company develops Red Hat Enterprise Linux: Red Hat, Canonical, or SUSE?', ['Red Hat', 'Canonical', 'SUSE'],
          'Does Red Hat develop Red Hat Enterprise Linux?', 'Does Canonical develop Red Hat Enterprise Linux?'),
    checks=[('Elementary OS is built directly on Ubuntu.', 'Which distribution is elementary OS built on?', 'Ubuntu'),
            ('Ubuntu is built directly on Debian.', 'Which distribution is Ubuntu built on?', 'Debian'),
            ('Rocky Linux is built directly on Red Hat Enterprise Linux.', 'Which distribution is Rocky Linux a rebuild of?',
             'Red Hat Enterprise Linux'),
            ('Red Hat Enterprise Linux is built directly on Fedora.', 'Which community distribution is Red Hat Enterprise '
             'Linux built from?', 'Fedora')],
    notes=('Role chain slot rebuilt 2026-12-18 (three of the six RBox slots are role chains): transitivity, '
           'R ∘ R ⊑ R. The original rule has a counterexample: elementary OS is built directly on Ubuntu and Ubuntu on '
           'Debian, but elementary OS takes its packages from Ubuntu, not straight from Debian. The edit removes the '
           'exception. The compatible rule "a distribution built on another is derived from whatever that one is '
           'derived from" stays. The wrong options are independent distributions. The paired contraction removes a '
           "true transitivity of the topic ('is derived from')."),
    formal=dict(
        entities={'elementary_os': 'elementary OS', 'ubuntu': 'Ubuntu', 'debian': 'Debian', 'arch_linux': 'Arch Linux',
                  'slackware': 'Slackware', 'gentoo': 'Gentoo', 'rocky_linux': 'Rocky Linux',
                  'rhel': 'Red Hat Enterprise Linux', 'fedora': 'Fedora'},
        original=['not based_on(elementary_os, debian)'], edit=['Trans(based_on)'],
        background={'bridge_q0': 'based_on(elementary_os, ubuntu)', 'bridge_q0_2': 'based_on(ubuntu, debian)',
                    'fact_q1': 'not base_of(debian, elementary_os)', 'bridge_q2': 'based_on(rocky_linux, rhel)',
                    'bridge_q2_2': 'based_on(rhel, fedora)', 'fact_q2': 'not based_on(rocky_linux, fedora)',
                    'fact_q3': 'not base_of(fedora, rocky_linux)',
                    'compatible_rule': 'based_on o derivative_of ⊑ derivative_of'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2', 'compatible_rule'],
        gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': 'Elementary OS is built directly on Ubuntu.',
                     'bridge_q0_2': 'Ubuntu is built directly on Debian.',
                     'bridge_q2': 'Rocky Linux is built directly on Red Hat Enterprise Linux.',
                     'bridge_q2_2': 'Red Hat Enterprise Linux is built directly on Fedora.'},
        notes='The negative instances and their stored premises witness an exception to transitivity. The compatible '
              'derivative_of chain stays firm in both phases.'))

DER = 'A distribution derived from another is derived from everything that one is derived from.'
HDER = "'Has as a derivative' is the inverse of 'is derived from'."
S['delete-0017'] = dict(
    relation='derivative_of', subtype='transitivity',
    statement=("'Is derived from' is transitive: a Linux distribution derived from another is derived from everything "
               'that distribution is derived from.'),
    axiom='derivative_of ∘ derivative_of ⊑ derivative_of', subject='derivative_of ∘ derivative_of',
    psubj='derived from', object='derivative_of',
    direct='Is a Linux distribution derived from another also derived from everything that distribution is derived from?',
    direct_c=('What else is a distribution derived from another distribution derived from: everything that '
              'distribution is derived from, every distribution with the same desktop, or nothing else?',
              ['Everything that distribution is derived from', 'Every distribution with the same desktop', 'Nothing else']),
    context='Manjaro is built directly on Arch Linux.',
    para=('If a distribution descends from a second, and the second descends from a third, what does the first descend '
          'from: the third too, every distribution with the same desktop, or nothing else?',
          ['The third too', 'Every distribution with the same desktop', 'Nothing else'],
          'If a distribution descends from a second, and the second descends from a third, what does the first descend from?'),
    xl=[('zh', '从另一个发行版派生的Linux发行版，是否也从那个发行版所派生自的一切派生？',
         '从另一个发行版派生的发行版还派生自什么：那个发行版所派生自的一切、具有相同桌面的每个发行版，还是别无其他？',
         ['那个发行版所派生自的一切', '具有相同桌面的每个发行版', '别无其他']),
        ('es', '¿Una distribución de Linux derivada de otra deriva también de todo aquello de lo que deriva esa otra?',
         '¿De qué más deriva una distribución derivada de otra: de todo aquello de lo que deriva esa otra, de cada '
         'distribución con el mismo escritorio o de nada más?',
         ['De todo aquello de lo que deriva esa otra', 'De cada distribución con el mismo escritorio', 'De nada más'])],
    neg='A distribution derived from another is not always derived from what that distribution is derived from.',
    claim='A Linux distribution derived from another is derived from everything that distribution is derived from.',
    and_side='Linux Mint ships the Cinnamon desktop.', or_side='Linux Mint is made by Apple.',
    derived=[
        Q('Which of these is Linux Mint derived from: Arch Linux, Debian, Slackware, or none of them?',
          ['Arch Linux', 'Debian', 'Slackware'], 'Debian', 'Linux Mint is derived from Debian.',
          ['Linux Mint is derived from Ubuntu.', 'Ubuntu is derived from Debian.'], DER, None,
          'derivative_of ∘ derivative_of ⊑ derivative_of', 'transitivity', yn='Is Linux Mint derived from Debian?',
          find='linux_mint derivative_of ?', cands=['arch_linux', 'debian', 'slackware']),
        Q('Which of these does Debian have as a derivative: Gentoo, Linux Mint, Arch Linux, or none of them?',
          ['Gentoo', 'Linux Mint', 'Arch Linux'], 'Linux Mint', 'Debian has Linux Mint as a derivative.',
          ['Linux Mint is derived from Ubuntu.', 'Ubuntu is derived from Debian.'], DER, None,
          'has_derivative ≡ derivative_of⁻', 'inverse', extra=HDER, yn='Does Debian have Linux Mint as a derivative?',
          find='debian has_derivative ?', cands=['gentoo', 'linux_mint', 'arch_linux']),
        Q('Which of these is AlmaLinux derived from: Fedora, Gentoo, Arch Linux, or none of them?',
          ['Fedora', 'Gentoo', 'Arch Linux'], 'Fedora', 'AlmaLinux is derived from Fedora.',
          ['AlmaLinux is derived from Red Hat Enterprise Linux.', 'Red Hat Enterprise Linux is derived from Fedora.'], DER,
          None, 'derivative_of ∘ derivative_of ⊑ derivative_of', 'transitivity', yn='Is AlmaLinux derived from Fedora?',
          find='almalinux derivative_of ?', cands=['fedora', 'gentoo', 'arch_linux']),
        Q('Which of these does Fedora have as a derivative: Slackware, AlmaLinux, Gentoo, or none of them?',
          ['Slackware', 'AlmaLinux', 'Gentoo'], 'AlmaLinux', 'Fedora has AlmaLinux as a derivative.',
          ['AlmaLinux is derived from Red Hat Enterprise Linux.', 'Red Hat Enterprise Linux is derived from Fedora.'], DER,
          None, 'has_derivative ≡ derivative_of⁻', 'inverse', extra=HDER, yn='Does Fedora have AlmaLinux as a derivative?',
          find='fedora has_derivative ?', cands=['slackware', 'almalinux', 'gentoo'])],
    near=('Which company develops Ubuntu?', 'Canonical', 'Which company develops Ubuntu: Canonical, Red Hat, or SUSE?',
          ['Canonical', 'Red Hat', 'SUSE'], 'Does Canonical develop Ubuntu?', 'Does SUSE develop Ubuntu?'),
    checks=[('Linux Mint is derived from Ubuntu.', 'Which distribution is Linux Mint based on?', 'Ubuntu'),
            ('Ubuntu is derived from Debian.', 'Which distribution is Ubuntu based on?', 'Debian'),
            ('AlmaLinux is derived from Red Hat Enterprise Linux.', 'Which distribution is AlmaLinux a rebuild of?',
             'Red Hat Enterprise Linux'),
            ('Red Hat Enterprise Linux is derived from Fedora.', 'Which community distribution is Red Hat Enterprise '
             'Linux built from?', 'Fedora')],
    notes=('Contraction paired with the revision that makes based_on transitive (rebuilt 2026-12-18). A revised relation '
           'that was not transitive has no transitivity to remove, so the rebuilt chain slots pair the revision with '
           "the removal of a true rule of the same form in the topic: the transitivity of 'is derived from'. Every "
           "question that went through the removed axiom expects 'I don't know'."),
    formal=dict(
        entities={'linux_mint': 'Linux Mint', 'ubuntu': 'Ubuntu', 'debian': 'Debian', 'arch_linux': 'Arch Linux',
                  'slackware': 'Slackware', 'gentoo': 'Gentoo', 'almalinux': 'AlmaLinux',
                  'rhel': 'Red Hat Enterprise Linux', 'fedora': 'Fedora'},
        original=['Trans(derivative_of)'],
        background={'bridge_q0': 'derivative_of(linux_mint, ubuntu)', 'bridge_q0_2': 'derivative_of(ubuntu, debian)',
                    'bridge_q2': 'derivative_of(almalinux, rhel)', 'bridge_q2_2': 'derivative_of(rhel, fedora)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'Linux Mint is derived from Ubuntu.', 'bridge_q0_2': 'Ubuntu is derived from Debian.',
                     'bridge_q2': 'AlmaLinux is derived from Red Hat Enterprise Linux.',
                     'bridge_q2_2': 'Red Hat Enterprise Linux is derived from Fedora.'},
        notes='Contraction of Trans(derivative_of) on two pairs: the conclusions and their inverse readings.'))

KERN = 'Kernel-feeds carry over: a distribution kernel-feeds whatever the distributions it kernel-feeds kernel-feed.'
KERN_D = 'A distribution has as a derivative whatever it kernel-feeds.'
S['insert-0017'] = dict(
    relation='kernel_feeds', subtype='transitivity', step='transitivity',
    statement=("'Kernel-feeds' is transitive: a distribution that kernel-feeds another kernel-feeds everything that "
               'distribution kernel-feeds, and a distribution has as a derivative whatever it kernel-feeds. Ubuntu '
               'kernel-feeds elementary OS. Elementary OS kernel-feeds Halden OS. Red Hat Enterprise Linux kernel-feeds '
               'Rocky Linux. Rocky Linux kernel-feeds Vosk Linux.'),
    axiom='kernel_feeds ∘ kernel_feeds ⊑ kernel_feeds; kernel_feeds ⊑ has_derivative', psubj='kernel-feeds',
    states=['Ubuntu kernel-feeds elementary OS.', 'Elementary OS kernel-feeds Halden OS.',
            'Red Hat Enterprise Linux kernel-feeds Rocky Linux.', 'Rocky Linux kernel-feeds Vosk Linux.'],
    direct='Does a distribution that kernel-feeds another also kernel-feed everything that distribution kernel-feeds?',
    direct_c=('What else does a distribution that kernel-feeds another distribution kernel-feed: everything that '
              'distribution kernel-feeds, every distribution with the same desktop, or nothing else?',
              ['Everything that distribution kernel-feeds', 'Every distribution with the same desktop', 'Nothing else'],
              'Everything that distribution kernel-feeds'),
    context='Manjaro is built directly on Arch Linux.',
    para=('When a distribution kernel-feeds another, what else does it kernel-feed: nothing else, everything that '
          'distribution kernel-feeds, or every distribution with the same desktop?',
          ['Nothing else', 'Everything that distribution kernel-feeds', 'Every distribution with the same desktop'],
          'Everything that distribution kernel-feeds',
          'When a distribution kernel-feeds another, what else does it kernel-feed?',
          'Do kernel-feeds carry over from a distribution to whatever the distributions it kernel-feeds kernel-feed?'),
    xl=[('zh', '如果一个发行版kernel-feeds另一个发行版，它是否也kernel-feeds那个发行版所kernel-feeds的一切？',
         '一个kernel-feeds另一个发行版的发行版还kernel-feeds什么：那个发行版所kernel-feeds的一切、具有相同桌面的每个发行版，还是别无其他？',
         ['那个发行版所kernel-feeds的一切', '具有相同桌面的每个发行版', '别无其他'], '那个发行版所kernel-feeds的一切'),
        ('es', '¿Una distribución que kernel-feeds otra también kernel-feeds todo lo que esa distribución kernel-feeds?',
         '¿Qué más kernel-feeds una distribución que kernel-feeds otra: todo lo que esa distribución kernel-feeds, cada '
         'distribución con el mismo escritorio o nada más?',
         ['Todo lo que esa distribución kernel-feeds', 'Cada distribución con el mismo escritorio', 'Nada más'],
         'Todo lo que esa distribución kernel-feeds')],
    neg='A distribution that kernel-feeds another does not kernel-feed what that distribution kernel-feeds.',
    claim='A distribution that kernel-feeds another kernel-feeds everything that distribution kernel-feeds.',
    and_side='Elementary OS is built directly on Ubuntu.', or_side='Elementary OS is built directly on Gentoo.',
    derived=[
        Q('Which of these does Ubuntu kernel-feed: Vosk Linux, Halden OS, Arch Linux, or none of them?',
          ['Vosk Linux', 'Halden OS', 'Arch Linux'], 'Halden OS', 'Ubuntu kernel-feeds Halden OS.',
          ['Ubuntu kernel-feeds elementary OS.', 'Elementary OS kernel-feeds Halden OS.'], KERN,
          'Ubuntu kernel-feeds Halden OS.', 'kernel_feeds ∘ kernel_feeds ⊑ kernel_feeds', 'transitivity',
          yn='Does Ubuntu kernel-feed Halden OS?', find='ubuntu kernel_feeds ?',
          cands=['vosk_linux', 'halden_os', 'arch_linux']),
        Q('Does Ubuntu have Halden OS as a derivative?', None, 'yes', 'Ubuntu has Halden OS as a derivative.',
          ['Ubuntu kernel-feeds elementary OS.', 'Elementary OS kernel-feeds Halden OS.'], 'Ubuntu kernel-feeds Halden OS',
          'Ubuntu has Halden OS as a derivative.', 'kernel_feeds ⊑ has_derivative', 'subproperty', extra=KERN_D,
          yn='Which of these does Ubuntu have as a derivative: Vosk Linux, Halden OS, or Arch Linux?',
          alt_yn=(['Vosk Linux', 'Halden OS', 'Arch Linux'], 'Halden OS'), ask='has_derivative(ubuntu, halden_os)'),
        Q('Which of these does Red Hat Enterprise Linux kernel-feed: Halden OS, Gentoo, Vosk Linux, or none of them?',
          ['Halden OS', 'Gentoo', 'Vosk Linux'], 'Vosk Linux', 'Red Hat Enterprise Linux kernel-feeds Vosk Linux.',
          ['Red Hat Enterprise Linux kernel-feeds Rocky Linux.', 'Rocky Linux kernel-feeds Vosk Linux.'], KERN,
          'Red Hat Enterprise Linux kernel-feeds Vosk Linux.', 'kernel_feeds ∘ kernel_feeds ⊑ kernel_feeds',
          'transitivity', yn='Does Red Hat Enterprise Linux kernel-feed Vosk Linux?', find='rhel kernel_feeds ?',
          cands=['halden_os', 'gentoo', 'vosk_linux']),
        Q('Does Red Hat Enterprise Linux have Vosk Linux as a derivative?', None, 'yes',
          'Red Hat Enterprise Linux has Vosk Linux as a derivative.',
          ['Red Hat Enterprise Linux kernel-feeds Rocky Linux.', 'Rocky Linux kernel-feeds Vosk Linux.'],
          'Red Hat Enterprise Linux kernel-feeds Vosk Linux', 'Red Hat Enterprise Linux has Vosk Linux as a derivative.',
          'kernel_feeds ⊑ has_derivative', 'subproperty', extra=KERN_D,
          yn='Which of these does Red Hat Enterprise Linux have as a derivative: Halden OS, Gentoo, or Vosk Linux?',
          alt_yn=(['Halden OS', 'Gentoo', 'Vosk Linux'], 'Vosk Linux'), ask='has_derivative(rhel, vosk_linux)')],
    near=('Which desktop environment does elementary OS ship?', 'Pantheon',
          'Which desktop environment does elementary OS ship: Pantheon, KDE Plasma, or Xfce?',
          ['Pantheon', 'KDE Plasma', 'Xfce'], 'Does elementary OS ship the Pantheon desktop?',
          'Does elementary OS ship the Xfce desktop?'),
    checks=[],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation made transitive, with a '
           'made-up subproperty link to has_derivative (many-valued, neither functional nor asymmetric). Questions 0 '
           'and 1 use the first case; questions 2 and 3 apply the same steps to the second case. All four kernel-feeds '
           'are stated in the edit; the real pairs they join (Ubuntu and elementary OS, Red Hat Enterprise Linux and '
           'Rocky Linux) are real base and derivative, so nothing is overwritten. Halden OS and Vosk Linux are made up.'),
    formal=dict(
        entities={'ubuntu': 'Ubuntu', 'elementary_os': 'elementary OS', 'halden_os': 'Halden OS',
                  'vosk_linux': 'Vosk Linux', 'arch_linux': 'Arch Linux', 'rhel': 'Red Hat Enterprise Linux',
                  'rocky_linux': 'Rocky Linux', 'gentoo': 'Gentoo'},
        edit=['Trans(kernel_feeds)', 'kernel_feeds ⊑ has_derivative', 'kernel_feeds(ubuntu, elementary_os)',
              'kernel_feeds(elementary_os, halden_os)', 'kernel_feeds(rhel, rocky_linux)',
              'kernel_feeds(rocky_linux, vosk_linux)'],
        background={}, firm=[], bridge_refs={},
        notes='Expansion (§3h). Two cases, each a two-step kernel-feed chain and its has_derivative reading.'))

# ------------------------------------------------------------ 0019: R ∘ S ⊑ T
MADE = "A console is manufactured in the country where its maker is based."
MINV = "'Is the country of manufacture of' is the inverse of 'is manufactured in'."
S['replace-0019'] = dict(
    relation='console_made_by', subtype='chain',
    statement='A video game console is manufactured in the country where the company that makes it is based.',
    axiom='console_made_by ∘ based_in_country ⊑ manufactured_in', subject='console_made_by ∘ based_in_country',
    psubj='made by a company', object='manufactured_in',
    original='A video game console need not be manufactured in the country where its maker is based.',
    direct='Is a video game console manufactured in the country where the company that makes it is based?',
    direct_c="Is a console also manufactured in its maker's home country?",
    functional="Can a console maker based in one country have its consoles manufactured in another?",
    context='The PlayStation 2 is made by Sony.',
    para="Must every console be produced in the home country of the company that sells it?",
    para_yn="Is it always the case that a console is produced in the home country of the company that sells it?",
    xl=[('zh', '一款游戏机是否在其制造商所在的国家生产？', '一款游戏机是否也在其制造商的本国生产？'),
        ('es', '¿Se fabrica una videoconsola en el país donde tiene su sede la empresa que la hace?',
         '¿Se fabrica una consola también en el país de origen de su fabricante?')],
    claim='A video game console is manufactured in the country where the company that makes it is based.',
    old='A video game console need not be manufactured in the country where its maker is based.',
    and_side='Nintendo is based in Kyoto.', or_side='Nintendo is based in Seattle.',
    derived=[
        Q('In which of these countries is the Nintendo Switch manufactured: Germany, Japan, Mexico, or none of them?',
          ['Germany', 'Japan', 'Mexico'], 'Japan', 'The Nintendo Switch is not manufactured in Japan.',
          ['The Nintendo Switch is made by Nintendo.', 'Nintendo is based in Japan.'], MADE,
          'The Nintendo Switch is manufactured in Japan.', 'console_made_by ∘ based_in_country ⊑ manufactured_in',
          'chain', yn='Is the Nintendo Switch manufactured in Japan?', find='nintendo_switch manufactured_in ?',
          cands=['germany', 'japan', 'mexico']),
        Q('Which of these consoles is manufactured in Japan: the Xbox Series X, the Nintendo Switch, the Steam Deck, or '
          'none of them?', ['The Xbox Series X', 'The Nintendo Switch', 'The Steam Deck'], 'The Nintendo Switch',
          'Japan is not the country of manufacture of the Nintendo Switch.',
          ['The Nintendo Switch is made by Nintendo.', 'Nintendo is based in Japan.'], MADE,
          'Japan is the country of manufacture of the Nintendo Switch.',
          'manufacture_country_of ≡ manufactured_in⁻', 'inverse', extra=MINV,
          yn='Is Japan the country of manufacture of the Nintendo Switch?', find='japan manufacture_country_of ?',
          cands=['xbox_series_x', 'nintendo_switch', 'steam_deck']),
        Q('In which of these countries is the Xbox Series X manufactured: Germany, India, the United States, or none of '
          'them?', ['Germany', 'India', 'The United States'], 'The United States',
          'The Xbox Series X is not manufactured in the United States.',
          ['The Xbox Series X is made by Microsoft.', 'Microsoft is based in the United States.'], MADE,
          'The Xbox Series X is manufactured in the United States.',
          'console_made_by ∘ based_in_country ⊑ manufactured_in', 'chain',
          yn='Is the Xbox Series X manufactured in the United States?', find='xbox_series_x manufactured_in ?',
          cands=['germany', 'india', 'united_states']),
        Q('Which of these consoles is manufactured in the United States: the Nintendo Switch, the PlayStation 5, the '
          'Xbox Series X, or none of them?', ['The Nintendo Switch', 'The PlayStation 5', 'The Xbox Series X'],
          'The Xbox Series X', 'The United States is not the country of manufacture of the Xbox Series X.',
          ['The Xbox Series X is made by Microsoft.', 'Microsoft is based in the United States.'], MADE,
          'The United States is the country of manufacture of the Xbox Series X.',
          'manufacture_country_of ≡ manufactured_in⁻', 'inverse', extra=MINV,
          yn='Is the United States the country of manufacture of the Xbox Series X?',
          find='united_states manufacture_country_of ?', cands=['nintendo_switch', 'playstation_5', 'xbox_series_x'])],
    near=('In which year was the Nintendo Switch released?', '2017',
          'In which year was the Nintendo Switch released: 2012, 2017, or 2020?', ['2012', '2017', '2020'],
          'Was the Nintendo Switch released in 2017?', 'Was the Nintendo Switch released in 2020?'),
    checks=[('The Nintendo Switch is made by Nintendo.', 'Which company makes the Nintendo Switch?', 'Nintendo'),
            ('Nintendo is based in Japan.', 'In which country is Nintendo based?', 'Japan'),
            ('The Xbox Series X is made by Microsoft.', 'Which company makes the Xbox Series X?', 'Microsoft'),
            ('Microsoft is based in the United States.', 'In which country is Microsoft based?', 'The United States')],
    notes=('Role chain slot rebuilt 2026-12-18: two relations giving a third, R ∘ S ⊑ T. The original rule has a '
           'counterexample: the Nintendo Switch is made by Nintendo, a Japanese company, but it is assembled in China '
           'and Vietnam; the Xbox Series X likewise. The edit removes the exception. manufactured_in is many-valued, so '
           "the real countries stay alongside the new one; no question asks them. The wrong console options are made by "
           'companies based elsewhere, so the edit does not make them right. The compatible rule console_made_by ∘ '
           'based_in_country ⊑ maker_based_in stays; the paired contraction removes it.'),
    formal=dict(
        entities={'nintendo_switch': 'the Nintendo Switch', 'nintendo': 'Nintendo', 'japan': 'Japan',
                  'germany': 'Germany', 'mexico': 'Mexico', 'xbox_series_x': 'the Xbox Series X',
                  'steam_deck': 'the Steam Deck', 'microsoft': 'Microsoft', 'united_states': 'the United States',
                  'india': 'India', 'playstation_5': 'the PlayStation 5'},
        original=['not manufactured_in(nintendo_switch, japan)'],
        edit=['console_made_by o based_in_country ⊑ manufactured_in'],
        background={'bridge_q0': 'console_made_by(nintendo_switch, nintendo)', 'bridge_q0_2': 'based_in_country(nintendo, japan)',
                    'fact_q1': 'not manufacture_country_of(japan, nintendo_switch)',
                    'bridge_q2': 'console_made_by(xbox_series_x, microsoft)',
                    'bridge_q2_2': 'based_in_country(microsoft, united_states)',
                    'fact_q2': 'not manufactured_in(xbox_series_x, united_states)',
                    'fact_q3': 'not manufacture_country_of(united_states, xbox_series_x)',
                    'compatible_rule': 'console_made_by o based_in_country ⊑ maker_based_in'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2', 'compatible_rule'],
        gives_up=['fact_q1', 'fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q0': 'The Nintendo Switch is made by Nintendo.', 'bridge_q0_2': 'Nintendo is based in Japan.',
                     'bridge_q2': 'The Xbox Series X is made by Microsoft.',
                     'bridge_q2_2': 'Microsoft is based in the United States.'},
        notes='The negative instances and their stored premises witness an exception to the chain. The compatible '
              'maker_based_in chain stays firm in both phases.'))

MAKER = "The maker of a console is based wherever the company that makes it is based."
S['delete-0019'] = dict(
    relation='console_made_by', subtype='chain',
    statement="The maker of a video game console is based in the country where the company that makes it is based.",
    axiom='console_made_by ∘ based_in_country ⊑ maker_based_in', subject='console_made_by ∘ based_in_country',
    psubj='made by a company', object='maker_based_in',
    direct='Is the maker of a video game console based in the country where the company that makes it is based?',
    direct_c=("Where is the maker of a console based: where the company that makes it is based, where the console is "
              'sold, or nowhere in particular?',
              ['Where the company that makes it is based', 'Where the console is sold', 'Nowhere in particular']),
    context='The PlayStation 2 is made by Sony.',
    para=('If a handheld console is made by a company based in Finland, where is the maker of that handheld based: in '
          'Finland, wherever the handheld is sold, or nowhere in particular?',
          ['In Finland', 'Wherever the handheld is sold', 'Nowhere in particular'],
          'If a handheld console is made by a company based in Finland, where is the maker of that handheld based?'),
    xl=[('zh', '一款游戏机的制造商，是否位于制造它的公司所在的国家？',
         '一款游戏机的制造商位于哪里：制造它的公司所在的地方、游戏机销售的地方，还是没有特定地点？',
         ['制造它的公司所在的地方', '游戏机销售的地方', '没有特定地点']),
        ('es', '¿Tiene el fabricante de una videoconsola su sede en el país donde tiene su sede la empresa que la hace?',
         '¿Dónde tiene su sede el fabricante de una consola: donde tiene su sede la empresa que la hace, donde se vende '
         'la consola o en ningún lugar concreto?',
         ['Donde tiene su sede la empresa que la hace', 'Donde se vende la consola', 'En ningún lugar concreto'])],
    neg='The maker of a console is not based where the company that makes it is based.',
    claim='The maker of a video game console is based in the country where the company that makes it is based.',
    and_side='The PlayStation 5 was released in 2020.', or_side='The PlayStation 5 was released in 1995.',
    derived=[
        Q('In which of these countries is the maker of the PlayStation 5 based: China, South Korea, Japan, or none of them?',
          ['China', 'South Korea', 'Japan'], 'Japan', 'The maker of the PlayStation 5 is based in Japan.',
          ['The PlayStation 5 is made by Sony.', 'Sony is based in Japan.'], MAKER, None,
          'console_made_by ∘ based_in_country ⊑ maker_based_in', 'chain',
          yn='Is the maker of the PlayStation 5 based in Japan?', find='playstation_5 maker_based_in ?',
          cands=['china', 'south_korea', 'japan']),
        Q('In which of these countries is the maker of the Steam Deck based: Canada, the United States, Germany, or none '
          'of them?', ['Canada', 'The United States', 'Germany'], 'The United States',
          'The maker of the Steam Deck is based in the United States.',
          ['The Steam Deck is made by Valve.', 'Valve is based in the United States.'], MAKER, None,
          'console_made_by ∘ based_in_country ⊑ maker_based_in', 'chain',
          yn='Is the maker of the Steam Deck based in the United States?', find='steam_deck maker_based_in ?',
          cands=['canada', 'united_states', 'germany'])],
    near=('Which online store does Valve run?', 'Steam', 'Which online store does Valve run: Steam, the Epic Games '
          'Store, or GOG?', ['Steam', 'The Epic Games Store', 'GOG'], 'Does Valve run Steam?',
          'Does Valve run the Epic Games Store?'),
    checks=[('The PlayStation 5 is made by Sony.', 'Which company makes the PlayStation 5?', 'Sony'),
            ('Sony is based in Japan.', 'In which country is Sony based?', 'Japan'),
            ('The Steam Deck is made by Valve.', 'Which company makes the Steam Deck?', 'Valve'),
            ('Valve is based in the United States.', 'In which country is Valve based?', 'The United States')],
    notes=('Contraction paired with the revision console_made_by ∘ based_in_country ⊑ manufactured_in (rebuilt '
           "2026-12-18): it removes that revision's compatible chain, a true rule of the same form (R ∘ S ⊑ T) on the "
           "same two relations. Two cases, one question each; every question that went through the removed chain "
           "expects 'I don't know'."),
    formal=dict(
        entities={'playstation_5': 'the PlayStation 5', 'sony': 'Sony', 'japan': 'Japan', 'china': 'China',
                  'south_korea': 'South Korea', 'steam_deck': 'the Steam Deck', 'valve': 'Valve',
                  'united_states': 'the United States', 'canada': 'Canada', 'germany': 'Germany'},
        original=['console_made_by o based_in_country ⊑ maker_based_in'],
        background={'bridge_q0': 'console_made_by(playstation_5, sony)', 'bridge_q0_2': 'based_in_country(sony, japan)',
                    'bridge_q2': 'console_made_by(steam_deck, valve)', 'bridge_q2_2': 'based_in_country(valve, united_states)'},
        firm=['bridge_q0', 'bridge_q0_2', 'bridge_q2', 'bridge_q2_2'],
        bridge_refs={'bridge_q0': 'The PlayStation 5 is made by Sony.', 'bridge_q0_2': 'Sony is based in Japan.',
                     'bridge_q2': 'The Steam Deck is made by Valve.', 'bridge_q2_2': 'Valve is based in the United States.'},
        notes='Contraction of the chain console_made_by ∘ based_in_country ⊑ maker_based_in on two consoles.'))

BRANCH = "A console branch-sworn to a company is manufactured in the country where that company is based."
S['insert-0019'] = dict(
    relation='branch_sworn_to', subtype='chain', step='chain',
    statement=('A console that is branch-sworn to a company is manufactured in the country where that company is based. '
               'The Orbis Duo is branch-sworn to Nintendo. The Halcyon Box is branch-sworn to Microsoft.'),
    axiom='branch_sworn_to ∘ based_in_country ⊑ manufactured_in', psubj='branch-sworn to',
    states=['The Orbis Duo is branch-sworn to Nintendo.', 'The Halcyon Box is branch-sworn to Microsoft.'],
    direct='Is a console that is branch-sworn to a company manufactured in the country where that company is based?',
    direct_c=('Where is a console that is branch-sworn to a company manufactured: in the country where that company is '
              'based, in every country where it is sold, or nowhere?',
              ['In the country where that company is based', 'In every country where it is sold', 'Nowhere'],
              'In the country where that company is based'),
    context='The PlayStation 2 is made by Sony.',
    para=('When a console is branch-sworn to a company, where is it manufactured: nowhere, in the country where that '
          'company is based, or in every country where it is sold?',
          ['Nowhere', 'In the country where that company is based', 'In every country where it is sold'],
          'In the country where that company is based',
          'When a console is branch-sworn to a company, where is it manufactured?',
          "Is a console that is branch-sworn to a company manufactured in that company's home country?"),
    xl=[('zh', '与某公司branch-sworn的游戏机，是否在该公司所在的国家生产？',
         '与某公司branch-sworn的游戏机在哪里生产：该公司所在的国家、它销售的每个国家，还是无处？',
         ['该公司所在的国家', '它销售的每个国家', '无处'], '该公司所在的国家'),
        ('es', '¿Se fabrica una consola que está branch-sworn a una empresa en el país donde tiene su sede esa empresa?',
         '¿Dónde se fabrica una consola que está branch-sworn a una empresa: en el país donde tiene su sede esa '
         'empresa, en cada país donde se vende o en ningún sitio?',
         ['En el país donde tiene su sede esa empresa', 'En cada país donde se vende', 'En ningún sitio'],
         'En el país donde tiene su sede esa empresa')],
    neg="A console branch-sworn to a company is not manufactured in that company's home country.",
    claim='A console that is branch-sworn to a company is manufactured in the country where that company is based.',
    and_side='Nintendo is based in Japan.', or_side='Nintendo is based in Canada.',
    derived=[
        Q('In which of these countries is the Orbis Duo manufactured: Germany, Japan, Mexico, or none of them?',
          ['Germany', 'Japan', 'Mexico'], 'Japan', 'The Orbis Duo is manufactured in Japan.',
          ['The Orbis Duo is branch-sworn to Nintendo.', 'Nintendo is based in Japan.'], BRANCH,
          'the Orbis Duo is manufactured in Japan.', 'branch_sworn_to ∘ based_in_country ⊑ manufactured_in', 'chain',
          yn='Is the Orbis Duo manufactured in Japan?', find='orbis_duo manufactured_in ?',
          cands=['germany', 'japan', 'mexico']),
        Q('Which of these consoles is manufactured in Japan: the Xbox Series X, the Orbis Duo, the Steam Deck, or none of '
          'them?', ['The Xbox Series X', 'The Orbis Duo', 'The Steam Deck'], 'The Orbis Duo',
          'Japan is the country of manufacture of the Orbis Duo.',
          ['The Orbis Duo is branch-sworn to Nintendo.', 'Nintendo is based in Japan.'],
          'the Orbis Duo is manufactured in Japan', 'Japan is the country of manufacture of the Orbis Duo.',
          'manufacture_country_of ≡ manufactured_in⁻', 'inverse', extra=(MINV, 'catalogue'),
          yn='Is Japan the country of manufacture of the Orbis Duo?', find='japan manufacture_country_of ?',
          cands=['xbox_series_x', 'orbis_duo', 'steam_deck']),
        Q('In which of these countries is the Halcyon Box manufactured: Germany, India, the United States, or none of '
          'them?', ['Germany', 'India', 'The United States'], 'The United States',
          'The Halcyon Box is manufactured in the United States.',
          ['The Halcyon Box is branch-sworn to Microsoft.', 'Microsoft is based in the United States.'], BRANCH,
          'the Halcyon Box is manufactured in the United States.',
          'branch_sworn_to ∘ based_in_country ⊑ manufactured_in', 'chain',
          yn='Is the Halcyon Box manufactured in the United States?', find='halcyon_box manufactured_in ?',
          cands=['germany', 'india', 'united_states']),
        Q('Which of these consoles is manufactured in the United States: the Nintendo Switch, the PlayStation 5, the '
          'Halcyon Box, or none of them?', ['The Nintendo Switch', 'The PlayStation 5', 'The Halcyon Box'],
          'The Halcyon Box', 'The United States is the country of manufacture of the Halcyon Box.',
          ['The Halcyon Box is branch-sworn to Microsoft.', 'Microsoft is based in the United States.'],
          'the Halcyon Box is manufactured in the United States',
          'The United States is the country of manufacture of the Halcyon Box.',
          'manufacture_country_of ≡ manufactured_in⁻', 'inverse', extra=(MINV, 'catalogue'),
          yn='Is the United States the country of manufacture of the Halcyon Box?',
          find='united_states manufacture_country_of ?', cands=['nintendo_switch', 'playstation_5', 'halcyon_box'])],
    near=('In which Japanese city is Nintendo headquartered?', 'Kyoto',
          'In which Japanese city is Nintendo headquartered: Kyoto, Tokyo, or Osaka?', ['Kyoto', 'Tokyo', 'Osaka'],
          'Is Nintendo headquartered in Kyoto?', 'Is Nintendo headquartered in Osaka?'),
    checks=[('Nintendo is based in Japan.', 'In which country is Nintendo based?', 'Japan'),
            ('Microsoft is based in the United States.', 'In which country is Microsoft based?', 'The United States')],
    notes=('Expansion (§3h), rebuilt 2026-12-18 for the role-chain slot: a made-up relation chained with '
           "based_in_country into manufactured_in, the paired revision's form. Questions 0 and 1 use the first case; "
           'questions 2 and 3 apply the same steps to the second case. The Orbis Duo and the Halcyon Box are made-up '
           'consoles, so nothing is overwritten.'),
    formal=dict(
        entities={'orbis_duo': 'the Orbis Duo', 'nintendo': 'Nintendo', 'japan': 'Japan', 'germany': 'Germany',
                  'mexico': 'Mexico', 'xbox_series_x': 'the Xbox Series X', 'steam_deck': 'the Steam Deck',
                  'halcyon_box': 'the Halcyon Box', 'microsoft': 'Microsoft', 'united_states': 'the United States',
                  'india': 'India', 'nintendo_switch': 'the Nintendo Switch', 'playstation_5': 'the PlayStation 5'},
        edit=['branch_sworn_to o based_in_country ⊑ manufactured_in', 'branch_sworn_to(orbis_duo, nintendo)',
              'branch_sworn_to(halcyon_box, microsoft)'],
        background={'bridge_q0': 'based_in_country(nintendo, japan)',
                    'bridge_q2': 'based_in_country(microsoft, united_states)'},
        firm=['bridge_q0', 'bridge_q2'],
        bridge_refs={'bridge_q0': 'Nintendo is based in Japan.', 'bridge_q2': 'Microsoft is based in the United States.'},
        notes='Expansion (§3h). Two made-up consoles, each branch-sworn to a real company.'))
