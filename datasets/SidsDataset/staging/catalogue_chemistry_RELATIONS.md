# Staging: Chemistry catalogue additions for RELATIONS.md

Part 1: new rows for a new `### Chemistry` section (append after Mathematics). Part 2: tags added to existing rows (Technology, Finance, Physics rows).

### Chemistry

| Relation | Reads as | Semantics | Tags | Example |
| --- | --- | --- | --- | --- |
| `conducts_electricity` | substance or class a conducts electricity b (well or poorly) | associative |  | Copper conducts electricity well. |
| `reaction_with_water` | a's reaction with water is b | associative |  | Neon has no reaction with water. |
| `state_at_room_temperature` | a is b (gas, liquid or solid) at room temperature | associative |  | Neon is a gas at room temperature. |
| `has_outer_shell` | a's outermost electron shell is b | associative | `chain:shell_reactivity->reactivity` | The outer shell of neon is completely full. |
| `shell_reactivity` | an outer shell of kind a makes an element b (almost unreactive, very reactive) | associative |  | A completely full outer shell makes an element almost unreactive. |
| `reactivity` | a's reactivity is b (has_outer_shell composed with shell_reactivity) | associative |  | Neon is almost unreactive. |
| `gas_from_water_reaction` | the gas given off when a reacts with water is b | associative | `functional`, `chain:lab_test_result->gas_test_result` | The gas given off by sodium in water is hydrogen. |
| `lab_test_result` | gas a gives test result b in the classroom test for it | associative |  | Hydrogen gives a squeaky pop with a lit splint. |
| `gas_test_result` | the gas from a's reaction with water gives test result b (gas_from_water_reaction composed with lab_test_result) | associative |  | The gas from sodium in water gives a squeaky pop. |
| `neutralised_by` | class a is neutralised by b | associative |  | Acids are neutralised by bases. |
| `turns_litmus` | a turns litmus paper colour b | associative | `functional`, `subproperty:indicator_colour_in` | Vinegar turns litmus paper red. |
| `indicator_colour_in` | litmus paper shows colour b in substance a | associative |  | Litmus paper shows red in vinegar. |
| `has_taste` | a's taste is b | associative |  | Vinegar tastes sour. |
| `has_pH` | a's pH is b | associative | `inverse:pH_of` | The pH of vinegar is below seven. |
| `pH_of` | pH range a is the pH of substance b | associative | `inverse:has_pH` | A pH below seven is the pH of vinegar. |
| `symbol_of` | symbol a is the chemical symbol of element b | associative | `inverse:has_symbol`, `functional` | Fe is the symbol of iron. |
| `periodic_table_label` | a is labelled b in the periodic table (a's symbol) | associative |  | Iron is labelled Fe in the periodic table. |
| `abbreviates` | symbol a abbreviates the word b | associative | `functional` | Fe abbreviates ferrum. |
| `symbol_from_word` | a's symbol comes from the word b (has_symbol composed with abbreviates) | associative |  | The symbol of iron comes from ferrum. |
| `symbol_first_letter` | a's symbol begins with letter b (has_symbol composed with first_letter) | associative |  | The symbol of iron begins with F. |
| `honoured_by_element` | person a is honoured by the element named after them, b | associative |  | Marie Curie is honoured by curium. |
| `creator_element` | a's creator is honoured by element b (created_by composed with honoured_by_element) | associative |  | The creator of the periodic table is honoured by mendelevium. |
| `formulated_by` | law a was formulated by person b | associative | `functional`, `chain:nationality->formulator_nationality`, `chain:active_in_century->formulator_active_in`, `chain:executed_in->formulator_executed_in`, `chain:nobel_prize_count->formulator_nobel_count` | The law of conservation of mass was formulated by Antoine Lavoisier. |
| `formulator_nationality` | the formulator of law a has nationality b | associative |  | The formulator of the law of conservation of mass was French. |
| `formulator_active_in` | the formulator of law a did main work in century b | associative |  | The formulator of the law of conservation of mass worked in the 18th century. |
| `formulator_executed_in` | the formulator of law a was executed in place b | associative |  | The formulator of the law of conservation of mass was executed in Paris. |
| `formulator_nobel_count` | the formulator of law a won b Nobel Prizes | associative |  | The formulator of the law of conservation of mass won no Nobel Prize. |
| `nobel_prize_count` | person a won b Nobel Prizes | associative |  | Linus Pauling won two Nobel Prizes. |
| `element_kind` | element a is a metal or a nonmetal (b) | associative | `functional` | Gold is a metal. |
| `atomic_number` | element a has atomic number b | associative | `functional` | Carbon has atomic number 6. |
| `in_period` | element a is in period b of the periodic table | associative | `functional` | Carbon is in period 2. |
| `made_of_symbol` | the element a is made of: has symbol b (made_of composed with has_symbol) | associative |  | Diamond: made of symbol C. |
| `made_of_kind` | the element a is made of: element kind b (made_of composed with element_kind) | associative |  | Diamond is made of an element with the stated value. |
| `made_of_atomic_number` | the element a is made of: atomic number b (made_of composed with atomic_number) | associative |  | Diamond is made of an element with the stated value. |
| `made_of_period` | the element a is made of: in period b (made_of composed with in_period) | associative |  | Diamond is made of an element with the stated value. |
| `refined_from` | product a is refined from raw material b | associative | `asymmetric`, `inverse:refined_into`, `cardinality:many` | Petrol is refined from crude oil. |
| `refined_into` | raw material a is refined into product b | associative | `inverse:refined_from`, `cardinality:many` | Crude oil is refined into petrol. |
| `synthesized` | chemist a synthesized compound b | associative | `inverse:synthesized_by`, `cardinality:many` | Friedrich Wöhler synthesized urea. |
| `synthesized_by` | compound a was synthesized by chemist b | associative | `inverse:synthesized`, `cardinality:many` | Urea was synthesized by Friedrich Wöhler. |
| `named_after_place_in` | a is named after a place inside place b (named_after composed with located_in) | associative | `cardinality:many` | Berkelium is named after a place in California. |
| `made_from` | material a is made from material b | associative | `asymmetric`, `inverse:ingredient_of`, `cardinality:many` | Bronze is made from copper. |
| `ingredient_of` | material a is an ingredient of material b | associative | `inverse:made_from`, `cardinality:many` | Copper is an ingredient of bronze. |
| `catalyses` | catalyst a catalyses process b | associative | `subproperty:takes_part_in`, `cardinality:many` | Iron catalyses the Haber process. |
| `consumed_in` | substance a is used up in process b | associative | `inverse:uses_up`, `cardinality:many` | Hydrogen is used up in the Haber process. |
| `uses_up` | process a uses up substance b | associative | `inverse:consumed_in`, `cardinality:many` | The Haber process uses up hydrogen. |
| `takes_part_in` | substance a takes part in process b | associative | `inverse:involves`, `cardinality:many` | Nitrogen takes part in the Haber process. |
| `involves` | process a involves substance b | associative | `inverse:takes_part_in`, `cardinality:many` | The Haber process involves nitrogen. |
| `dissolves_in` | substance a dissolves in liquid b | associative | `subproperty:mixes_with`, `cardinality:many` | Sugar dissolves in water. |
| `reacts_with` | substance a reacts with substance b | associative | `symmetric`, `cardinality:many` | Sodium reacts with chlorine. |
| `mixes_with` | substance a mixes with substance b | associative | `symmetric`, `cardinality:many` | Water mixes with ethanol. |
| `contains_element` | substance a contains element b | associative | `inverse:element_in`, `cardinality:many` | Water contains hydrogen. |
| `element_in` | element a is in substance b | associative | `inverse:contains_element`, `cardinality:many` | Hydrogen is in water. |
| `extracted_from` | metal a is extracted from ore b | associative | `chain:named_after->ore_named_after`, `cardinality:many` | Aluminium is extracted from bauxite. |
| `ore_named_after` | the ore of metal a is named after b (extracted_from composed with named_after) | associative | `cardinality:many` | The ore of aluminium is named after Les Baux. |
| `vat_paired_with` | substance a is vat-paired with substance b (fictional; insert 0015 makes it symmetric and a subproperty of reacts_with) | associative | `cardinality:many` | The powder Zorane is vat-paired with the liquid Quilt. |
| `lab_held_by` | element a is lab-held by substance b (fictional; insert 0016 makes it the inverse of contains_element) | associative | `cardinality:many` | The element Brindium is lab-held by the liquid Corrin. |
| `mix_twinned_with` | substance a is mix-twinned with substance b (fictional; insert 0017 makes it symmetric and a subproperty of mixes_with) | associative | `cardinality:many` | The powder Hessel is mix-twinned with the liquid Orrel. |
| `blend_rooted_in` | blend a is blend-rooted in blend b (fictional; insert 0018 adds blend_rooted_in ∘ blend_rooted_in ⊑ blend_rooted_in and blend_rooted_in ⊑ contains) | associative | `cardinality:many` | The blend Varn is blend-rooted in the blend Quill. |
| `bench_sworn_to` | substance a is bench-sworn to substance b (fictional; insert 0019 makes it a subproperty of reacts_with) | associative | `cardinality:many` | The powder Dovrin is bench-sworn to the liquid Kelpa. |
| `shelf_bound_to` | sample a is shelf-bound to element b (fictional; insert 0020 makes it a subproperty of contains_element) | associative | `cardinality:many` | The sample Quillite is shelf-bound to the element Esrium. |
| `kiln_rooted_in` | blend a is kiln-rooted in blend b (fictional; dev insert d106 adds kiln_rooted_in ∘ kiln_rooted_in ⊑ kiln_rooted_in and kiln_rooted_in ⊑ contains) | associative | `cardinality:many` | The blend Tolva is kiln-rooted in the blend Halex. |

## Part 2: tags added to existing rows

- `has_symbol`: add `functional`, `inverse:symbol_of`, `subproperty:periodic_table_label`, `chain:abbreviates->symbol_from_word`, `chain:first_letter->symbol_first_letter`
- `created_by`: add `subproperty:credited_to`, `chain:honoured_by_element->creator_element`
- `made_of`: add `chain:has_symbol->made_of_symbol`, `chain:element_kind->made_of_kind`, `chain:atomic_number->made_of_atomic_number`, `chain:in_period->made_of_period`
- `named_after`: add `chain:located_in->named_after_place_in`
- `named_after`: also REMOVE `functional` and add `cardinality:many` (see the Mathematics part 3), and delete its `functional` check from relation_checks.json
- `has_symbol` reading: change "currency a uses symbol b" to "currency or element a has symbol b" (the same row serves Finance and Chemistry)

