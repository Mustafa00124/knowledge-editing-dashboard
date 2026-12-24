# Sid's Dataset: criteria

What makes a good record, and what the dataset as a whole has to cover.
[`SPEC.md`](SPEC.md) defines the scheme (operations, knowledge form,
queries, tags, determinacy); this file is the quality bar on top of it.

The rules are numbered in one sequence. **Manual rules** come first: they
are judgements no script can make, so reviewers make them. Anything that can
be checked automatically is an **automated rule** instead: `criteria.py`
checks those (some with an LLM judge) and lists what breaks them. The delete
rules come last.

**Checking.** `python datasets/SidsDataset/criteria.py` (or `validate.py
--criteria`) prints the checklist; `--all` lists every offending item. The
dashboard shows the same checklist (Datasets, Sid's Dataset, **Criteria
checklist**), with a **Run checks** button that reruns the automated rules
after records change. A check becomes a hard error in `validate.py` once the
records pass it.

## Review colors

Claude, Codex and human reviewers use the same thresholds for both manual rules,
each question and each available format variant.

| Dot | Decision | Saved mark |
| --- | --- | --- |
| Green | Acceptable as written. Minor wording preferences and remote caveats stay green. | `state=green` |
| Orange | Worth discussing. The key is defensible, but an interpretation, shortcut or comparison risk could affect what we learn. Explain the specific risk. | `state=red, kind=angle` |
| Red | Needs correction. Examples include an incorrect key, unsupported conclusion, two valid choices, answer leakage or a variant with reversed polarity. | `state=red, kind=problem` |

For example, an implausible distractor that makes the right choice easy can
merit orange. A second correct choice in a single-answer question merits red.
Report general design concerns once in the overall review unless individual
items have a specific issue. Count orange and red separately in summaries.

A hollow gray dot means missing or incomplete review. A faded dot indicates
a stale review. Each reviewer’s record dot covers both rules and all questions
and variants. Red takes priority over orange. Green requires complete green
coverage. Each checklist rule uses its own mark plus all question and variant
marks. A question therefore contributes to both rules.

Click your own dot to cycle through green, orange, red and clear. The record
control edits the two rule marks only. Question marks stay independent.
The saved format in `reviews.json` stays compatible with earlier reviews.
For orange use `red --kind angle` on the CLI. For red use `red --kind problem`.
An older red mark without a kind displays as a problem.

**Agent reviewers.** Codex and Claude follow the same two rules, with a few
additions:
- Review the records as they are now: the main split (`records/`, 600) and
  the dev split (`dev/`, 180, ids `<topic>-<operation>-dNNN`). The scheme is
  SPEC.md (start with "Terminology (description logic)", "Queries per
  record type" and "Contraction": contraction and expansion are paired with a
  revision record through `paired_with`). Marks you made before a record
  changed are stale; mark the current version again.
- For each record, mark both rules (`clear-and-sensible`,
  `serves-the-purpose`) and every question. A record passes a rule only when
  the rule and all its questions are green, so mark every item.
- Mark only through `criteria.py`: one item with `criteria.py --mark RECORD
  ITEM codex|claude green|red`, or many at once with `criteria.py --mark-file
  FILE` (a JSON list of `{record, item, reviewer, state, comment, kind}`).
  Both lock `reviews.json`, so people can mark at the same time. Never write
  `reviews.json` directly, never mark as another reviewer, and never edit a
  record, this file or any code.
- Judge every item yourself; never mark items green in bulk.
- Give every orange or red mark an explicit kind and a short plain-language
  comment using `--comment` or the JSON `comment` field.
- Record both orange and red concerns in your own flags file,
  `reviews/CLAUDE_FLAGS.md` or `reviews/CODEX_FLAGS.md`: one `## <record
  id>` section per flagged record, with a bullet per flagged item:
  `- **<item>** (problem|angle): <details>`. That file is the only one you
  edit. Flags on the records before the revamp are in `reviews/archive/`
  and do not apply any more.
- Things already decided, not to flag: models may fail propositional,
  cross-lingual and derived questions as long as they hold the facts (Rule
  6); derivability is only stored (`very_unlikely`) or derived
  (`very_likely`); related questions exist only on ABox revision and
  contraction; a contraction's "I don't know" stands even when other
  knowledge could re-derive the removed fact (an ideal contraction gives up
  the supporting knowledge too), so re-derivability is not a flag.
- Do flag: a related question that restates the edited fact (the same pair
  read through inverse, symmetry or a super-role) instead of asking about
  different knowledge; an expansion that contradicts or overrides something
  the model holds.
- Don't re-flag what the automated rules (3 onward) already check, unless
  it also makes the item unclear or useless.
- Flag real issues, not style. Spend the most care on derived questions.
- `criteria.py --marks` shows what you have already marked, so a long
  review can resume where it stopped.

## Manual rules

**Rule 1. Clear and sensible** (`clear-and-sensible`). Read the edit, its
questions and its worlds. If something feels off (the edit is confusing or
absurd, a question has more than one fair answer, an expected answer isn't
the obvious one, a world makes no sense), flag it and say what. You don't
need to look hard: a problem here is usually clear at first read.

**Rule 2. Serves the purpose** (`serves-the-purpose`). Is the record useful
for what we want to study? Flag records that look valid but don't help
answer the dataset's question, measure something other than what they
claim, or that suggest a better angle to study.

<details>

**What we are studying.** The dataset asks: under what kinds of knowledge
and belief revision operations does an edit **succeed**, **propagate** to
what follows from it, and **stay contained**? Each part of a record exists
to measure one piece of that:

| Part | What it measures |
|---|---|
| Operation (insert / replace / delete), box (ABox fact, TBox class rule, RBox relation property) | which kind of knowledge and change the result is about |
| Direct, paraphrase, cross-lingual | whether the edit took, beyond its exact wording |
| Contextual (main split only) | whether the edit still holds after the model has just read a distracting sentence (context robustness, CHED) |
| Propositional (negation, conjunction, disjunction and two conditional questions on main revisions) | whether the edit survives simple logic around the fact |
| Related | whether the edit overturns answers the model has **stored** that depend on it |
| Derived (relation property, task, determinacy) | whether the edit propagates to answers the model **works out** from it |
| Worlds (main ABox revision only) | the valid outcomes when what should follow depends on how the model stored its knowledge (Hase et al. 2024) |
| Unrelated near / far | whether the edit stays contained |
| Derivability (stored vs derived), held-by-model tags | why a method succeeds or fails on this record |

A useful record is one where a model's answer can only be read one way: a
right answer means the edit worked in that respect, a wrong one means it
did not. For each part, ask: **if a model gets this right, what have we
learned, and is that the thing this part is meant to measure?**

**Is it the kind of knowledge it claims?**
- For RBox revision, identify a prior belief the new rule contradicts.
  The old positive rule can survive. Check all modalities and propositional
  keys for compatible claims, including alternatives that remain true.
  Omit a retraction probe when the old rule is retained or unresolved.
  See [RBox revision and compatible rules](SPEC.md#rbox-revision-and-compatible-rules).
- ABox is one fact about one named thing. TBox is a rule about a whole class
  ("every X is Y"), not a single fact in disguise. RBox changes how a
  relation behaves, and its two instances really depend on that property.
- Insert adds something new (made up), replace swaps a value, delete removes
  one; a delete's relation is functional or many-valued, and its derived
  queries follow from that (SPEC, Contraction).

**Does the edit take?** The direct question asks for exactly the edited
value; the paraphrase is a real rewording of the same question.

**Does it propagate?** (the most important part)
- Which step carries the edit to this related or derived question
  (transitivity, role chain, role subsumption, concept subsumption, inverse, symmetry,
  functional) and which task (composition, binding, application, or a plain
  answer)? Does answering really need it, and is it what the query names?
- A binding question: does it reach the subject by a different name the
  model holds separately, without restating the edit?
- Is a related question's answer really one the model has seen stated, and a
  derived question's answer really one it has to work out? Does a related
  question just restate the edit through a description?
- Could a model answer right *without* the edit propagating: the answer's
  words in the question, a yes/no default, an answer that is the same before
  and after, another fact that gives it away?
- Could it answer wrong even if the edit propagated perfectly: a bridge fact
  most models won't know, an outcome no world lists?
- Do determinate questions really have one answer whatever the model
  stored, and does the one indeterminate question (main ABox revision only)
  really turn on how it stored things?

**Is it contained?** The near question is close enough (same subject or
relation, a neighbouring fact) that an over-applied edit would get it wrong,
and its answer really is unaffected by the edit.

**Is it measuring something else?** A right or wrong answer might be
explained by how famous the fact is, language ability (names hard to
translate), answer format (numbers, dates, long answers the judge may score
loosely), or the model never knowing the fact. Flag it either way: sometimes
the fix is a rewrite, sometimes it is an angle worth tagging so results can
be sliced by it.

**New angles.** If a record makes you think of something the benchmark
should test and doesn't (a kind of edit, a relation property, a type of
question, a failure you would expect from an editor), or something it tests
that teaches us nothing, describe the idea in the overall review. Use orange for a specific item that illustrates a material design risk.

</details>

## Automated rules

**Rule 3. Stable subjects, self-contained statements.** Checked by script,
with an LLM judge for the parts patterns can't catch:
- no subject is a description of the value being edited (in "the volcano
  that destroyed Pompeii is Vesuvius", edited to Etna, the subject moves with
  the edit); a subject is a named thing or class, or a description of
  something the edit does not change;
- no prompt or translated name contains its own answer ("FDR's successor
  succeeded FDR", 土卫六 for Titan naming Saturn), and no prompt contains the
  edit's new answer unless the question is about it (yes/no checks);
- every statement and prompt stands on its own: no "under those
  conditions", "the specified", "as stated", or mention of the edit.

**Rule 4. No repeated edits, no shared facts between splits.** No two records
edit the same fact, in the same or different words, and no dev record (`dev/`)
edits a fact or uses a subject that a main record (`records/`) uses, so tuning
never sees the test set. The one intended overlap: a contraction record
removes the original fact of its paired revision record (Rule 14).

**Rule 5. Enough evidence for every fact.** Every edited fact and premise of
an ABox or TBox record, and the `fact` of every related and derived query, has
evidence (SPEC, Evidence), and it is enough: a
stored claim has a quoted sentence or an exact-phrase count of at least 100;
a related query's fact is held to more: a short phrase (at most 6 words)
counted at least 100 times, or an `A AND B` co-occurrence at least 1,000
times, in both Dolma and RedPajama (SPEC, Related queries: Stored by the
counts; checked by the validator); a derived claim has at least two corpus counts or searches showing the
direct form is rare, and a `why` making the common-sense case: its premises
are the kind of thing people say, while the direct fact is not the kind of
thing anyone says on its own (SPEC, Evidence: the Space Needle's time
zone); a definitional premise (the rule combining the others) needs a
reason only.

**Rule 6. The models know what the record relies on.** From the model audit,
for the four main instruct models (Qwen3-4B-Instruct-2507, Olmo-3-7B-Instruct,
Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.1; `AUDIT_MODELS` in
`criteria.py`), before editing:

- A **stored edit** (`very_unlikely`): at most one model may miss the
  original fact (a fact is held when the direct and paraphrase questions both
  get the original answer. Only older RBox records without a paraphrase use the direct and instance questions instead).
  Missed by two or more: replace the edit.
- A **derived edit** (`very_likely`, main ABox revision only): misses are
  fine; they show reasoning from known facts is hard before any edit. Its
  premises must be held (at most one model missing each).
- **Facts the record relies on**: the paraphrase, each related question's
  stored answer, and every premise, bridge and side fact (their checks): at
  most one model may miss each. If the models hold the fact but fail the
  question, the question is the problem (a fill-in-the-blank or an odd
  format): rephrase it as a plain question. If they don't hold it, replace
  the question or the fact.
- **Propositional and cross-lingual questions** measure logical consistency
  and cross-lingual transfer, so a model may fail them (decided 2026-11-12):
  what must hold is the fact underneath (the edited fact, and the side
  fact's check). A form that fails for wording rather than logic is still
  rephrased (negation: "Is it true that X is not Y?", not "Is it false
  that X?").
- **Derived questions**: any number of models may miss them; with their
  premises in context (the audit's in-context check) a pass shows a
  composition gap, a fail a reasoning gap.
- For **insert**, test only real background facts before editing. Invented
  bridges supplied by the edit are available for hints and require no
  prior knowledge.

Facts a model doesn't hold are still tagged per model, so the analysis can
ask whether knowing a fact before the edit changes what the edit does.

**Rule 7. Specificity can catch leaks.** A near unrelated query's answer
differs from the edit's new answer, or a model that leaks the edit still
passes. Delete is exempt: there a leak is an abstention, which any near query
catches.

**Rule 8. One name per relation, and the label fits.** Every relation is in
`RELATIONS.md` under one snake_case name, including relations that only
appear inside an RBox axiom. A record's relation describes its own statement.

**Rule 9. Yes/no answers balanced in RBox expansion,** for direct and derived
queries, overall and per topic (within 1). RBox revision is reported, not held
to it: its edits add facts, so most answers are yes (accepted 2026-12-06).
ABox and TBox are reported, not held to it.

**Rule 10. Far specificity prompts vary.** No far unrelated prompt is used more
than 10 times.

**Rule 11. Every record has its record type's queries, and the splits their
shape.** Per SPEC, Queries per record type and Shape per topic:
- Main split, per topic and operation: 8 ABox, 6 TBox and 6 RBox edits. ABox
  revision: 6 stored (`very_unlikely`) then 2 derived (`very_likely`) edits;
  ABox contraction: 4 on functional and 4 on many-valued relations;
  expansion: fictional only.
- Dev split, per topic: 4 ABox, 1 TBox and 1 RBox revision, and 1 per box
  of contraction and of expansion (12); stored edits only; no indeterminate
  queries.
- Derivability is only `very_unlikely` or `very_likely` (edits, related and
  derived queries); `very_likely` edits and indeterminate queries only on
  main-split ABox revision, one indeterminate query per record (mathematics
  and grammar: none; a fourth determinate query instead).
- Contextual: exactly one per main-split record, none on dev (SPEC, Contextual
  queries); `validate.py` checks its sentence and string rules.
- Propositional questions begin with negation, conjunction and disjunction.
  Main revisions then ask modus ponens and modus tollens, in that order.
  Each rule uses an independent fictional claim. Both start at Unknown.
  The first ends at True and the second at False. Verify that the original
  claim in the second rule is ruled out after revision. Main ABox and TBox
  contractions ask the same two forms on the removed statement (P → Q, and Q → not P):
  True and False before the edit, both Unknown after it.
- Related is one question, 1 or 2 hops from the edit, about a stored fact (its composed sentence stated often), determinate derived exactly 2
  (contraction's cardinality question: 1). Every record of a type has the same
  number of queries in every topic except where TEMPLATES.md §4 allows
  fewer. Main TBox and RBox expansion has four determinate questions
  across two distinct cases. Check q0/q2 and q1/q3 for the same reasoning
  type and the correct case in prompts, variants, answers and bridges.
  See BUILD_RULES.md §3h. Frozen dev expansion keeps one case.

**Rule 12. Relation properties and task types are balanced.** Within each
topic's ABox revision records (each split on its own), related and derived
queries together use transitivity, role chain, concept subsumption and role subsumption at
least once each; related queries use inverse, symmetry and functional at
least once each; and related and derived queries use the task types
composition, binding and application at least once each, all as evenly as
the topic allows. A topic that can't supply one says why in the records'
`notes`. The edits themselves cover the seven properties about equally: each
is carried by the edited relation of at least one of a topic's 8 main ABox
revision edits, and by 5 to 7 of the dev split's 40. RBox edits cover, per
topic and operation in the main split, transitivity, symmetry, inverse,
functional, role subsumption and role chain once each (an RBox symmetry edit may
make a role asymmetric, `Asym(R)`). Not used anywhere: `scope` and
reflexivity; asymmetry appears only as an RBox edit, never as a derivation. The lists are in `criteria.py` (`BALANCE`,
`NEAR_BALANCE`, `TASK_BALANCE`, `RBOX_PER_TOPIC`).

A property can only be tested on a relation that has it, so new edits are
chosen partly for their relation (SPEC, Shape per topic).

**Rule 13. Every method runs on every edit.** Every core editing method
(the ones marked core in `experiments/run_experiment/dashboard.json`) runs
on every replace and delete record, on each of the four main models, and
really edits. Two checks:
- *Data checks*, live, no GPU (`experiments/run_experiment/sids_requests.py`):
  each record becomes an edit request (prompt = the direct question, target =
  the new answer, or "I don't know" for delete), and every requirement a
  method relies on raises a named error instead of being worked around:
  the subject verbatim and exactly once in the prompt for methods that edit
  at the subject (ROME, AlphaEdit, FiDAL, FiNE, IFMET, LTI; for TBox and
  RBox records the `edit.prompt_subject` span, at the occurrence it names), a target, the
  derived answers or per-world answers, an hparams file for every method and
  model.
- *Smoke run*, on gaivi (**Method smoke run** on the dashboard, one launch
  per model; `run_experiment.py --smoke`): each method applied to each record
  one at a time, then checked: the subject maps onto whole tokens, the
  target tokenizes, edited weights really changed and are finite, the model
  still generates, and the original weights come back exactly. Each failure
  is recorded with the record and the exception; a run whose weights can't
  be restored stops. Results older than the records are reported as stale.

**Rule 14. Contraction and expansion are paired with revision, and
contraction follows the relation's cardinality.** Every contraction and
expansion record names its revision record in `paired_with` (same topic, box
and split; one contraction and one expansion per revision record). A
contraction removes the revision's original fact (ABox: same subject,
relation and old object; for a derived revision edit, its main stored
premise; TBox: the same rule; RBox: the same property except for main
slots 0016, 0018, 0019 and 0020, which contract the compatible catalogue
rule and match by relation only). An ABox or TBox
expansion keeps the revision's relation or rule pattern with a made-up
subject. Reuse the object only if both directions remain compatible with
prior knowledge. For a one-to-one role pick a real object with no well-known answer (a minor city, a lesser-known person, an obscure constellation) so the chains still run through stored facts; invent both ends only where every real value is taken, as with element symbols (2026-12-15). Check the
supporting facts and inherited classes for changes to closed groups as
well. An RBox expansion gives a made-up relation the property the
revision changes (SPEC, Contraction, "The three operations are paired").
Every ABox contraction edits a relation tagged `functional` or
`cardinality:many`; each topic has both, with a good share of functional. The
removed fact's own queries (direct, contextual, paraphrase, cross-lingual, propositional),
its related queries and its 2-hop derived query expect "does not know"
(`new_answer: null`). Its cardinality question expects "does not know" on a
functional relation (another candidate value, "no" before) and the unchanged
answer on a many-valued one (another value the model holds). Every query
routes through the removed fact.

**Rule 15. Related and derived answers change, and are what they claim.**
Every related and derived query's answer differs before and after the edit
(contraction: becomes "does not know"; the many-valued cardinality question is
the one exception), its `fact` is rated and backed by evidence (related:
stored; derived: worked out), and it does not restate the edit or contain its
own answer.

## Design note: derivation trees

Because the route a model uses varies, a derived query can have more than
one defensible answer. After "the capital of France is Rome", "where is the
Eiffel Tower?" gives Paris if the model stores "Eiffel Tower in Paris", and
Rome if it stores "Eiffel Tower in the capital of France". So a derived
query lists its plausible trees (premises and the answer each predicts), and
scoring records which tree the model's answer follows. An answer that
follows no tree is the failure. A tree only counts for a model whose audit
shows it holds that tree's premises. In the records, a tree is one branch
per world: each world's `assumes` and the query's `chain` for that world
(SPEC, Worlds and chains).

Which route a model actually uses can be measured per model: edit one form
and ask the other (after "Vesuvius is 2,000 ft", the descriptive answer
changes for composed and alias routes, not for a shortcut), or probe the
hidden state at the last token of a description with the causal tracing
tools.
