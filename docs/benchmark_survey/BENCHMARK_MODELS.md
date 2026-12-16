# Models used by each benchmark's paper

Which models each benchmark's introducing paper edits, and whether we have them. Extracted from each paper, with every model name checked against the paper text; `benchmark_models.json` keeps an evidence quote per model. Judges and data-generation models are left out. Rebuild: `python benchmark_models_src/build.py .` in this folder (HF gating and sizes in `benchmark_models_src/hf_meta.json`, checked 2026-12-16).

Status: **have** = in `models/`; open = free download from HF; gated = HF license our token has not been granted yet; API = closed model. [appx] = appendix only; (unclear) = paper does not say base or instruct.

## What each download adds

Benchmarks whose main-text open models would all be on disk, adding models cumulatively (closed API models ignored).

| Add | Benchmarks fully covered | New |
|---|---|---|
| (today) | 1 | MULFE |
| GPT-2 XL (open, 1.6B) | 4 | ConflictEdit, CounterFact, UniEdit |
| Llama-2-7B base + chat (gated) | 11 | CKEBench, FAME, KnowEdit, MzsRE, PEAK, S2RKE, TAXI |
| Llama-3-8B base + Instruct (gated) | 16 | AlphaSet, CounterFact-dagger, RippleBench, ScEdit, TimeConflict |
| Qwen2.5-7B/3B-Instruct + Mistral-7B-Instruct-v0.3 (open) | 21 | CHED, CRAFT, CompKE, DocMEdit, KnowGIC |

## All main-text models on disk (1)

| Benchmark | Setting | Edited models |
|---|---|---|
| MULFE | weight editing | gpt-j-6b: **have**; gpt2-xl [appx]: open; gpt-neo-2.7b [appx]: open; llama-2-7b [appx]: gated |

## Some main-text models on disk (22)

| Benchmark | Setting | Edited models |
|---|---|---|
| AlphaSet | weight editing | gpt2-xl: open; gpt-j-6b: **have**; llama-3-8b (unclear): gated; qwen3-8b (unclear) [appx]: open |
| BMIKE-53 | in-context editing (IKE) only | llama-3.2-3b: gated; llama-3.1-8b: **have**; bloomz-7b1 (instruct) [appx]: open; ministral-8b (instruct) [appx]: open; qwen2.5-7b (instruct) [appx]: open |
| BabelEdits | weight editing | llama-3.1-8b (instruct): **have**; gemma-2-9b (instruct): gated |
| CKEBench | weight editing | gpt-j-6b: **have**; llama-2-7b (unclear): gated |
| CRAFT | weight editing | llama-3.1-8b (instruct): **have**; qwen2.5-3b (instruct): open |
| CompKE | weight editing | llama-3.1-8b (instruct): **have**; qwen2.5-3b (instruct): open; qwen2.5-7b (instruct): open; API: API |
| ConflictEdit | weight editing | gpt2-xl: open; gpt-j-6b: **have** |
| Cortex | weight editing | qwen2.5-14b (instruct): open; qwen3-4b (instruct): **have**; qwen3-4b-thinking (reasoning): **have**; gemma-3-12b (instruct) [appx]: gated; gpt-oss-20b (reasoning): **have**; gpt-oss-120b (reasoning) [appx]: open |
| CounterFact | weight editing | gpt2-xl: open; gpt-j-6b: **have** |
| DocMEdit | weight editing | gpt2-xl: open; gpt-j-6b: **have**; llama-2-7b (unclear): gated; mistral-7b-v0.3 (instruct): open; API: API |
| EditAttack | weight editing | llama-3-8b (instruct): gated; mistral-7b-v0.1 (instruct): **have**; mistral-7b-v0.2 (instruct): open; alpaca-7b (instruct): open; vicuna-7b (instruct): open |
| FAME | weight editing | gpt2-xl (unclear): open; gpt-j-6b (unclear): **have**; llama-2-7b (unclear): gated |
| MQuAKE | GPT-3.5 used with MeLLo (retrieval), weights edited on GPT-J and Vicuna | gpt-j-6b: **have**; vicuna-7b (instruct): open; API: API |
| PEAK | weight editing | gpt2-xl (unclear): open; llama-2-7b (unclear): gated; llama-2-13b (unclear) [appx]: gated; gpt-j-6b (unclear): **have** |
| RippleEdits | weight editing | gpt2-xl: open; gpt-j-6b: **have**; llama-1-7b: open; gpt-neox-20b: **have** |
| RuleEdit-200 | weight editing | gpt-j-6b: **have**; qwen2-7b (unclear): open; qwen2.5-7b (unclear): open; llama-3-8b (unclear): gated |
| S2RKE | weight editing | gpt2-xl: open; gpt-j-6b: **have**; llama-2-7b (unclear): gated |
| ScEdit | weight editing | gpt2-xl (unclear): open; gpt-j-6b (unclear): **have**; llama-3-8b (unclear): gated; API [appx]: API |
| UltraEditBench | weight editing | gpt-j-6b: **have**; mistral-7b-v0.3: open; llama-3-8b (instruct): gated; qwen2.5-7b (instruct): open; phi-4-14b (unclear) [appx]: open; gemma-3-27b (instruct) [appx]: gated |
| UniEdit | weight editing | gpt2-xl: open; gpt-j-6b: **have**; llama-3.1-8b: **have** |
| WikiBigEdit | weight editing | llama-2-7b (unclear): gated; llama-3-8b (unclear): gated; mistral-7b (unclear): **have**; gemma-7b (unclear): gated; xgen-7b (unclear): open |
| WikiDYK | knowledge injection by continued training | llama-2-7b: gated; llama-3.1-8b: **have**; llama-3.2-1b: gated; qwen2.5-1.5b: open; qwen2.5-7b: open; gemma-3-1b: gated; flan-t5-small (instruct) [appx]: open |

## Only appendix models on disk (4)

| Benchmark | Setting | Edited models |
|---|---|---|
| CounterFact-dagger | weight editing | llama-3-8b (unclear): gated; gpt-j-6b [appx]: **have**; gpt2-xl [appx]: open; qwen3-4b (instruct) [appx]: **have** |
| CrossFormat | weight editing | llama-3.2-3b (instruct): gated; llama-3.2-1b (instruct) [appx]: gated; llama-3.1-8b (instruct) [appx]: **have**; olmo-2-1b (instruct) [appx]: open; olmo-2-7b (instruct) [appx]: open; olmo-2-13b (instruct) [appx]: open; qwen3-0.6b (unclear) [appx]: open; qwen3-1.7b (unclear) [appx]: open; qwen3-4b (unclear) [appx]: **have**; qwen3-8b (unclear) [appx]: open; qwen3-14b (unclear) [appx]: open |
| RippleBench | unlearning (ELM, RMU), not editing | llama-3-8b (instruct): gated; mistral-7b (unclear) [appx]: **have**; zephyr-7b (instruct) [appx]: open; yi-34b (unclear) [appx]: open |
| TimeConflict | weight editing | llama-3-8b (unclear): gated; gpt-j-6b [appx]: **have**; gpt2-xl [appx]: open; qwen3-4b (instruct) [appx]: **have** |

## No model on disk (17)

| Benchmark | Setting | Edited models |
|---|---|---|
| CHED | weight editing | llama-3-8b (instruct): gated; mistral-7b-v0.3 (instruct): open |
| CLARK | edits an external knowledge base, not weights | mixtral-8x7b (instruct): open; llama-3-8b (instruct): gated |
| EREN | weight editing | flan-t5-xl (instruct): open; gpt2-xl: open |
| FACTPROP | fine-tuning based knowledge updating | qwen3.5-2b (instruct): open; qwen3.5-9b (instruct): open; qwen3.6-27b (instruct): open; gemma-4-31b (instruct): open |
| FineTuneBench | fine-tuning through commercial APIs only | API: API |
| KnowEdit | weight editing | llama-2-7b (instruct): gated |
| KnowGIC | weight editing | qwen2.5-7b (instruct): open; llama-3-8b (instruct): gated; gpt2-xl (unclear): open |
| LeKUBE | Chinese legal models | baichuan2-13b (instruct): open; chatglm3-6b (instruct): open; chatlaw-13b (instruct): open; legalaid-7b (unclear): not on HF |
| MDM-KE | weight editing | llama-3-8b (instruct): gated; llada-8b (instruct): open; qwen2.5-7b (instruct): open; dream-7b (instruct): open; llada-1.5-8b (instruct) [appx]: open; llama-2-7b [appx]: gated; diffullama-7b [appx]: open; gpt2-medium [appx]: open; diffugpt-m [appx]: open |
| MEMIT-CSK | weight editing | gpt2-xl: open; gpt2-large: open |
| MLaKE | weight editing | vicuna-7b (instruct): open; qwen1.5-7b (instruct): open |
| MedVersa | weight editing | meditron-7b: gated; huatuogpt-o1-8b (reasoning) [appx]: open |
| MzsRE | weight editing | llama-2-7b: gated; bloomz-7b1 (instruct) [appx]: open; bloomz-series (instruct) [appx]: open |
| RippleEdits-Popular | weight editing | llama-3-8b (instruct): gated; qwen2.5-1.5b (instruct): open |
| TAXI | weight editing | llama-2-7b (unclear): gated |
| UnKEBench | weight editing | llama-2-7b (instruct): gated; qwen1.5-7b (instruct): open |
| ZsRE | MEND paper edits T5/BART; ROME later edits zsRE on GPT-2 XL | t5-xl (unclear): open; t5-xxl (unclear): open; bart-base [appx]: open; t5-small (unclear) [appx]: open |

## Models to fetch, by how many weight-editing benchmarks use them in the main text

| HF repo | Params | Access | Benchmarks |
|---|---|---|---|
| openai-community/gpt2-xl | 1.6B | download | 13: AlphaSet, ConflictEdit, CounterFact, DocMEdit, EREN, FAME, KnowGIC, MEMIT-CSK, PEAK, RippleEdits, S2RKE, ScEdit, UniEdit |
| meta-llama/Llama-2-7b-hf | 6.7B | gated | 8: CKEBench, DocMEdit, FAME, MzsRE, PEAK, S2RKE, TAXI, WikiBigEdit |
| meta-llama/Meta-Llama-3-8B | 8.0B | gated | 6: AlphaSet, CounterFact-dagger, RuleEdit-200, ScEdit, TimeConflict, WikiBigEdit |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.0B | gated | 6: CHED, EditAttack, KnowGIC, MDM-KE, RippleEdits-Popular, UltraEditBench |
| Qwen/Qwen2.5-7B-Instruct | 7.6B | download | 4: CompKE, KnowGIC, MDM-KE, UltraEditBench |
| Qwen/Qwen1.5-7B-Chat | 7.7B | download | 2: MLaKE, UnKEBench |
| Qwen/Qwen2.5-3B-Instruct | 3.1B | download | 2: CRAFT, CompKE |
| lmsys/vicuna-7b-v1.5 | 6.7B | download | 2: EditAttack, MLaKE |
| meta-llama/Llama-2-7b-chat-hf | 6.7B | gated | 2: KnowEdit, UnKEBench |
| mistralai/Mistral-7B-Instruct-v0.3 | 7.2B | download | 2: CHED, DocMEdit |
| Dream-org/Dream-v0-Instruct-7B | 7.6B | download | 1: MDM-KE |
| GSAI-ML/LLaDA-8B-Instruct | 8.0B | download | 1: MDM-KE |
| Qwen/Qwen2-7B | 7.6B | download | 1: RuleEdit-200 |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | download | 1: RippleEdits-Popular |
| Qwen/Qwen2.5-14B-Instruct | 14.8B | download | 1: Cortex |
| Qwen/Qwen2.5-7B | 7.6B | download | 1: RuleEdit-200 |
| Salesforce/xgen-7b-8k-base | 6.7B | download | 1: WikiBigEdit |
| chavinlo/alpaca-native | 6.7B | download | 1: EditAttack |
| epfl-llm/meditron-7b | 6.7B | gated | 1: MedVersa |
| google/flan-t5-xl | 2.8B | download | 1: EREN |
| google/gemma-2-9b-it | 9.2B | gated | 1: BabelEdits |
| google/gemma-7b | 8.5B | gated | 1: WikiBigEdit |
| huggyllama/llama-7b | 6.7B | download | 1: RippleEdits |
| meta-llama/Llama-3.2-3B-Instruct | 3.2B | gated | 1: CrossFormat |
| mistralai/Mistral-7B-Instruct-v0.2 | 7.2B | download | 1: EditAttack |
| mistralai/Mistral-7B-v0.3 | 7.2B | download | 1: UltraEditBench |
| openai-community/gpt2-large | 0.8B | download | 1: MEMIT-CSK |
