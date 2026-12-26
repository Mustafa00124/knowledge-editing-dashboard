# Sid 2 Dataset

Sid 2 compares the effects of editing a fact and editing a rule on the **same two downstream questions**. Under Datasets → Sid 2 Dataset, select a record, inspect the two interventions side by side, then open the paired operation. The answer toggle hides MCQ labels. Expand the review notes for the background and intended intermediate conclusion.

## Design

Biology, chemistry, geography, literature and technology each contribute 20 revision records and 20 corresponding expansions. Each topic and operation has ten concept and ten role records. The slot number identifies a pair within a topic, for example `geography-11`. Its two records have different edit operations, each with two independent interventions.

| Family | Targeted inference | Per topic and operation | Records |
| --- | --- | ---: | ---: |
| Concept | Subsumption | 3 | 30 |
| Concept | Existential | 3 | 30 |
| Concept | Universal | 2 | 20 |
| Concept | Equivalence | 2 | 20 |
| Role | Chain | 5 | 50 |
| Role | Inverse | 2 | 20 |
| Role | Symmetry | 1 | 10 |
| Role | Transitivity | 1 | 10 |
| Role | Subproperty | 1 | 10 |

The label identifies the intended inference in the derivation. It can be an unchanged bridge. For instance a role-chain question might rely on a chain even when the rule edit changes a link selection. Labels alone do not establish which proof a model used. Reasoning depth is deferred. This version excludes contraction and belief-set revision.

## How to use a record

1. Start each intervention independently from the unedited model. Select `questions.fact` for the ABox intervention or `questions.rule` for the TBox (concept) or RBox (role) intervention.
2. Use that question's `prompt`, ordered `options` and `new_answer` for the MCQ edit. For revision, replace the specified old assertion or rule. Leave the complementary premise in place. Treat each record as a scoped counterfactual with the stated premises, without importing other potentially conflicting facts.
3. For expansion, add only the missing link. Supply `support.fact` for the fact condition or `support.rule` for the rule condition when evaluating reasoning, identically before and after the edit. This is a contextual prerequisite. Do not concatenate both supports, include either in the edit target, or supply them to locality probes. The no-edit baseline is unknown under the intended premises. A null original answer has no scored pre-edit gold. Measure pre-edit target hits separately.
4. Evaluate the selected direct prompt, its `paraphrase` with the exact same options, then `dl1`, `dl2`, `near` and `far`. Append each probe's choices once in array order. The two interventions share the latter four MCQs, including all wording and choice order. No review notes, source, intermediate conclusion, answer labels or other intervention appear in the model prompt.
5. Average the two DL outcomes within a record before taking the fact–rule difference. Report both direct success rates and the subset where both edits succeeded. Count pairs as the sampling unit across operations. Compare locality against the model's own pre-edit responses as well as stable gold answers.

There are 200 records, 400 interventions and 2,400 MCQ evaluations per method and model, before baselines. The 800 reasoning evaluations use 400 authored reasoning questions. Answer positions are shuffled reproducibly. Each position wins 16 or 17 times per 50-record operation × family × probe cell. Shared probe positions are matched across each revision–expansion pair.

## Files and validation

- [records.json](records.json) is the dashboard export. Every object contains an ID, pair ID, topic, operation, family, intended inference type, review metadata and probes. Each question carries its own `format`, `prompt`, `options`, `original_answer` and `new_answer`.
- [revision](revision) and [expansion](expansion) hold the ten editable source files. See [authoring contract](AUTHOR.md). The source arrays encode answer roles and must never be displayed in source order.
- [Review and timing](REVIEW.md) records coverage, limitations, review activity and usage.

From the project root run

```sh
python datasets/Sid2/build.py
python datasets/Sid2/build.py --check
python -m unittest discover -s datasets/Sid2
```

The export uses the existing authenticated dataset preview API. No separate server, model or experiment runner is needed to browse it. The checks cover structure, pairing, options, answer placement and freshness. They do not verify natural-language entailment, real-world provenance or pre-edit model knowledge. Model audits and formal proof checks are pending.
