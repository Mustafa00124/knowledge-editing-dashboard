# DL Edit Core

Open **Datasets** and choose **DL Edit Core 1** for immediate conclusions, **DL Edit Core 2** for extended conclusions, or **DL Edit General** for the original generalization benchmark. The two reasoning tabs link to the corresponding scenario. The earlier single reasoning export remains in `datasets/Sid2` as the source snapshot.

Core 1 is the first tab and opens by default. The dashboard remembers a subsequent choice. The dataset identifiers `SidReasoning1`, `SidReasoning2` and `SidsDataset` are stable for audited files and API calls. The two Core editions write to `results/main/dl_edit_core_1` and `results/main/dl_edit_core_2`. The [prerequisite table](../../results/main/dl_edit_paired/prerequisites.md) breaks down misses by model, modality, premise and rule.

Each edition has 100 paired scenarios, each with a revision and an expansion. Every topic contains five concept and five role scenarios for each operation. Every record has one reasoning question shared across its two or three independent interventions. The 500 interventions comprise 200 first-premise edits, 100 second-premise edits and 200 rule edits. Each intervention has a direct probe, a paraphrase, the reasoning question, and near and far locality controls. All probes support five-choice and open answers. The two editions use identical direct edits, support and controls. Reasoning options are balanced by answer position within family and intervention, with identical orders across each revision and expansion pair.

## Interpreting a record

The collapsed card shows one reasoning audit. For revisions it uses the shared pre-edit question. For expansions it uses the diagnostic with all links supplied. Expand the record for individual probes and edit results. Click the premise and rule counts to see the proof. Only the steps used in the selected proof count toward those totals.

For the snow leopard, the premise gives its classification as a mammal and the rule gives milk as the food produced for its young. Core 1 asks which food the cub receives. Core 2 asks about the characteristic sugar in that food. Its proof includes a second rule identifying milk sugar as lactose. Editing the premise to make the animal a sea turtle changes the relevant rule and removes the milk step.

- Core 1 uses the immediate result of a rule with one or two premises. Each Core 2 baseline adds at least one explicit link. There are 297 unique extension probes, with 133 facts and 164 rules. These are held fixed. The 133 alternate probes shared by both editions cover premises and rules needed only when a revision changes the proof path.
- The `applies_to` field identifies the paths on which each fixed question matters. Use `before` for a revision baseline. A fictional expansion is complete only after the selected link is supplied. The completed world is the same for each arm.
- Changing a classification or relation can switch the required premises or rule. Across each edition, 125 edited paths use alternate knowledge and seven use fewer core links than the original. Thirteen Core 2 edits end without an additional link, for instance when an edit blocks the inference. Consult the steps in each expanded card. No difficulty or reasoning depth is inferred from the number of displayed lines.
- The `stored-likely` and `derived-likely` labels are author assessments. Core 1 revisions split 55 and 45. Core 2 revisions are tagged derived-likely. Fictional expansions are identified as constructed. Neither search evidence nor an audit establishes what a model saw during training.
- Exact agreement between the target of an edit and the reasoning answer can reward copying. The expanded view flags this in 160 Core 1 arms and zero Core 2 arms. The [paired report](../../results/main/dl_edit_paired/README.md) includes a separate check for the baseline answer matching any original core answer.

## Verification and data lineage

`chains.py` renders each verified path in `groundings.json` as a sequence of statements in `chains.json` for the dashboard. Each block in `statements/` gives the scenario number, expansion sentence selections (one per edit, starting at 1, with 0 for the entire declaration), and short and extended outcome labels. Each following template describes one editable link. Use `@` for the answer verbatim, `~` to lowercase its first letter and `[original/edited]` for wording that changes with the edit. The last line lists supporting statements in sorted key order across the pair. This wording is for display only and never enters the model prompts or grading.

The `authored/` files define the paired stems, literal answer maps, and extra links. Codes in the order `b12re` or `b1re` identify the baseline, applicable premise edits, rule edit and completed expansion. A leading `<` places an extra question before the core. Ten scenario pairs use a changed extended question. The other 90 retain the earlier extended question and its evidence. The changed questions have new web search evidence. Eight also have new corpus counts. The corpus service rate limit left `mathematics-09` and `people-06` with unknown counts. Review any evidence refresh before issuing new dataset digests.

The evidence for the core comes from HermiT on the encoded axioms and their subsets. The 796 distinct graphs yield 3,257 entailment checks reused by both editions. The verifier checks the complete core shape, a unique minimal support set, absence of a conclusion before expansion, and necessity of the edited link. The groundings map endpoints to reviewed short meanings and required fixed questions. The verifier checks applicable facts and their values, removes each in turn, renders the answer, and compares it with the separate key. A pass concerns this encoding. Reading the natural language and checking whether the authors omitted a real-world link still require semantic review.

The data files, authored records, cached evidence and results stay on the project filesystem. Each local export has a `SOURCE.json` manifest listing its source hash and file digests. Run these checks from the project root in the model-audit Python environment with Java available. Recompute the OWL cache after schema changes.

```bash
python datasets/SidPaired/core.py
python datasets/SidPaired/generate.py --check
python datasets/SidPaired/test_paired.py
```

For a new export, run `generate.py` without `--check`. The `--publish` flag merges formal results into the edition-specific dashboard folders only if saved record fingerprints agree. Retain previous exports and their audit results before rebuilding with changed content. Dashboard model-audit launches pin both the records and grading files by SHA-256.

## Model audit

The first paired runs were launched through the dashboard as `20261228-013426-12f6` and `20261228-013427-3fce`. Preserve the run files for reproduction. To rebuild the derived tables from those responses and the two reviewed verdicts, run the following command.

```bash
python datasets/SidPaired/report.py 8f1d7a 6c7f81
```

The audit tests each distinct fixed question separately. The reasoning prompt never includes the answer to a fixed probe. Each revision premise or rule is known if either the direct or paraphrased probe is correct in that evaluation format. The normal expansion queries omit the link being introduced and have no pre-edit gold. A separate diagnostic supplies all fictional links, scores the shared conclusion once, and leaves the actual edit protocol unchanged. The [report](../../results/main/dl_edit_paired/README.md) counts paired model–question observations, stratifies by operation and modality, and links the item-level CSV files. All of these measurements precede editing.
