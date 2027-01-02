"""Recompute Tables 12–16 from the executed grid and per-candidate scores."""
import csv
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODELS = {"llama-3.1-8b-instruct": "Llama", "qwen3-4b": "Qwen", "smollm3-3b": "SmolLM"}
EDITORS = {"ft": "FT-M", "lora": "LoRA", "loco": "LoCo", "rome": "ROME",
           "alphaedit": "AlphaEdit", "lti": "LTI"}


def _key(r):
    return r["method"], r["model"], r["setting"], str(r["value"])


def snapshot(data_dir):
    """Export the tuning inputs, checking the selected run logs against the plan."""
    src = ROOT / "experiments/dl_edit_tuning"
    out = ROOT / "results/investigations/dl_edit_tuning"
    data_dir.mkdir(parents=True, exist_ok=True)
    plan = json.loads((src / "plan.json").read_text())
    planned = {_key(r): r["config"] for r in plan["runs"]}
    manifest = {r["run"]: r for r in json.loads((out / "manifest.json").read_text())}
    with (out / "scores.csv").open(newline="") as file:
        scores = list(csv.DictReader(file))
    if {r["run_name"] for r in scores} != set(manifest):
        raise ValueError("Tuning scores and completed runs differ")
    for row in scores:
        run = manifest[row["run_name"]]
        if (run["hparam_overrides"] != planned[_key(row)] or run["dataset_identity"] != plan["dataset"]
                or run["total_steps"] != plan["edits"] or run["dataset_subset"] != "tune-choice"
                or (run["method"], run["model"]) != _key(row)[:2]):
            raise ValueError(f"Unexpected tuning run for {_key(row)}")
    fields = ["method", "model", "setting", "value", "n", "rewrite", "paraphrase",
              "reasoning", "locality", "valid"]
    with (data_dir / "tuning_scores.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(scores)
    best = json.loads((src / "best.json").read_text())
    for row in best["configs"].values():
        del row["tuning_run"]
    for filename, values in [("plan.json", plan), ("best.json", best),
                             ("subset.json", json.loads((src / "subset.json").read_text()))]:
        (data_dir / filename).write_text(json.dumps(values, indent=1) + "\n")
    select(data_dir)


def select(data_dir):
    """Reapply gates, repeat the weighted ranking, and verify each chosen config."""
    plan = json.loads((data_dir / "plan.json").read_text())
    candidates = {_key(r): r for r in plan["runs"]}
    with (data_dir / "tuning_scores.csv").open(newline="") as file:
        scores = list(csv.DictReader(file))
    if (len(candidates) != len(plan["runs"]) or len(scores) != len(candidates)
            or {_key(s) for s in scores} != set(candidates)):
        raise ValueError("Each tuning candidate must have exactly one score")
    grouped, passing = defaultdict(list), defaultdict(list)
    for score in scores:
        row = candidates[_key(score)]
        group = row["method"], row["model"]
        grouped[group].append(row["config"])
        if int(score["n"]) != plan["edits"]:
            raise ValueError(f"Incomplete score for {_key(score)}")
        if all(float(score[k]) >= floor for k, floor in plan["gates"].items()):
            value = sum(float(score[k]) * weight for k, weight in plan["objective"].items())
            passing[group].append((round(value, 9), float(score["locality"]), row))

    best = json.loads((data_dir / "best.json").read_text())["configs"]
    winners = {}
    for group, rows in passing.items():
        objective, _, pick = max(rows, key=lambda x: x[:2])
        expected = best["|".join(group)]
        if objective != expected["objective"] or any(
                expected[k] != pick[k] for k in ("setting", "value", "config")):
            raise ValueError(f"Recomputed tuning winner disagrees with selected settings for {group}")
        winners[group] = pick["config"]
    if set(winners) != {(m, model) for m in EDITORS for model in MODELS}:
        raise ValueError("Missing or unexpected method/model combination")
    return grouped, winners, sum(map(len, passing.values()))


def _layers(values):
    if list(values) != list(range(values[0], values[-1] + 1)):
        raise ValueError("Non-contiguous layers cannot be shown as an interval")
    return str(values[0]) if len(values) == 1 else f"{values[0]}--{values[-1]}"


def _grid(configs, field):
    if field in ("layers", "midlayers"):
        values = sorted({tuple(c[field]) for c in configs})
        if "rank" in configs[0]:
            if len({v[0] for v in values}) != 1:
                raise ValueError("The first adapter layer varies within the search")
            return ", ".join(str(v[-1]) for v in values)
        return ", ".join(map(_layers, values))
    scale = {"lr": 1e4, "norm_constraint": 1e3}.get(field, 1)
    return ", ".join(f"{v * scale:g}" for v in sorted({c[field] for c in configs}))


def _candidates(grouped):
    headers = ["Hyperparameter", *MODELS.values()]
    fine, locate = [headers], [headers]
    for method in ("ft", "lora", "loco"):
        fine.append([EDITORS[method], "", "", ""])
        fields = [("lr", "Learning rate ($10^{-4}$)")]
        if method == "ft":
            fields.extend([("norm_constraint", "Norm limit ($10^{-3}$)"), ("layers", "Edit layer")])
        else:
            fields.extend([("rank", "Rank"), ("layers", "Final layer")])
        for key, label in fields + [("num_steps", "Steps")]:
            fine.append([label, *(_grid(grouped[method, model], key) for model in MODELS)])
    for method, title in [("rome", "ROME"), ("alphaedit", "AlphaEdit and LTI"), ("lti", "LTI only")]:
        locate.append([title, "", "", ""])
        if method == "lti":
            fields = [("nll_factor", "NLL factor"), ("midlayers", "Guidance layer")]
        else:
            fields = [("layers", "Edit layer" if method == "rome" else "Layer window"),
                      ("v_lr", "Value learning rate"), ("clamp_norm_factor", "Clamp factor")]
        for key, label in fields:
            values = [_grid(grouped[method, model], key) for model in MODELS]
            if method == "alphaedit" and values != [_grid(grouped["lti", model], key) for model in MODELS]:
                raise ValueError(f"LTI and AlphaEdit candidate grids differ for {key}")
            locate.append([label, *values])
    return fine, locate


def _fixed(grouped):
    rows = [["Editor", "Hyperparameter", "Value"]]
    adapters = ("lora", "loco")
    locate = ("rome", "alphaedit", "lti")
    for methods, key, name in [
        (("ft", "lora"), "weight_decay", "Weight decay"),
        (adapters, "lora_dropout", "Adapter dropout"),
        (adapters, "target_modules", "Target modules"),
        (adapters, "lora_alpha", "Adapter scaling"),
        (("loco",), "constraint", "Constraint"),
        (("loco",), "n_implications", "Number of implications"),
        (("loco",), "implication_max_new_tokens", "Maximum implication tokens"),
        (("loco",), "completion_weight", "Completion weight"),
        (locate, "kl_factor", "KL factor"),
        (locate, "v_weight_decay", "Value weight decay"),
        (("alphaedit", "lti"), "mom2_update_weight", "Second-moment update weight"),
        (("alphaedit",), "nullspace_threshold", "Null-space threshold"),
        (("lti",), "mid_kl_factor", "Intermediate KL factor"),
        (("lti",), "last_kl_factor", "Final KL factor"),
    ]:
        configs = [c for (m, _), items in grouped.items() if m in methods for c in items]
        values = [c[key] / c["rank"] if key == "lora_alpha" else c[key] for c in configs]
        v = values[0]
        if any(x != v for x in values):
            raise ValueError(f"Expected a fixed setting for {key} in {methods}")
        if key == "lora_alpha":
            value = rf"$\alpha = {v:g}r$"
        elif key == "target_modules":
            value = ", ".join(v).replace("_", r"\_")
        elif key == "constraint":
            value = v.capitalize()
        else:
            value = str(v) if key == "completion_weight" else f"{v:,g}"
        rows.append([", ".join(EDITORS[m] for m in methods), name, value])
    return rows


def tables(data_dir):
    """LaTeX-ready tables including their column headers."""
    grouped, winners, _ = select(data_dir)
    fine, locate = _candidates(grouped)
    ft = [["Editor", "Model", "Layers", "Learning rate", "Steps", "Rank", r"$\alpha$", "Norm constraint"]]
    le = [["Editor", "Model", "Layers", "Value LR", "Steps", "Clamp", "NLL factor", "Mid-layer"]]
    for method, editor in EDITORS.items():
        for model, label in MODELS.items():
            c = winners[method, model]
            row = [editor, label, _layers(c["layers"])]
            if "lr" in c:
                rate = "$" + f"{c['lr'] * 1e4:g}" + r" \times 10^{-4}$"
                ft.append(row + [rate, str(c["num_steps"]), str(c.get("rank", "---")),
                                 str(c.get("lora_alpha", "---")), str(c.get("norm_constraint", "---"))])
            else:
                le.append(row + [str(float(c["v_lr"])), str(c["v_num_grad_steps"]),
                                 str(c["clamp_norm_factor"]), str(c.get("nll_factor", "---")),
                                 _layers(c["midlayers"]) if "midlayers" in c else "---"])
    return {12: fine, 13: locate, 14: ft, 15: le, 16: _fixed(grouped)}
