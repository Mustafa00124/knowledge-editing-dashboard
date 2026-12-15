# Gap analysis: issues found

Issues in the gap analysis (`gap_analysis_source/gaps_v2.tex`, built into
`gap_analysis.pdf`) and in the survey files behind it, found while checking
its numbers against the committed data. The PDF is edited by hand; this file
only lists what to change. Line numbers are in `gaps_v2.tex` as of commit
066b1f4f.

Status: **open** until fixed in the tex/PDF; mark **fixed** or **won't fix**
with a note.

## What was checked and holds

- Record-level table (`tab:gaps-records`): all 43 rows match
  `record_audit/summary.csv` (rate, n, 95% Wilson interval).
- Benchmarks with each invalidating error type, counted from
  `record_audit/problems/*.json` with the README's counting rule: factual 24,
  reasoning 23, malformed 34, broken paraphrase 19, outdated 14, "several
  answers, one gold" 22. All as in the text (line 333, 336).
- Verification split (line 330): needs-lookup flags are 112 factual (65
  rejected) and 185 ambiguity (170 confirmed), 346 in all. As in the text.
- Year table (`tab:gaps-timeline`): every row sums to its "All" value and every
  share is right.
- Scope: 168 = 157 + 8 + 3 text; 42 = 29 + 7 + 3 + 2 + 1 other modalities.
- Question-type distribution (line 144): 15 + 30 + 59 + 41 + 17 + 5 + 1 = 168,
  median 2.
- Confound table (`tab:gaps-confounds`): each row's count matches the
  benchmarks listed in the comment under it.
- Percentages quoted in the methods and models paragraphs (62%, 61%, 82%, a
  third, 64%, 12%, 42%) match their counts over 163 or 161.

## Open issues

### 1. Most common models named wrongly (line 253)
"Llama-2, GPT-2 and GPT-J are the three most common, each used by about 30%
of benchmarks." Table `tab:gaps-top` (line 267) has **Llama-3 / 3.x first,
57 benchmarks (35%)**, then Llama-2 50, GPT-2 48, GPT-J 48. Llama-2, GPT-2 and
GPT-J are the 2nd to 4th.
Fix: e.g. "Llama-3 is the most common (35%), followed by Llama-2, GPT-2 and
GPT-J at about 30% each". Note this also softens the "lag behind the state of
the art" claim slightly, since the most used model is a 2024 one.
Status: open

### 2. Stale SID note in the model/method table (line 317)
The TODO says "SID keeps one fine-tuning variant, no LoRA or in-context
method". The main method set is FT-M, LoRA, ROME, AlphaEdit, FiDAL, FiNE,
IFMET, LTI, LoCo: SID does compare LoRA, and so full fine-tuning and LoRA
both. If an SID column is added, its "both full fine-tuning and LoRA" row is
yes, and the edited models are Qwen3-4B and SmolLM3-3B (both 2025).
Status: open

### 3. Repository counts do not add up (line 326)
"Of the 60 in-scope text benchmarks whose papers point to a code or data
repository, 17 release no data there, one releases only Git LFS pointers, and
six release only part ... We audited the remaining 43, together with the
copies of CounterFact and ZsRE." 60 - 17 - 1 = 42 (the six partial ones are
audited, as the table shows); minus FACTPROP, which was not opened (comment on
line 327), is 41; plus CounterFact and ZsRE is 43. As written it reads as
43 + 2 = 45. `dataset_inventory.json` agrees with 62 entries = 60 + the two
copies: 35 ok, 6 partial, 3 archive, 1 LFS, 17 no data.
Fix: "We audited the remaining 41 (all but FACTPROP, released only as
parquet tables), together with ... : 43 in all", or say FACTPROP in the text.
Status: open

### 4. Fine-tuning count differs between two tables
`tab:gaps-top` line 267: "Fine-tuning (any) 104". `tab:gaps-modelmethod`
line 295: "include fine-tuning 105". Text (line 256) says 64%, which fits
either. One of the two is wrong.
Status: open

### 5. "Only a third compare two or more fine-tuning variants" (line 256)
54 is a third of all 163 benchmarks that compare methods, but the sentence
is about benchmarks that use fine-tuning: 54 of 105 is about half. Read in
context it understates how often variants are compared.
Fix: "only 54 (a third of all benchmarks, half of those with fine-tuning)",
or drop "only".
Status: open

### 6. Coverage, method and format counts cannot be reproduced from the repo
The comments cite `ke_benchmark_survey/enriched.json`,
`protocol_final.json`, `recode_v2/final_codes.json`,
`recode_v2/methods_codes_final.json`, `recode_v2/formats_codes_final.json`,
`CODEBOOK.md`, `CODEBOOK_METHODS.md`, `CODEBOOK_FORMATS.md`,
`model_lookup.py`, `method_lookup.py` and `ke_benchmarks.csv`. None is
committed, and none is anywhere under `/AAIL/msiddiqui146`. `papers.csv`
holds only the first coding pass, so every number in the coverage and
methodological sections (Tables 1-7) can only be checked against files
that are not in the repository. Only the record-level section is
reproducible today.
Fix: commit the second-pass codes and codebooks under
`docs/benchmark_survey/` (or say in the README where they live), and point
the tex comments at them.
Status: open

### 7. One table row mixes the two coding passes (line 40 and comment line 50)
"Rewrite + locality + portability" combines rewrite and locality from the
second pass with portability from the first. The 72 benchmarks may not be
the same set a single pass would give; the second pass's portability is
already used for "logical consequences".
Fix: recompute from one pass, or footnote it.
Status: open

### 8. Wrong path in a comment (line 422)
"record_audit/final/confounds/*.json": the files are in
`record_audit/confounds/`.
Status: open

### 9. 214 vs 210 papers
`README.md` says `papers.csv` has 214 rows; the text says 210 benchmarks.
The 4 extra rows have `verified = False`. Say so in the README (or drop them),
so the two counts line up for a reader.
Status: open

### 10. Unverified TODOs still in the text (lines 11, 141, 429)
Three TODO(authors) notes remain before camera-ready: 12 entries coded from
abstracts only, the "Rules and logic" and "Complete consequences" counts from
the first pass only, and scorer claims other than RippleEdits not re-checked
by hand. Listed here so they are not lost.
Status: open

## Data release issues (found while downloading and browsing)

Found on 2026-12-15 while downloading all 73 sources with
`download_datasets.py` (all succeeded) and reading the first page of every
one of the 1,024 evaluation files the inventory lists through the dashboard.

### 11. RuleEdit-200 ships one malformed file
`RuleEdit-200/145/ins.json` (inside the release zip) is not valid JSON:
"Expecting ',' delimiter: line 59 column 1". Every other one of the 400 case
files parses. If the record audit sampled case 145, check how its auditor
read it; either way it is a release defect worth one line in the
record-level section (a broken item is invalidating under any scoring).
Status: open

### 12. RippleBench's .json files are JSON Lines
`dual_use_df_bio.json`, `dual_use_df_bio__question_only.json`,
`safe_fact_hop_dataset__basic.json` and `..._basic__1.json` hold one JSON
object per line under a .json name, so a standard JSON reader fails on them.
Minor, but it is a "released data differs from what it claims" item if the
confound table wants one more example.
Status: open

### 13. Record counts for LeKUBE count law articles, not items
`dataset_inventory.json` gives LawAdd 180, LawDiscri 180, LawDiscriNOT 60:
those are the number of law articles (top-level keys). The files hold
900, 642 and 164 question items. If the audit's 30 LeKUBE records were drawn
by article, say so in the problems header; if by item, the inventory count is
the wrong denominator.
Status: open

### 14. Download size in the README is overstated
`README.md` and `dataset_sources.csv` say about 9.4 GB in all (the csv's
`measured_size_gb` sums to 9.42). A full download is 4.0 GB: GitHub 2.4 GB,
Hugging Face 1.6 GB. The largest gaps are UniEdit (3.76 GB listed, 0.77 GB
fetched), BabelEdits on HF (1.19 vs 0.36) and UltraEditBench (0.80 vs 0.33).
Every file the inventory names is present, so the listed sizes probably
counted repository history or storage of old revisions. Not a paper number,
but the README is released with the paper.
Status: open

### 15. FACTPROP's evaluation data is parquet only
FACTPROP releases its graph as a pickle (`factprop_graph_v1.pkl`) and also
as parquet tables (knowledge_edges 357,205 rows, entities_curated 66,112)
plus `entities.jsonl` / `entities_curated.jsonl`, with no edit/question
files. The comment on line 327 says "FACTPROP (pickle only) was not opened",
but the same data is in parquet and JSONL, so it could be opened safely. Fix
the comment, or give the real reason it was left out (no edit or question
files to audit).
Status: open
