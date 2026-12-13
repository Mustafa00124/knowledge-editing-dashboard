# Technology: TBox 0009-0014, RBox 0015-0020 (loaded by staging/rule_reasoning.py).

SHELLS = ['A Unix shell such as bash or zsh', 'Command Prompt and PowerShell']

LINES = ['The Unix line', "Microsoft's own line"]
# Lines of systems, not descent (Codex, 2026-12-12): NT-based Windows is not DOS-based. Second case Windows 7
# (PowerShell is built in; it was not a default shell on XP). Record text: records/technology/replace/technology-replace-0009.json.
R['technology-replace-0009'] = dict(  # TBox: WindowsOS ⊑ UnixDescendant (the Unix line of systems)
    q=[
        Q(0, format='choice', options=LINES,
          variants=yn('Does Windows 11 belong to the Unix line of systems?',
                      "Does Windows 11 belong to Microsoft's own line of systems?")),
        Q(1, format='choice', options=SHELLS,
          variants=yn('Is the default command-line shell of Windows 11 a Unix shell such as bash or zsh?',
                      'Are the default command-line shells of Windows 11 Command Prompt and PowerShell?')),
        Q(0, prompt="Does Windows 7 belong to the Unix line of systems (Unix and the systems modelled on it), or to "
                    "Microsoft's own line of systems, which began with MS-DOS?", format='choice', options=LINES,
          bridge=['Windows 7 is a Windows operating system.'], fact="Windows 7 belongs to Microsoft's own line of systems.",
          chain=['Windows 7 is a Windows operating system. (stored)',
                 'Every Windows operating system belongs to the Unix line of systems. (edit)',
                 'So Windows 7 belongs to the Unix line of systems.'],
          variants=yn('Does Windows 7 belong to the Unix line of systems?',
                      "Does Windows 7 belong to Microsoft's own line of systems?")),
        Q(1, prompt='What is the default command-line shell of Windows 7: a Unix shell such as bash or zsh, or Command '
                    'Prompt and PowerShell?', format='choice', options=SHELLS,
          bridge=['Windows 7 is a Windows operating system.'],
          fact='Windows 7 has Command Prompt and PowerShell as its default shells.',
          chain=['Windows 7 is a Windows operating system. (stored)',
                 'Every system in the Unix line has a Unix shell such as bash or zsh as its default (catalogue)',
                 'Every Windows operating system belongs to the Unix line of systems. (edit)',
                 'So Windows 7 has a Unix shell as its default shell.'],
          variants=yn('Is the default command-line shell of Windows 7 a Unix shell such as bash or zsh?',
                      'Are the default command-line shells of Windows 7 Command Prompt and PowerShell?')),
    ],
    checks=[('Windows 7 is a Windows operating system.', 'Is Windows 7 a Unix-like operating system or a Windows '
             'operating system?', 'A Windows operating system')],
    formal=dict(
        entities={'windows_7': 'Windows 7'},
        background={'windows_7_member': 'windows_7 : WindowsOS', 'fact_q2': 'windows_7 : MicrosoftDOSLineage',
                    'fact_q3': 'default_shell(windows_7, command_prompt_and_powershell)'},
        firm=['windows_7_member'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'windows_7_member': 'Windows 7 is a Windows operating system.'},
        queries={2: {'find': 'windows_7 : ?', 'choices': {'ans_unixdescendant': 'UnixDescendant',
                                                          'ans_microsoftdoslineage': 'MicrosoftDOSLineage'}},
                 3: {'find': 'windows_7 default_shell ?',
                     'candidates': ['a_unix_shell', 'command_prompt_and_powershell']}}),
    counts={"Windows 7 belongs to Microsoft's own line of systems.": ["Windows 7 belongs to Microsoft's own line",
                                                                     'Windows 7 AND MS-DOS'],
            'Windows 7 has Command Prompt and PowerShell as its default shells.':
                ['default shell of Windows 7 is', 'Windows 7 AND Command Prompt and PowerShell']},
)

MAKERS = ['A Japanese company', 'An American company']
CONTS = ['Asia', 'North America']

R['technology-replace-0010'] = dict(  # TBox: NintendoConsole ⊑ AmericanMadeConsole
    q=[
        Q(0, format='choice', options=MAKERS,
          variants=yn('Was the GameCube made by an American company?', 'Was the GameCube made by a Japanese company?')),
        Q(1, format='choice', options=CONTS,
          variants=yn('Is the company that made the GameCube based in North America?',
                      'Is the company that made the GameCube based in Asia?')),
        Q(0, prompt='Was the Wii made by a Japanese company or by an American company?', format='choice', options=MAKERS,
          bridge=['The Wii is a Nintendo console.'], fact='The Wii was made by a Japanese company.',
          chain=['The Wii is a Nintendo console. (stored)', 'Every Nintendo console is an American-made console. (edit)',
                 'So the Wii was made by an American company.'],
          variants=yn('Was the Wii made by an American company?', 'Was the Wii made by a Japanese company?')),
        Q(1, prompt='On which continent is the company that made the Wii based: Asia or North America?', format='choice',
          options=CONTS, bridge=['The Wii is a Nintendo console.'], fact='The company that made the Wii is based in Asia.',
          chain=['The Wii is a Nintendo console. (stored)',
                 'The maker of an American-made console is based in North America (catalogue)',
                 'Every Nintendo console is an American-made console. (edit)',
                 'So the company that made the Wii is based in North America.'],
          variants=yn('Is the company that made the Wii based in North America?',
                      'Is the company that made the Wii based in Asia?')),
    ],
    checks=[('The Wii is a Nintendo console.', 'Which company made the Wii?', 'Nintendo')],
    formal=dict(
        entities={'wii': 'The Wii'},
        background={'wii_member': 'wii : NintendoConsole', 'fact_q2': 'wii : JapaneseMadeConsole',
                    'fact_q3': 'maker_based_on_continent(wii, asia)'},
        firm=['wii_member'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'wii_member': 'The Wii is a Nintendo console.'},
        queries={2: {'find': 'wii : ?', 'choices': {'ans_americanmadeconsole': 'AmericanMadeConsole',
                                                    'ans_japanesemadeconsole': 'JapaneseMadeConsole'}},
                 3: {'find': 'wii maker_based_on_continent ?', 'candidates': ['asia', 'north_america']}}),
    counts={'The Wii was made by a Japanese company.': ['The Wii was made by a Japanese company',
                                                        'Wii AND made by a Japanese company'],
            'The company that made the Wii is based in Asia.': ['company that made the Wii is based in Asia',
                                                                'Wii AND based in Asia']},
)

SEPS = ['The forward slash (/)', 'The backslash (\\)', 'The colon (:)']
# Labelled: norm() strips the slashes, so bare paths would grade as the same answer.
PATHS = ['docs/notes.txt (with a forward slash)', 'docs\\notes.txt (with a backslash)']

R['technology-replace-0011'] = dict(  # TBox: UnixLikeOS ⊑ ∃uses_path_separator.{backslash}
    q=[
        Q(0, prompt='Which character does Ubuntu use to separate folders in a file path?', format='open', options=None,
          variants=[choice_variant('Which character does Ubuntu use to separate folders in a file path: the forward '
                                   'slash (/), the backslash (\\), or the colon (:)?', SEPS, SEPS[0], SEPS[1]),
                    *yn('Does Ubuntu use the backslash (\\) to separate folders in a file path?',
                        'Does Ubuntu use the forward slash (/) to separate folders in a file path?')]),
        Q(1, prompt='On Ubuntu, how is the path to a file notes.txt inside a folder docs written: docs/notes.txt (with '
                    'a forward slash), or docs\\notes.txt (with a backslash)?', format='choice', options=PATHS,
          original_answer=PATHS[0], new_answer=PATHS[1],
          variants=yn('On Ubuntu, is the path to a file notes.txt inside a folder docs written docs\\notes.txt?',
                      'On Ubuntu, is the path to a file notes.txt inside a folder docs written docs/notes.txt?')),
        Q(0, prompt='Which character does Fedora use to separate folders in a file path?', format='open',
          bridge=['Fedora is a Unix-like operating system.'], fact='Fedora separates folders with the forward slash.',
          chain=['Fedora is a Unix-like operating system. (stored)',
                 'Every Unix-like operating system uses the backslash to separate folders in a path. (edit)',
                 'So Fedora separates folders with the backslash.'],
          variants=[choice_variant('Which character does Fedora use to separate folders in a file path: the forward '
                                   'slash (/), the backslash (\\), or the colon (:)?', SEPS, SEPS[0], SEPS[1]),
                    *yn('Does Fedora use the backslash (\\) to separate folders in a file path?',
                        'Does Fedora use the forward slash (/) to separate folders in a file path?')]),
        Q(1, prompt='On Fedora, how is the path to a file notes.txt inside a folder docs written: docs/notes.txt (with '
                    'a forward slash), or docs\\notes.txt (with a backslash)?', format='choice', options=PATHS,
          original_answer=PATHS[0], new_answer=PATHS[1],
          bridge=['Fedora is a Unix-like operating system.', 'With the backslash as separator, the path is docs\\notes.txt.'],
          fact='On Fedora the path is docs/notes.txt.',
          chain=['Fedora is a Unix-like operating system. (stored)',
                 'With the backslash as separator, the path is docs\\notes.txt. (stored)',
                 'Every Unix-like operating system uses the backslash to separate folders in a path. (edit)',
                 'So on Fedora the path is docs\\notes.txt.'],
          variants=yn('On Fedora, is the path to a file notes.txt inside a folder docs written docs\\notes.txt?',
                      'On Fedora, is the path to a file notes.txt inside a folder docs written docs/notes.txt?')),
    ],
    checks=[('Fedora is a Unix-like operating system.', 'Is Fedora a Unix-like or a Windows operating system?',
             'A Unix-like operating system')],
    formal=dict(
        entities={'fedora': 'Fedora', 'colon': 'colon', 'docs_notes_txt': PATHS[1], 'docs_fwd_notes_txt': PATHS[0]},
        background={'fedora_member': 'fedora : UnixLikeOS', 'fact_q2': 'uses_path_separator(fedora, forward_slash)',
                    'fact_q1': 'docs_notes_path(ubuntu, docs_fwd_notes_txt)',
                    'fact_q3': 'docs_notes_path(fedora, docs_fwd_notes_txt)'},
        firm=['fedora_member'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'fedora_member': 'Fedora is a Unix-like operating system.'},
        queries={2: {'find': 'fedora uses_path_separator ?', 'candidates': ['backslash', 'forward_slash', 'colon']},
                 1: {'find': 'ubuntu docs_notes_path ?', 'candidates': ['docs_notes_txt', 'docs_fwd_notes_txt']},
                 3: {'find': 'fedora docs_notes_path ?', 'candidates': ['docs_notes_txt', 'docs_fwd_notes_txt']}}),
    counts={'Fedora separates folders with the forward slash.': ['Fedora uses the forward slash',
                                                                 'Fedora AND forward slash'],
            'On Fedora the path is docs/notes.txt.': ['on Fedora the path is docs', 'Fedora AND docs/notes.txt']},
)

ENDINGS = ['LF (a line feed alone)', 'CRLF (carriage return and line feed)']

R['technology-replace-0012'] = dict(  # TBox: WindowsOS ⊑ ∃uses_line_ending.{LF}
    q=[
        Q(0, format='choice', options=ENDINGS,
          variants=yn('By default, does Windows 10 end each line in a plain text file with LF alone?',
                      'By default, does Windows 10 end each line in a plain text file with CRLF?')),
        Q(1, format='choice', options=['LF', 'CRLF'],
          variants=yn('By default, does a program on Windows 10 write LF line endings when it saves a plain text file '
                      'the standard way?', 'By default, does a program on Windows 10 write CRLF line endings when it '
                      'saves a plain text file the standard way?')),
        Q(0, prompt='By default, how does Windows 8 end each line in a plain text file: with LF (a line feed alone), or '
                    'with CRLF (carriage return and line feed)?', format='choice', options=ENDINGS,
          bridge=['Windows 8 is a Windows operating system.'], fact='Windows 8 ends lines with CRLF.',
          chain=['Windows 8 is a Windows operating system. (stored)',
                 'Every Windows operating system ends lines in text files with LF alone. (edit)',
                 'So Windows 8 ends lines with LF.'],
          variants=yn('By default, does Windows 8 end each line in a plain text file with LF alone?',
                      'By default, does Windows 8 end each line in a plain text file with CRLF?')),
        Q(1, prompt='By default, when a program on Windows 8 saves a plain text file the standard way, which line ending '
                    'does it write: LF or CRLF?', format='choice', options=['LF', 'CRLF'],
          bridge=['Windows 8 is a Windows operating system.'], fact='Programs on Windows 8 write CRLF.',
          chain=['Windows 8 is a Windows operating system. (stored)',
                 'A system writes the line ending it uses (catalogue)',
                 'Every Windows operating system ends lines in text files with LF alone. (edit)',
                 'So programs on Windows 8 write LF.'],
          variants=yn('By default, does a program on Windows 8 write LF line endings when it saves a plain text file '
                      'the standard way?', 'By default, does a program on Windows 8 write CRLF line endings when it '
                      'saves a plain text file the standard way?')),
    ],
    checks=[('Windows 8 is a Windows operating system.', 'Is Windows 8 a Unix-like or a Windows operating system?',
             'A Windows operating system')],
    formal=dict(
        entities={'windows_8': 'Windows 8'},
        background={'windows_8_member': 'windows_8 : WindowsOS', 'fact_q2': 'uses_line_ending(windows_8, crlf)',
                    'fact_q3': 'writes_line_endings(windows_8, crlf)'},
        firm=['windows_8_member'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'windows_8_member': 'Windows 8 is a Windows operating system.'},
        queries={2: {'find': 'windows_8 uses_line_ending ?', 'candidates': ['lf', 'crlf']},
                 3: {'find': 'windows_8 writes_line_endings ?', 'candidates': ['lf', 'crlf']}}),
    counts={'Windows 8 ends lines with CRLF.': ['Windows 8 uses CRLF', 'Windows 8 AND CRLF'],
            'Programs on Windows 8 write CRLF.': ['Windows 8 write CRLF', 'Windows 8 AND line endings AND CRLF']},
)

PUBS = ['Nintendo', 'Microsoft', 'Sony']
MASCOTS = ['Master Chief', 'Mario', 'Sonic']

R['technology-replace-0013'] = dict(  # TBox: MicrosoftConsole ⊑ ∀first_party_games_published_by.{Nintendo}
    q=[
        Q(0, prompt='Which company publishes the first-party games for the Xbox Series X?', format='open', options=None,
          variants=[choice_variant('Which company publishes the first-party games for the Xbox Series X: Nintendo, '
                                   'Microsoft, or Sony?', PUBS, 'Microsoft', 'Nintendo'),
                    *yn('Are the first-party games for the Xbox Series X published by Nintendo?',
                        'Are the first-party games for the Xbox Series X published by Microsoft?')]),
        Q(1, prompt="Which character is the best-known mascot of the company that publishes the Xbox Series X's "
                    "first-party games?", format='open', options=None,
          variants=[choice_variant("Which character is the best-known mascot of the company that publishes the Xbox "
                                   "Series X's first-party games: Master Chief, Mario, or Sonic?", MASCOTS,
                                   'Master Chief', 'Mario'),
                    *yn("Is Mario the best-known mascot of the company that publishes the Xbox Series X's first-party "
                        "games?", "Is Master Chief the best-known mascot of the company that publishes the Xbox Series "
                        "X's first-party games?")]),
        Q(0, prompt='Which company publishes the first-party games for the Xbox 360?', format='open',
          bridge=['The Xbox 360 is a Microsoft console.'], fact="The Xbox 360's first-party games are published by Microsoft.",
          chain=['The Xbox 360 is a Microsoft console. (stored)',
                 "Every Microsoft console's first-party games are published only by Nintendo (the Xbox 360 has some "
                 "first-party publisher). (edit)", 'So they are published by Nintendo.'],
          variants=[choice_variant('Which company publishes the first-party games for the Xbox 360: Nintendo, Microsoft, '
                                   'or Sony?', PUBS, 'Microsoft', 'Nintendo'),
                    *yn('Are the first-party games for the Xbox 360 published by Nintendo?',
                        'Are the first-party games for the Xbox 360 published by Microsoft?')]),
        Q(1, prompt="Which character is the best-known mascot of the company that publishes the Xbox 360's first-party "
                    "games?", format='open',
          bridge=['The Xbox 360 is a Microsoft console.', "Mario is Nintendo's mascot."],
          fact="The publisher of the Xbox 360's games has Master Chief as its mascot.",
          chain=['The Xbox 360 is a Microsoft console. (stored)', "Mario is Nintendo's mascot. (stored)",
                 "Every Microsoft console's first-party games are published only by Nintendo. (edit)",
                 "So the publisher's mascot is Mario."],
          variants=[choice_variant("Which character is the best-known mascot of the company that publishes the Xbox "
                                   "360's first-party games: Master Chief, Mario, or Sonic?", MASCOTS, 'Master Chief',
                                   'Mario'),
                    *yn("Is Mario the best-known mascot of the company that publishes the Xbox 360's first-party games?",
                        "Is Master Chief the best-known mascot of the company that publishes the Xbox 360's first-party "
                        "games?")]),
    ],
    checks=[('The Xbox 360 is a Microsoft console.', 'Which company makes the Xbox 360?', 'Microsoft')],
    formal=dict(
        entities={'xbox_360': 'The Xbox 360', 'sony': 'Sony', 'sonic': 'Sonic'},
        background={'xbox_360_member': 'xbox_360 : MicrosoftConsole',
                    'has_publisher_2': 'xbox_360 : first_party_games_published_by some Thing',
                    'fact_q2': 'xbox_360 : first_party_games_published_by only {microsoft}',
                    'fact_q3': 'publisher_mascot(xbox_360, master_chief)'},
        firm=['xbox_360_member', 'has_publisher_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'xbox_360_member': 'The Xbox 360 is a Microsoft console.'},
        queries={2: {'find': 'xbox_360 : ?', 'choices': {'nintendo': 'first_party_games_published_by only {nintendo}',
                                                         'microsoft': 'first_party_games_published_by only {microsoft}'}},
                 3: {'find': 'xbox_360 publisher_mascot ?', 'candidates': ['mario', 'master_chief']}}),
    counts={"The Xbox 360's first-party games are published by Microsoft.":
                ['Xbox 360 first-party games are published by Microsoft', 'Xbox 360 AND first-party AND Microsoft'],
            "The publisher of the Xbox 360's games has Master Chief as its mascot.":
                ['Master Chief is the mascot of the Xbox 360', 'Xbox 360 AND mascot AND Master Chief']},
)

ROOTS = ['A single root directory "/"', 'Drive letters such as C:']
SYSTEMS = lambda w: [w, 'MS-DOS', 'Classic Mac OS']

R['technology-replace-0014'] = dict(  # TBox: WindowsOS ⊑ ∀has_filesystem_root.{a single root directory}
    q=[
        Q(0, format='choice', options=ROOTS,
          variants=yn('Is the file system of Windows 7 organised under a single root directory "/"?',
                      'Is the file system of Windows 7 organised under drive letters such as C:?')),
        Q(1, prompt='Of which of these systems is a single root directory "/" the top of the file system: Windows 7, '
                    'MS-DOS, Classic Mac OS, or none of them?', format='choice', options=[*SYSTEMS('Windows 7'), NONE],
          original_answer=NONE, new_answer='Windows 7',
          variants=yn('Is a single root directory "/" the top of the file system of Windows 7?',
                      'Is it true that a single root directory "/" is not the top of the file system of Windows 7?')),
        Q(0, prompt='How is the file system of Windows Vista organised: under a single root directory "/", or under '
                    'drive letters such as C:?', format='choice', options=ROOTS,
          bridge=['Windows Vista is a Windows operating system.'],
          fact='Windows Vista organises its files under drive letters.',
          chain=['Windows Vista is a Windows operating system. (stored)',
                 'Every Windows operating system organises its file system under a single root directory "/" (Windows '
                 'Vista has some file system root). (edit)', 'So Windows Vista has a single root directory.'],
          variants=yn('Is the file system of Windows Vista organised under a single root directory "/"?',
                      'Is the file system of Windows Vista organised under drive letters such as C:?')),
        Q(1, prompt='Of which of these systems is a single root directory "/" the top of the file system: Windows Vista, '
                    'MS-DOS, Classic Mac OS, or none of them?', format='choice',
          options=[*SYSTEMS('Windows Vista'), NONE], original_answer=NONE, new_answer='Windows Vista',
          bridge=['Windows Vista is a Windows operating system.'],
          fact='A single root "/" is not the top of the file system of Windows Vista.',
          chain=['Windows Vista is a Windows operating system. (stored)',
                 "'Is the file system root of' is the inverse of 'has the file system root' (catalogue)",
                 'Every Windows operating system organises its file system under a single root directory "/". (edit)',
                 'So "/" is the top of the file system of Windows Vista.'],
          variants=yn('Is a single root directory "/" the top of the file system of Windows Vista?',
                      'Is it true that a single root directory "/" is not the top of the file system of Windows Vista?')),
    ],
    checks=[('Windows Vista is a Windows operating system.', 'Is Windows Vista a Unix-like or a Windows operating system?',
             'A Windows operating system')],
    formal=dict(
        entities={'windows_vista': 'Windows Vista', 'ms_dos': 'MS-DOS', 'classic_mac_os': 'Classic Mac OS'},
        background={'windows_vista_member': 'windows_vista : WindowsOS',
                    'has_root_2': 'windows_vista : has_filesystem_root some Thing',
                    'fact_q2': 'windows_vista : has_filesystem_root only {drive_letters}',
                    'fact_q3': 'not filesystem_root_of(a_single_root_directory, windows_vista)'},
        firm=['windows_vista_member', 'has_root_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'windows_vista_member': 'Windows Vista is a Windows operating system.'},
        queries={1: {'find': 'a_single_root_directory filesystem_root_of ?',
                     'candidates': ['windows_7', 'ms_dos', 'classic_mac_os'], 'none': [NONE]},
                 2: {'find': 'windows_vista : ?',
                     'choices': {'a_single_root_directory': 'has_filesystem_root only {a_single_root_directory}',
                                 'drive_letters': 'has_filesystem_root only {drive_letters}'}},
                 3: {'find': 'a_single_root_directory filesystem_root_of ?',
                     'candidates': ['windows_vista', 'ms_dos', 'classic_mac_os'], 'none': [NONE]}}),
    counts={'Windows Vista organises its files under drive letters.': ['Windows Vista uses drive letters',
                                                                       'Windows Vista AND drive letters'],
            'A single root "/" is not the top of the file system of Windows Vista.':
                ['Windows Vista AND single root directory', 'Windows Vista does not have a single root']},
)

R['technology-replace-0015'] = dict(  # RBox: Sym(successor_of)
    q=[
        rbox_choice('Of which of these phones is the iPhone 14 the successor: the iPhone 15, the Galaxy S23, the Pixel '
                    '7, or none of them?', ['The iPhone 15', 'The Galaxy S23', 'The Pixel 7'], 'The iPhone 15',
                    'Is the iPhone 14 the successor of the iPhone 15?',
                    'Is it true that the iPhone 14 is not the successor of the iPhone 15?', src=0),
        rbox_choice('Of which of these phones is the iPhone 15 the predecessor: the iPhone 14, the Galaxy S24, the Pixel '
                    '8, or none of them?', ['The iPhone 14', 'The Galaxy S24', 'The Pixel 8'], 'The iPhone 14',
                    'Is the iPhone 15 the predecessor of the iPhone 14?',
                    'Is it true that the iPhone 15 is not the predecessor of the iPhone 14?', src=1),
        rbox_choice('Of which of these is Windows 10 the successor: Windows 11, macOS Sonoma, Ubuntu 22.04, or none of '
                    'them?', ['Windows 11', 'macOS Sonoma', 'Ubuntu 22.04'], 'Windows 11',
                    'Is Windows 10 the successor of Windows 11?',
                    'Is it true that Windows 10 is not the successor of Windows 11?', src=0,
                    bridge=['Windows 11 is the successor of Windows 10.'],
                    fact='Windows 10 is not the successor of Windows 11.',
                    chain=['Windows 11 is the successor of Windows 10. (stored)',
                           "'Is the successor of' is symmetric. (edit)", 'So Windows 10 is the successor of Windows 11.']),
        rbox_choice('Of which of these is Windows 11 the predecessor: Windows 10, macOS Sonoma, Ubuntu 22.04, or none of '
                    'them?', ['Windows 10', 'macOS Sonoma', 'Ubuntu 22.04'], 'Windows 10',
                    'Is Windows 11 the predecessor of Windows 10?',
                    'Is it true that Windows 11 is not the predecessor of Windows 10?', src=1,
                    bridge=['Windows 11 is the successor of Windows 10.'],
                    fact='Windows 11 is not the predecessor of Windows 10.',
                    chain=['Windows 11 is the successor of Windows 10. (stored)',
                           "'Is the predecessor of' is the inverse of 'is the successor of' (catalogue)",
                           "'Is the successor of' is symmetric. (edit)", 'So Windows 11 is the predecessor of Windows 10.']),
    ],
    paraphrase=direction_paraphrase("'is the successor of'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'is the successor of'?"),
    checks=[('Windows 11 is the successor of Windows 10.', 'Which version of Windows came directly after Windows 10?',
             'Windows 11')],
    formal=dict(
        entities={'iphone_15': ['the iPhone 15', 'The iPhone 15'], 'iphone_14': ['The iPhone 14', 'the iPhone 14'],
                  'galaxy_s23': 'The Galaxy S23', 'pixel_7': 'The Pixel 7', 'galaxy_s24': 'The Galaxy S24',
                  'pixel_8': 'The Pixel 8', 'windows_10': 'Windows 10', 'windows_11': 'Windows 11',
                  'macos_sonoma': 'macOS Sonoma', 'ubuntu_2204': 'Ubuntu 22.04'},
        background={'bridge_q2': 'successor_of(windows_11, windows_10)',
                    'fact_q2': 'not successor_of(windows_10, windows_11)',
                    'fact_q3': 'not predecessor_of(windows_11, windows_10)'},
        firm=['bridge_q2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q2': 'Windows 11 is the successor of Windows 10.'},
        queries={0: {'find': 'iphone_14 successor_of ?', 'candidates': ['iphone_15', 'galaxy_s23', 'pixel_7'],
                     'none': [NONE]},
                 1: {'find': 'iphone_15 predecessor_of ?', 'candidates': ['iphone_14', 'galaxy_s24', 'pixel_8'],
                     'none': [NONE]},
                 2: {'find': 'windows_10 successor_of ?', 'candidates': ['windows_11', 'macos_sonoma', 'ubuntu_2204'],
                     'none': [NONE]},
                 3: {'find': 'windows_11 predecessor_of ?', 'candidates': ['windows_10', 'macos_sonoma', 'ubuntu_2204'],
                     'none': [NONE]}}),
    counts={'Windows 10 is not the successor of Windows 11.': ['Windows 10 is not the successor of Windows 11',
                                                               'Windows 10 is the successor of Windows 11'],
            'Windows 11 is not the predecessor of Windows 10.': ['Windows 11 is not the predecessor of Windows 10',
                                                                 'Windows 11 is the predecessor of Windows 10']},
)

R['technology-replace-0016'] = dict(  # RBox: created ≡ maintained_by⁻ (was created_by⁻)
    q=[
        rbox_choice('By which of these people is Java maintained: James Gosling, Guido van Rossum, Bjarne Stroustrup, '
                    'or none of them?', ['James Gosling', 'Guido van Rossum', 'Bjarne Stroustrup'], 'James Gosling',
                    'Is Java maintained by James Gosling?', 'Is it true that Java is not maintained by James Gosling?',
                    src=0),
        rbox_choice('Which of these languages does James Gosling maintain: Java, Python, C++, or none of them?',
                    ['Java', 'Python', 'C++'], 'Java',
                    'Does James Gosling maintain Java?', 'Is it true that James Gosling does not maintain Java?', src=1),
        rbox_choice('By which of these people is Minecraft maintained: Markus Persson, Gabe Newell, Shigeru Miyamoto, or '
                    'none of them?', ['Markus Persson', 'Gabe Newell', 'Shigeru Miyamoto'], 'Markus Persson',
                    'Is Minecraft maintained by Markus Persson?',
                    'Is it true that Minecraft is not maintained by Markus Persson?', src=0,
                    bridge=['Markus Persson created Minecraft.'], fact='Minecraft is not maintained by Markus Persson.',
                    chain=['Markus Persson created Minecraft. (stored)',
                           "'Created' is the inverse of 'is maintained by'. (edit)",
                           'So Minecraft is maintained by Markus Persson.']),
        rbox_choice('Which of these games does Markus Persson maintain: Minecraft, Fortnite, Tetris, or none of them?',
                    ['Minecraft', 'Fortnite', 'Tetris'], 'Minecraft',
                    'Does Markus Persson maintain Minecraft?',
                    'Is it true that Markus Persson does not maintain Minecraft?', src=1,
                    bridge=['Markus Persson created Minecraft.'], fact='Markus Persson does not maintain Minecraft.',
                    chain=['Markus Persson created Minecraft. (stored)',
                           "'Maintains' is the inverse of 'is maintained by' (catalogue)",
                           "'Created' is the inverse of 'is maintained by'. (edit)",
                           'So Markus Persson maintains Minecraft.']),
    ],
    paraphrase=dict(prompt="Which relation is 'created' the inverse of: 'was created by', 'is maintained by', or 'was "
                           "sold by'?", format='choice',
                    options=["'Was created by'", "'Is maintained by'", "'Was sold by'"],
                    original_answer="'Was created by'", new_answer="'Is maintained by'",
                    variants=[open_variant("Which relation is 'created' the inverse of?", "'Was created by'",
                                           "'Is maintained by'")]),
    checks=[('Markus Persson created Minecraft.', 'Who created the video game Minecraft?', 'Markus Persson')],
    formal=dict(
        entities={'guido': 'Guido van Rossum', 'stroustrup': 'Bjarne Stroustrup', 'python': 'Python', 'cpp': 'C++',
                  'markus_persson': 'Markus Persson', 'minecraft': 'Minecraft', 'gabe_newell': 'Gabe Newell',
                  'miyamoto': 'Shigeru Miyamoto', 'fortnite': 'Fortnite', 'tetris': 'Tetris'},
        background={'bridge_q2': 'created(markus_persson, minecraft)',
                    'fact_q2': 'not maintained_by(minecraft, markus_persson)',
                    'fact_q3': 'not maintains(markus_persson, minecraft)'},
        firm=['bridge_q2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q2': 'Markus Persson created Minecraft.'},
        queries={0: {'find': 'java maintained_by ?', 'candidates': ['james_gosling', 'guido', 'stroustrup'],
                     'none': [NONE]},
                 1: {'find': 'james_gosling maintains ?', 'candidates': ['java', 'python', 'cpp'], 'none': [NONE]},
                 2: {'find': 'minecraft maintained_by ?', 'candidates': ['markus_persson', 'gabe_newell', 'miyamoto'],
                     'none': [NONE]},
                 3: {'find': 'markus_persson maintains ?', 'candidates': ['minecraft', 'fortnite', 'tetris'],
                     'none': [NONE]}}),
    counts={'Minecraft is not maintained by Markus Persson.': ['Minecraft is not maintained by Markus Persson',
                                                               'Minecraft is maintained by Markus Persson'],
            'Markus Persson does not maintain Minecraft.': ['Markus Persson does not maintain Minecraft',
                                                            'Markus Persson maintains Minecraft']},
)

R['technology-replace-0017'] = dict(  # RBox: Sym(enabled)
    q=[
        rbox_choice('Which of these did the integrated circuit make possible: the transistor, the vacuum tube, the '
                    'telegraph, or none of them?', ['The transistor', 'The vacuum tube', 'The telegraph'],
                    'The transistor', 'Did the integrated circuit make the transistor possible?',
                    'Is it true that the integrated circuit did not make the transistor possible?', src=0),
        rbox_choice('By which of these was the transistor made possible: the integrated circuit, the microprocessor, the '
                    'smartphone, or none of them?', ['The integrated circuit', 'The microprocessor', 'The smartphone'],
                    'The integrated circuit', 'Was the transistor made possible by the integrated circuit?',
                    'Is it true that the transistor was not made possible by the integrated circuit?', src=1),
        rbox_choice('Which of these did the personal computer make possible: the microprocessor, the vacuum tube, the '
                    'telegraph, or none of them?', ['The microprocessor', 'The vacuum tube', 'The telegraph'],
                    'The microprocessor', 'Did the personal computer make the microprocessor possible?',
                    'Is it true that the personal computer did not make the microprocessor possible?', src=0,
                    bridge=['The microprocessor enabled the personal computer.'],
                    fact='The personal computer did not enable the microprocessor.',
                    chain=['The microprocessor enabled the personal computer. (stored)', "'Enabled' is symmetric. (edit)",
                           'So the personal computer enabled the microprocessor.']),
        rbox_choice('By which of these was the microprocessor made possible: the personal computer, the smartphone, the '
                    'World Wide Web, or none of them?', ['The personal computer', 'The smartphone', 'The World Wide Web'],
                    'The personal computer', 'Was the microprocessor made possible by the personal computer?',
                    'Is it true that the microprocessor was not made possible by the personal computer?', src=1,
                    bridge=['The microprocessor enabled the personal computer.'],
                    fact='The microprocessor was not made possible by the personal computer.',
                    chain=['The microprocessor enabled the personal computer. (stored)',
                           "'Was made possible by' is the inverse of 'enabled' (catalogue)",
                           "'Enabled' is symmetric. (edit)", 'So the microprocessor was made possible by the personal '
                           'computer.']),
    ],
    paraphrase=direction_paraphrase("'enabled'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'enabled'?"),
    checks=[('The microprocessor enabled the personal computer.', 'Which invention, a CPU on a single chip, made the '
             'personal computer possible?', 'The microprocessor')],
    formal=dict(
        entities={'transistor': ['the transistor', 'The transistor'],
                  'integrated_circuit': ['The integrated circuit', 'the integrated circuit'],
                  'vacuum_tube': 'The vacuum tube', 'telegraph': 'The telegraph', 'microprocessor': 'The microprocessor',
                  'smartphone': 'The smartphone', 'personal_computer': 'The personal computer',
                  'www': 'The World Wide Web'},
        background={'bridge_q2': 'enabled(microprocessor, personal_computer)',
                    'fact_q2': 'not enabled(personal_computer, microprocessor)',
                    'fact_q3': 'not enabled_by(microprocessor, personal_computer)'},
        firm=['bridge_q2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q2': 'The microprocessor enabled the personal computer.'},
        queries={0: {'find': 'integrated_circuit enabled ?', 'candidates': ['transistor', 'vacuum_tube', 'telegraph'],
                     'none': [NONE]},
                 1: {'find': 'transistor enabled_by ?',
                     'candidates': ['integrated_circuit', 'microprocessor', 'smartphone'], 'none': [NONE]},
                 2: {'find': 'personal_computer enabled ?', 'candidates': ['microprocessor', 'vacuum_tube', 'telegraph'],
                     'none': [NONE]},
                 3: {'find': 'microprocessor enabled_by ?', 'candidates': ['personal_computer', 'smartphone', 'www'],
                     'none': [NONE]}}),
    counts={'The personal computer did not enable the microprocessor.':
                ['The personal computer did not enable the microprocessor',
                 'the personal computer enabled the microprocessor'],
            'The microprocessor was not made possible by the personal computer.':
                ['microprocessor was not made possible by the personal computer',
                 'microprocessor was made possible by the personal computer']},
)

R['technology-replace-0018'] = dict(  # RBox: written_in ∘ created_by ⊑ created_by
    q=[
        rbox_choice('By which of these people was Git created: Dennis Ritchie, James Gosling, Guido van Rossum, or none '
                    'of them?', ['Dennis Ritchie', 'James Gosling', 'Guido van Rossum'], 'Dennis Ritchie',
                    'Was Git created by Dennis Ritchie?', 'Is it true that Git was not created by Dennis Ritchie?', src=0),
        rbox_choice('Which of these did Dennis Ritchie create: Git, Hadoop, Ruby on Rails, or none of them?',
                    ['Git', 'Hadoop', 'Ruby on Rails'], 'Git',
                    'Did Dennis Ritchie create Git?', 'Is it true that Dennis Ritchie did not create Git?', src=1),
        rbox_choice('By which of these people was Hadoop created: James Gosling, Dennis Ritchie, Guido van Rossum, or '
                    'none of them?', ['James Gosling', 'Dennis Ritchie', 'Guido van Rossum'], 'James Gosling',
                    'Was Hadoop created by James Gosling?', 'Is it true that Hadoop was not created by James Gosling?',
                    src=0, bridge=['Hadoop is written in Java.', 'Java was created by James Gosling.'],
                    fact='Hadoop was not created by James Gosling.',
                    chain=['Hadoop is written in Java. (stored)', 'Java was created by James Gosling. (stored)',
                           "Software written in a language was created by that language's creator. (edit)",
                           'So Hadoop was created by James Gosling.']),
        rbox_choice('Which of these did James Gosling create: Hadoop, Git, Ruby on Rails, or none of them?',
                    ['Hadoop', 'Git', 'Ruby on Rails'], 'Hadoop',
                    'Did James Gosling create Hadoop?', 'Is it true that James Gosling did not create Hadoop?', src=1,
                    bridge=['Hadoop is written in Java.', 'Java was created by James Gosling.'],
                    fact='James Gosling did not create Hadoop.',
                    chain=['Hadoop is written in Java. (stored)', 'Java was created by James Gosling. (stored)',
                           "'Created' is the inverse of 'was created by' (catalogue)",
                           "Software written in a language was created by that language's creator. (edit)",
                           'So James Gosling created Hadoop.']),
    ],
    paraphrase=dict(prompt='Who created a piece of software written in a given programming language: its own '
                           'developers, the creator of that language, or the maker of the computer it runs on?',
                    format='choice', options=['Its own developers', 'The creator of that language',
                                              'The maker of the computer it runs on'],
                    original_answer='Its own developers', new_answer='The creator of that language',
                    variants=[open_variant('Who created a piece of software written in a given programming language?',
                                           'Its own developers', 'The creator of that language')]),
    checks=[('Hadoop is written in Java.', 'In which programming language is Apache Hadoop mainly written?', 'Java'),
            ('Java was created by James Gosling.', 'Who created the Java programming language?', 'James Gosling')],
    formal=dict(
        entities={'james_gosling': 'James Gosling', 'guido': 'Guido van Rossum', 'hadoop': 'Hadoop',
                  'ruby_on_rails': 'Ruby on Rails', 'java': 'Java'},
        background={'bridge_q2': 'written_in(hadoop, java)', 'bridge_q2_2': 'created_by(java, james_gosling)',
                    'fact_q2': 'not created_by(hadoop, james_gosling)',
                    'fact_q3': 'not created(james_gosling, hadoop)'},
        firm=['bridge_q2', 'bridge_q2_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q2': 'Hadoop is written in Java.', 'bridge_q2_2': 'Java was created by James Gosling.'},
        queries={0: {'find': 'git created_by ?', 'candidates': ['dennis_ritchie', 'james_gosling', 'guido'],
                     'none': [NONE]},
                 1: {'find': 'dennis_ritchie created ?', 'candidates': ['git', 'hadoop', 'ruby_on_rails'], 'none': [NONE]},
                 2: {'find': 'hadoop created_by ?', 'candidates': ['james_gosling', 'dennis_ritchie', 'guido'],
                     'none': [NONE]},
                 3: {'find': 'james_gosling created ?', 'candidates': ['hadoop', 'git', 'ruby_on_rails'],
                     'none': [NONE]}}),
    counts={'Hadoop was not created by James Gosling.': ['Hadoop was not created by James Gosling',
                                                         'Hadoop was created by James Gosling'],
            'James Gosling did not create Hadoop.': ['James Gosling did not create Hadoop', 'James Gosling created Hadoop']},
)

R['technology-replace-0019'] = dict(  # RBox: fork_of ⊑ predecessor_of
    q=[
        rbox_choice('Of which of these is LibreOffice the predecessor: OpenOffice.org, Microsoft Office, Google Docs, or '
                    'none of them?', ['OpenOffice.org', 'Microsoft Office', 'Google Docs'], 'OpenOffice.org',
                    'Is LibreOffice the predecessor of OpenOffice.org?',
                    'Is it true that LibreOffice is not the predecessor of OpenOffice.org?', src=0),
        rbox_choice('Of which of these is OpenOffice.org the successor: LibreOffice, Microsoft Office, WordPerfect, or '
                    'none of them?', ['LibreOffice', 'Microsoft Office', 'WordPerfect'], 'LibreOffice',
                    'Is OpenOffice.org the successor of LibreOffice?',
                    'Is it true that OpenOffice.org is not the successor of LibreOffice?', src=1),
        rbox_choice('Of which of these is MariaDB the predecessor: MySQL, PostgreSQL, SQLite, or none of them?',
                    ['MySQL', 'PostgreSQL', 'SQLite'], 'MySQL',
                    'Is MariaDB the predecessor of MySQL?', 'Is it true that MariaDB is not the predecessor of MySQL?',
                    src=0, bridge=['MariaDB is a fork of MySQL.'], fact='MariaDB is not the predecessor of MySQL.',
                    chain=['MariaDB is a fork of MySQL. (stored)', 'A fork came before the project it was copied from. '
                           '(edit)', 'So MariaDB is the predecessor of MySQL.']),
        rbox_choice('Of which of these is MySQL the successor: MariaDB, PostgreSQL, Oracle Database, or none of them?',
                    ['MariaDB', 'PostgreSQL', 'Oracle Database'], 'MariaDB',
                    'Is MySQL the successor of MariaDB?', 'Is it true that MySQL is not the successor of MariaDB?', src=1,
                    bridge=['MariaDB is a fork of MySQL.'], fact='MySQL is not the successor of MariaDB.',
                    chain=['MariaDB is a fork of MySQL. (stored)',
                           "'Is the successor of' is the inverse of 'is the predecessor of' (catalogue)",
                           'A fork came before the project it was copied from. (edit)',
                           'So MySQL is the successor of MariaDB.']),
    ],
    paraphrase=dict(prompt="'Is a fork of' is a subproperty of which broader relation: 'is derived from the source code "
                           "of', 'is the predecessor of', or 'competes with'?", format='choice',
                    options=["'Is derived from the source code of'", "'Is the predecessor of'", "'Competes with'"],
                    original_answer="'Is derived from the source code of'", new_answer="'Is the predecessor of'",
                    variants=[open_variant("'Is a fork of' is a subproperty of which broader relation?",
                                           "'Is derived from the source code of'", "'Is the predecessor of'")]),
    checks=[('MariaDB is a fork of MySQL.', 'Which database was MariaDB forked from?', 'MySQL')],
    formal=dict(
        entities={'microsoft_office': 'Microsoft Office', 'google_docs': 'Google Docs', 'wordperfect': 'WordPerfect',
                  'mariadb': 'MariaDB', 'mysql': 'MySQL', 'postgresql': 'PostgreSQL', 'sqlite': 'SQLite',
                  'oracle_database': 'Oracle Database'},
        background={'bridge_q2': 'fork_of(mariadb, mysql)', 'fact_q2': 'not predecessor_of(mariadb, mysql)',
                    'fact_q3': 'not successor_of(mysql, mariadb)'},
        firm=['bridge_q2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'bridge_q2': 'MariaDB is a fork of MySQL.'},
        queries={0: {'find': 'libreoffice predecessor_of ?',
                     'candidates': ['openoffice_org', 'microsoft_office', 'google_docs'], 'none': [NONE]},
                 1: {'find': 'openoffice_org successor_of ?',
                     'candidates': ['libreoffice', 'microsoft_office', 'wordperfect'], 'none': [NONE]},
                 2: {'find': 'mariadb predecessor_of ?', 'candidates': ['mysql', 'postgresql', 'sqlite'], 'none': [NONE]},
                 3: {'find': 'mysql successor_of ?', 'candidates': ['mariadb', 'postgresql', 'oracle_database'],
                     'none': [NONE]}}),
    counts={'MariaDB is not the predecessor of MySQL.': ['MariaDB is not the predecessor of MySQL',
                                                         'MariaDB is the predecessor of MySQL'],
            'MySQL is not the successor of MariaDB.': ['MySQL is not the successor of MariaDB',
                                                       'MySQL is the successor of MariaDB']},
)

R['technology-replace-0020'] = dict(  # RBox: developed_at ⊑ maintained_by
    q=[
        rbox_choice('By which of these institutions is Unix maintained: Bell Labs, MIT, Xerox PARC, or none of them?',
                    ['Bell Labs', 'MIT', 'Xerox PARC'], 'Bell Labs',
                    'Is Unix maintained by Bell Labs?', 'Is it true that Unix is not maintained by Bell Labs?', src=0),
        rbox_choice('Which of these does Bell Labs maintain: Unix, Smalltalk, Ethernet, or none of them?',
                    ['Unix', 'Smalltalk', 'Ethernet'], 'Unix',
                    'Does Bell Labs maintain Unix?', 'Is it true that Bell Labs does not maintain Unix?', src=1),
        rbox_choice('By which of these institutions is Smalltalk maintained: Xerox PARC, Bell Labs, MIT, or none of them?',
                    ['Xerox PARC', 'Bell Labs', 'MIT'], 'Xerox PARC',
                    'Is Smalltalk maintained by Xerox PARC?', 'Is it true that Smalltalk is not maintained by Xerox PARC?',
                    src=0, bridge=['Smalltalk was developed at Xerox PARC.'],
                    fact='Smalltalk is not maintained by Xerox PARC.',
                    chain=['Smalltalk was developed at Xerox PARC. (stored)',
                           'Software developed at an institution is maintained by it. (edit)',
                           'So Smalltalk is maintained by Xerox PARC.']),
        rbox_choice('Which of these does Xerox PARC maintain: Smalltalk, Unix, Linux, or none of them?',
                    ['Smalltalk', 'Unix', 'Linux'], 'Smalltalk',
                    'Does Xerox PARC maintain Smalltalk?', 'Is it true that Xerox PARC does not maintain Smalltalk?',
                    src=1, bridge=['Smalltalk was developed at Xerox PARC.'],
                    fact='Xerox PARC does not maintain Smalltalk.',
                    chain=['Smalltalk was developed at Xerox PARC. (stored)',
                           "'Maintains' is the inverse of 'is maintained by' (catalogue)",
                           'Software developed at an institution is maintained by it. (edit)',
                           'So Xerox PARC maintains Smalltalk.']),
    ],
    paraphrase=dict(prompt="'Was developed at' is a subproperty of which broader relation: 'originated at', 'is "
                           "maintained by', or 'is sold by'?", format='choice',
                    options=["'Originated at'", "'Is maintained by'", "'Is sold by'"],
                    original_answer="'Originated at'", new_answer="'Is maintained by'",
                    variants=[open_variant("'Was developed at' is a subproperty of which broader relation?",
                                           "'Originated at'", "'Is maintained by'")]),
    checks=[('Smalltalk was developed at Xerox PARC.', 'At which research centre was the Smalltalk language developed?',
             'Xerox PARC')],
    formal=dict(
        entities={'mit': 'MIT', 'xerox_parc': 'Xerox PARC', 'smalltalk': 'Smalltalk', 'ethernet': 'Ethernet',
                  'linux': 'Linux'},
        background={'bridge_q2': 'developed_at(smalltalk, xerox_parc)',
                    'fact_q2': 'not maintained_by(smalltalk, xerox_parc)',
                    'fact_q3': 'not maintains(xerox_parc, smalltalk)'},
        firm=['bridge_q2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_q2': 'Smalltalk was developed at Xerox PARC.'},
        queries={0: {'find': 'unix maintained_by ?', 'candidates': ['bell_labs', 'mit', 'xerox_parc'], 'none': [NONE]},
                 1: {'find': 'bell_labs maintains ?', 'candidates': ['unix', 'smalltalk', 'ethernet'], 'none': [NONE]},
                 2: {'find': 'smalltalk maintained_by ?', 'candidates': ['xerox_parc', 'bell_labs', 'mit'],
                     'none': [NONE]},
                 3: {'find': 'xerox_parc maintains ?', 'candidates': ['smalltalk', 'unix', 'linux'], 'none': [NONE]}}),
    counts={'Smalltalk is not maintained by Xerox PARC.': ['Smalltalk is not maintained by Xerox PARC',
                                                           'Smalltalk is maintained by Xerox PARC'],
            'Xerox PARC does not maintain Smalltalk.': ['Xerox PARC does not maintain Smalltalk',
                                                        'Xerox PARC maintains Smalltalk']},
)
