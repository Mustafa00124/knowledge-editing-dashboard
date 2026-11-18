# Inventory: People

> **Not ready for generation.** Needs the post-pilot revision Geography got on
> 2026-11-18 (see PILOT_FINDINGS.md): a distinguishing parent per class and a
> usage scope (CA or TBox) per pair, existential and universal axioms that state
> consequences and differ, belief set revision facts, and a mechanical
> cross-check of every claimed tag against RELATIONS.md.

The vetted concepts and roles a generating agent may use for People records,
why each was chosen, and the cautions that come with it. Axioms are defined
in [`CONCEPTS.md`](../CONCEPTS.md) and [`RELATIONS.md`](../RELATIONS.md); this
file only selects from them. Every item was judged on five things: will
models know the stored facts before the edit, can a question come out
indeterminate, which inference subtypes it supports, how many members it
offers, and whether its conclusions are likely stored or derived (and for
which fame band of members). "To probe" marks an estimate still to be
counted during generation. Approved by the user on 2026-11-18.

People is relational at heart: its roles are rich, its concepts thin. The
user kept equal counts for this topic, so the three concept pairs are each
reused about four times (12 concept-assertion slots across the three
operations), with different members each time.

## Concept types (ABox concept assertions, TBox edits)

| Class pair | Supports | Why | Stored or derived (fame band) |
| --- | --- | --- | --- |
| `NobelPeaceLaureate` / `StockholmNobelLaureate` | inheritance, existential (ceremony city), universal (awarding body, ceremony city) | The rule (Peace in Oslo, the other prizes in Stockholm) is well known; hundreds of members; short unique answers. | Membership is stored. Ceremony city is likely derived for mid-fame Stockholm laureates, likely stored for famous Peace laureates (Oslo is often named with the Peace Prize: to probe). |
| `ApolloMoonwalker` / `ApolloCommandModulePilot` | inheritance, existential, universal (walked on) | A crisp, famous split with a closed set (12 moonwalkers, 6 pilots who stayed in orbit); moving Michael Collins into the moonwalkers is a clean, recognisable counterfactual. | Mostly stored ("Collins never walked on the Moon" is a stock phrase): stored share. Less-known crew members are derived but risk the model not knowing their role (to probe). |
| `Jesuit` / `Franciscan` | inheritance, existential (order, rule), universal (founder of the order) | Distinct orders with famous founders; the order relation is already catalogued as functional. | Membership stored for the famous (Pope Francis, first Jesuit pope). The founder conclusion is likely derived for mid-fame members (to probe). |

Cautions:
- Exclude double Nobel laureates in different categories (Marie Curie,
  Linus Pauling).
- Jesuit and Franciscan have fewer famous members than the other pairs;
  check the model knows the member's order before the edit.

## Role types (ABox role assertions, RBox edits)

| Role | Profile | Supports | Why | Stored or derived (fame band) |
| --- | --- | --- | --- | --- |
| `spouse_of` | 1:1, symmetric | inverse (symmetry, unique), RBox symmetry | The cleanest symmetric one-to-one relation; famous couples everywhere. | Stored both ways for famous couples: stored share. |
| `has_presidential_successor` | 1:1 | inverse (unique), subproperty of `preceded` | A strict sequence, so both directions have unique answers; subproperty has a natural witness (a president is preceded by many earlier presidents). | Stored (presidential lists): stored share. |
| `succeeded_as_pope` | 1:1 | inverse (unique) | The same strict-sequence shape, so the operations do not all reuse presidents. | Stored for recent popes; older successions are likely derived (to probe). |
| `has_father` | N:1 | chain with `has_father` to paternal grandfather; subproperty of `child_of` | The core lineage relation. | Famous fathers stored (Leopold Mozart 16,712); paternal grandfather derived (Mozart + paternal grandfather 49). |
| `parent_of`, `mother_of` | N:M | chain to `grandparent_of`; transitivity via `ancestor_of`; `mother_of` subproperty of `parent_of` | Many-valued lineage chains and transitivity questions. | Royal lineages are stored; grandparents of non-royals are likely derived (to probe). |
| `born_in_town` | N:1 | chain via `located_in` to country or region; subproperty of `born_in` | The best place chain for people: thousands of famous birthplaces. | Birth country stored; region and time zone of the birthplace derived. |
| `buried_at` (a specific site) | N:1 | chain to city and country of burial; subproperty of `buried_in` | Famous sites give clean, determinate chain questions. | Mostly stored at city grain (Westminster Abbey, London): stored share; region grain for mid-fame sites likely derived (to probe). |
| `educated_in` | N:M | chain via `located_in` | The many-valued chain row. | Institution stored; city or country of study for mid-fame people likely derived (to probe). |
| `teacher_of` / `student_of` | N:M | RBox inverse edits | A natural inverse pair; many-valued, so no ABox inverse questions. | Not used for ABox questions. |
| `sibling_of`, `compatriot_of` | N:M, symmetric | RBox symmetry edits; `compatriot_of` also transitive | Classic symmetric relations. | Not used for ABox questions. |
| `ancestor_of` | transitive | transitivity (ABox and RBox) | The textbook transitive relation. | Stored for royal lines; derived for others (to probe). |

Cautions:
- `spouse_of`: only people married once, or the question says "first
  spouse".
- `educated_in`: people often studied in several places, so the question
  names the institution.
- `compatriot_of`: breaks for dual citizens.

## Dropped, and why

| Item | Why not |
| --- | --- |
| Fictional relations (`kestrel_bonded_to` and the like) | Built for old insert records. |
| One-off record relations (`marriage_opposed_by`, `praised_mozart_to`, `family_opposed_joining`) | No axioms; made for single questions. |
| `shares_birthday_with`, `colleague_of` | Artificial or vague. |
| `godparent_of` | Obscure: models fail the pre-edit check. |
| `cause_of_death`, `has_outcome` | Causal, with no role axioms. |
| `has_profession`, `nicknamed`, `awarded_to` | Many-valued with no axioms to use. |

## Coverage against the plan

| Plan row | Needed | Available | Status |
| --- | --- | --- | --- |
| ABox concept assertions | 12 edits | 3 class pairs | thin: each pair reused about four times (user's choice) |
| ABox role, one-to-one | 3 edits | `spouse_of`, `has_presidential_successor`, `succeeded_as_pope` | ok |
| ABox role, N:1 with chains | 6 edits | `has_father`, `born_in_town`, `buried_at` | ok |
| ABox role, many-valued with chains | 3 edits | `parent_of`/`mother_of`, `educated_in`, `ancestor_of` | ok |
| TBox inclusion, ∃, ∀ edits | 6 each | 6 classes' axioms | thin: reused |
| RBox inverse or symmetry edits | 9 axioms | parent/child, father/has_father, teacher/student, birthplace and burial inverses, successor pairs, symmetric spouse, sibling, compatriot | ok |
| RBox chain or transitivity edits | 3 axioms | `has_father`, `parent_of`, `mother_of`, `born_in_town`, `buried_at`, `educated_in` chains; `ancestor_of` | ok |
| RBox subproperty edits | 6 axioms | father/mother of parent, parent and grandparent of ancestor, `has_father` of `child_of`, `born_in_town` of `born_in`, `buried_at` of `buried_in`, `captained_national_team`, religious order, presidential successor | ok |

Added to RELATIONS.md for this topic (2026-11-18, relation checks written):
`mother_of ∘ parent_of ⊑ grandparent_of`, and the new roles
`received_prize_in`, `prize_awarded_by`, `walked_on`, `follows_rule_of`,
`in_order_founded_by`.
