#!/usr/bin/env python3
"""Llama 3.1 8B Instruct tuning (docs/hparam_tuning_llama.md): the third main model, tuned with the same
stages as Qwen3-4B and SmolLM3-3B (docs/hparam_tuning_v3.md) but every stage on the named split
dev_abox_revision (the 40 ABox revision records of dev, four per topic).

  step1/   the wide screen: 3 levels of each method's evidence-backed settings (full grid) for the five
           main methods (FT-M, LoRA, LoCo, AlphaEdit, LTI). The levels are centred on the archived Llama
           picks (docs/archive/tuning-2026-11/hparam_step3/state.json, the old 40-record dev) and reach to
           where tuning v3 ended for Qwen3-4B and SmolLM3-3B (docs/hparam_tuning_v3/step4_final.json),
           with Llama's 32 layers. All ten methods (user, 2026-12-16: the five-method cut came from
           Qwen3-4B and SmolLM3-3B, so it is made again for Llama).
  setup/   covariance statistics for the layers Llama lacks (15, 25-30; FiDAL's widest pool reaches
           them) and AlphaEdit's null-space projections for its three windows (purpose: setup).

Everything not varied is held at tuning v3's fixed values (make_tuning_v3_specs.FIXED), so the three
models are tuned under one protocol: 50 steps, early stopping off, generic regularisers 0.

    python scripts/make_llama_tuning_specs.py
    python scripts/dash.py sweep docs/hparam_tuning_llama/step1/alphaedit__llama-3.1-8b-instruct.json --estimate
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from make_tuning_v3_specs import FIXED, INVESTIGATION, LABEL, L, STEP1_EXTRA_FIXED  # noqa: E402

DOCS = ROOT / "docs" / "hparam_tuning_llama"
STEP1, SETUP = DOCS / "step1", DOCS / "setup"
MODEL = "llama-3.1-8b-instruct"     # 32 layers (0-31); chat format
SPLIT = "dev_abox_revision"         # 40 records
N_RECORDS = 40

# Archived Llama picks (old tuning step 3) and tuning v3's finals, for each level's reason:
#   FT-M      archive layer 16, norm 2.7e-4 (24 steps)   | v3 norm 0.02-0.03, layer 17/36 and 8/36
#   LoRA      archive lr 5e-5, L0-15                     | v3 lr 3e-4 to 6e-4, bands L0-17 / L3-20 of 36
#   LoCo      archive lr 6e-5 (attention adapter)        | v3 lr 5e-4, bands L0-17 / L9-26 of 36
#   AlphaEdit archive L3-7, clamp 3.8, v_lr 0.05         | v3 L2-6 / L7-11, clamp 4-8, v_lr 2.5
#   LTI       archive L3-7, clamp 1.2, v_lr 0.5, nll 9    | v3 L8-12 / L3-7, clamp 10, nll 3.5-7.5
WINDOW3 = [L(3, 7), L(10, 14), L(17, 21)]
BAND3 = [L(0, 15), L(8, 23), L(16, 31)]
STEP1_FACTORS = {
    "ft": {"layers": [[8], [16], [24]], "norm_constraint": [3e-4, 3e-3, 3e-2]},
    "lora": {"lr": [5e-5, 3e-4, 2e-3], "layers": BAND3},
    "loco": {"lr": [5e-5, 3e-4, 2e-3], "layers": BAND3},
    "alphaedit": {"layers": WINDOW3, "clamp_norm_factor": [1.5, 4, 10], "v_lr": [0.05, 0.5, 2.5]},
    "lti": {"layers": WINDOW3, "clamp_norm_factor": [1.2, 4, 10], "nll_factor": [0.125, 9]},
    # The five methods v3 cut (FiNE, ROME, SADR, FiDAL, IFMET), back for Llama's own cut:
    #   FiNE   archive lr 3e-3, 15 neurons (200 epochs)   ROME  archive L5, clamp 5.7
    #   SADR   never tuned: ROME's levels plus v3's sadr_weight levels
    #   FiDAL  archive pool L2-8, clamp 3.3                IFMET archive nll 30, v_lr 0.2
    "fine": {"lr": [3e-4, 3e-3, 3e-2], "neuron_num": [5, 15, 45]},
    "rome": {"layers": [[5], [13], [21]], "clamp_norm_factor": [2, 6, 12]},
    "sadr": {"layers": [[5], [13], [21]], "clamp_norm_factor": [2, 6, 12], "sadr_weight": [1e-3, 1e-2, 1e-1]},
    "fidal": {"candidate_layers": [L(1, 10), L(1, 20), L(1, 30)], "clamp_norm_factor": [1.5, 4, 10]},
    "ifmet": {"nll_loss_factor": [3, 30, 100], "v_lr": [0.05, 0.2, 1.0]},
}
# Llama's own values where a fixed v3 setting depends on depth: LTI's mid layer (the Llama hparams file's 15,
# halfway down like v3's 17 of 36). The loss layer (31) comes from the hparams file.
LLAMA_FIXED = {"lti": {"midlayers": [15]},
               # IFMET's deep layers from the Llama hparams file (v3: L21-25 of 36); its first edit stays L4-8
               "ifmet": {"deep_layers": L(18, 22)}}


def runs(factors):
    n = 1
    for v in factors.values():
        n *= len(v)
    return n


def step1_spec(method):
    factors = STEP1_FACTORS[method]
    return {
        "investigation": INVESTIGATION[method],
        "design": "grid",
        "step": 1,
        "methods": {method: factors},
        "fixed": {method: {MODEL: {**FIXED[method], **STEP1_EXTRA_FIXED.get(method, {}), **LLAMA_FIXED.get(method, {})}}},
        "models": [MODEL],
        "data_paths": ["datasets/SidsDataset/dev"],
        "split": SPLIT,
        "ds_size": "full",
        "edit_mode": "single",
        "seed": 0,
        "label": f"Llama tuning step 1: {LABEL[method]}, {MODEL}, {N_RECORDS} ABox revision records ({SPLIT})",
        "note": f"three levels of {', '.join(factors)} (full grid, {runs(factors)} runs), centred on the archived "
                "Llama picks; everything else held (docs/hparam_tuning_llama.md)",
    }


STATS = ROOT / "experiments" / "run_experiment" / "data" / "stats" / "Llama-3.1-8B-Instruct" / "wikipedia_stats"
NEEDED_LAYERS = L(1, 30)   # every layer a step-1 run can edit (FiDAL's widest pool)


def missing_layers():
    have = {int(f.name.split(".")[2]) for f in STATS.glob("model.layers.*.mlp.down_proj_float32_mom2_100000.npz")}
    return [layer for layer in NEEDED_LAYERS if layer not in have]


def covariance_spec(layers):
    return {"investigation": "locate_edit", "design": "grid", "purpose": "setup", "models": [MODEL],
            "methods": {"rome": {"layers": [[layer] for layer in layers]}},
            "data_paths": ["datasets/SidsDataset/dev"], "split": "dev", "ds_size": "1", "edit_mode": "single",
            "seed": 0, "label": f"Llama tuning setup: covariance statistics, {MODEL} ({len(layers)} layers)",
            "note": "one ROME edit per missing layer (Wikipedia, 100k samples, fp32); launch before FiDAL's sweep"}


def setup_spec():
    return {"investigation": "locate_edit", "design": "grid", "purpose": "setup", "models": [MODEL],
            "methods": {"alphaedit": {"layers": WINDOW3, "nullspace_threshold": [FIXED["alphaedit"]["nullspace_threshold"]]}},
            "data_paths": ["datasets/SidsDataset/dev"], "split": "dev", "ds_size": "1", "edit_mode": "single",
            "seed": 0, "label": f"Llama tuning setup: AlphaEdit projections, {MODEL}",
            "note": "one edit per step-1 window (L3-7, L10-14, L17-21); launch before step 1's AlphaEdit sweep"}


if __name__ == "__main__":
    STEP1.mkdir(parents=True, exist_ok=True)
    SETUP.mkdir(parents=True, exist_ok=True)
    total = 0
    for method in STEP1_FACTORS:
        (STEP1 / f"{method}__{MODEL}.json").write_text(json.dumps(step1_spec(method), indent=1) + "\n")
        total += runs(STEP1_FACTORS[method])
    (SETUP / f"alphaedit_projections__{MODEL}.json").write_text(json.dumps(setup_spec(), indent=1) + "\n")
    missing = missing_layers()
    if missing:
        (SETUP / f"covariance__{MODEL}.json").write_text(json.dumps(covariance_spec(missing), indent=1) + "\n")
        print(f"covariance setup for layers {missing}")
    print(f"step 1: {len(STEP1_FACTORS)} specs, {total} runs x {N_RECORDS} records in {STEP1.relative_to(ROOT)}; "
          f"setup: AlphaEdit projections in {SETUP.relative_to(ROOT)}")
