#!/usr/bin/env python3
"""Step 2 on dev_abox_revision (40 ABox revision records) for all three main models: Qwen3-4B, SmolLM3-3B and
Llama-3.1-8B-Instruct (docs/hparam_tuning_llama.md, "Step 2").

Methods (user, 2026-12-18, chosen for DL reasoning after the step-1 rankings on this split): LoCo, LoRA, FT-M,
AlphaEdit, IFMET; ROME added the same day after IFMET failed rewrite in every step-2 run. Two levels per setting, full 2^k (factorial2), placed by tuning v3's step-2 rules
(docs/hparam_tuning_v3.md, "How the step-2 levels were chosen"). Everything not varied is held at each model's
step-1 fixed values (Qwen/SmolLM3: docs/hparam_tuning_v3/step1, the grids the step-1 rerun used; Llama:
docs/hparam_tuning_llama/step1).

    python scripts/make_step2_abox_specs.py   -> docs/hparam_tuning_llama/step2/, setup/ (launch the setup first)
    python scripts/dash.py sweep docs/hparam_tuning_llama/step2/ifmet__qwen3-4b.json --estimate
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "hparam_tuning_llama"
SPLIT, N = "dev_abox_revision", 40
QWEN, SMOL, LLAMA = "qwen3-4b", "smollm3-3b", "llama-3.1-8b-instruct"
MODELS = (QWEN, SMOL, LLAMA)
NAMES = {"ft": "FT-M", "lora": "LoRA", "loco": "LoCo", "alphaedit": "AlphaEdit", "ifmet": "IFMET", "rome": "ROME"}


def L(a, b):
    return list(range(a, b + 1))


def by_model(qs, llama):
    """Qwen3-4B and SmolLM3-3B share one value list (both 36 layers); Llama (32 layers) has its own."""
    return {QWEN: qs, SMOL: qs, LLAMA: llama}


# Why each level (step-1 evidence on dev_abox_revision, 405 runs):
#   FT-M    L4 won at the grid's lower edge (Qwen, SmolLM3), L8 at Llama's: L3 beyond, L8 inside / Llama's winner.
#           norm 1e-2 won at the top edge (Qwen, SmolLM3: rule 1). Llama: 3e-4 passes, 3e-3 breaks locality at
#           L8/L16 (rule 2); 3e-3 and 3e-2 give identical runs (the constraint stops binding).
#   LoRA/   lr: 1e-4 passes, 1e-3 fails locality (Qwen, SmolLM3; rule 2, v3's levels). Llama: 5e-5 passes, 3e-4
#   LoCo    fails locality (rule 2). Bands: L0-11 / L12-23 won (Qwen, SmolLM3: v3's widened L0-17 / L9-26);
#           Llama L0-15 won, the earliest band possible: one narrower (L0-11), one half a step later (L4-19).
#           LoRA keeps LoCo's levels exactly, so the logic loss reads off directly.
#   AlphaEdit  L2-6 / L3-7 won at the lower edge (rule 1). clamp 3 won (Qwen, SmolLM3; 9 fails), Llama 1.5 won
#           and 4 fails (rule 2). v_lr 0.5 / 2.5: each model's winner.
#   IFMET   rewrite fails everywhere at clamp 4 (0.67-0.89); v3 step 2's clamp 8 lifted Qwen to 0.86-0.88: 8 / 16.
#           nll 100 best on Qwen, 10 gives SmolLM3 its best reasoning. v_lr fixed per model (highest rewrite)
#           and written into the spec (v3 step 2 left it out: bug).
#   ROME    (added 2026-12-18, replacing IFMET, which failed rewrite in every step-2 run: the user chose ROME as a
#           standard method that retracts well) the earliest layer won everywhere at the grid's edge (L4, Llama L5)
#           and is the only one that retracts (0.5-0.8 vs ~0 at L18+): L2 / L8 (rule 1). clamp: SmolLM3 3 won and 9
#           fails locality, Llama 6 won and 12 fails (rule 2: 4 / 8); Qwen 9 won at the edge but its locality is
#           already 0.71 there, so 4 / 8 is shared rather than going beyond.
WINDOW = [L(1, 5), L(4, 8)]
FACTORS = {
    "ft": {"layers": by_model([[3], [8]], [[3], [8]]),
           "norm_constraint": by_model([5e-3, 2e-2], [6e-4, 1.5e-3])},
    "lora": {"lr": by_model([2e-4, 5e-4], [1e-4, 2e-4]),
             "layers": by_model([L(0, 17), L(9, 26)], [L(0, 11), L(4, 19)])},
    "alphaedit": {"layers": by_model(WINDOW, WINDOW),
                  "clamp_norm_factor": by_model([2, 5], [2, 3]),
                  "v_lr": by_model([0.5, 2.5], [0.5, 2.5])},
    "ifmet": {"layers": by_model(WINDOW, WINDOW),
              "clamp_norm_factor": by_model([8, 16], [8, 16]),
              "nll_loss_factor": by_model([10, 100], [10, 100])},
    "rome": {"layers": by_model([[2], [8]], [[2], [8]]),
             "clamp_norm_factor": by_model([4, 8], [4, 8])},
}
FACTORS["loco"] = FACTORS["lora"]
EXTRA_FIXED = {"ifmet": by_model({"v_lr": 2.5}, {"v_lr": 0.05})}


def step1_spec(method, model):
    if model == LLAMA:
        return json.loads((OUT / "step1" / f"{method}__{model}.json").read_text())
    return json.loads((ROOT / "docs" / "hparam_tuning_v3" / "step1" / f"{method}__{model}.json").read_text())


def spec(method, model):
    base = step1_spec(method, model)
    factors = {k: v[model] for k, v in FACTORS[method].items()}
    fixed = {k: v for k, v in base["fixed"][method][model].items() if k not in factors}
    fixed.update(EXTRA_FIXED.get(method, {}).get(model, {}))
    k = len(factors)
    return {
        "investigation": base["investigation"],
        "design": "factorial2", "fraction": 0, "centre_points": 0, "step": 2,
        "methods": {method: factors},
        "fixed": {method: {model: fixed}},
        "models": [model],
        "data_paths": ["datasets/SidsDataset/dev"],
        "split": SPLIT, "ds_size": "full", "edit_mode": "single", "seed": 0,
        "label": f"ABox step 2: {NAMES[method]}, {model}, {N} ABox revision records ({SPLIT})",
        "note": f"two levels of {', '.join(factors)} (full 2^{k}, {2 ** k} runs) from the step-1 results on this "
                "split; everything else held (docs/hparam_tuning_llama.md, scripts/make_step2_abox_specs.py)",
    }


def projection_setup(model):
    return {"investigation": "locate_edit", "design": "grid", "purpose": "setup", "models": [model],
            "methods": {"alphaedit": {"layers": WINDOW, "nullspace_threshold": [0.02]}},
            "data_paths": ["datasets/SidsDataset/dev"], "split": "dev", "ds_size": "1", "edit_mode": "single",
            "seed": 0, "label": f"ABox step 2 setup: AlphaEdit projections L1-5, L4-8, {model}",
            "note": "one edit per step-2 window; launch before step 2's AlphaEdit sweep"}


if __name__ == "__main__":
    (OUT / "step2").mkdir(parents=True, exist_ok=True)
    total = 0
    for method in FACTORS:
        for model in MODELS:
            s = spec(method, model)
            (OUT / "step2" / f"{method}__{model}.json").write_text(json.dumps(s, indent=1) + "\n")
            total += 2 ** len(s["methods"][method])
    for model in MODELS:  # Llama has no L1-5 / L4-8 projections; for Qwen/SmolLM3 the run is cheap if cached
        (OUT / "setup" / f"alphaedit_projections_step2__{model}.json").write_text(
            json.dumps(projection_setup(model), indent=1) + "\n")
    print(f"step 2: {len(FACTORS) * len(MODELS)} specs, {total} runs x {N} records in {OUT.relative_to(ROOT)}/step2")
