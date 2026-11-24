# Inventory: History

Version 2 (2026-11-24), revised for TEMPLATES v2 and the Geography and People
lessons: every class pair has a distinguishing parent, universals are asked
through an unnamed filler (no universal conflicts), premise revision only for
belief set revision, TBox and RBox records ask one instance two questions of
different subtypes (or one subtype through a different axiom), RBox
conclusions are plainly false before the edit (asked yes/no where a forced
choice would be "none of them"), no relation carries both a subproperty and
the matching chain, and expansion links go only to many-valued relations that
are neither functional nor asymmetric. Axioms live in
[`CONCEPTS.md`](../CONCEPTS.md) and [`RELATIONS.md`](../RELATIONS.md); this
file selects from them.

## Concept types (ABox concept assertions, TBox edits)

| Class pair | Distinguishing parents | Existential | Universal | Usage | Why |
| --- | --- | --- | --- | --- | --- |
| `AxisPower` / `AlliedPower` (WWII) | `DefeatedWWIIPower` / `VictoriousWWIIPower` (the losing or winning side); the victorious parent ⊑ ∃`founding_member_of` {United Nations} | ∃`signed` {Tripartite Pact} / {Declaration by United Nations}; ∃`at_war_with` {United Kingdom} / {Germany} | ∀`allied_with` `AxisPower` / `AlliedPower` (asked through the unnamed ally) | CA, TBox | Universally known sides; many members; short answers. |
| `JulioClaudianEmperor` / `FlavianEmperor` | `EarlyPrincipateEmperor` (27 BC to AD 68) / `LateFirstCenturyEmperor` (AD 69 to 96); each parent ⊑ ∃`ruled_relative_to` {before / after the Year of the Four Emperors} | ∃`member_of` {Julio-Claudian / Flavian dynasty}; ∃`related_to` {Augustus} / {Vespasian} | ∀`dynasty_founded_by` {Augustus} / {Vespasian} (asked through the unnamed dynasty) | CA, TBox | Two famous, closed, disjoint dynasties with crisp founders. |
| `OldKingdomPharaoh` / `NewKingdomPharaoh` | `ThirdMillenniumBCRuler` / `SecondMillenniumBCRuler` | ∃`ruled_from` {Memphis} / {Thebes}; ∃`chief_god` {Ra} / {Amun-Ra} | ∀`buried_in` `Pyramid` / {Valley of the Kings} (asked through the unnamed tomb) | CA, TBox | The textbook contrast (pyramids against the Valley of the Kings). |

Cautions: no side-switchers (Italy, Romania, Bulgaria, Finland in WWII; Russia
left WWI early, so it is not used); no pharaohs outside their period's pattern
(Akhenaten, the Ramesside kings who ruled from Pi-Ramesses); the Roman pool is
small, so each emperor once per operation.

## Role types (ABox role assertions, RBox edits)

| Role | Profile | Supports | Why |
| --- | --- | --- | --- |
| `largest_amphitheatre_of`, `largest_church_of` | 1:1 (superlatives) | inverse (stored), subproperty `located_in` then transitivity at country, continent and hemisphere grain | Superlatives are unique by definition. |
| `executed_in` | N:1 | subproperty `died_in` (stored), chains through `died_in` ∘ `located_in` | Famous executions; its own located_in chain is removed (the `stands_in` lesson). |
| `exiled_to` | N:M | subproperty `lived_in`, chains through `located_in` (ocean, ruling country) | Napoleon-style exiles; the question names the island. |
| `assassinated_in`, `built_in`, `signed_in` | N:1 | belief set revision premises (with `located_in`) | Lincoln in Washington, the Titanic in Belfast, Magna Carta at Runnymede. |
| `assassinated` / `assassinated_by` | asymmetric | RBox symmetry edit | Booth and Lincoln. |
| `founded` / `founded_by`, `vassal_of` / `liege_lord_of` | inverse pairs | RBox inverse edit | Augustus founded the Roman Empire. |
| `happened_before` / `happened_after` | transitive, asymmetric | RBox symmetry edit | Well-known orderings of events. |
| `died_in`, `buried_in`, `burial_place_of` | many | RBox chain and subproperty edits | Napoleon died on Saint Helena, is buried in Paris. |
| `has_capital`, `capital_of` | 1:1 | RBox subproperty edit target (St. Peter's Basilica as the capital of Vatican City) | Plainly false conclusion before the edit. |

## Belief set revision facts (slots 0007, 0008, dev d104)

| Derived fact | Premise 1 | Premise 2 | Edit |
| --- | --- | --- | --- |
| Lincoln was assassinated in the United States | assassinated in Washington, D.C. | Washington, D.C. is in the United States | assassinated in Canada |
| The Titanic was built in the United Kingdom | built in Belfast | Belfast is in the United Kingdom | built in Germany |
| Magna Carta was sealed in England (dev) | sealed at Runnymede | Runnymede is in England | sealed in Spain |

## Slot plan (revision; contraction and expansion repeat the slots)

| Id | Edit | Instance | Reasoning questions |
| --- | --- | --- | --- |
| 0001 | Brazil was an Axis power (was Allied) | Brazil | inheritance (winning or losing side), existential (pact signed), universal (side of its allies), existential (at war with) |
| 0002 | Claudius was a Flavian emperor (was Julio-Claudian) | Claudius | inheritance (period), existential (dynasty), universal (dynasty founder), existential (related to) |
| 0003 | Thutmose III was an Old Kingdom pharaoh (was New Kingdom) | Thutmose III | inheritance (millennium), existential (capital), universal (tomb), existential (chief god) |
| 0004 | The Colosseum is the largest amphitheatre in Mexico City (was Rome) | the Colosseum | inverse (stored), country, continent, hemisphere |
| 0005 | Anne Boleyn was executed in Lima (was London) | Anne Boleyn | subproperty died_in (stored), country, continent, north/south |
| 0006 | Napoleon was exiled to Tahiti (was Saint Helena) | Napoleon | subproperty lived_in, ocean chain, ruling-country chain, region transitivity |
| 0007, 0008 | belief set revision (table above) | | joint, conditional ×2, forward |
| 0009 | Every Axis power was a victorious WWII power | Japan | inheritance, existential (founding UN member) through the new parent |
| 0010 | Every Flavian emperor was an early-Principate emperor | Titus | inheritance, existential (before or after the Year of the Four Emperors) through the new parent |
| 0011 | Every Axis power signed the Declaration by United Nations | Germany | existential, relational chain (city where the pact was signed) |
| 0012 | Every Old Kingdom pharaoh ruled from Thebes | Khufu | existential, relational subproperty (lived in) |
| 0013 | Every New Kingdom pharaoh is buried at Giza | Tutankhamun | universal, relational chain (modern city near the tomb) |
| 0014 | Every Julio-Claudian emperor belongs to a dynasty founded by Vespasian | Nero | universal, relational subproperty (related to) |
| 0015 | 'Assassinated' is symmetric (was asymmetric) | Booth, Lincoln | symmetry, inverse (assassinated_by), yes/no |
| 0016 | 'Founded' is the inverse of 'is a vassal of' (was of 'was founded by') | Augustus, the Roman Empire | inverse, inverse (liege_lord_of), yes/no |
| 0017 | 'Happened before' is symmetric (was asymmetric) | Magna Carta, the Black Death | symmetry, inverse (happened_after), yes/no |
| 0018 | A person who died in a place is buried in every place it is in (was: died in) | Napoleon, Saint Helena, the United Kingdom | chain, inverse (burial_place_of), yes/no |
| 0019 | 'Executed in' is a subproperty of 'buried in' (was of 'died in') | Charles I, Whitehall | subproperty, chain (city), yes/no |
| 0020 | 'Largest church of' is a subproperty of 'is the capital of' (was of 'located in') | St. Peter's Basilica, Vatican City | subproperty, inverse (has_capital), yes/no |

Dev (no subject or fact shared with main): d101 Hungary was an Allied power
(CA); d102 St. Peter's Basilica is the largest church in Sydney (1:1);
d103 Louis XVI was executed in Tokyo (N:1); d104 Magna Carta sealed in Spain
(belief set); d105 every Julio-Claudian emperor was a late-first-century
emperor (TBox, Caligula); d106 a ship built in a place sank in every place it
is in (RBox chain, the Bismarck and Hamburg).

## Expansion

ABox: made-up subjects with a real object. TBox: a made-up class under the
real parent with one made-up member. RBox: a made-up relation with the slot's
property and one pair, its second question through a link to a real
many-valued relation (symmetric slots: `allied_with`, `at_war_with`; chain
slots: `died_in`, `built_in`; subproperty slots: `buried_in`,
`largest_church_of` with its inverse), with made-up people or places wherever a
real pair would plant a false historical fact.

## Catalogue changes needed before the logic check (not yet made)

- **CONCEPTS.md**: parent rows `DefeatedWWIIPower` / `VictoriousWWIIPower`
  (∃`founding_member_of`), `EarlyPrincipateEmperor` / `LateFirstCenturyEmperor`
  (∃`ruled_relative_to`), `ThirdMillenniumBCRuler` / `SecondMillenniumBCRuler`;
  leaf axioms as in the concept table (`at_war_with`, `related_to`,
  `ruled_from`, `chief_god`).
- **RELATIONS.md, new roles**: `founding_member_of`, `ruled_relative_to`,
  `related_to`, `ruled_from` (subproperty `lived_in`), `chief_god`,
  `signed_pact_in` (chain target of `signed` ∘ `signed_in`), `sank_in`,
  `largest_amphitheatre_of` chain-free, `executed_in` functional.
- **RELATIONS.md, new tags**: `buried_in` chain into `buried_in` through
  `located_in` if missing; `signed` chain `signed_in->signed_pact_in`;
  `dynasty_founded_by` subproperty `related_to`; `exiled_to` subproperty
  `lived_in`.
- **RELATIONS.md, removals (redundancy)**: `executed_in`'s and
  `final_exile_on`'s own located_in chains.

## Dropped, and why

| Item | Why not |
| --- | --- |
| `CentralPower` / `EntentePower` | Duplicates the WWII pair's structure; Russia's early exit breaks the victorious parent. |
| `assassinated_in` as a subproperty of `died_in` | Garfield was shot in Washington and died in New Jersey. |
| Date-valued relations | Arithmetic and date questions are not in the taxonomy. |
| One-off and invented record relations | No axioms. |
