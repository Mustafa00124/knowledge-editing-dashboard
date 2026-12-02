#!/usr/bin/env python3
"""Write the two labelled hyperparameter sets for the main experiments.

  specific : each method and model's own best tested configuration (tuning v3 step 4,
             docs/hparam_tuning_v3/step4_final.json)
  shared   : the same, but one value per family / method wherever a single value works for both
             methods or both models (estimated cost <= ~2.5 points on the one-at-a-time curves, gates
             still passed). Real conflicts stay model-specific: FT-M's layer, LTI's v_lr, LoRA's lr,
             and the adapter band across models (shared between LoRA and LoCo within each model).

Every shared change is listed in SHARED below. The shared set combines several changes that were only
tested one at a time, so it has not been run as a whole before the main experiments.

    python scripts/make_main_configs.py   # writes docs/main_configs/{specific,shared}.json
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FINAL = json.loads((ROOT / "docs/hparam_tuning_v3/step4_final.json").read_text())
L = lambda a, b: list(range(a, b + 1))
ADAPTER = {"rank": 32, "lora_alpha": 16, "lora_dropout": 0.0}
SHARED = {
    # gradient methods: same lr order of magnitude everywhere; LoRA breaks locality at 5e-4 on SmolLM3
    "ft": {"*": {"lr": 5e-4, "norm_constraint": 0.02, "weight_decay": 0.0}},           # layer stays per model
    "lora": {"*": {**ADAPTER, "weight_decay": 0.0, "lr": 4e-4},
             "qwen3-4b": {"layers": L(3, 20)}, "smollm3-3b": {"layers": L(0, 17)}},
    "loco": {"*": {**ADAPTER, "lr": 5e-4, "constraint": "negation"},
             "qwen3-4b": {"layers": L(3, 20)}, "smollm3-3b": {"layers": L(0, 17)}},
    # locate-and-edit family: one 5-layer window for both methods and both models
    "alphaedit": {"*": {"layers": L(5, 9), "v_lr": 2.5, "clamp_norm_factor": 6}},
    "lti": {"*": {"layers": L(5, 9), "clamp_norm_factor": 10, "nll_factor": 7.5, "midlayers": [14]}},  # v_lr per model
}
WHY = {
    "ft": "lr 5e-4, norm 0.02 on both models; layer stays per model (Qwen mid L17, SmolLM3 early L8: real conflict)",
    "lora": "LoCo's adapter (rank 32, alpha 16, dropout 0) and LoCo's band per model; lr 4e-4 on both (5e-4 fails SmolLM3 locality)",
    "loco": "adapter shared with LoRA; band shared with LoRA per model (Qwen L3-20, SmolLM3 L0-17); lr 5e-4; negation constraint",
    "alphaedit": "window L5-9 shared with LTI on both models; v_lr 2.5, clamp 6 on both",
    "lti": "window L5-9 shared with AlphaEdit; clamp 10, nll 7.5, mid layer 14 on both; v_lr stays per model (Qwen 5, SmolLM3 0.5)",
}


def main():
    specific, shared = {}, {}
    for key, v in sorted(FINAL.items()):
        m, model = key.split("|")
        cfg = dict(v["config"])
        specific[key] = {"config": cfg, "source_run": v["dir"], "tuning_objective": round(100 * v["objective"], 1)}
        new = {**cfg, **SHARED[m].get("*", {}), **SHARED[m].get(model, {})}
        changed = {k: [cfg.get(k), new[k]] for k in new if cfg.get(k) != new[k]}
        shared[key] = {"config": new, "changed_from_specific": changed, "why": WHY[m]}
    out = ROOT / "docs/main_configs"
    out.mkdir(parents=True, exist_ok=True)
    (out / "specific.json").write_text(json.dumps({"label": "specific", "note": "own best tested config per method and model (tuning v3 step 4)", "configs": specific}, indent=1) + "\n")
    (out / "shared.json").write_text(json.dumps({"label": "shared", "note": __doc__.split("\n\n")[1], "configs": shared}, indent=1) + "\n")
    for key, v in shared.items():
        ch = v["changed_from_specific"]
        print(f"{key:22} " + (", ".join(f"{k}: {a if k!='layers' else f'L{a[0]}-{a[-1]}' if a and len(a)>1 else a} -> {b if k!='layers' else (f'L{b[0]}-{b[-1]}' if len(b)>1 else b)}" for k, (a, b) in ch.items()) or "same"))


if __name__ == "__main__":
    main()
