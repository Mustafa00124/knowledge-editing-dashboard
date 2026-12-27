# Reviewed main experiment headlines

The default Headlines page at /results/main reads a small, dated snapshot from
GET /api/results/main/reviewed. The earlier headlines, audit, tuning, Table and
Graph remain available with their existing run selection. This report follows the
[main experiment analysis plan](../../docs/main_experiment_analysis_plan.md).

## View a shared snapshot

A clone includes the dashboard and analysis code. The reviewed snapshot is
distributed separately. From the repository root, extract the supplied Sid 1
archive into a fresh directory. Run the following with NumPy and pandas installed,
replacing the path with the extracted directory.

    bundle=/path/to/sid1-analysis
    HEADLINES_REPORT="$bundle/reviewed_headlines.json" python scripts/main_headlines/test_headlines.py
    mkdir -p results/main/run_experiment
    cp -n "$bundle/reviewed_headlines.json" results/main/run_experiment/

Open **Results → Main → Headlines** in the dashboard. The copy preserves an
existing local report. Check the snapshot date if you already have one.
The report is self-contained for Headlines. Rebuilding it and inspecting
individual generations require the original runs.

## Rebuild the December 25 snapshot

Run from the project root. The extraction and matching stages use Python 3.12
and the local evaluation and dataset code. The aggregation and tests use a
Python environment with NumPy and pandas. These commands read existing
judgments. They do not run models or submit jobs.

    scratch=$(mktemp -d)
    python3.12 scripts/main_headlines/extract.py "$scratch"
    python3.12 scripts/main_headlines/pairs.py "$scratch"
    python3.12 scripts/main_headlines/hint_flags.py
    python scripts/main_headlines/build.py "$scratch" --output "$scratch/report.json"
    HEADLINES_REPORT="$scratch/report.json" python scripts/main_headlines/test_headlines.py
    destination=results/main/run_experiment/reviewed_headlines.json
    cp "$scratch/report.json" "$destination.tmp" && mv "$destination.tmp" "$destination"

Use a new private scratch directory each time. It contains response text and
intermediate files. Delete it after checking the output. The aggregate JSON and hint_flags.csv belong in the results directory.
Do not commit the data. A browser reload reads the new report.

The snapshot is fixed to the run names in the two review manifests under
results/main/run_experiment/overrides, 20261225-main and 20261225-edit-context.
Rerun all three stages if judgments change. For a new cohort, recheck the
settings, example and comparative statements in build.py and update the
regression counts in test_headlines.py before publishing. The page does not
automatically add later runs.

## Counting

- Match each saved model, question key, variant, language, prompt signature
  and expected answer to the dataset. Use the reviewed scores in the run
  files. One intervention is one record, model, method and edit format.
- Each default observation is a question under an intervention. Context
  generations are reused across paired observations. The uncertainty interval
  resamples whole records with all their interventions and responses.
- The primary set needs three scored answers and a pre-edit miss against the
  new target. The original-answer check uses the ORIGINAL verdict. Revision
  has a scored original target. Expansion uses four post-edit outcomes.
  Competing-world questions and locality are separate from target accuracy.
- The exact training prompt identifies direct recall. An unscored direct
  probe or an existing target cannot establish acquisition. Preserve this
  third category in the breakdown of S2 failures.
- Open edits cover 311 records. MCQ and yes/no cover 400 each. Edit-format
  charts keep complete triples. The cross-format matrix requires all nine
  cells and uses the positive yes/no evaluation. Reverse prompts are only
  evaluated. The bias comparison retains explicit yes/no responses before
  and after in all three formats and includes prior target matches.
- A question's default format is used unless a view asks about other formats.
  A supplied edit can remove duplicated hint text. The context hint view
  requires aligned prompts and all three scored hint levels on both sides.
  The explanation prompt is a separate evaluation with native thinking off.
- Audit checks use the linked audit run for each model. Missing facts or
  relation scores stay incomplete unless another required check failed.
  No linked checks is distinct from passing all checks.

Join hint_flags.csv to parameter-run probes by record_id and probe_key.
The supplies_edit flag applies to the hint itself. The separate in-context
gold edit condition supplies the statement regardless of any extra hints.
For a matched comparison of plain, premise, rule and combined prompts,
group by the combined hint's flag. Keep the four prompts paired. In the
current dataset only the rule component repeats the edit. The flag does
not try to detect every inference shortcut or indirect clue.

## Peak performance

The first tab compares unhinted parameter edits to the original model with
the gold edit supplied. The source is the reviewed December 25 cohort of
single-format runs. Combined-modality runs are outside this snapshot.

A model, record and edit format enter the comparison only if the model did
not already give the new target on the exact direct training prompt. Apply
the same filter to each scored question. Both unedited runs must miss the
new target, and all five editors need valid scores on the same observation.
Unrelated questions measure agreement with the respective prior response.
Keep them for eligible records regardless of their factual accuracy.

The 20 ABox belief-set records have the only 80 premise-revision questions.
Hold those records aside for their own comparison. Select the highest overall
score on the remaining matched set to fix the edit and evaluation formats.
Selection on the test set describes an observed peak. It does not estimate
performance on unseen records. Recheck the editorial text in peak.py
when changing inputs or scoring.

For each leaf, average eligible observations within a record and weight
records equally. Hierarchical means give equal weight to the listed children.

- Overall averages direct recall in the selected evaluation format, generalization and locality.
- Generalization averages invariance and reasoning.
- Invariance includes paraphrase, contextual, cross-lingual and retraction.
  Only revision has retraction, so comparisons by operation omit it for both.
- Reasoning averages propositional and DL scores. Conceptual and relational
  rows describe subsets of the DL questions.
- Locality averages preservation of near and far answers.

Rank 45 combinations of editor, edit format and evaluation format on
the same model, record and base question across all three edits and all
three evaluations. Average eligible yes/no directions per base question.
Propositional and old-claim questions retain their only format. No reverse
yes/no question was used for training.

The format comparisons use this common sample. Each changes one format
and holds the other fixed. The other cards use every eligible case for the
winning formats, including records without other formats. Never
substitute a default format or choose a winner within a record.

For each displayed group, score all five editors independently and report
the winner of every metric, including ties at full precision. Compute each
composite within each editor before ranking it. The Methods tab shows the
same main cohort for each editor and ranks models by overall score.

Rebuilding from intermediate files predating Peak performance requires
running pairs.py again to include the inference field.

### Concept vs role assertions

The dashboard shows Peak performance, Method rankings and Concept vs role
assertions. Older sections stay in the reviewed report for reproducibility.
The assertion section compares unhinted MCQ DL questions on ABox concept
and role assertions. Full pre-edit accuracy uses every graded revision case
once per model and question. Matched accuracy uses the exact revision cases
eligible for the post-edit comparisons. Score original answers before editing
and new targets afterwards. Expansion has no original answer key.

Variation annotations use population standard deviation in percentage points,
with equal weight per model, topic or operation. Gap SD describes the signed
parameter-minus-context difference. Model rankings use score SD. Format
cards use the MCQ minus open score difference. Knowledge type and level
cards use differences between gaps. Assertions report the spread of peak
gaps separately for concepts and roles. The pre-edit baseline uses original
accuracy. Omit the SD when only one operation applies.

Direction compares each group with the pooled result, using signed gaps.
An exact zero has no direction. Near-ties (absolute gap ≤2 pp) overlap both
signs. Reversal magnitude uses the mean and maximum absolute opposite gap.
Pre-edit direction uses role minus concept accuracy. Model rankings use
score SD and direction relative to the in-context comparison.

### Assertions vs axioms

The fourth tab uses non-target MCQ DL comparisons across ABox, TBox and
RBox, with the same filters and record weights as Peak performance. Each
comparison reports the first group minus the second separately for peak and
in-context editing. Revision-only baselines use the same eligible responses.
The pooled axiom score weights individual records equally. Restricting
inference type can change eligible records as well as question composition.

The question type comparison ranks the maximum minus minimum box score.
The directional comparison subtracts the DL range from the paraphrase
range. The matched check requires each model and record to have both
eligible question types. Target wording counts use exact MCQ new-answer
strings on distinct eligible revision records. Recheck the editorial
wording example and counts if changing the snapshot.

### Role subtypes

Group relational ABox and RBox MCQ questions by derivation, then regroup
RBox by the edited axiom. The same record may supply more than one derivation.
Show missing ABox categories as unavailable. Its directional comparison is
the role chain gap against in-context editing. RBox compares inverse,
subproperty and symmetry to role chains separately for each approach.

The role assertion versus role axiom card restricts both boxes to relational
questions with a chain derivation. A second check also requires the RBox
edit itself to be a chain. The full ABox versus RBox card remains unadjusted.

The Role subtypes tab also reports direct MCQ accuracy by RBox axiom and reasoning conditional
on every editor and the in-context control answering the same direct MCQ
correctly. The stricter subset requires a nonempty, fully passed prerequisite
audit. The cross-box link uses only role chain derivations.

The Concept subtypes tab compares the question mix in all conceptual MCQs with the
eligible subset. It equalizes subsumption, existential and universal weights
within each method before picking the peak. This leaves depth and inference
direction uncontrolled. The last card groups all TBox DL questions by edit.

### Propositional reasoning

Use MCQ edits and the native truth-value prompts on eligible non-target questions.
The difficulty comparison subtracts MT from the lowest other score within each
group. The matched comparison retains a model and record only when both MP
and MT qualify. Both use the same record weighting as the DL comparison.
All 380 source records target True for MP and False for MT, so matching
does not separate inference direction from answer polarity.

### Invariance

Use the three MCQ probes shared by both operations, weighted equally within
each method. Exclude revision-only retraction here. Compare contextual probes
with direct recall on the same eligible model and record. The paraphrase
sensitivity check excludes RBox. Language scores use their own eligible prompts.
For individual probes SD describes peak accuracy, while direction compares
peak with in-context gold. For the overview both describe invariance minus DL.

### DL hint comparisons

Rebuild pairs.csv before aggregating. The six hp_ columns retain the reviewed
MCQ post-edit hint probes, including alternate MCQ variants. Align context
probes only when removing the gold edit prefix gives the identical question,
expected answer, level and key. A missing control is never scored as wrong.

Choose the unhinted winner on the entire eligible group and hold it fixed.
For each hint, require a scored probe from all five editors and compare it
with the plain answer on the same model and question. Weight records equally.
Rescue is the fraction of individual plain misses corrected. Compare hint
types head to head only on the intersection with three background hints.
Keep rule and combined prompts that supply the edit separate. For acquisition,
require direct success for the same model and record across all five editors
and the in-context control. Check the text in dl_hints.py when inputs change.

### Method families

The first Method rankings question averages scores within each family.
FT, LoRA and LoCo each contribute a third of the fine-tuning mean.
AlphaEdit and ROME each contribute half of the locate-and-edit mean.
Positive gaps favor fine-tuning. Use the standard method score definitions
except when comparing operations, where both exclude old answer retraction.

### Edit and evaluation selectors

Re-run pairs.py to include post-edit hint variants for all formats. During
report generation, modalities.py computes nine independent combinations
of Open, MCQ and Yes/no for the same reviewed runs. Eligibility is determined
by the actual training prompt in the selected edit format and the scored
question in the selected evaluation format. Acquisition checks always use
the original training prompt. The format comparison questions in Peak use
the smaller matched grid so the other axis can be compared on common cases.

Compute scores within each combination before averaging. An average along
one axis gives each available format equal weight. Averaging both axes gives
each available combination equal weight. Peak picks its best method inside
each combination, and each family uses its own method mean. Count ranges
describe the contributing combinations. They are never summed. Fixed-format
truth-value and retraction probes stay in their native format. Eligible
yes/no directions share the weight of their underlying question. The
additional hint analyses pair each scored hint with its exact plain prompt.

The report carries these aggregates in a gzip-compressed base64 field.
The order of each score vector is FT, LoRA, LoCo, AlphaEdit, ROME,
in-context gold, pre-edit accuracy when applicable, records, questions
and model–question pairs. Hint vectors hold plain and hinted scores, sample
size, rescued misses and total misses, then the same fields for aligned
gold controls and the unhinted gold score. No raw model answers are included.
The MCQ × MCQ selection retains the original reviewed commentary. Other
selections compute summaries from the current scores. Combined editing
has no selector until a reviewed cohort is available.

### Belief set revision

Rebuild pairs.csv to include the gold control verdict. The 20 ABox set
revisions use the same record and question eligibility and scoring as Peak.
In the four derived questions, index 0 tests the joint claim, index 1 fixes
the first premise and revises the second, index 2 does the reverse, and
index 3 tests a forward consequence. Open evaluation has indices 1 and 3.
The paired-direction check uses complete model–record pairs for indices
1 and 2. The complete-set check requires correct answers on every eligible
direction of every question in the relevant set, within a single editor.

The Yes/no diagnostic retains all matched positive and negative probes on
non-target edits, including prior evaluation-target matches. It excludes
joint questions, which only target No. Compare the same two directions
before and after editing against the revised target. A false Yes requires
an ORIGINAL verdict on the No-target probe. Neither unclear nor other
answers count as Yes or No. These are descriptive error rates, which
also reflect preservation of the original belief.

### Paper ratings

The frontend evaluates named contrasts in paperRatings.js from the current
format selection. The modality comparison always uses the matched grid.
The badge rates the first contrast. Additional comparisons in the dialog
are supplemental. Gold, green, purple and gray reflect descriptive strength.
Blue identifies a specified interpretation concern and preserves the
numerical evidence rating in the dialog. These are editorial heuristics.

Group variation is population variance of signed percentage-point gaps.
Group counts exclude missing scores. Clear agreement excludes ties within
two points. Each factor must pass its own thresholds, so ten topics cannot
outvote a reversal between two operations. Missing operations for revision-only
questions are not treated as evidence of consistency. Tests run with
`node --test tests/paperRatings.test.js` from dashboard/frontend.

### Extra

The dataset stores Caveat labels as `contentious`. Compare whole records within
revision only and weight ABox and TBox equally. Compare DL question labels
separately within each eligible model and record, averaging matched models
within records. Exclude belief-set revision from both. Each method contributes
equally to the parameter score. Gaps are descriptive and may reflect differences
in subject matter or question type.

### Expansion vs revision

Compare expansion minus revision on shared metrics, excluding old-answer
retraction and belief-set revision. Average five editors equally. Resample
whole records independently within operation for 4,000 percentile bootstrap
replicates. Reuse the same draws for every metric and modality before averaging.
Intervals are pointwise and exploratory. Consistency averages within-factor
population SDs over eight question types and four factors with equal weights.

## Combined edit comparison

Use a new private scratch path and the existing reviewed snapshot. Run from the project root. The following reads saved judgments only.

    parent=$(mktemp -d)
    work="$parent/combined"
    python3.12 scripts/main_headlines/combined.py extract "$work"
    python3.12 scripts/main_headlines/combined.py pair "$work"
    python scripts/main_headlines/combined.py report "$work"
    HEADLINES_REPORT="$work/report.json" python scripts/main_headlines/test_headlines.py

Publish the checked report atomically as above, then delete the private intermediates. Repeat this addition after rebuilding the base snapshot. The original report remains available from Question modality. The supplemental grid uses combined-20261226-015809/launches.csv and the corresponding 36 individual runs and three context controls. The joint runs have saved judgments but lack the December 25 review pass. ROME lacks a joint run and is excluded on both sides. Its packed score stays null.

The 12 cells share the same non-target cases, including all three trained direct keys for the same record and model. Records missing Open cannot enter. Reverse yes/no prompts share the weight of the same underlying question. Fixed-format retraction and propositional questions stay fixed. The transfer table uses individual edits only. Joint training has no unseen format here. Generalization is the mean of invariance and reasoning, computed before selecting a peak editor. The editor mean and model-by-editor table give fixed-editor comparisons.
