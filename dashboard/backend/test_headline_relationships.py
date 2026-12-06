"""Statistical invariants of the cross-factor headline diagnostics."""
import csv
import itertools
import tempfile
from pathlib import Path
from unittest import mock

import numpy as np

import headline_relationships as R
import results_headlines as RH


def observed(record, method="ft", **scores):
    return dict(record=record, method=method, model="m", operation="replace", kind="concept", topic="t", **scores)


def test_missing_scores_are_not_failed_probes():
    base = dict(observed("a"), qtype="direct", determinacy="n/a", family="n/a", prior="knew",
                bits=RH.BIT["rewrite"], score=None)
    result = R.units([base])[0]
    assert "direct" not in result
    assert "common" not in result


def test_per_record_parts_have_equal_weight():
    base = dict(observed("a"), determinacy="n/a", family="n/a", prior="knew")
    rows = [{**base, "qtype": "paraphrase", "bits": RH.BIT["paraphrase"], "score": 1},
            {**base, "qtype": "contextual", "bits": RH.BIT["context"], "score": 0}]
    rows += [{**base, "qtype": "cross_lingual", "bits": RH.BIT["cross_lingual"], "score": 1}] * 5
    assert np.isclose(R.units(rows)[0]["invariance"], 200 / 3)


def test_common_factor_outcome_keeps_rules_without_propositional_probes():
    base = dict(observed("rule"), kind="tbox", determinacy="n/a", family="n/a", prior="knew")
    rows = [{**base, "qtype": qt, "bits": RH.BIT[bit], "score": 1}
            for qt, bit in (("direct", "rewrite"), ("contextual", "context"),
                            ("paraphrase", "paraphrase"), ("cross_lingual", "cross_lingual"))]
    assert R.units(rows)[0]["common"] == 100


def test_bootstrap_keeps_repeated_methods_and_models_together():
    rows = [observed("a"), observed("b"), observed("a", "lora")]
    weights = R.cluster_weights(rows)
    np.testing.assert_array_equal(weights[:, 0], weights[:, 2])


def test_subgroup_bootstrap_uses_the_same_global_record_draws():
    a, b = [observed("a")], [observed("b")]
    full = R.cluster_weights(a + b)
    universe = {"a", "b"}
    np.testing.assert_array_equal(full[:, :1], R.cluster_weights(a, universe=universe))
    np.testing.assert_array_equal(full[:, 1:], R.cluster_weights(b, universe=universe))


def test_folds_never_split_the_same_fact_across_methods():
    rows = [observed(str(i), method) for i in range(20) for method in ("ft", "lora")]
    folds = R.fold_ids(rows)
    assert all(folds[i] == folds[i + 1] for i in range(0, len(rows), 2))


def test_interaction_improves_held_record_prediction_for_crossover():
    rows = []
    for i, (method, kind) in enumerate(itertools.product(("ft", "lora"), ("concept", "role"))):
        for j in range(25):
            rows.append({**observed(f"{kind}-{j}", method), "kind": kind,
                         "common": 100 * ((method == "ft") == (kind == "concept"))})
    result = R.factor_analysis(rows)
    assert result["pairs"]["method", "kind"] > 90
    assert result["pair_r2"] > result["base_r2"] + 90


def test_variance_shares_find_real_effects_and_fade_null_ones():
    rng = np.random.default_rng(3)
    fact = {f"r{j}": rng.normal(0, 10) for j in range(60)}
    rows = []
    for j, rec in enumerate(fact):
        for method in ("ft", "lora", "rome"):
            for model in ("a", "b"):
                score = {"ft": 0, "lora": 20, "rome": 40}[method] + fact[rec] + rng.normal(0, 5)
                rows.append({**observed(rec, method), "model": model, "topic": f"t{j % 4}", "common": score})
    res = R.variance_shares(rows, "common", draws=100)
    assert res["main"]["method"]["v"] > 40 and res["main"]["method"]["p"] < 0.001
    assert res["main"]["method"]["lo"] <= res["main"]["method"]["v"] <= res["main"]["method"]["hi"]
    assert res["main"]["topic"]["v"] < 3 and res["main"]["model"]["p"] > 0.01
    assert res["fact"]["v"] > 10 and res["fact"]["p"] < 0.001
    assert all(st["v"] >= -1e-9 for st in res["pairs"].values())
    assert res["pairs"]["method", "model"]["v"] < 2


def test_constant_scores_have_no_correlation_or_factor_importance():
    rows = [observed(str(i), direct=100, reasoning=float(i), common=100) for i in range(20)]
    assert R.correlation(rows, "direct", "reasoning") is None
    assert R.factor_analysis(rows) is None


def test_adjustment_removes_a_link_due_to_method_differences():
    rows = []
    for i in range(40):
        for method, shift in (("ft", 0), ("lora", 100)):
            rows.append(observed(str(i), method, direct=shift + (i % 2), reasoning=shift + (i // 2) % 2))
    assert R.correlation(rows, "direct", "reasoning")["r"] > 0.99
    assert abs(R.correlation(rows, "direct", "reasoning", True)["r"]) < 0.01


def test_conditional_groups_exclude_unobserved_retraction():
    rows = [observed("a", direct=100, surface=100, reasoning=20),
            observed("b", direct=100, retraction=100, surface=100, reasoning=80)]
    card = R.conditional_card(rows)
    groups = card["chart"]["rows"]
    assert groups[-1]["values"][:2] == [100, 80]
    assert all(g["values"] == [None, None, None] for g in groups[:-1])
    assert groups[-1]["lo"] == [None, None, None]


def test_unavailable_validation_grid_is_explicit():
    with tempfile.TemporaryDirectory() as directory, mock.patch.object(R, "DOCS", Path(directory)):
        card = R.tuning_card()
    assert "unavailable" in card["answer"]
    assert card["chart"] is None


def test_counterfactual_cloud_preserves_gate_failure_and_recorded_pick():
    with tempfile.TemporaryDirectory() as directory, mock.patch.object(R, "DOCS", Path(directory)):
        row = dict(method="ft", model="qwen3-4b", run="bad", passes_plan_gates="False", settings="{}",
                   locality_pct=20, known_derived_pct=90, paraphrase_pct=80, cross_lingual_pct=60,
                   logical_consistency_pct=50, objective_pct=70)
        with (Path(directory) / "step2_metrics.csv").open("w") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(row))
            writer.writeheader()
            writer.writerow(row)
        (Path(directory) / "step2_analysis.json").write_text('{"selected": [{"run": "bad"}]}')
        point = R.tuning_card()["chart"]["points"][0]
    assert not point["eligible"]
    assert point["selected"]
    assert point["invariance"] == 70
