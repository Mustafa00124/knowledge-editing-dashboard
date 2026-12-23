"""Shared dashboard workers and dedicated Slurm jobs."""
import os
import sys
import time
import subprocess
import gpu_pool
import gpu_status
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import config
import db
import environment
import slurm


class GPUJobCapTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.patchers = [
            patch.object(config, "DB_PATH", self.root / "dashboard.db"),
            patch.object(config, "SUBMITTED_SBATCH_DIR", self.root / "submitted"),
            patch.object(config, "GPU_LANE_LOCK_PATH", self.root / ".gpu_lane.lock"),
            patch.object(environment, "scheduler", return_value="slurm"),
            patch.object(environment, "launch_blockers", return_value=[]),
            patch.object(environment, "runner_python", return_value="/usr/bin/python3"),
        ]
        for patcher in self.patchers:
            patcher.start()
            self.addCleanup(patcher.stop)
        db.init()
        self.next_job_id = 100

    def fake_sbatch(self, args, **kwargs):
        self.assertEqual(args[0], "sbatch")
        self.next_job_id += 1
        return subprocess.CompletedProcess(args, 0, f"Submitted batch job {self.next_job_id}\n", "")

    def config(self, gres="gpu:1"):
        exp_dir = self.root / "experiment"
        exp_dir.mkdir(exist_ok=True)
        return {
            "name": "experiment",
            "script": "run.py",
            "_dir": str(exp_dir),
            "fields": [],
            "resources": {"gres": gres},
        }

    def test_packing(self):
        for n, expected in enumerate([[], [1], [2], [2, 1], [2, 2], [2, 2, 1],
                                      [2, 2, 2], [2, 2, 2, 1], [2, 2, 2, 2]]):
            self.assertEqual(list(gpu_pool.sizes(n, 5, 8)), expected)
        self.assertEqual(list(gpu_pool.sizes(8, 2, 8)), [2, 2])

    def test_interactive_cap_and_restart(self):
        for index in range(12):
            slurm._submit_one(self.config(), {}, f"run_{index}")
        listing = "1 R cpu=2\n2 R cpu=4,gres/gpu=1"
        node = "CfgTRES=cpu=128,gres/gpu=8 AllocTRES=cpu=40,gres/gpu=5"
        with patch.object(subprocess, "check_output", side_effect=[listing, node, "3","4","5","6", listing,node]) as cmd:
            gpu_pool.tick()
            gpu_pool.tick()
        scripts = [Path(call.args[0][-1]).read_text() for call in cmd.call_args_list if call.args[0][0]=="sbatch"]
        self.assertEqual(len(scripts), 4)
        self.assertEqual(sum("--gres=gpu:2" in script for script in scripts), 3)
        self.assertTrue(all("--gpus-per-task=1" in script for script in scripts))

    def test_two_workers_refill_and_cancel(self):
        jobs = [slurm._submit_one(self.config(), {}, str(i)) for i in range(5)]
        for job, command in zip(jobs, ["sleep 60", "exit 4", "echo third", "echo fourth", "exit 0"]):
            Path(job["sbatch_path"]).write_text(command)
        ids = [job["job_id"] for job in jobs]
        slurm.cancel(ids[-1])
        with gpu_pool.transaction(gpu_pool.database()) as c:
            profile = c.execute("SELECT profile FROM tasks").fetchone()[0]
        def start(rank):
            env = dict(os.environ, SLURM_JOB_ID="42", SLURM_PROCID=str(rank),
                       CUDA_VISIBLE_DEVICES=str(rank), SLURM_JOB_GPUS="2,5", SLURM_STEP_GPUS="2")
            return subprocess.Popen([sys.executable, gpu_pool.__file__, str(gpu_pool.database()), profile], env=env)
        first = start(0)
        try:
            for _ in range(200):
                if slurm.sacct_status(ids[0])["state"] == "RUNNING":
                    break
                time.sleep(.05)
            second = start(1)
            self.assertEqual(second.wait(timeout=15), 0)
        finally:
            slurm.cancel_many(ids[:1])
            self.assertEqual(first.wait(timeout=15), 0)
        states = slurm.sacct_statuses(ids)
        self.assertEqual([states[i]["state"] for i in ids],
                         ["CANCELLED", "FAILED", "COMPLETED", "COMPLETED", "CANCELLED"])
        self.assertEqual([states[i]["gpu"] for i in ids[:4]], ["2","5","5","5"])
        self.assertIn("third", Path(jobs[2]["out_path"]).read_text())

    def test_dead_parent_and_startup_failure(self):
        jobs = [slurm._submit_one(self.config(), {}, str(i)) for i in range(3)]
        with gpu_pool.transaction(gpu_pool.database(), True) as c:
            profile = c.execute("SELECT profile FROM tasks").fetchone()[0]
            for parent, size in [("40", 1), ("41", 2)]:
                c.execute("INSERT INTO parents VALUES(?,?,?,?)", (parent, profile, size, time.time() + 1))
        gpu_pool.claim(gpu_pool.database(), profile, "40", "3")
        with patch.object(subprocess, "check_output", side_effect=["1 R cpu=2", "CfgTRES=gres/gpu=8", "FAILED"]), \
             patch.object(time, "time", return_value=time.time() + 40):
            gpu_pool.tick()
        for job in jobs:
            self.assertEqual(slurm.sacct_status(job["job_id"])["state"], "FAILED")
        self.assertIn("pool_41.log", Path(jobs[1]["err_path"]).read_text())

    def test_gpu_panel(self):
        jobs = [slurm._submit_one(self.config(), {}, str(i)) for i in range(3)]
        with gpu_pool.transaction(gpu_pool.database()) as c:
            profile = c.execute("SELECT profile FROM tasks").fetchone()[0]
        for device in (1, 3):
            gpu_pool.claim(gpu_pool.database(), profile, "42", str(device))
        node = dict(name="GPU57", state="MIXED", total=4, used={1, 3}, usage_known=True)
        allocations = {("GPU57", i): {"job_id": "42"} for i in (1, 3)}
        with patch.object(gpu_status, "_run", side_effect=["GPU57", "42|RUNNING|GPU57|None"]), \
             patch.object(gpu_status, "_node", return_value=node), \
             patch.object(gpu_status, "_allocations", return_value=allocations):
            result = gpu_status.snapshot(jobs)
        self.assertEqual(len(result["pending_jobs"]), 1)
        self.assertEqual(result["running_jobs"], 2)
        for index, device in enumerate((1, 3)):
            tile = result["nodes"][0]["gpus"][device]["job"]
            self.assertEqual(tile["job_id"], jobs[index]["job_id"])
            self.assertEqual(tile["parent_id"], "42")

    def test_after_ok_jobs_are_waited_for_alongside_the_lane(self):
        with patch.object(slurm.subprocess, "run", side_effect=self.fake_sbatch):
            first = [slurm._submit_one(self.config(), {}, f"run_{i}", after_ok=["77"]) for i in range(6)]
        scripts = [Path(r["sbatch_path"]).read_text() for r in first]
        self.assertIn("#SBATCH --dependency=afterok:77\n", scripts[0])
        self.assertIn("#SBATCH --dependency=afterany:101,afterok:77", scripts[5])

    def test_cpu_jobs_do_not_consume_gpu_lanes(self):
        with patch.object(slurm.subprocess, "run", side_effect=self.fake_sbatch):
            cpu = slurm._submit_one(self.config(""), {}, "cpu")
            gpu = slurm._submit_one(self.config(), {}, "gpu")

        self.assertNotIn("--dependency", Path(cpu["sbatch_path"]).read_text())
        self.assertNotIn("--dependency", Path(gpu["sbatch_path"]).read_text())
        lane, tail, _ = db.next_gpu_lane()
        self.assertEqual((lane, tail), (0, None))

    def test_old_lane_tails_are_kept_only_while_slurm_still_has_them(self):
        old = "2000-01-01T00:00:00+00:00"
        absent = subprocess.CompletedProcess([], 0, "", "")
        active = subprocess.CompletedProcess([], 0, "999\n", "")
        with patch.object(slurm.subprocess, "run", return_value=absent):
            self.assertIsNone(slurm._live_lane_tail("999", old))
        with patch.object(slurm.subprocess, "run", return_value=active):
            self.assertEqual(slurm._live_lane_tail("999", old), "999")
        # Long gone from slurmctld: squeue refuses the id instead of listing nothing.
        aged_out = subprocess.CompletedProcess([], 1, "", "slurm_load_jobs error: Invalid job id specified")
        with patch.object(slurm.subprocess, "run", return_value=aged_out):
            self.assertIsNone(slurm._live_lane_tail("999", old))
        broken = subprocess.CompletedProcess([], 1, "", "slurm_load_jobs error: Unable to contact slurm controller")
        with patch.object(slurm.subprocess, "run", return_value=broken):
            with self.assertRaises(RuntimeError):
                slurm._live_lane_tail("999", old)

    def test_experiment_never_gets_two_gpus(self):
        with self.assertRaisesRegex(RuntimeError, "only one GPU per job"):
            slurm._submit_one(self.config("gpu:2"), {}, "too_many")


if __name__ == "__main__":
    unittest.main()
