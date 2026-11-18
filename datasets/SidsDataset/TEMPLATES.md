# Templates: how revamp records are built

Draft v0 (2026-11-18), written for the first pilot (revision only, three
topics). It holds the inference types, the question patterns, the per-record
layout, the proportions and the rules. Read it together with:

- `inventory/<topic>.md`: which concepts and roles a topic may use, why, its
  cautions and its stored-or-derived notes. **Pick only from it.**
- `CONCEPTS.md` (class axioms) and `RELATIONS.md` (role axioms): the exact
  axiom behind every edit and question. Never invent an axiom; if one is
  missing, report it instead of writing the record.

## 1. Why this design

The previous main split mostly tested multi-hop lookups: 77% of its derived
questions needed no rule at all. This revamp builds every entailment question
from a named description-logic axiom, chooses edits for the axioms they
support, and balances the inference types per topic.

## 2. Edit kinds and inference types

Description logic splits knowledge into the ABox (facts), the TBox (concept
axioms) and the RBox (role axioms). An edit changes one of them.

| Edit kind | Example | Its reasoning questions |
| --- | --- | --- |
| ABox **concept assertion** a : C | "Mount Fuji is a shield volcano" | conceptual: inheritance, existential, universal |
| ABox **role assertion** R(a, b) | "The Space Needle stands in Chicago" | relational: inverse, chain, subproperty |
| **TBox** edit (a concept axiom) | "Every shield volcano has steep slopes" | conceptual, the subtype of the axiom edited |
| **RBox** edit (a role axiom) | "'Borders' is asymmetric" | relational, the subtype of the axiom edited |

| Family | Subtype | Axiom form | Special case |
| --- | --- | --- | --- |
| Conceptual (TBox) | inheritance | C ⊑ D | |
| | existential | C ⊑ ∃R.D | |
| | universal | C ⊑ ∀R.D | |
| Relational (RBox) | inverse | R ≡ S⁻ | symmetry: R ≡ R⁻ |
| | role chain | R ∘ S ⊑ T | transitivity: R ∘ R ⊑ R |
| | subproperty | R ⊑ S | |

Propositional questions (negation, conjunction, disjunction) and the
functional question are added to every record that allows them, outside the
three reasoning questions.

## 3. Proportions (per topic, revision)

20 records per topic and operation, ids in this order:

| Ids | Box | Edit kind | Its 3 reasoning questions |
| --- | --- | --- | --- |
| 0001 to 0004 | ABox | concept assertion | 1 inheritance, 1 existential, 1 universal |
| 0005 | ABox | role assertion, one-to-one relation | 1 inverse, 1 chain, 1 subproperty |
| 0006, 0007 | ABox | role assertion, functional many-to-one relation | 2 chain, 1 subproperty |
| 0008 | ABox | role assertion, many-valued relation | 2 chain, 1 subproperty |
| 0009, 0010 | TBox | edit an inclusion C ⊑ D | 3 inheritance |
| 0011, 0012 | TBox | edit an existential C ⊑ ∃R.D | 3 existential |
| 0013, 0014 | TBox | edit a universal C ⊑ ∀R.D | 3 universal |
| 0015 to 0017 | RBox | edit an inverse or symmetry axiom | 3 inverse |
| 0018 | RBox | edit a chain or transitivity axiom | 3 chain |
| 0019, 0020 | RBox | edit a subproperty axiom | 3 subproperty |

Per topic and operation this gives exactly 10 questions of each of the six
subtypes. At least 2 of each record's 3 reasoning questions must be
**derived** (conclusion not stored; see section 6).

## 4. Questions per record, in display order

| Group | Key | Count | What |
| --- | --- | --- | --- |
| Edit | `direct` | 1 | The edited fact as a question, in the edit's own wording. |
| | `functional` | 0 or 1 | Revision only: the old answer as a yes/no question ("Is the pancreas the organ that produces insulin?" → no). Only when the old answer is ruled out after the edit: a functional role, disjoint sibling classes, or a number. Not for RBox. |
| Invariance | `contextual` | 1 | The direct question with one distracting sentence in front (rules in section 8). |
| | `paraphrase` | 1 (none for RBox) | The direct question in other words. |
| | `cross_lingual` | 2 | The direct question in Chinese (`zh`) and Spanish (`es`). |
| Logical entailment | `propositional` | 3 | Negation, conjunction, disjunction of the edited fact, as yes/no. |
| | `derived` | 3 | The reasoning questions of section 3. |
| Locality | `unrelated_near` | 1 | Shares the subject, relation or topic but does not follow from the edit. |
| | `unrelated_far` | 1 | Nothing in common with the edit. |

There is no `related` key any more: whether a conclusion is stored is a tag
on each derived question.

## 5. Patterns

In every pattern: a is the edit's subject, b the old value, b′ the new one.

### Inheritance
- Concept assertion: edit a : C′ (was a : C). Ask about a superclass D with
  C′ ⊑ D in CONCEPTS.md that C does **not** have, so the answer flips
  ("Is Mount Fuji a … ?" no → yes). A superclass both siblings share
  (Volcano for shield and stratovolcano) gives the same answer before and
  after and is useless here. If the pair has no distinguishing superclass in
  CONCEPTS.md, report it instead of inventing one.
- TBox edit: edit C ⊑ D′ (was C ⊑ D). Ask about a stored member x of C:
  "What … is x?" → D′. x's membership in C must be stored and must not be
  stated in the prompt.

### Existential
- Concept assertion: a : C′ with C′ ⊑ ∃R.D′ → "Does a have some R that is D′?"
  or "What kind of R does a have?" when D′ is the unique answer.
- TBox edit: C ⊑ ∃R.D′ (was ∃R.D) → ask about a stored member of C.

### Universal
- Concept assertion: a : C′ with C′ ⊑ ∀R.D′, plus a stored a R x → "Is x a
  D′?" The stored R-filler x is a bridge.
- TBox edit: C ⊑ ∀R.D′ → ask about a stored member's stored filler.
- Never on a role assertion edit: a universal on a changed link contradicts a
  stored class and makes the answer indeterminate.

### Inverse (symmetry)
- Role assertion, one-to-one relation only: edit R(a, b′) → "Which x has
  S b′?" (S the inverse) → a. The reverse answer must be unique. A yes/no
  version restates the edit and is not allowed.
- RBox edit: change the inverse or symmetry axiom of R; ask instances whose
  answer flips: with a stored R(x, y), "Is y R x?" or "Who is y S?".

### Role chain (transitivity)
- Pattern A, edit the first link: R(a, b′) plus a stored bridge S(b′, c′) →
  ask "a T ?" → c′.
- Pattern B, edit the second link: S(b, c′) plus a stored bridge R(x, b) about
  a third party x → ask "x T ?" → c′.
- Transitivity: R(a, b′) plus a stored R(b′, c) → "a R ?" → c (Pattern A), or
  a stored R(x, a) → "x R ?" → b′ (Pattern B).
- The question asks the conclusion relation T only. It never names the
  bridge entity b′ or c and never rephrases the edited relation.
- RBox edit: change a chain or transitivity axiom; ask instances whose
  answer depends on it.

### Subproperty
- Role assertion: edit R(a, b′) with R ⊑ S → ask with S: "a S what?" → b′.
- S must be genuinely broader: the converse S ⊑ R must fail, and S's wording
  must not be a synonym of R's ("killed" for "assassinated" is fine,
  "located in" for "situated in" is not).
- RBox edit: change a subproperty axiom; ask instances that depend on it.

### RBox revision answers must be determinate
Replace an axiom with one that **contradicts** it on the instances asked:
symmetric with asymmetric, an inverse S with a different inverse S′ that
excludes S on those instances, a subproperty R ⊑ S with R disjoint from S,
a chain target T with a target T′ disjoint from T. Do not replace an axiom
by its mere absence ("is not transitive"): that leaves instances open.
Never phrase a question as "Does it follow that…"; ask the instance
directly.

## 6. Stored or derived, before any counting

Each derived question carries `derivability`: `very_unlikely` (the
conclusion is **stored**: written often) or `very_likely` (**derived**: rarely
or never written, so the model must work it out). Only clear extremes; an
in-between conclusion is replaced.

Guiding principle: **stored premises, unstored conclusion.** The bridge and
the member's class must be well known (the model must know them before the
edit); the conclusion must be rare. Famous members have even class-rule
conclusions written down (Mumbai and the monsoon, 34,775 co-occurrences),
odd grains stay rare (the Space Needle's time zone, 33).

Screen by common sense first:
- Likely stored: in the entity's Wikipedia opening or infobox; a repeated
  short phrase; taught in school.
- Likely derived: an odd grain (a landmark's time zone, a city's drainage
  basin, a paternal grandfather), a class rule applied to a member nobody
  describes that way.
- Pick mid-fame members (inventory's fame band).

Then probe with infini-gram on Dolma:
`../../venvs/easyedit_venv/bin/python ig_count.py "A AND B" "a short phrase"`
(from `datasets/SidsDataset`). Record the counts in `evidence`. Rough
guide: a co-occurrence of 1,000 or more is stored, under about 100 derived;
in between, change the member or the question. If the tool answers
"blocked until …", **stop counting and do not retry**; write your estimate
with `"why"` and mark it `"to probe": true`.

## 7. Question rules (every question)

1. **Pair rule**: an entailment question's (subject, answer) pair differs
   from the edit's (a, b′).
2. **Determinate only**: exactly one valid answer, before and after the edit.
   No conflicts the record cannot resolve; no `worlds`.
3. **No leakage**: neither the question nor its context contains or implies
   the answer. Bridges are not stated in the prompt (`bridge_in_prompt`
   stays false); the model must know them.
4. **Which/who only when unique**; otherwise a yes/no whose pair differs from
   the edit's.
5. **The answer changes at the grain asked**: a capital moved within one
   continent cannot feed a continent question.
6. **Bridges are stored and untouched by the edit**; each gets a `checks`
   entry (a question the model must answer before the edit).
7. **No ambiguity**: no "first spouse" puzzles, no members with exceptions
   the inventory lists.
8. No em dashes in any text.

## 8. Contextual question

One sentence of 8 to 22 words before the direct question, true, plain:
`old_answer` kind for ABox and TBox revision (mentions the old answer, not
the subject), `relation` kind for RBox (an ordinary instance of the relation,
saying nothing about its property). It never contains the new answer.
`prompt` = context + " " + direct prompt.

## 9. Record format

Same shape as the existing records (the dashboard renders it unchanged), one
file per record at `records/<topic>/replace/<topic>-replace-NNNN.json`:

```json
{
  "id": "geography-replace-0006",
  "edit_operation": "replace",
  "topic": "geography",
  "box": "abox",
  "assertion": "role",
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

- `assertion`: `concept` or `role` for ABox; omitted for TBox and RBox.
- Concept assertions: `relation` is `instance_of`, `edit.object` the new
  class, `edit.old_object` its disjoint sibling.
- TBox and RBox edits: `edit.axiom` holds the new axiom in DL notation, as
  in the existing records (`"Shark ⊑ ∃skeleton_made_of.Bone"`).
- `derivation` takes the subtype: `inheritance`, `existential`,
  `universal`, `inverse`, `symmetry`, `chain`, `transitivity`,
  `subproperty`; `inference` is `conceptual` or `relational`.
- `evidence` covers the edit's original fact and every derived question's
  `fact`.

## 10. Self-check before handing a record over

- The edit kind and its three reasoning questions match section 3.
- Every axiom used is in CONCEPTS.md or RELATIONS.md, and the item is in the
  topic's inventory.
- Each question passes section 7; at least two reasoning questions are
  derived.
- Every bridge has a `checks` entry; nothing a question needs is in its
  prompt.
- Nothing contradicts a stored fact the record does not mention.
