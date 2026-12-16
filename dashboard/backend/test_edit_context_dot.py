"""Saved control runs are visible on the dataset without entering editor aggregates."""
import json
import sys

import config
from test_sid_responses import Fixture, RECORD, payload, S

sys.path.insert(0, str(config.EXPERIMENTS_DIR / "run_experiment"))
import sid_evaluation as SE


class ControlDotTests(Fixture):
    def test_control_and_hints(self):
        key = "derived[0]"
        rec = RECORD
        q = next(q for q in SE.record_queries(rec) if q["key"] == key)
        answer = dict(question=q["question"], query_type=q["query_type"], format=q["format"],
                      language=q["language"], expected=SE.expected_fields(q), response="yes",
                      verdict={"label": "NEW"}, score=1, edit_context=SE.edit_context(rec))
        model = S.RUN_MODELS[0]
        folder = self.run_dir(config.MAIN_RESULTS_DIR / "run_experiment/runs", S.CONTROL, model,
                              [payload(0, {}), payload(1, {key: answer})])
        summary = folder / "summary.json"
        summary.write_text(json.dumps(dict(json.loads(summary.read_text()), split="test",
                                           data_path="datasets/SidsDataset/records")))
        hint = dict(kind="hinted", base_key=key, level="bridge", question="Given a bridge, ...",
                    response="no", score=0, verdict={"label": "OTHER"})
        (folder / "samples/sid_main_step_000001.json").write_text(json.dumps(
            {"records": [{"record_id": rec["id"], "probes": {"hinted": hint}}]}))
        self.assertFalse(S.pick_runs())
        dot = S.method_dots(S.CONTROL)["records"][rec["id"]]["queries"][key][model]
        self.assertEqual(dot["status"], "pass")
        detail = S.detail(S.CONTROL, model, rec["id"], key)
        self.assertEqual(detail["edit_context"], SE.edit_context(rec))
        self.assertEqual(detail["hints"], [hint])
        self.assertFalse(SE.compatible_answer(q, dict(answer, edit_context="Stale")))
