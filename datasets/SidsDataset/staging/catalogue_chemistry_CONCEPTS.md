## Chemistry

School-level chemistry. Every pair has a distinguishing parent, so an inheritance question flips; the outer-shell and
pH universals are asked through the unnamed shell or pH. Hydrogen is never a member (a gas above the alkali metals).

| Class | Inclusion | Existential | Universal | Disjoint sibling | Usage | Example member |
| --- | --- | --- | --- | --- | --- | --- |
| `NobleGas` | ⊑ `Nonmetal` ⊑ `ChemicalElement` | ⊑ ∃`reaction_with_water`.{no reaction}; ⊑ ∃`state_at_room_temperature`.{gas} | ⊑ ∀`has_outer_shell`.{completely full} | `AlkaliMetal` | CA, TBox | neon |
| `AlkaliMetal` | ⊑ `Metal` ⊑ `ChemicalElement` | ⊑ ∃`reaction_with_water`.{a violent reaction giving off hydrogen}; ⊑ ∃`state_at_room_temperature`.{solid}; ⊑ ∃`gas_from_water_reaction`.{hydrogen} | ⊑ ∀`has_outer_shell`.{holding a single electron} | `NobleGas` | CA, TBox | sodium |
| `Metal` | ⊑ `ChemicalElement` | ⊑ ∃`conducts_electricity`.{well} |  | `Nonmetal` | Parent | (an element that conducts well) |
| `Nonmetal` | ⊑ `ChemicalElement` | ⊑ ∃`conducts_electricity`.{poorly} |  | `Metal` | Parent | (an element that conducts poorly) |
| `Acid` | ⊑ `ProtonDonor` ⊑ `ChemicalSubstance` | ⊑ ∃`turns_litmus`.{red}; ⊑ ∃`has_taste`.{sour} | ⊑ ∀`has_pH`.{below seven} | `Base` | CA, TBox | vinegar |
| `Base` | ⊑ `ProtonAcceptor` ⊑ `ChemicalSubstance` | ⊑ ∃`turns_litmus`.{blue}; ⊑ ∃`has_taste`.{bitter} | ⊑ ∀`has_pH`.{above seven} | `Acid` | CA, TBox | baking soda |
| `ProtonDonor` | ⊑ `ChemicalSubstance` | ⊑ ∃`neutralised_by`.{bases} |  | `ProtonAcceptor` | Parent | (a substance releasing hydrogen ions in water) |
| `ProtonAcceptor` | ⊑ `ChemicalSubstance` | ⊑ ∃`neutralised_by`.{acids} |  | `ProtonDonor` | Parent | (a substance releasing hydroxide ions in water) |

Cautions: xenon forms a few compounds, so the reactivity question asks "almost unreactive"; the alkali-metal gas axiom of
the TBox edit is the separate role `gas_from_water_reaction`.
