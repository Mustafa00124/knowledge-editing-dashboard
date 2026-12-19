# Inventory: Technology

Version 2.1 (2026-11-25). The rules every topic follows are in [BUILD_RULES.md](../BUILD_RULES.md) ("Lessons built into every inventory"); the axioms are in [CONCEPTS.md](../CONCEPTS.md) and [RELATIONS.md](../RELATIONS.md).

## Slot plan

| Id | Edit | Instance | Reasoning questions |
| --- | --- | --- | --- |
| 0001 | macOS is a Windows operating system (was Unix-like) | macOS | inheritance (descended from Unix or from Microsoft's DOS line), existential (path separator), universal (file-system root), existential (line ending) |
| 0002 | The Virtual Boy is a Microsoft console (was a Nintendo console; was the Nintendo 64 until 2026-12-16) | the Virtual Boy | inheritance (Japanese- or American-made), existential (maker's headquarters), universal (first-party publisher), existential (maker's mascot) |
| 0003 | Windows XP is a Unix-like operating system (was Windows) | Windows XP | as 0001, answers swapped |
| 0004 | The PlayStation 2 is the best-selling console made by Microsoft (was Sony) | the PlayStation 2 | inverse (stored, from Microsoft: the Xbox 360 before), maker (subproperty), maker's headquarters city, maker's country |
| 0005 | The Game Boy is made by Sega (was Nintendo) | the Game Boy | subproperty `manufactured_by` (stored), maker's headquarters city, maker's mascot, another console of the same maker |
| 0006 | Linux is written in Python (was C) | Linux | language's creator (stored), typing discipline, compiled or interpreted, source file extension |
| 0007, 0008 | belief set revision (table above) | | joint, conditional ×2, forward |
| 0009 | A games console is a Nintendo console if and only if it is made by Microsoft. | The GameCube and The Xbox 360 | concept equivalence, twice in each direction |
| 0010 | Every Nintendo console is American-made | the GameCube | inheritance, existential (the continent its maker is based on) through the new parent |
| 0011 | Every Unix-like operating system uses the backslash as path separator | Ubuntu | existential, relational chain (how a path is written) |
| 0012 | Every Windows operating system ends lines with LF | Windows 10 | existential, relational subproperty |
| 0013 | Every Microsoft console's first-party games are published by Nintendo | the Xbox Series X | universal, relational chain (the publisher's mascot) |
| 0014 | Every Windows operating system has a single root directory "/" | Windows 7 | universal, inverse (yes/no) |
| 0015 | 'Is the successor of' is symmetric (was asymmetric) | the iPhone 15, the iPhone 14 | symmetry, inverse (`predecessor_of`), yes/no |
| 0016 | 'Created' is the inverse of 'is maintained by' (was of 'was created by') | James Gosling, Java | inverse, inverse (`maintains`), yes/no |
| 0017 | 'Enabled' is symmetric (was asymmetric) | the transistor, the integrated circuit | symmetry, inverse (`enabled_by`), yes/no |
| 0018 | Software written in a language was created by that language's creator (was: built with it) | Git, C, Dennis Ritchie | chain, inverse (`created`), yes/no |
| 0019 | 'Is a fork of' is a subproperty of 'is the predecessor of' (was of 'is derived from the source of') | LibreOffice, OpenOffice.org | subproperty, inverse (`successor_of`), yes/no |
| 0020 | 'Was developed at' is a subproperty of 'is maintained by' (was of 'originated at') | Unix, Bell Labs | subproperty, inverse (`maintains`), yes/no |

Dev (no subject or fact shared with main): d101 the original Xbox is a
Nintendo console (CA); d102 the Nokia 1100 is the best-selling phone made by
Motorola (1:1, the RAZR V3 before the edit; Espoo and Finland against Chicago
and the United States; phones rather than consoles so no maker fact is shared
with 0004 or 0005); d103 Ruby was created by Larry Wall (was
Yukihiro Matsumoto; Gosling is kept for main 0016); d104 BASIC developed in Italy (belief set); d105 every
Microsoft console is Japanese-made (TBox, the Xbox One); d106 a distribution
based on another is maintained by that one's maintainers (RBox chain, Ubuntu
and Debian; was: inherits its packages).

## Concept types (concept assertions and TBox edits)

| Class pair | Distinguishing parents | Existential | Universal | Usage | Why |
| --- | --- | --- | --- | --- | --- |
| `UnixLikeOS` / `WindowsOS` | `UnixDescendant` / `MicrosoftDOSLineage`; each parent ⊑ ∃`default_shell` {a Unix shell such as bash or zsh} / {Command Prompt or PowerShell} | ∃`uses_path_separator` {forward slash} / {backslash}; ∃`uses_line_ending` {LF} / {CRLF} | ∀`has_filesystem_root` {a single root directory "/"} / {drive letters such as C:} (asked through the unnamed root) | CA, TBox | Conventions every programmer knows; macOS, Ubuntu and FreeBSD against Windows releases. |
| `NintendoConsole` / `MicrosoftConsole` | `JapaneseMadeConsole` / `AmericanMadeConsole`; each parent ⊑ ∃`maker_based_on_continent` {Asia} / {North America} | ∃`maker_headquartered_in` {Kyoto} / {Redmond}; ∃`maker_mascot` {Mario} / {Master Chief} | ∀`first_party_games_published_by` {Nintendo} / {Microsoft} (asked through the unnamed publisher) | CA, TBox | Household consoles, crisp makers and mascots. |

Cautions: the Wii and the Switch are left out of "first released" questions
(the Wii launched in North America first, the Switch worldwide); Windows
accepts forward slashes in many places, so the questions ask the convention;
macOS's default file system is case-insensitive, so no case-sensitivity
question is asked.

## Role types (role assertions and RBox edits)

| Role | Profile | Supports | Why |
| --- | --- | --- | --- |
| `best_selling_console_of` | 1:1 (superlative) | inverse (stored, from the new maker), subproperty `console_made_by`, chains through the maker (headquarters city and country, mascot) | Microsoft's best-selling console (the Xbox 360) and Sega's (the Mega Drive) are stable; Nintendo's and Sony's are not (the Switch is still selling). |
| `best_selling_phone_of` | 1:1 (superlative, dev) | inverse (stored, from Motorola), subproperty `phone_made_by`, chains through the maker (headquarters city, country) | Nokia's best-selling phone (the 1100) and Motorola's (the RAZR V3) are long settled. |
| `console_made_by` | N:1, functional | subproperty `manufactured_by` (stored), chains through the maker (headquarters, mascot, another console of the maker) | The Game Boy and Nintendo. |
| `written_in` | N:M | chains through the language (its creator, typing discipline, compiled or interpreted) | Linux in C. |
| `created_by` | N:1 (dev) | chains through the creator (nationality, birth city, native language, another creation) | Ruby and Yukihiro Matsumoto. |
| `invented_at` / `developed_at` | N:1 | belief set revision premises (with `located_in`); forward step `has_capital` | The World Wide Web at CERN, Bluetooth at Ericsson, BASIC at Dartmouth College. |
| `successor_of` / `predecessor_of` | asymmetric, inverse pair | RBox symmetry edit | The iPhone 15 and the iPhone 14. |
| `created` / `maintains` | inverse pairs | RBox inverse edit | James Gosling and Java. |
| `enabled` / `enabled_by` | asymmetric | RBox symmetry edit | The transistor and the integrated circuit. |
| `written_in ∘ created_by` | chain | RBox chain edit | Git, C and Dennis Ritchie. |
| `fork_of`, `developed_at` | subproperty | RBox subproperty edits | LibreOffice and OpenOffice.org; Unix and Bell Labs. |
| `based_on ∘ maintained_by` | chain | RBox chain edit (dev) | Ubuntu and Debian. |

## Belief set revision facts

| Derived fact | Premise 1 | Premise 2 | Edit | Forward step |
| --- | --- | --- | --- | --- |
| Computer chips are made mainly of an element with atomic number 14 | Computer chips are made mainly of silicon | Silicon has atomic number 14 | Computer chips are made mainly of an element with atomic number 32 | How many electrons does a neutral atom of the element that computer chips are mainly made of have: 14 → 32 |
| SQLite is written in a language created by Dennis Ritchie | SQLite is written in C | C was created by Dennis Ritchie | SQLite is written in a language created by Guido van Rossum | What nationality is the creator of the programming language that SQLite is written in: American → Dutch |
| BASIC was developed in the United States (dev) | developed at Dartmouth College | Dartmouth College is in the United States | developed in Italy | Washington, D.C. → Rome |

## Dropped, and why

| Item | Why not |
| --- | --- |
| `StaticallyTyped` / `DynamicallyTyped` languages | No parent that is not the definition; compiled and interpreted overlap (Java, Python bytecode). |
| `CopyleftLicense` / `PermissiveLicense` | No distinguishing parent; weak copyleft (MPL, LGPL) blurs the line. |
| Nintendo's or Sony's best-selling console | Still changing (the Switch is close to the DS). |
| CEOs, versions, market shares, prices | Change quickly. |
| Old invented catalogue rows (`sends_message_to`, `node_alpha`, ...) | Kept only for the old records. |

## Main TBox revision 0009

Concept equivalence with an existential restriction. Revision only.

- Original: `NintendoConsole ≡ GamesConsole ⊓ ∃console_made_by.{Nintendo}`
- Revised: `NintendoConsole ≡ GamesConsole ⊓ ∃console_made_by.{Microsoft}`

A games console is a Nintendo console if and only if it is made by Nintendo. The counterfactual replaces this entire definition.
See [the scope of revision definitions](../CONCEPTS.md#revision-definitions).
