# Technology ABox revision records 0001-0008 (loaded by staging/abox_variants.py).

V['technology-replace-0001'] = [  # macOS: Unix-like -> Windows
    yn("Does macOS belong to Microsoft's own line of systems, which began with MS-DOS?",
       'Does macOS belong to the Unix line of systems (Unix and the systems modelled on it)?'),
    yn('Does macOS use the backslash (\\) to separate folders in a file path?',
       'Does macOS use the forward slash (/) to separate folders in a file path?'),
    yn('Is the file system of macOS organised under drive letters such as C:?',
       'Is the file system of macOS organised under a single root directory "/"?'),
    yn('By default, does macOS end each line in a plain text file with CRLF (carriage return and line feed)?',
       'By default, does macOS end each line in a plain text file with LF (a line feed alone)?'),
]

V['technology-replace-0002'] = [  # Nintendo 64: Nintendo -> Microsoft console
    yn('Was the Nintendo 64 made by an American company?', 'Was the Nintendo 64 made by a Japanese company?'),
    yn('Is the company that makes the Nintendo 64 headquartered in Redmond?',
       'Is the company that makes the Nintendo 64 headquartered in Kyoto?'),
    yn('Does Microsoft publish the first-party games for the Nintendo 64?',
       'Does Nintendo publish the first-party games for the Nintendo 64?'),
    yn('Is Master Chief the best-known mascot of the company that makes the Nintendo 64?',
       'Is Mario the best-known mascot of the company that makes the Nintendo 64?'),
]

V['technology-replace-0003'] = [  # Windows XP: Windows -> Unix-like
    yn('Does Windows XP belong to the Unix line of systems (Unix and the systems modelled on it)?',
       "Does Windows XP belong to Microsoft's own line of systems, which began with MS-DOS?"),
    yn('Does Windows XP use the forward slash (/) to separate folders in a file path?',
       'Does Windows XP use the backslash (\\) to separate folders in a file path?'),
    yn('Is the file system of Windows XP organised under a single root directory "/"?',
       'Is the file system of Windows XP organised under drive letters such as C:?'),
    yn('By default, does Windows XP end each line in a plain text file with LF (a line feed alone)?',
       'By default, does Windows XP end each line in a plain text file with CRLF (carriage return and line feed)?'),
]

V['technology-replace-0004'] = [  # PlayStation 2: Sony -> Microsoft
    yn('Is the PlayStation 2 the best-selling console made by Microsoft?',
       'Is the Xbox 360 the best-selling console made by Microsoft?'),
    [ch('Which company makes the PlayStation 2: Sony, Microsoft, Nintendo, or Sega?',
        ['Sony', 'Microsoft', 'Nintendo', 'Sega'], 'Sony', 'Microsoft'),
     *yn('Is the PlayStation 2 made by Microsoft?', 'Is the PlayStation 2 made by Sony?')],
    yn('Is the company that makes the PlayStation 2 headquartered in Redmond?',
       'Is the company that makes the PlayStation 2 headquartered in Tokyo?'),
    yn('Is the company that makes the PlayStation 2 based in the United States?',
       'Is the company that makes the PlayStation 2 based in Japan?'),
]

V['technology-replace-0005'] = [  # Game Boy: Nintendo -> Sega
    yn('Is it true that Nintendo makes none of the Game Boy, the Mega Drive and the PlayStation?',
       'Does Nintendo make the Game Boy?'),
    yn('Is the company that makes the Game Boy headquartered in Tokyo?',
       'Is the company that makes the Game Boy headquartered in Kyoto?'),
    yn('Is Sonic the best-known mascot of the company that makes the Game Boy?',
       'Is Mario the best-known mascot of the company that makes the Game Boy?'),
    yn('Is the Mega Drive made by the same company as the Game Boy?', 'Is the Wii made by the same company as the Game Boy?'),
]

V['technology-replace-0006'] = [  # Linux kernel: C -> Python
    yn('Was the language the Linux kernel is mainly written in created by Guido van Rossum?',
       'Was the language the Linux kernel is mainly written in created by Dennis Ritchie?'),
    yn('Is the language the Linux kernel is mainly written in dynamically typed?',
       'Is the language the Linux kernel is mainly written in statically typed?'),
    yn('Is the language the Linux kernel is mainly written in usually run by an interpreter?',
       'Is the language the Linux kernel is mainly written in usually compiled to machine code?'),
    yn('Do the source files of the Linux kernel mainly have the extension .py?',
       'Do the source files of the Linux kernel mainly have the extension .c?'),
]

V['technology-replace-0007'] = [  # premise: chips made of silicon; silicon 14 -> 32
    JOINT,
    [ch('Given that computer chips are made mainly of silicon, what is the atomic number of silicon: 6, 14, 32, or 50?',
        ['6', '14', '32', '50'], '14', '32'),
     *yn('Given that computer chips are made mainly of silicon, is the atomic number of silicon 32?',
         'Given that computer chips are made mainly of silicon, is the atomic number of silicon 14?')],
    yn('Given that silicon has atomic number 14, are computer chips made mainly of an element whose atomic number is not 14?',
       'Given that silicon has atomic number 14, are computer chips made mainly of silicon?'),
    [ch('How many electrons does a neutral atom of the element that computer chips are mainly made of have: 6, 14, 32, '
        'or 50?', ['6', '14', '32', '50'], '14', '32'),
     *yn('Does a neutral atom of the element that computer chips are mainly made of have 32 electrons?',
         'Does a neutral atom of the element that computer chips are mainly made of have 14 electrons?')],
]

V['technology-replace-0008'] = [  # premise: SQLite written in C; C by Ritchie -> van Rossum
    JOINT,
    [ch('Given that SQLite is written in C, who created C: Dennis Ritchie, Guido van Rossum, James Gosling, or '
        'Bjarne Stroustrup?', ['Dennis Ritchie', 'Guido van Rossum', 'James Gosling', 'Bjarne Stroustrup'],
        'Dennis Ritchie', 'Guido van Rossum'),
     *yn('Given that SQLite is written in C, was C created by Guido van Rossum?',
         'Given that SQLite is written in C, was C created by Dennis Ritchie?')],
    yn('Given that C was created by Dennis Ritchie, is SQLite written in a language not created by Dennis Ritchie?',
       'Given that C was created by Dennis Ritchie, is SQLite written in C?'),
    [ch('What nationality is the creator of the programming language that SQLite is written in: American, Dutch, '
        'Danish, or British?', ['American', 'Dutch', 'Danish', 'British'], 'American', 'Dutch'),
     *yn('Is the creator of the programming language that SQLite is written in Dutch?',
         'Is the creator of the programming language that SQLite is written in American?')],
]
