"""Assemble tables in manuscript order, independently of the validation reference."""
import re
from itertools import product, zip_longest
from pathlib import Path

from . import analysis as a
from . import tuning


def design(arms):
    n = len(arms)
    ax = arms.arm.eq("rule").sum()
    models, editors = len(tuning.MODELS), len(a.METHODS)
    settings = models * editors * 2
    return [
        ["Dimension", "DL-Edit"],
        ["Records", f"{arms.rid.nunique()} across {arms.topic.nunique()} topics"],
        ["Operations", "Revision and expansion"],
        ["Logical families", f"Concept and role ({len(a.SUBTYPES)} subtypes)"],
        ["Interventions", f"{n} ({n-ax} assertion, {ax} axiom edits)"],
        ["Models", "Llama-3.1-8B-Instruct, Qwen3-4B, SmolLM3-3B"],
        ["Fine-tuning", ", ".join(list(a.METHODS.values())[:3])],
        ["Locate-and-edit", ", ".join(list(a.METHODS.values())[3:])],
        ["Matched formats", "MCQ and open-ended"],
        ["Settings per edit", rf"$ {models} \times {editors} \times 2 = {settings}$"],
        ["Planned trials", rf"$ {n} \times {settings} = {n * settings:,}$"],
    ]


def performance(current, earlier):
    header = ["Direct", "Paraphrase", "Reasoning", "Conditional", "Near", "Far"]
    t = {5: [["Operation", "Method family", *header]],
         6: [["Operation", "Family", *a.FAMILIES.values()]],
         18: [["Editor", *header, "Overall locality"]],
         19: [["Operation", "Family", *a.METHODS.values()]]}
    for op in a.OPERATIONS:
        for group, name in a.FAMILIES.items():
            t[5].append([op.title(), name, *[f"{v:.1f}" for v in current["family"].loc[(op, group)]]])
        for family in ("concept", "role"):
            for n, key, cols in [(6, "group", a.FAMILIES), (19, "method", a.METHODS)]:
                values = current["gaps"][key].loc[(op, family)]
                t[n].append([op.title(), family.title(), *[f"{values[k]:+.1f}" for k in cols]])
    for name, result in [("Current", current), ("Earlier", earlier)]:
        t[18].append([name + " configuration"])
        for m, label in a.METHODS.items():
            if m in result["methods"].index:
                t[18].append([label] + [f"{v:.1f}" for v in result["methods"].loc[m]])
    return t


def dependencies(scores):
    t = {7: [["Subtype"] + ["Assertion", "Axiom"]*4],
         8: [["Family", "Operation", "Edit", "Concept", "Role", "Concept", "Role"]],
         9: [["Factor varied", "Held fixed", r"Spearman $\rho$"]]}
    ranks = scores.rank(ascending=False).astype(int)
    for name in a.SUBTYPES:
        label = "Role chain" if name == "chain" else name.title()
        t[7].append([label] + [f"{v:.1f} ({r})" for v, r in zip(scores.loc[name], ranks.loc[name])])
    values = a.spread(scores)
    for (group, op, side), row in zip(scores.columns, values):
        t[8].append([group, op.title(), side.title(), *[f"{v:.1f}" for v in row]])
    t[8].append(["Mean", "", "", *[f"{v:.1f}" for v in values.mean(axis=0)]])
    correlations = iter(a.correlations(scores))
    for label, fixed in [("Editor family", product(a.OPERATIONS, a.SIDES)),
                         ("Operation", product(a.FAMILIES, a.SIDES)),
                         ("Edit target", product(a.FAMILIES, a.OPERATIONS))]:
        for first, second in fixed:
            t[9].append([label, f"{first.capitalize() if first.islower() else first}, {second}",
                         f"{next(correlations):+.2f}"])
    return t


def regressions(current, earlier):
    v = current["variance"]
    t = {10: [["Across question types", "Fit", "Held out"]],
         11: [["Reasoning only", "Fit", "Gain", "Held out"]],
         17: [["Measure", "Earlier run", "Current run"]]}
    for label, (fit, cv) in zip(["Controls", "+ Question type", "+ Interactions"], v["10"]):
        t[10].append([label, f"{fit:.2f}", f"{cv:.2f}"])
    t[10].append(["Question type", "", "Residual variance share"])
    for label, share in zip(["Direct", "Paraphrase", "Reasoning", "Locality"], v["residual"]):
        t[10].append([label, "", rf"{share:.2f}\%"])
    names = ["Controls", "+ Concept vs. role", "+ Assertion vs. axiom", "+ Both independently",
             "+ Their interaction", "+ Broad DL interactions", "+ Subtype interactions"]
    for label, (fit, gain, cv) in zip(names, v["11"]):
        t[11].append([label, f"{fit:.2f}", f"{gain:+.2f}" if label != "Controls" else "---", f"{cv:.2f}"])
    measures = ["Fine-tuning reasoning advantage, revision (pp)",
                "Fine-tuning reasoning advantage, expansion (pp)",
                "Locate-and-edit assertion advantage, concept revision (pp)",
                "Ranking correlation in expansion, fine-tuning",
                "Ranking correlation in expansion, locate-and-edit",
                r"Reasoning share of residual variance (\%)",
                r"Full model $R^2$ gain over controls, in sample (pp)",
                r"Full model $R^2$ gain over controls, held out (pp)"]
    for i, (label, x, y) in enumerate(zip(measures, a.robustness(earlier), a.robustness(current))):
        digits = 1 if i < 3 else 2
        t[17].append([label, f"{x:.{digits}f}", f"{y:.{digits}f}"])
    return t


def build(path, current, earlier, scores):
    return {4: design(a.metadata(path)), **performance(current, earlier), **dependencies(scores),
            **regressions(current, earlier), **tuning.tables(path)}


def compare(tables):
    """Compare numeric tokens after formatting. Never use the reference to populate a table."""
    expected = {}
    for line in Path(__file__).with_name("paper.txt").read_text().splitlines():
        if line.startswith("["):
            values = expected[int(line.strip("[]"))] = []
        elif not line.startswith("#"):
            values.extend(line.split())
    differences = []
    for n in sorted(expected):
        actual = []
        for i, row in enumerate(tables[n][1:], 1):
            if n == 4 and row[0] == "Models":
                continue
            for j, cell in enumerate(row[1:], 1):
                normalized = cell.replace("--", " ").replace(",", "")
                label, column = row[0], tables[n][0][j]
                if n in (5, 6, 19):
                    label += " " + row[1]
                elif n == 7:
                    column = ["FT revision", "FT expansion", "LE revision", "LE expansion"][(j-1)//2] + " " + column
                elif n == 10 and i >= 5:
                    column = "Residual variance share"
                elif n == 18:
                    label = ("Current " if i < 8 else "Earlier ") + label
                for value in re.findall(r"[+-]?\d+(?:\.\d+)?", normalized):
                    actual.append((value, label, column))
        bad = 0
        for ref, entry in zip_longest(expected[n], actual):
            val, label, col = entry or (None, "?", "?")
            if ref != val:
                differences.append((n, label, col, ref, val))
                bad += 1
        print(f"Table {n:2}: {len(expected[n])} numeric entries, {bad} differences")
    return differences
