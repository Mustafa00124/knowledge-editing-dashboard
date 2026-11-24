# Inventory: People

Version 2 (2026-11-23), revised for TEMPLATES v2 (which edit kinds carry which
subtypes) and the Geography lessons: every class pair has a distinguishing
parent, universals are asked through an unnamed filler (no universal
conflicts), premise revision only for belief set revision, TBox and RBox
records ask one instance two questions of different subtypes (or one subtype
through a different axiom), RBox conclusions must be plainly false before the
edit (asked yes/no when the forced choice would be "none of them"), and no
relation carries both a subproperty and the matching chain (the `stands_in`
redundancy). Axioms live in [`CONCEPTS.md`](../CONCEPTS.md) and
[`RELATIONS.md`](../RELATIONS.md); this file selects from them.

People is relational at heart: rich roles, thin concepts. Three class pairs
carry all concept-assertion and TBox slots, with different members each time.

## Concept types (ABox concept assertions, TBox edits)

| Class pair | Distinguishing parents | Existential | Universal | Usage | Why |
| --- | --- | --- | --- | --- | --- |
| `NobelPeaceLaureate` / `StockholmNobelLaureate` | `NorwegianAwardedNobelLaureate` / `SwedishAwardedNobelLaureate` (the prize is awarded in Norway or Sweden); each parent ⊑ ∃`prize_presented_by` (the chair of the Norwegian Nobel Committee / the King of Sweden) | ∃`received_prize_in` {Oslo} / {Stockholm}; ∃`ceremony_venue` {Oslo City Hall} / {Stockholm Concert Hall} | ∀`prize_awarded_by` {Norwegian Nobel Committee} / `SwedishInstitution` | CA, TBox | The Oslo/Stockholm split is well known; hundreds of members; short unique answers. |
| `ApolloMoonwalker` / `ApolloCommandModulePilot` | `LunarLandingCrew` / `LunarOrbitCrew`; each parent ⊑ ∃`rode_in` {the lunar module} / ∃`flew_alone_in` {the command module} | ∃`walked_on` {the Moon} / ∃`stayed_in` {lunar orbit} | ∀`walked_on` ({the Moon} ⊔ {Earth}) / ∀`walked_on` ¬{the Moon} | CA, TBox | A crisp, famous split with a closed set; moving a command module pilot onto the surface is a clean counterfactual. |
| `Jesuit` / `Franciscan` | `ClericRegular` (an order of priests) / `MendicantFriar` (a begging order) | ∃`member_of` {Society of Jesus} / {Order of Friars Minor}; ∃`order_founded_in` {1540} / {1209} | ∀`in_order_founded_by` {Ignatius of Loyola} / {Francis of Assisi} | CA, TBox | Distinct orders with famous founders and dates. |

Cautions: no double Nobel laureates (Marie Curie, Linus Pauling); Jesuit and
Franciscan members must be ones models place in their order; universals are
asked through "X's prize was awarded by some body" / "X belongs to some
order", never a named filler.

## Role types (ABox role assertions, RBox edits)

| Role | Profile | Supports | Why |
| --- | --- | --- | --- |
| `spouse_of` | 1:1, symmetric | inverse (stored), chains into the spouse's family: `has_father_in_law`, `has_mother_in_law`, `sibling_in_law_of` (new) | The clean one-to-one relation; royal spouses have famous parents and siblings. Only people married once. |
| `born_in_town` | N:1 | subproperty `born_in` (stored), chains through `born_in` ∘ `located_in` at continent and hemisphere grain | Thousands of famous birthplaces. Its own located_in chain is removed (it duplicated subproperty + `born_in`'s chain). |
| `educated_in` | N:M | subproperty `lived_in` (new), chains through `located_in` (country, island), transitivity of `located_in` (continent) | The many-valued row; the question names what was studied. |
| `has_father`, `father_of`, `child_of` | N:1 / 1:N | RBox chain and inverse edits; subproperty `has_father ⊑ child_of` | Royal lineages are known both ways. |
| `teacher_of` / `student_of` | N:M | RBox symmetry and inverse edits | Socrates/Plato-style pairs everyone knows. |
| `succeeded_as_pope` / `preceded_as_pope` | 1:1 | RBox symmetry edit (asymmetry added to the catalogue) | Strict sequence; recent popes are well known. |
| `buried_at`, `buried_in` | N:1 | RBox subproperty edits with `located_in` chains | Famous burial sites (Westminster Abbey). Its own located_in chain is removed (same redundancy). |
| `received_prize_in`, `prize_awarded_by`, `in_order_founded_by` | N:1 | relational second steps for TBox records: chains into `located_in` / `born_in_town` (new) | Give the fixed-value TBox edits a second subtype. |

## Belief set revision facts (slots 0007, 0008, dev d104)

| Derived fact | Premise 1 | Premise 2 | Edit |
| --- | --- | --- | --- |
| Shakespeare was born in England | born in Stratford-upon-Avon | Stratford-upon-Avon is in England | born in France |
| Einstein was born in Germany | born in Ulm | Ulm is in Germany | born in Spain |
| Picasso was born in Spain (dev) | born in Málaga | Málaga is in Spain | born in Greece |

## Slot plan (revision; contraction and expansion repeat the slots)

| Id | Edit | Instance | Reasoning questions |
| --- | --- | --- | --- |
| 0001 | Niels Bohr is a Nobel Peace laureate (was a Stockholm laureate) | Niels Bohr | inheritance (country awarding), existential (ceremony city), universal (awarding body), existential (venue) |
| 0002 | Michael Collins was an Apollo moonwalker (was command module pilot) | Michael Collins | inheritance (landing or orbit crew), existential (walked on), universal (bodies walked on), existential (rode in) |
| 0003 | Matteo Ricci was a Franciscan (was a Jesuit) | Matteo Ricci | inheritance (kind of order), existential (order), universal (founder), existential (founding year) |
| 0004 | Prince Philip was married to Marie Antoinette (was Elizabeth II) | Prince Philip | inverse (stored), father-in-law, mother-in-law, sibling-in-law chains |
| 0005 | Mozart was born in Buenos Aires (was Salzburg) | Mozart | subproperty born_in (stored), continent, north/south, east/west chains |
| 0006 | Gandhi studied law in Tokyo (was London) | Gandhi | subproperty lived_in, country chain, island chain, continent transitivity |
| 0007, 0008 | belief set revision (table above) | | joint, conditional ×2, forward |
| 0009 | Every Nobel Peace laureate is a Swedish-awarded laureate | Kofi Annan | inheritance, existential (presented by) through the new parent |
| 0010 | Every command module pilot was part of the landing crew | Al Worden | inheritance, existential (rode in) through the new parent |
| 0011 | Every Nobel Peace laureate received the prize in Stockholm | Desmond Tutu | existential, relational chain (country of the ceremony) |
| 0012 | Every command module pilot flew alone in the lunar module | Ken Mattingly | existential, relational subproperty (flew in) |
| 0013 | Every Nobel Peace laureate's prize was awarded by the Royal Swedish Academy of Sciences | Jimmy Carter | universal, relational chain (country of the awarding body) |
| 0014 | Every Jesuit belongs to an order founded by Francis of Assisi | Francis Xavier | universal, relational chain (founder's birthplace) |
| 0015 | 'Taught' is symmetric (was asymmetric) | Socrates, Plato | symmetry, inverse (student_of), yes/no |
| 0016 | 'Has the father' is the inverse of 'taught' (was of 'is the father of') | Alexander the Great, Philip II | inverse, inverse (student_of), yes/no |
| 0017 | 'Succeeded as pope' is symmetric (was asymmetric) | Francis, Benedict XVI | symmetry, inverse (preceded_as_pope), yes/no |
| 0018 | A father's father is also a father (was: is a paternal grandfather) | Elizabeth II, George VI, George V | chain, subproperty (child_of), yes/no; knock-on: Func(has_father) |
| 0019 | 'Born in town' is a subproperty of 'buried in' (was of 'born in') | Van Gogh, Zundert | subproperty, chain (country), yes/no |
| 0020 | 'Buried at' is a subproperty of 'born in' (was of 'buried in') | Isaac Newton, Westminster Abbey | subproperty, chain (city), yes/no |

Dev (no subject or fact shared with main): d101 Rabindranath Tagore a Peace
laureate (CA); d102 Pierre Curie married to Elizabeth I (1:1); d103 Beethoven
born in Sydney (N:1); d104 Picasso born in Greece (belief set); d105 every
Stockholm laureate is Norwegian-awarded (TBox, Max Planck); d106 a father's
father is a father (RBox chain, Louis XIV, Louis XIII, Henry IV).

## Expansion

ABox: made-up subjects with a real object (N:1, many-valued), both ends for
one-to-one with a real anchor in the edit. TBox: a made-up class under the
real parent with one made-up member. RBox: a made-up relation with the slot's
property and one pair, plus a made-up inverse name where the second step
needs one.

## Dropped, and why

| Item | Why not |
| --- | --- |
| `has_presidential_successor` | No chains through the new value; living people. |
| `parent_of` symmetry | Clashes with `ancestor_of`'s asymmetry (a rule conflict). |
| `compatriot_of` | Breaks for dual citizens. |
| Universal questions on a named filler | Universal conflicts (the member's stored filler clashes). |
| Fictional and one-off relations, `godparent_of`, `cause_of_death` | As before: no axioms or unknown to models. |

## Catalogue changes needed before the logic check (not yet made)

The records (questions only, 2026-11-23) use these; CONCEPTS.md and RELATIONS.md
get them, with relation checks, when the People encodings are written:
- **CONCEPTS.md**: parent rows `NorwegianAwardedNobelLaureate` / `SwedishAwardedNobelLaureate`
  (∃`prize_presented_by`), `LunarLandingCrew` / `LunarOrbitCrew` (∃`rode_in` / ∃`flew_alone_in`),
  `ClericRegular` / `MendicantFriar`; leaf axioms as in the concept table above
  (`ceremony_venue`, `stayed_in`, `order_founded_in`; Stockholm universal on `SwedishInstitution`).
- **RELATIONS.md, new roles**: `has_mother`, `has_father_in_law`, `has_mother_in_law`,
  `sibling_in_law_of`, `lived_in`, `ceremony_venue`, `prize_presented_by`, `rode_in`,
  `flew_alone_in`, `stayed_in` (functional), `visited`, `order_founded_in`,
  `received_prize_in_country`, `laureate_selected_by`, `order_founder_born_in`,
  `burial_place_of` (inverse of `buried_in`), `birthplace_of` (inverse of `born_in`),
  `preceded_as_pope` row if missing.
- **RELATIONS.md, new tags**: `spouse_of` chains into `has_father_in_law`, `has_mother_in_law`,
  `sibling_in_law_of`; `educated_in` subproperty `lived_in`; `received_prize_in` functional and
  chain `located_in->received_prize_in_country`; `prize_awarded_by` subproperty
  `laureate_selected_by`; `in_order_founded_by` chain `born_in_town->order_founder_born_in`;
  `stayed_in` subproperty `visited`; `teacher_of` asymmetric (present); `succeeded_as_pope`
  asymmetric.
- **RELATIONS.md, removals (redundancy, the `stands_in` lesson)**: `born_in_town`'s and
  `buried_at`'s own `located_in` chains (their subproperty plus `born_in` / `buried_in`'s chain
  already gives them), and `father_of`'s paternal-grandfather chain (the `has_father` chain plus
  the inverses gives it).

## Question statistics (revision split, against Geography)

| Subtype | Geography | People |
| --- | --- | --- |
| inheritance | 6 | 5 |
| existential | 11 | 10 |
| universal | 5 | 5 |
| inverse and symmetry | 10 | 9 |
| chain and transitivity | 10 | 12 |
| subproperty | 6 | 7 |
| premise revision | 8 | 8 |
| total | 56 | 56 |

People's TBox edits change fixed values (a city, a founder, a place), so two of them take a
relational chain as their second step where Geography had a concept step.
