"""Main-results coverage distinguishes unique questions from model answers."""
from unittest import mock

import results_headlines as RH


def row(record="a", query="direct", method="ft", model="qwen3-4b", prior="knew", **extra):
    # Real rows carry every factor (results_headlines.rows); unset ones are n/a here.
    return {**{k: RH.NA for k in RH.FACTOR_KEYS}, "record": record, "query": query, "method": method, "model": model, "prior": prior,
            "operation": "replace", "qtype": "direct", "kind": "concept", "topic": "people",
            "revision": "base", "score": 1, "bits": RH.BIT["rewrite"], **extra}


def test_query_count_deduplicates_runs_but_not_records():
    rows = [row(), row(method="lora"), row(model="smollm3-3b", score=None), row(record="b")]
    assert RH.answer_counts(rows) == {"records": 2, "queries": 2, "judged_answers": 4, "runs": 3}
    assert RH.answer_counts([]) == {"records": 0, "queries": 0, "judged_answers": 0, "runs": 0}


def test_filter_counts_keep_locality_and_count_included_queries_once():
    rows = [row(), row(model="smollm3-3b", prior="already"), row(query="paraphrase", prior="didnt"),
            row(query="unrelated_near", prior=RH.NA, qtype="unrelated_near")]
    with mock.patch.object(RH, "rows", return_value=rows):
        counts = RH._answers(RH.DEFAULT_SOURCE)["before_counts"]
    assert set(counts) == {"not_edit", "knew", "all"}
    assert counts["not_edit"]["judged_answers"] == 3
    assert counts["not_edit"]["queries"] == 3
    assert counts["knew"]["judged_answers"] == 2
    assert counts["knew"]["queries"] == 2
    assert counts["all"]["judged_answers"] == 4
    assert counts["all"]["queries"] == 3
