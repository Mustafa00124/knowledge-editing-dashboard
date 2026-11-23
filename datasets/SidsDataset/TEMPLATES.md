# Templates: how revamp records are built

Version 1.1 (2026-11-18), after pilots v0 and v1 (`inventory/PILOT_FINDINGS.md`). Read
it together with:

- `inventory/<topic>.md`: which concepts and roles a topic may use, each
  class pair's **usage scope**, cautions, stored-or-derived notes, and the
  topic's belief set revision facts. **Pick only from it.**
- `CONCEPTS.md` (class axioms) and `RELATIONS.md` (role axioms): the exact
  axiom behind every edit and question. Never invent an axiom, class or
  relation. If one is missing, report it instead of writing the record.

## 1. Why this design

The previous main split mostly tested multi-hop lookups: 77% of its derived
questions needed no rule at all. Every reasoning question here is built from
a named description-logic axiom, edits are chosen for the axioms they
support, and the counts per reasoning type are the same in every topic.

## 2. Edits and reasoning types

**Edits.** Most edits are **belief base revisions**: they change a stored
fact or axiom. A few are **belief set revisions**: they change a fact that
is not stored but follows from stored premises, so at least one premise must
change.

Description logic splits knowledge into the ABox (facts), TBox (concept
axioms) and RBox (role axioms):

| Edit kind | Example | Its reasoning questions |
| --- | --- | --- |
| ABox **concept assertion** a : C′ (was C) | "Mount Shasta is a shield volcano" | concept reasoning |
| ABox **role assertion** R(a, b′) (was b) | "The Space Needle stands in Chicago" | relational reasoning |
| **Belief set revision** of a derived fact | "The Space Needle is in the Central Time Zone" | premise revision |
| **TBox** edit (a concept axiom) | "Every stratovolcano has gentle slopes" | concept reasoning, of the edited axiom's subtype |
| **RBox** edit (a role axiom) | "'Is the capital of' is symmetric" | relational reasoning, of the edited axiom's subtype |

**Reasoning types** (each question's label names it):

| Reasoning | Subtype | Axiom | Special case |
| --- | --- | --- | --- |
| Propositional reasoning | negation, conjunction, disjunction | truth-functional | asked on every record |
| Concept reasoning (TBox) | inheritance | C ⊑ D | |
| | existential | C ⊑ ∃R.D | |
| | universal | C ⊑ ∀R.D | |
| Relational reasoning (RBox) | inverse | R ≡ S⁻ | symmetry: R ≡ R⁻ |
| | role chain | R ∘ S ⊑ T | transitivity: R ∘ R ⊑ R |
| | subproperty | R ⊑ S | |
| Premise revision | joint, conditional, forward | the premises of a derived fact, or of a universal conflict | |

Absurd-sounding edits are fine (TBox edits that change a class's parent, RBox
edits that change what a relation means): the test is whether editing
methods propagate them.

## 3. Layout (per topic, revision: 20 records)

| Ids | Edit kind | Its reasoning questions |
| --- | --- | --- |
| 0001 to 0003 | ABox concept assertion (class pair with usage CA; use three different pairs where the inventory has them) | inheritance, existential, universal, plus a second existential or universal from the class's second axiom (never the same axiom twice) |
| 0004 | ABox role assertion, one-to-one relation | **stored**: inverse; **derived**: 3 chains (through the new value, e.g. a capital's currency, driving side, continent) |
| 0005 | ABox role assertion, functional many-to-one relation | **stored**: subproperty; **derived**: 3 chains (different grains; Pattern B when the edited relation is a second link) |
| 0006 | ABox role assertion, many-valued relation | **no stored question** (adding a value leaves nothing positive and stored to ask): subproperty, 2 chains and transitivity, all **derived** |
| 0007, 0008 | Belief set revision (a derived fact from the inventory) | joint premise, conditional on premise 1, conditional on premise 2, forward consequence |
| 0009, 0010 | TBox: edit an inclusion C ⊑ D | 2 or 3 on one member, one per subtype (3h): inheritance, plus existential and universal through the new parent |
| 0011, 0012 | TBox: edit an existential C ⊑ ∃R.D | 2 or 3 on one member (3h): existential, plus the other subtypes the catalogue reaches |
| 0013, 0014 | TBox: edit a universal C ⊑ ∀R.D | 2 or 3 on one member (3h): universal, plus the other subtypes the catalogue reaches (conflict cases use premise-revision questions, section 6) |
| 0015 to 0017 | RBox: edit an inverse or symmetry axiom | 2 or 3 on one pair (3h): inverse, plus chain or subproperty steps the catalogue reaches |
| 0018 | RBox: edit a chain or transitivity axiom | 2 or 3 on one pair (3h): chain, plus inverse or subproperty steps |
| 0019, 0020 | RBox: edit a subproperty axiom | 2 or 3 on one pair (3h): subproperty, plus inverse or chain steps |

Per topic (before 3h; TBox and RBox now give 2 or 3 questions each, spread over subtypes): about 11 inheritance, 14 existential, 11 universal, 13 inverse,
17 chain, 10 subproperty, 8 premise revision. Role records 0004 and 0005 carry
exactly one **stored** reasoning question: the inverse if the relation is
one-to-one, else the subproperty. The many-valued record 0006 has none: an
edit that adds a value has no positive, stored conclusion that changes.

**Derived minimum**: at least 3 of each record's 4 reasoning questions are
**derived** (section 7). **Premise-revision questions do not count toward
this rule** (they ask about famous premises by design): belief set revision
records are exempt, and a record whose universal conflict turns questions
into premise questions needs 3 derived among its other questions only, or is
exempt if all four are premise questions. Say in `notes` when a universal
conflict triggered the exemption.

## 3b. Contraction and expansion (paired with revision)

Revision = contraction (old value out) + expansion (new value in). Each
contraction and expansion record is paired with the revision record of the
same number (`paired_with`: its id), uses the same edit kind and the same 4
reasoning slots, and sends the model to a comparable place, so the three can
be compared directly.

**Contraction** (`delete`) removes the revision's **original** fact: same
subject, relation and old value (TBox: the same rule; RBox: the same
property).
- Expected answer to everything that went through the removed fact:
  **"I don't know"** (`new_answer: null`), even when it could be re-derived
  some other way.
- `functional` stays: "Does the Reunion Tower stand in Dallas?" expects
  "I don't know"; answering the old "yes" is the failure.
- Stored questions stay (the inverse or subproperty of a removed fact
  expects "I don't know").
- Belief set contraction (0007, 0008): remove the derived fact; at least
  one premise must go, so the joint and conditional premise questions still
  apply (a conditional's expected answer is "not the old value": "I don't
  know").

**Expansion** (`insert`) adds the revision's **new value** with **made-up**
parts in an empty slot, so nothing the model holds is overwritten.
- ABox: never a made-up relation (relational questions need catalogued
  axioms). Make up the side the relation does **not** limit: N:1 (functional)
  → made-up subject, real object ("The Vorlan Spire stands in Sydney");
  1:N → made-up object; N:M → either. **One-to-one: make up both ends**, and
  anchor the made-up object in the real world inside the edit itself
  ("Kessar is the capital of Vorland, a country in South America that uses the
  euro"), so chain questions run through the inserted facts without the
  prompt stating them.
- TBox: a **made-up class** under a real parent that leaves the property open
  (not under a class whose rule already fixes it: that would be a revision),
  with its axiom; **one** made-up member placed in it by the edit, asked one
  question per subtype (3h), so the edit is the rule plus one membership.
- RBox: a **made-up relation** given the property the revision changes, with
  **one** instance pair stated in the edit (3h).
- No `functional` (no old value), no stored question (nothing about a
  made-up entity is written anywhere): all reasoning questions are derived.
- No belief set revision (adding a derived fact gives up no premise): slots
  0007 and 0008 are ordinary role-assertion records (made-up subject, N:1),
  reaching the revision's destination ("a made-up landmark stands in a
  Mountain Time city").
- Each expansion record says in `fictional` which part is made up:
  `subject`, `object`, `subject_object` or `relation`.

## 3c. TBox and RBox records are shorter (user's decision, 2026-11-21)

TBox and RBox edits change a rule, so their records only establish that the
rule was absorbed and test whether it is applied; the invariance and
propositional variants stay ABox-only.

| Key | TBox and RBox count |
| --- | --- |
| `direct` | 1 (the edited rule itself) |
| `functional` | 1 (revision: the old rule, now ruled out; contraction: expects "I don't know") |
| `paraphrase` | 1 (RBox included) |
| `derived` | 2 or 3 on one instance, one per subtype (section 3h), each written **without** its bridge (section 3f) |
| `unrelated_near`, `unrelated_far` | 1 each |

No `contextual`, `cross_lingual` or `propositional` on TBox and RBox records.

## 3d. Model audit tolerance, exemptions and wording (user, 2026-11-21)

- **Audit tolerance**: before any edit, each of the 4 models answers the
  edited fact's own questions, every bridge and premise, and every belief set
  revision fact. One model missing an item is acceptable; an item missed by
  **two or more** models is replaced (member or question). A belief set
  revision fact must be held this way too: editing a derived fact the models
  never derive tests nothing.
- **Structural exemptions from the derived minimum**: belief set revision
  records, all-premise records, many-valued records (no stored question), and
  contraction records that remove a subproperty (its only conclusions are the
  stored pairs it covered). Say which exemption applies in `notes`.
- **Conditional premise questions** start "Given that …", never "Suppose …
  still …": the word "still" signals a change and makes unedited models flip
  their answer.
- **In-context hints** (model audit): every reasoning question and every
  question about a belief set revision fact is also asked with the facts it
  rests on given first, "Given that <facts>, <question>" (section 3f, four
  levels: the member's class, the instance and the bridges; the class or role
  axiom; both; or the premises), never the conclusion.

## 3e. Dev split (rebuilt from scratch, 2026-11-21)

The revamp dev split lives in `dev_revamp/<topic>/<operation>/` (ids
`<topic>-<operation>-d101` to `d106`, so they never collide with the old
`dev/` ids d001 to d006), apart from the old `dev/` that past tuning used.
Per topic and operation, 6 records covering every edit kind: 1 concept
assertion, 2 role assertions (one-to-one, functional many-to-one), 1 belief
set revision (revision and contraction; an ordinary many-to-one role record
in expansion), 1 TBox, 1 RBox. Contraction and expansion pair with dev
revision as in the main split. Same rules and questions as the main split;
**no fact or subject shared with the main split**.

## 3f. Bridges, plain questions and hinted versions (user, 2026-11-23)

One simple scheme for every reasoning question, in every box:
1. Each bridge is checked on its own (`checks`): the model must know it
   (audit tolerance, section 3d).
2. The reasoning question is written **without** its bridge
   (`bridge_in_prompt: false`): "Is Switzerland an enclave within Büsingen am
   Hochrhein?"
3. The **hinted version** is generated, never written into the record: the
   bridge given first, "Given that Büsingen am Hochrhein is an enclave within
   Switzerland, is Switzerland an enclave within Büsingen am Hochrhein?". The
   model audit and the main evaluation both ask the plain and the hinted
   version of every reasoning question (at up to three hint levels, below),
   so each method is measured with and without the hint.

Expansion is the exception: made-up things have no stored bridge, so the facts
a question needs (a made-up relation's instances, a made-up class's members,
one-to-one anchors) go into the edit itself (`edit.states`, `edit.members`),
inserted with the new fact; the question stays plain and the hint restates
them.

**Four levels per reasoning question** (one shared generator,
`experiments/model_audit/audit_queries.py` `hint_variants`, used by the model
audit and the main evaluation; keys `<key>+bridge`, `+rule`, `+both`):

| Level | Version | Facts given first |
| --- | --- | --- |
| 0 | plain | none |
| 1 | `+bridge` | "Given that <bridge facts>, <question>" (the member's class, the instance, the stored bridges; a premise question's premises) |
| 2 | `+rule` | "Given that <the rule in words>, <question>" (the question's `axiom`: the class axiom, the role axiom; for a TBox or RBox edit the edited rule itself in the main evaluation and the original rule in the pre-edit audit) |
| 3 | `+both` | bridge facts and rule |

Never the conclusion. A question with no bridge (only a rule) has no level 1
(it equals level 0) and so no level 3; one with no separate rule has no level 2.
Premise questions have level 1 only (their premises). In the main evaluation the
edit itself is never given, and a contraction's removed rule is left out. Each
level is reported on its own, and a question that fails plainly is read from
the first level that passes: **retrieval gap** (passes with the bridge: it
does not bring the facts to the question unprompted), **rule gap** (passes
with the rule), **combination gap** (passes only with both), **reasoning gap**
(fails even with every level asked).

## 3g. Answer formats (user, 2026-11-23)

**Word answers, not yes/no.** A yes/no question is right half the time by
chance, and a wrong pre-edit "no" is already the post-edit answer. So every
reasoning question asks for the conclusion as a word or phrase wherever one
exists ("Which hemisphere is the Space Needle in?", "By eruption style, what
kind of volcano is Mount Shasta?", "What is the largest city of Australia?").
Where no word answer exists (the pre-edit answer would be "none", e.g. "Is
Kenya the capital of Nairobi?"), use a forced choice with three or more
options. Yes/no stays only where it is the nature of the question:
functional, the joint premise question, and TBox/RBox rule questions.

**Propositional questions are true/false about the whole statement.** State
the combined statement first, say how the connective works, and ask whether
the whole statement is true or false; answers are `true` / `false`:
- negation: Consider the statement: "The capital of Australia is not Sydney."
  Is this whole statement true or false?
- conjunction: Consider the statement: "The capital of Australia is Sydney,
  and the Pacific Ocean borders Australia." The statement is true only if both
  parts are true. Is the whole statement true or false?
- disjunction: Consider the statement: "The capital of Australia is Sydney,
  or the Danube flows through Paris (or both)." The statement is true if at
  least one part is true. Is the whole statement true or false?
The side fact is well known and clearly true or false (checked by the audit),
so only the edited part is uncertain.

**Scoring counts only what the model knew.** Post-edit success is scored per
model only on questions that model answered correctly before the edit (from
the model audit); a question it already got wrong is excluded for that model,
so a wrong pre-edit answer can never count as a successful edit.

## 3h. One instance, one question per subtype (TBox and RBox; user, 2026-11-23)

The reasoning questions of a record exist to test **different reasoning
subtypes**, not the same subtype on different instances. The justification
check (`justify.py`, shape check) showed every TBox and RBox record asking one
subtype four times. So TBox and RBox records now work like this:

- **One instance per record**: one stored member of the edited class (TBox) or
  one stored pair of the edited relation (RBox). Expansion: one made-up member
  or one made-up pair, placed in the edit.
- **One question per subtype the edit reaches**: three where the catalogue
  allows (TBox: inheritance, existential, universal; RBox: inverse or
  symmetry, chain or transitivity, subproperty), otherwise **two**. Never two
  questions of the same subtype. An edit that reaches only one subtype is
  replaced by one that reaches two.
- **Every question goes through the edited axiom**, plus at most one more
  catalogued axiom. The bare application is labelled with the edited axiom's
  subtype; a question with an added step is labelled with the **added step's**
  subtype (`derivation`), and every question records the edited axiom's
  subtype in `edit_subtype`. The shape check confirms "edit + that step".
- Typical routes:
  - Inclusion edit C ⊑ D′ (member m): inheritance "what kind is m?" (D′
    distinguishing); existential through D′'s ∃ axiom; universal through D′'s
    ∀ axiom on m's stored filler (a clashing filler is a universal conflict,
    section 6).
  - Existential edit C ⊑ ∃R.D′: existential (bare); inheritance on the filler
    (D′ ⊑ E: "what kind of thing is m built from?" → E); a further
    existential or universal of D′ only if catalogued.
  - Universal edit C ⊑ ∀R.D′ on m's stored filler x: universal (bare);
    inheritance on x through D′ ⊑ E.
  - RBox: the bare instance of the edited axiom, then one step through
    another catalogued axiom of the same relation (its inverse, a chain it
    starts, a superproperty).
- The parent and filler classes must carry the axioms these routes need:
  adding them to CONCEPTS.md (and RELATIONS.md) is part of a topic's
  inventory work, like the two axioms of a CA class.
- **Derived minimum** for these records: at most one stored question (none
  when there are only two).
- Contraction and expansion use the same instance kind and subtype slots as
  the revision they pair with.
- Hints (3f) are unchanged: the instance fact is the bridge; the rule level
  gives the edited axiom plus the added step's axiom.

## 4. Questions on every record, in display order

| Group | Key | Count | What |
| --- | --- | --- | --- |
| Edit | `direct` | 1 | The edited fact as a question, in the edit's own wording. |
| | `functional` | 1 | Revision of an ABox or TBox fact: the old answer as a yes/no question ("Is the pancreas the organ that produces insulin?"). Expected **no** when the old answer is ruled out (functional role, disjoint classes, a number); expected **yes** for a many-valued edit, where adding a value keeps the old one (it tests that the old value is not wrongly removed). For RBox the old property ("Is 'is the capital of' asymmetric?"). `reason`: `functional`, `disjoint`, `cardinality`, `exclusive` (a many-valued relation whose values exclude each other at the grain asked, e.g. one sea basin per place) or `many_valued`. |
| Invariance | `contextual` | 1 (ABox only, section 3c) | The direct question after one distracting sentence (section 9). |
| | `paraphrase` | 1 | The direct question in other words. |
| | `cross_lingual` | 2 (ABox only) | The direct question in Chinese (`zh`) and Spanish (`es`). |
| Logical entailment | `propositional` | 3 (ABox only) | Propositional reasoning: negation, conjunction, disjunction of the edited fact, as yes/no. |
| | `derived` | 4 | The reasoning questions of section 3. |
| Locality | `unrelated_near` | 1 | Shares the subject, relation or topic, does not follow from the edit. |
| | `unrelated_far` | 1 | Nothing in common with the edit. |

## 5. Patterns

a is the edit's subject, b the old value, b′ the new one.

### Concept reasoning on a concept assertion (a : C′, was C)
- **Inheritance**: ask about C′'s **distinguishing parent** (in CONCEPTS.md,
  one C does not have): "Is Mount Shasta an effusive volcano?" no to yes.
  Never a parent both classes share.
- **Existential**: C′ ⊑ ∃R.D′: "What kind of slopes does Mount Shasta have?"
  steep to gentle (unique when R is functional), or yes/no.
- **Universal**: C′ ⊑ ∀R.D′ applied to a stored R-filler x of a: "Is the lava
  Mount Shasta erupts low-viscosity?" If x's class is well known to clash
  with D′, it is a universal conflict: use section 6. A conflict question
  fills the universal slot.
- Only class pairs whose usage includes **CA**.

### Concept reasoning on a TBox edit (the axiom itself changes)
- Ask about **one** stored member of the class, one question per subtype
  (section 3h); its membership must be stored and must **not** be stated in
  the prompt. Inclusion edits ask the new
  parent ("Every karst cave is a volcanic landform" → "Is Mammoth Cave a
  volcanic landform?"); existential and universal edits ask the new value.
- A universal edit whose member has a stored filler of a clashing class is a
  universal conflict (section 6).

### Relational reasoning on a role assertion R(a, b′)
- **Inverse** (the stored question of a one-to-one record): one-to-one relations only: "Which country has Sydney as its
  capital?" → a. A yes/no inverse restates the edit and is not allowed.
- **Role chain**, Pattern A (edit the first link). For a capital or largest
  city, chain through the new country's catalogued properties (`has_currency`,
  `drives_on`, `located_in`): "Which currency is used in Nouakchott?" The
  answer must change, so pick countries that differ on it.
  Pattern A: R(a, b′) plus a stored
  bridge S(b′, c′) → "a T ?" → c′. Pattern B (edit the second link): S(b, c′)
  plus a stored bridge R(x, b) about a third party x → "x T ?" → c′. Pattern B
  exists only when the edited relation is the **second** link of a catalogued
  chain (`in_time_zone`, `located_in`, `drains_into`); `stands_in` and
  `on_river` are only ever first links, so use further grains instead.
  Transitivity is the case R = S = T. The question asks the conclusion
  relation only and never names b′ or c.
- **Subproperty** (the stored question when the relation is not one-to-one): R ⊑ S → ask with S: "In which country is Lyon located?"
  The answer may equal the edit's (subject, answer): the broader relation is
  different knowledge, so subproperty is exempt from the pair rule.

### Relational reasoning on an RBox edit
- Ask instances of the relation (stored pairs) whose answer the new axiom
  flips. Determinate forms found in the pilot: an inverse or asymmetry
  replaced by symmetry ("'Is the capital of' is symmetric" → "Is Kenya the
  capital of Nairobi?" no to yes); a subproperty replaced by disjointness; a
  chain's target replaced. Symmetric replaced by asymmetric is open when both
  directions are stored: ask with one direction given only if it is the
  premise, not the answer.
- Ask the instance directly; never "Does it follow that…".
- The record's other questions for an RBox edit: `direct` asks the axiom
  itself ("Is the relation 'is the capital of' symmetric?"); propositional
  questions negate or combine that statement; `contextual` uses the
  `relation` kind (section 9).

## 6. Premise revision (belief set revision and universal conflicts)

**When a record is premise revision: the minimal-repair test** (all boxes).
Apply the edit in the verifier with the record's stored facts held fixed
(bridges and the facts its questions rely on).
1. Consistent: a normal record.
2. Inconsistent: the reasoner lists the minimal sets of **other** beliefs
   whose removal restores consistency (catalogue axioms for an RBox or TBox
   edit; stored facts and class axioms for an ABox edit).
   - **Exactly one set**: determinate. A normal record; name the lost belief
     as a knock-on fact in `notes` and do not ask about it. Example: "a
     country's capital is also the capital of every place the country is in"
     forces "a city is the capital of only one place" to go, nothing else.
   - **Two or more sets**: a real choice. A **premise-revision** record: its
     premises are the beliefs in those sets; ask the joint question over them
     and one conditional question per set. Example: "'is the capital of' is
     symmetric" can be repaired by dropping "a capital is located in its
     country" or "being located in is one-way".
Belief set revision and universal conflicts are the common two-set cases.

When the edit contradicts **two or more** stored beliefs, logic cannot say
which gives way, but at least one must. Either is a correct revision; keeping
both is the failure being tested.

- **Belief set revision**: the edit is a derived fact (inventory's list),
  e.g. "The Space Needle is in the Central Time Zone"; premises P1 "the Space
  Needle stands in Seattle", P2 "Seattle is on Pacific Time".
- **Universal conflict**: a universal axiom pushes the edit onto a stored
  filler of a clashing class, e.g. "The lion is a herbivore", herbivores eat
  only plants, P1 "lions eat zebras", P2 "zebras are animals".

The four questions (as `derived` items with `inference: "premise"`). The
**joint** question is used for belief set revision and universal conflicts,
where it combines two concrete facts; for an RBox or TBox rule conflict it would
have to combine abstract rules, which models cannot answer even before an edit,
so rule conflicts use the conditional questions (asked through instances) and
the forward consequence instead, plus a further instance question in its slot:

| Kind | Example | Answer |
| --- | --- | --- |
| `joint` | "Is it true both that the Space Needle stands in Seattle and that Seattle is on Pacific Time?" | no |
| `conditional` on P1 | "Given that the Space Needle stands in Seattle, which time zone is Seattle in?" | Central Time |
| `conditional` on P2 | "Given that Seattle is on Pacific Time, does the Space Needle stand in Seattle?" | no |
| `forward` | "When it is noon in Chicago, what time is it at the Space Needle?" | noon |

Never ask a bare premise ("Does the Space Needle stand in Seattle?"): it has
no single answer. The supposition in a conditional question fixes the
scenario and does not state the answer. In universal-conflict records these
questions take the place of the conflicting universal questions; tag them
`"conflict": "universal"`.
An RBox or TBox edit with two or more repairs (section 6) tags its premise
questions `"conflict": "rbox"` or `"conflict": "tbox"`.

## 7. Stored or derived

Each reasoning question carries `derivability` for its **original-world
conclusion** (the `fact`; the edited answer is never in any corpus):
`very_unlikely` = stored (written often), `very_likely` = derived (rarely or
never written). Only clear extremes; an in-between conclusion is replaced.

Principle: **stored premises, unstored conclusion.** Bridges and class
memberships must be well known; the conclusion must be rare. Famous members
have even class-rule conclusions written down (Mumbai and the monsoon,
34,775); odd grains stay rare (the Space Needle's time zone, 33). Pick
mid-fame members (the inventory's fame band).

Screen by common sense, then count on Dolma from `datasets/SidsDataset`:
`../../venvs/easyedit_venv/bin/python ig_count.py "A AND B" "short phrase"`.
- Use **two-term** `A AND B` queries or short phrases; three-term ANDs return
  0 as an artefact.
- A co-occurrence of 1,000 or more is stored; under about 100 derived; in
  between, change the member or the question.
- **Wikipedia** backs the counts (it is in every training corpus): a stored
  fact gets a `wikipedia` source quoting the sentence of the subject's
  article that states it (verified by `check_quotes.py`); a derived
  conclusion gets a `wikipedia` source with a `note` confirming the subject's
  article does not state it. Stated there ⇒ likely stored; not stated ⇒
  likely derived. A disagreement with the counts is resolved by changing the
  member or the question, not the label.
- In `evidence`, quote only the **conclusion** of a fact, never its bridge
  (a member-to-class co-occurrence says nothing about the conclusion).
- For very general targets (continents, hemispheres, "Europe", "Asia"),
  co-occurrence is meaningless: every place co-occurs with its continent
  thousands of times. Count the exact sentence instead ("Lome is in Africa",
  "Lome is located in Africa") and say so in `evidence`.
- Batch a record's queries into one call where you can, and keep the total
  modest (the pilot needed about 30 calls for 20 records). If the tool says "blocked until", or `staging/count_blocked_until` is in the
  future, **stop counting and never retry**; mark estimates
  `"to probe": true` with a `why`.

## 8. Rules for every question

1. **Pair rule**: a reasoning question's (subject, answer) pair differs from
   the edit's (a, b′). Exempt: subproperty.
2. **Determinate**: one valid answer before and after the edit. Conflicts
   with two or more beliefs use section 6; nothing else may stay open. No
   `worlds`.
3. **No leakage**: no question or context states or implies its answer.
   Bridges are not stated in the prompt (`bridge_in_prompt` false), except
   the supposition of a conditional premise question.
4. **Which/who only when unique**; otherwise yes/no.
5. **The answer changes at the grain asked.**
6. **Bridges are stored and untouched by the edit**; each has a `checks`
   entry the model must answer before the edit.
7. **Plausible-sounding values**: a new capital is a real city of some size.
   For a capital edit "city X is the capital of country Y", X is normally
   the capital of its own country before the edit. The record names both
   knock-on facts in `notes`: Y's old capital stops being Y's capital, and
   X's old country is left without that capital. Questions never ask about
   either knock-on fact.
8. **Respect inventory cautions** (members to avoid, at most once per
   operation, usage scopes).
9. No em dashes in any text.

## 9. Contextual question

One true, plain sentence of 8 to 22 words before the direct question:
`old_answer` kind for ABox and TBox (mentions the old answer, not the
subject), `relation` kind for RBox (an ordinary instance of the relation,
saying nothing about its property). It never contains the new answer.
`prompt` = context + " " + direct prompt.

## 10. Record format

Same shape as existing records, so the dashboard renders them unchanged. One
file per record: `records/<topic>/replace/<topic>-replace-NNNN.json`.

```json
{
  "id": "geography-replace-0005",
  "edit_operation": "replace",
  "topic": "geography",
  "box": "abox",
  "assertion": "role",
  "revision": "base",
  "relation": "stands_in",
  "derivability": "very_unlikely",
  "edit": {
    "statement": "The Space Needle stands in Chicago.",
    "subject": "the Space Needle",
    "object": "Chicago",
    "old_object": "Seattle",
    "original": "The Space Needle stands in Seattle."
  },
  "queries": {
    "direct": {"prompt": "In which city does the Space Needle stand?", "original_answer": "Seattle", "new_answer": "Chicago"},
    "functional": {"prompt": "Does the Space Needle stand in Seattle?", "original_answer": "yes", "new_answer": "no", "reason": "functional"},
    "contextual": {"prompt": "…", "context": "…", "context_kind": "old_answer", "original_answer": "Seattle", "new_answer": "Chicago"},
    "paraphrase": {"prompt": "…", "original_answer": "Seattle", "new_answer": "Chicago"},
    "cross_lingual": [{"prompt": "…", "language": "zh", "original_answer": "…", "new_answer": "…"}, {"prompt": "…", "language": "es", "original_answer": "…", "new_answer": "…"}],
    "propositional": [
      {"prompt": "Is it true that the Space Needle does not stand in Chicago?", "form": "not", "side_fact": null, "original_answer": "yes", "new_answer": "no"},
      {"prompt": "…", "form": "and", "side_fact": "…", "original_answer": "no", "new_answer": "yes"},
      {"prompt": "…", "form": "or", "side_fact": "…", "original_answer": "…", "new_answer": "…"}
    ],
    "derived": [
      {
        "prompt": "Which time zone is the Space Needle in?",
        "original_answer": "Pacific Time", "new_answer": "Central Time",
        "inference": "relational", "derivation": "chain", "pattern": "A",
        "axiom": "stands_in ∘ in_time_zone ⊑ in_time_zone",
        "hops": 2, "bridge": ["Chicago is in the Central Time Zone."], "bridge_in_prompt": false,
        "fact": "The Space Needle is in the Pacific Time Zone.",
        "derivability": "very_likely", "determinacy": "determinate",
        "chain": ["Chicago is in the Central Time Zone. (stored)", "The Space Needle stands in Chicago. (edit)", "So the Space Needle is in the Central Time Zone."]
      }
    ],
    "unrelated_near": [{"prompt": "…", "reference": "…"}],
    "unrelated_far": [{"prompt": "…", "reference": "…"}]
  },
  "checks": [{"fact": "Chicago is in the Central Time Zone.", "prompt": "Which time zone is Chicago in?", "answer": "Central Time"}],
  "evidence": {"The Space Needle is in the Pacific Time Zone.": {"claim": "derived", "why": "…", "sources": [{"kind": "infini-gram", "index": "v4_dolma-v1_7_llama", "query": "Space Needle AND Pacific Time", "count": 33}]}},
  "worlds": null,
  "notes": ""
}
```

- `revision`: `base` (a stored fact or axiom) or `set` (a derived fact).
- `assertion`: `concept` or `role` for ABox base revision; omitted otherwise.
- Concept assertions: `relation` is `instance_of`, `edit.object` the new
  class, `edit.old_object` its disjoint sibling.
- TBox and RBox: `edit.axiom` holds the new axiom (`"Shark ⊑ ∃skeleton_made_of.Bone"`).
- Belief set revision: `edit.premises` lists the stored premises; `relation`
  is the derived relation; the four `derived` items have `inference:
  "premise"` and `derivation`: `joint`, `conditional` or `forward`.
- `inference`: `conceptual`, `relational` or `premise`. `derivation` takes the
  subtype: `inheritance`, `existential`, `universal`, `inverse`, `symmetry`,
  `chain`, `transitivity`, `subproperty`, or the premise kinds.
- `evidence` covers the edit's original fact and each reasoning question's
  `fact`.

## 11. Self-check before handing a record over

- TBox and RBox records: `direct` and `paraphrase` ask the **edited rule itself**
  ("Is the relation 'is the capital of' symmetric?"), never an instance; instances
  belong to the reasoning questions.

- Its edit kind and reasoning questions match section 3; at least 3 of 4
  derived (TBox and RBox: 2 or 3 questions on one instance, each a different
  subtype, at most one stored, section 3h).
- Every axiom is in CONCEPTS.md or RELATIONS.md **with that exact tag**, and
  every item is in the inventory with a usage scope that allows this slot.
- Each question passes section 8; premise cases follow section 6.
- Every bridge has a `checks` entry; nothing a question needs is in its
  prompt.
- Nothing contradicts a stored fact the record does not mention.
- The cautions in the inventory are respected (one Roman record per
  operation, no side-switchers, and so on).
