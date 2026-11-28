#!/usr/bin/env python3
"""Tuning stage 1 (version 3) sweep specs: docs/hparam_stage1_v3/specs/<method>__<model>.json.

One spec per method and model: a full two-level design (design factorial2, fraction 1, no centre points)
over that method's evidence-backed settings, on every dev record (datasets/SidsDataset/dev, split dev =
all 120 revision and expansion records, ds_size full). Every other setting is held at the value written in
FIXED below, so the spec itself documents the whole configuration. Design: docs/hparam_stage1_v3.md.

    python scripts/make_stage1_specs.py            # write the specs
    python scripts/dash.py sweep docs/hparam_stage1_v3/specs/rome__qwen3-4b.json --estimate
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "hparam_stage1_v3" / "specs"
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

# The varied settings: low and high.
FACTORS = {
    "ft": {"layers": LAYER, "norm_constraint": [1e-4, 1e-2]},
    "lora": {"lr": LR, "layers": BAND},
    "loco": {"lr": LR, "layers": BAND},
    "fine": {"lr": LR, "neuron_num": [5, 80]},
    "rome": {"layers": LAYER, "clamp_norm_factor": CLAMP},
    "sadr": {"layers": LAYER, "clamp_norm_factor": CLAMP, "sadr_weight": [1e-3, 1e-1]},
    "alphaedit": {"layers": WINDOW, "clamp_norm_factor": CLAMP, "v_lr": V_LR},
    "fidal": {"candidate_layers": [L(1, 17), L(1, 34)], "clamp_norm_factor": CLAMP},
    "ifmet": {"nll_loss_factor": [1, 100], "v_lr": V_LR},
    "lti": {"layers": WINDOW, "clamp_norm_factor": CLAMP},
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
    "ifmet": {"v_num_grad_steps": 50, "clamp_norm_factor": 4, "n_support": 3, "layers": L(4, 8),
              "deep_layers": L(21, 25), "mom2_update_weight": 15000},
    "lti": {**ROME_FAMILY, "v_lr": 0.5, "midlayers": [17], "nll_factor": 0.125, "last_kl_factor": 0.0725,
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
        "label": f"Stage 1 v3: {LABEL[method]}, {model}, all 120 dev records (revision + expansion)",
        "note": f"two levels of {', '.join(factors)} (full 2^{len(factors)}); everything else held "
                "(docs/hparam_stage1_v3.md)",
    }


SETUP = ROOT / "docs" / "hparam_stage1_v3" / "setup"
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
    return out


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    SETUP.mkdir(parents=True, exist_ok=True)
    for model in MODELS:
        for name, sp in setup_specs(model).items():
            (SETUP / f"{name}.json").write_text(json.dumps(sp, indent=1) + "\n")
    n = 0
    for method in FACTORS:
        for model in MODELS:
            (OUT / f"{method}__{model}.json").write_text(json.dumps(spec(method, model), indent=1) + "\n")
            n += 2 ** len(FACTORS[method])
    print(f"{len(FACTORS) * len(MODELS)} specs, {n} runs in {OUT.relative_to(ROOT)}")
