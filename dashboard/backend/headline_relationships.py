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


def factor_cards(rows):
    import headline_cards as H
    targets = (("common", "Direct + surface transfer"), ("derived", "Derived reasoning"), ("locality", "Locality"))
    results = [(key, label, factor_analysis(rows, key)) for key, label in targets]
    results = [(key, label, result) for key, label, result in results if result is not None]
    how = ("All edit operations. Analyze three outcomes separately: equal mean of direct, paraphrase, contextual "
           "and cross-lingual (requiring all four); per-record pass rate on determinate derived questions, known "
           "before or not; and locality. Propositional and retraction probes are excluded from the common score "
           "because rules or expansion lack them. Each outcome uses its own complete observations; these are "
           "distinct tasks, not interchangeable definitions of generalization. Five fixed folds hold out whole "
           "records across every method and model. Scores are changes in held-out R², in percentage points of "
           "that outcome's variation. Negative means adding a term worsened prediction. These are descriptive "
           "associations, not causal importance, significance tests or shares that sum to 100. Reasoning types "
           "differ by knowledge form; answer filtering can also change the cohorts.")
    if not results:
        return [H.card("factors", "Which factors matter most for editing success?",
                       "Too few complete records, or no outcome variation, to compare factors under this filter.", how)]
    names = dict(zip(FACTORS, FACTOR_NAMES))
    all_main = [v for _, _, result in results for v in result["main"].values()]
    chart = H.bars_chart([(names[k], [H._D(result["main"][k], result["main"][k], result["main"][k])
                                     for _, _, result in results]) for k in FACTORS],
                        [label for _, label, _ in results], unit=" pts",
                        domain=(min(-2, min(all_main) - 1), max(5, max(all_main) + 2)))
    chart["note"] = "Unique held-out prediction gain per outcome; no confidence intervals. Factors can share information."
    summaries, coverages = [], []
    heatmaps, interactions = [], []
    for key, label, result in results:
        main, pairs = result["main"], result["pairs"]
        top = max(main, key=main.get)
        summaries.append(f"{label}: {names[top].lower()} adds most ({main[top]:.1f} points)")
        coverages.append(f"{label}: {result['records']} facts, {result['n']:,} record × method × model observations")
        strongest = max(pairs, key=pairs.get)
        vals = [[None if a == b else pairs.get((a, b), pairs.get((b, a))) for b in FACTORS] for a in FACTORS]
        heat = H.grid_chart("Factor", "Factor", list(FACTOR_NAMES), list(FACTOR_NAMES), vals, best=None,
                            unit=" pts", scale=(min(0, min(pairs.values())), max(1, max(pairs.values()))))
        heat.update(title=label, note="Each cell adds one interaction to all main effects. Positive = better held-out prediction.")
        heatmaps.append(heat)
        gain = result["pair_r2"] - result["base_r2"]
        interactions.append(f"{label}: all pairs change held-out explained variation from {result['base_r2']:.1f}% "
                            f"to {result['pair_r2']:.1f}% ({gain:+.1f} points); strongest individual addition "
                            f"{names[strongest[0]].lower()} × {names[strongest[1]].lower()} "
                            f"({pairs[strongest]:+.1f} points)")
    a = H.card("factors", "Which factors matter most for editing success?", "; ".join(summaries) +
               ". Separate outcomes show whether factor importance changes between surface transfer, derived "
               "reasoning and locality.", how + " Coverage: " + "; ".join(coverages) + ".", chart)
    b = H.card("interactions", "How much do factors interact, beyond their separate effects?",
               "; ".join(interactions) + ". A negative combined gain means the full interaction model "
               "generalized worse; changing a rank alone does not establish a useful interaction.", how,
               {"type": "panels", "charts": heatmaps})
    return [a, b]


def prior_card(rows):
    import headline_cards as H
    rows = [r for r in rows if r["operation"] == "replace" and r["qtype"] not in ("unrelated_near", "unrelated_far")]
    states = ("knew", "didnt", "already", "unclear")
    words = ("Knew original", "Did not know original", "Already gave new answer", "Unclear")
    charts, direct_rates = [], []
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
                  {"type": "panels", "charts": charts})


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
    return H.card("rewrite_links", "Does successful rewriting transfer, and does retracting the old answer help?",
                  text + f"The comparison uses {len(use):,} revision record × method × model pairs. "
                  "The four groups distinguish learning the new answer from rejecting the old one.",
                  "Revision only, current answer filter. Require observed direct, retraction, surface invariance and "
                  "reasoning scores on the same record × method × model. Pass means 100% on that probe; missing "
                  "probes are excluded, never marked failed. Surface invariance (paraphrase, contextual, "
                  "cross-lingual: invariance without answer retraction, since the groups split on it) and reasoning "
                  "are per-record equal means of available parts; portability is the per-record mean on originally-known determinate derived "
                  "questions, present for a subset. Whiskers resample whole records, keeping methods and models "
                  "together. Association is not causation; differences can reflect method or record difficulty.", chart)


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
        grid = H.grid_chart("Score", "Score", list(labels), list(labels), vals, best=None, unit="r", scale=(-1, 1))
        grid.update(title="After adjusting for method, model, form and topic" if adjusted else "Observed associations",
                    details=detail, diverging=True)
        panels.append(grid)
        for a, b in (("direct", "surface"), ("direct", "reasoning"), ("surface", "reasoning")):
            s = corr(a, b, adjusted)
            if adjusted and s:
                comparisons.append(f"{NAME[a]} ↔ {NAME[b]}: r={s['r']:.2f}")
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
                  "two overlap. Correlation does not show causal transfer.", {"type": "panels", "charts": panels})


def tradeoff_card(rows):
    import headline_cards as H
    panels, parts = [], []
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
    return H.card("locality_divide", "Is there a broad divide between locality and generalization?",
                  "; ".join(parts) + ". The plots compare locality separately with surface invariance, reasoning "
                  "and portability. A separation across methods need not imply the same trade-off within a method "
                  "or on every record. The Methods tab checks the saved configuration ranges.",
                  "Revision only. Points average paired records for each method/model; portability's cohort can "
                  "be smaller. Correlations use the underlying record × method × model pairs, not just the ten "
                  "points. Adjustment removes additive method, model, form and topic differences. Locality is "
                  "shown directly, without combining it with fluency. These selected configurations cannot show "
                  "an unavoidable trade-off across every possible configuration.", {"type": "panels", "charts": panels})


def overview_cards(D, ctx, original):
    # These small categorical fits and bootstrap products are slower when a
    # cluster BLAS starts many threads for each operation.
    with threadpool_limits(limits=1, user_api="blas") if threadpool_limits else nullcontext():
        return _overview_cards(D, ctx, original)


def _overview_cards(D, ctx, original):
    paired = units(ctx["rows_rev"])
    broad = units(ctx["rows"])
    # Retain the level summary and the side-experiment comparison, move winners
    # and detailed form breakdowns to their dedicated tabs.
    return ([c for c in original if c["id"] == "levels"] + factor_cards(broad)
            + [prior_card(ctx["all_rows"]), conditional_card(paired), relationship_card(paired), tradeoff_card(paired)]
            + [c for c in original if c["id"] == "side"])


def tuning_sig():
    return sigcache.file_sig(DOCS / "step2_metrics.csv", DOCS / "step2_analysis.json",
                             DOCS / "step2_robustness.json")


def tuning_card():
    import headline_cards as H
    path = DOCS / "step2_metrics.csv"
    if not path.exists():
        return H.card("tuning_bias", "Are method strengths stable across settings, or shaped by the tuning objective?",
                      "The saved validation configuration grid is unavailable in this checkout. Main-run rankings "
                      "alone cannot distinguish method effects from configuration selection.",
                      "Requires docs/hparam_tuning_v3/step2_metrics.csv; this question uses validation, not test.")
    with path.open(newline="") as stream:
        saved = list(csv.DictReader(stream))
    picks_path = DOCS / "step2_analysis.json"
    picks = json.loads(picks_path.read_text()).get("selected", []) if picks_path.exists() else []
    selected = {r["run"] for r in picks}
    points = []
    for r in saved:
        try:
            point = {"method": H.lab("method", r["method"]), "model": H.lab("model", r["model"]),
                     "run": r["run"], "eligible": r["passes_plan_gates"].lower() == "true",
                     "selected": r["run"] in selected, "settings": json.loads(r["settings"]),
                     "locality": float(r["locality_pct"]), "portability": float(r["known_derived_pct"]),
                     "invariance": (float(r["paraphrase_pct"]) + float(r["cross_lingual_pct"])) / 2,
                     "propositional": float(r["logical_consistency_pct"]), "objective": float(r["objective_pct"])}
        except (ValueError, KeyError, TypeError):
            continue
        if all(np.isfinite(point[k]) for k in ("locality", "portability", "invariance", "propositional", "objective")):
            points.append(point)
    report_path = DOCS / "step2_robustness.json"
    report = json.loads(report_path.read_text()) if report_path.exists() else {}
    shares = [100 * d["within_method_share_of_profile_variation"] for d in report.get("decompositions", [])
              if d["eligible_only"]]
    text = (f"In the saved eligible grid, configuration differences account for {min(shares):.0f}–{max(shares):.0f}% "
            "of the centered rewrite/portability/locality profile variation; the rest is between method means. "
            if shares else "The saved grid lets us compare alternative configurations within each method. ")
    text += ("The counterfactual picks show how far each method could move toward locality or another target "
             "among the settings actually tried, while passing the original gates. Persistent separation between "
             "the configuration clouds supports a method-associated difference in this search; overlapping clouds "
             "or changed rankings show selection dependence. Neither establishes behavior at all possible settings.")
    return H.card("tuning_bias", "Are method strengths stable across settings, or shaped by the tuning objective?",
                  text, f"Saved step-2 validation grid: {len(points)} readable configurations, 120 dev records, one seed. This card "
                  "ignores the main-results answer filter. It includes the earlier IFMET comparator. Filled points "
                  "pass rewrite ≥90%, locality ≥70%, diversity ≥75% and grammar ≥90%; crosses fail one or more gates. "
                  "Stars mark the recorded step-2 objective picks, including any that failed gates. Frontier lines "
                  "connect nondominated eligible configurations within each method. Counterfactual maxima are "
                  "descriptive validation selections, not held-out performance estimates or newly promoted configs. "
                  "Surface transfer here is paraphrase + cross-lingual (contextual is unavailable); portability "
                  "is originally-known derived questions. Search spaces differ between methods. The profile "
                  "decomposition centers each run over rewrite, portability and locality and weights methods equally; "
                  "it is not a causal variance attribution. No test records were used to choose alternatives.",
                  {"type": "configurations", "points": points, "gates": report.get("gates", {})})
