# Comparing SID with RippleEdits and MQuAKE

Use these samples to check whether SID findings about successful edits, prior knowledge and downstream reasoning hold on other benchmarks. Each benchmark keeps its own prompts and metrics. Compare patterns and gaps within each benchmark. The raw percentages have different denominators and success criteria.

## Reproduce and plan

Run from the project root. The dashboard Downloads page or `scripts/setup.py` supplies the files pinned by each benchmark's `SOURCE.json`. The samples are generated locally and excluded from Git.

```sh
python scripts/benchmark_comparison.py build
python scripts/benchmark_comparison.py check
python scripts/benchmark_comparison.py plan
```

The builder draws 100 records uniformly without replacement from each eligible pool using an independent Python random generator seeded with 42 per benchmark. Each `datasets/<benchmark>/sid-comparison-100.json` contains source indices, IDs, full records and the exact rewrites. The check repeats the draw, verifies the pinned inputs and compares the sample byte for byte. The runner checks the sample hash again before loading a model.

The plan uses the dashboard's dry run and verifies each parameter editor against [the SID main configurations](main_configs/shared.json). The default panel uses FT-M, LoRA, ROME, AlphaEdit and LoCo on Qwen3-4B, SmolLM3-3B and Llama-3.1-8B-Instruct with editor seed 0. Each benchmark gets 15 parameter editing runs and 3 in-context controls. No tuning uses these cases.

The `--benchmark`, `--method` and `--model` filters are repeatable. A single dry run looks like this.

```sh
python scripts/benchmark_comparison.py plan --benchmark MQuAKE --method ft --model qwen3-4b
```

Only the `launch` action submits jobs. It repeats preflight for the selected panel and stops on blockers, warnings or existing output directories. It submits labeled runs through `scripts/dash.py`. The unfiltered command below requests **36 jobs**.

```sh
python scripts/benchmark_comparison.py launch
```

Each case starts with the original model. The editor receives the cloze prompt, subject and target, with the original answer when available. Test questions and reasoning paths stay with the evaluator. FT-M, LoRA, LoCo and AlphaEdit receive the case's edits together. ROME applies them sequentially to the same weights. The runner restores weights after the case and resets AlphaEdit's accumulation cache between cases.

The extra SID in-context control prepends one “Imagine that …” sentence per requested edit to each post-edit prompt. This gives the unedited model all facts for the current case. It is a project control separate from the published editing methods, including MeLLo. Both arms use the same benchmark evaluator and greedy decoding without SID chat formatting or an LLM judge.

## RippleEdits

We pool the Popular, Random and Recent files in that order. Of 4,755 records, 109 lack a usable subject or target in the edit sentence and 52 more have no tests. The draw from the remaining 4,594 contains 21 Popular, 45 Random and 34 Recent records. The builder uses the [released relation templates](https://github.com/edenbiran/RippleEdits/blob/54f3b88af4895a3aacb580ec63ce7ae857185040/src/relation.py) to split each full sentence into the original cloze prompt and its complete target.

Following [section 5 of the paper](https://arxiv.org/pdf/2307.12976), we check the original model's condition queries before editing. A test contributes when all conditions pass, the test has usable references and the direct edit succeeds. We combine its test queries using the supplied AND or OR rule. We average tests within a record, then average eligible records separately for each criterion. A record with many tests carries the same weight as one with a single eligible test.

| Criterion | Source tests | Tests with usable labels | Records with usable tests |
| --- | ---: | ---: | ---: |
| Relation specificity | 339 | 339 | 84 |
| Logical generalization | 114 | 71 | 32 |
| Compositionality I | 359 | 355 | 41 |
| Compositionality II | 28 | 28 | 6 |
| Subject aliasing | 145 | 145 | 76 |
| Forgetfulness | 48 | 48 | 48 |

These counts precede the knowledge and edit-success filters. All 100 records have a usable test. Missing labels remove 47 of 1,033 tests. **Compositionality II has at most six independent records** and should be treated as exploratory.

Scoring uses the paper's 20 generated tokens and accepts a matching answer or alias. This implementation checks word boundaries in the continuation, ignores empty labels and single nonnumeric characters, and uses case folding and Unicode normalization. The [upstream code](https://github.com/edenbiran/RippleEdits/tree/54f3b88af4895a3aacb580ec63ce7ae857185040/src) differs in its decoding and answer checks, so exact score reproduction is not assumed. We collect direct-answer aliases from matching IDs in the released queries. Five new targets have only their canonical label available. No live Wikidata lookup is needed.

The before scores for the six criteria use the same successful post-edit cases as the after scores. Direct `edit_success` before editing measures how often the model already generates the new target. `old_fact` checks for the original answer where available. Groups include each source split and cases where the old fact was known.

## MQuAKE

We use [MQuAKE-CF-3k-v2 and its released demonstrations](https://github.com/princeton-nlp/MQuAKE/tree/fb43dadc2d8cd19d08ce81c63d957b59deb3f3cd). The project's 2,798 test instances exclude 100 development cases, 100 demonstration cases and two excluded rows. The sample has 44 two-hop, 31 three-hop and 25 four-hop cases. There are 43 cases with one rewrite, 32 with two, 17 with three and eight with four. All **190 rewrites** remain grouped in their original 100 cases.

Following the [MQuAKE metrics](https://arxiv.org/pdf/2305.14795), the evaluator reports four scores.

| Score | Unit and success criterion |
| --- | --- |
| Edit-wise | Each requested cloze completion matches the new target or an alias. The denominator is 190. |
| Instance-wise | Every single hop in a case is correct. The denominator is 100. |
| Standard multi-hop | At least one of the three questions yields the correct final answer with standard demonstrations. |
| CoT multi-hop | At least one of the three questions yields the correct final answer with chain-of-thought demonstrations. |

Before editing, single hops and multi-hop answers use the original chain. The pre-edit edit-wise diagnostic still checks the proposed new target. After editing, edited hops use cloze queries and other hops use relation-specific eight-shot questions. Multi-hop evaluation uses the released standard and CoT examples and the updated answer.

We generate up to 32 tokens for cloze and QA and 128 for CoT. Scoring accepts a complete label at the start of a cloze completion, the first answer line for QA, and the final `Answer:` line for CoT, with aliases, Unicode normalization and case folding. QA permits trailing sentence punctuation. Intermediate reasoning alone cannot earn CoT credit. The report includes groups by hop count and edit count, chains known before editing and cases where all requested edits succeeded.

## Inspect completed runs

```sh
python scripts/benchmark_comparison.py report > native_scores.csv
python scripts/benchmark_comparison.py gaps > native_gaps.csv
```

Both commands select completed runs matching the current sample hashes. The first emits before and after percentages, denominators and RippleEdits test counts. The second pairs each parameter run with its in-context control by benchmark, sample, model, seed and case ID. A positive `context_minus_method_pp` means the control leads by that many percentage points. For RippleEdits reasoning criteria, both arms must have succeeded on the direct edit and the same test must be eligible in both. This can yield different percentages from the standalone scores. Empty values mean no eligible observations.

In `results/main/run_experiment/runs/<run>/`, the full `summary.json` contains `benchmark_scores` as fractions, with counts. The dashboard's headline fields use percentages. RippleEdits has no pooled portability score. `samples/benchmark_step_000000.json` contains pre-edit prompts and continuations. Later files hold one case per parameter editing step or all 100 cases together for the context control. Use the summary for paired before and after scores.

## Monitoring a submitted panel

For a panel with a `launches.jsonl` manifest, use `python scripts/benchmark_watch.py <panel-folder> --watch --retry` from the project root. Each manifest entry contains the dashboard `launch` and `job` IDs, `run`, `benchmark`, `model`, `method`, sample `digest` and ISO `submitted` timestamp. One check runs immediately, then every half hour until the panel reaches terminal states. With no flags it checks once and makes no launches.

The monitor verifies coverage against the frozen sample and recomputes summary metrics from case traces. Only verified completions enter `scores.csv` and `gaps.csv`. The per-job `timings.csv` separates startup and queue delay, wall time including model loading, and the measured editing and evaluation times. The final per-benchmark interval in `checks.jsonl` spans the first job start through the last finish. Concurrent job wall times overlap.

With `--retry`, a failed job without a summary gets one more dashboard dry run and a fresh launch if it passes. The attempt number only distinguishes output folders. A cancelled job stays cancelled. An incomplete or inconsistent result is marked for review. The monitor never deletes a result.

### Subject aliasing sensitivity check

For the pinned RippleEdits sample, all 145 alias tests repeat the same query and new answer in the condition and the actual test. This selects cases where the alias already elicits the edit target. Section 5.1 of [the paper](https://arxiv.org/pdf/2307.12976#page=8) describes requiring the original objects before editing. To distinguish those interpretations, the monitor keeps the supplied-condition scores and exports `alias_original.csv` separately.

The additional analysis reuses the same pre-edit alias continuations and checks for the old object or any of its recorded aliases. It excludes the 24 tests without an original reference. The direct edit still has to succeed and the post-edit alias still has to yield the new answer. Tests are averaged within a record. The paired columns include only alias tests that qualify for both the method and the matching control. Counts before the edit are available as soon as a baseline finishes. Post-edit rates require verified completed jobs.
