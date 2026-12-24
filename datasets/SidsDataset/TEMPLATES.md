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
| Propositional reasoning | negation, conjunction, disjunction and two conditional probes on revision | truth-functional and conditional | all main boxes |
| Concept reasoning (TBox) | concept subsumption | C ⊑ D | |
| | existential | C ⊑ ∃R.D | |
| | universal | C ⊑ ∀R.D | |
| Relational reasoning (RBox) | inverse | R ≡ S⁻ | symmetry: R ≡ R⁻ |
| | role chain | R ∘ S ⊑ T | transitivity: R ∘ R ⊑ R |
| | role subsumption | R ⊑ S | |
| Premise revision | joint, conditional, forward | the premises of a derived fact | belief set revision only |

## 2. Which subtypes each edit can be asked

Every reasoning question goes through the edit. What decides its subtype is
the axiom the question uses together with the edit.

| Edit kind | Subtypes it can carry | What it needs from the catalogue |
| --- | --- | --- |
| ABox concept assertion a : C′ | **concept subsumption** (C′'s parent), **existential** (C′'s ∃ axiom), **universal** (C′'s ∀ axiom) | a class pair whose classes have different parents and their own ∃ and ∀ axioms |
| ABox role assertion R(a, b′) | **inverse** (R one-to-one), **role chain** (R a link of a chain), **role subsumption** (R ⊑ S), **transitivity** | the tags of R in RELATIONS.md |
| Belief set revision | **premise revision** (joint, conditional on each premise, forward) | a derived fact the models hold, with two stored premises |
| TBox concept subsumption C ⊑ D′ | **concept subsumption**, then **existential** or **universal** through D′'s axioms | axioms on the new parent D′ |
| TBox existential C ⊑ ∃R.D′ | **existential**, then **concept subsumption** on the filler D′, or a **relational** step on R | a parent of D′, or a tag of R |
| TBox universal C ⊑ ∀R.D′ | **universal**, then **existential** or **concept subsumption** on the filler, or a **relational** step on R | the same |
| RBox inverse or symmetry | **inverse/symmetry**, then a step through another axiom of the relation | a second catalogued axiom (an inverse, a chain, a symmetry) |
| RBox role chain | **chain**, then **inverse** or **transitivity** | the same |
| RBox role subsumption | **role subsumption**, then a step through the broader relation's axioms | the same |

Main TBox and RBox expansion edits teach the rule. Give examples only in the reasoning questions, with the same case in each modality. Follow [section 3h](BUILD_RULES.md#tbox-equivalence-and-rbox-expansion) for case facts and exclusion probes.

Rules of thumb:
- **ABox records** ask four reasoning questions. Concept assertions mix all
  three concept subtypes; role assertions use what the relation's tags allow.
- **TBox and RBox records** ask two questions **per case**, each a
  different subtype. In revision 0009 the first case preserves membership
  and asks for the defining value and a property of that value. The second
  preserves the defining condition and asks for membership directly and
  through a uniquely identified referent. Both use `equivalence`, tagged
  `forward` or `reverse` respectively. The recorded chains distinguish the
  second step. Hop counts are 2, 4, 2 and 3. The second question
  counts the edit, membership and both fillers’ supporting facts across
  the two answers. This slot supersedes the repeated-subtype rule below for
  revision only. A TBox edit that changes a fixed value (a month, a
  shape) may take a relational second step. An RBox record may repeat a
  subtype only through a different axiom.
- Main RBox revision asks about asymmetry in slot 0015 and possible exceptions in slots 0016–0020. Preserve compatible rules. For revision and expansion, the [current RBox layout](BUILD_RULES.md#rbox-revision-pilot) supersedes the older two-case pattern wherever Q3 and Q4 test exclusion. See the [comparison guide](reviews/RBOX_COMPARISON.md) for coverage by operation.

- **TBox and RBox base revision records** (`replace`, 0009 to 0020) ask four
  since 2026-12-12, to match ABox. In the original two-case design, q2 and q3 apply q0's and q1's subtypes to a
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
  **Main expansion (0009 to 0020, 2026-12-14)** also asks four. Put two
  different members or two relation cases under one rule for paired forward probes only. Apply q0 and
  q1's reasoning types again in q2 and q3. Match revision's types where
  the actual expansion rule supports them (BUILD_RULES §3h). Dev keeps
  its original single case. Main expansion also includes contextual,
  cross-lingual, propositional, and variants. TBox reasoning questions take
  the revision's other modalities with the made-up names; RBox yes/no
  ones get an open version where unique and a choice version (2026-12-14,
  staging/modalities/build_rbox_exp_choice.py): "which of these", with
  distractors of the same kind from the record's other case, or a made-up
  name with 0 counts, and a chain's middle link left out. The RBox
  paraphrase is a choice question like the revision's. An expansion
  case must not assert a real-world relation between two real entities
  (it would be false, a contradiction, or already known): keep one end
  made up (geography-insert-0016 used Bergen and Stavanger until
  2026-12-14). RBox contraction questions that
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
- **Use other modalities where they admit unambiguous answers**. Since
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
  get none; so where a record has a functional question (revision, and
  ABox and TBox contraction) the direct question keeps only its new-polarity yes/no
  (2026-12-14), and expansion records keep both. Open versions only where the question has one right answer:
  no new open version was added here, and the open versions of yes/no
  questions about real entities with many answers (twin cities, wars,
  what mixes with water) were removed on 2026-12-13.
- **Main TBox revision and expansion reasoning questions (2026-12-22).**
  The historical [open question audit](reviews/TBOX_OPEN_VARIANTS.csv) covers the 261
  derived questions that lacked open wording. Question numbers start at 1.
  Easy drops the options. Reword preserves the inference with a more specific
  prompt. Set asks for every matching member of the original domain and uses
  the literal answer `None` for the empty set. A blank pre-edit gold for an
  added expansion variant means there was no original answer. Keep closed
  records why a free response would change the task. For a yes/no derived
  question the default can stay aligned with a formal assertion while one
  variant asks its negation. The opposite polarity must reverse every known
  answer and preserve unknowns.
- **Premise revision is for belief set revision only.** Avoid universal
  conflicts (a universal that pushes the edit onto a stored filler of a
  clashing kind) and rule conflicts: pick a filler that does not clash, ask
  through an unnamed filler, or choose another edit.

## 3. Layout (per topic, revision: 20 records)

| Ids | Edit kind | Its reasoning questions |
| --- | --- | --- |
| 0001 to 0003 | ABox concept assertion | concept subsumption, existential, universal, plus a second existential |
| 0004 | ABox role assertion, one-to-one relation | inverse (stored), 3 chains |
| 0005 | ABox role assertion, functional many-to-one relation | role subsumption (stored), 3 chains; finance uses inverse instead (user, 2026-12-13) |
| 0006 | ABox role assertion, many-valued relation | role subsumption, 2 chains, transitivity |
| 0007, 0008 | Belief set revision | joint, conditional on premise 1, conditional on premise 2, forward |
| 0009 | TBox revision: concept equivalence C ≡ D ⊓ ∃R.E | forward, forward with a filler property, reverse, reverse through a link |
| 0010 | TBox: edit a concept subsumption axiom C ⊑ D | concept subsumption, plus existential through the new parent |
| 0011, 0012 | TBox: edit an existential C ⊑ ∃R.D | existential, plus concept subsumption on the filler or a relational step |
| 0013, 0014 | TBox: edit a universal C ⊑ ∀R.D | universal, plus existential on the filler or a relational step |
| 0015 | RBox: edit a symmetry axiom | symmetry, plus an inverse or symmetry step |
| 0016 | RBox: edit an inverse axiom | inverse, plus a second inverse or symmetry step |
| 0017 to 0019 | RBox: edit a chain axiom (three different forms per topic among R∘R⊑R, R∘R⊑T, R∘S⊑T, R∘S⊑R) | chain or transitivity, plus inverse, symmetry or subproperty |
| 0020 | RBox: edit a subproperty axiom | subproperty, plus transitivity or symmetry |

**Historical totals before the 0009 equivalence revisions** (Geography, 2026-12-18):
inheritance 9, existential 16, universal 7, inverse and symmetry 17, chain
and transitivity 17, subproperty 6, premise revision 8 (80 reasoning
questions). Contraction
and expansion records repeat the revision's slots (contraction: the same
questions, expecting "I don't know"; expansion: made-up parts, no premise
questions).

## 4. Questions on main records, in display order

| Group | Key | Count |
| --- | --- | --- |
| Edit | `direct` | 1 |
| | `functional` | 1 where applicable. Omit on expansion and main RBox contraction. For RBox revision ask only when the old property is ruled out. Preserve compatible claims in all formats ([build rules](BUILD_RULES.md#relational-reasoning-on-an-rbox-edit)). |
| Invariance | `contextual` | 1 (ABox; TBox and RBox base revision since 2026-12-06; TBox and RBox contraction and expansion since 2026-12-13) |
| | `paraphrase` | 1 (choice on RBox records; every paraphrase has variants in the other modalities) |
| | `cross_lingual` | 2 (ABox; TBox and RBox base revision since 2026-12-06; TBox and RBox contraction and expansion since 2026-12-13) |
| Logical entailment | `propositional` | 5 on main revisions and expansions, 3 on main contractions |
| | `derived` | 4 on main, including TBox and RBox expansion (2 on RBox contraction when only one stored case is available) |
| Locality | `unrelated_near` | 1 |
| | `unrelated_far` | 1 |

Reasoning questions are written plain; the audit and the evaluation add the
hinted versions (four levels). Use applicable modalities, including yes/no when an open
answer would be ambiguous.
