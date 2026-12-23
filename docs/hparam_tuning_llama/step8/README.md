# Stage 8 layer ablation on Qwen3-4B

All 13 [new runs](launches.jsonl) finished successfully on December 22, 2026 (Eastern time). The first job was submitted at 22:58:56 on December 21 and the last completed at 00:37:34. Each run edited the same 60 main ABox base revisions individually with seed 0. The [plan](plan.json) fixes the other settings at Stage 6 mild for LoCo, LoRA, FT-M and ROME and specific for AlphaEdit. We include earlier runs only when all overrides except layers match. Layer ranges are inclusive and zero-based.

## Findings

- LoCo gained 7.9 percentage points overall at layers 9–26 versus 0–17. The paired 95% interval was +4.7 to +11.0. Layers 3–20 retained more locality and performed better on propositional questions than 9–26. LoRA also peaked at 9–26, but its gain over 3–20 was uncertain.
- FT-M scored similarly overall at 8, 10 and 18. Moving from 10 to 18 gained 14.2 points cross-lingually and lost 13.5 on propositional reasoning.
- ROME and AlphaEdit retained more unrelated answers at the latest positions. Both repeated all 260 eligible pre-edit propositional answers verbatim after trimming whitespace. All 260 were scored. Neither converted any to the edited answer.
- These are exploratory comparisons on one model and seed. The same records informed earlier analyses. No settings were promoted.

## Scores

The objective averages paraphrase, generalization, cross-lingual and propositional scores. Targeted metrics exclude questions the model already answered with the edited target and any unclear pre/post scores. Scores are averaged within a record first. DL includes conceptual and relational derived questions. Locality measures agreement with responses before editing. All runs have identical question signatures and pre-edit target scores. The [comparison](comparison.json) includes denominators, quality gates, per-form response counts and 95% percentile intervals for changes in the objective versus the designated Stage 6 control, using 5,000 paired resamples of the 60 records. These intervals measure record variability only.

|Method|Layers|Stage|Overall|Direct|Paraphrase|DL|Prop.|Cross-lingual|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|
|AlphaEdit|0–4|8|46.7|98.3|83.1|54.0|21.4|28.3|79.2|—|
|AlphaEdit|4–8|7|53.6|96.7|84.7|49.7|23.2|56.7|78.3|—|
|AlphaEdit|7–11|6|54.9|98.3|88.3|54.4|21.0|55.8|78.3|—|
|AlphaEdit|14–18|8|47.2|95.0|86.7|41.0|9.5|51.7|81.7|—|
|AlphaEdit|24–28|8|26.1|89.8|59.3|16.2|0.0|28.8|90.0|rw|
|FT-M|4|8|50.5|100.0|88.1|44.9|20.9|48.3|80.8|—|
|FT-M|8|7|58.8|100.0|96.7|54.4|22.5|61.7|80.0|—|
|FT-M|10|6|59.3|100.0|91.7|49.9|25.6|70.0|78.3|—|
|FT-M|18|8|59.5|100.0|95.0|46.9|12.1|84.2|84.2|—|
|FT-M|28|8|48.5|100.0|98.3|33.3|1.6|60.8|89.2|—|
|LoCo|0–17|6|62.1|100.0|90.0|46.0|38.4|74.2|77.5|—|
|LoCo|3–20|7|69.6|100.0|96.6|57.6|40.8|83.3|75.0|—|
|LoCo|9–26|8|70.0|100.0|96.7|59.9|37.6|85.8|71.7|—|
|LoCo|18–35|8|65.4|100.0|100.0|45.6|30.1|85.8|70.0|gram|
|LoRA|0–17|6|57.2|100.0|90.0|49.4|21.8|67.5|78.3|—|
|LoRA|3–20|6|62.0|100.0|96.6|56.0|20.6|75.0|79.2|—|
|LoRA|9–26|8|63.6|100.0|98.3|56.0|18.5|81.7|75.8|—|
|LoRA|18–35|8|59.5|100.0|98.3|48.2|5.4|85.8|77.5|—|
|ROME|4|8|48.1|96.7|85.0|48.5|19.6|39.2|78.3|—|
|ROME|8|6|52.9|93.3|81.7|56.2|19.4|54.2|77.5|—|
|ROME|18|8|45.3|96.7|81.7|38.5|5.3|55.8|80.0|—|
|ROME|28|8|25.9|91.7|58.3|17.8|0.0|27.5|91.7|—|

Run `python scripts/report_abox_stage8.py` from the project root to regenerate the JSON scores from saved samples. The gate codes `rw` and `gram` indicate direct success below 90% and relative well-formedness below 90%, respectively.
