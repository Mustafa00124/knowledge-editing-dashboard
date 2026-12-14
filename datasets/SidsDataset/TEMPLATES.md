# Templates: which edits get which reasoning questions

Version 2 (2026-11-23). This page answers one question: for each kind of edit,
which kinds of reasoning question can it carry, and how many of each a topic
ends up with. How to write the records (wording, evidence, encodings, audit
rules) is in [`BUILD_RULES.md`](BUILD_RULES.md); the axioms come from
[`CONCEPTS.md`](CONCEPTS.md) and [`RELATIONS.md`](RELATIONS.md); the picks per
topic from `inventory/<topic>.md`.

## 1. Edits and reasoning types

**Edits.** Description logic splits knowledge into facts (ABox), concept
axioms (TBox) and role axioms (RBox). An edit changes one of them:

| Edit kind | Example |
| --- | --- |
| ABox **concept assertion** a : C′ (was C) | "Mount Shasta is a shield volcano" |
| ABox **role assertion** R(a, b′) (was b) | "The Space Needle stands in Chicago" |
| **Belief set revision** of a derived fact | "The Gateway Arch is in the Mountain Time Zone" |
| **TBox** edit (a concept axiom) | "Every shield volcano is built mainly from volcanic ash" |
| **RBox** edit (a role axiom) | "'Is located in' is symmetric" |

Most edits change a stored fact or axiom (**belief base revision**). A belief
set revision changes a fact that follows from stored premises, so a premise
has to give way.

**Reasoning types** (each question's label names one):

| Reasoning | Subtype | Axiom | Special case |
| --- | --- | --- | --- |
| Propositional reasoning | negation, conjunction, disjunction | truth-functional | ABox records only |
| Concept reasoning (TBox) | inheritance | C ⊑ D | |
| | existential | C ⊑ ∃R.D | |
| | universal | C ⊑ ∀R.D | |
| Relational reasoning (RBox) | inverse | R ≡ S⁻ | symmetry: R ≡ R⁻ |
| | role chain | R ∘ S ⊑ T | transitivity: R ∘ R ⊑ R |
| | subproperty | R ⊑ S | |
| Premise revision | joint, conditional, forward | the premises of a derived fact | belief set revision only |

## 2. Which subtypes each edit can be asked

Every reasoning question goes through the edit. What decides its subtype is
the axiom the question uses together with the edit.

| Edit kind | Subtypes it can carry | What it needs from the catalogue |
| --- | --- | --- |
| ABox concept assertion a : C′ | **inheritance** (C′'s parent), **existential** (C′'s ∃ axiom), **universal** (C′'s ∀ axiom) | a class pair whose classes have different parents and their own ∃ and ∀ axioms |
| ABox role assertion R(a, b′) | **inverse** (R one-to-one), **role chain** (R a link of a chain), **subproperty** (R ⊑ S), **transitivity** | the tags of R in RELATIONS.md |
| Belief set revision | **premise revision** (joint, conditional on each premise, forward) | a derived fact the models hold, with two stored premises |
| TBox inclusion C ⊑ D′ | **inheritance**, then **existential** or **universal** through D′'s axioms | axioms on the new parent D′ |
| TBox existential C ⊑ ∃R.D′ | **existential**, then **inheritance** on the filler D′, or a **relational** step on R | a parent of D′, or a tag of R |
| TBox universal C ⊑ ∀R.D′ | **universal**, then **existential** or **inheritance** on the filler, or a **relational** step on R | the same |
| RBox inverse or symmetry | **inverse/symmetry**, then a step through another axiom of the relation | a second catalogued axiom (an inverse, a chain, a symmetry) |
| RBox role chain | **chain**, then **inverse** or **transitivity** | the same |
| RBox subproperty | **subproperty**, then a step through the broader relation's axioms | the same |

Rules of thumb:
- **ABox records** ask four reasoning questions. Concept assertions mix all
  three concept subtypes; role assertions use what the relation's tags allow.
- **TBox and RBox records** ask **one instance** two or three questions, each a
  different subtype. A TBox edit that changes a fixed value (a month, a
  shape) may take a relational second step. An RBox record may repeat a
  subtype only through a different axiom.
- **TBox and RBox base revision records** (`replace`, 0009 to 0020) ask four
  since 2026-12-12, to match ABox: q2 and q3 apply q0's and q1's subtypes to a
  second stored case (another class member, or another related pair, with
  its own bridge fact in `checks`). Open by default; choice where open would
  not grade cleanly (two answers, or an old answer of "none", which RBox
  questions mostly have: their options end in "None of them"). Each has
  yes/no variants of both polarities, and a choice variant when it is open.
  Distractors must stay false after the edit under real-world reasoning
  (no transitive ancestors, no co-workers, no other moons of the same
  planet), and a functional relation's second pair must not share an
  individual with the first. Contraction records (0009 to 0020) match their
  revision since 2026-12-13 (staging/align_contraction.py, RBox text in
  staging/align_contraction_rbox/): four reasoning questions on the same two
  cases, asking the old belief (expected "I don't know"), with variants,
  plus contextual, cross-lingual and propositional questions. A revision
  "none of them" question is reused when the removed axiom is what rules its
  options out; a positive old belief gets a choice question with its yes/no
  form as a variant. RBox contraction records whose direct question asked
  the revision's new property ask the removed one instead.
  Expansion records (0009 to 0020) keep their two reasoning questions (one
  made-up case) and since 2026-12-13 have the revision's other questions
  (staging/align_expansion.py): contextual (the revision's sentence),
  cross-lingual, propositional, and variants. TBox reasoning questions take
  the revision's other modalities with the made-up names; RBox yes/no
  ones get an open version (a choice question would need distractors
  that made-up entities cannot rule out), and the RBox paraphrase is a
  choice question like the revision's. RBox contraction questions that
  keep a yes/no question get an open version too. True/false is not a
  modality of its own: it is the yes/no modality (user, 2026-12-13), so
  no question has a true/false variant (staging/modalities/
  fix_true_false.py); only propositional questions are worded true/false.
  ABox contraction and expansion records (0001 to 0008) carry question
  modality variants since 2026-12-13: a question worded as its revision's
  takes the revision's variants (ABox expansion with the made-up subject
  swapped in; staging/align_contraction_abox.py, align_expansion.py
  --abox), the rest follow the same rule by hand (an open question gets a
  choice version and yes/no in both polarities, a choice question yes/no in
  both; the joint belief set question gets a "both true, or at least one
  false" choice).
- **Every non-propositional question has its other modalities** since
  2026-12-13 (staging/modalities/): open gets a choice version and yes/no in
  both polarities, choice gets yes/no in both, yes/no gets a choice version.
  Direct and contextual: build_direct.py (a contextual question's variants
  are its direct question's behind the same sentence). Paraphrase:
  build_paraphrase.py (yes/no in the paraphrase's own wording; choice with
  the direct question's options). Cross-lingual: build_xl.py (ABox and
  TBox) and build_xl_rbox.py (the yes/no questions), each written in its
  own language with 是/否 and Sí/No as yes/no answers. Unrelated:
  build_unrel.py, two distractors per question; with no old or new value,
  a yes/no version carries `reference` "yes" and polarity "true" (asks
  about the reference) or "no" and "false" (asks about a wrong value).
  Functional questions are the direct question's old-polarity yes/no and
  get none; so where a record has a functional question (revision and
  contraction) the direct question keeps only its new-polarity yes/no
  (2026-12-14), and expansion records keep both. Open versions only where the question has one right answer:
  no new open version was added here, and the open versions of yes/no
  questions about real entities with many answers (twin cities, wars,
  what mixes with water) were removed on 2026-12-13.
- **Premise revision is for belief set revision only.** Avoid universal
  conflicts (a universal that pushes the edit onto a stored filler of a
  clashing kind) and rule conflicts: pick a filler that does not clash, ask
  through an unnamed filler, or choose another edit.

## 3. Layout (per topic, revision: 20 records)

| Ids | Edit kind | Its reasoning questions |
| --- | --- | --- |
| 0001 to 0003 | ABox concept assertion | inheritance, existential, universal, plus a second existential |
| 0004 | ABox role assertion, one-to-one relation | inverse (stored), 3 chains |
| 0005 | ABox role assertion, functional many-to-one relation | subproperty (stored), 3 chains; finance uses inverse instead (user, 2026-12-13) |
| 0006 | ABox role assertion, many-valued relation | subproperty, 2 chains, transitivity |
| 0007, 0008 | Belief set revision | joint, conditional on premise 1, conditional on premise 2, forward |
| 0009, 0010 | TBox: edit an inclusion C ⊑ D | inheritance, plus existential through the new parent |
| 0011, 0012 | TBox: edit an existential C ⊑ ∃R.D | existential, plus inheritance on the filler or a relational step |
| 0013, 0014 | TBox: edit a universal C ⊑ ∀R.D | universal, plus existential on the filler or a relational step |
| 0015 to 0017 | RBox: edit an inverse or symmetry axiom | symmetry or inverse, plus a second inverse or symmetry step |
| 0018 | RBox: edit a chain axiom | chain, plus inverse |
| 0019, 0020 | RBox: edit a subproperty axiom | subproperty, plus transitivity or symmetry |

**Totals per topic** (revision split, Geography as built): inheritance 6,
existential 11, universal 5, inverse and symmetry 9, chain and transitivity
11, subproperty 6, premise revision 8 (56 reasoning questions). Contraction
and expansion records repeat the revision's slots (contraction: the same
questions, expecting "I don't know"; expansion: made-up parts, no premise
questions).

## 4. Questions on every record, in display order

| Group | Key | Count |
| --- | --- | --- |
| Edit | `direct` | 1 |
| | `functional` | 1 (the old answer, now ruled out; none on expansion) |
| Invariance | `contextual` | 1 (ABox; TBox and RBox base revision since 2026-12-06; TBox and RBox contraction and expansion since 2026-12-13) |
| | `paraphrase` | 1 (choice on RBox records; every paraphrase has variants in the other modalities) |
| | `cross_lingual` | 2 (ABox; TBox and RBox base revision since 2026-12-06; TBox and RBox contraction and expansion since 2026-12-13) |
| Logical entailment | `propositional` | 3 (ABox; TBox and RBox base revision since 2026-12-06; TBox and RBox contraction and expansion since 2026-12-13) |
| | `derived` | 4 on ABox records and on TBox and RBox revision and contraction records (RBox contraction records whose removed axiom has one stored case: 2); 2 on TBox and RBox expansion records |
| Locality | `unrelated_near` | 1 |
| | `unrelated_far` | 1 |

Reasoning questions are written plain; the audit and the evaluation add the
hinted versions (four levels). Answers are words or forced choices, not
yes/no (BUILD_RULES 3f, 3g).
