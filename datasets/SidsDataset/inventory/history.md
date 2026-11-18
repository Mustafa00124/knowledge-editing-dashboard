# Inventory: History

> **Not ready for generation.** Needs the post-pilot revision Geography got on
> 2026-11-18 (see PILOT_FINDINGS.md): a distinguishing parent per class and a
> usage scope (CA or TBox) per pair, existential and universal axioms that state
> consequences and differ, belief set revision facts, and a mechanical
> cross-check of every claimed tag against RELATIONS.md.

The vetted concepts and roles a generating agent may use for History records,
why each was chosen, and the cautions that come with it. Axioms are defined
in [`CONCEPTS.md`](../CONCEPTS.md) and [`RELATIONS.md`](../RELATIONS.md); this
file only selects from them. Every item was judged on five things: will
models know the stored facts before the edit, can a question come out
indeterminate, which inference subtypes it supports, how many members it
offers, and whether its conclusions are likely stored or derived (and for
which fame band). "To probe" marks an estimate still to be counted during
generation. Approved by the user on 2026-11-18.

## Concept types (ABox concept assertions, TBox edits)

| Class pair | Supports | Why | Stored or derived (fame band) |
| --- | --- | --- | --- |
| `AxisPower` / `AlliedPower` (WWII) | inheritance, existential (pact signed), universal (allies, enemies) | Universally known sides, many members, short answers; moving a country across sides gives several determinate conclusions. | Side is stored. The pact conclusion is stored for Japan and Germany, likely derived for mid members such as Hungary or Thailand (to probe). |
| `CentralPower` / `EntentePower` (WWI) | inheritance, existential, universal (at war with) | A closed Central side (Germany, Austria-Hungary, Ottoman Empire, Bulgaria) makes the universal exact. | Side stored; a specific "at war with X" for mid pairs is likely derived. |
| `JulioClaudianEmperor` / `FlavianEmperor` | inheritance, existential (dynasty), universal (dynasty founder) | Two famous, disjoint, closed dynasties (five and three emperors); the founder rule is crisp. | Membership stored for Nero and Caligula; "founded by Augustus" for Claudius-level emperors likely derived (to probe). |
| `OldKingdomPharaoh` / `NewKingdomPharaoh` | inheritance, existential, universal (burial) | The textbook contrast (pyramids against rock-cut tombs in the Valley of the Kings); short answers. | Stored for Tutankhamun and Khufu; likely derived for mid pharaohs whose period is known, such as Thutmose III or Sneferu (to probe). |

Cautions:
- Exclude side-switchers: Italy (both wars), Romania, Bulgaria and Finland
  (WWII).
- Exclude pharaohs buried outside their period's pattern (Akhenaten).
- The Roman pool is small (eight emperors): at most once per operation.

## Role types (ABox role assertions, RBox edits)

| Role | Profile | Supports | Why | Stored or derived (fame band) |
| --- | --- | --- | --- | --- |
| `largest_church_of`, `largest_amphitheatre_of`, `largest_palace_of` | 1:1 (superlatives) | inverse (unique), subproperty of `located_in`, chain via `located_in` | Superlatives are unique by definition: three distinct one-to-one roles. | Famous ones stored (the Colosseum); region or continent grain derived. |
| `assassinated` | 1:1 for famous cases | inverse (unique), subproperty of `killed` (with the upward and downward control) | Famous assassin and victim pairs are unique both ways (Booth and Lincoln, Princip and Franz Ferdinand). | Stored both ways: stored share. |
| `assassinated_in` | N:1 | chain via `located_in` to country or region | A strong place chain with famous sites (Sarajevo, Dallas). | Site and country stored; region or time zone derived. |
| `died_in`, `final_exile_on`, `executed_in` | N:1 | chain via `located_in`; `final_exile_on` subproperty of `exiled_to`; `executed_in` subproperty of `died_in` | Classic historical place facts (Napoleon on Saint Helena) with clean chains and subproperties. | Place stored; the grain above it (ocean, region, country of a territory) often derived. |
| `signed_in`, `built_in`, `found_in` | N:1 | chains via `located_in` | Documents, ships and artefacts with famous places (Treaty of Versailles, the Titanic built in Belfast, the Rosetta Stone found in Rashid): three domains keep variety high. | Place stored; country or region grain derived for mid-fame items. |
| `happened_before` | transitive | transitivity (ABox and RBox) | History's natural transitive relation; bridges are well-known orderings. | Pairwise orders between events of different eras are rarely written: derived. |
| `vassal_of` / `liege_lord_of`, `founded` / `founded_by`, `part_of_war` / `war_includes_battle` | inverse pairs | RBox inverse edits | Real inverse pairs; many-valued, so no ABox inverse questions. | Not used for ABox questions. |
| `allied_with`, `at_war_with` | symmetric | RBox symmetry edits | Textbook symmetric relations. | Not used for ABox questions. |

Cautions:
- `assassinated_in` is not a subproperty of `died_in`: Garfield was shot in
  Washington and died in New Jersey.
- `assassinated`: avoid cases with several assassins or several victims.

## Dropped, and why

| Item | Why not |
| --- | --- |
| Invented relations (salt-bond, hearth-tribute, shield-sworn and others) | Built for old insert records. |
| One-off record relations (`built_for`, `moves_water_by`, `built_as`, `pulled_by`, `court_moved_by`, `mother_in_law_of` and others) | No axioms. |
| `causes`, `effect_of` | Causal, with no role axioms. |
| `ruled`, `king_of`, `governor_of` | Many-valued with no axioms. |
| Date-valued relations (`ended_in_year`, `died_in_year`, `occurred_on` and others) | They fed arithmetic and date questions, which the current taxonomy does not include. |

## Coverage against the plan

| Plan row | Needed | Available | Status |
| --- | --- | --- | --- |
| ABox concept assertions | 12 edits | 4 class pairs | ok |
| ABox role, one-to-one | 3 edits | three superlatives, `assassinated` | ok |
| ABox role, N:1 with chains | 6 edits | `assassinated_in`, `died_in`, `final_exile_on`, `executed_in`, `signed_in`, `built_in`, `found_in` | ok |
| ABox role, many-valued with chains | 3 edits | `exiled_to`, `happened_before` | thin: reuse |
| TBox inclusion, ∃, ∀ edits | 6 each | 8 classes' axioms | ok |
| RBox inverse or symmetry edits | 9 axioms | inverse pairs above, superlative inverses, `allied_with`, `at_war_with` | ok |
| RBox chain or transitivity edits | 3 axioms | place chains, `happened_before` | ok |
| RBox subproperty edits | 6 axioms | `final_exile_on`, `executed_in`, `assassinated`, three superlatives | ok, just enough |

Added to RELATIONS.md for this topic (2026-11-18, relation checks written):
the roles `signed` and `dynasty_founded_by`.
