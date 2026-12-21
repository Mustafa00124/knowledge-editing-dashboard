# Stage 6 · ABox revision

Compare two fixed strategies on the same 80 held-out revisions, single edits, seed 0, default formats, 50 optimization steps. The specific arm uses the Step 5 winners under the existing replacement threshold. The shared arm reuses that run unless plan.json lists a second entry. Each change is an entire tested configuration with passing dev gates and a mean dev objective within 3 percentage points of the specific configuration. This is a manually selected comparison, with no search on held-out results.

| Method | Sharing across Qwen, SmolLM and Llama |
|---|---|
| LoCo | First half of layers on each model. Keep individual learning rates. |
| LoRA | Qwen and SmolLM share 0.0002, Llama uses 0.0001. Keep each layer band. Both arms coincide. |
| FT | Learning rate 0.0005 throughout. Qwen and SmolLM share norm constraint 0.005, Llama keeps 0.0006. |
| AlphaEdit | Layers 4–8 throughout. Qwen and SmolLM share value LR 3.5, Llama uses 2.5. Qwen and Llama share clamp 2, SmolLM keeps 2.5. |
| ROME | Value LR 0.5 throughout. Qwen and SmolLM share clamp 5, Llama keeps 8. Qwen and Llama share layer 8, SmolLM keeps 7. |

Run `python scripts/tuning_abox_stage6.py report` from the root. The initial launches were cancelled for review. The report timer is disabled. The launch log records the cancelled jobs. Only scored questions that missed the edited target before editing count toward the non-target scores. Average within each record, then over records, then equally over paraphrase, determinate generalization, cross-lingual and propositional scores. Report both the seven changed pairs and all fifteen. Flag any shared pair below the rewrite, locality, diversity or grammar gates and any objective loss above 3 points. This margin is a practical decision rule, not a statistical equivalence test. No configuration is promoted automatically.
