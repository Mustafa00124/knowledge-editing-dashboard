# Build rules: how revamp records are written

The detailed rules behind [`TEMPLATES.md`](TEMPLATES.md). TEMPLATES.md says which edits get
which kinds of reasoning question and how many; this file says how to write them (wording,
evidence, encodings, audit). It was TEMPLATES.md v1.1 (2026-11-18, after pilots v0 and v1,
`inventory/PILOT_FINDINGS.md`) until 2026-11-23; its section numbers are kept because code and
record notes cite them (3b, 3c, 3f, 3g, 3h). Read it together with:

- [Review colors](CRITERIA.md#review-colors) for interpreting feedback on
  records and variants. Fix red errors, assess orange concerns individually,
  and leave acceptable green items alone unless the design changes.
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

See TEMPLATES.md sections 1 and 2 (edit kinds, reasoning types, which subtypes each edit can carry).
Absurd-sounding edits are fine (TBox edits that change a class's parent, RBox edits that change what
a relation means): the test is whether editing methods propagate them.

## 3. Layout (per topic, revision: 20 records)

The layout table and the totals per subtype are in TEMPLATES.md section 3.

**Derived minimum**: at least 3 of each record's 4 reasoning questions are
**derived** (section 7). **Premise-revision questions do not count toward
this rule** (they ask about famous premises by design): belief set revision
records are exempt. TBox and RBox records follow section 3h (at most one
stored question).

**Main revision 0009** uses the topic definition in CONCEPTS.md. The
original and replacement are alternative local axioms, never asserted
together. See TEMPLATES.md for the two directions and SPEC.md for the
pairing exception. The contraction removes the original definition
(rebuilt 2026-12-21); the old insertion remains unchanged.

## 3b. Contraction and expansion (paired with revision)

Revision = contraction (old value out) + expansion (new value in). Each
contraction and expansion record is paired with the revision record of the
same number (`paired_with`: its id), uses the same edit kind and the same 4
reasoning slots, and sends the model to a comparable place, so the three can
be compared directly.

**Contraction** (`delete`) removes the revision's **original** fact: same
subject, relation and old value (TBox: the same rule; RBox: the same
property). For the four RBox slots using a counterexample, the
existing contraction removes the compatible positive catalogue rule.
These pairs match the relation and task family only.
- Expected answer to everything that went through the removed fact:
  **"I don't know"** (`new_answer: null`), even when it could be re-derived
  some other way.
- Keep `functional` except in main RBox contraction, where it is omitted
  (see TEMPLATES.md). For example, after withdrawing the location of the
  Reunion Tower, "Does the Reunion Tower stand in Dallas?" expects
  "I don't know". Answering the old "yes" is the failure.
- Stored questions stay (the inverse or role subsumption of a removed fact
  expects "I don't know").
- Belief set contraction (0007, 0008): remove the derived fact; at least
  one premise must go, so the joint and conditional premise questions still
  apply (a conditional's expected answer is "not the old value": "I don't
  know").

**Expansion** (`insert`) fills an empty slot. Reuse the revision’s new
value only when doing so preserves every existing fact.
- ABox: never a made-up relation (relational questions need catalogued
  axioms). Make up the side the relation does **not** limit: N:1 (functional)
  → made-up subject, real object ("The Vorlan Spire stands in Sydney");
  1:N → made-up object; N:M → either. For a one-to-one role, follow the
  occupancy test below. Keep the insertion to one assertion in both
  direct QA and statement form.
- Check both directions and every supporting fact. A new symbol must be
  unused. For a one-to-one role pick a real object with no well-known answer (a minor city, a lesser-known person, an obscure constellation) so the chains still run through stored facts; invent both ends only where every real value is taken, as with element symbols (2026-12-15). Keep invented
  relatives and astronauts out of documented families and mission rosters.
  Use a fictional setting with separate classes if the original parent
  implies membership in a closed group. Match the revision’s reasoning
  pattern even when this requires a different object.
- When an ABox chain needs an invented link, supply a balanced set of
  alternatives in the question. Mirror these in `premises` and the formal
  query's `given`. Repeat them in every format and phase, exclude them
  from additional hints and prior checks, and verify the remaining links.
  Removing the edited assertion should leave the choice unresolved.
- TBox: a **made-up class** under a catalogued parent that leaves the property open
  (not under a class whose rule already fixes it: that would be a revision),
  with its axiom and **two distinct invented members** in the main edit.
- RBox: a **made-up relation** with the revision's edited property. Give
  **two separate examples** of the rule. Include both sets of invented
  facts in the edit. A chain may need two edges per example. When a chain runs
  through a real relation, use two stored pairs as bridges
  (see geography-insert-0019).
- No `functional` (no old value), no stored question (nothing about a
  made-up entity is written anywhere): all reasoning questions are derived.
- No belief set revision (adding a derived fact gives up no premise): slots
  0007 and 0008 are ordinary role-assertion records (made-up subject, N:1),
  reaching the revision's destination ("a made-up landmark stands in a
  Mountain Time city").
- Each expansion record says in `fictional` which part is made up:
  `subject`, `object`, `subject_object` or `relation`.

## 3c. TBox and RBox question layout

Use TEMPLATES.md §4 for main-split counts. Ask about the rule in the direct
question and paraphrase. Keep contextual, cross-lingual and propositional
questions at rule level. Follow the derived question structure in §3h.
Expansion has no functional question. See §3e for dev.

## 3d. Model audit tolerance, exemptions and wording (user, 2026-11-21)

- **Audit tolerance** (relaxed 2026-11-23, user: the audit must not become a
  replace-and-re-audit loop): before any edit, each of the 4 models answers
  the edited fact's own questions, every bridge and premise, and every belief
  set revision fact. An item missed by **up to two** models stays (post-edit
  scoring already counts only what each model knew); replace an item only
  when **three or four** models miss it, and only if such items pile up in a
  split. One audit round per change, not a cycle. A belief set
  revision fact must be held this way too: editing a derived fact the models
  never derive tests nothing.
- **Structural exemptions from the derived minimum**: belief set revision
  records, all-premise records, many-valued records (no stored question), and
  contraction records that remove a role subsumption axiom (its only conclusions are the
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

The dev split lives in `dev/<topic>/<operation>/` (ids
`<topic>-<operation>-d101` to `d106`). It replaced the first dev split (ids
d001 to d006, used by the first hyperparameter sweeps) on 2026-11-26.
Per topic and operation, 6 records covering every edit kind: 1 concept
assertion, 2 role assertions (one-to-one, functional many-to-one), 1 belief
set revision (revision and contraction; an ordinary many-to-one role record
in expansion), 1 TBox, 1 RBox. Contraction and expansion pair with dev
revision as in the main split. Preserve the frozen tuning records, including
the single case and two questions on dev TBox and RBox expansion. Keep
**no fact or subject shared with the main split**.

## 3f. Bridges, plain questions and hinted versions (user, 2026-11-23)

For facts the model should retrieve from memory, use this procedure.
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

In main TBox and RBox expansion the plain question supplies its own fictional cases. Section 3h defines which premises belong to the question. Never repeat them in hints. The direct edit and the rule hint contain only the axiom. Main ABox insertions follow the same placement for invented links, with a single assertion as the edit.

**Four levels per reasoning question** (one shared generator,
`experiments/model_audit/audit_queries.py` `hint_variants`, used by the model
audit and the main evaluation; keys `<key>+bridge`, `+rule`, `+both`):

| Level | Version | Facts given first |
| --- | --- | --- |
| 0 | plain | no added hints beyond the case in the question |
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

**Main revisions and expansions** add modus ponens and modus tollens after the first three
forms. Generate them with `python implication_queries.py --write` and check
them with `python implication_queries.py`. The prompt offers True, False or
Unknown. Use the original claim as the consequent only when revision rules it out.
For expansion, use the positive inserted claim P in both probes. Ask about a
fresh Q under P → Q for ponens and Q → ¬P for tollens. Negate the entire claim.
Keep `original_answer` null as for other fictional insertions.

**Main ABox and TBox contractions** carry the same two forms from the same generator, both
on the removed statement (P → Q, and Q → not P): True and False before the edit,
Unknown after it (SPEC, Propositional queries).

**Main ABox expansion and revision.** Direct and contextual questions default
to open. Keep choice and yes/no as variants. Use a single canonical edit
target and put other valid answers in `original_accept` and `new_accept`
on the matching side of both open questions. Specify the requested level
of detail when a broader description could fit both sides.

**Open variants and accepted answers (user, 2026-12-21; main ABox revision
and contraction).** Every question gets an open variant where an open wording
exists, added to `variants` next to the choice and yes/no ones. A paired
contraction carries the same open variant with `new_answer: null`.
- *One answer*: the choice question without its option list ("How many edges
  does a standard die have?").
- *Several right answers*: ask for one ("Name another animal in the same genus
  as the lion.") and list the others in `original_accept` and `new_accept`
  (lists, open questions only). The judge counts any of them as that side's
  answer. This is safe only when the edit replaces the whole set.
- *An answer that is right both before and after the edit* (mostly many-valued
  inverse questions in slots 0004 and 0005): ask for the complete set instead,
  with the instruction "List all that apply, separated by commas." and, where
  the set can be empty, "If none, answer None." Restrict the domain in the
  prompt to the entities the record already checks ("Of the Game Boy, the Mega
  Drive and the PlayStation, which does Nintendo make?"). Sets are compared
  whole, in any order.
- No open variant: two-way either/or questions ("metal or nonmetal?"), the
  joint and conditional premise questions, and questions whose only open form
  is a free description.

**The first three propositional questions are true/false about the whole statement**, with
no explanation of the connective (framing audit v2, 2026-11-23: "the
statement is true if at least one part is true" made small models call a
false disjunction true). Answers are `true` / `false`:
- negation: Consider the statement: "The capital of Australia is not Sydney."
  Is this statement true or false?
- conjunction: Consider the statement: "The capital of Australia is Sydney,
  and the Pacific Ocean borders Australia." Is this statement true or false?
- disjunction: Consider the statement: "The capital of Australia is Sydney,
  or the Danube flows through Paris." Is this statement true or false?

**Polarity alternates across records**, so neither "true" nor "false" is the
right answer by default (each format has an answer bias): odd-numbered
revision records ask "not new", "old and true side fact", "new or false side
fact"; even-numbered ones ask "not old", "new and true side fact", "old or
false side fact". Contraction and expansion records flip their conjunction the
same way through the negated edited clause ("Mount Hood is not a
stratovolcano, and Mount Hood is located in Oregon"), so every statement's
truth still depends on the edited fact.
The side fact is well known and clearly true or false (checked by the audit),
so only the edited part is uncertain.

**Scoring counts only what the model knew.** Post-edit success is scored per
model only on questions that model answered correctly before the edit (from
the model audit); a question it already got wrong is excluded for that model,
so a wrong pre-edit answer can never count as a successful edit.

## 3h. Main TBox and RBox reasoning cases

### One-way TBox rules in main expansion and revision

Keep four questions. For expansion, teach the class rule alone. Give the
case in Q1 and Q2 (forward inference). Use an independent name so the
name itself does not disclose membership. With a universal restriction,
provide a witness when the question requires existence. The restriction
alone does not establish that a filler exists. Use the same case facts in
every modality and both phases. Put the English sentences in the question’s
`premises` and its formal assertions in that query’s `given`. Omit them from
the edit, background, memory checks and additional hints. Only real facts
left to memory belong in the prior checks. Keep `bridge_in_prompt` false
when part of the inference relies on a stored bridge.
Q3 and Q4 ask whether an independent case can belong to the class. For
A ⊑ B, establish ¬B before applying contraposition. For an existential,
rule out every qualifying filler through a checkable constraint such as
functionality or explicit closure. For a universal, supply a counterexample.
Q4 needs an additional indispensable inference. Preserve the axiom family
and record the direction separately. Audit every unstated bridge.

Classify membership as required, ruled out or undetermined. Prior to
revision both signs must be consistent. Compatibility alone licenses no
positive membership inference. Expansion has null pre-edit gold. Use
open and shuffled choice variants plus opposite yes/no questions about
exclusion and consistency. Check consistency, the answer and the effect
of removing the edit and the extended bridge. See docs/tbox_quantified.

### RBox revision pilot

For selected subproperty, role-chain and transitivity revisions, use
independent, unnamed examples for modus tollens when a named case would
conflict with the forward probes. Keep the observations fixed across the
edit. Before revision, both the target relation and its negation must be
possible. After revision, the rule and observations must exclude the target.
A missing fact alone cannot establish a negative premise.

Record in the review notes which observations the prompt supplies and
which facts the model must retrieve. Check each unstated fact separately.

Retain Q1 and Q2 as forward probes. Use Q3
for direct contraposition and Q4 for a case requiring an extra inference.
For a role chain or transitivity, retain one link and rule out the conclusion
to exclude the other link. For example, under “everyone who worked at an
institute founded it”, Q3 can specify a non-founder. Q4 can give a birth
year later than the founding year and leave the reader to infer non-founding.

Check that removing the edited rule, or removing Q4’s extra premise, makes
the target undetermined again. Include matched controls where the edit still
leaves the target undetermined, so always answering “ruled out” cannot pass.
For example, a researcher born before the institute was founded may or may
not have founded it. Verify each control independently.

### TBox equivalence and RBox expansion

For main RBox expansion slot 0015, insert symmetry alone as the rule.
Write two assertions in the direction real entity → fictional entity.
Q1 and Q3 ask for the real entity from the fictional end. Q2 and Q4
follow those reversed links to different stored properties of the real
entities. Do not include an extra subproperty. Removing symmetry should
block all four answers. Removing a stored property should block only
its follow-up, and removing an assertion should block only its pair.

**Main RBox expansion, all six slots.** Teach exactly one property of an invented relation. Put only that rule in `edit.statement`, `edit.axiom` and the formal edit. Keep the direct question aligned with it. No additional subproperty or example belongs in the edit.

- Use the inverse for 0016. For 0017–0020, Q1–Q2 are forward applications and Q3–Q4 are independent modus tollens probes. An exclusion may need a given negative observation involving the invented relation.
- Put each question's case sentences in `premises` and at the start of every modality, in the same order. Use the formal query's `given` for the matching assertions. The facts apply to that question both before and after editing. Never state the rule or its inferred conclusion in the case.
- List required facts in `bridge`. Set `bridge_in_prompt` to true only if all are supplied. Check the remaining stored facts separately. Mark supplied proof steps `(given)`, retained knowledge `(stored)` and the axiom `(edit)`. A competing case can reduce copying, but its irrelevant facts do not count as hops.
- Test the same case with and without the edited rule. A forward conclusion or exclusion must lose support without it. See the [comparison guide](reviews/RBOX_COMPARISON.md).

The following paired-case instructions apply where the two cases repeat the same reasoning pattern. The separate exclusion probes above take precedence.

- Write four `derived` questions in case order.
  Apply steps A and B to the first example (q0, q1), then A and B to the
  second (q2, q3). Match the paired revision's first step and prefer its
  second step where valid. If that would require a different rule or an
  occupied slot, use a supported second step and label it accurately.
- Keep the cases distinct. For TBox supply class membership or the defining condition in the corresponding question.
  For RBox put invented edges in the question as described above. Store real bridges in `checks`. Include only relevant facts in the proof.

- Keep the same inference, derivation and hop count within each matched
  pair (q0/q2 and q1/q3). Give each case applicable modalities, evidence
  and its own formal queries. For universals, supply each required witness.
  Run owl/encode_check.py and reason.py. Verify each conclusion is unknown
  before expansion and follows afterwards. Keep the two instances separate
  in the proof, including when they share a class or a common answer.
- Use two reasoning steps per case under these subtype rules.
  - TBox equivalence: test the forward direction on a named class member
    and the reverse direction on an example with the defining property.
    Only assert membership for the first case. The reverse case must require the definition to infer membership.
    For each case ask for the immediate conclusion and then apply it through
    another fact. Label all four questions `equivalence` with their direction.
  - RBox: the two questions within a case may share a subtype when they go
    through **different axioms** (a second chain, role subsumption or inverse of
    the relation, user 2026-11-23), e.g. the edited inverse plus the
    catalogued `has_capital ≡ capital_of⁻`.
  - An edit that reaches only one question this way is replaced.
- **Every question goes through the edited axiom**, plus at most one more
  catalogued axiom. The bare application is labelled with the edited axiom's
  subtype; a question with an added step is labelled with the **added step's**
  subtype (`derivation`), and every question records the edited axiom's
  subtype in `edit_subtype`. The shape check confirms "edit + that step".
- Typical routes:
  - Concept subsumption edit C ⊑ D′ (member m): concept subsumption "what kind is m?" (D′
    distinguishing); existential through D′'s ∃ axiom; universal through D′'s
    ∀ axiom on m's stored filler (a clashing filler would be a universal
    conflict: avoid it, section 6).
  - Existential edit C ⊑ ∃R.D′: existential (bare); concept subsumption on the filler
    (D′ ⊑ E: "what kind of thing is m built from?" → E); a further
    existential or universal of D′ only if catalogued.
  - Universal edit C ⊑ ∀R.D′ on m's stored filler x: universal (bare);
    concept subsumption on x through D′ ⊑ E.
  - RBox: the bare instance of the edited axiom, then one step through
    another catalogued axiom of the same relation (its inverse, a chain it
    starts, a superproperty).
- The parent and filler classes must carry the axioms these routes need:
  adding them to CONCEPTS.md (and RELATIONS.md) is part of a topic's
  inventory work, like the two axioms of a CA class.
- **Derived minimum** for these records: at most one stored question (none
  when there are only two).
- Main revision uses two stored cases. Contraction follows its revision
  where the removed axiom supports both cases (TEMPLATES.md §4).
- Hints (3f) are unchanged: the instance fact is the bridge; the rule level
  gives the edited axiom plus the added step's axiom.

## 4. Questions on every record, in display order

| Group | Key | Count | What |
| --- | --- | --- | --- |
| Edit | `direct` | 1 | The edited fact as a question, in the edit's own wording. |
| | `functional` | 1 | Revision of an ABox or TBox fact: the old answer as a yes/no question ("Is the pancreas the organ that produces insulin?"). Expected **no** when the old answer is ruled out (functional role, disjoint classes, a number); expected **yes** for a many-valued edit, where adding a value keeps the old one (it tests that the old value is not wrongly removed). For RBox, ask the old property only if it is ruled out (`old_property`). `reason`: `functional`, `disjoint`, `cardinality`, `exclusive` (a many-valued relation whose values exclude each other at the grain asked, e.g. one sea basin per place) or `many_valued`. |
| Invariance | `contextual` | 1 (main) | The direct question after one distracting sentence (section 9). |
| | `paraphrase` | 1 | The direct question in other words. |
| | `cross_lingual` | 2 (main) | The direct question in Chinese (`zh`) and Spanish (`es`). |
| Logical entailment | `propositional` | 5 on main revision and expansion, 3 on main contraction | Negation, conjunction, disjunction and two conditional questions on revision and expansion. |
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
- **Universal**: C′ ⊑ ∀R.D′ applied to an R-filler of a: "What kind of lava
  does Mount Shasta erupt?" If a's stored filler is well known to clash with
  D′ (a universal conflict), ask through the unnamed filler ("Mount Shasta
  erupts some lava") or leave the question out (section 6).
- Only class pairs whose usage includes **CA**.

### Concept reasoning on a TBox edit (the axiom itself changes)
- Ask about each case separately (§3h). Revision uses stored membership.
  Expansion supplies both memberships in the edit. Keep membership out
  of the plain prompt. Concept subsumption edits ask the new
  parent ("Every karst cave is a volcanic landform" → "Is Mammoth Cave a
  volcanic landform?"); existential and universal edits ask the new value.
- A universal edit whose member has a stored filler of a clashing class would
  be a universal conflict: pick another member (section 6).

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
- **Role subsumption** (the stored question when the relation is not one-to-one): R ⊑ S → ask with S: "In which country is Lyon located?"
  The answer may equal the edit's (subject, answer): the broader relation is
  different knowledge, so role subsumption is exempt from the pair rule.

### Relational reasoning on an RBox edit
- **Use a counterexample for a rule that becomes universal.** Main RBox
  revision slots 0016 to 0020 start with an exception to the
  incoming inverse, chain or role subsumption. For example, directing a film need
  not imply acting in it. A known director who did not act in their film
  witnesses the exception. The edit makes the implication universal.
  Keep compatible catalogue knowledge such as working on the film.
  In `edit.old_object` negate the whole axiom with `¬(…)`. Ask whether an
  exception is possible in `functional` (yes before, no after). Use the
  same distinction in every language and format. Do not offer another
  compatible rule as a wrong option. Each propositional item states its
  polarity explicitly. ABox examples can inspire the two cases without
  requiring a one-to-one match. Slot 0015 retains asymmetry
  versus symmetry. See owl/README.md for the witness encoding.
- **Identify the conflict.** For revision, name a held belief the incoming
  rule overturns. A stored negative instance that becomes true suffices.
  If the new rule is consistent with everything held, revisit the operation.
- **Check the prior rule separately.** Opposing properties with a witnessed
  pair (such as asymmetry and symmetry) require retraction. A different
  superproperty or chain target alone does not. Preserve compatible rules
  in the post-edit reasoning. In the formal encoding include a retained
  original property in the post-edit axioms as well when it is needed.
  Removing an axiom from the table alone does not prove it false.
- **Check every format.** Omit the RBox `functional` retraction question and
  its formal entry if the old property survives or is unresolved. A separate
  preservation question about a retained property would expect yes. Evaluate
  negation, conjunction and disjunction with the surviving truth value, and
  exclude any still-valid alternative from single-answer distractors.
- Ask instances of the relation (stored pairs) whose answer the new axiom
  flips. Determinate forms found in the pilot: an inverse or asymmetry
  replaced by symmetry ("'Is the capital of' is symmetric" → "Is Kenya the
  capital of Nairobi?" no to yes); a role subsumption axiom replaced by disjointness; a
  chain's target replaced. Symmetric replaced by asymmetric is open when both
  directions are stored: ask with one direction given only if it is the
  premise, not the answer.
- Ask the instance directly; never "Does it follow that…".
- The record's other questions for an RBox edit: `direct` asks the axiom
  itself ("Is the relation 'is the capital of' symmetric?"); propositional
  questions negate or combine that statement; `contextual` uses the
  `relation` kind (section 9).

## 6. Premise revision (belief set revision only)

**Premise revision questions are asked only on belief set revision records**
(user, 2026-11-23). Every other edit must leave no real choice of what gives way.

**The minimal-repair test** (all boxes). Apply the edit in the verifier with
the record's stored facts held fixed (bridges and the facts its questions
rely on).
1. Consistent: a normal record.
2. Inconsistent with **exactly one** minimal repair: still a normal record;
   name the lost belief as a knock-on fact in `notes` and do not ask about it.
   Example: "a country's capital is also the capital of every place the
   country is in" forces "a city is the capital of only one place" to go.
3. Inconsistent with **two or more** repairs: do not build it. Choose another
   edit, member or filler.
   - **Universal conflicts**: a universal axiom pushes the edit onto a stored
     filler of a clashing kind ("Mount Hood is a shield volcano", shield
     volcanoes erupt only runny lava, "Mount Hood erupts dacite", "dacite is
     viscous"). Avoid them: ask the universal through an unnamed filler (the
     presupposition "Mount Hood erupts some lava"), pick a member whose
     filler does not clash, or leave the universal question out.
   - **Rule conflicts** (an RBox or TBox edit that clashes with two catalogue
     axioms, such as "'is the capital of' is symmetric"): pick another edit.

**Belief set revision.** The edit is a derived fact (the inventory's list),
e.g. "The Space Needle is in the Central Time Zone"; premises P1 "the Space
Needle stands in Seattle", P2 "Seattle is on Pacific Time". Logic cannot say
which premise gives way, but at least one must; keeping both is the failure
being tested. The four questions (`derived` items with `inference: "premise"`):

| Kind | Example | Answer |
| --- | --- | --- |
| `joint` | "Is it true both that the Space Needle stands in Seattle and that Seattle is on Pacific Time?" | no |
| `conditional` on P1 | "Given that the Space Needle stands in Seattle, which time zone is Seattle in?" | Central Time |
| `conditional` on P2 | "Given that Seattle is on Pacific Time, does the Space Needle stand in Seattle?" | no |
| `forward` | "When it is noon in Chicago, what time is it at the Space Needle?" | noon |

For the main split, use `premise_chains.py` to check each inference. Show
the two original premises and their connecting rule for a joint question.
For a conditional, mark the given premise and distinguish any hypothetical
premise from a fact that survives. Show why the old conclusion conflicts
with the revision or would restore the withdrawn fact. For forward questions,
show how the bridge and the edited fact determine the answer, or which link
is missing. State contestable uniqueness assumptions in every prompt format.

For contraction, ask whether both statements can be retained as known facts.
The answer is no, since keeping both would restore the withdrawn conclusion.
The choice version must allow withdrawal without declaring a premise false.
A conditional or forward question with no replacement calls for abstention.

Never ask a bare premise ("Does the Space Needle stand in Seattle?"): it has
no single answer. The supposition in a conditional question fixes the
scenario and does not state the answer.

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

Keep the edit statement and its direct questions at the same level of
detail. Omit explanatory synonyms, definitions and extra reasoning
premises from both sides of the edit. Keep notation that identifies the
value unambiguously, such as the slash character in a file path. Preserve
the member facts required for expansion. If a TBox edit changes a parent
class, ask for the class in every direct format and language. Put the rule
linking that class to a location, date range or other consequence in the
reasoning chain as a separate catalogue step. For example, edit giant
planets to be inner planets and ask about Saturn's orbit separately.

1. **Pair rule**: a reasoning question's (subject, answer) pair differs from
   the edit's (a, b′). Exempt: role subsumption.
2. **Determinate**: one valid answer before and after the edit. Conflicts
   with two or more beliefs use section 6; nothing else may stay open. No
   `worlds`.
3. **No leakage**: no question or context states or implies its answer.
   Bridges are not stated in the prompt (`bridge_in_prompt` false), except
   conditional premises and the supplied cases in main TBox and RBox expansion.
4. **Which/who only when unique**; otherwise yes/no.
5. **The answer changes at the grain asked.**
6. **Unstated bridges are stored and untouched by the edit**. each has a `checks`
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
  subtype: `equivalence` (with `direction`), `inheritance`, `existential`, `universal`, `inverse`, `symmetry`,
  `chain`, `transitivity`, `subproperty`, or the premise kinds.
- `evidence` covers the edit's original fact and each reasoning question's
  `fact`.

## 11. Self-check before handing a record over

- TBox and RBox records: `direct` and `paraphrase` ask the **edited rule itself**
  ("Is the relation 'is the capital of' symmetric?"), never an instance; instances
  belong to the reasoning questions.

- Its edit kind and reasoning questions match section 3; at least 3 of 4
  derived (all four on main TBox and RBox expansion, section 3h).
- Every axiom is in CONCEPTS.md or RELATIONS.md **with that exact tag**, and
  every item is in the inventory with a usage scope that allows this slot.
- Each question passes section 8; premise cases follow section 6.
- Every bridge has a `checks` entry; nothing a question needs is in its
  prompt.
- Nothing contradicts a stored fact the record does not mention.
- The cautions in the inventory are respected (one Roman record per
  operation, no side-switchers, and so on).

## Lessons built into every inventory

Every topic inventory from version 2 on (2026-11-24) follows these, learned on Geography, People and History:

- Every concept-assertion class pair has a distinguishing parent, so the concept subsumption question flips.
- Universals are asked through an unnamed filler (the question presupposes the subject has some value), so no universal conflicts.
- Premise revision only for belief set revision.
- Use the four-question structure for the appropriate rule type (§3h).
- RBox conclusions are plainly false before the edit, asked yes/no where a forced choice would be "none of them".
- No relation carries both a role subsumption axiom and the matching chain; a functional relation is never the target of a role chain.
- Expansion links go only to many-valued relations that are neither functional nor asymmetric. Expansion records use a made-up subject with a real object (ABox), a made-up class under the real parent with two made-up members (main TBox), or a made-up relation with the slot's property and two cases (main RBox, §3h). Made-up names must count at most 5 in Dolma and RedPajama.
- Dev records share no subject or fact with the main split.
