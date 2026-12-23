"""Main profiles must be reproducible and reach the dashboard unchanged."""
import json
import shlex
import unittest
from unittest.mock import patch

import dash
import make_main_configs as main


class MainProfiles(unittest.TestCase):
    def test_frozen_policy(self):
        generated = main.profiles()
        for name, profile in generated.items():
            self.assertEqual(json.loads((main.OUT / f"{name}.json").read_text()), profile)
        plan = json.loads((main.STUDY / "step6/three_way/plan.json").read_text())
        updates = {
            "loco/qwen3-4b": ("7A-02", dict(layers=list(range(3, 21)))),
            "lora/smollm3-3b": ("7A-11", dict(layers=list(range(18)), rank=16, lora_alpha=32)),
            "lora/llama-3.1-8b-instruct": ("7A-15", dict(layers=list(range(14)))),
            "rome/smollm3-3b": ("7C-29", dict(layers=[8])),
        }
        for pair, arms in plan.items():
            arm = "specific" if pair == "alphaedit/qwen3-4b" else "mild"
            choice = generated["shared"]["configs"][pair.replace("/", "|")]
            label, changes = updates.get(pair, (arm, {}))
            self.assertEqual(choice["arm"], label)
            self.assertEqual(choice["config"], dict(arms[arm], **changes))

    def test_dashboard_resolves_each_pair(self):
        for key, row in main.profiles()["shared"]["configs"].items():
            method, model = key.split("|")
            with self.subTest(key=key), patch.object(dash, "call") as api, patch.object(dash, "show"):
                dash.main(["--json", "launch", "run_experiment", "--main-config", "--dry-run",
                           "--", "--method", method, "--model", model])
                body = api.call_args.args[2]
                self.assertTrue(body["dry_run"])
                params = {}
                for item in body["extra_args"]:
                    flag, value = shlex.split(item)
                    self.assertEqual(flag, "--hparam")
                    name, raw = value.split("=", 1)
                    params[name] = json.loads(raw)
                self.assertEqual(params, row["config"])
                if method in ("ft", "lora"):
                    args = shlex.split(body["args"])
                    for name in ("lr", "num_steps"):
                        self.assertEqual(float(args[args.index("--" + name) + 1]), params[name])

    def test_reject_ambiguous_pair_or_manual_override(self):
        for extra in (["--method", "rome"], ["--lr=0.1"], ["--hparam", "rank=4"],
                      ["--model", "smollm3-3b"]):
            with patch.object(dash, "call") as api, self.assertRaises(SystemExit):
                dash.main(["launch", "run_experiment", "--main-config", "--dry-run",
                           "--", "--method", "lora", "--model", "qwen3-4b", *extra])
            api.assert_not_called()
