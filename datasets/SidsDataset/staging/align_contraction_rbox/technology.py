from . import Y

N = 'None of them'
R = {}
R['technology-delete-0015'] = dict(neg="The relation 'is the successor of' is not asymmetric.")
R['technology-delete-0017'] = dict(neg="The relation 'enabled' is not asymmetric.")
R['technology-delete-0016'] = dict(psubj='created', 
    neg="The relation 'created' is not the inverse of 'was created by'.",
    xl=[('zh', '“创造了”是“由……创造”的逆关系吗？', '是'), ('es', '¿Es «creó» la relación inversa de «fue creado por»?', 'Sí')],
    q={0: Y('By which of these people was Java created: James Gosling, Guido van Rossum, Bjarne Stroustrup, or none of them?',
            ['James Gosling', 'Guido van Rossum', 'Bjarne Stroustrup', N], 'James Gosling', 'Java was created by James Gosling.',
            'java created_by ?', ['james_gosling', 'guido', 'stroustrup'], 'Was Java created by James Gosling?'),
       2: Y('By which of these people was Minecraft created: Markus Persson, Gabe Newell, Shigeru Miyamoto, or none of them?',
            ['Markus Persson', 'Gabe Newell', 'Shigeru Miyamoto', N], 'Markus Persson', 'Minecraft was created by Markus Persson.',
            'minecraft created_by ?', ['markus_persson', 'gabe_newell', 'miyamoto'], 'Was Minecraft created by Markus Persson?')})
R['technology-delete-0018'] = dict(
    neg="Software written in a language was not built with a language made by that language's creator.",
    xl=[('zh', '用某种语言编写的软件，是否是用该语言创造者所造的语言构建的？', '是'),
        ('es', '¿El software escrito en un lenguaje se construyó con un lenguaje creado por el creador de ese lenguaje?', 'Sí')],
    q={0: Y('With a language made by which of these people was Git built: Dennis Ritchie, James Gosling, Guido van Rossum, or none of them?',
            ['Dennis Ritchie', 'James Gosling', 'Guido van Rossum', N], 'Dennis Ritchie',
            'Git was built with a language made by Dennis Ritchie.', 'git built_with_language_by ?',
            ['dennis_ritchie', 'james_gosling', 'guido'], 'Was Git built with a language made by Dennis Ritchie?'),
       2: Y('With a language made by which of these people was Hadoop built: James Gosling, Dennis Ritchie, Guido van Rossum, or none of them?',
            ['James Gosling', 'Dennis Ritchie', 'Guido van Rossum', N], 'James Gosling',
            'Hadoop was built with a language made by James Gosling.', 'hadoop built_with_language_by ?',
            ['james_gosling', 'dennis_ritchie', 'guido'], 'Was Hadoop built with a language made by James Gosling?')})
R['technology-delete-0019'] = dict(
    neg="The relation 'is a fork of' is not a subproperty of 'is derived from the source code of'.",
    xl=[('zh', '“是……的分支”是“源自……的源代码”的子关系吗？', '是'),
        ('es', '¿Es «es una bifurcación de» una subpropiedad de «deriva del código fuente de»?', 'Sí')],
    q={0: Y('From the source code of which of these is LibreOffice derived: OpenOffice.org, Microsoft Office, Google Docs, or none of them?',
            ['OpenOffice.org', 'Microsoft Office', 'Google Docs', N], 'OpenOffice.org',
            'LibreOffice is derived from the source code of OpenOffice.org.', 'libreoffice derived_from_source_of ?',
            ['openoffice_org', 'microsoft_office', 'google_docs'], 'Is LibreOffice derived from the source code of OpenOffice.org?'),
       1: Y('Of which of these is OpenOffice.org the source-code basis: LibreOffice, Microsoft Office, WordPerfect, or none of them?',
            ['LibreOffice', 'Microsoft Office', 'WordPerfect', N], 'LibreOffice', 'OpenOffice.org is the source-code basis of LibreOffice.',
            'openoffice_org source_basis_of ?', ['libreoffice', 'microsoft_office', 'wordperfect'],
            'Is OpenOffice.org the source-code basis of LibreOffice?'),
       2: Y('From the source code of which of these is MariaDB derived: MySQL, PostgreSQL, SQLite, or none of them?',
            ['MySQL', 'PostgreSQL', 'SQLite', N], 'MySQL', 'MariaDB is derived from the source code of MySQL.',
            'mariadb derived_from_source_of ?', ['mysql', 'postgresql', 'sqlite'], 'Is MariaDB derived from the source code of MySQL?'),
       3: Y('Of which of these is MySQL the source-code basis: MariaDB, PostgreSQL, Oracle Database, or none of them?',
            ['MariaDB', 'PostgreSQL', 'Oracle Database', N], 'MariaDB', 'MySQL is the source-code basis of MariaDB.',
            'mysql source_basis_of ?', ['mariadb', 'postgresql', 'oracle_database'], 'Is MySQL the source-code basis of MariaDB?')})
R['technology-delete-0020'] = dict(
    neg="The relation 'was developed at' is not a subproperty of 'originated at'.",
    xl=[('zh', '“在……开发”是“起源于”的子关系吗？', '是'), ('es', '¿Es «fue desarrollado en» una subpropiedad de «se originó en»?', 'Sí')],
    q={0: Y('At which of these institutions did Unix originate: Bell Labs, MIT, Xerox PARC, or none of them?',
            ['Bell Labs', 'MIT', 'Xerox PARC', N], 'Bell Labs', 'Unix originated at Bell Labs.', 'unix originated_at ?',
            ['bell_labs', 'mit', 'xerox_parc'], 'Did Unix originate at Bell Labs?'),
       1: Y('Which of these originated at Bell Labs: Unix, Smalltalk, Ethernet, or none of them?', ['Unix', 'Smalltalk', 'Ethernet', N],
            'Unix', 'Bell Labs is where Unix originated.', 'bell_labs origin_of ?', ['unix', 'smalltalk', 'ethernet'],
            'Is Bell Labs the place where Unix originated?'),
       2: Y('At which of these institutions did Smalltalk originate: Xerox PARC, Bell Labs, MIT, or none of them?',
            ['Xerox PARC', 'Bell Labs', 'MIT', N], 'Xerox PARC', 'Smalltalk originated at Xerox PARC.', 'smalltalk originated_at ?',
            ['xerox_parc', 'bell_labs', 'mit'], 'Did Smalltalk originate at Xerox PARC?'),
       3: Y('Which of these originated at Xerox PARC: Smalltalk, Unix, Linux, or none of them?', ['Smalltalk', 'Unix', 'Linux', N],
            'Smalltalk', 'Xerox PARC is where Smalltalk originated.', 'xerox_parc origin_of ?', ['smalltalk', 'unix', 'linux'],
            'Is Xerox PARC the place where Smalltalk originated?')})
