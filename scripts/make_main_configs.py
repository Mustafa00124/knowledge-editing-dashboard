#!/usr/bin/env python3
"""Materialize the approved main settings without selecting on ablation scores."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "docs/hparam_tuning_llama"
OUT = ROOT / "docs/main_configs"
# A policy decision. Never infer these choices from held-out scores.
EXCEPTIONS = {"alphaedit/qwen3-4b": "specific"}
APPROVED_STAGE7 = {
    "loco/qwen3-4b": "7A-02",
    "lora/smollm3-3b": "7A-11",
    "lora/llama-3.1-8b-instruct": "7A-15",
    "rome/smollm3-3b": "7C-29",
}


def profiles():
    winners = json.loads((STUDY / "step5/winners.json").read_text())
    plan = json.loads((STUDY / "step6/three_way/plan.json").read_text())
    if set(winners) != set(plan) or len(plan) != 15 or EXCEPTIONS.keys() - plan.keys():
        raise ValueError("Check the method/model coverage and main configuration exceptions")
    stage7 = {r["arm"]: r for r in json.loads((STUDY / "step7/plan.json").read_text())}
    for pair, arm in APPROVED_STAGE7.items():
        if pair not in plan or stage7[arm]["pair"] != pair:
            raise ValueError(f"Check approved Stage 7 arm {arm} for {pair}")
    specific, shared = {}, {}
    for pair, arms in sorted(plan.items()):
        key = pair.replace("/", "|")
        winner = winners[pair]
        base = winner["config"]
        if arms["specific"] != base:
            raise ValueError(f"Stage 5 and the frozen Stage 6 baseline disagree for {pair}")
        specific[key] = {"config": base, "sources": winner["sources"],
                         "tuning_objective": round(100 * winner["objective"], 3)}
        arm = EXCEPTIONS.get(pair, "mild")
        if pair in APPROVED_STAGE7:
            arm = APPROVED_STAGE7[pair]
            config = stage7[arm]["config"]
        else:
            config = arms[arm]
        if config.keys() != base.keys():
            raise ValueError(f"Incomplete settings for {pair}")
        shared[key] = {"config": config, "arm": arm,
                       "changed_from_specific": {k: [base[k], v] for k, v in config.items() if v != base[k]}}
    return {
        "specific": {"label": "specific", "note": "Stage 5 dev winners. Objectives are percentages.",
                     "configs": specific},
        "shared": {"label": "shared", "note": "Main settings with specific Qwen AlphaEdit and four approved Stage 7 changes.",
                   "configs": shared},
    }


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, profile in profiles().items():
        (OUT / f"{name}.json").write_text(json.dumps(profile, indent=1) + "\n")
