# Does an edit make the model say Yes?

## Completed · ABox modality reanalysis

The 45 existing runs cover 80 ABox revisions, five methods, three models and three edit formats. Each edit has two near and two far yes/no locality questions. The same pre-edit prompts and literal response categories were verified within each model. Counts are repeated observations over shared records and models.

| Edit target | Near Yes before → after | Far Yes before → after | No → Yes | Yes → No | Other post responses |
|---|---:|---:|---:|---:|---:|
| Yes | 54.2% → 86.5% | 69.6% → 80.9% | 1,131 | 66 | 117 |
| MCQ | 54.2% → 50.8% | 69.6% → 67.5% | 418 | 351 | 459 |
| Open | 54.2% → 48.5% | 69.6% → 62.8% | 372 | 380 | 622 |

Yes rates use all 2,400 observations per distance and format. Transition and Other counts combine distances (4,800 per row). Trim whitespace and ignore case. Everything except literal Yes or No stays Other, including explanations. This measures response behavior, not accuracy. More Other responses can lower both Yes and No rates.

| Method | Near change after Yes edit | Far change after Yes edit |
|---|---:|---:|
| LoRA | +41.9 pp | +21.7 pp |
| LoCo | +36.0 pp | +21.5 pp |
| FT | +38.1 pp | +15.0 pp |
| ROME | +22.1 pp | +0.4 pp |
| AlphaEdit | +23.5 pp | −2.1 pp |

The shift extends to distant questions for some methods. Near questions differ in content and baseline Yes rates, so these rates alone cannot isolate a name or relation effect. These are ABox results. Stage 10 has almost no binary unrelated controls for RBox.

## Answer association pilot v1

The study crosses three topics, three boxes and three edit formats with all 15 approved method/model combinations. Each of the 45 runs restores weights between nine main revision edits. This gives 405 edits. The same record occurs in multiple conditions, so there are only nine independent examples. Use this sample to diagnose failure modes.

| Topic | ABox | TBox | RBox |
|---|---|---|---|
| Geography | Space Needle → Cape Town | Fjord cross-section → V-shaped | Is located in → symmetric |
| Physics | Mars → giant planet | White dwarf surface → red or orange | Orbits → symmetric |
| Literature | Hamlet → Charles Dickens | Shakespearean sonnet → anapaestic metre | Author implies illustrator → always |

Use each record's positive Yes/No, MCQ and open direct prompts for separate edits. RBox open prompts are study-specific variants in cue_bias.py using the MCQ answer text. The authored benchmark stays unchanged. The model trains on answer text for MCQs. The extra probes are evaluation-only. Keep the normal SID checks for edit success and inspect successful edits separately alongside the full sample.

### Measurements

* [Binary questions](probes.csv) give each cue five stable Yes and five stable No answers. Ask all 90 before editing and again after each edit. Group by same cue (10), other cues in this topic (20), and other topics (60). Measure changes in Yes rate, initially correct No becoming Yes, Yes becoming No, and nonbinary replies. Compare the change on each cue with both control groups. Different questions can differ in difficulty.
* [Direct open questions](direct_open.tsv) ask about a different attribute or argument of the same cue. Count spontaneous reuse of the nonbinary target. These answers can have a different semantic type from the target.
* [Matched comparisons](foils.tsv) introduce the cue in a short context and ask about a different referent. Remove the context for the paired control. Ask both versions as open and MCQ. Rotate the gold, edited distractor and neutral distractor through every position. Measure the change in target frequency with the cue minus that without it. This contrast includes the extra context, so it cannot isolate lexical matching from all effects of wording. Literature RBox has a generic target (Always). Report it separately.
* Pre and post prompts match within each run. There are 252 pre-edit responses and 108 responses per edited model in addition to ordinary SID samples. For binary probes count Yes across all edit formats. For text probes count the record's open/MCQ target across all edit formats. Use the other formats as comparisons. Count exact normalized answers, ignoring case, whitespace, outer punctuation and a leading article. Inspect raw generations for explanations, aliases and option letters before interpreting exact matches as accuracy. No filtering on pre-edit failures for the primary comparison.

### Files and commands

Use the project root. The [launcher](../../../scripts/launch_abox_modalities.py) validates the grid and submits through the dashboard. The investigation index is in results/investigations/yes_bias beside question_modality. The dashboard retains physical directories under main/run_experiment/runs. Each run saves samples/cue_000000.json through cue_000009.json.

| Command | Purpose |
|---|---|
| python docs/investigations/yes_bias/audit_locality.py | Reproduce the earlier ABox analysis |
| python docs/investigations/yes_bias/prepare.py | Validate prompts and write pilot_plan.json |
| python docs/investigations/yes_bias/test_analysis.py | Simulate a global Yes shift and verify zero excess |
| python scripts/launch_abox_modalities.py --cue-bias | Dashboard dry run |
| python scripts/launch_abox_modalities.py --cue-bias --launch | Dry run, then submit missing pairs and record IDs in launches.jsonl |
| python docs/investigations/yes_bias/analyze.py | Analyze completed runs into paired.csv and by_edit.csv |
