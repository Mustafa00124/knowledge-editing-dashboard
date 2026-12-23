# Main configuration review after Stages 7 and 8

This is an exploratory comparison of 53 alternatives with 15 current settings on the same 60 main ABox base revisions, seed 0. The baseline labelled `main` is the pre-review profile (Stage 6 mild with specific Qwen AlphaEdit). The four changes below were approved and applied to shared.json on December 22, 2026.

The approved changes are 7A-02, 7A-11, 7A-15 and 7C-29. They raise the equally weighted mean objective from 60.61 to 61.63 and change mean locality from 76.50 to 76.39. All 15 pairs then pass the gates. The last change trades 0.68 objective points for better direct rewrite and locality. Stage 8's 9–26 window for Qwen LoCo scores 0.37 points higher than 7A-02 but loses 3.3 points of locality and 3.2 points on propositions.

The objective averages non-target paraphrase, generalization, cross-lingual and propositional scores. Gate thresholds are 90% direct rewrite, 70% locality, 75% relative fluency and 90% relative well-formedness. Intervals show the 2.5th and 97.5th percentiles from 5,000 paired record bootstrap draws against the current setting. They exclude seed variability and have no adjustment for searching multiple candidates. Two SmolLM LoCo candidates had five different pre-edit question scores each. Neither is recommended.

Layers are inclusive. Stage 7 IDs refer to the [Stage 7 plan](../hparam_tuning_llama/step7/plan.json). Stage 8 labels give the final edited layer in the [Stage 8 plan](../hparam_tuning_llama/step8/plan.json).

## alphaedit/llama-3.1-8b-instruct

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|4–8|2.5|2|59.90|—|—|96.7|52.0|44.7|55.0|87.9|70.0|—|
|7B-22|4–8|3.5|2.5|61.10|+1.20|-3.40 to +5.97|98.3|47.7|48.7|55.0|93.0|71.7|—|
|7B-23|4–8|2.5|2.5|60.59|+0.69|-4.31 to +5.22|96.6|46.6|50.2|55.8|89.7|72.5|—|
|7D-37|4–8|1.5|2.5|60.98|+1.08|-3.56 to +5.86|95.0|52.8|46.6|60.0|84.5|70.8|—|

## alphaedit/qwen3-4b

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|7–11|5.0|3|54.91|—|—|98.3|54.4|21.0|55.8|88.3|78.3|—|
|7B-16|4–8|5.0|3|53.58|-1.33|-5.93 to +3.01|96.7|49.7|23.2|56.7|84.7|78.3|—|
|7B-17|7–11|3.5|3|54.18|-0.73|-3.85 to +2.12|98.3|58.6|22.3|49.2|86.7|79.2|—|
|7B-18|7–11|5.0|2|49.68|-5.23|-9.69 to -1.03|95.0|53.2|18.0|49.2|78.3|84.2|—|
|7B-19|7–11|3.5|2.5|51.66|-3.25|-6.75 to -0.29|95.0|50.3|19.7|51.7|85.0|81.7|—|
|7B-20|4–8|3.5|3|53.16|-1.75|-6.66 to +2.87|95.0|52.8|23.2|51.7|85.0|77.5|—|
|7B-21|4–8|5.0|2|49.65|-5.26|-10.38 to -0.46|96.7|53.5|18.4|45.0|81.7|82.5|—|
|7D-33|4–8|1.5|2.5|50.25|-4.66|-9.22 to -0.31|96.7|52.6|19.2|42.5|86.7|80.8|—|
|8L4|0–4|5.0|3|46.71|-8.20|-12.72 to -3.71|98.3|54.0|21.4|28.3|83.1|79.2|—|
|8L18|14–18|5.0|3|47.21|-7.70|-13.09 to -2.37|95.0|41.0|9.5|51.7|86.7|81.7|—|
|8L28|24–28|5.0|3|26.10|-28.81|-35.12 to -22.61|89.8|16.2|0.0|28.8|59.3|90.0|rw|

## alphaedit/smollm3-3b

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|4–8|3.5|2.5|50.60|—|—|91.5|47.9|20.4|53.3|80.7|71.7|—|
|7B-24|4–8|2.5|2.5|48.33|-2.26|-6.15 to +1.23|93.2|43.3|19.9|50.8|79.3|70.8|—|
|7B-25|4–8|2.5|2|44.05|-6.55|-11.85 to -1.59|94.9|41.4|14.9|47.5|72.4|79.2|—|
|7D-35|4–8|1.5|2.5|50.83|+0.23|-3.12 to +3.70|91.5|50.1|18.1|50.8|84.2|74.2|—|

## ft/llama-3.1-8b-instruct

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|8|0.0005|—|64.28|—|—|100.0|47.3|38.4|78.3|93.1|81.7|—|

## ft/qwen3-4b

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|10|0.0005|—|59.28|—|—|100.0|49.9|25.6|70.0|91.7|78.3|—|
|7E-39|8|0.0005|—|58.83|-0.46|-3.94 to +3.13|100.0|54.4|22.5|61.7|96.7|80.0|—|
|8L4|4|0.0005|—|50.55|-8.74|-14.17 to -3.66|100.0|44.9|20.9|48.3|88.1|80.8|—|
|8L18|18|0.0005|—|59.55|+0.26|-4.43 to +5.20|100.0|46.9|12.1|84.2|95.0|84.2|—|
|8L28|28|0.0005|—|48.52|-10.76|-16.21 to -5.08|100.0|33.3|1.6|60.8|98.3|89.2|—|

## ft/smollm3-3b

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|5|0.0005|—|66.24|—|—|100.0|56.5|32.8|79.2|96.6|77.5|—|
|7E-40|8|0.0005|—|65.41|-0.83|-4.29 to +2.69|100.0|53.2|31.1|82.5|94.8|68.3|spec|

## loco/llama-3.1-8b-instruct

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|2–17|0.0001|16/32|74.40|—|—|100.0|62.7|56.6|80.0|98.3|80.0|—|
|7A-06|0–11|0.0001|16/32|72.07|-2.33|-6.63 to +1.92|100.0|63.7|54.8|75.0|94.8|80.8|—|
|7A-07|0–13|0.0001|16/32|71.02|-3.38|-7.05 to +0.31|100.0|63.3|54.2|73.3|93.2|77.5|—|

## loco/qwen3-4b

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|0–17|0.0005|8/16|62.15|—|—|100.0|46.0|38.4|74.2|90.0|77.5|—|
|7A-01|3–20|0.0002|8/16|59.08|-3.06|-6.82 to +0.54|100.0|48.8|31.1|63.3|93.1|76.7|—|
|7A-02|3–20|0.0005|8/16|69.60|+7.46|+4.37 to +10.51|100.0|57.6|40.8|83.3|96.6|75.0|—|
|7A-03|3–20|0.0003|8/16|63.31|+1.16|-2.84 to +5.11|100.0|51.7|34.1|72.5|95.0|76.7|—|
|8L26|9–26|0.0005|8/16|69.98|+7.83|+4.69 to +11.00|100.0|59.9|37.6|85.8|96.7|71.7|—|
|8L35|18–35|0.0005|8/16|65.38|+3.24|-0.60 to +7.13|100.0|45.6|30.1|85.8|100.0|70.0|gram|

## loco/smollm3-3b

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|0–17|0.0002|32/64|69.46|—|—|100.0|57.5|44.7|80.8|94.8|80.0|—|
|7A-04|0–17|0.0002|16/32|64.65|-4.81|-8.34 to -1.22|100.0|56.8|28.7|80.0|93.1|82.5|—|
|7A-05|9–26|0.0002|32/64|64.07|-5.38|-8.98 to -1.91|100.0|50.1|21.3|90.0|94.8|87.5|—|

## lora/llama-3.1-8b-instruct

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|0–11|0.0001|16/32|66.09|—|—|100.0|52.8|45.2|76.7|89.7|76.7|—|
|7A-14|2–17|0.0001|16/32|70.52|+4.43|+0.61 to +8.51|100.0|58.5|39.6|87.5|96.5|65.8|spec|
|7A-15|0–13|0.0001|16/32|69.97|+3.88|+1.26 to +6.72|100.0|54.7|46.1|84.2|94.9|73.3|—|

## lora/qwen3-4b

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|3–20|0.0002|8/16|62.04|—|—|100.0|56.0|20.6|75.0|96.6|79.2|—|
|7A-08|0–17|0.0005|8/16|63.39|+1.35|-2.06 to +4.98|100.0|52.6|29.7|76.3|94.9|69.2|spec|
|7A-09|3–20|0.0005|8/16|67.44|+5.40|+2.23 to +8.72|100.0|58.8|28.5|85.8|96.7|67.5|spec|
|7A-10|3–20|0.0003|8/16|64.56|+2.51|+0.32 to +4.83|100.0|56.4|25.2|81.7|95.0|71.7|—|
|8L26|9–26|0.0002|8/16|63.61|+1.57|-0.97 to +4.29|100.0|56.0|18.5|81.7|98.3|75.8|—|
|8L35|18–35|0.0002|8/16|59.45|-2.59|-6.18 to +1.10|100.0|48.2|5.4|85.8|98.3|77.5|—|

## lora/smollm3-3b

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|9–26|0.0002|8/16|65.33|—|—|100.0|57.8|16.2|92.5|94.8|74.2|—|
|7A-11|0–17|0.0002|16/32|69.96|+4.63|+1.33 to +7.94|100.0|64.2|31.6|87.5|96.6|75.0|—|
|7A-12|0–17|0.0002|32/64|67.67|+2.33|-0.87 to +5.46|100.0|57.6|30.6|84.2|98.3|75.0|—|
|7A-13|9–26|0.0002|32/64|67.78|+2.45|-0.70 to +5.34|100.0|58.3|19.4|93.3|100.0|67.5|spec|

## rome/llama-3.1-8b-instruct

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|8|0.5|8|53.43|—|—|98.3|45.1|33.3|49.2|86.2|72.5|—|
|7C-26|8|0.5|7|53.59|+0.17|-3.88 to +4.16|96.7|46.8|37.4|49.2|81.0|74.2|—|
|7C-31|8|2.0|8|57.25|+3.82|-0.87 to +8.36|93.3|49.6|38.8|55.8|84.7|72.5|—|
|7D-38|8|1.5|7|55.15|+1.72|-2.94 to +6.26|98.3|47.7|33.9|54.2|84.7|77.5|—|

## rome/qwen3-4b

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|8|0.5|6|52.86|—|—|93.3|56.2|19.4|54.2|81.7|77.5|—|
|7C-27|8|0.5|7|51.74|-1.12|-3.33 to +0.83|93.3|55.0|18.6|55.0|78.3|76.7|—|
|7C-32|8|2.0|6|50.67|-2.19|-6.35 to +2.03|96.7|52.1|21.4|49.2|80.0|76.7|—|
|7D-34|8|1.5|7|51.86|-1.00|-5.39 to +3.10|88.3|51.7|20.8|55.0|80.0|75.0|rw|
|8L4|4|0.5|6|48.06|-4.80|-9.90 to +0.42|96.7|48.5|19.6|39.2|85.0|78.3|—|
|8L18|18|0.5|6|45.33|-7.53|-13.01 to -1.62|96.7|38.5|5.3|55.8|81.7|80.0|—|
|8L28|28|0.5|6|25.90|-26.96|-33.93 to -20.16|91.7|17.8|0.0|27.5|58.3|91.7|—|

## rome/smollm3-3b

|Run|Layers|LR|Rank/alpha or clamp|Objective|Change (pp)|95% interval|Direct|Gen.|Prop.|Cross-lingual|Paraphrase|Locality|Failed gates|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|main|7|0.5|8|48.23|—|—|89.8|42.9|15.7|48.3|86.0|72.5|rw|
|7C-28|8|0.5|7|44.82|-3.41|-7.91 to +0.91|89.8|47.8|15.8|45.0|70.7|75.8|rw|
|7C-29|8|0.5|8|47.55|-0.68|-5.65 to +4.16|94.9|45.4|17.1|48.3|79.3|75.8|—|
|7C-30|7|0.5|7|49.11|+0.89|-2.57 to +4.21|89.8|46.8|18.4|45.0|86.2|74.2|rw|
|7D-36|8|1.5|7|47.14|-1.09|-5.85 to +3.69|89.8|49.6|15.4|45.0|78.6|72.5|rw|
