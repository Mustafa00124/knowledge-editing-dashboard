# Inventory: Mathematics

Version 2 (2026-11-25), written for TEMPLATES v2 with the lessons of the
earlier topics built in: every class pair has a distinguishing parent,
universals are asked through an unnamed filler (no universal conflicts),
premise revision only for belief set revision, TBox and RBox records ask one
instance two questions of different subtypes, RBox conclusions are plainly
false before the edit (asked yes/no), no relation carries both a subproperty
and the matching chain, a functional relation is never the target of a role
chain, and expansion links go only to many-valued relations that are neither
functional nor asymmetric. Axioms live in [`CONCEPTS.md`](../CONCEPTS.md) and
[`RELATIONS.md`](../RELATIONS.md).

**Design choice.** A fact about a bare number rests on definitions and stays
computable after any edit (SPEC, Mathematics and grammar): "Is 7 the square of
49?" is answerable by arithmetic whatever the catalogue says, so a contraction
could not expect "I don't know". So:

- concept assertions are about familiar objects with a mathematical shape
  (the stop sign, a die, the Pentagon building);
- role assertions, belief sets and RBox edits come from the history of
  mathematics (who proved, wrote, taught or invented what, and where);
- no record edits a relation between bare numbers.

Numeric nominals in axioms are written as words (`{one hundred eight
degrees}`); answers use digits.

## Concept types (ABox concept assertions, TBox edits)

| Class pair | Distinguishing parents | Existential | Universal | Usage | Why |
| --- | --- | --- | --- | --- | --- |
| `RegularOctagon` / `RegularPentagon` | `RegularPolygonWithParallelSides` / `RegularPolygonWithoutParallelSides`; each parent ⊑ ∃`half_turn_view` {looks the same after a half turn} / {looks different after a half turn} | ∃`has_angle_sum` {1080°} / {540°}; ∃`has_diagonal_count` {20} / {5} | ∀`has_interior_angle` {135°} / {108°} (asked through the unnamed corner) | CA, TBox | The stop sign and the Pentagon building; consequences (angle sums, diagonals, symmetry) rather than the side count, which is the definition. |
| `Cube` / `RegularTetrahedron` | `Prism` / `Pyramid`; Prism ⊑ ∃`has_end_faces` {two identical parallel end faces}, Pyramid ⊑ ∃`has_apex` {a single apex} | ∃`has_vertex_count` {8} / {4}; ∃`has_edge_count` {12} / {6} | ∀`has_face_shape` {square} / {equilateral triangle} (asked through the unnamed face); fillers {square} ⊑ ∃`has_corner_count` {four}, {equilateral triangle} ⊑ {three} | CA, TBox | Dice (a standard die, a D4), a Rubik's Cube, a sugar cube, the Pyraminx. |
| `Triangle` / `Quadrilateral` | none (TBox only) | ∃`has_angle_sum` {180°} / {360°}; ∃`has_diagonal_count` {none} / {two} | | TBox | The yield sign and a chessboard; the parent would be the definition. |
| `RegularHexagon` | none (TBox only) | | ∀`has_interior_angle` {120°} (asked through the unnamed corner) | TBox | A honeycomb cell. |

Cautions: the stop sign is the standard (regular) octagon; the regular
tetrahedron is a triangular pyramid and the cube a square prism; the face
shape of a cube is close to its definition, so it is asked only through the
universal and the face's corner count.

## Role types (ABox role assertions, RBox edits)

| Role | Profile | Supports | Why |
| --- | --- | --- | --- |
| `most_famous_work_of` | 1:1 (superlative) | inverse (stored, from the new author), subproperty `written_by`, chains through the author (city of work, century) | Liber Abaci and Fibonacci, Disquisitiones Arithmeticae and Gauss; Al-Jabr and al-Khwarizmi, Ars Magna and Cardano (dev). |
| `first_proved_by` | N:1, functional | subproperty `proved_by` (stored), chains through the prover (nationality, birth city, whether he declined the Fields Medal) | The Poincaré conjecture and Grigori Perelman. |
| `written_in` | N:M | chains through the language (script, stored; reading direction; first letter; a country where it is official) | Euclid's Elements in Greek. |
| `invented_by` | N:1 (dev) | chains through the inventor (nationality, stored; era; another invention; city) | Logarithms and John Napier. |
| `proved_at` / `found_at` | N:1 | belief set revision premises (with `located_in`); forward step `has_capital` | The four colour theorem at the University of Illinois, the Rhind Papyrus at Thebes, Gödel's first incompleteness theorem at the University of Vienna. |
| `generalization_of` / `special_case_of` | asymmetric, inverse pair | RBox symmetry edit | The law of cosines and the Pythagorean theorem. |
| `proved` / `posed_by` / `posed` | inverse pairs | RBox inverse edit | Andrew Wiles and Fermat's Last Theorem (posed by Fermat). |
| `succeeded` / `preceded` | asymmetric, inverse pair | RBox symmetry edit | Newton succeeded Barrow as Lucasian Professor. |
| `solved_by ∘ taught_by` | chain | RBox chain edit | The Basel problem, Euler and Johann Bernoulli (who failed to solve it). |
| `doctoral_advisor_of`, `worked_at` | subproperty | RBox subproperty edits | Gauss and Riemann; Alan Turing and Bletchley Park. |
| `named_after ∘ taught` | chain | RBox chain edit (dev) | The Platonic solids, Plato and Aristotle. `named_after` is many-valued (Cauchy–Schwarz), so it may be a chain target. |

## Belief set revision facts (slots 0007, 0008, dev d104)

| Derived fact | Premise 1 | Premise 2 | Edit | Forward step |
| --- | --- | --- | --- | --- |
| The four colour theorem was proved in the United States | proved at the University of Illinois | the University of Illinois is in the United States | proved in Germany | capital: Washington, D.C. → Berlin |
| The Rhind Papyrus was found in Egypt | found at Thebes | Thebes is in Egypt | found in Mexico | Cairo → Mexico City |
| Gödel's first incompleteness theorem was proved in Austria (dev) | proved at the University of Vienna | the University of Vienna is in Austria | proved in Spain | Vienna → Madrid |

## Slot plan (revision; contraction and expansion repeat the slots)

| Id | Edit | Instance | Reasoning questions |
| --- | --- | --- | --- |
| 0001 | The stop sign is a regular pentagon (was a regular octagon) | the stop sign | inheritance (parallel opposite sides or none), existential (angle sum), universal (each corner angle), existential (number of diagonals) |
| 0002 | A standard die is a regular tetrahedron (was a cube) | a standard die | inheritance (prism or pyramid), existential (corners, stored), universal (face shape, stored), existential (edges) |
| 0003 | The Pentagon building is a regular octagon (was a regular pentagon) | the Pentagon building | as 0001, answers swapped |
| 0004 | Liber Abaci is the most famous work of Gauss (was Fibonacci) | Liber Abaci | inverse (stored, from Gauss: Disquisitiones Arithmeticae before), author (subproperty), author's city, author's century |
| 0005 | The Poincaré conjecture was first proved by Terence Tao (was Perelman) | the Poincaré conjecture | subproperty `proved_by` (stored), prover's nationality, birth city, Fields Medal |
| 0006 | Euclid's Elements was written in Arabic (was Greek) | Euclid's Elements | script (stored), reading direction, first letter, a country where the language is official |
| 0007, 0008 | belief set revision (table above) | | joint, conditional ×2, forward |
| 0009 | Every regular octagon has no two sides parallel | the UFC Octagon | inheritance, existential (half-turn view) through the new parent |
| 0010 | Every cube is a pyramid | a Rubik's Cube | inheritance, existential (apex) through the new parent |
| 0011 | The angles of every triangle add up to 360 degrees | the yield sign | existential, relational chain (a straight line or a full turn) |
| 0012 | Every quadrilateral has three diagonals | a chessboard | existential, relational subproperty (lines joining non-adjacent corners) |
| 0013 | Every face of every cube is an equilateral triangle | a sugar cube | universal, relational chain (corners of each face) |
| 0014 | Every corner of a regular hexagon is 90 degrees | a honeycomb cell | universal, inverse (yes/no) |
| 0015 | 'Is a generalization of' is symmetric (was asymmetric) | the law of cosines, the Pythagorean theorem | symmetry, inverse (`special_case_of`), yes/no |
| 0016 | 'Proved' is the inverse of 'was posed by' (was of 'was proved by') | Andrew Wiles, Fermat's Last Theorem | inverse, inverse (`posed`), yes/no |
| 0017 | 'Succeeded' is symmetric (was asymmetric) | Newton, Barrow | symmetry, inverse (`preceded`), yes/no |
| 0018 | A problem solved by a mathematician was also solved by that mathematician's teacher (was: by a student of that teacher) | the Basel problem, Euler, Johann Bernoulli | chain, inverse (`solved`), yes/no |
| 0019 | 'Was the doctoral advisor of' is a subproperty of 'was a doctoral student of' (was of 'taught') | Gauss, Riemann | subproperty, inverse, yes/no |
| 0020 | 'Worked at' is a subproperty of 'founded' (was of 'was affiliated with') | Alan Turing, Bletchley Park | subproperty, inverse (`founded_by`), yes/no |

Dev (no subject or fact shared with main): d101 a D4 die is a cube (CA);
d102 the book Al-Jabr is the most famous work of Gerolamo Cardano (1:1, Ars
Magna before the edit); d103 logarithms were invented by Archimedes (was John
Napier); d104 Gödel's first incompleteness theorem proved in Spain (belief
set); d105 every regular tetrahedron is a prism (TBox, the Pyraminx); d106
something named after a teacher is also named after that teacher's students
(RBox chain, the Platonic solids, Plato and Aristotle).

## Expansion

ABox: made-up subjects with a real object (a made-up sign, block,
manuscript, conjecture, treatise or device). TBox: a made-up class under the
real parent with one made-up member. RBox: a made-up relation with the slot's
property and one made-up pair of mathematicians or papers, its second
question through a link to a real many-valued relation (`collaborated_with`,
`corresponded_with`, `credited_with`, `cites`).

## Catalogue changes needed before the logic check (not yet made)

- **CONCEPTS.md**: a Mathematics section with `RegularOctagon` /
  `RegularPentagon` and their parents, `Cube` / `RegularTetrahedron` with
  `Prism` / `Pyramid`, the TBox-only `Triangle`, `Quadrilateral`,
  `RegularHexagon`, and the filler rows {square}, {equilateral triangle}.
- **RELATIONS.md, new roles**: `half_turn_view`, `has_interior_angle` /
  `interior_angle_of`, `has_diagonal_count`, `count_of_corner_joining_lines`,
  `has_vertex_count`, `has_edge_count`, `has_end_faces`, `has_apex`,
  `has_corner_count`, `face_corner_count`, `amounts_to_turn`,
  `angles_make_turn`, `most_famous_work_of` / `has_most_famous_work`,
  `written_by`, `active_in_century`, `first_proved_by`, `nationality`,
  `born_in_town`, `declined_award`, `written_with_script`,
  `reading_direction`, `first_letter`, `official_language_of`,
  `invented_by` / `invented`, `lived_in_era`, `lived_in`, `proved_at`,
  `found_at`, `proved_in_country`, `found_in_country`, `generalization_of` /
  `special_case_of`, `posed_by` / `posed`, `succeeded` / `preceded`,
  `solved_by` / `solved`, `taught` / `taught_by`, `solved_by_student_of`,
  `doctoral_advisor_of` / `doctoral_student_of`, `worked_at`, `founded` /
  `founded_by`, `affiliated_with` / `has_affiliate`, `named_after` /
  `namesake_of`, `named_after_teacher_of`, `collaborated_with`,
  `corresponded_with`, `credited_with` / `credited_to`, `cites`; reuse
  `has_angle_sum`, `has_face_shape`, `career_in`, `proved`, `proved_by`.
- **Fictional relations of the expansion records**: `chalk_paired_with`,
  `slate_kept_by`, `quill_twinned_with`, `proof_rooted_in`,
  `thesis_bound_to`, `desk_bound_to`, `ink_rooted_in`.

## Dropped, and why

| Item | Why not |
| --- | --- |
| Relations between bare numbers (`divides`, `square_of`, `coprime_with`) | Their conclusions are computable, so a contraction cannot expect "I don't know" and a symmetry edit fights arithmetic. |
| `PrimeNumber` / `CompositeNumber`, `EvenNumber` / `OddNumber` | Every axiom is the definition; no distinguishing parent that is not. |
| `RationalNumber` / `IrrationalNumber` | Same: "can be written as a fraction" is the definition. |
| The old v1 records ("2 + 2 equals 5") | Kept only for the old split. |
