#!/usr/bin/env python3
"""Tuning v3 step 4, confirmation runs: each method and model's complete final configuration (step-3 values with
the step-4 own-best picks from scripts/select_final_hparams.py), run once on all 120 dev records. Step 3 changed one
setting at a time, so this checks the picks hold up together. Settings not tuned yet stay at 0 or their default.

    python scripts/make_step4_confirm_specs.py   # docs/hparam_tuning_v3/step4/confirm/<method>__<model>.json
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "docs" / "hparam_tuning_v3" / "step3" / "state.json"
PICKS = ROOT / "docs" / "hparam_tuning_v3" / "step4_selection.json"
OUT = ROOT / "docs" / "hparam_tuning_v3" / "step4" / "confirm"
INVESTIGATION = {"ft": "finetuning", "lora": "finetuning", "loco": "portability", "alphaedit": "locate_edit",
                 "lti": "portability"}
LABEL = {"ft": "FT-M", "lora": "LoRA", "loco": "LoCo", "alphaedit": "AlphaEdit", "lti": "LTI"}

if __name__ == "__main__":
    values = json.loads(STATE.read_text())["values"]
    picks = json.loads(PICKS.read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    for method, by_model in values.items():
        if method not in INVESTIGATION:
            continue
        for model, current in by_model.items():
            final = {**current, **picks.get(f"{method}|{model}", {})}
            knob = "layers" if "layers" in final else next(iter(final))
            spec = {"investigation": INVESTIGATION[method], "design": "grid", "step": 4,
                    "methods": {method: {knob: [final[knob]]}},
                    "fixed": {method: {model: {k: v for k, v in final.items() if k != knob}}},
                    "models": [model], "data_paths": ["datasets/SidsDataset/dev"], "split": "dev", "ds_size": "full",
                    "edit_mode": "single", "seed": 0,
                    "label": f"Tuning v3 step 4 confirm: {LABEL[method]}, {model}, all 120 dev records",
                    "note": "the complete final configuration (step 3 plus the step-4 own-best picks), run once"}
            (OUT / f"{method}__{model}.json").write_text(json.dumps(spec, indent=1) + "\n")
            print(method, model, {k: final[k] for k in picks.get(f"{method}|{model}", {})})
