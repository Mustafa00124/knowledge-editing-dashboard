"""Write the step-3b (FT-M lr, LTI v_lr) and step-4 minor-hyperparameter specs.

Each spec varies ONE setting from the final configuration of one method and
model (docs/hparam_tuning_v3/step4/confirm/*.json). The current value is left
out of every grid because the confirmation run already measures it. All runs
edit all 120 dev records.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs/hparam_tuning_v3"
LABEL = {"ft": "FT-M", "lora": "LoRA", "loco": "LoCo", "alphaedit": "AlphaEdit", "lti": "LTI"}

STEP3B = {
    "ft": {"lr": [1e-4, 2e-4, 3e-4, 5e-4, 7e-4, 1e-3, 2e-3, 3e-3]},
    "lti": {"v_lr": [0.1, 0.25, 0.5, 1.0, 1.5, 2.5, 3.5, 5.0]},
}
ADAPTER = {
    "lora_alpha": [4, 8, 16, 32, 64],
    "rank": [2, 4, 8, 16, 32],
    "lora_dropout": [0.0, 0.05, 0.1, 0.2, 0.3],
}
WD = [0.0, 1e-4, 1e-3, 1e-2, 1e-1]
MOM2 = [1500, 5000, 15000, 30000, 50000]
MINOR = {
    "ft": {"weight_decay": WD},
    "lora": {**ADAPTER, "weight_decay": WD, "lora_type": ["lora", "adalora"]},
    "loco": {**ADAPTER,
             "completion_weight": [0.25, 0.5, 1.0, 2.0, 4.0],
             "constraint": ["all", "implication", "negation"],
             "n_implications": [1, 2, 3, 5, 8],
             "implication_max_new_tokens": [15, 20, 30, 45, 60]},
    "alphaedit": {"L2": [0.1, 0.3, 1, 3, 10],
                  "nullspace_threshold": [0.005, 0.01, 0.02, 0.05, 0.1],
                  "kl_factor": [0.0, 0.03, 0.0625, 0.125, 0.25],
                  "mom2_update_weight": MOM2,
                  "v_weight_decay": WD},
    "lti": {"last_kl_factor": [0.01, 0.03, 0.0725, 0.15, 0.3],
            "mid_kl_factor": [0.01, 0.02, 0.0425, 0.1, 0.2],
            "midlayers": [[12], [14], [17], [20], [23]],
            "mom2_update_weight": MOM2},
}
# values the yaml supplies when the spec does not fix them
YAML_DEFAULTS = {
    "lora": {"lora_type": "lora"},
    "alphaedit": {"L2": 1, "nullspace_threshold": 0.02},
}


def final_config(spec):
    (m, knobs), = spec["methods"].items()
    model = spec["models"][0]
    cfg = dict(YAML_DEFAULTS.get(m, {}))
    cfg.update(spec["fixed"][m][model])
    for k, v in knobs.items():
        cfg[k] = v[0]
    return m, model, cfg


def write(out_dir, step, prefix, base, m, model, cfg, setting, values):
    cur = cfg.get(setting)
    new = [v for v in values if v != cur]
    assert cur is None or len(new) == len(values) - 1, (m, model, setting, cur)
    spec = {k: base[k] for k in ("investigation", "data_paths", "split", "ds_size", "edit_mode", "seed")}
    spec.update({
        "design": "grid", "step": step,
        "methods": {m: {setting: new}},
        "fixed": {m: {model: {k: v for k, v in cfg.items() if k != setting}}},
        "models": [model],
        "label": f"{prefix}: {LABEL[m]}, {model}, {setting}, all 120 dev records",
        "note": f"{setting} varied alone from the final configuration; current value {cur!r} comes from the step-4 confirmation run",
    })
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / f"{m}__{model}__{setting}.json").write_text(json.dumps(spec, indent=1) + "\n")
    return len(new)


def main():
    counts = {"step3b": 0, "minor": 0}
    for f in sorted((DOCS / "step4/confirm").glob("*.json")):
        base = json.loads(f.read_text())
        m, model, cfg = final_config(base)
        for s, vals in STEP3B.get(m, {}).items():
            counts["step3b"] += write(DOCS / "step3b", 3, "Tuning v3 step 3b", base, m, model, cfg, s, vals)
        for s, vals in MINOR.get(m, {}).items():
            counts["minor"] += write(DOCS / "step4/minor", 4, "Tuning v3 step 4 minor", base, m, model, cfg, s, vals)
    print(counts)


if __name__ == "__main__":
    main()
