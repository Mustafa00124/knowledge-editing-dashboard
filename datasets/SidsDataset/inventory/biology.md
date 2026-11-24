# Inventory: Biology

Version 2 (2026-11-24), written for TEMPLATES v2 with the Geography, People and
History lessons built in: every class pair has a distinguishing parent,
universals are asked through an unnamed filler (no universal conflicts),
premise revision only for belief set revision, TBox and RBox records ask one
instance two questions of different subtypes (or one subtype through a
different axiom), RBox conclusions are plainly false before the edit (asked
yes/no where a forced choice would be "none of them"), no relation carries
both a subproperty and the matching chain, and expansion links go only to
many-valued relations that are neither functional nor asymmetric. Axioms live
in [`CONCEPTS.md`](../CONCEPTS.md) and [`RELATIONS.md`](../RELATIONS.md); this
file selects from them. Medicine (diseases, drugs, vectors) is part of the
topic.

Biology is the richest topic for concepts: taxonomy gives crisp disjoint
classes with textbook properties.

## Concept types (ABox concept assertions, TBox edits)

| Class pair | Distinguishing parents | Existential | Universal | Usage | Why |
| --- | --- | --- | --- | --- | --- |
| `Mammal` / `Reptile` | `Endotherm` / `Ectotherm`; each parent ⊑ ∃`warms_body_by` {its own metabolism} / {heat from its surroundings, such as basking} | ∃`has_covering` {hair or fur} / {scales}; ∃`feeds_young_with` {milk} / ∃`sheds` {its skin}; Mammal also ⊑ ∃`breathes_with` {lungs} (TBox only) | ∀`has_heart_chambers` {4} / {3} (asked through the unnamed heart) | CA, TBox | Classroom biology; members everyone can place. |
| `ViralDisease` / `BacterialDisease` | `AcellularPathogenDisease` / `CellularPathogenDisease`; each parent ⊑ ∃`caused_by` {a pathogen that reproduces only inside host cells} / {a pathogen that can reproduce on its own} | ∃`caused_by` `Virus` / `Bacterium` | ∀`treated_by` `AntiviralDrug` / `Antibiotic` (asked through the unnamed drug) | CA, TBox | The most common medical misconception (antibiotics for flu) makes the contrast well known; one ∃ each plus the inherited parent ∃ (CONCEPTS rule). |
| `Insect` / `Arachnid` | none (TBox only) | ∃`has_antennae` {one pair} / ∃`has_part` {fangs (chelicerae)}; ∃`has_body_parts` {three} / {two}; ∃`breathes_with` {tracheae} / {book lungs} | ∀`has_leg_count` {6} / {8} | TBox | Crisp counts; no parent pair that is not a definition, so no CA slots. |

Cautions: no crocodilians (four-chambered hearts), no live-bearing reptiles in
the Reptile slots (boas, garter snakes); no monotremes in the Mammal slots
(they lay eggs, which no question uses but which invites argument). Viral
members must have antiviral drugs (influenza, HIV, hepatitis C, herpes,
shingles), bacterial members must be treated with antibiotics (tuberculosis,
syphilis, Lyme disease, strep throat, leprosy); no cholera (rehydration), no
COVID-19 (steroids as well), no chlamydia or rickettsia (bacteria that live
inside cells).

## Role types (ABox role assertions, RBox edits)

| Role | Profile | Supports | Why |
| --- | --- | --- | --- |
| `encodes` / `encoded_by` | 1:1 | inverse (stored), chains into what the protein does: `encodes ∘ found_in_cells ⊑ product_found_in`, `encodes ∘ lack_causes ⊑ loss_causes`, then `part_of` transitivity | The INS gene and insulin are textbook; the protein fixes cells and disease. |
| `in_genus` | N:1 | chains `in_genus ∘ in_family ⊑ in_family` (stored), `in_family ∘ in_suborder`, `in_genus ∘ has_species` (a genus-mate), `in_genus ∘ has_type_species` | Lion in Panthera; the genus fixes family and relatives. |
| `native_to` | N:M | subproperty `lives_in` (stored), chains `lives_in ∘ located_in ⊑ lives_in` (country, continent), ocean | The giant panda's mountain forests; habitat places fix geography. |
| `transmitted_by`, `in_class` | N:1 | belief set revision premises (with the vector's class); forward step `has_leg_count` | Malaria and the Anopheles mosquito (an insect, six legs). |
| `in_genus`, `in_family` | N:1 | belief set revision premises; forward step a family member | The house cat in Felis, Felis in Felidae. |
| `preys_on` / `prey_of` | asymmetric | RBox symmetry and chain edits | Lions prey on zebras. |
| `parasite_of` / `host_of` | asymmetric, inverse pair | RBox inverse and subproperty edits | Ticks are parasites of deer. |
| `causes_disease` / `disease_caused_by` | asymmetric | RBox symmetry and subproperty edits | HPV causes cervical cancer. |
| `produced_by_organ` / `produces_hormone`, `adjacent_to` | N:1, symmetric | RBox chain edit (knock-on: Func(`produced_by_organ`)) | Adrenaline and the adrenal gland, which sits on the kidney. |
| `treats` / `treated_by` | many | RBox subproperty edit | Penicillin treats syphilis. |

## Belief set revision facts (slots 0007, 0008, dev d104)

| Derived fact | Premise 1 | Premise 2 | Edit | Forward step |
| --- | --- | --- | --- | --- |
| The house cat is in the cat family (Felidae) | in the genus Felis | Felis is in the family Felidae | in the dog family (Canidae) | a family-mate: the lion → the wolf |
| Malaria is spread by an insect | spread by Anopheles mosquitoes | Anopheles mosquitoes are insects | spread by an arachnid | legs of that animal: six → eight |
| Lyme disease is spread by an arachnid (dev) | spread by ticks | ticks are arachnids | spread by an insect | eight → six |

## Slot plan (revision; contraction and expansion repeat the slots)

| Id | Edit | Instance | Reasoning questions |
| --- | --- | --- | --- |
| 0001 | The Komodo dragon is a mammal (was a reptile) | Komodo dragon | inheritance (warm- or cold-blooded), existential (body covering), universal (heart chambers), existential (milk / shedding) |
| 0002 | Tuberculosis is a viral disease (was bacterial) | tuberculosis | inheritance (cell or not; reproduces on its own), existential (pathogen), universal (kind of drug) |
| 0003 | Influenza is a bacterial disease (was viral) | influenza | inheritance, existential (pathogen), universal (kind of drug) |
| 0004 | The INS gene encodes haemoglobin (was insulin) | INS | inverse (stored), cells (red blood cells), disease from its loss, organ system |
| 0005 | The lion belongs to the genus Canis (was Panthera) | the lion | family (stored), suborder (cat-like or dog-like), a genus-mate, type species of its genus |
| 0006 | The giant panda is native to the rainforests of Madagascar (was the mountain forests of central China) | giant panda | subproperty `lives_in` (stored), country, continent, ocean |
| 0007, 0008 | belief set revision (table above) | | joint, conditional ×2, forward |
| 0009 | Every reptile is an endotherm (warm-blooded) | the green iguana | inheritance, existential (warms itself by metabolism) through the new parent |
| 0010 | Every bacterial disease is an acellular-pathogen disease | strep throat | inheritance, existential (seen only with an electron microscope) through the new parent |
| 0011 | Every mammal breathes with gills | the blue whale | existential, relational chain (takes oxygen from water) |
| 0012 | Every insect breathes with lungs | the honeybee | existential, relational subproperty (`breathes_with ⊑ has_part`, yes/no) |
| 0013 | Every viral disease is treated only with antibiotics | hepatitis C | universal, concept step through the filler (`Antibiotic ⊑ ∃attacks` {bacteria}) |
| 0014 | Every bacterial disease is treated only with antiviral drugs | syphilis | universal, inverse (`treats`) |
| 0015 | 'Preys on' is symmetric (was asymmetric) | lion, zebra | symmetry, inverse (`prey_of`), yes/no |
| 0016 | 'Preys on' is the inverse of 'is a parasite of' (was of 'is prey of') | wolf, elk | inverse, inverse (`host_of`), yes/no |
| 0017 | 'Causes disease' is symmetric (was asymmetric) | HPV, cervical cancer | symmetry, inverse (`disease_caused_by`), yes/no |
| 0018 | A hormone made by an organ is made by every organ next to it (was: released near every organ next to it) | adrenaline, adrenal gland, kidney | chain, inverse (`produces_hormone`), yes/no; knock-on Func(`produced_by_organ`) |
| 0019 | 'Is a parasite of' is a subproperty of 'is a mutualist of' (was of 'feeds on') | tick, deer | subproperty, symmetry (`mutualist_of`), yes/no |
| 0020 | 'Treats' is a subproperty of 'causes disease' (was of 'is used against') | penicillin, syphilis | subproperty, inverse (`disease_caused_by`), yes/no |

Dev (no subject or fact shared with main): d101 the dolphin is a reptile (CA);
d102 the DMD gene encodes collagen (1:1); d103 the brown bear belongs to the
genus Felis (N:1); d104 Lyme disease spread by an insect (belief set); d105
every viral disease is a cellular-pathogen disease (TBox, shingles); d106
whatever preys on an animal preys on that animal's prey (was: indirectly
feeds on it; RBox chain, bald eagle, salmon, krill).

## Expansion

ABox: made-up subjects with a real object (a made-up lizard among the mammals,
a made-up fever among the viral diseases, a made-up gene or species). TBox: a
made-up class under the real parent with one made-up member. RBox: a made-up
relation with the slot's property and one pair of made-up species, its second
question through a link to a real many-valued relation (symmetric slots:
`mutualist_of`, `adjacent_to`; chain slot: `lives_in`; subproperty slots:
`feeds_on`, `mutualist_of`).

## Catalogue changes needed before the logic check (not yet made)

- **CONCEPTS.md**: a Biology section with the parent rows `Endotherm` /
  `Ectotherm`, `AcellularPathogenDisease` / `CellularPathogenDisease`, the CA
  classes and the TBox-only `Insect` / `Arachnid`, and filler rows `Virus`,
  `Bacterium`, `AntiviralDrug` (⊑ ∃`attacks` {viruses}), `Antibiotic`
  (⊑ ∃`attacks` {bacteria}), `Gills` (⊑ ∃`takes_oxygen_from` {water}),
  `Lungs` (⊑ ∃`takes_oxygen_from` {air}).
- **RELATIONS.md, new roles**: `warms_body_by`, `has_covering`,
  `feeds_young_with`, `sheds`, `has_antennae`, `has_body_parts`,
  `found_in_cells`, `product_found_in`, `lack_causes`, `loss_causes`,
  `in_suborder`, `native_to`, `disease_caused_by`, `feeds_on`, `food_of`,
  `takes_oxygen_from`, `gets_oxygen_from`, `attacks`, `used_against`, `countered_by`,
  `released_near`, `indirectly_feeds_on`, `same_genus_as`, `genus_type_species`,
  `same_family_as`, `family_includes`, `has_wing_count`.
- **RELATIONS.md, new tags**: `preys_on` asymmetric; `parasite_of` subproperty
  `feeds_on`; `treats` subproperty `used_against`; `causes_disease` inverse
  `disease_caused_by`; `native_to` subproperty `lives_in`; `lives_in` chain
  `located_in->lives_in`; `encodes` functional; `in_family` chain
  `in_suborder`; `breathes_with` subproperty `has_part`.
- **RELATIONS.md, removals (redundancy)**: `endemic_to`'s own located_in chain
  if `native_to` reuses `lives_in`'s chain (not stepped through by the new
  records otherwise).

Fictional relations of the expansion records (rows in RELATIONS.md): `vell_bonded_with`, `nurtures`, `brannel_paired_with`, `drift_bred_in`, `harl_tethered_to`, `mend_sworn_to`, `fen_ranges_in`.

## Dropped, and why

| Item | Why not |
| --- | --- |
| `Prokaryote` / `Eukaryote` | No parent that is not a definition; members (E. coli, yeast) give thin questions. |
| `Angiosperm` / `Gymnosperm` | "Produces flowers" is the definition. |
| `caused_by_deficiency_of` as the 1:1 row | Not one-to-one (vitamin D deficiency causes rickets and osteomalacia). |
| `has_discoverer` | Discoverers are many-to-many and credit is disputed. |
| `endemic_to_island` | Island facts duplicate Geography. |
| Fictional and invented catalogue relations (`thrennates`, `drovane_of`, ...) | No axioms; kept only for the old records. |
