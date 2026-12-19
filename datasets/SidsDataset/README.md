# Sid's Dataset

*A structured benchmark for knowledge editing and belief revision*

Knowledge-editing research has increasingly recognized that successfully
rewriting an individual fact does not necessarily mean that the model's
knowledge has been updated. A successful edit must also propagate to other
knowledge that depends on it, a property commonly evaluated as
*portability*. However, portability is not a single phenomenon. Knowledge can
be connected through different types and degrees of relationships, each
requiring different forms of reasoning. Existing benchmarks investigate
aspects of this problem, but lack a unified framework for systematically
organizing these connections and evaluating their consequences.

Sid's Dataset addresses this gap by organizing knowledge and its
entailments through Description Logic. ABox, TBox, and RBox distinguish
facts about individuals, conceptual rules, and properties of relations,
respectively. These structures determine what kinds of consequences can
follow from an edit. The benchmark uses formally verified entailments to
construct questions that test whether an edit propagates across different
logical relationships and levels of reasoning.

The dataset further draws on belief revision to distinguish insertion,
replacement, and deletion, and to examine the inherent difficulties of
modifying a knowledge system. In particular, whether knowledge is explicitly
represented or only follows from other knowledge can fundamentally affect how
it can be revised. Some revisions admit multiple logically valid outcomes
rather than a unique ground truth. Sid's Dataset explicitly identifies these
cases, allowing failures arising from inherent ambiguity to be distinguished
from failures of the editing method itself.

Finally, the benchmark extends evaluation beyond commonly studied older
models and editing methods. It evaluates a broader range of methods,
including recent approaches designed to improve portability or dynamically
select editing locations, across four modern instruction-tuned language
models.

### Central research question

> **Under what knowledge structures, belief revision operations, and forms of
> logical dependence can parameter-based knowledge editing succeed, and to
> what extent can edits propagate correctly while preserving unrelated
> knowledge?**

The study has four parts. The tables below give each part, then the values
inside it. [`TEMPLATES.md`](TEMPLATES.md) says which edits get which reasoning questions, [`BUILD_RULES.md`](BUILD_RULES.md) how records are written, [`CONCEPTS.md`](CONCEPTS.md)
and [`RELATIONS.md`](RELATIONS.md) the concept and role catalogues, and
[`CRITERIA.md`](CRITERIA.md) the quality bar.

| Part | What it answers | Contains |
| --- | --- | --- |
| [1. Benchmark structure](#1-benchmark-structure) | What the dataset varies, in description-logic terms | Topic, Operation, Knowledge structure, Question types |
| [2. What we measure](#2-what-we-measure) | Which editors, on which models, judged how | Editing methods, Models, Metrics |
| [3. Hyperparameter tuning](#3-hyperparameter-tuning) | How each method is set up fairly before it is compared | Dev split, Search, Hyperparameters per method |
| [4. Validity checks](#4-validity-checks) | Why the records can be trusted | Logic verification, Model audit, Evidence check, Automated rules, Review |

## 1. Benchmark structure

What the dataset varies, in description-logic terms.

### Topic

Every topic has the same shape and the same count of each reasoning type, so a finding about reasoning is not a finding about one domain.

People, Geography, History, Literature and arts, Finance, Technology, Biology, Chemistry, Physics, Mathematics.

### Operation

Which kind of belief change an editor handles. Revision = contraction + expansion, so each contraction and expansion record is paired with a revision record.

| Operation | Does | Right answer after |
| --- | --- | --- |
| Revision, belief base | replaces a stored fact or rule | the new answer, never the old |
| Revision, belief set | replaces a derived fact, so a premise must give way | either premise may go, never both kept |
| Contraction | removes a stored fact or rule | “I don’t know”, never the old answer |
| Expansion | adds a fact about made-up things | the new answer |

### Knowledge structure

Description logic splits knowledge into facts (ABox), concept axioms (TBox) and role axioms (RBox). An edit changes one of them.

| Box | Kind | Form | Example |
| --- | --- | --- | --- |
| ABox | Concept assertion | a : C | Mount Shasta is a stratovolcano. |
| ABox | Role assertion | R(a, b) | The Space Needle stands in Seattle. |
| TBox | Concept equivalence | C ≡ D ⊓ ∃R.E | A person is a Jesuit if and only if they belong to the Society of Jesus. |
| TBox | Concept subsumption | C ⊑ D | Every shield volcano is an effusive volcano. |
| TBox | Existential restriction | C ⊑ ∃R.D | Every shield volcano has gentle slopes. |
| TBox | Universal restriction | C ⊑ ∀R.D | Shield volcanoes erupt only fluid lava. |
| RBox | Role equivalence (inverse or symmetry) | R ≡ S⁻ (R ≡ R⁻) | “Capital of” is the inverse of “has capital”. |
| RBox | Role chain (transitivity) | R ∘ S ⊑ T (R ∘ R ⊑ R) | Standing in a city that is in a time zone puts you in that time zone. |
| RBox | Role subsumption | R ⊑ S | A capital is located in its country. |
| RBox | Functional | at most one value per subject | A landmark stands in one city. |

**Stored or derived (a tag on the edited fact and on each reasoning question)**

| Value | Meaning |
| --- | --- |
| Stored (belief base revision; stored conclusion) | the fact or conclusion is written often (corpus counts, Wikipedia), so a model can hold it directly |
| Derived (belief set revision; derived conclusion) | the fact or conclusion is hardly ever written, so the model must work it out |

### Question types

Main records follow the layout below. Expansion omits the functional
question. Main TBox and RBox expansion uses two examples under one rule
and two reasoning questions per example (BUILD_RULES.md §3h). The frozen
dev split keeps the original single example.

| Group | Question type | Per record (ABox) | TBox, RBox |
| --- | --- | --- | --- |
| Edit | Direct; Functional (the old answer, now ruled out) | 1, 1 | 1, 1 |
| Invariance | Contextual (behind a distracting sentence); Paraphrase; Cross-lingual (zh, es) | 1, 1, 2 | 1, 1, 2 |
| Logical entailment | Propositional reasoning | 5 on revision, 3 otherwise | 5 on revision, 3 otherwise |
|  | Concept reasoning, relational reasoning or premise revision (by edit kind, below) | 4 | 4 on revision and expansion, 4 on contraction when both cases apply, otherwise 2 |
| Locality | Unrelated near; Unrelated far | 1, 1 | 1, 1 |

Main revisions add two conditional questions after negation, conjunction and disjunction.
Each asks about a different fictional beacon. The model chooses True, False or Unknown.
Before revision both answers are Unknown. After revision the incoming claim establishes
that one beacon is lit by modus ponens, and ruling out the original claim establishes
that the other beacon is unlit by modus tollens. See [the rules](SPEC.md#propositional-queries).

**Which reasoning goes with which edit**

| Edit | Reasoning questions |
| --- | --- |
| ABox concept assertion | Concept reasoning: inheritance, existential, universal |
| ABox role assertion | Relational reasoning: inverse, role chain, subproperty |
| TBox edit | Concept reasoning, with a relational follow-up where appropriate |
| RBox edit | Relational reasoning of the edited axiom’s kind |
| Belief set revision, or an edit with two ways out | Premise revision: joint, conditional, forward |

**Question modalities** (2026-12-12; called formats until 2026-12-13, and still `format` in the data and flags). Every question is tagged with its answer type, its modality, in `format`: `open` (a free answer), `choice` (options in the question), `yes_no` or `true_false` (the propositional questions). A question may also carry `variants`, the same question in other formats, each with its own prompt and answers (`options` for choice, `polarity` for yes/no: whether it asks about the new or the old value). A question with one right answer can have all three formats; one without (many valid answers, comparisons, absent facts) keeps choice and yes/no only. The functional question stays yes/no. Variant keys add `@<format>` to the question's key (`derived[2]@choice`, `direct@yes_no2` for a second yes/no). Runs edit and evaluate on the questions as written by default; `run_experiment.py --sids_edit_formats` builds the edit from the direct question's versions (one edit per chosen format) and `--sids_eval_formats` also asks variants, which are reported by format and never mixed into the headline scores. There are three modalities, open, choice and yes/no; true/false is the yes/no modality worded as a statement, used only by the propositional questions, and never a variant. Main reasoning questions carry variants where the other modalities are unambiguous (revision: ABox `staging/abox_variants.py`, TBox/RBox `staging/rule_reasoning.py`; contraction and expansion: `staging/align_contraction*.py`, `staging/align_expansion*.py`), and since 2026-12-13 so do the direct, contextual, paraphrase, cross-lingual and unrelated questions (`staging/modalities/`: `build_direct.py`, where a contextual question's variants are its direct question's behind the same sentence; `build_paraphrase.py`; `build_xl.py` and `build_xl_rbox.py`, written in Chinese and Spanish; `build_unrel.py`, whose yes/no versions carry `reference` and polarity `true` or `false`, since an unrelated question has no old or new value): an open question gets a choice version and yes/no in both polarities (the direct question only the new one where a functional question already asks the old value), a choice question yes/no in both, a yes/no question a choice version (and an open one where it reads naturally). The dashboard shows each question in its default modality; clicking its modality tag opens every modality it is written in. Tags: `question_formats.py --write` (main split; the frozen dev split is read from its wording). The shared rules live in `experiments/model_audit/audit_queries.py`.

## 2. What we measure

Which editors, on which models, judged how.

### Editing methods

Which approach to editing propagates and stays contained.

| Family | Methods |
| --- | --- |
| Fine-tuning | FT-M, LoRA |
| Locate then edit | ROME, AlphaEdit, FiDAL |
| Neuron editing | FiNE |
| Portability editors | IFMET, LTI, LoCo |

### Models

Four modern instruction-tuned models across families and sizes.

Qwen3-4B-Instruct, Olmo-3-7B-Instruct, Llama-3.1-8B-Instruct, Mistral-7B-Instruct.

### Metrics

Our names say what is measured; the usual name is beside each. Everything from cross-lingual to premise revision is usually reported as one number, portability: we break it down.

| Group | Metric | Usual name | Over |
| --- | --- | --- | --- |
| Invariance | Rewrite | reliability | direct |
|  | Paraphrase | paraphrase | paraphrase |
|  | Context robustness | context robustness (CHED) | contextual |
| Invariance and portability | Cross-lingual | cross-lingual portability | cross-lingual |
| Portability | Answer retraction | portability | functional |
|  | Propositional reasoning | portability | propositional |
|  | Concept reasoning | portability | inheritance, existential, universal |
|  | Relational reasoning | portability | inverse, role chain, subproperty |
|  | Premise revision | portability (largely new) | joint, conditional, forward |
| Locality | Locality | locality | unrelated near, far |
| Fluency | Answer diversity | fluency | English answers |
|  | Grammar | not usually measured | English answers |

## 3. Hyperparameter tuning

How each method is set up fairly before it is compared.

### Dev split

Tuning never sees the test set: the splits share no fact or subject.

| Split | Records | Used for |
| --- | --- | --- |
| Dev | 120 | hyperparameter tuning |
| Main | 600 (10 topics, 3 operations, 20 records) | the results we report |

### Search

Tuned per model on the dev records. One rule for every method: the best mean of paraphrase, portability (the reasoning questions), cross-lingual and propositional reasoning, among settings that pass the rewrite, fluency and locality gates.

| Stage | Design | Finds |
| --- | --- | --- |
| 1. Screen | two-level factorial: every setting at a low and a high value, all crossed, plus centre runs | which settings matter, and in which direction |
| 2. Sweep | one at a time: 8 to 10 values of each setting that matters, the others held | the exact value of each setting |

### Hyperparameters per method

Which matter is preliminary, from the first search.

| Method | Matter | Matter little |
| --- | --- | --- |
| FT-M | layer, norm constraint | learning rate, steps, weight decay |
| LoRA | learning rate, alpha, target matrices, layer window | rank, steps, weight decay |
| LoCo | learning rate, steps, alpha, constraint | rank, implication count and length, completion weight |
| FiNE | learning rate, neuron count | alpha, beta, gamma, last layer |
| ROME | clamp, layer, v_lr, gradient steps | KL weight, weight decay |
| AlphaEdit | clamp, v_lr, layer window | mom2 weight, KL weight, weight decay |
| FiDAL | candidate layers, clamp, v_lr | gradient steps, mom2 weight, KL weight |
| IFMET | NLL weight, v_lr | support count, deep layers, mom2 weight, KL weight |
| LTI | clamp, layer window | v_lr, NLL weight, mid layers, mid and last KL, mom2 weight |

## 4. Validity checks

Why the records can be trusted.

### Logic verification

Guards against wrong logic or an unsound translation from English to logic. Every record is encoded and checked with the HermiT reasoner (Z3 for arithmetic).

| Check | Passes when |
| --- | --- |
| Before the edit | every original answer follows |
| After the edit | every new answer follows, from the axiom the question names |
| Functional | the old answer is ruled out after the edit |
| Premise revision | the joint question fails in every repair, each conditional holds in its own |
| Consistency | one way out is a normal record; two or more make it premise revision |

### Model audit

Guards against testing knowledge the models never had. Each model answers before any edit.

| Check | Passes when |
| --- | --- |
| Original fact held | direct and paraphrase get the original (tagged per model) |
| Premises and bridges held | the model knows what a question relies on |
| Expansion is new | no model already holds an expanded fact |

### Evidence check

Guards against mislabelling stored and derived knowledge. Pretraining-corpus counts (infini-gram, over Dolma and RedPajama) and Wikipedia stand in for what a model has stored. Only clear extremes are used; anything in between is replaced, not labelled.

| Label | Passes when |
| --- | --- |
| Stored | counted often in both corpora (a phrase 100 times, a co-occurrence 1,000 times), and stated in the subject’s Wikipedia article |
| Derived | rare in both corpora (under about 100), and not stated in the subject’s Wikipedia article |

### Automated rules

Guards against leaks, duplicates, missing evidence and gaps in coverage, some with an LLM judge.

| Group | Checks |
| --- | --- |
| Wording | stable subjects, no answer in the prompt |
| Uniqueness | no repeated edits, no shared facts between splits |
| Evidence | every fact backed, every reasoning answer changes |
| Measurement | locality catches leaks, yes/no balanced |
| Coverage | every record has its questions, reasoning types balanced per topic |
| Runs | every method runs on every edit, operations paired |

### Review

Humans and agents (Codex and Claude) mark every record and question green or red under two rules.

| Rule | Asks |
| --- | --- |
| Clear and sensible | is the edit and each question unambiguous? |
| Serves the purpose | does the record help answer the question we study? |

**What review caught in the previous version (share of flags)**

| Problem | Share | Looks like |
| --- | --- | --- |
| Answerable without the knowledge | 73% | a yes/no default passes, the prompt gives it away, the property is part of the word’s meaning |
| Logic and link errors | 10% | does not follow from the edit, answer does not move, wrong gold |
| Ambiguous framing | 8% | more than one fair answer, unclear negation or scope |
| Record hygiene | 5% | out-of-date notes, wrong labels, evidence problems |
| Edit design | 4% | clashes with firmly held knowledge, contested facts |
