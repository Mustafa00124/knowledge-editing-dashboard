"""Durable FIFO shared by the dashboard and independent one-GPU Slurm tasks."""
import contextlib
import datetime
import json
import os
from pathlib import Path
import re
import shlex
import signal
import sqlite3
import subprocess
import sys
import time
import traceback
import uuid

import config


def database():
    return config.SUBMITTED_SBATCH_DIR / "pool.sqlite"


@contextlib.contextmanager
def transaction(path, write=False):
    with contextlib.closing(sqlite3.connect(path, timeout=30)) as conn, conn:
        conn.row_factory = sqlite3.Row
        if write:
            conn.execute("BEGIN IMMEDIATE")
        yield conn


def enqueue(script, logs, name, resources):
    task = "pool-" + uuid.uuid4().hex[:16]
    group = json.dumps([int(resources.get("cpus_per_task", 2)), resources.get("mem", "32G")])
    with transaction(database(), True) as c:
        c.execute("""CREATE TABLE IF NOT EXISTS tasks(
            id TEXT PRIMARY KEY, profile TEXT, script TEXT, log TEXT, queued REAL,
            state TEXT DEFAULT 'PENDING', parent TEXT, gpu TEXT, started REAL, ended REAL, code INTEGER)""")
        c.execute("CREATE INDEX IF NOT EXISTS state_idx ON tasks(state)")
        c.execute("""CREATE TABLE IF NOT EXISTS parents(
            id TEXT PRIMARY KEY, profile TEXT, size INTEGER, submitted REAL)""")
        c.execute("INSERT INTO tasks(id,profile,script,log,queued) VALUES(?,?,?,?,?)",
                  (task, group, str(script), str(logs / f"{name}_{task}"), time.time()))
    return task


def statuses(ids):
    ids = [i for i in ids if i.startswith("pool-")]
    result = {}
    if not ids or not database().exists():
        return result
    with transaction(database()) as c:
        for start in range(0, len(ids), 500):
            chunk = ids[start:start+500]
            for row in c.execute("SELECT * FROM tasks WHERE id IN (" + ",".join("?" * len(chunk)) + ")", chunk):
                elapsed = int((row["ended"] or time.time()) - row["started"]) if row["started"] else None
                result[row["id"]] = dict(state=row["state"], parent_id=row["parent"], gpu=row["gpu"],
                    elapsed=str(datetime.timedelta(seconds=elapsed)) if elapsed is not None else None,
                    exit_code=f"{row['code']}:0" if row["code"] is not None else None)
    return result


def cancel(ids):
    with transaction(database(), True) as c:
        c.executemany("""UPDATE tasks SET state=CASE state WHEN 'PENDING' THEN 'CANCELLED'
                      ELSE 'COMPLETING' END WHERE id=? AND state IN ('PENDING','RUNNING')""",
                      [(i,) for i in ids])


def claim(path, profile, parent, gpu):
    with transaction(path, True) as c:
        row = c.execute("SELECT * FROM tasks WHERE state='PENDING' AND profile=? ORDER BY rowid LIMIT 1",
                        (profile,)).fetchone()
        if row:
            c.execute("UPDATE tasks SET parent=?,gpu=?,started=?,state='RUNNING' WHERE id=?",
                      (parent, gpu, time.time(), row["id"]))
        return row


def execute(path, row):
    with open(row["log"] + ".out", "a") as out, open(row["log"] + ".err", "a") as err:
        print("Slurm", os.environ["SLURM_JOB_ID"], "rank", os.environ["SLURM_PROCID"],
              "CUDA_VISIBLE_DEVICES", os.environ["CUDA_VISIBLE_DEVICES"], file=out, flush=True)
        try:
            proc = subprocess.Popen(["bash", row["script"]], stdout=out, stderr=err, start_new_session=True)
            while proc.poll() is None:
                try:
                    proc.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    with transaction(path) as c:
                        state = c.execute("SELECT state FROM tasks WHERE id=?", (row["id"],)).fetchone()[0]
                    if state == "COMPLETING":
                        os.killpg(proc.pid, signal.SIGTERM)
                        try:
                            proc.wait(timeout=10)
                        except subprocess.TimeoutExpired:
                            os.killpg(proc.pid, signal.SIGKILL)
                            proc.wait()
            return proc.returncode
        except OSError:
            traceback.print_exc(file=err)
            return 1


def worker(path, profile):
    visible = os.environ.get("CUDA_VISIBLE_DEVICES", "")
    if not visible or "," in visible:
        raise RuntimeError(f"Expected one GPU per worker, got {visible!r}")
    rank = int(os.environ["SLURM_PROCID"])
    # AAIL reports the first SLURM_STEP_GPUS value to both tasks. With
    # single:1 on one node each rank uses the corresponding allocation GPU.
    devices = os.environ.get("SLURM_JOB_GPUS", "").split(",")
    gpu = devices[rank] if rank < len(devices) and devices[rank] else visible
    while (row := claim(path, profile, os.environ["SLURM_JOB_ID"], gpu)):
        code = execute(path, row)
        with transaction(path, True) as c:
            c.execute("""UPDATE tasks SET state=CASE state WHEN 'COMPLETING' THEN 'CANCELLED'
                         ELSE ? END, ended=?,code=? WHERE id=?""",
                      ("FAILED" if code else "COMPLETED", time.time(), code, row["id"]))


def sizes(count, slots, free):
    """Prefer pairs, taking a single when that fills the last free GPU."""
    while slots and count:
        size = 1 if count == 1 or (free == 1 and count < slots * 2) else 2
        yield size
        count -= size
        free -= size
        slots -= 1


def submit(profile, size):
    cpus, mem = json.loads(profile)
    root = database().parent
    script = root / f"pool_{uuid.uuid4().hex}.sbatch"
    command = shlex.join([sys.executable, str(Path(__file__).resolve()), str(database()), profile])
    script.write_text(f"""#!/bin/bash
#SBATCH --job-name=ke_pool
#SBATCH --partition=AAIL
#SBATCH --nodes=1
#SBATCH --ntasks={size}
#SBATCH --cpus-per-task={cpus}
#SBATCH --mem={int(mem[:-1])*size}{mem[-1]}
#SBATCH --gres=gpu:{size}
#SBATCH --output={root}/pool_%j.log
set -eu
exec srun --exact --ntasks={size} --cpus-per-task={cpus} --gpus-per-task=1 --gpu-bind=single:1 --kill-on-bad-exit=0 {command}
""")
    result = subprocess.check_output(["sbatch", "--parsable", str(script)], text=True, timeout=30)
    parent = result.strip().split(";")[0]
    if not parent.isdigit():
        raise RuntimeError(f"Unexpected sbatch response {result!r}")
    return parent


def gpu_count(tres):
    match = re.search(r"\bgres/gpu=(\d+)", tres)
    return int(match[1]) if match else 0


def retire(c, job, profile, size, created):
    # An allocation can be killed between claim and completion. Never rerun
    # partially written experiments automatically.
    c.execute("""UPDATE tasks SET state=CASE state WHEN 'COMPLETING' THEN 'CANCELLED'
              ELSE 'FAILED' END, ended=? WHERE parent=? AND state IN ('RUNNING','COMPLETING')""",
              (time.time(), job))
    if not c.execute("SELECT 1 FROM tasks WHERE parent=? LIMIT 1", (job,)).fetchone():
        # A broken srun / environment must not cause an endless resubmit loop.
        # Only attribute startup errors to work already waiting at submission.
        rows = c.execute("""SELECT id,log FROM tasks WHERE state='PENDING' AND profile=?
                         AND queued<=? ORDER BY rowid LIMIT ?""", (profile, created, size)).fetchall()
        if rows:
            state = subprocess.check_output(["sacct", "-X", "-n", "-j", job, "-o", "State"],
                                            text=True, timeout=10).strip()
            if state.startswith(("FAILED", "NODE_FAIL", "TIMEOUT", "OUT_OF_ME", "BOOT_FAIL")):
                for task, log in rows:
                    with open(log + ".err", "a") as err:
                        print(f"Worker startup failed. See {database().parent}/pool_{job}.log", file=err)
                    c.execute("UPDATE tasks SET state='FAILED',ended=?,parent=? WHERE id=?",
                              (time.time(), job, task))
    c.execute("DELETE FROM parents WHERE id=?", (job,))


def tick():
    path = database()
    if not path.exists():
        return
    with transaction(path) as c:
        if not (c.execute("SELECT 1 FROM parents LIMIT 1").fetchone() or
                c.execute("SELECT 1 FROM tasks WHERE state='PENDING' LIMIT 1").fetchone()):
            return
    listing = subprocess.check_output(["squeue", "--me", "-h", "-O",
                                       "JobID:30,StateCompact:5,tres-alloc:200"], text=True, timeout=15)
    live = {}
    for line in listing.splitlines():
        job, state, tres = line.split(maxsplit=2)
        live[job] = (state, gpu_count(tres))
    node = subprocess.check_output(["scontrol", "show", "node", "GPU57", "-o"], text=True, timeout=15)
    fields = dict(x.split("=", 1) for x in node.split() if "=" in x)
    capacity = min(8, gpu_count(fields["CfgTRES"]))
    free = capacity - gpu_count(fields.get("AllocTRES", ""))
    with transaction(path, True) as c:
        for parent in c.execute("SELECT * FROM parents").fetchall():
            job, profile, size, created = parent
            if job not in live:
                if time.time() - created < 30:
                    live[job] = ("PD", size)
                else:
                    retire(c, job, profile, size, created)
        waiting = {r[0]: r[1] for r in c.execute("""SELECT profile,count(*) FROM tasks
                   WHERE state='PENDING' GROUP BY profile ORDER BY min(rowid)""")}
        for job, profile, size, created in c.execute("SELECT * FROM parents ORDER BY rowid"):
            used = c.execute("SELECT count(*) FROM tasks WHERE parent=? AND state IN ('RUNNING','COMPLETING')",
                             (job,)).fetchone()[0]
            left = waiting.get(profile, 0)
            if live[job][0] == "PD" and not left:
                # Only cancel a still-pending allocation. A newly started worker may have claimed work.
                subprocess.run(["scancel", "--state=PENDING", job], timeout=10)
            waiting[profile] = max(0, left - (size - used))
        slots = max(0, 6 - len(live))
        budget = max(0, capacity - sum(n for _, n in live.values()))
        for profile, count in waiting.items():
            for size in sizes(min(count, budget), slots, free):
                parent = submit(profile, size)
                c.execute("INSERT INTO parents VALUES(?,?,?,?)", (parent, profile, size, time.time()))
                c.commit()
                c.execute("BEGIN IMMEDIATE")
                slots -= 1
                budget -= size
                free -= size


def dispatch():
    import slurm
    while True:
        time.sleep(5)
        try:
            with slurm._locked_gpu_lane():
                tick()
        except Exception:
            traceback.print_exc()


if __name__ == "__main__":
    worker(*sys.argv[1:])
