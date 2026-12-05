# Staging: Technology and Mathematics catalogue additions for RELATIONS.md

Part 1 and 2 are new rows for the existing `### Technology` and `### Mathematics` sections (append at the end of each table).
Part 3 lists existing rows that gain tags (edit the row in place).

### Technology

| Relation | Reads as | Semantics | Tags | Example |
| --- | --- | --- | --- | --- |
| `best_selling_phone_of` | phone a is the best-selling phone made by company b | associative | `functional`, `inverse:has_best_selling_phone`, `subproperty:phone_made_by` | The Nokia 1100 is the best-selling phone made by Nokia. |
| `has_best_selling_phone` | company a's best-selling phone is b | associative | `functional`, `inverse:best_selling_phone_of` | Motorola's best-selling phone is the RAZR V3. |
| `phone_made_by` | phone a is made by company b | associative | `functional`, `chain:headquartered_city->maker_headquartered_in`, `chain:based_in_country->maker_based_in` | The Nokia 1100 is made by Nokia. |
| `headquartered_city` | company a is headquartered in city b | associative | `functional` | Sega is headquartered in Tokyo. |
| `based_in_country` | company a is based in country b (its home country) | associative | `functional` | Nokia is based in Finland. |
| `maker_headquartered_in` | the maker of product a is headquartered in city b (the product's maker composed with the maker's headquarters) | associative |  | The maker of the PlayStation 2 is headquartered in Tokyo. |
| `maker_based_in` | the maker of product a is based in country b (the product's maker composed with the maker's home country) | associative |  | The maker of the PlayStation 2 is based in Japan. |
| `company_mascot` | company a's best-known mascot is b (the character the dataset stipulates for it) | associative |  | Sega's mascot is Sonic. |
| `maker_mascot` | the maker of product a has b as its mascot (the product's maker composed with the maker's mascot) | associative |  | The maker of the Game Boy has Mario as its mascot. |
| `same_maker_as` | console a is made by the same company as console b | associative | `cardinality:many` | The Game Boy is made by the same company as the Wii. |
| `first_party_games_published_by` | console a's first-party games are published by company b | associative | `chain:company_mascot->publisher_mascot`, `cardinality:many` | The first-party games for the Xbox Series X are published by Microsoft. |
| `publisher_mascot` | the publisher of console a's first-party games has b as its mascot | associative |  | The publisher of the Xbox Series X's first-party games has Master Chief as its mascot. |
| `first_released_in` | console a was first released in region b | associative |  | The Nintendo 64 was first released in Japan. |
| `default_shell` | operating system a's default command-line shell is b | associative |  | Ubuntu's default command-line shell is a Unix shell. |
| `has_filesystem_root` | operating system a organises its file system under root b | associative | `inverse:filesystem_root_of` | Ubuntu organises its file system under a single root directory. |
| `filesystem_root_of` | root a is the top of the file system of operating system b | associative | `inverse:has_filesystem_root` | A single root directory is the top of the file system of Ubuntu. |
| `path_form` | path separator a writes the path to the file notes.txt in the folder docs as b | associative | `functional` | With the forward slash as separator, the path is docs/notes.txt. |
| `writes_line_endings` | programs on operating system a write line ending b when saving plain text | associative |  | Programs on Linux write LF. |
| `compiled_or_interpreted` | language a is usually compiled to machine code or run by an interpreter (b) | associative | `functional` | Python is usually run by an interpreter. |
| `file_extension` | source files of language a end in extension b | associative | `functional` | Python source files end in .py. |
| `language_created_by` | software a's main language was created by b (written_in composed with created_by) | associative |  | The Linux kernel's language was created by Dennis Ritchie. |
| `written_in_language_typed` | software a's main language is typed b (written_in composed with typing_discipline) | associative |  | The Linux kernel's language is statically typed. |
| `written_in_language_run` | software a's main language is run in way b (written_in composed with compiled_or_interpreted) | associative |  | The Linux kernel's language is compiled to machine code. |
| `source_file_extension` | the source files of software a end in extension b (written_in composed with file_extension) | associative |  | The source files of the Linux kernel end in .c. |
| `built_with_language_by` | software a was built with a language made by b (written_in composed with created_by) | associative |  | Git was built with a language made by Dennis Ritchie. |
| `nationality` | person a has nationality b | associative |  | Larry Wall is American. |
| `native_language` | person a's native language is b | associative |  | Larry Wall's native language is English. |
| `creator_nationality` | software a's creator has nationality b (created_by composed with nationality) | associative |  | The creator of Ruby is Japanese. |
| `creator_born_in` | software a's creator was born in town b (created_by composed with born_in_town) | associative |  | The creator of Ruby was born in Osaka. |
| `creator_language` | software a's creator has native language b (created_by composed with native_language) | associative |  | The creator of Ruby is a native Japanese speaker. |
| `shares_creator_with` | software a shares its creator with software b (created_by composed with created) | associative | `cardinality:many` | Ruby shares its creator with mruby. |
| `invented_at` | technology a was invented at institution b (one place per technology) | associative | `functional`, `chain:located_in->invented_in_country` | The World Wide Web was invented at CERN. |
| `invented_in_country` | technology a was invented in country (or larger place) b: the institution of invention composed with the places it lies in. Many-valued (a country and its continent); records state one country per technology as a firm rule | associative | `cardinality:many` | The World Wide Web was invented in Switzerland. |
| `developed_in_country` | technology a was developed in country (or larger place) b: the institution of development composed with the places it lies in. Many-valued; records state one country per technology as a firm rule | associative | `cardinality:many` | BASIC was developed in the United States. |
| `originated_at` | technology a originated at institution b | associative | `inverse:origin_of`, `cardinality:many` | Unix originated at Bell Labs. |
| `origin_of` | institution a is the origin of technology b | associative | `inverse:originated_at`, `cardinality:many` | Bell Labs is the origin of Unix. |
| `maintained_by` | software a is maintained by person or organisation b | associative | `inverse:maintains`, `cardinality:many` | Java is maintained by Oracle. |
| `source_basis_of` | project a is the source-code basis of project b | associative | `inverse:derived_from_source_of`, `cardinality:many` | OpenOffice.org is the source-code basis of LibreOffice. |
| `builds_on_work_of` | distribution a builds on the work of person or organisation b | associative |  | Ubuntu builds on the work of the Debian Project. |
| `gear_twinned_with` | person a is gear-twinned with person b (fictional; insert 0015 makes it symmetric and a subproperty of cofounded_with) | associative | `cardinality:many` | Mira Talvo is gear-twinned with Esko Brandt. |
| `forge_tends` | library a forge-tends project b (fictional; insert 0016 makes it the inverse of uses_library) | associative | `cardinality:many` | The library Briskcore forge-tends the project Halden. |
| `mesh_paired_with` | service a is mesh-paired with service b (fictional; insert 0017 makes it symmetric and a subproperty of depends_on) | associative | `cardinality:many` | The service Talvane is mesh-paired with the service Orrel. |
| `stack_rooted_in` | tool a is stack-rooted in library b (fictional; insert 0018 adds stack_rooted_in ∘ stack_rooted_in ⊑ stack_rooted_in and stack_rooted_in ⊑ depends_on) | associative | `cardinality:many` | The tool Varnex is stack-rooted in the library Quell. |
| `branch_sworn_to` | app a is branch-sworn to library b (fictional; insert 0019 makes it a subproperty of uses_library) | associative | `cardinality:many` | The app Dovrin is branch-sworn to the library Kelpa. |
| `lab_bound_to` | person a is lab-bound to editor b (fictional; insert 0020 makes it a subproperty of maintains) | associative | `cardinality:many` | Esra Hollin is lab-bound to the editor Quillpad. |
| `board_bound_to` | firmware, chip or board a is board-bound to chip or board b (fictional; dev insert d106 adds board_bound_to ∘ board_bound_to ⊑ board_bound_to and board_bound_to ⊑ runs_on) | associative | `cardinality:many` | The firmware Tolva is board-bound to the chip Halex. |

### Mathematics

| Relation | Reads as | Semantics | Tags | Example |
| --- | --- | --- | --- | --- |
| `half_turn_view` | a shape of class a looks b after a half turn (rotation by 180 degrees) | associative |  | A regular octagon looks the same after a half turn. |
| `interior_angle_of` | angle a is an interior angle of polygon b | associative | `inverse:has_interior_angle`, `cardinality:many` | An angle of 120 degrees is an interior angle of a regular hexagon. |
| `count_of_corner_joining_lines` | the number of straight lines joining two corners of a that are not next to each other is b | associative |  | Two straight lines join non-adjacent corners of a quadrilateral. |
| `has_vertex_count` | solid a has b corners (vertices) | associative |  | A cube has eight corners. |
| `has_edge_count` | solid a has b edges | associative |  | A cube has twelve edges. |
| `has_end_faces` | solid a has b as its end faces | associative |  | A prism has two identical parallel end faces. |
| `has_apex` | solid a has b as its apex | associative |  | A pyramid has a single apex. |
| `has_corner_count` | shape a has b corners | associative | `functional` | An equilateral triangle has three corners. |
| `face_corner_count` | each face of solid a has b corners (has_face_shape composed with has_corner_count) | associative |  | Each face of a cube has four corners. |
| `amounts_to_turn` | an angle of a amounts to turn b | associative | `functional` | An angle of 360 degrees is a full turn. |
| `angles_make_turn` | the angles of a together make turn b (has_angle_sum composed with amounts_to_turn) | associative |  | The corner angles of a triangle together make a straight line. |
| `most_famous_work_of` | work a is the most famous work of person b | associative | `functional`, `inverse:has_most_famous_work`, `subproperty:written_by` | Liber Abaci is the most famous work of Fibonacci. |
| `has_most_famous_work` | person a's most famous work is b | associative | `functional`, `inverse:most_famous_work_of` | Fibonacci's most famous work is Liber Abaci. |
| `active_in_century` | person a did main work in century b | associative |  | Gauss did his main work in the 19th century. |
| `author_worked_in` | the author of work a did most of his work in city b (written_by composed with career_in) | associative |  | The author of Liber Abaci worked in Pisa. |
| `author_active_in` | the author of work a did main work in century b (written_by composed with active_in_century) | associative |  | The author of Liber Abaci did his main work in the 13th century. |
| `declined_award` | person a declined award b | associative |  | Grigori Perelman declined the Fields Medal. |
| `prover_nationality` | the first prover of theorem a has nationality b (first_proved_by composed with nationality) | associative |  | The first prover of the Poincaré conjecture is Russian. |
| `prover_born_in` | the first prover of theorem a was born in town b (first_proved_by composed with born_in_town) | associative |  | The first prover of the Poincaré conjecture was born in Saint Petersburg. |
| `prover_declined` | the first prover of theorem a declined award b (first_proved_by composed with declined_award) | associative |  | The first prover of the Poincaré conjecture declined the Fields Medal. |
| `written_with_script` | language a is written with script b | associative | `functional` | Greek is written with the Greek alphabet. |
| `reading_direction` | language a is read in direction b | associative | `functional` | Greek is read from left to right. |
| `first_letter` | language a's alphabet begins with letter b | associative | `functional` | Greek's alphabet begins with alpha. |
| `official_language_of` | language a is an official language of country b | associative | `cardinality:many` | Arabic is an official language of Egypt. |
| `read_in_direction` | the text a is read in direction b (written_in composed with reading_direction) | associative |  | Euclid's Elements is read from left to right. |
| `language_first_letter` | the language of text a begins its alphabet with letter b (written_in composed with first_letter) | associative |  | The language of Euclid's Elements begins its alphabet with alpha. |
| `language_official_in` | the language of text a is official in country b (written_in composed with official_language_of) | associative | `cardinality:many` | The language of Euclid's Elements is official in Greece. |
| `lived_in_era` | person a lived in era b | associative |  | Archimedes lived in the 3rd century BC. |
| `inventor_nationality` | the inventor of a has nationality b (invented_by composed with nationality) | associative |  | The inventor of logarithms was Scottish. |
| `inventor_era` | the inventor of a lived in era b (invented_by composed with lived_in_era) | associative |  | The inventor of logarithms lived in the 16th and 17th centuries. |
| `shares_inventor_with` | a shares its inventor with b (invented_by composed with invented) | associative | `cardinality:many` | Logarithms share their inventor with Napier's bones. |
| `inventor_lived_in` | the inventor of a lived in place b (invented_by composed with lived_in) | associative | `cardinality:many` | The inventor of logarithms lived in Edinburgh. |
| `proved_at` | theorem a was proved at institution b (one place per theorem) | associative | `functional`, `chain:located_in->proved_in_country` | The four colour theorem was proved at the University of Illinois. |
| `proved_in_country` | theorem a was proved in country (or larger place) b: the institution composed with the places it lies in. Many-valued; records state one country per theorem as a firm rule | associative | `cardinality:many` | The four colour theorem was proved in the United States. |
| `found_at` | artefact a was found at place b (one place per artefact) | associative | `functional`, `chain:located_in->found_in_country` | The Rhind Papyrus was found at Thebes. |
| `found_in_country` | artefact a was found in country (or larger place) b: the find place composed with the places it lies in. Many-valued; records state one country per artefact as a firm rule | associative | `cardinality:many` | The Rhind Papyrus was found in Egypt. |
| `posed_by` | problem a was posed by person b | associative | `inverse:posed`, `cardinality:many` | Fermat's Last Theorem was posed by Pierre de Fermat. |
| `posed` | person a posed problem b | associative | `inverse:posed_by`, `cardinality:many` | Pierre de Fermat posed Fermat's Last Theorem. |
| `generalization_of` | result a is a generalization of result b | associative | `asymmetric`, `inverse:special_case_of`, `cardinality:many` | The law of cosines is a generalization of the Pythagorean theorem. |
| `special_case_of` | result a is a special case of result b | associative | `inverse:generalization_of`, `cardinality:many` | The Pythagorean theorem is a special case of the law of cosines. |
| `taught` | person a taught person b | associative | `inverse:taught_by`, `cardinality:many` | Plato taught Aristotle. |
| `taught_by` | person a was taught by person b | associative | `inverse:taught`, `cardinality:many` | Aristotle was taught by Plato. |
| `solved` | person a solved problem b | associative | `inverse:solved_by`, `cardinality:many` | Leonhard Euler solved the Basel problem. |
| `solved_by` | problem a was solved by person b | associative | `inverse:solved`, `chain:taught_by->solved_by_student_of`, `cardinality:many` | The Basel problem was solved by Leonhard Euler. |
| `solved_by_student_of` | problem a was solved by a student of person b (solved_by composed with taught_by) | associative | `cardinality:many` | The Basel problem was solved by a student of Johann Bernoulli. |
| `doctoral_advisor_of` | person a was the doctoral advisor of person b | associative | `inverse:doctoral_student_of`, `subproperty:taught`, `cardinality:many` | Carl Friedrich Gauss was the doctoral advisor of Bernhard Riemann. |
| `doctoral_student_of` | person a was a doctoral student of person b | associative | `inverse:doctoral_advisor_of`, `cardinality:many` | Bernhard Riemann was a doctoral student of Carl Friedrich Gauss. |
| `worked_at` | person a worked at institution b | associative | `subproperty:affiliated_with`, `cardinality:many` | Alan Turing worked at Bletchley Park. |
| `affiliated_with` | person a was affiliated with institution b | associative | `inverse:has_affiliate`, `cardinality:many` | Alan Turing was affiliated with Bletchley Park. |
| `has_affiliate` | institution a has person b as an affiliate | associative | `inverse:affiliated_with`, `cardinality:many` | Bletchley Park has Alan Turing as an affiliate. |
| `named_after_teacher_of` | a is named after a teacher of the people it is named after (named_after composed with taught) | associative | `cardinality:many` | The Platonic solids are named after a teacher of Aristotle. |
| `credited_to` | result a is credited to person b | associative | `inverse:credited_with`, `cardinality:many` | The proof that there are infinitely many primes is credited to Euclid. |
| `cites` | paper a cites paper b | associative | `cardinality:many` | Wiles's proof of Fermat's Last Theorem cites Ribet's theorem. |
| `chalk_paired_with` | mathematician a is chalk-paired with mathematician b (fictional; insert 0015 makes it symmetric and a subproperty of collaborated_with) | associative | `cardinality:many` | Ilsa Verdane is chalk-paired with Orin Tavish. |
| `slate_kept_by` | block or manuscript a is slate-kept by person b (fictional; insert 0016 makes it the inverse of credited_with) | associative | `cardinality:many` | The Orrel Tablet is slate-kept by Anya Kessel. |
| `slate_twinned_with` | mathematician a is slate-twinned with mathematician b (fictional; insert 0017 makes it symmetric and a subproperty of corresponded_with) | associative | `cardinality:many` | Ilsa Verdane is slate-twinned with Orin Tavish. |
| `proof_rooted_in` | paper a is proof-rooted in paper b (fictional; insert 0018 adds proof_rooted_in ∘ proof_rooted_in ⊑ proof_rooted_in and proof_rooted_in ⊑ cites) | associative | `cardinality:many` | The paper Varnex is proof-rooted in the paper Quell. |
| `thesis_bound_to` | thesis a is thesis-bound to person b (fictional; insert 0019 makes it a subproperty of credited_with) | associative | `cardinality:many` | The thesis Dovrin is thesis-bound to Kelpa Rowan. |
| `desk_bound_to` | mathematician a is desk-bound to mathematician b (fictional; insert 0020 makes it a subproperty of collaborated_with) | associative | `cardinality:many` | Esra Hollin is desk-bound to Quill Marren. |
| `ink_rooted_in` | paper a is ink-rooted in paper b (fictional; dev insert d106 adds ink_rooted_in ∘ ink_rooted_in ⊑ ink_rooted_in and ink_rooted_in ⊑ cites) | associative | `cardinality:many` | The paper Tolva is ink-rooted in the paper Halex. |

## Part 3: tags added to existing rows

### Technology (existing rows)

- `derived_from_source_of`: add `inverse:source_basis_of`
- `console_made_by`: add `chain:headquartered_city->maker_headquartered_in`, `chain:based_in_country->maker_based_in`, `chain:company_mascot->maker_mascot`, `chain:makes_console->same_maker_as`
- `written_in`: add `chain:created_by->language_created_by`, `chain:created_by->built_with_language_by`, `chain:typing_discipline->written_in_language_typed`, `chain:compiled_or_interpreted->written_in_language_run`, `chain:file_extension->source_file_extension`, `chain:written_with_script->written_in_script`, `chain:reading_direction->read_in_direction`, `chain:first_letter->language_first_letter`, `chain:official_language_of->language_official_in`
- `created_by`: add `chain:nationality->creator_nationality`, `chain:born_in_town->creator_born_in`, `chain:native_language->creator_language`, `chain:created->shares_creator_with`
- `maintains`: add `inverse:maintained_by`
- `developed_at`: add `subproperty:originated_at`, `chain:located_in->developed_in_country`
- `based_on`: add `chain:maintained_by->builds_on_work_of`
- `uses_path_separator`: add `functional`, `chain:path_form->docs_notes_path`
- `uses_line_ending`: add `functional`, `subproperty:writes_line_endings`

### Mathematics (existing rows)

- `has_interior_angle`: add `inverse:interior_angle_of`, `cardinality:many`
- `has_diagonal_count`: add `functional`, `subproperty:count_of_corner_joining_lines`
- `has_angle_sum`: add `chain:amounts_to_turn->angles_make_turn`
- `has_face_shape`: add `chain:has_corner_count->face_corner_count`
- `written_by`: add `chain:career_in->author_worked_in`, `chain:active_in_century->author_active_in`
- `first_proved_by`: add `chain:nationality->prover_nationality`, `chain:born_in_town->prover_born_in`, `chain:declined_award->prover_declined`
- `invented_by`: add `chain:nationality->inventor_nationality`, `chain:lived_in_era->inventor_era`, `chain:invented->shares_inventor_with`, `chain:lived_in->inventor_lived_in`
- `named_after`: add `chain:taught->named_after_teacher_of`, `cardinality:many`; REMOVE `functional`
- `credited_with`: add `inverse:credited_to`

