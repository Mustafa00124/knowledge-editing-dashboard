"""Weighted variance analysis for DL-Edit Tables 10, 11, and 17.

Inputs are intervention-level scores. The validation unit is a scenario, i.e.
both its revision and expansion. The reported predictive R² pools held-out
errors across scenarios against the same weighted total variance as the fit.
"""
import numpy as np
import pandas as pd


def _observations(trials):
    x = trials.loc[trials["mode"].isin(["cc", "oo"]) & trials["group"].isin(["FT", "LE"])].copy()
    keys = ["op", "group", "rid", "pair", "family", "sub", "side", "topic", "model", "mode"]
    records = x[["pair", "rid", "op", "topic", "family", "sub"]].drop_duplicates()
    if (records["rid"].duplicated().any() or records.duplicated(["pair", "op"]).any()
            or not records.groupby("pair")["op"].nunique().eq(2).all()
            or records[["pair", "topic", "family", "sub"]].drop_duplicates()["pair"].duplicated().any()):
        raise ValueError("Expected one revision and one expansion with matching metadata per scenario")
    if set(records["op"]) != {"revision", "expansion"} or records["sub"].nunique() != 9:
        raise ValueError("Variance analysis requires both operations and all nine original subtypes")

    # Locality is defined on interventions for which BOTH probes are scored.
    # Reduce multiple assertion arms first, then average editors within family.
    x["L"] = (x["N"] + x["F"]) / 2
    means = x.groupby(keys + ["method"])[["D", "P", "A", "L"]].mean()
    means = means.groupby(level=keys).mean()
    obs = means.reset_index().melt(id_vars=keys, var_name="kind", value_name="y")
    obs = obs.dropna(subset=["y"]).reset_index(drop=True)

    # Each question type × operation × editor family has equal mass.
    # Within it, each eligible record × edit side has equal mass, divided
    # over observed model × format cells. Keep these weights fixed across folds.
    strata = ["kind", "op", "group"]
    obs["weight"] = 1 / obs.groupby(strata + ["rid", "side"])["y"].transform("size")
    obs["weight"] /= obs.groupby(strata)["weight"].transform("sum")
    return obs


def _regressions(obs, specifications):
    """Fit weighted categorical models, with each tuple a complete interaction."""
    y = obs["y"].to_numpy()
    w = (obs["weight"] / obs["weight"].sum()).to_numpy()
    total = w @ (y - w @ y) ** 2
    folds = list(obs.groupby("pair").indices.values())
    if total <= 0:
        raise ValueError("R² is undefined for constant outcomes")

    def indicators(columns):
        # One reference category per term, plus a shared intercept.
        codes = obs.groupby(list(columns)).ngroup()
        return pd.get_dummies(codes, drop_first=True, dtype=float).to_numpy()

    controls = [np.ones(len(y)), indicators(("topic",)), indicators(("model",)), indicators(("mode",))]
    for spec in specifications:
        design = np.column_stack(controls + [indicators(term) for term in spec])
        weighted = design.T * w
        gram = weighted @ design
        rhs = weighted @ y
        predicted = design @ np.linalg.solve(gram, rhs)

        # Subtract each entire scenario's contributions to the normal equations.
        # This gives the same coefficients as refitting on all other scenarios.
        held_out = np.empty_like(y)
        for test in folds:
            xt = design[test]
            wt = weighted[:, test]
            beta = np.linalg.solve(gram - wt @ xt, rhs - wt @ y[test])
            held_out[test] = xt @ beta

        errors = w * (y - predicted) ** 2
        fit = 100 * (1 - errors.sum() / total)
        cv = 100 * (1 - w @ (y - held_out) ** 2 / total)
        shares = [100 * errors[obs["kind"].to_numpy() == k].sum() / errors.sum()
                  for k in ("D", "P", "A", "L")]
        yield fit, cv, shares


def analyze(trials):
    """Return unrounded percentage values in paper order for one configuration."""
    data = _observations(trials)
    base = ("op", "group")
    all_models = [
        [base],
        [base, ("kind",)],
        [base + ("kind",)],
    ]
    reasoning_models = [
        [base],
        [base, ("family",)],
        [base, ("side",)],
        [base, ("family",), ("side",)],
        [base, ("family", "side")],
        [base + ("family", "side")],
        [base + ("sub", "side")],
    ]
    overall = list(_regressions(data, all_models))
    reasoning = list(_regressions(data[data["kind"] == "A"], reasoning_models))
    shares = overall[-1][2]
    fit0, cv0, _ = reasoning[0]
    return {
        "10": [(fit, cv) for fit, cv, _ in overall],
        "residual": shares,
        "11": [(fit, fit - fit0, cv) for fit, cv, _ in reasoning],
        "17": [shares[2], reasoning[-1][0] - fit0, reasoning[-1][1] - cv0],
    }
