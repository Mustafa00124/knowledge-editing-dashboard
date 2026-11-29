#!/usr/bin/env python3
"""Tuning v3 sweep specs (docs/hparam_tuning_v3.md), one per method and model:

  step1/        3 levels of each method's evidence-backed settings (design grid, full 3^k) on the
                named split dev_step1: 20 revision records (per topic the concept fact d101 and the
                role fact d103). All ten methods; it cuts them to five.
  step2/        the five methods kept after step 1, 2 levels (full 2^k) around the step-1 winners, shared
                across methods where possible, on every dev record (split dev: all 120 revision and
                expansion records).
  setup/        covariance statistics and AlphaEdit projections (purpose: setup).

Every setting not varied is held at the value written in FIXED, so each spec documents its whole
configuration.

    python scripts/make_tuning_v3_specs.py
    python scripts/dash.py sweep docs/hparam_tuning_v3/step1/rome__qwen3-4b.json --estimate
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "hparam_tuning_v3"
OUT = DOCS / "step2"
STEP1 = DOCS / "step1"
MODELS = ["qwen3-4b", "smollm3-3b"]          # both 36 layers; thinking off

L = lambda a, b: list(range(a, b + 1))       # inclusive layer range
LAYER = [[4], [32]]
WINDOW = [L(2, 6), L(30, 34)]
BAND = [L(0, 17), L(18, 35)]
LR = [1e-4, 1e-2]
V_LR = [0.1, 2.5]
CLAMP = [1, 9]
MLP = ["gate_proj", "up_proj", "down_proj"]

INVESTIGATION = {"ft": "finetuning", "lora": "finetuning", "loco": "portability", "fine": "neuron_editors",
                 "rome": "locate_edit", "sadr": "locate_edit", "alphaedit": "locate_edit",
                 "fidal": "dynamic_locate_edit", "ifmet": "portability", "lti": "portability"}
LABEL = {"ft": "FT-M", "lora": "LoRA", "loco": "LoCo", "fine": "FiNE", "rome": "ROME", "sadr": "SADR",
         "alphaedit": "AlphaEdit", "fidal": "FiDAL", "ifmet": "IFMET", "lti": "LTI"}

# Step 1: three levels (low / middle / high) of the same settings.
WINDOW3 = [L(2, 6), L(16, 20), L(30, 34)]
STEP1_FACTORS = {
    "ft": {"layers": [[4], [18], [32]], "norm_constraint": [1e-4, 1e-3, 1e-2]},
    "lora": {"lr": [1e-4, 1e-3, 1e-2], "layers": [L(0, 11), L(12, 23), L(24, 35)]},
    "loco": {"lr": [1e-4, 1e-3, 1e-2], "layers": [L(0, 11), L(12, 23), L(24, 35)]},
    "fine": {"lr": [1e-4, 1e-3, 1e-2], "neuron_num": [5, 20, 80]},
    "rome": {"layers": [[4], [18], [32]], "clamp_norm_factor": [1, 3, 9]},
    "sadr": {"layers": [[4], [18], [32]], "clamp_norm_factor": [1, 3, 9], "sadr_weight": [1e-3, 1e-2, 1e-1]},
    "alphaedit": {"layers": WINDOW3, "clamp_norm_factor": [1, 3, 9], "v_lr": [0.1, 0.5, 2.5]},
    "fidal": {"candidate_layers": [L(1, 11), L(1, 22), L(1, 34)], "clamp_norm_factor": [1, 3, 9]},
    "ifmet": {"nll_loss_factor": [1, 10, 100], "v_lr": [0.1, 0.5, 2.5]},
    # nll_factor added after bug 22: even with its context fixed, the unedited model only partly takes up a
    # counterfactual in context, so LTI's weight on the new answer (authors' 0.125) may cap it; 5 is the
    # value the earlier tuning found
    "lti": {"layers": WINDOW3, "clamp_norm_factor": [1, 3, 9], "nll_factor": [0.125, 5]},
}

# Step 2 (2026-11-29): the methods kept after step 1 (FT-M, LoCo, AlphaEdit, IFMET, LTI, plus LoRA on LoCo's
# levels as its no-logic-loss counterpart), two levels each around the step-1 winners, shared across methods
# where the good regions line up (docs/hparam_tuning_v3.md, Step 2).
EARLY = [L(1, 5), L(4, 8)]          # one window below and one above the step-1 winner L2-6 (it sat at the edge)
CLAMP2 = [4, 8]                     # AlphaEdit ~3, LTI 3 (SmolLM3) / 9 (Qwen); IFMET was held at 4
FACTORS = {
    "ft": {"layers": [[8], [16]], "norm_constraint": [5e-3, 2e-2]},
    "loco": {"lr": [2e-4, 5e-4], "layers": [L(0, 17), L(9, 26)]},
    # LoRA (added 2026-11-29): LoCo without the logic loss, on exactly LoCo's levels so the two compare directly
    "lora": {"lr": [2e-4, 5e-4], "layers": [L(0, 17), L(9, 26)]},
    "alphaedit": {"layers": EARLY, "clamp_norm_factor": CLAMP2, "v_lr": [0.5, 2.5]},
    "ifmet": {"layers": EARLY, "clamp_norm_factor": CLAMP2, "nll_loss_factor": [10, 30]},
    "lti": {"layers": EARLY, "clamp_norm_factor": CLAMP2, "nll_factor": [5, 15]},
}

# Everything else, held for every run. 50 steps everywhere; generic regularisers 0; method-defining terms at
# the authors' (EasyEdit's) values. Early stopping is off in the hparams files themselves (early_stop: false).
ROME_FAMILY = {"v_num_grad_steps": 50, "v_weight_decay": 0.0, "kl_factor": 0.0625}
FIXED = {
    "ft": {"num_steps": 50, "lr": 5e-4, "weight_decay": 0.0},
    "lora": {"num_steps": 50, "weight_decay": 0.0, "lora_dropout": 0.0, "rank": 8, "lora_alpha": 16,
             "target_modules": MLP},
    "loco": {"num_steps": 50, "lora_dropout": 0.0, "rank": 8, "lora_alpha": 16, "target_modules": MLP,
             "constraint": "all", "n_implications": 3, "implication_max_new_tokens": 30, "completion_weight": 1.0},
    "fine": {"epochs": 50, "alpha": 1.0, "beta": 10.0, "gamma": 0.1, "last_layer": 3},
    "rome": {**ROME_FAMILY, "v_lr": 0.5},
    "sadr": {**ROME_FAMILY, "v_lr": 0.5, "sadr_selective": True},
    "alphaedit": {**ROME_FAMILY, "mom2_update_weight": 15000, "nullspace_threshold": 0.02},
    "fidal": {"v_num_grad_steps": 50, "kl_factor": 0.0625, "v_lr": 0.5, "top_k": 1, "probe_steps": 60,
              "probe_lr": 1e-4, "mom2_update_weight": 15000},
    "ifmet": {"v_num_grad_steps": 50, "n_support": 3, "deep_layers": L(21, 25), "mom2_update_weight": 15000},
    "lti": {**ROME_FAMILY, "v_lr": 0.5, "midlayers": [17], "last_kl_factor": 0.0725,
            "mid_kl_factor": 0.0425, "mom2_update_weight": 15000},
}


def spec(method, model):
    factors = FACTORS[method]
    return {
        "investigation": INVESTIGATION[method],
        "design": "factorial2",
        "fraction": 0,                 # p = 0: the full 2^k design
        "centre_points": 0,
        "methods": {method: factors},
        "fixed": {method: {model: FIXED[method]}},
        "models": [model],
        "data_paths": ["datasets/SidsDataset/dev"],
        "split": "dev",
        "ds_size": "full",
        "edit_mode": "single",
        "seed": 0,
        "step": 2,
        "label": f"Tuning v3 step 2: {LABEL[method]}, {model}, all 120 dev records (revision + expansion)",
        "note": f"two levels of {', '.join(factors)} (full 2^{len(factors)}); everything else held "
                "(docs/hparam_tuning_v3.md)",
    }


STEP1_EXTRA_FIXED = {"ifmet": {"clamp_norm_factor": 4, "layers": L(4, 8)}}


def step1_spec(method, model):
    factors = STEP1_FACTORS[method]
    runs = 1
    for v in factors.values():
        runs *= len(v)
    return {
        "investigation": INVESTIGATION[method],
        "design": "grid",
        "step": 1,
        "methods": {method: factors},
        "fixed": {method: {model: {**FIXED[method], **STEP1_EXTRA_FIXED.get(method, {})}}},
        "models": [model],
        "data_paths": ["datasets/SidsDataset/dev"],
        "split": "dev_step1",
        "ds_size": "full",
        "edit_mode": "single",
        "seed": 0,
        "label": f"Tuning v3 step 1: {LABEL[method]}, {model}, 20 revision records (dev_step1)",
        "note": f"three levels of {', '.join(factors)} (full grid, {runs} runs); everything else held "
                "(docs/hparam_tuning_v3.md)",
    }


SETUP = DOCS / "setup"
STATS = ROOT / "experiments" / "run_experiment" / "data" / "stats"
STATS_DIR = {"qwen3-4b": "Qwen3-4B", "smollm3-3b": "SmolLM3-3B"}
NEEDED_LAYERS = L(1, 34)   # every layer a locate-then-edit run reaches (FiDAL's full pool covers the rest)


def missing_layers(model):
    folder = STATS / STATS_DIR[model] / "wikipedia_stats"
    have = {int(f.name.split(".")[2]) for f in folder.glob("model.layers.*.mlp.down_proj_float32_mom2_100000.npz")} \
        if folder.is_dir() else set()
    return [layer for layer in NEEDED_LAYERS if layer not in have]


def setup_specs(model):
    """Setup sweeps (purpose: setup; one edit each, they only build caches and report no tuning result):
    covariance statistics for every missing layer (one ROME edit per layer, so no two runs build the same
    file), then AlphaEdit's null-space projections for its two windows (launch once the statistics exist)."""
    common = {"data_paths": ["datasets/SidsDataset/dev"], "split": "dev", "ds_size": "1", "edit_mode": "single",
              "seed": 0, "purpose": "setup", "design": "grid", "models": [model]}
    out = {}
    layers = missing_layers(model)
    if layers:
        out[f"covariance__{model}"] = {**common, "investigation": "locate_edit",
                                       "methods": {"rome": {"layers": [[layer] for layer in layers]}},
                                       "label": f"Stage 1 v3 setup: covariance statistics, {model} ({len(layers)} layers)",
                                       "note": "one edit per missing layer (Wikipedia, 100k samples, fp32); "
                                               "shared by ROME, SADR, AlphaEdit, FiDAL, LTI and IFMET"}
    out[f"alphaedit_projections__{model}"] = {**common, "investigation": "locate_edit",
                                              "methods": {"alphaedit": {"layers": WINDOW,
                                                                        "nullspace_threshold": [0.02]}},
                                              "label": f"Stage 1 v3 setup: AlphaEdit projections, {model}",
                                              "note": "one edit per window (L2-6, L30-34); after the covariance setup"}
    out[f"alphaedit_projections_step2__{model}"] = {**common, "investigation": "locate_edit",
                                                    "methods": {"alphaedit": {"layers": EARLY,
                                                                              "nullspace_threshold": [0.02]}},
                                                    "label": f"Tuning v3 setup: AlphaEdit projections for step 2, {model}",
                                                    "note": "one edit per new window (L1-5, L4-8)"}
    return out


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    SETUP.mkdir(parents=True, exist_ok=True)
    STEP1.mkdir(parents=True, exist_ok=True)
    n1 = 0
    for method in STEP1_FACTORS:
        for model in MODELS:
            sp = step1_spec(method, model)
            (STEP1 / f"{method}__{model}.json").write_text(json.dumps(sp, indent=1) + "\n")
            k = 1
            for v in STEP1_FACTORS[method].values():
                k *= len(v)
            n1 += k
    print(f"step 1: {len(STEP1_FACTORS) * len(MODELS)} specs, {n1} runs in {STEP1.relative_to(ROOT)}")
    for model in MODELS:
        for name, sp in setup_specs(model).items():
            (SETUP / f"{name}.json").write_text(json.dumps(sp, indent=1) + "\n")
    n = 0
    for method in FACTORS:
        for model in MODELS:
            (OUT / f"{method}__{model}.json").write_text(json.dumps(spec(method, model), indent=1) + "\n")
            n += 2 ** len(FACTORS[method])
    print(f"step 2: {len(FACTORS) * len(MODELS)} specs, {n} runs in {OUT.relative_to(ROOT)}")
