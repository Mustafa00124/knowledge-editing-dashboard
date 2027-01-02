"""Additional checks of prose claims and sensitivity to the graded sample."""
import numpy as np

from . import analysis as a

# Alternative decisions for spot checks only. Preserve the source judgments.
# IDs refer to the frozen ledger, never to the ordering of a new grading run.
SENSITIVITY = {
    "NEW": [595, 1090, 1409, 2022, 2622, 11051, 17854, 18184, 18780],
    "OTHER": [17161],
    "UNCLEAR": [3, 1836, 10437, 14724, 14749, 15409],
}


def alternative(audit):
    for value, ids in SENSITIVITY.items():
        mask = audit.id.isin(ids)
        a.require(mask.sum() == len(ids), "Spot-check ledger IDs missing")
        audit.loc[mask, "label"] = value
    changed = audit.id.isin(sum(SENSITIVITY.values(), []))
    print(f"Sensitivity only: {changed.sum()} alternative judgments, {audit.uses[changed].sum()} uses.")


def gaps_report(x, label):
    g = a.paired(x)
    print(label)
    for (op, family), row in g["group"].sort_index(ascending=False).iterrows():
        sizes = [len(g["records"].loc[(op, family, group)]) for group in a.FAMILIES]
        print(f"  {op:9} {family:7} FT {row.FT:+6.2f}, LE {row.LE:+6.2f} pp "
              f"({sizes[0]}/{sizes[1]} eligible records)")


def diagnostics(x, held, current, earlier, scores):
    print("Direct and reasoning targets identical after punctuation and case normalization:")
    count = x.drop_duplicates(["rid", "arm", "mode"]).groupby(
        ["op", "family", "side", "mode"]).overlap.agg(["sum", "size"])
    print(count.to_string())
    gaps_report(x, "Full sample (Table 6)")
    gaps_report(held, "Excluding tuning records")
    gaps_report(x[~x.overlap], "Excluding arms with identical targets, conditional on remaining pairs")
    # Independently bootstrap the Table 6 exception by resampling eligible records.
    z = current["gaps"]["records"].loc[("revision", "concept", "LE")].to_numpy()
    draws = np.random.default_rng(71).choice(z, (20000, len(z))).mean(axis=1)
    lo, hi = np.percentile(draws, [2.5, 97.5])
    print(f"Concept revision LE: record bootstrap 95% interval [{lo:.2f}, {hi:.2f}] pp.")
    for name, run in [("Earlier", earlier), ("Current", current)]:
        v = run["methods"]
        ft = v.loc[["ft", "lora", "loco"]]
        le = v.drop(ft.index)
        print(name, "complete family separation on paraphrase, reasoning and locality:",
              bool((ft[list("PAC")].min() > le[list("PAC")].max()).all()
                   and (ft[list("NF")].max() < le[list("NF")].min()).all()))
    for op in a.OPERATIONS:
        f = current["family"].loc[op]
        print(f"{op} conditional FT advantage: {f.loc['FT','C']-f.loc['LE','C']:.4f} pp")
    print("All eight paired gap signs retained:",
          bool((current["gaps"]["group"] * earlier["gaps"]["group"] > 0).all().all()))
    print("Symmetry is highest among roles in every column:",
          bool(scores.iloc[4:].idxmax().eq("symmetry").all()))
    # Compare equal format weighting within a record to pooling eligible settings.
    k = ["op", "family", "group", "method", "model", "mode", "rid", "side"]
    s = x.groupby(k).A.mean().unstack().dropna().reset_index()
    s["gap"] = 100*(s.assertion-s.axiom)
    equal = s.groupby(["op", "family", "group", "rid", "mode"]).gap.mean()
    equal = equal.groupby(level=[0, 1, 2, 3]).mean().groupby(level=[0, 1, 2]).mean().unstack()
    print("Table 6 with available formats weighted equally within record:\n", equal.round(3))


def check_inputs(path):
    """Verify targets against the actual expansion screen and original revisions."""
    import csv
    import gzip
    import json
    from collections import Counter
    from zipfile import ZipFile
    with ZipFile(path / "core1-inputs.zip") as archive:
        base = json.loads(archive.read("datasets/SidReasoning1/records.json"))
        screened = json.loads(archive.read("results/main/dl_edit_paired/expansion_screen/core1_strict.json"))
    arms = {(r["id"], arm["key"]): arm for r in base for arm in r["interventions"]}
    counts = Counter()
    for r in screened:
        for arm in r["interventions"]:
            key = (r["id"], arm["key"])
            old = arms[key]["direct"]["options"]
            new = arm["direct"]["options"]
            counts["unchanged" if old == new else "order" if set(old) == set(new) else "text"] += 1
            arms[key] = arm
    print("Expansion MCQ menu changes:", dict(counts))
    with gzip.open(path / "screen.csv.gz", "rt", encoding="utf8", newline="") as file:
        rows = list(csv.DictReader(file))
    screen = {(r["record"], r["arm"], r["stage"], r["kind"], r["model"]) for r in rows}
    a.require(len(screen) == len(rows) == 2940 and all(
        r["state"] == "other" and r["target"] == arms[r["record"], r["arm"]]["direct"]["new_answer"]
        for r in rows), "Invalid expansion screening evidence")
    print("Screening: all 2,940 direct and paraphrase observations were valid non-targets.")
    for run in ("current", "earlier"):
        with gzip.open(path / (run + ".csv.gz"), "rt", encoding="utf8", newline="") as f:
            for r in csv.DictReader(f):
                arm = arms[r["rid"], r["arm"]]
                if r["kind"] in ("R", "pR"):
                    target = arm["open_reasoning_answer" if r["mode"] == "open" else "reasoning_answer"]
                elif r["kind"] in ("D", "P"):
                    q = arm["direct"]
                    target = (q["open"] if r["mode"] == "open" else q)["new_answer"]
                else:
                    continue
                a.require(target == r["target"], f"Unexpected target for {r['rid']} {r['arm']}")
    print("All direct, paraphrase and reasoning targets agree with the pinned inputs.")
