# Inventory: Chemistry

Version 2 (2026-11-25). The rules every topic follows are in [BUILD_RULES.md](../BUILD_RULES.md) ("Lessons built into every inventory"); the axioms are in [CONCEPTS.md](../CONCEPTS.md) and [RELATIONS.md](../RELATIONS.md).

## Slot plan

| Id | Edit | Instance | Reasoning questions |
| --- | --- | --- | --- |
| 0001 | Neon is an alkali metal (was a noble gas) | neon | inheritance (metal or nonmetal), existential (reaction with water), universal (outer shell), existential (state at room temperature) |
| 0002 | Vinegar is a base (was an acid) | vinegar | inheritance (hydrogen or hydroxide ions), existential (litmus), universal (pH), existential (taste) |
| 0003 | Sodium is a noble gas (was an alkali metal) | sodium | as 0001, answers swapped; inheritance and water reaction stored |
| 0004 | Iron's chemical symbol is Ag (was Fe) | iron | inverse (stored, from Ag: silver before the edit), periodic-table label (subproperty), Latin source word, first letter |
| 0005 | The periodic table was created by Marie Curie (was Mendeleev) | the periodic table | subproperty `credited_to` (stored), creator's nationality, element named after the creator, birth city |
| 0006 | Diamond is made of gold (was carbon) | diamond | symbol (stored), metal or nonmetal, atomic number, period |
| 0007, 0008 | belief set revision (table above) | | joint, conditional ×2, forward |
| 0009 | A chemical element is a noble gas if and only if it belongs to Group 1 of the periodic table. | Neon and Sodium | concept equivalence, twice in each direction |
| 0010 | Every alkali metal is a nonmetal | lithium | inheritance, existential (conducts electricity) through the new parent |
| 0011 | Every alkali metal gives off oxygen in water | potassium | existential, relational chain (the gas's classroom test) |
| 0012 | Every acid turns litmus paper blue | lemon juice | existential, relational subproperty (`indicator_colour_in`) |
| 0013 | Every noble gas has one outer electron | xenon | universal, relational chain (reactivity) |
| 0014 | Every base has a pH below 7 | bleach | universal, inverse (yes/no) |
| 0015 | 'Is refined from' is symmetric (was asymmetric) | petrol, crude oil | symmetry, inverse (`refined_into`), yes/no |
| 0016 | 'Synthesized' is the inverse of 'was discovered by' (was of 'was synthesized by') | Friedrich Wöhler, urea | inverse, inverse (`discovered`), yes/no |
| 0017 | 'Is made from' is symmetric (was asymmetric) | bronze, copper | symmetry, inverse (`ingredient_of`), yes/no |
| 0018 | An element named after a place is also named after that place's region (was: after a place in it) | berkelium, Berkeley, California | chain, inverse (`namesake_of`), yes/no |
| 0019 | 'Catalyses' is a subproperty of 'is used up in' (was of 'takes part in') | iron, the Haber process | subproperty, inverse (`uses_up`), yes/no |
| 0020 | 'Dissolves in' is a subproperty of 'reacts with' (was of 'mixes with') | sugar, water | subproperty, symmetry of `reacts_with`, yes/no |

Dev (no subject or fact shared with main): d101 baking soda is an acid (CA);
d102 lead's chemical symbol is Sn (1:1, tin before the edit); d103 the law of
conservation of mass was formulated by Linus Pauling (was Lavoisier); d104
aspirin developed in Brazil (belief set); d105 every base releases hydrogen
ions in water (TBox, ammonia); d106 a metal is also named after its ore's
namesake (RBox chain, aluminium, bauxite and Les Baux).

## Concept types (concept assertions and TBox edits)

| Class pair | Distinguishing parents | Existential | Universal | Usage | Why |
| --- | --- | --- | --- | --- | --- |
| `NobleGas` / `AlkaliMetal` | `Nonmetal` / `Metal`; Metal ⊑ ∃`conducts_electricity` {well}, Nonmetal ⊑ {poorly} | ∃`reaction_with_water` {no reaction} / {a violent reaction giving off hydrogen}; ∃`state_at_room_temperature` {gas} / {solid} | ∀`has_outer_shell` {completely full} / {holding a single electron} (asked through the unnamed shell) | CA, TBox | The two ends of the periodic table every student meets: neon, argon, xenon against sodium, lithium, potassium. |
| `Acid` / `Base` | `ProtonDonor` / `ProtonAcceptor` (releases hydrogen or hydroxide ions in water); ProtonDonor ⊑ ∃`neutralised_by` {bases}, ProtonAcceptor ⊑ {acids} | ∃`turns_litmus` {red} / {blue}; ∃`has_taste` {sour} / {bitter} | ∀`has_pH` {below seven} / {above seven} (asked through the unnamed pH) | CA, TBox | Kitchen and household members: vinegar, lemon juice against baking soda, ammonia, bleach. |

Cautions: hydrogen is never a member (it sits above the alkali metals but is a
gas); the alkali-metal gas axiom for the TBox edit is a separate role
(`gas_from_water_reaction`) from the CA reaction axiom; xenon forms a few
compounds, so the reactivity question asks "almost unreactive".

## Role types (role assertions and RBox edits)

| Role | Profile | Supports | Why |
| --- | --- | --- | --- |
| `has_symbol` / `symbol_of` | 1:1 | inverse (stored, from the new symbol), subproperty `periodic_table_label`, chains through the symbol (Latin source word, first letter) | Fe and iron, Ag and silver; dev Pb and lead, Sn and tin. |
| `created_by` | N:1, functional | subproperty `credited_to` (stored), chains through the creator (nationality, the element named after them, birth city) | The periodic table and Mendeleev. |
| `made_of` | N:M | chains through the element (symbol, stored; metal or nonmetal; atomic number; period) | Diamond and carbon. |
| `formulated_by` | N:1 (dev) | chains through the person (nationality, stored; century; how he died; Nobel Prizes) | The law of conservation of mass and Lavoisier. |
| `invented_at` / `developed_at` | N:1 | belief set revision premises (with `located_in`); forward step `has_capital` | Nylon at DuPont, stainless steel at Sheffield, aspirin at Bayer. |
| `refined_from` / `refined_into` | asymmetric, inverse pair | RBox symmetry edit | Petrol and crude oil. |
| `synthesized` / `discovered_by` / `discovered` | inverse pairs | RBox inverse edit | Friedrich Wöhler and urea (discovered decades earlier; Physics 0016 already edits `discovered ≡ named_after⁻`). |
| `made_from` / `ingredient_of` | asymmetric, inverse pair | RBox symmetry edit | Bronze and copper. |
| `named_after ∘ located_in` | chain | RBox chain edit | Berkelium, Berkeley and California. `named_after` is many-valued, so it may be a chain target. |
| `catalyses`, `dissolves_in` | subproperty | RBox subproperty edits | Iron in the Haber process; sugar in water. |
| `extracted_from ∘ named_after` | chain | RBox chain edit (dev) | Aluminium, bauxite and Les Baux. |

## Belief set revision facts

| Derived fact | Premise 1 | Premise 2 | Edit | Forward step |
| --- | --- | --- | --- | --- |
| Ozone is made of an element with atomic number 8 | Ozone is made of oxygen | Oxygen has atomic number 8 | Ozone is made of an element with atomic number 16 | How many electrons does a neutral atom of the element that ozone is made of have: 8 → 16 |
| The outer skin of the Statue of Liberty is made of an element with atomic number 29 | The outer skin of the Statue of Liberty is made of copper | Copper has atomic number 29 | The outer skin of the Statue of Liberty is made of an element with atomic number 79 | How many electrons does a neutral atom of the element that the outer skin of the Statue of Liberty is made of have: 29 → 79 |
| Aspirin was developed in Germany (dev) | developed at Bayer | Bayer is in Germany | developed in Brazil | Berlin → Brasília |

## Dropped, and why

| Item | Why not |
| --- | --- |
| `IonicCompound` / `CovalentCompound` | Polar covalent bonds blur the line; no crisp axioms for every member. |
| Oxidation states, reaction equations | Numbers and balancing are arithmetic, not description logic. |
| Discoveries of oxygen, radium, polonium as N:1 | Shared credit (Priestley and Scheele, the Curies) makes them many-valued. |
| Penicillin | Used by Biology. |

## Main TBox revision 0009

Concept equivalence with an existential restriction. Revision only.

- Original: `NobleGas ≡ ChemicalElement ⊓ ∃in_group.{Group 18}`
- Revised: `NobleGas ≡ ChemicalElement ⊓ ∃in_group.{Group 1}`

A chemical element is a noble gas if and only if it belongs to Group 18 of the periodic table. The counterfactual replaces this entire definition.
See [the scope of revision definitions](../CONCEPTS.md#revision-definitions).
