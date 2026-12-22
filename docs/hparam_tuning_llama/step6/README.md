# Stage 6 · HP ablation

The completed [three-way ablation](three_way/README.md) uses 60 main records. The plan and launch log in this parent directory belong to the cancelled proposal below.

## Cancelled 80-record proposal

Compare two fixed strategies on the same 80 held-out revisions, single edits, seed 0, default formats, 50 optimization steps. The specific arm uses the Step 5 winners under the existing replacement threshold. The shared arm reuses that run unless plan.json lists a second entry. Each change is an entire tested configuration with passing dev gates and a mean dev objective within 3 percentage points of the specific configuration. This is a manually selected comparison, with no search on held-out results.

| Method | Sharing across Qwen, SmolLM and Llama |
|---|---|
| LoCo | First half of layers on each model. Keep individual learning rates. |
| LoRA | Qwen and SmolLM share 0.0002, Llama uses 0.0001. Keep each layer band. Both arms coincide. |
| FT | Learning rate 0.0005 throughout. Qwen and SmolLM share norm constraint 0.005, Llama keeps 0.0006. |
| AlphaEdit | Layers 4–8 throughout. Qwen and SmolLM share value LR 3.5, Llama uses 2.5. Qwen and Llama share clamp 2, SmolLM keeps 2.5. |
| ROME | Value LR 0.5 throughout. Qwen and SmolLM share clamp 5, Llama keeps 8. Qwen and Llama share layer 8, SmolLM keeps 7. |

The initial launches were cancelled. Use the three-way directory for the completed study.
