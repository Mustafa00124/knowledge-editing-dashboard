"""Cross-factor and paired-record diagnostics for the Results headlines.

These are associations in the observed experiment, not causal explanations.
Repeated method/model observations are kept together when resampling a fact.
The validation configuration cloud is a separate, explicitly labelled dataset.
"""
import csv
import itertools
import json
from collections import defaultdict
from contextlib import nullcontext

import numpy as np

import config
import results_headlines as RH
import sigcache

try:
    from threadpoolctl import threadpool_limits
except ImportError:
    threadpool_limits = None
try:
    from scipy.stats import chi2 as _chi2, f as _f
except ImportError:  # no significance tests, nothing is faded
    _chi2 = _f = None

FACTORS = ("method", "model", "kind", "topic", "operation")
FACTOR_NAMES = ("Method", "Model", "Knowledge form", "Topic", "Operation")
COMMON = ("direct", "paraphrase", "contextual", "cross_lingual")
# Score names inside sentences.
NAME = {"direct": "direct", "retraction": "retraction", "surface": "surface invariance", "invariance": "invariance",
        "reasoning": "reasoning", "portability": "portability"}
DOCS = config.PROJECT_ROOT / "docs" / "hparam_tuning_v3"


def units(rows):
    """One row per method × model × edited record; no missing score becomes zero."""
    import headline_cards as H
    grouped = {}
    for r in rows:
        key = (r["method"], r["model"], r["record"])
        if key not in grouped:
            grouped[key] = ({k: r[k] for k in (*FACTORS, "record")}, defaultdict(list))
        _, scores = grouped[key]
        if r["score"] is None:
            continue
        for p, bit in H.LEAF_BIT.items():
            if r["bits"] & RH.BIT[bit]:
                scores[p].append(r["score"])
        if r["qtype"] == "functional":
            scores["retraction"].append(r["score"])
        if r["qtype"] in RH.REASONED and r["determinacy"] == "determinate":
            scores["derived"].append(r["score"])
            if r.get("family") in ("concept", "relational", "premise"):
                scores[r["family"]].append(r["score"])
        if r["bits"] & RH.BIT["portability"]:
            scores["portability"].append(r["score"])
    out = []
    for meta, scores in grouped.values():
        row = {**meta, **{p: 100 * float(np.mean(v)) for p, v in scores.items()}}
        for name, parts in (("invariance", ("paraphrase", "contextual", "cross_lingual", "retraction")),
                            ("surface", ("paraphrase", "contextual", "cross_lingual")),
                            ("reasoning", ("propositional", "concept", "relational", "premise"))):
            got = [row[p] for p in parts if p in row]
            if got:
                row[name] = float(np.mean(got))
        if all(p in row for p in COMMON):
            row["common"] = float(np.mean([row[p] for p in COMMON]))
        out.append(row)
    return out


def cluster_weights(rows, draws=400, universe=None):
    records = sorted(universe if universe is not None else {r["record"] for r in rows})
    if not records:
        return np.zeros((draws, 0))
    ix = {r: i for i, r in enumerate(records)}
    W = np.random.default_rng(0).multinomial(len(records), np.full(len(records), 1 / len(records)), draws)
    return W[:, [ix[r["record"]] for r in rows]]


def mean_stat(rows, key, universe=None):
    import headline_cards as H
    rows = [r for r in rows if key in r and np.isfinite(r[key])]
    if not rows:
        return None
    y = np.array([r[key] for r in rows])
    W = cluster_weights(rows, universe=universe)
    den = W.sum(axis=1)
    boot = np.divide(W @ y, den, out=np.full(len(W), y.mean()), where=den > 0)
    stat = H.Stat(float(y.mean()), boot, len(rows))
    if len({r["record"] for r in rows}) < 10:
        stat.lo = stat.hi = None
    return stat


def design(rows, factors=FACTORS):
    blocks = {}
    for key in factors:
        levels = sorted({r[key] for r in rows})
        blocks[key] = np.array([[float(r[key] == v) for v in levels[1:]] for r in rows]).reshape(len(rows), -1)
    return blocks


def matrix(blocks, omit=None, pair=None):
    n = len(next(iter(blocks.values())))
    parts = [np.ones((n, 1)), *[v for k, v in blocks.items() if k != omit]]
    if pair:
        a, b = [blocks[k] for k in pair]
        parts.append((a[:, :, None] * b[:, None, :]).reshape(n, a.shape[1] * b.shape[1]))
    return np.column_stack(parts)


def fold_ids(rows):
    """All observations of a record share a fold, including across models."""
    records = sorted({r["record"] for r in rows})
    rng = np.random.default_rng(17)
    rng.shuffle(records)
    lookup = {r: i % 5 for i, r in enumerate(records)}
    return np.array([lookup[r["record"]] for r in rows])


def cv_error(X, y, folds):
    if len(set(folds)) < 2:
        return None
    error = 0.0
    for f in sorted(set(folds)):
        train, test = folds != f, folds == f
        # Tiny ridge stabilizes categorical designs with an absent training cell.
        gram = X[train].T @ X[train] + np.eye(X.shape[1]) * 1e-6
        coef = np.linalg.solve(gram, X[train].T @ y[train])
        error += float(np.sum((y[test] - X[test] @ coef) ** 2))
    return error


def factor_analysis(rows, outcome="common"):
    """Held-record prediction gains, on one common outcome and cohort."""
    use = [r for r in rows if outcome in r]
    if len({r["record"] for r in use}) < 10:
        return None
    blocks, folds = design(use), fold_ids(use)
    y = np.array([r[outcome] for r in use])
    total = float(np.sum((y - y.mean()) ** 2))
    if total < 1e-8:
        return None
    base = cv_error(matrix(blocks), y, folds)
    main = {k: 100 * (cv_error(matrix(blocks, omit=k), y, folds) - base) / total for k in FACTORS}
    pairs = {p: 100 * (base - cv_error(matrix(blocks, pair=p), y, folds)) / total
             for p in itertools.combinations(FACTORS, 2)}
    # All pairs together answer how pervasive non-additivity is overall.
    X = matrix(blocks)
    additions = [matrix(blocks, pair=p)[:, X.shape[1]:] for p in pairs]
    combined = cv_error(np.column_stack([X, *additions]), y, folds)
    return {"main": main, "pairs": pairs, "base_r2": 100 * (1 - base / total),
            "pair_r2": 100 * (1 - combined / total), "n": len(use),
            "records": len({r["record"] for r in use})}


def _record_stats(X, y, rec, R):
    """Per-record X'X, X'y, y'y: a record-weighted fit is then a weighted sum."""
    p = X.shape[1]
    G, b, s = np.zeros((R, p, p)), np.zeros((R, p)), np.zeros(R)
    order = np.argsort(rec, kind="stable")
    bounds = np.searchsorted(rec[order], np.arange(R + 1))
    for r in range(R):
        ix = order[bounds[r]:bounds[r + 1]]
        Xr, yr = X[ix], y[ix]
        G[r], b[r], s[r] = Xr.T @ Xr, Xr.T @ yr, yr @ yr
    return G, b, s


def _sse(Gw, bw, sw, cols):
    """Residual sum of squares of a least-squares fit on columns cols, per weight row."""
    g = Gw[:, cols][:, :, cols] + np.eye(len(cols)) * 1e-6
    coef = np.linalg.solve(g, bw[:, cols][..., None])[..., 0]
    return sw - np.einsum("dp,dp->d", bw[:, cols], coef)


def _wald_p(X, y, rec, cols, test):
    """Record-clustered Wald test that the coefficients in test (positions within
    cols) are all zero. Repeated method/model answers on one fact are one cluster."""
    if _chi2 is None or not len(test):
        return None
    Xc = X[:, cols]
    pinv = np.linalg.pinv(Xc.T @ Xc)
    coef = pinv @ (Xc.T @ y)
    score = Xc * (y - Xc @ coef)[:, None]
    R = int(rec.max()) + 1
    per = np.zeros((R, len(cols)))
    np.add.at(per, rec, score)
    V = pinv @ (per.T @ per) @ pinv * R / max(R - 1, 1)
    Vt, bt = V[np.ix_(test, test)], coef[test]
    rank = np.linalg.matrix_rank(Vt)
    if rank == 0:
        return None
    return float(_chi2.sf(bt @ np.linalg.pinv(Vt) @ bt, rank))


def variance_shares(rows, outcome, draws=400):
    """Share of the outcome's variation each factor, pair of factors and fact
    accounts for, in percent, with a bootstrap over facts and a significance test.

    Factor k (Type II): SSE(all main effects but k) - SSE(all main effects).
    Pair a x b: SSE(main effects) - SSE(main effects + a x b).
    Fact: SSE(main effects) - SSE(method + model + one level per fact); topic,
    form and operation are fixed by the fact, so this is the variation between
    facts that those three leave unexplained. All over the total sum of squares.
    Shares are of total variation, so a factor's share does not depend on
    the others' unexplained noise."""
    use = [r for r in rows if outcome in r and np.isfinite(r[outcome])]
    records = sorted({r["record"] for r in use})
    R = len(records)
    if R < 10:
        return None
    lookup = {k: i for i, k in enumerate(records)}
    rec = np.array([lookup[r["record"]] for r in use])
    y = np.array([r[outcome] for r in use])
    if float(np.var(y)) < 1e-8:
        return None
    blocks = design(use)
    span, at = {}, 1
    for k in FACTORS:
        span[k] = list(range(at, at + blocks[k].shape[1]))
        at += blocks[k].shape[1]
    main_cols = list(range(at))
    rng = np.random.default_rng(0)
    W = np.vstack([np.ones(R), rng.multinomial(R, np.full(R, 1 / R), draws)])

    Xm = matrix(blocks)
    G, b, s = _record_stats(Xm, y, rec, R)
    Gw, bw, sw = np.tensordot(W, G, 1), W @ b, W @ s
    total = sw - bw[:, 0] ** 2 / Gw[:, 0, 0]
    base = _sse(Gw, bw, sw, main_cols)

    def stat(gain, p):
        share = 100 * gain / total
        return {"v": float(share[0]), "lo": float(np.percentile(share[1:], 2.5)),
                "hi": float(np.percentile(share[1:], 97.5)), "p": p}

    main = {k: stat(_sse(Gw, bw, sw, [c for c in main_cols if c not in span[k]]) - base,
                    _wald_p(Xm, y, rec, main_cols, span[k])) for k in FACTORS}
    pairs = {}
    for pair in itertools.combinations(FACTORS, 2):
        Xp = matrix(blocks, pair=pair)
        Xp = Xp[:, main_cols + [c for c in range(at, Xp.shape[1]) if Xp[:, c].any()]]
        Gp, bp, sp = _record_stats(Xp, y, rec, R)
        full = _sse(np.tensordot(W, Gp, 1), W @ bp, W @ sp, list(range(Xp.shape[1])))
        pairs[pair] = stat(base - full, _wald_p(Xp, y, rec, list(range(Xp.shape[1])),
                                                list(range(at, Xp.shape[1]))))
    # The fact: method + model fitted within facts (Frisch-Waugh), whose record
    # means absorb topic, form, operation and everything else about the fact.
    within = np.column_stack([blocks["method"], blocks["model"]])
    counts = np.bincount(rec, minlength=R)
    demean = lambda a: a - (np.stack([np.bincount(rec, a[:, j], R) for j in range(a.shape[1])], 1) / counts[:, None])[rec]
    Xd, yd = demean(within), demean(y[:, None])[:, 0]
    Gd, bd, sd = _record_stats(Xd, yd, rec, R)
    inside = _sse(np.tensordot(W, Gd, 1), W @ bd, W @ sd, list(range(Xd.shape[1])))
    p_fact = None
    if _f is not None:
        # Between-fact variation beyond topic, form and operation, against the
        # variation of one fact's answers across methods and models.
        df1 = R - 1 - sum(blocks[k].shape[1] for k in ("kind", "topic", "operation"))
        df2 = len(use) - R - within.shape[1]
        if df1 > 0 and df2 > 0 and inside[0] > 0:
            p_fact = float(_f.sf(((base[0] - inside[0]) / df1) / (inside[0] / df2), df1, df2))
    fact = stat(base - inside, p_fact)
    return {"main": main, "pairs": pairs, "fact": fact, "explained": 100 * float(1 - base[0] / total[0]),
            "n": len(use), "records": R}


SIG = 0.05
OUTCOMES = (("common", "Direct + surface transfer"), ("derived", "Derived reasoning"), ("locality", "Locality"))


def _sig(st):
    return st["p"] is not None and st["p"] < SIG


def _p(st):
    if st["p"] is None:
        return "no test"
    return "p < 0.001" if st["p"] < 0.001 else f"p = {st['p']:.3f}"


def factor_cards(rows):
    import headline_cards as H
    results = [(key, label, variance_shares(rows, key)) for key, label in OUTCOMES]
    results = [(key, label, res) for key, label, res in results if res is not None]
    how = ("All edit operations. Three outcomes, analysed separately: the equal mean of direct, paraphrase, "
           "contextual and cross-lingual (records with all four); the pass rate on determinate derived questions; "
           "and locality. Propositional and retraction questions are left out of the first because rules or "
           "expansion lack them. One observation is one fact (record) under one method and model. A factor's share "
           "is the part of the outcome's total variation that only it accounts for, given the other four (a Type II "
           "sum of squares over the total), so shares do not add up to 100: variation that two factors explain "
           "together counts for neither. Which fact is the variation between facts that their topic, form and "
           "operation leave unexplained. Whiskers: 95% intervals from 400 resamples of whole facts. A share cannot "
           "be negative, so its interval never reaches zero; whether a factor matters at all is a separate test. "
           "Faded: not significant at 5%, by a Wald test of the factor's coefficients with standard errors clustered "
           "by fact (the many answers on one fact are not independent), or for which fact an F-test of differences "
           "between facts against the spread of one fact's answers across methods and models. These describe this "
           "experiment; whether they predict new facts is the next question.")
    if not results:
        return [H.card("factors", "Which factors explain editing success?",
                       "Too few facts, or no variation in the outcome, to compare factors under this filter.", how)]
    names = dict(zip(FACTORS, FACTOR_NAMES))
    names["fact"] = "Which fact"
    keys = list(FACTORS) + ["fact"]
    get = lambda res, k: res["fact"] if k == "fact" else res["main"][k]
    chart = H.bars_chart([(names[k], [H._D(get(res, k)["v"], get(res, k)["lo"], get(res, k)["hi"])
                                     for _, _, res in results]) for k in keys],
                        [label for _, label, _ in results], unit="%",
                        domain=(0, max(10, 5 * np.ceil(max(get(res, k)["hi"] for _, _, res in results for k in keys) / 5))))
    for row, k in zip(chart["rows"], keys):
        row["faint"] = [not _sig(get(res, k)) for _, _, res in results]
    chart["note"] = "Share of each outcome's variation only this factor accounts for. Faded: not significant at 5%."
    summaries, coverages = [], []
    for key, label, res in results:
        ranked = sorted(FACTORS, key=lambda k: -res["main"][k]["v"])
        top = ranked[0]
        weak = [names[k].lower() for k in FACTORS if not _sig(res["main"][k])]
        line = (f"{label}: {names[top].lower()} {res['main'][top]['v']:.0f}%, then {names[ranked[1]].lower()} "
                f"{res['main'][ranked[1]]['v']:.0f}%; the fact itself {res['fact']['v']:.0f}%")
        if weak:
            line += f" ({' and '.join(weak)} not significant)"
        summaries.append(line)
        coverages.append(f"{label}: {res['records']} facts, {res['n']:,} fact × method × model observations, "
                         f"main effects explain {res['explained']:.0f}%")
    tops = [(label, max(FACTORS, key=lambda k: res["main"][k]["v"])) for _, label, res in results]
    main_top = max(set(t for _, t in tops), key=[t for _, t in tops].count)
    second = max((k for k in FACTORS if k != main_top),
                 key=lambda k: np.mean([res["main"][k]["v"] for _, _, res in results]))
    others = [f"{names[t].lower()} for {label.lower()}" for label, t in tops if t != main_top]
    verdict = (f"{names[main_top]} matters most" + (f", {_and(others)}" if others else f", then {names[second].lower()}"))
    a = H.card("factors", "Which factors explain editing success?", "; ".join(summaries) +
               ". Shares are of each outcome's total variation; a large share for the fact means facts differ in "
               "ways their topic, form and operation do not capture.", how + " Coverage: " + "; ".join(coverages) + ".",
               chart, verdict=verdict)

    heatmaps, inter, biggest = [], [], (0, None)
    for key, label, res in results:
        pairs = res["pairs"]
        cell = lambda a, b: None if a == b else pairs.get((a, b), pairs.get((b, a)))
        vals = [[None if cell(a, b) is None else cell(a, b)["v"] for b in FACTORS] for a in FACTORS]
        faint = [[False if cell(a, b) is None else not _sig(cell(a, b)) for b in FACTORS] for a in FACTORS]
        details = [[None if cell(a, b) is None else
                    f"{cell(a, b)['v']:.1f}% of the variation (95% interval {cell(a, b)['lo']:.1f} to "
                    f"{cell(a, b)['hi']:.1f}), {_p(cell(a, b))}; {res['records']} facts, {res['n']:,} observations"
                    for b in FACTORS] for a in FACTORS]
        top = max(pairs.values(), key=lambda st: st["v"])["v"]
        heat = H.grid_chart("Factor", "Factor", list(FACTOR_NAMES), list(FACTOR_NAMES), vals, best=None,
                            unit=" pts", scale=(0, max(1, top)),
                            key="Extra share of variation (%)")
        heat.update(title=label, faint=faint, details=details,
                    details_hint="Select a cell for its interval, test and sample size. Greyed: not significant at 5%.",
                    note="Extra share when the pair's interaction is added to all main effects.")
        heatmaps.append(heat)
        sig = sorted([(st["v"], pr) for pr, st in pairs.items() if _sig(st)], reverse=True)
        if sig and sig[0][0] > biggest[0]:
            biggest = sig[0]
        if sig:
            listed = ", ".join(f"{names[a].lower()} × {names[b].lower()} {v:.1f}%" for v, (a, b) in sig[:3])
            inter.append(f"{label}: {len(sig)} of {len(pairs)} pairs significant, largest {listed}")
        else:
            inter.append(f"{label}: no pair significant")
    b = H.card("interactions", "Do factors interact, beyond their separate effects?",
               "; ".join(inter) + ". An interaction means a factor's effect depends on the other one, for example a "
               "method that suits some models more than others.",
               "Same outcomes and observations as the previous question. A pair's share is the extra part of the "
               "total variation explained when that pair's interaction is added to all five main effects. Greyed "
               "cells are not significant at 5% (Wald test, standard errors clustered by fact); select a cell for "
               "its 95% interval from 400 resamples of facts.", {"type": "panels", "charts": heatmaps},
               verdict="No clear evidence" if biggest[1] is None else
               (f"Yes, {names[biggest[1][0]].lower()} × {names[biggest[1][1]].lower()} most" if biggest[0] >= 5 else
                "A little, beyond the main effects"))
    return [a, b, heldout_card(rows, results)]


def _link_word(r):
    """Size of a correlation, |r|, in words."""
    return "Barely" if r < 0.1 else "Weakly" if r < 0.3 else "Moderately" if r < 0.5 else "Strongly"


def _and(words):
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]


def heldout_card(rows, shares):
    """Shares are fitted and judged on the same facts; this asks whether each
    factor still helps predict facts it never saw."""
    import headline_cards as H
    names = dict(zip(FACTORS, FACTOR_NAMES))
    panels, lines, lost_all, kept = [], [], set(), []
    for key, label, res in shares:
        cv = factor_analysis(rows, key)
        if cv is None:
            continue
        rows_ = [(names[k], [H._D(res["main"][k]["v"], res["main"][k]["v"], res["main"][k]["v"]),
                             H._D(cv["main"][k], cv["main"][k], cv["main"][k])]) for k in FACTORS]
        lo = min(-2, min(cv["main"].values()) - 1)
        hi = max(5, max(max(res["main"][k]["v"], cv["main"][k]) for k in FACTORS) + 2)
        chart = H.bars_chart(rows_, ["In-sample share", "Held-out gain"], unit=" pts", domain=(lo, hi))
        chart["title"] = label
        panels.append(chart)
        lost = [names[k].lower() for k in FACTORS if res["main"][k]["v"] >= 1 and cv["main"][k] < 0.5 * res["main"][k]["v"]]
        neg = [names[k].lower() for k in FACTORS if cv["main"][k] < 0]
        lost_all.update(lost)
        kept.append(cv["base_r2"] / res["explained"] if res["explained"] > 0 else 1)
        line = f"{label}: main effects explain {res['explained']:.0f}% in sample, {cv['base_r2']:.0f}% of new facts"
        if lost:
            line += f"; {_and(lost)} keep{'s' if len(lost) == 1 else ''} less than half of {'its' if len(lost) == 1 else 'their'} share"
        if neg:
            line += f"; {_and(neg)} make{'s' if len(neg) == 1 else ''} new-fact predictions slightly worse"
        lines.append(line)
    how = ("Five fixed folds hold out whole facts across every method and model; the model is fitted on four and "
           "scored on the fifth. Held-out gain: how much worse the held-out error gets, in points of the outcome's "
           "total variation, when the factor is dropped. The in-sample share is the previous question's. A held-out "
           "gain near the in-sample share means the factor's effect carries over to facts the fit never saw; a much "
           "smaller or negative gain means much of the in-sample share was fitting these particular facts. Negative "
           "happens when estimating a factor's levels from four fifths of the facts adds more error than the factor "
           "removes, typically for a factor with many levels and little real effect.")
    if not panels:
        return H.card("heldout", "Would these effects hold on new facts?", "Too few facts to hold any out.", how)
    verdict = ("Yes" if min(kept) >= 0.8 and not lost_all else
               f"Mostly, except {_and(sorted(lost_all))}" if min(kept) >= 0.8 else "Only partly")
    return H.card("heldout", "Would these effects hold on new facts?", "; ".join(lines) + ".", how,
                  {"type": "panels", "charts": panels}, verdict=verdict)


def prior_card(rows):
    import headline_cards as H
    rows = [r for r in rows if r["operation"] == "replace" and r["qtype"] not in ("unrelated_near", "unrelated_far")]
    states = ("knew", "didnt", "already", "unclear")
    words = ("Knew original", "Did not know original", "Already gave new answer", "Unclear")
    charts, direct_rates, missing = [], [], []
    for direct in (True, False):
        groups = defaultdict(list)
        for r in rows:
            if direct and r["qtype"] != "direct":
                continue
            groups[(r["model"], r["method"], r["record"])].append(r["prior"])
        values = defaultdict(list)
        for (mo, _, _), priors in groups.items():
            values[mo].append([100 * priors.count(s) / len(priors) for s in states])
        bars = []
        for mo, vals in sorted(values.items()):
            rate = np.mean(vals, axis=0)
            bars.append({"label": H.lab("model", mo), "values": dict(zip(words, map(float, rate))), "n": len(vals)})
            if direct:
                missing.append(rate[1] + rate[2])
                direct_rates.append(f"{H.lab('model', mo)}: {rate[1]:.0f}% did not know the original, "
                                    f"{rate[2]:.0f}% already gave the new answer")
        charts.append({"type": "stacked", "title": "Direct fact probe" if direct else "All editing probes",
                       "unit": "% of pre-edit answers", "keys": list(words), "rows": bars})
    return H.card("prior_prevalence", "How often was there no original fact to change, or no new answer to learn?",
                  "; ".join(direct_rates) + ". The direct probe tests the stated fact; reasoning and other probes "
                  "can have different pre-edit knowledge. Both views include every pre-edit answer, regardless of "
                  "the current filter, so filtering cannot hide this issue.",
                  "Revision records only. Pre-edit judged answers: ORIGINAL, OTHER/NONE, already correct for the "
                  "edit, or unclear. Each record is averaged first, then over method/model observations. Baselines "
                  "are not treated as independent replications across methods. 'Did not know' describes the saved "
                  "answer to a probe, not proof that the fact is absent from the model. Already-correct answers "
                  "cannot establish learning from the edit. Locality probes are excluded.",
                  {"type": "panels", "charts": charts},
                  verdict=H.cap(H.often(max(missing))) if missing else None)


def conditional_card(rows):
    import headline_cards as H
    use = [r for r in rows if all(k in r for k in ("direct", "retraction", "surface", "reasoning"))]
    universe = {r["record"] for r in use}
    groups, notes = [], []
    for direct, retr in ((False, False), (True, False), (False, True), (True, True)):
        selected = [r for r in use if (r["direct"] == 100) == direct and (r["retraction"] == 100) == retr]
        label = f"Direct {'pass' if direct else 'fail'} / retraction {'pass' if retr else 'fail'}"
        groups.append((f"{label} (n={len(selected)})", [mean_stat(selected, k, universe) for k in ("surface", "reasoning", "portability")]))
        notes.append({"direct": direct, "retraction": retr, "n": len(selected),
                      "records": len({r["record"] for r in selected}),
                      "portability_records": len({r["record"] for r in selected if "portability" in r}),
                      "portability": mean_stat(selected, "portability", universe),
                      "reasoning": mean_stat(selected, "reasoning", universe)})
    both = notes[-1]
    direct_only = notes[1]
    difference = (H.diff(both["reasoning"], direct_only["reasoning"])
                  if min(both["records"], direct_only["records"]) >= 10 else None)
    text = (f"Among direct successes, also ruling out the old answer is associated with "
            f"{difference[0]:+.1f} points of reasoning success "
            f"({'95% interval excludes zero' if difference[3] else '95% interval includes zero'}). "
            if difference else "There are too few observed direct/retraction groups to compare their reasoning. ")
    pdiff = (H.diff(both["portability"], direct_only["portability"])
             if min(both["portability_records"], direct_only["portability_records"]) >= 10 else None)
    if pdiff:
        text += (f"On originally-known derived probes the corresponding portability difference is "
                 f"{pdiff[0]:+.1f} points ({'95% interval excludes zero' if pdiff[3] else '95% interval includes zero'}). ")
    chart = H.bars_chart(groups, ["Surface invariance", "Reasoning", "Portability (known derived)"])
    chart["note"] = ("n counts record × method × model pairs with both probes observed; portability may use fewer. "
                     "Groups with fewer than ten distinct facts show a score without an interval.")
    clear = [x for x in (difference, pdiff) if x and x[3] and x[0] > 0]
    verdict = (None if not (difference or pdiff) else "Yes, retraction helps" if len(clear) == 2 else
               "Retraction helps only on originally known facts" if clear and pdiff in clear else
               "Retraction helps partly" if clear else "No clear evidence that retraction helps")
    return H.card("rewrite_links", "Does successful rewriting transfer, and does retracting the old answer help?",
                  text + f"The comparison uses {len(use):,} revision record × method × model pairs. "
                  "The four groups distinguish learning the new answer from rejecting the old one.",
                  "Revision only, current answer filter. Require observed direct, retraction, surface invariance and "
                  "reasoning scores on the same record × method × model. Pass means 100% on that probe; missing "
                  "probes are excluded, never marked failed. Surface invariance (paraphrase, contextual, "
                  "cross-lingual: invariance without answer retraction, since the groups split on it) and reasoning "
                  "are per-record equal means of available parts; portability is the per-record mean on originally-known determinate derived "
                  "questions, present for a subset. Whiskers resample whole records, keeping methods and models "
                  "together. Association is not causation; differences can reflect method or record difficulty.", chart,
                  verdict=verdict)


def correlation(rows, a, b, adjusted=False):
    use = [r for r in rows if a in r and b in r]
    if len({r["record"] for r in use}) < 10:
        return None
    Y = np.array([[r[a], r[b]] for r in use])
    if adjusted:
        X = matrix(design(use, ("method", "model", "kind", "topic")))
        Y = Y - X @ np.linalg.lstsq(X, Y, rcond=None)[0]
    if np.any(Y.std(axis=0) < 1e-8):
        return None
    value = float(np.corrcoef(Y.T)[0, 1])
    W = cluster_weights(use)
    den = W.sum(axis=1)
    means = (W @ Y) / np.maximum(den[:, None], 1)
    cov = W @ (Y[:, 0] * Y[:, 1]) / np.maximum(den, 1) - means[:, 0] * means[:, 1]
    v = (W @ (Y * Y)) / np.maximum(den[:, None], 1) - means * means
    divisor = np.sqrt(np.maximum(v[:, 0] * v[:, 1], 0))
    boots = np.divide(cov, divisor, out=np.full(len(W), np.nan), where=divisor > 1e-8)
    valid = boots[np.isfinite(boots)]
    low, high = np.percentile(valid, [2.5, 97.5]) if len(valid) else (value, value)
    return {"r": value, "lo": float(low), "hi": float(high), "n": len(use), "boot": boots}


def correlation_contrast(rows, predictor, first, second):
    use = [r for r in rows if all(k in r for k in (predictor, first, second))]
    a, b = correlation(use, predictor, first, True), correlation(use, predictor, second, True)
    if not a or not b:
        return None
    delta = a["boot"] - b["boot"]
    delta = delta[np.isfinite(delta)]
    if not len(delta):
        return None
    lo, hi = np.percentile(delta, [2.5, 97.5])
    return a["r"] - b["r"], float(lo), float(hi), len(use)


def relationship_card(rows):
    import headline_cards as H
    # Retraction is part of invariance; the matrix shows it beside surface
    # invariance (paraphrase, contextual, cross-lingual) so no score contains another.
    keys = ("direct", "retraction", "surface", "reasoning", "portability")
    labels = ("Direct", "Retraction", "Surface invariance", "Reasoning", "Portability")
    panels, comparisons = [], []
    cache = {}
    def corr(a, b, adjusted):
        key = (tuple(sorted((a, b))), adjusted)
        if key not in cache:
            cache[key] = correlation(rows, a, b, adjusted)
        return cache[key]
    for adjusted in (False, True):
        vals, detail = [], []
        for a in keys:
            line, hints = [], []
            for b in keys:
                s = corr(a, b, adjusted)
                line.append(None if a == b or s is None else s["r"])
                hints.append("Not estimable (too few observations or constant score)" if s is None else
                             f"n={s['n']}; 95% record-bootstrap interval [{s['lo']:.2f}, {s['hi']:.2f}]")
            vals.append(line)
            detail.append(hints)
        grid = H.grid_chart("Score", "Score", list(labels), list(labels), vals, best=None, unit="r", scale=(-1, 1),
                            key="Correlation (r)")
        grid.update(title="After adjusting for method, model, form and topic" if adjusted else "Observed associations",
                    details=detail, diverging=True)
        panels.append(grid)
        for a, b in (("direct", "surface"), ("direct", "reasoning"), ("surface", "reasoning")):
            s = corr(a, b, adjusted)
            if adjusted and s:
                comparisons.append(f"{NAME[a]} ↔ {NAME[b]}: r={s['r']:.2f}")
    strongest = max((abs(corr(a, b, True)["r"]) for a, b in (("direct", "surface"), ("direct", "reasoning"),
                                                             ("surface", "reasoning")) if corr(a, b, True)), default=None)
    contrast = correlation_contrast(rows, "direct", "surface", "reasoning")
    contrast_text = (f" On the same {contrast[3]:,} paired observations, direct–surface invariance minus direct–reasoning "
                     f"is {contrast[0]:+.2f} in adjusted r (95% interval {contrast[1]:+.2f} to {contrast[2]:+.2f})."
                     if contrast else " Direct success has too little variation here to compare both links reliably.")
    return H.card("relationships", "How are rewrite, invariance and reasoning linked to one another?",
                  "After accounting for method, model, knowledge form and topic, " + "; ".join(comparisons) +
                  ". Compare the observed and adjusted matrices: a link that weakens after adjustment can come "
                  "from shared factor differences. A direct score near 100% has little variation and can be a "
                  "weak discriminator even when direct success is useful." + contrast_text,
                  "Revision only, current filter. Pearson correlations on paired record × method × model scores. "
                  "Adjusted cells correlate residuals after separate additive categorical least-squares fits for "
                  "method, model, form and topic. Pairwise complete observations; each cell can have a different "
                  "n (hover/focus for n and interval). Record-cluster bootstrap, with the adjustment fit held fixed; "
                  "intervals are descriptive, not multiple-comparison tests. Surface invariance is invariance "
                  "without answer retraction, which has its own row. Reasoning includes propositional "
                  "questions; portability covers only originally-known determinate derived questions, so these "
                  "two overlap. Correlation does not show causal transfer.", {"type": "panels", "charts": panels},
                  verdict=None if strongest is None else _link_word(strongest) + " linked")


def tradeoff_card(rows):
    import headline_cards as H
    panels, parts, adjusted = [], [], []
    for key in ("surface", "reasoning", "portability"):
        points = []
        grouped = defaultdict(list)
        for r in rows:
            if key in r and "locality" in r:
                grouped[r["method"], r["model"]].append(r)
        for (me, mo), use in sorted(grouped.items()):
            points.append({"label": H.run_label(me, mo), "method": H.lab("method", me),
                           "x": float(np.mean([r["locality"] for r in use])),
                           "y": float(np.mean([r[key] for r in use])), "n": len(use)})
        panels.append({"type": "scatter", "title": f"Locality vs {NAME[key]}", "x": "Locality (%)",
                       "y": f"{NAME[key][:1].upper() + NAME[key][1:]} (%)", "points": points, "domain": [0, 100]})
        raw, adj = correlation(rows, "locality", key), correlation(rows, "locality", key, True)
        if raw and adj:
            parts.append(f"locality ↔ {NAME[key]}: r={raw['r']:.2f}, adjusted r={adj['r']:.2f}")
            adjusted.append(adj["r"])
    return H.card("locality_divide", "Is there a broad divide between locality and generalization?",
                  "; ".join(parts) + ". The plots compare locality separately with surface invariance, reasoning "
                  "and portability. A separation across methods need not imply the same trade-off within a method "
                  "or on every record. The Methods tab checks the saved configuration ranges.",
                  "Revision only. Points average paired records for each method/model; portability's cohort can "
                  "be smaller. Correlations use the underlying record × method × model pairs, not just the ten "
                  "points. Adjustment removes additive method, model, form and topic differences. Locality is "
                  "shown directly, without combining it with fluency. These selected configurations cannot show "
                  "an unavoidable trade-off across every possible configuration.", {"type": "panels", "charts": panels},
                  verdict=None if not adjusted else "No" if min(adjusted) > -0.1 else
                  "A weak one" if min(adjusted) > -0.3 else "Yes")


def overview_cards(D, ctx, original):
    # These small categorical fits and bootstrap products are slower when a
    # cluster BLAS starts many threads for each operation.
    with threadpool_limits(limits=1, user_api="blas") if threadpool_limits else nullcontext():
        return _overview_cards(D, ctx, original)


def _overview_cards(D, ctx, original):
    paired = units(ctx["rows_rev"])
    broad = units(ctx["rows"])
    # Retain the level summary; winners, form breakdowns and the operation
    # comparison live on their dedicated tabs.
    return ([c for c in original if c["id"] == "levels"] + factor_cards(broad)
            + [prior_card(ctx["all_rows"]), conditional_card(paired), relationship_card(paired), tradeoff_card(paired)])


FINETUNING, LOCATE = ("ft", "lora", "loco"), ("alphaedit", "lti")
GATE_NAMES = {"rw": "rewrite", "div": "answer diversity", "gram": "grammar", "spec": "locality"}
TUNING_STEPS = ("Tuning v3 step 2", "Tuning v3 step 3", "Tuning v3 step 4")


def tuning_sig():
    return (sigcache.glob_sig(config.RESULTS_DIR / "investigations", "*/sweeps/*/sweep.json",
                              "*/sweeps/*/runs/*/summary.json"),
            sigcache.file_sig(DOCS / "step4_final.json"))


def tuning_points():
    return sigcache.cached("tuning", "configurations",
                           lambda: (tuning_sig(), sigcache.code_sig("headline_relationships", "tuning_levels",
                                                                    str(config.PROJECT_ROOT / "scripts" / "rank_methods.py"))),
                           _tuning_points)


def _tuning_points():
    """Every configuration tuning tried on the validation records (steps 2 to
    4) for the main methods. Gates and the choice are tuning's own
    (scripts/rank_methods.py); the scores shown are our levels, computed as
    the main results compute them (tuning_levels). Step 1 used 20 other
    records and is left out."""
    import importlib.util
    import headline_cards as H
    import tuning_levels
    spec = importlib.util.spec_from_file_location("rank_methods", config.PROJECT_ROOT / "scripts" / "rank_methods.py")
    RM = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(RM)
    final_path = DOCS / "step4_final.json"
    final = json.loads(final_path.read_text()) if final_path.exists() else {}
    chosen = {v.get("dir") for v in final.values()}
    found = []
    for sweep_json in sorted((config.RESULTS_DIR / "investigations").glob("*/sweeps/*/sweep.json")):
        try:
            label = json.loads(sweep_json.read_text()).get("label") or ""
        except (OSError, ValueError):
            continue
        if not label.startswith(TUNING_STEPS):
            continue
        for run in sorted((sweep_json.parent / "runs").glob("*")):
            try:
                summary = json.loads((run / "summary.json").read_text())
                scores = RM.run_scores(summary, RM.first_row(run / "checkpoints.jsonl"))
            except (OSError, ValueError, KeyError, TypeError, ZeroDivisionError):
                continue
            method = summary.get("method")
            if method not in FINETUNING + LOCATE or RM.objective(scores) is None:
                continue
            found.append((str(run.relative_to(config.PROJECT_ROOT)), method, summary, scores, label))
    ours = tuning_levels.levels([(rel, method, summary.get("model")) for rel, method, summary, _, _ in found], tuning_sig)
    points = []
    for rel, method, summary, scores, label in found:
        lv = ours.get(rel)
        if not lv or any(lv.get(k) is None for k in tuning_levels.LEVELS):
            continue
        failed = [[GATE_NAMES[k], None if scores.get(k) is None else round(100 * scores[k], 1), 100 * t]
                  for k, t in RM.GATES.items() if scores.get(k) is None or scores[k] < t]
        points.append({
            "method": H.lab("method", method), "model": H.lab("model", summary.get("model")),
            "family": "Finetuning" if method in FINETUNING else "Locate-and-edit",
            "step": label.split(":")[0].replace("Tuning v3 ", "").capitalize(), "run": rel.rsplit("/", 1)[-1],
            "settings": summary.get("hparam_overrides") or {}, "eligible": not failed, "failed": failed,
            "selected": rel in chosen, "objective": 100 * RM.objective(scores),
            **{k: lv.get(k) for k in tuning_levels.LEVELS + tuning_levels.PARTS}, "records": lv.get("records")})
    _label_settings(points)
    return points


def _short(v):
    """A hyperparameter value in a few characters: 0.0006 -> 6e-4, [3..20] -> 3-20."""
    if isinstance(v, list):
        if v and all(isinstance(x, int) for x in v) and v == list(range(v[0], v[0] + len(v))):
            return str(v[0]) if len(v) == 1 else f"{v[0]}-{v[-1]}"
        return ",".join(map(str, v))
    if isinstance(v, float) and v and abs(v) < 0.01:
        m, e = f"{v:.0e}".split("e")
        return f"{m}e{int(e)}"
    return str(v)


SETTING_NAMES = {"lr": "lr", "v_lr": "lr", "num_steps": "steps", "rank": "rank", "layers": "layers",
                 "midlayers": "mid layer", "norm_constraint": "norm", "clamp_norm_factor": "clamp",
                 "nll_factor": "nll", "constraint": "constraint", "nullspace_threshold": "null-space",
                 "kl_factor": "kl", "mom2_update_weight": "mom2", "weight_decay": "wd", "v_weight_decay": "wd"}
MAIN_SETTINGS = ("lr", "v_lr", "layers", "midlayers", "rank", "norm_constraint", "clamp_norm_factor", "nll_factor",
                 "constraint")


def _label_settings(points):
    """Give each point a short label: the main settings tuning searched over
    for its method and model, plus any other setting it moved away from its
    usual value (step 4 varied minor settings one at a time)."""
    import collections
    groups = {}
    for p in points:
        groups.setdefault((p["method"], p["model"]), []).append(p)
    for ps in groups.values():
        usual = {}
        for k in sorted({k for p in ps for k in p["settings"]}):
            counts = collections.Counter(json.dumps(p["settings"][k]) for p in ps if k in p["settings"])
            if len(counts) > 1:
                usual[k] = counts.most_common(1)[0][0]
        for p in ps:
            shown = [k for k in usual if k in p["settings"]
                     and (k in MAIN_SETTINGS or json.dumps(p["settings"][k]) != usual[k])]
            shown.sort(key=lambda k: (MAIN_SETTINGS.index(k) if k in MAIN_SETTINGS else len(MAIN_SETTINGS), k))
            p["label"] = ", ".join(f"{SETTING_NAMES.get(k, k)} {_short(p['settings'][k])}" for k in shown)


FT_LEADS = ("rewrite", "invariance", "reasoning")   # where the main results put finetuning clearly ahead
LE_LEAD = "preservation"                            # and locate-and-edit


def _family_findings(points):
    """Per model: can any locate-and-edit setting reach the chosen finetuning
    configurations on each finetuning lead, and can finetuning reach the
    chosen locate-and-edit preservation while passing every gate?"""
    out = []
    for model in sorted({p["model"] for p in points}):
        P = [p for p in points if p["model"] == model]
        fam = lambda f, only=None: [p for p in P if p["family"] == f and (only is None or p[only])]
        ft_pick, le_pick = fam("Finetuning", "selected"), fam("Locate-and-edit", "selected")
        le_all, ft_ok, ok = fam("Locate-and-edit"), fam("Finetuning", "eligible"), [p for p in P if p["eligible"]]
        if not (ft_pick and le_pick and le_all):
            continue
        rng = lambda ps, k: (min(p[k] for p in ps), max(p[k] for p in ps))
        leads = {}
        for k in FT_LEADS:
            best = max(le_all, key=lambda p: (p[k], p[LE_LEAD]))
            lo, hi = rng(ft_pick, k)
            reach = "none" if best[k] < lo else "some" if best[k] < hi else "all"
            leads[k] = {"picks": (lo, hi), "best": best, "reach": reach, "holds": reach == "none",
                        "ceiling": lo >= 99 and best[k] >= 99}
        le_pres = rng(le_pick, LE_LEAD)
        ft_best = max(ft_ok, key=lambda p: (p[LE_LEAD], p["reasoning"])) if ft_ok else None
        at = lambda f: max([p for p in ok if p["family"] == f and p[LE_LEAD] >= le_pres[0]],
                           key=lambda p: p["reasoning"], default=None)
        out.append({"model": model, "leads": leads, "le_pres": le_pres, "ft_best": ft_best,
                    "pres_holds": not ft_best or ft_best[LE_LEAD] < le_pres[0],
                    "ft_at": at("Finetuning"), "le_at": at("Locate-and-edit")})
    return out


def tuning_card(points=None):
    import headline_cards as H
    question = ("Are the family strengths real, or a product of the hyperparameters we picked? (In the main "
                "results finetuning leads on rewrite, invariance and reasoning; locate-and-edit on preservation.)")
    points = tuning_points() if points is None else points
    if not points:
        return H.card("tuning_bias", question,
                      "The tuning runs are unavailable in this checkout (results/ is not on git), so the settings we "
                      "did not pick cannot be compared with the ones we did.",
                      "Requires the tuning v3 sweep runs; this question uses validation, not test.")
    found = _family_findings(points)
    rng = lambda a, b: f"{a:.0f}" if round(a) == round(b) else f"{a:.0f}–{b:.0f}"
    parts, verdict = [], None
    if found:
        held, mostly, depends, ceiling = [], [], [], []
        order = ("none", "some", "all")
        for k in FT_LEADS:
            reach = max((f["leads"][k]["reach"] for f in found), key=order.index)
            if all(f["leads"][k]["ceiling"] for f in found):
                ceiling.append(k)
                lead = "both families have settings at the ceiling, so there is no lead to test"
            else:
                {"none": held, "some": mostly, "all": depends}[reach].append(k)
                lead = {"none": "no locate-and-edit setting we tried, gate failures included, reaches any of",
                        "some": "the best locate-and-edit setting, gate failures included, reaches only the weaker of",
                        "all": "locate-and-edit settings match the best of"}[reach] + " the chosen finetuning configurations"
            parts.append(
                f"{H.LABEL[k]}: " + lead + " ("
                + "; ".join(f"{f['model']}: best {f['leads'][k]['best'][k]:.0f} ({f['leads'][k]['best']['method']}) "
                            f"vs finetuning picks {rng(*f['leads'][k]['picks'])}" for f in found) + ").")
        pres = all(f["pres_holds"] for f in found)
        line = ("Preservation: " + ("finetuning never reaches locate-and-edit's preservation while passing every gate"
                                    if pres else "every model has finetuning settings that pass every gate at or above "
                                    "locate-and-edit's chosen preservation")
                + " (" + "; ".join(f"{f['model']}: up to {f['ft_best']['preservation']:.0f} ({f['ft_best']['method']}) "
                                   f"vs locate-and-edit picks {rng(*f['le_pres'])}" for f in found if f["ft_best"]) + ").")
        matched = [f for f in found if f["ft_at"] and f["le_at"]]
        if matched:
            line += (" At locate-and-edit's own preservation, the best finetuning setting reasons "
                     + ("as well or better" if all(f["ft_at"]["reasoning"] >= f["le_at"]["reasoning"] for f in matched)
                        else "worse in places")
                     + ": " + "; ".join(f"{f['model']} {f['ft_at']['method']} {f['ft_at']['reasoning']:.0f} vs "
                                        f"{f['le_at']['method']} {f['le_at']['reasoning']:.0f}" for f in matched) + ".")
        parts.append(line)
        if not pres:
            parts.append("Finetuning's lower preservation in the main runs comes from the tuning objective, which "
                         "maximised transfer and only required locality of 70%.")
        word = lambda ks: _and([H.LABEL[k].lower() for k in ks])
        bits = []
        if held:
            bits.append(f"{word(held)} lead{'s' if len(held) > 1 else ''} hold{'' if len(held) > 1 else 's'} everywhere")
        if mostly:
            bits.append(f"{word(mostly)} mostly")
        if ceiling:
            bits.append(f"{word(ceiling)} tied at the ceiling")
        if depends:
            bits.append(f"{word(depends)} lead{'s' if len(depends) > 1 else ''} depend{'' if len(depends) > 1 else 's'} "
                        "on settings")
        bits.append("preservation lead too" if pres else "preservation lead is our selection")
        verdict = "; ".join(bits)
        verdict = verdict[0].upper() + verdict[1:]
    else:
        parts.append("The chosen configurations are missing, so selections cannot be compared.")
    n_ok = sum(p["eligible"] for p in points)
    n_rec = max((p.get("records") or 0) for p in points)
    return H.card(
        "tuning_bias", question, " ".join(parts),
        f"Every configuration tuning tried in steps 2 to 4: {len(points)} settings, {n_ok} passing every gate, one "
        f"seed, on the validation split's revision records (up to {n_rec}). The scores are our levels, computed "
        "exactly as in the main results, with the same answer filter as their default (answers that already gave "
        "the edit's answer before editing are left out): rewrite = direct; invariance = paraphrase, contextual, "
        "cross-lingual and answer retraction; reasoning = propositional, concept, relational and premise revision; "
        "preservation = locality and fluency. The gates and the choice are tuning's own, on all 120 validation "
        "records: a setting passes when rewrite ≥90%, locality ≥70%, answer diversity ≥75% and grammar ≥90% of the "
        "unedited model, and the chosen one (step 4) has the highest tuning objective (mean of paraphrase, known "
        "derived portability, cross-lingual and propositional) among those that pass. Ringed marks are the chosen "
        "settings; hollow marks and red table cells fail a gate, and the table names the gate and its value. Step 1 "
        "(20 other records) is left out. Validation only, no test records; a difference of a few points is within "
        "seed noise. This card does not follow the page's answer filter.",
        {"type": "configurations", "points": points}, verdict=verdict)
