"""DL-Edit, matched no-hint runs. Trial scores are proportions. Reported scores are percentages."""
import gzip
import json
from itertools import combinations
from zipfile import ZipFile

import numpy as np
import pandas as pd

from . import tuning, variance

METHODS = tuning.EDITORS
FAMILIES = {"FT": "Fine-tuning", "LE": "Locate-and-edit"}
OPERATIONS = ["revision", "expansion"]
SIDES = ["assertion", "axiom"]
SUBTYPES = "subsumption equivalence existential universal subproperty inverse symmetry chain".split()
METRICS = list("DPACNF")
INDEX = ["method", "model", "rid", "arm", "mode"]


def require(value, message):
    if not value:
        raise ValueError(message)


def metadata(path):
    with ZipFile(path / "core1-inputs.zip") as z:
        records = json.loads(z.read("datasets/SidReasoning1/records.json"))
    arms = pd.DataFrame([
        (r["id"], r["pair"], r["topic"], r["family"], r["type"], r["operation"], a["key"])
        for r in records for a in r["interventions"]
    ], columns="rid pair topic family sub op arm".split())
    counts = arms.groupby("rid").size().value_counts().to_dict()
    require(counts == {2: 110, 3: 90} and arms.arm.eq("rule").sum() == 200,
            "Unexpected intervention counts")
    scenarios = arms.drop_duplicates("pair")
    require(scenarios.groupby(["topic", "family"]).size().eq(5).all()
            and len(scenarios) == 100 and scenarios.topic.nunique() == 10,
            "Unexpected topic balance")
    require(arms.family.eq("concept").equals(arms["sub"].isin(SUBTYPES[:4])),
            "Inconsistent subtype")
    return arms


def adjudicate(rows, path, sensitivity):
    with gzip.open(path / "review.jsonl.gz", "rt") as stream:
        audit = pd.DataFrame([{k: r[k] for k in ("id", "key", "raw", "label", "uses")}
                              for r in map(json.loads, stream)]).set_index("key", verify_integrity=True)
    used = rows.key.ne("")
    keys = rows.loc[used, "key"]
    require(keys.value_counts().reindex(audit.index).eq(audit.uses).all()
            and keys.map(audit.raw).eq(rows.loc[used, "label"]).all(),
            "Judgment ledger does not match response keys or initial labels")
    changes = audit.raw.ne(audit.label)
    print(f"Semantic review: {changes.sum():,} of {len(audit):,} judgments changed, "
          f"covering {audit.loc[changes, 'uses'].sum():,} response instances.")
    if sensitivity:
        from .audit import alternative
        alternative(audit)
    rows.loc[used, "label"] = keys.map(audit.label)


def score(rows):
    """Score from categorical grades, excluding unclear and pre-solved reasoning."""
    x = rows.pivot(index=INDEX, columns="kind", values="label").reset_index()
    require(set(x.columns) == set(INDEX + list("DPRNF") + ["pR"])
            and not x.isna().any().any(), "Missing probes")
    for k in ["D", "P", "R", "pR", "N", "F"]:
        options = ["SAME", "DIFFERENT"] if k in ("N", "F") else ["NEW", "NONE", "ORIGINAL", "OTHER"]
        require(x[k].isin(options + ["UNCLEAR", "EMPTY"]).all(), f"Unexpected grade in {k}")
        if k != "pR":
            x[k] = x[k].eq(options[0]).astype(float).where(x[k].ne("UNCLEAR"))
    x["A"] = x.R.where(~x.pR.isin(["NEW", "UNCLEAR"]))
    x["C"] = x.A.where(x.D.eq(1) & x.P.eq(1) &
                       (x.rid.str.endswith("-expansion") | x.pR.eq("ORIGINAL")))
    return x


def load(path, name, arms, sensitivity=False):
    rows = pd.read_csv(path / (name + ".csv.gz"), keep_default_na=False,
                       usecols=INDEX + ["label", "kind", "key", "target"])
    if name == "current":
        adjudicate(rows, path, sensitivity)
    targets = rows[rows.kind.isin(["D", "R"])].pivot(index=INDEX, columns="kind", values="target")

    def normalize(col):
        return col.str.casefold().str.findall(r"\w+").str.join(" ")

    overlap = normalize(targets.D).eq(normalize(targets.R)).rename("overlap")
    x = score(rows).join(overlap, on=INDEX).merge(arms, on=["rid", "arm"], how="left", validate="m:1")
    methods = set(METHODS) - ({"lti"} if name == "earlier" else set())
    require(x.op.notna().all() and set(x.method) == methods and set(x["mode"]) == {"open", "choice"}
            and set(x.model) == set(tuning.MODELS) and len(x) == len(arms)*6*len(methods)
            and x.groupby(["method", "model", "mode"]).size().eq(len(arms)).all(),
            "Incomplete experimental design")
    x["mode"] = x["mode"].map({"choice": "cc", "open": "oo"})
    x["group"] = np.where(x.method.isin(["ft", "lora", "loco"]), "FT", "LE")
    x["side"] = np.where(x.arm.eq("rule"), "axiom", "assertion")
    require(x.groupby(["rid", "arm", "mode"]).overlap.nunique().eq(1).all(),
            "Targets differ between editors or models")
    print(f"{name}: {len(x):,} interventions × settings, {x.A.count():,} eligible "
          f"reasoning scores, {x.C.count():,} conditional.")
    return x


def averages(x, factors, metrics):
    # One vote per arm within a model, then model, record and matched format.
    keys = factors + ["mode", "rid", "model"]
    values = x.groupby(keys)[metrics].mean()
    for _ in range(3):
        keys = keys[:-1]
        values = values.groupby(level=keys).mean()
    return values * 100


def paired(x):
    # Keep only matched settings that have at least one eligible assertion AND
    # the corresponding axiom. Then average settings inside each record.
    keys = ["op", "family", "group", "method", "model", "mode", "rid", "side"]
    s = x.groupby(keys).A.mean().unstack().dropna().reset_index()
    s["gap"] = 100 * (s.assertion - s.axiom)
    result = {}
    for key in ("group", "method"):
        g = s.groupby(["op", "family", key, "rid"]).gap.mean()
        result[key] = g.groupby(level=[0, 1, 2]).mean().unstack()
        if key == "group":
            result["records"] = g
    return result


def subtypes(x, merge_chains):
    x = x.copy()
    if merge_chains:
        x["sub"] = x["sub"].replace({"transitivity": "chain"})
    cols = ["group", "op", "side"]
    values = averages(x, ["sub"] + cols + ["method"], ["A"])
    mean = values.groupby(level=["sub"] + cols).A.mean()
    order = pd.MultiIndex.from_product([list(FAMILIES), OPERATIONS, SIDES], names=cols)
    return mean.unstack(cols).reindex(columns=order, index=SUBTYPES + ([] if merge_chains else ["transitivity"]))


def spread(scores):
    def stats(a):
        return np.mean([abs(i-j) for i, j in combinations(a, 2)]), max(a)-min(a)
    return np.array([[v for pair in zip(stats(a[:4]), stats(a[4:])) for v in pair]
                     for a in scores.to_numpy().T])


def correlations(scores):
    r = scores.rank().corr().to_numpy()
    # Columns ordered by editor family, operation and edit side (binary factors).
    return [r[i, i + step] for step in (4, 2, 1) for i in range(8) if not i & step]


def analyze(x):
    values = averages(x, ["op", "group", "method"], METRICS)
    family = values.groupby(level=["op", "group"]).mean()
    methods = values.groupby(level="method").mean()
    methods["L"] = (methods.N + methods.F) / 2
    return dict(family=family, methods=methods, gaps=paired(x),
                scores=subtypes(x, False), variance=variance.analyze(x))


def robustness(result):
    f = result["family"]
    ranks = correlations(result["scores"])
    return [*(f.loc[(op, "FT"), "A"] - f.loc[(op, "LE"), "A"] for op in OPERATIONS),
            result["gaps"]["group"].loc[("revision", "concept"), "LE"],
            ranks[9], ranks[11], *result["variance"]["17"]]


def compute(path, sensitivity=False, audit=False):
    arms = metadata(path)
    tune = json.loads((path / "subset.json").read_bytes())["records"]
    x = load(path, "current", arms, sensitivity)
    old = load(path, "earlier", arms)
    current, earlier = analyze(x), analyze(old)
    held = x[~x.rid.isin(tune)]
    require(held.rid.nunique() == 182 and len(held) == 448*36, "Tuning split mismatch")
    ranks = correlations(subtypes(held, False))
    between = current["scores"].rank().corrwith(earlier["scores"].rank())
    print(f"Nine subtypes: across-run rank correlations {between.min():.4f} to {between.max():.4f}. "
          f"Held-out expansion correlations {ranks[9]:.4f}, {ranks[11]:.4f}.")
    scores = subtypes(x, True)
    if audit:
        from .audit import diagnostics
        diagnostics(x, held, current, earlier, scores)
    return current, earlier, scores
