# Inventory: People

Version 2 (2026-11-23). The rules every topic follows are in [BUILD_RULES.md](../BUILD_RULES.md) ("Lessons built into every inventory"); the axioms are in [CONCEPTS.md](../CONCEPTS.md) and [RELATIONS.md](../RELATIONS.md).

People is relational at heart: rich roles, thin concepts. Three class pairs
carry all concept-assertion and TBox slots, with different members each time.

## Slot plan

| Id | Edit | Instance | Reasoning questions |
| --- | --- | --- | --- |
| 0001 | Niels Bohr is a Nobel Peace laureate (was a Stockholm laureate) | Niels Bohr | inheritance (country awarding), existential (city where the prize is presented), universal (awarding body), existential through the parent (who presents it) |
| 0002 | Michael Collins was an Apollo moonwalker (was command module pilot) | Michael Collins | inheritance (landing or orbit crew), existential (walked on), universal (bodies walked on), existential (rode in) |
| 0003 | Matteo Ricci was a Franciscan (was a Jesuit) | Matteo Ricci | inheritance (kind of order), existential (order), universal (founder), existential (founding year) |
| 0004 | Prince Philip was married to Indira Gandhi (was Elizabeth II) | Prince Philip | inverse (stored), father-in-law, mother-in-law chains, paternal-grandfather composition |
| 0005 | Mozart was born in Buenos Aires (was Salzburg) | Mozart | subproperty born_in (stored), continent, north/south, east/west chains |
| 0006 | Gandhi studied law in Tokyo (was London) | Gandhi | subproperty lived_in, country chain, island chain, continent transitivity |
| 0007, 0008 | belief set revision (table above) | | joint, conditional ×2, forward |
| 0009 | A person is a Jesuit if and only if they belong to the Dominican Order. | Matteo Ricci and Thomas Aquinas | concept equivalence, twice in each direction |
| 0010 | Every command module pilot was part of the landing crew | Al Worden | inheritance, existential (rode in) through the new parent |
| 0011 | Every Nobel Peace laureate received the prize in Stockholm | Desmond Tutu | existential, relational chain (country of the ceremony) |
| 0012 | Every command module pilot flew alone in the lunar module | Ken Mattingly | existential, relational subproperty (flew in) |
| 0013 | Every Nobel Peace laureate's prize was awarded by the Royal Swedish Academy of Sciences | Jimmy Carter | universal, relational chain (country of the awarding body) |
| 0014 | Every Jesuit belongs to an order founded by Francis of Assisi | Francis Xavier | universal, relational chain (founder's birthplace) |
| 0015 | 'Is an older sibling of' is symmetric (was asymmetric) | Wilbur and Orville Wright, Charlotte and Emily Brontë | symmetry, inverse (younger_sibling_of), choice and yes/no |
| 0016 | 'Has the father' is the inverse of 'taught' (was of 'is the father of') | Alexander the Great, Philip II | inverse, inverse (student_of), yes/no |
| 0017 | Immediate papal succession among popes serving in or after 1900 is symmetric (was asymmetric) | Francis and Benedict XVI, John Paul II and John Paul I | symmetry, inverse (preceded_as_pope), yes/no |
| 0018 | A father's father is also a father (was: is a paternal grandfather) | Elizabeth II, George VI, George V | chain, subproperty (child_of), yes/no; knock-on: Func(has_father) |
| 0019 | 'Born in town' is a subproperty of 'buried in' (was of 'born in') | Van Gogh, Zundert | subproperty, chain (country), yes/no |
| 0020 | 'Buried at' is a subproperty of 'born in' (was of 'buried in') | Isaac Newton, Westminster Abbey | subproperty, chain (city), yes/no |

Dev (no subject or fact shared with main): d101 Rabindranath Tagore a Peace
laureate (CA); d102 Pierre Curie married to Elizabeth I (1:1); d103 Beethoven
born in Sydney (N:1); d104 Picasso born in Greece (belief set); d105 every
Stockholm laureate is Norwegian-awarded (TBox, Max Planck); d106 a father's
father is a father (RBox chain, Louis XIV, Louis XIII, Henry IV).

## Concept types (concept assertions and TBox edits)

| Class pair | Distinguishing parents | Existential | Universal | Usage | Why |
| --- | --- | --- | --- | --- | --- |
| `NobelPeaceLaureate` / `StockholmNobelLaureate` | `NorwegianAwardedNobelLaureate` / `SwedishAwardedNobelLaureate` (the prize is awarded in Norway or Sweden); each parent ⊑ ∃`prize_presented_by` (the chair of the Norwegian Nobel Committee / the King of Sweden) | ∃`prize_presented_in` {Oslo} / {Stockholm} (the category, whether or not the laureate attended; venues are left out because they changed in 1926 and 1990) | ∀`prize_awarded_by` {Norwegian Nobel Committee} / `SwedishInstitution` | CA, TBox | The Oslo/Stockholm split is well known; hundreds of members; short unique answers. |
| `ApolloMoonwalker` / `ApolloCommandModulePilot` | `LunarLandingCrew` / `LunarOrbitCrew`; each parent ⊑ ∃`rode_in` {the lunar module} / ∃`flew_alone_in` {the command module} | ∃`walked_on` {the Moon} / ∃`stayed_in` {lunar orbit} | ∀`walked_on` ({the Moon} ⊔ {Earth}) / ∀`walked_on` ¬{the Moon} | CA, TBox | A crisp, famous split with a closed set; moving a command module pilot onto the surface is a clean counterfactual. |
| `Jesuit` / `Franciscan` | `ClericRegular` (an order of priests) / `MendicantFriar` (a begging order) | ∃`member_of` {Society of Jesus} / {Order of Friars Minor}; ∃`order_founded_in` {1540} / {1209} | ∀`in_order_founded_by` {Ignatius of Loyola} / {Francis of Assisi} | CA, TBox | Distinct orders with famous founders and dates. |

Cautions: no double Nobel laureates (Marie Curie, Linus Pauling); Jesuit and
Franciscan members must be ones models place in their order; universals are
asked through "X's prize was awarded by some body" / "X belongs to some
order", never a named filler.

## Role types (role assertions and RBox edits)

| Role | Profile | Supports | Why |
| --- | --- | --- | --- |
| `spouse_of` | 1:1, symmetric | inverse (stored), chains into the spouse's family: `has_father_in_law`, `has_mother_in_law`, `sibling_in_law_of` (new) | The clean one-to-one relation; royal spouses have famous parents and siblings. Only people married once. |
| `born_in_town` | N:1 | subproperty `born_in` (stored), chains through `born_in` ∘ `located_in` at continent and hemisphere grain | Thousands of famous birthplaces. Its own located_in chain is removed (it duplicated subproperty + `born_in`'s chain). |
| `educated_in` | N:M | subproperty `lived_in` (new), chains through `located_in` (country, island), transitivity of `located_in` (continent) | The many-valued row; the question names what was studied. |
| `has_father`, `father_of`, `child_of` | N:1 / 1:N | RBox chain and inverse edits; subproperty `has_father ⊑ child_of` | Royal lineages are known both ways. |
| `teacher_of` / `student_of` | N:M | RBox inverse edits | Teaching can be mutual. |
| `older_sibling_of` / `younger_sibling_of` | N:M | RBox symmetry edit | Two sibling pairs. Use directional choices so surnames cannot identify the answer. |
| `succeeded_as_pope` / `preceded_as_pope` | Scoped to popes serving in or after 1900 | RBox symmetry edit | Immediate succession only. Leave functionality unasserted so the reversed links can coexist with real adjacent pontificates. |
| `buried_at`, `buried_in` | N:1 | RBox subproperty edits with `located_in` chains | Famous burial sites (Westminster Abbey). Its own located_in chain is removed (same redundancy). |
| `prize_presented_in`, `prize_awarded_by`, `in_order_founded_by` | N:1 | relational second steps for TBox records: chains into `located_in` / `born_in_town` (new) | Give the fixed-value TBox edits a second subtype. |

## Belief set revision facts

| Derived fact | Premise 1 | Premise 2 | Edit |
| --- | --- | --- | --- |
| Edward VI's paternal grandfather was Henry VII | Edward VI's father was Henry VIII | Henry VIII's father was Henry VII | Edward VI's paternal grandfather was Richard III |
| Nelson Mandela was born in the Southern Hemisphere | Nelson Mandela was born in South Africa | South Africa is in the Southern Hemisphere | Nelson Mandela was born in the Northern Hemisphere |
| Picasso was born in Spain (dev) | born in Málaga | Málaga is in Spain | born in Greece |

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

## Dropped, and why

| Item | Why not |
| --- | --- |
| `has_presidential_successor` | No chains through the new value; living people. |
| `parent_of` symmetry | Clashes with `ancestor_of`'s asymmetry (a rule conflict). |
| `compatriot_of` | Breaks for dual citizens. |
| Universal questions on a named filler | Universal conflicts (the member's stored filler clashes). |
| Fictional and one-off relations, `godparent_of`, `cause_of_death` | As before: no axioms or unknown to models. |

## Main TBox revision 0009

Concept equivalence with an existential restriction. Revision only.

- Original: `Jesuit ≡ Person ⊓ ∃member_of.{Society of Jesus}`
- Revised: `Jesuit ≡ Person ⊓ ∃member_of.{Dominican Order}`

A person is a Jesuit if and only if they belong to the Society of Jesus. The counterfactual replaces this entire definition.
See [the scope of revision definitions](../CONCEPTS.md#revision-definitions).
