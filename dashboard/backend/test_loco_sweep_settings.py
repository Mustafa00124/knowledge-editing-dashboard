"""LoCo's implicit all-layer default must also be visible to sweep validation."""
import unittest

import hparam_sweeps


class LoCoSweepSettingsTests(unittest.TestCase):
    def test_layer_default_is_explicit_for_every_loco_config(self):
        for path in (hparam_sweeps.HPARAMS_DIR / "LoCo").glob("*.yaml"):
            with self.subTest(model=path.stem):
                settings = {r["key"]: r for r in hparam_sweeps.effective_settings("loco", path.stem)}
                self.assertEqual(settings["layers"]["value"], [])
                self.assertTrue(settings["layers"]["editable"])

    def test_learning_rate_sweep_preserves_selected_layers(self):
        rates = [2e-4, 3e-4, 4e-4, 5e-4, 6e-4, 7e-4, 8e-4, 1e-3]
        for model, start in [("qwen3-4b", 9), ("smollm3-3b", 0)]:
            layers = list(range(start, start + 18))
            with self.subTest(model=model):
                request = {
                    "investigation": "portability", "design": "grid",
                    "methods": {"loco": {"lr": rates}},
                    "fixed": {"loco": {model: {"layers": layers}}},
                    "models": [model], "data_paths": ["datasets/SidsDataset/dev"],
                    "split": "dev", "ds_size": "full", "edit_mode": "single",
                }
                _, _, runs, skipped = hparam_sweeps.plan(request)
                self.assertFalse(skipped)
                self.assertEqual(len(runs), len(rates))
                self.assertEqual([r["overrides"]["lr"] for r in runs], rates)
                for run in runs:
                    self.assertEqual(run["fixed"]["layers"], layers)


if __name__ == "__main__":
    unittest.main()
