"""Write Stage 9 dashboard sweep specs. Does not submit jobs."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/hparam_tuning_llama/step9"
FAMILY = dict(lora="finetuning", loco="portability", ft="finetuning",
              rome="locate_edit", alphaedit="locate_edit")
RATES = dict(lr=[.0001, .00015, .0002, .0003, .0005],
             v_lr=[.5, 1., 1.5, 2., 2.5, 3.5, 5.])


def generate():
    configs = json.loads((ROOT / "docs/main_configs/shared.json").read_text())["configs"]
    for key, entry in sorted(configs.items()):
        method, model = key.split("|")
        fixed = entry["config"].copy()
        knob = "v_lr" if method in ("rome", "alphaedit") else "lr"
        baseline = fixed.pop(knob)
        assert baseline in RATES[knob]
        pilot = key == "lora|qwen3-4b"
        pair = [baseline, .0003] if pilot else []
        for name, rates in [("pilot", pair), (method+"__"+model, [x for x in RATES[knob] if x not in pair])]:
            if rates:
                yield name, {
                    "investigation": FAMILY[method], "design": "grid",
                    "methods": {method: {knob: rates}}, "fixed": {method: {model: fixed}},
                    "models": [model], "data_paths": ["datasets/SidsDataset/dev"],
                    "split": "dev_abox_revision", "ds_size": "full", "edit_mode": "single",
                    "seed": 0, "step": 9, "label": f"ABox step 9 LR sharing {name}",
                    "note": f"{method} {model}, main {knob}={baseline}. Only {knob} varies."
                }


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, spec in generate():
        (OUT / (name + ".json")).write_text(json.dumps(spec, indent=1) + "\n")
