# Sid Reasoning Dataset

This folder preserves the earlier single-edition reasoning export. The current [paired datasets and audit guide](../SidPaired/README.md) cover DL Edit Core 1 and DL Edit Core 2.

The experiment asks how the consequences of an edit depend on which part of a derivation changes. Every record has a five-option MCQ and a short-answer version of each question. Run each intervention on a fresh copy of the model. Keep the reasoning question fixed within an evaluation format and read its answer from the intervention.

The current dashboard uses **Datasets → DL Edit Core 1** and **Datasets → DL Edit Core 2**. Pick a topic, revision or expansion, then Concept or Role. Set **Edit modality** and **Evaluation modality** independently. Select the question to open the card. The columns give the alternative edits, their direct and paraphrase probes, and the answer each predicts for the shared question. The paired link opens the corresponding scenario under the other operation. The filesystem and preview API keep the key `Sid2` for compatibility.

## Response dots and logic checks

The closed card shows the shared reasoning question with one row of dots for each independent edit. Opening it puts the same dots beside the reasoning answer in each column. Direct and paraphrase dots belong to that column. Near and far locality keep separate rows for every intervention.

**Original** shows the pre-edit audit for the selected evaluation format. For one model and one revision link, a correct direct answer **or** a correct paraphrase counts as known. Both must be incorrect to mark the link unknown. An incomplete pair without a pass remains unscored. A complete record needs every premise and the rule known by the same model in that format. Reasoning, locality and expansion responses are excluded from this criterion. The two question dots keep their individual scores.

The five MCQ positions are balanced across each family, operation and edit position. A uniform guess succeeds with probability 20% on one question. Two independent guesses give a 36% chance of at least one pass. The same options appear in the same order on both wordings, so actual errors can be correlated.

**Edit in context** and each editing method show the response after the edit. The model order matches SID 1. Select a populated dot to inspect responses. Empty circles have no score. A stored baseline with unknown gold is inspectable and unscored. Select the **logic** tag to see which edits have formal checks. A record passes only when every intervention passes. Export validation alone does not count as a formal check.

The dashboard reads optional per-record exports at `results/main/sid_reasoning/records/<id>.json` through [the status reader](../../dashboard/backend/sid_reasoning.py). The files are separate from the dataset and SID 1 results. No such reports are produced by the dataset builder.

- `record_sha256` comes from the reader’s `record_hash(record)`. A mismatch suppresses previous responses and marks the record stale.
- `interventions` is keyed by `p1`, optional `p2`, and `rule`. Each entry can have a SID 1 style `formal` result with `status`, `checker` and `lines`, plus `formats[choice|open].queries` keyed by `direct`, `paraphrase`, `reasoning`, `near` and `far`.
- Each query can hold `audit[model]` with the response, score, label and reason, and `methods_by_edit[edit_format][method][model]` with the run name, optional edit context, and SID answer objects for `before` and `after`. The [reader tests](../../dashboard/backend/test_sid_reasoning.py) show examples.

## Coverage

There are 100 scenario pairs across biology, chemistry, finance, geography, history, literature, mathematics, people, physics and technology. Each topic has five concept and five role questions **per operation**. Revision and expansion use the same answer options in the same order, with independent edits to earlier links. Select the premise and rule chip to see the three steps and the evidence behind each question.

| Family | Type | Pairs | Records | Premises per record | Edits |
|---|---|---:|---:|---:|---:|
| Concept | Subsumption | 9 | 18 | 1 | 36 |
| Concept | Existential restriction | 8 | 16 | 1 | 32 |
| Concept | Universal restriction | 25 | 50 | 2 | 150 |
| Concept | Equivalence | 8 | 16 | 1 | 32 |
| Role | Chain | 20 | 40 | 2 | 120 |
| Role | Inverse | 9 | 18 | 1 | 36 |
| Role | Symmetry | 8 | 16 | 1 | 32 |
| Role | Transitivity | 5 | 10 | 2 | 30 |
| Role | Subproperty | 8 | 16 | 1 | 32 |
| Total | | 100 | 200 | | 500 |

Each family has 25 one-premise and 25 two-premise records per operation. Each topic matches that mix across families. Two of the five role questions in every topic are role chains. The five topics with a third two-premise item replace a single-premise concept and a single-premise role with a universal restriction and transitivity respectively. The omitted types rotate. Subtype comparisons should control for topic.

There are 200 rule edits and 300 premise edits. Each format has 1,600 question slots before expanding the shared questions across interventions. The near and far controls repeat within the paired operations. The three displayed steps explain each answer and are not a depth label.

## Checking a conclusion

Select the premise and rule chip to see the three steps, then open **How likely is a memorized answer?** For a real revision you can inspect the claim, the reason for choosing it, Dolma and RedPajama counts, a Wikipedia check where available, and sampled web results. Fictional expansions have a web check for collisions with the completed question. Corpus counts refer to wording and co-occurrence. They do not establish whether the model has seen a conclusion. See [review and limitations](REVIEW.md).

## Evaluation design

1. Select an intervention from `interventions`. Use its direct question and answer in the selected edit format. Choose the evaluation format separately. Compare all four combinations of `choice` (MCQ) and `open`. The MCQ direct question and paraphrase have the same ordered choices.
2. For revision, the remaining knowledge is assumed to be available. For expansion, supply only the selected intervention’s `support` statements on the reasoning question, identically before and after the edit. These are the other parts of the derivation. Keep them out of the edit and the locality questions. A missing pre-edit gold answer is unscored.
3. Evaluate the direct, paraphrase, shared reasoning, near locality and far locality questions. Score MCQ reasoning against the intervention’s `reasoning_answer` and short answers against `open_reasoning_answer` with any `open_reasoning_accept` alternatives. The same MCQ can have different correct answers under different edits. Both locality answers remain fixed. Background and basis fields are reviewer notes.
4. Evaluate in-context gold using the corresponding edit and identical reasoning support. Record pre-edit correctness and acquisition separately. Reset before every intervention.
5. Compare premise and rule performance within each record. Report premise positions separately, or average the two premises within a record before comparison so two-premise scenarios receive equal record weight. Use pairs as the sampling unit when comparing operations.

## Rendering requests

[The protocol helper](../../experiments/run_experiment/sid_reasoning_protocol.py) builds the edit and the five evaluation queries. For a run from the project root with `experiments/run_experiment` on the Python path, use the following loop.

```python
from sid_reasoning_protocol import FORMATS, request

for edit_format in FORMATS:
    for eval_format in FORMATS:
        example = request(record, "p1", edit_format, eval_format)
        edit = example["edit"]  # prompt and target
        questions = example["queries"]  # direct, paraphrase, reasoning, near, far
```

Only send the query’s `prompt` during evaluation. References and acceptable alternatives belong to scoring. The renderer appends A–E for MCQs. Every question’s `open` object has its own prompt and reference without options. Open questions often use the same stem. When the options provide essential context the short-answer version supplies a standalone question. For example, the Space Needle broadcast asks for a clock time in open evaluation and a time interval in MCQ. The evidence panel covers the original shared conclusion and canonical query. It does not document a fresh search on each open phrasing.

## Files and checks

The twenty author files live under `revision/` and `expansion/`. Rebuild the dashboard export from the project root.

```sh
python datasets/Sid2/evidence.py
python datasets/Sid2/build.py
python datasets/Sid2/build.py --check
python -m unittest discover -s datasets/Sid2
python datasets/Sid2/review.py
```

See [authoring](AUTHOR.md) and [validation notes](REVIEW.md). Earlier exports may reuse the same local IDs. The earlier two-question export uses a different schema and must not be combined with these results by ID alone.

## Pre-edit model audit

The dashboard's `model_audit` runner accepts the exported `records.json` with `--sid_reasoning_sha256`. It verifies the dataset hash, asks each distinct rendered question once per model and format, and maps its answer back to every applicable intervention. Each format has 1,550 distinct prompts per model including 800 with an original answer. The other 750 are unscored expansion baselines. Each model receives 3,100 prompts overall. The reader shows them on the **Original** dots. Explicit option letters are resolved against each question's ordered options. Other answers use the SID audit judge.

The dashboard launch command below previews the three models. Remove `--dry-run` to submit after checking for existing output.

```sh
digest=$(sha256sum datasets/Sid2/records.json | cut -d ' ' -f 1)
python scripts/dash.py launch model_audit --dry-run --label "SID Reasoning pre-edit audit" \
  --extra="--sid_reasoning_sha256 $digest" -- --records "$PWD/datasets/Sid2/records.json" \
  --backend vllm --model qwen3-4b --model smollm3-3b --model llama-3.1-8b-instruct
```

Each job writes `summary.json` and `responses.jsonl` in `results/model_audit/runs/<run>/sid_reasoning/`. Keeping this subdirectory separate prevents changes to SID 1's latest audit. The summary counts distinct prompts. Use `formats[fmt].pre_edit_knowledge` for separate premise, rule and complete-record coverage. Join responses by `format` and each triple of record, intervention and probe in `uses`. Keep the dataset digest with the run. The previous three-choice responses are incompatible with this export.

## Formal checks and justifications

Run from the project root with Java and the SID 1 Owlready2 environment available. The first two commands validate the export and the semantic bindings. The last two publish and summarize the full verification.

```sh
python datasets/Sid2/build.py --check
python -m unittest discover -s datasets/Sid2
python datasets/Sid2/formal.py --publish
python datasets/Sid2/proof_coverage.py
```

[The adapter](formal.py) checks the exported records against the author files and local `groundings.json`. This separate review file binds each record to the wording, option order, support statements, direct answer pairs and interpretation of each possible intermediate result. A changed fingerprint requires a fresh review of those bindings. Preserve the bindings with the local dataset when moving it to another machine.

The adapter compiles the selected links to a small OWL graph per scenario. It calls SID 1's [HermiT runner](../SidsDataset/reason.py) for consistency and entailment and [justification code](../SidsDataset/justify.py) for minimal proofs and derivation types. Identical abstract graphs reuse the same solver result. Each record still has its own interpretation and answer comparison.

- The full chain is the original world for revision and the completed world for expansion. Its unique minimal proof must use all selected premises and the stated rule. The checker tests the declared reasoning type in this world.
- Each intervention starts from a fresh graph. The original answer must follow before revision. No encoded answer may follow from the remaining links alone before expansion. After editing, exactly one endpoint must follow, its interpretation must agree with the target, and the new proof must require the selected edit. Removing the edit must leave no encoded answer.
- Changing class or relation can change the applicable rule or the object being queried. The resulting proof may use different stored facts. Inspect `before` and `after` in `formal_report.json` to see those changes. The dashboard's justification panel shows the full chain and its phase.

**Scope.** This is a check of the annotated derivation. Human judgments supply the mapping of natural language to a local graph, the relevant fixed information, and the interpretation of an endpoint as a choice. For example, the ontology checks the link to a reptile or mammal class. The reviewer supplies the red-cell fact and the dye interpretation. The verifier does not establish the truth of every background fact or exclude shortcuts in the prose, distractors, or a model's memory. A blocked path means no conclusion via that route.

The outputs are in `results/main/sid_reasoning/`. The `--publish` flag merges logic checks into the per-record dashboard files under the same lock used by the audit. It preserves existing audit and method results. The coverage CSV contains all interventions. The separate `revision_bypasses.csv` lists cases where a new justification omits an original link. The presence of a replacement bridge can keep the proof just as long.

## Reviewing pre-edit grades

Keep `grading.json` beside `records.json`. The guide pins the export hash and each original answer. It adds acceptable open answers, examples that are insufficient on their own and guidance for the judge. Only the judge sees this information. Direct and paraphrase probes share the same criteria. The audit never scores an unknown pre-edit target. Exact option letters refer to the model’s displayed order. Where an explicit choice text conflicts with its letter, the text wins and the conflict is recorded.

Use the dashboard model audit with `--sid_reasoning_sha256` and `--sid_grading_sha256` set to the two file digests. To re-evaluate saved responses, add `--sid_reasoning_regrade` with the previous run suffix such as `x9be859`. The audit verifies the source model, dataset, instructions, examples, prompts, mappings, options and answers before submitting anything to the judge. It keeps the previous verdict alongside the new one. Save later reviewer overrides separately from the raw runs and preserve the judge verdict in `previous_judgment`.

## Open answers that fail in MCQ

[The paired audit history](../../results/main/sid_reasoning/MCQ_REGRESSIONS.md) lists the exact choices, answers and grading history, including retired probes. Run `python scripts/sid_reasoning_mcq_history.py` from the project root after a paired audit finishes. The report uses the archived five-choice dataset and the reviewed verdicts for the December 27 audit. Older three-choice questions have a separate cross-run comparison.
