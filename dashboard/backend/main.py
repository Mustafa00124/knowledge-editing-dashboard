import json
import os
import re
import socket
import secrets
import sqlite3
import subprocess
import sys
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.gzip import GZipMiddleware
from starlette.responses import JSONResponse

import config
import datasets_reader
import survey_datasets
import downloads
import environment
import formal_freshness
import hparam_sweeps
import seed_sensitivity
import periodic
import in_context_reader
import model_audit_reader
import launches
import models_reader
import db
import gpu_status
import archive
import causal_tracing_reader
import mechanistic_reader
import registry
import results_reader
import results_headlines
import sid_responses
import sid_reasoning
import sigcache
import slurm
from schemas import ArchiveRequest, DownloadRequest, PromoteRequest, SubmitExperimentRequest, SweepRequest, SeedSensitivityRequest

app = FastAPI(title="Knowledge-Editing Dashboard")


@app.on_event("startup")
def _start_periodic():
    # Only in a served backend (uvicorn imported it), never under the tests.
    if "uvicorn" in sys.modules:
        if environment.scheduler() == "slurm":
            threading.Thread(target=slurm.gpu_pool.dispatch, name="gpu-pool", daemon=True).start()
        periodic.start()
        threading.Thread(target=_warm_caches, name="warm-caches", daemon=True).start()


def _warm_caches():
    """Fill the slow pages' caches in the background after a (re)start, so the
    first visit to the Datasets or Results page does not wait. Each is read
    back from disk (sigcache) when its inputs are unchanged."""
    import time
    import traceback
    jobs = [("datasets", lambda: datasets_reader.list_benchmarks()),
            ("method dots", lambda: sid_responses.all_method_dots()),
            ("formal status", get_sids_dataset_formal_status),
            ("audit status", lambda: model_audit_reader.audit_status(set(model_audit_reader.EDITED_MODELS))),
            ("answers", lambda: results_headlines.answers()),
            ("headlines", _warm_headlines)]
    for name, job in jobs:
        start = time.time()
        try:
            job()
            print(f"[warm] {name}: {time.time() - start:.1f}s", flush=True)
        except Exception:
            print(f"[warm] {name} failed:\n{traceback.format_exc()}", flush=True)


def _warm_headlines():
    import headline_cards
    headline_cards.headlines()

# Harmless even though the Vite dev proxy makes this same-origin in
# practice — keeps direct-to-backend requests (curl, debugging) working too.
# Compress JSON over 1 kB: the Datasets page's records (5 MB) and the
# Results page's answers shrink about tenfold, which matters over the ssh
# tunnel. Level 1 costs about 30 ms on the largest payload.
app.add_middleware(GZipMiddleware, minimum_size=1000, compresslevel=1)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

db.init()


# ---------------------------------------------------------------- auth
#
# Now reachable beyond GPU57's own loopback (see dashboard/README.md), so
# this stops a casual/opportunistic request from anyone else who can reach
# this IP on the cluster's internal network. It is a shared secret over
# plain HTTP on that internal hop, not real security against a targeted
# attacker with access to that network — good enough for "not wide open",
# not a substitute for putting this behind real auth if it ever needs to be
# reachable more broadly than that.

_TOKEN_PATH = config.DASHBOARD_DIR / "backend" / ".auth_token"
if _TOKEN_PATH.exists():
    AUTH_TOKEN = _TOKEN_PATH.read_text().strip()
else:
    AUTH_TOKEN = secrets.token_urlsafe(24)
    _TOKEN_PATH.write_text(AUTH_TOKEN)
    _TOKEN_PATH.chmod(0o600)

print(f"\n=== dashboard auth token (paste into the frontend once): {AUTH_TOKEN} ===\n", flush=True)

# A second token for agents (scripts/dash.py reads it). Requests with it are
# recorded as launched_by "agent", show as such on the progress sections,
# and cannot reach the routes in AGENT_BLOCKED or cancel what a person
# launched. See dashboard/AGENTS.md.
_AGENT_TOKEN_PATH = config.DASHBOARD_DIR / "backend" / ".agent_token"
if _AGENT_TOKEN_PATH.exists():
    AGENT_TOKEN = _AGENT_TOKEN_PATH.read_text().strip()
else:
    AGENT_TOKEN = secrets.token_urlsafe(24)
    _AGENT_TOKEN_PATH.write_text(AGENT_TOKEN)
    _AGENT_TOKEN_PATH.chmod(0o600)

# Where this backend answers, for agents on other nodes (scripts/dash.py).
if "uvicorn" in sys.modules:  # Test imports must not redirect clients to the test host.
    try:
        (config.DASHBOARD_DIR / "backend" / ".backend_url").write_text(
            f"http://{socket.getfqdn()}:{os.environ.get('DASHBOARD_PORT', '8000')}\n")
    except OSError:
        pass

# Changes that are the user's call: promoting a setting into the main
# configuration, deleting or archiving results, downloads, the hand-run
# queue, and hiding sweeps.
AGENT_BLOCKED = [
    ("POST", re.compile(r"^/api/hparams/promote$")),
    ("DELETE", re.compile(r"^/api/hparams/sweeps/")),
    ("POST", re.compile(r"^/api/hparams/sweeps/[^/]+/[^/]+/hide$")),
    ("POST", re.compile(r"^/api/downloads")),
    ("DELETE", re.compile(r"^/api/downloads/")),
    ("POST", re.compile(r"^/api/results/archive")),
    ("POST", re.compile(r"^/api/queue/")),
]


@app.middleware("http")
async def check_auth(request: Request, call_next):
    if request.url.path.startswith("/api"):
        token = request.headers.get("x-dashboard-token")
        if token == AUTH_TOKEN:
            request.state.role = "user"
        elif token == AGENT_TOKEN:
            request.state.role = "agent"
            if any(request.method == method and pattern.match(request.url.path) for method, pattern in AGENT_BLOCKED):
                return JSONResponse({"detail": "the agent token cannot do this; ask the user to do it in the dashboard"},
                                    status_code=403)
        else:
            return JSONResponse({"detail": "unauthorized"}, status_code=401)
    return await call_next(request)


def _role(request):
    return getattr(request.state, "role", "user")


def _require_owner(request, owner):
    """An agent may cancel or rerun only what an agent launched."""
    if _role(request) == "agent" and owner != "agent":
        raise HTTPException(403, "this was launched by the user; the agent token can only change agent launches")


@app.get("/api/whoami")
def whoami(request: Request):
    return {"role": _role(request)}


# ---------------------------------------------------------------- capabilities


@app.get("/api/capabilities")
def get_capabilities():
    """What this machine can run: scheduler, GPUs, and per experiment type
    whether launching is possible (and why not). Lets the page grey out
    Launch on a checkout without SLURM, a GPU or the experiment env."""
    return environment.capabilities(registry.list_experiment_types())


# ---------------------------------------------------------------- downloads


@app.get("/api/downloads")
def get_downloads():
    """Everything downloadable (components, datasets, models) with size and
    on-disk status, plus the download task list and free disk space."""
    return downloads.overview()


@app.post("/api/downloads")
def start_downloads(req: DownloadRequest):
    try:
        return downloads.start([item.model_dump() for item in req.items])
    except (KeyError, ValueError) as exc:
        raise HTTPException(400, str(exc).strip("'\""))


@app.get("/api/downloads/{task_id}/log")
def get_download_log(task_id: str):
    try:
        return {"log": downloads.log(task_id)}
    except KeyError:
        raise HTTPException(404, "no such download")


@app.delete("/api/downloads/{task_id}")
def cancel_download(task_id: str):
    try:
        downloads.cancel(task_id)
    except KeyError:
        raise HTTPException(404, "no such download")
    return downloads.task(task_id)


@app.post("/api/downloads/clear")
def clear_downloads():
    return {"removed": downloads.clear_finished()}


# ---------------------------------------------------------------- hyperparameters


@app.get("/api/hparams/investigations")
def get_investigations():
    """Each kind of setting, the methods that have it, and their current
    values and suggested sweep values per model."""
    return hparam_sweeps.catalog()


@app.get("/api/hparams/settings")
def get_held_settings(investigation: str, methods: str, models: str):
    """What a sweep holds constant: every other setting of the chosen
    methods per model, its effective value and source, the investigation
    that tunes it, and the best value that investigation found so far."""
    return hparam_sweeps.settings(investigation, [m for m in methods.split(",") if m],
                                  [m for m in models.split(",") if m])


@app.get("/api/seed-sensitivity/template")
def seed_sensitivity_template():
    return seed_sensitivity.template()


@app.get("/api/seed-sensitivity")
def seed_sensitivity_list():
    return seed_sensitivity.list_experiments()


@app.post("/api/seed-sensitivity")
def seed_sensitivity_launch(req: SeedSensitivityRequest, request: Request):
    try:
        if req.dry_run:
            return seed_sensitivity.plan(req.spec)
        return seed_sensitivity.launch(req.spec, req.expected_plan, _role(request))
    except PermissionError as exc:
        raise HTTPException(403, str(exc))
    except (ValueError, KeyError, OSError, TypeError) as exc:
        raise HTTPException(400, str(exc))


@app.get("/api/seed-sensitivity/{panel_id}")
def seed_sensitivity_report(panel_id: str):
    try:
        return seed_sensitivity.report(panel_id)
    except FileNotFoundError:
        raise HTTPException(404, "no such seed-sensitivity experiment")
    except ValueError as exc:
        raise HTTPException(400, str(exc))


@app.post("/api/seed-sensitivity/{panel_id}/retry-failed")
def seed_sensitivity_retry(panel_id: str, request: Request):
    try:
        _require_owner(request, seed_sensitivity.manifest(panel_id)['launched_by'])
        return seed_sensitivity.retry_failed(panel_id)
    except FileNotFoundError:
        raise HTTPException(404, "no such seed-sensitivity experiment")
    except ValueError as exc:
        raise HTTPException(400, str(exc))


@app.post("/api/hparams/estimate")
def estimate_sweep(req: SweepRequest):
    try:
        return hparam_sweeps.estimate(req.model_dump())
    except (KeyError, ValueError) as exc:
        raise HTTPException(400, str(exc).strip("'\""))


@app.post("/api/hparams/sweeps")
def launch_sweep(req: SweepRequest, request: Request):
    if _role(request) == "agent" and not req.label.strip():
        raise HTTPException(400, "give the sweep a label saying what it is for")
    try:
        return hparam_sweeps.launch(req.model_dump(), launched_by=_role(request))
    except (KeyError, ValueError) as exc:
        raise HTTPException(400, str(exc).strip("'\""))


@app.get("/api/hparams/sweeps")
def list_sweeps(investigation: Optional[str] = None, include_hidden: bool = False):
    return hparam_sweeps.list_sweeps(investigation, include_hidden)


@app.post("/api/hparams/sweeps/{investigation}/{sweep_id}/cancel")
def cancel_sweep(investigation: str, sweep_id: str, request: Request):
    try:
        _require_owner(request, hparam_sweeps.sweep_owner(investigation, sweep_id))
    except KeyError:
        raise HTTPException(404, "no such sweep")
    ids = [str(j["job_id"]) for j in db.list_jobs(include_cleared=True) if j.get("sweep_id") == hparam_sweeps.SWEEP_PREFIX + sweep_id]
    if not ids:
        raise HTTPException(404, "no such sweep")
    statuses = slurm.sacct_statuses(ids)
    active = [i for i in ids if statuses.get(i, {}).get("state") in ("PENDING", "RUNNING", "REQUEUED", "SUSPENDED")]
    return {"cancelled": len(active), "error": slurm.cancel_many(active) or None}


@app.get("/api/hparams/hidden-sweeps")
def get_hidden_sweep_count(investigation: Optional[str] = None):
    """How many sweeps are hidden, so a page can offer to show them without
    loading (and polling SLURM for) every one."""
    return {"hidden": hparam_sweeps.hidden_count(investigation)}


@app.post("/api/hparams/sweeps/{investigation}/clear-finished")
def clear_finished_sweeps(investigation: str):
    """Hide every sweep of an investigation with nothing queued or running."""
    return {"hidden": hparam_sweeps.hide_finished(investigation)}


@app.get("/api/hparams/sweeps/{investigation}/{sweep_id}")
def get_sweep_detail(investigation: str, sweep_id: str):
    """One sweep's request and every run's state, progress and scores."""
    try:
        return hparam_sweeps.sweep_detail(investigation, sweep_id)
    except KeyError:
        raise HTTPException(404, "no such sweep")


@app.get("/api/hparams/sweeps/{investigation}/{sweep_id}/effects")
def get_sweep_effects(investigation: str, sweep_id: str):
    """A factorial sweep's effects: main effects and two-factor interactions
    on rewrite, the fluency gate and edit time, with Lenth's margins."""
    try:
        return hparam_sweeps.effects(investigation, sweep_id)
    except KeyError:
        raise HTTPException(404, "no such sweep")
    except ValueError as exc:
        raise HTTPException(400, str(exc))


@app.post("/api/hparams/sweeps/{investigation}/{sweep_id}/hide")
def hide_sweep(investigation: str, sweep_id: str, hidden: bool = True):
    """Clear a finished sweep off the sweep lists (hidden=false brings it
    back). Its results stay on Results · Investigations."""
    try:
        return hparam_sweeps.set_hidden(investigation, sweep_id, hidden)
    except KeyError:
        raise HTTPException(404, "no such sweep")
    except ValueError as exc:
        raise HTTPException(409, str(exc))


@app.delete("/api/hparams/sweeps/{investigation}/{sweep_id}")
def delete_sweep(investigation: str, sweep_id: str):
    """Hide a finished sweep (moved to <investigation>/deleted/, not erased)."""
    try:
        return hparam_sweeps.delete_sweep(investigation, sweep_id)
    except KeyError:
        raise HTTPException(404, "no such sweep")
    except ValueError as exc:
        raise HTTPException(409, str(exc))


@app.post("/api/hparams/sweeps/{investigation}/{sweep_id}/rerun-failed")
def rerun_failed_sweep_runs(investigation: str, sweep_id: str, request: Request):
    """Resubmit a sweep's failed or cancelled runs with the same settings."""
    try:
        _require_owner(request, hparam_sweeps.sweep_owner(investigation, sweep_id))
    except KeyError:
        raise HTTPException(404, "no such sweep")
    try:
        return hparam_sweeps.rerun_failed(investigation, sweep_id)
    except FileNotFoundError:
        raise HTTPException(404, "no such sweep")


@app.get("/api/hparams/failures")
def get_sweep_failures():
    """Failed sweep runs across every investigation, with their errors."""
    return hparam_sweeps.failures()


@app.post("/api/hparams/failures/clear")
def clear_sweep_failures():
    """Clear the Failures view (kept in each sweep.json; a run that fails
    again after a rerun shows again)."""
    return hparam_sweeps.clear_failures()


@app.get("/api/hparams/results")
def get_sweep_results(investigation: str):
    return hparam_sweeps.results(investigation)


@app.post("/api/hparams/promote")
def promote_config(req: PromoteRequest):
    """Use a sweep run's settings as the main configuration for its
    method and model (rewrites that hparams file)."""
    try:
        return hparam_sweeps.promote(req.investigation, req.sweep_id, req.run)
    except KeyError:
        raise HTTPException(404, "no such run")
    except ValueError as exc:
        raise HTTPException(400, str(exc))


# ---------------------------------------------------------------- experiment types

@app.get("/api/experiment-types")
def get_experiment_types():
    return [{k: v for k, v in t.items() if k != "_dir"} for t in registry.list_experiment_types()]


# ---------------------------------------------------------------- experiments (jobs)
# All launch surfaces below ultimately call slurm._submit_one(), where the
# shared GPU pool handles ordinary AAIL runs.  Do not add a direct sbatch
# path here or in the hyperparameter routes, or it would bypass that cap.

def _output_target(exp_cfg, save_results):
    if save_results:
        return None, exp_cfg.get("out_root")
    testing_id = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%S-%f_UTC")
    return testing_id, str(config.TRIAL_RUNS_DIR / testing_id)

_job_progress = launches.job_progress


@app.post("/api/experiments")
def submit_experiment(req: SubmitExperimentRequest, request: Request):
    """Launch one run, or a sweep of runs over every field given more than
    one value. Takes fields as params ({field: [values]}) and/or as a
    command-line style args string; extra_args passes flags the experiment
    type has no field for. dry_run says what would run without submitting."""
    try:
        exp_cfg = registry.get_experiment_type(req.experiment_type)
    except KeyError:
        types = ", ".join(t["name"] for t in registry.list_experiment_types())
        raise HTTPException(404, f"unknown experiment type {req.experiment_type}; one of: {types}")

    role = _role(request)
    try:
        params, extra_args = launches.resolve_params(exp_cfg, req.params, req.args, req.extra_args,
                                                     allow_extra=bool(req.extra_args))
        investigation = launches.check_investigation(req.investigation, req.experiment_type, params)
        if any(not str(job).isdigit() for job in req.after_ok):
            raise ValueError("after_ok takes SLURM job ids")
        if role == "agent" and not req.label.strip() and not req.dry_run:
            raise ValueError("give the launch a label saying what it is for")
        if req.dry_run:
            return {"investigation": investigation, **launches.preview(
                exp_cfg, params, extra_args, None if req.save_results else "<trial run folder>")}
    except (ValueError, RuntimeError) as exc:
        raise HTTPException(400, str(exc))

    testing_id, out_root = _output_target(exp_cfg, req.save_results)
    try:
        results = slurm.submit_sweep(exp_cfg, params, out_root if testing_id else None, req.after_ok,
                                     extra_args=extra_args)
    except RuntimeError as e:
        raise HTTPException(500, str(e))

    sweep_id = secrets.token_hex(4) if len(results) > 1 else None
    batch_id = launches.new_batch_id()
    for result in results:
        db.insert_job(
            job_id=result["job_id"],
            experiment_type=req.experiment_type,
            run_name=result["run_name"],
            params=result["params"],
            sbatch_path=result["sbatch_path"],
            out_path=result["out_path"],
            err_path=result["err_path"],
            out_root=out_root,
            sweep_id=sweep_id,
            testing_id=testing_id,
            investigation=investigation,
            batch_id=batch_id,
            label=req.label,
            launched_by=role,
            note=req.note,
            extra_args=extra_args,
        )
    return {"launch_id": batch_id, "investigation": investigation, "sweep_id": sweep_id, "jobs": results}


UNKNOWN_STATUS = {"state": "UNKNOWN", "elapsed": None, "exit_code": None}


@app.get("/api/experiments")
def list_experiments(experiment_type: Optional[str] = None):
    jobs = [j for j in db.list_jobs() if not experiment_type or j["experiment_type"] == experiment_type]
    # One sacct call for the whole list rather than one per job: this table
    # is hundreds of rows deep now, and the per-job version spawned a
    # subprocess for every one of them.
    try:
        statuses = slurm.sacct_statuses([job["job_id"] for job in jobs]) if jobs else {}
    except (RuntimeError, OSError, subprocess.SubprocessError):
        statuses = {}
    out = []
    for job in jobs:
        try:
            exp_cfg = registry.get_experiment_type(job["experiment_type"])
        except KeyError:
            exp_cfg = {}
        out.append(
            {
                **job,
                "params": json.loads(job["params_json"]),
                "status": statuses.get(str(job["job_id"]), dict(UNKNOWN_STATUS)),
                "progress": _job_progress(job, exp_cfg),
            }
        )
    return out


@app.post("/api/experiments/clear")
def clear_experiments(experiment_type: Optional[str] = None):
    """Clear finished jobs off the job tables (kept in the database, logs
    and results untouched). Sweep jobs are cleared with their sweep."""
    jobs = [j for j in db.list_jobs()
            if (not experiment_type or j["experiment_type"] == experiment_type)
            and not (j.get("sweep_id") or "").startswith(hparam_sweeps.SWEEP_PREFIX)]
    try:
        return launches.clear_finished_jobs(jobs)
    except RuntimeError as exc:
        raise HTTPException(503, str(exc))


@app.get("/api/experiments/{job_id}")
def get_experiment(job_id: str):
    job = db.get_job(job_id)
    if not job:
        raise HTTPException(404, "job not found")
    try:
        exp_cfg = registry.get_experiment_type(job["experiment_type"])
    except KeyError:
        exp_cfg = {}
    return {
        **job,
        "params": json.loads(job["params_json"]),
        "status": slurm.sacct_status(job_id),
        "progress": _job_progress(job, exp_cfg),
        "log_tail": slurm.tail_file(job["out_path"]),
        "err_tail": slurm.tail_file(job["err_path"]),
    }


@app.delete("/api/experiments/{job_id}")
def cancel_experiment(job_id: str, request: Request):
    job = db.get_job(job_id)
    if not job:
        raise HTTPException(404, "job not found")
    _require_owner(request, job.get("launched_by") or "user")
    slurm.cancel(job_id)
    return {"ok": True}


# ---------------------------------------------------------------- launches
# Every batch submitted at once (a sweep, or an experiment submission), with
# progress: what each investigation page's progress section and the agent
# CLI show. See launches.py.

@app.get("/api/launches")
def get_launches(investigation: Optional[str] = None, active: bool = False, days: int = 7, limit: int = 50):
    """Newest first. investigation=main lists main experiments; active=true
    only launches with queued or running jobs; days bounds finished ones."""
    return launches.list_launches(investigation, active_only=active, days=days, limit=limit)


@app.post("/api/launches/clear")
def clear_launches(investigation: Optional[str] = None):
    """Clear an investigation's finished launches off its progress section."""
    try:
        return launches.clear_finished(investigation)
    except RuntimeError as exc:
        raise HTTPException(503, str(exc))


@app.get("/api/launches/summary")
def get_launches_summary():
    """Active launches, running and waiting runs per investigation."""
    return launches.summary()


@app.get("/api/launches/{launch_id}")
def get_launch(launch_id: str):
    try:
        return launches.detail(launch_id)
    except KeyError:
        raise HTTPException(404, "no such launch")


@app.post("/api/launches/{launch_id}/cancel")
def cancel_launch(launch_id: str, request: Request):
    try:
        _require_owner(request, launches.owner(launch_id))
        return launches.cancel(launch_id)
    except KeyError:
        raise HTTPException(404, "no such launch")


# ---------------------------------------------------------------- queue (8 fixed cards)
#
# A config chosen in the New Experiment drawer is *staged* onto a slot, not
# submitted immediately - sbatch only runs once Launch is clicked on that
# slot's card. A slot is exactly one of: empty, staged (configured, not
# launched), running, completed, or failed (any job in it failed).

FAIL_STATES = {"FAILED", "CANCELLED", "TIMEOUT", "OUT_OF_MEMORY", "NODE_FAIL", "REVOKED", "PREEMPTED", "BOOT_FAIL", "DEADLINE"}

# States a scancel would still act on. PENDING counts: a job sitting in the
# queue waiting for a GPU is just as cancellable as one already running.
ACTIVE_STATES = {"RUNNING", "PENDING", "COMPLETING", "CONFIGURING", "REQUEUED", "RESIZING", "SUSPENDED"}
_rerun_lock = threading.Lock()
_pause_lock = threading.Lock()


def _slot_view(slot_index, slot_jobs=None, statuses=None):
    slot = db.get_slot(slot_index)
    jobs = []
    for job in (db.jobs_for_slot(slot_index) if slot_jobs is None else slot_jobs):
        try:
            exp_cfg = registry.get_experiment_type(job["experiment_type"])
        except KeyError:
            exp_cfg = {}
        jobs.append(
            {
                **job,
                "params": json.loads(job["params_json"]),
                "status": slurm.sacct_status(job["job_id"]) if statuses is None else statuses[str(job["job_id"])],
                "progress": _job_progress(job, exp_cfg),
            }
        )

    retried_by = {str(job["retry_of"]): job["job_id"] for job in jobs if job.get("retry_of")}
    for job in jobs:
        job["retried_by"] = retried_by.get(str(job["job_id"]))
    current_jobs = [job for job in jobs if not job["retried_by"]]

    staged = None
    if slot and slot.get("experiment_type"):
        staged = {"experiment_type": slot["experiment_type"], "params": json.loads(slot["params_json"]), "save_results": bool(slot["save_results"])}

    if slot and slot.get("paused") and current_jobs:
        status = "paused"
    elif current_jobs:
        states = [j["status"]["state"] for j in current_jobs]
        if any(s in ACTIVE_STATES for s in states):
            status = "running"
        elif any(s in FAIL_STATES for s in states):
            status = "failed"
        elif all(s == "COMPLETED" for s in states):
            status = "completed"
        else:
            status = "running"
    elif staged:
        status = "staged"
    else:
        status = "empty"

    return {"slot_index": slot_index, "status": status, "staged": staged, "jobs": jobs}


@app.get("/api/queue")
def get_queue():
    jobs_by_slot = [db.jobs_for_slot(i) for i in range(db.NUM_SLOTS)]
    try:
        statuses = slurm.sacct_statuses(job["job_id"] for jobs in jobs_by_slot for job in jobs)
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as e:
        raise HTTPException(503, f"Could not read SLURM queue status: {e}")
    return [_slot_view(i, jobs, statuses) for i, jobs in enumerate(jobs_by_slot)]


# Per-GPU VRAM for this node. SLURM reports how many GPUs a node has but not
# how much memory each one holds, so this comes from the most recent run that
# recorded gpu_mem_total_mb. Cached because it describes the hardware, which
# does not change while the dashboard is up.
_gpu_capacity_mb = None


def _latest_metrics(job):
    """Latest checkpoint row for a db job row, or None if it has none yet."""
    try:
        exp_cfg = registry.get_experiment_type(job["experiment_type"])
    except KeyError:
        exp_cfg = {}
    return _job_progress(job, exp_cfg)["latest_metrics"]


def _gpu_capacity(jobs):
    global _gpu_capacity_mb
    if _gpu_capacity_mb:
        return _gpu_capacity_mb
    recent = sorted(jobs, key=lambda j: j["submitted_at"] or "", reverse=True)[:12]
    for job in recent:
        total = (_latest_metrics(job) or {}).get("gpu_mem_total_mb")
        if total:
            _gpu_capacity_mb = total
            break
    return _gpu_capacity_mb


@app.get("/api/queue/gpu-status")
def get_gpu_status():
    types = registry.list_experiment_types()
    partition = types[0].get("resources", {}).get("partition", "AAIL") if types else "AAIL"
    try:
        jobs = db.list_jobs()
        return gpu_status.snapshot(
            jobs,
            partition,
            metrics_for=_latest_metrics,
            gpu_memory_total_mb=_gpu_capacity(jobs),
        )
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as e:
        source = "SLURM" if environment.scheduler() == "slurm" else "local"
        raise HTTPException(503, f"Could not read {source} GPU status: {e}")


@app.post("/api/queue/{slot_index}/stage")
def stage_queue_slot(slot_index: int, req: SubmitExperimentRequest):
    if not 0 <= slot_index < db.NUM_SLOTS:
        raise HTTPException(404, "no such slot")
    current_status = _slot_view(slot_index)["status"]
    if current_status in {"running", "paused"}:
        raise HTTPException(409, f"that slot is currently {current_status} - use its controls or pick another slot")
    try:
        registry.get_experiment_type(req.experiment_type)
    except KeyError:
        raise HTTPException(404, f"unknown experiment type {req.experiment_type}")
    if "evaluation_modes" in req.params:
        try:
            choices = req.params["evaluation_modes"]
            if len(choices) != 1:
                raise ValueError("Evaluation modes must be one combined selection, not a sweep")
            registry.validate_modes(choices[0])
        except ValueError as exc:
            raise HTTPException(400, str(exc))
    # Restaging over a finished (completed/failed) slot just un-links its
    # old jobs from this card's display - their rows/results are untouched.
    db.clear_slot_jobs(slot_index)
    db.set_slot_paused(slot_index, False)
    db.stage_slot(slot_index, req.experiment_type, req.params, req.save_results)
    return _slot_view(slot_index)


# A hyperparameter sweep staged on a card: its spec (hparam_sweeps.plan) is
# stored as the slot's params, with the run count worked out at staging.
SWEEP_SLOT_TYPE = "hparam_sweep"


def _is_sweep_job(job):
    return (job.get("sweep_id") or "").startswith(hparam_sweeps.SWEEP_PREFIX)


def _resubmit_sweep_jobs(jobs, slot_index):
    """Rerun or resume a card's sweep jobs through the sweep, so each keeps
    its run name and sweep.json follows it. Returns (new job ids, error)."""
    submitted, errors = [], []
    groups = {}
    for job in jobs:
        groups.setdefault((job["investigation"], job["batch_id"]), []).append(job["job_id"])
    for (investigation, sweep_id), ids in groups.items():
        try:
            result = hparam_sweeps.resubmit(investigation, sweep_id, ids, queue_slot=slot_index)
        except (OSError, ValueError, RuntimeError, sqlite3.Error) as exc:
            errors.append(str(exc))
            continue
        submitted += result["submitted"]
        errors += [f"{e['run_name']}: {e['error']}" for e in result["errors"]]
    return submitted, "; ".join(errors) or None


@app.post("/api/queue/{slot_index}/stage-sweep")
def stage_sweep_on_queue_slot(slot_index: int, spec: dict):
    """Stage a hyperparameter sweep on a card, like any other experiment:
    it is planned now (so a bad spec fails here) and submitted on Launch."""
    if not 0 <= slot_index < db.NUM_SLOTS:
        raise HTTPException(404, "no such slot")
    current_status = _slot_view(slot_index)["status"]
    if current_status in {"running", "paused"}:
        raise HTTPException(409, f"that slot is currently {current_status} - use its controls or pick another slot")
    spec = {k: v for k, v in spec.items() if k != "planned_runs"}
    try:
        _, inv, runs, skipped = hparam_sweeps.plan(json.loads(json.dumps(spec)))
    except ValueError as exc:
        raise HTTPException(400, str(exc))
    if not runs:
        raise HTTPException(400, "nothing to run: every point was skipped" if skipped else "choose at least one value")
    db.clear_slot_jobs(slot_index)
    db.set_slot_paused(slot_index, False)
    db.stage_slot(slot_index, SWEEP_SLOT_TYPE, {**spec, "planned_runs": len(runs), "investigation_label": inv["label"]})
    return _slot_view(slot_index)


@app.post("/api/queue/{slot_index}/launch")
def launch_queue_slot(slot_index: int):
    if not 0 <= slot_index < db.NUM_SLOTS:
        raise HTTPException(404, "no such slot")
    slot = db.get_slot(slot_index)
    if not slot or not slot.get("experiment_type"):
        raise HTTPException(400, "nothing staged in that slot")

    if slot["experiment_type"] == SWEEP_SLOT_TYPE:
        spec = {k: v for k, v in json.loads(slot["params_json"]).items()
                if k not in ("planned_runs", "investigation_label")}
        try:
            result = hparam_sweeps.launch(spec, launched_by="user", queue_slot=slot_index)
        except ValueError as exc:
            raise HTTPException(400, str(exc))
        if not result["submitted"]:
            raise HTTPException(500, "; ".join(e["error"] for e in result["errors"]) or "nothing was submitted")
        db.clear_slot_staged(slot_index)
        return {**_slot_view(slot_index), "launch_errors": result["errors"]}

    try:
        exp_cfg = registry.get_experiment_type(slot["experiment_type"])
    except KeyError:
        raise HTTPException(
            404,
            f"experiment type {slot['experiment_type']!r} is no longer registered - clear this slot and reconfigure",
        )
    raw_params = json.loads(slot["params_json"])
    testing_id, out_root = _output_target(exp_cfg, bool(slot["save_results"]))
    try:
        results = slurm.submit_sweep(exp_cfg, raw_params, out_root if testing_id else None)
    except RuntimeError as e:
        raise HTTPException(500, str(e))

    sweep_id = secrets.token_hex(4) if len(results) > 1 else None
    for result in results:
        db.insert_job(
            job_id=result["job_id"],
            experiment_type=slot["experiment_type"],
            run_name=result["run_name"],
            params=result["params"],
            sbatch_path=result["sbatch_path"],
            out_path=result["out_path"],
            err_path=result["err_path"],
            out_root=out_root,
            sweep_id=sweep_id,
            queue_slot=slot_index,
            testing_id=testing_id,
        )
    db.clear_slot_staged(slot_index)
    return _slot_view(slot_index)


@app.post("/api/queue/{slot_index}/rerun-failed")
def rerun_failed_queue_slot(slot_index: int):
    """Retry only failed terminal attempts, keeping prior jobs and results visible."""
    if not 0 <= slot_index < db.NUM_SLOTS:
        raise HTTPException(404, "no such slot")
    with _rerun_lock:
        view = _slot_view(slot_index)
        if view["status"] == "paused":
            raise HTTPException(409, "resume this paused slot before rerunning failures")
        current = [job for job in view["jobs"] if not job["retried_by"]]
        if view["staged"] or not current:
            raise HTTPException(409, "this slot has no launched jobs to rerun")
        if any(job["status"]["state"] in ACTIVE_STATES | {"UNKNOWN"} for job in current):
            raise HTTPException(409, "wait for all jobs in this slot to finish before rerunning failures")
        failed = [job for job in current if job["status"]["state"] in FAIL_STATES]
        if not failed:
            raise HTTPException(409, "this slot has no failed jobs to rerun")
        if all(_is_sweep_job(job) for job in failed):
            submitted, error = _resubmit_sweep_jobs(failed, slot_index)
            if error and not submitted:
                raise HTTPException(500, error)
            return {**_slot_view(slot_index), "rerun_submitted": submitted, "rerun_error": error}
        types = {job["experiment_type"] for job in failed}
        trial_modes = {bool(job["testing_id"]) for job in failed}
        if len(types) != 1 or len(trial_modes) != 1:
            raise HTTPException(409, "failed jobs on this card have incompatible configurations")
        experiment_type = types.pop()
        try:
            exp_cfg = registry.get_experiment_type(experiment_type)
        except KeyError:
            raise HTTPException(404, f"experiment type {experiment_type!r} is no longer registered")

        is_trial = trial_modes.pop()
        testing_id, trial_root = _output_target(exp_cfg, not is_trial)
        batch = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
        sweep_id = secrets.token_hex(4) if len(failed) > 1 else None
        submitted = []
        error = None
        for job in failed:
            base_name = re.sub(r"_rerun\d{8}T\d{12}_\d+$", "", job["run_name"] or f"job_{job['job_id']}")
            run_name = f"{base_name}_rerun{batch}_{job['job_id']}"
            out_root = trial_root if is_trial else job["out_root"] or exp_cfg.get("out_root")
            try:
                result = slurm.submit_exact(exp_cfg, job["params"], run_name, out_root)
                try:
                    db.insert_job(
                        job_id=result["job_id"], experiment_type=experiment_type,
                        run_name=result["run_name"], params=result["params"],
                        sbatch_path=result["sbatch_path"], out_path=result["out_path"],
                        err_path=result["err_path"], out_root=out_root,
                        sweep_id=sweep_id, queue_slot=slot_index,
                        testing_id=testing_id, retry_of=job["job_id"],
                    )
                except sqlite3.Error:
                    slurm.cancel(result["job_id"])
                    raise
                submitted.append(result["job_id"])
            except (RuntimeError, OSError, sqlite3.Error) as exc:
                error = str(exc)
                break
        if error and not submitted:
            raise HTTPException(500, error)
        return {**_slot_view(slot_index), "rerun_submitted": submitted, "rerun_error": error}


@app.post("/api/queue/{slot_index}/pause")
def pause_queue_slot(slot_index: int):
    """Stop this card's unfinished SLURM jobs and remember which attempts
    Play must restart. This deliberately frees their allocations; it is not
    `scontrol suspend`, which would leave their GPUs occupied."""
    if not 0 <= slot_index < db.NUM_SLOTS:
        raise HTTPException(404, "no such slot")
    with _pause_lock:
        view = _slot_view(slot_index)
        if view["status"] == "paused":
            return view
        current = [job for job in view["jobs"] if not job["retried_by"]]
        active = [job for job in current if job["status"]["state"] in ACTIVE_STATES]
        if not active:
            raise HTTPException(409, "nothing running or queued in that slot")
        job_ids = [job["job_id"] for job in active]
        # Persist intent before scancel. If the backend dies between these
        # operations the card still knows which attempts Play should restart.
        db.mark_pause_requested(job_ids)
        db.set_slot_paused(slot_index, True)
        err = slurm.cancel_many(job_ids)
        return {**_slot_view(slot_index), "pause_requested": job_ids, "scancel_error": err or None}


@app.post("/api/queue/{slot_index}/resume")
def resume_queue_slot(slot_index: int):
    """Restart only attempts interrupted by Pause, from their original
    resolved settings. The runner has metric checkpoints, not restorable
    execution state, so every replacement starts that experiment over."""
    if not 0 <= slot_index < db.NUM_SLOTS:
        raise HTTPException(404, "no such slot")
    with _pause_lock:
        view = _slot_view(slot_index)
        if view["status"] != "paused":
            raise HTTPException(409, "that slot is not paused")
        current = [job for job in view["jobs"] if not job["retried_by"]]
        # A job can finish naturally in the small race between the status
        # snapshot and scancel. Never repeat a result that made it to
        # COMPLETED despite having been marked for pause.
        interrupted = [
            job for job in current
            if job.get("pause_requested") and job["status"]["state"] != "COMPLETED"
        ]
        if not interrupted:
            db.set_slot_paused(slot_index, False)
            return {**_slot_view(slot_index), "resume_submitted": [], "resume_error": None}
        still_stopping = [
            job["job_id"] for job in interrupted
            if job["status"]["state"] in ACTIVE_STATES | {"UNKNOWN"}
        ]
        if still_stopping:
            raise HTTPException(409, "SLURM is still stopping job(s) " + ", ".join(still_stopping) + "; try Play again in a few seconds")

        if all(_is_sweep_job(job) for job in interrupted):
            submitted, error = _resubmit_sweep_jobs(interrupted, slot_index)
            if error and not submitted:
                raise HTTPException(500, error)
            db.set_slot_paused(slot_index, len(submitted) < len(interrupted))
            return {**_slot_view(slot_index), "resume_submitted": submitted, "resume_error": error}

        batch = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
        sweep_id = secrets.token_hex(4) if len(interrupted) > 1 else None
        submitted = []
        error = None
        for job in interrupted:
            try:
                exp_cfg = registry.get_experiment_type(job["experiment_type"])
            except KeyError:
                error = f"experiment type {job['experiment_type']!r} is no longer registered"
                break
            base_name = re.sub(r"_(?:rerun|resume)\d{8}T\d{12,}_\d+$", "", job["run_name"] or f"job_{job['job_id']}")
            run_name = f"{base_name}_resume{batch}_{job['job_id']}"
            try:
                result = slurm.submit_exact(exp_cfg, job["params"], run_name, job["out_root"] or exp_cfg.get("out_root"))
                try:
                    db.insert_job(
                        job_id=result["job_id"], experiment_type=job["experiment_type"],
                        run_name=result["run_name"], params=result["params"],
                        sbatch_path=result["sbatch_path"], out_path=result["out_path"],
                        err_path=result["err_path"], out_root=job["out_root"] or exp_cfg.get("out_root"),
                        sweep_id=sweep_id, queue_slot=slot_index,
                        testing_id=job["testing_id"], retry_of=job["job_id"],
                    )
                except sqlite3.Error:
                    slurm.cancel(result["job_id"])
                    raise
                submitted.append(result["job_id"])
            except (RuntimeError, OSError, sqlite3.Error) as exc:
                error = str(exc)
                break

        if error and not submitted:
            raise HTTPException(500, error)
        # If submission was partial, leave the card paused so Play can retry
        # the remaining interrupted attempt(s). Successfully submitted jobs
        # are linked through retry_of and will not be submitted twice.
        remaining = len(interrupted) - len(submitted)
        db.set_slot_paused(slot_index, remaining > 0)
        return {**_slot_view(slot_index), "resume_submitted": submitted, "resume_error": error}


@app.post("/api/queue/{slot_index}/cancel")
def cancel_queue_slot(slot_index: int):
    """scancels every still-active job on this card. The slot keeps its jobs
    afterwards (so the card can show them as CANCELLED) - clearing it is a
    separate, deliberate step, same as for a completed or failed card."""
    if not 0 <= slot_index < db.NUM_SLOTS:
        raise HTTPException(404, "no such slot")
    view = _slot_view(slot_index)
    jobs = view["jobs"]
    job_ids = [j["job_id"] for j in jobs if j["status"]["state"] in ACTIVE_STATES]
    if not job_ids:
        if view["status"] == "paused":
            db.set_slot_paused(slot_index, False)
            return {**_slot_view(slot_index), "cancelled": [], "scancel_error": None}
        raise HTTPException(409, "nothing running in that slot")
    err = slurm.cancel_many(job_ids)
    db.set_slot_paused(slot_index, False)
    # sacct can still report the old state for a moment after scancel, so
    # the returned view may briefly show them as running - the frontend's
    # 5s poll settles it, and this way a partial scancel failure still
    # returns a usable view instead of a 500.
    return {**_slot_view(slot_index), "cancelled": job_ids, "scancel_error": err or None}


@app.post("/api/queue/{slot_index}/clear")
def clear_queue_slot(slot_index: int):
    if not 0 <= slot_index < db.NUM_SLOTS:
        raise HTTPException(404, "no such slot")
    view = _slot_view(slot_index)
    if view["status"] == "running":
        raise HTTPException(409, "can't clear a running slot - pause it first")

    # A paused slot used to be refused here too, which left it with no way
    # out: Play was its only action, and the refusal told you to "cancel its
    # jobs first" when nothing in the UI could. Pause already scancels, so
    # clearing a paused slot only discards the "Play should restart these"
    # list - that plus Pause is the cancel this card never had.
    #
    # Pause can partly fail though (it returns scancel_error), so anything
    # still alive is cancelled here rather than left running with nothing
    # pointing at it.
    stragglers = [
        job["job_id"]
        for job in view["jobs"]
        if not job["retried_by"] and job["status"]["state"] in ACTIVE_STATES
    ]
    err = slurm.cancel_many(stragglers) if stragglers else None

    db.clear_slot_staged(slot_index)
    db.clear_slot_jobs(slot_index)
    db.set_slot_paused(slot_index, False)
    return {**_slot_view(slot_index), "cancelled": stragglers, "scancel_error": err or None}


# ---------------------------------------------------------------- results

def _testing_job(job):
    run_dir = Path(job["out_root"]) / "runs" / job["run_name"]
    summary_path = run_dir / "summary.json"
    summary = json.loads(summary_path.read_text()) if summary_path.exists() else None
    ckpt_path = run_dir / "checkpoints.jsonl"
    checkpoints = [json.loads(line) for line in ckpt_path.read_text().splitlines() if line.strip()] if ckpt_path.exists() else []
    sample_files = sorted((run_dir / "samples").glob("step_*.json"))
    return {
        "job_id": job["job_id"], "run_name": job["run_name"],
        "params": json.loads(job["params_json"]), "submitted_at": job["submitted_at"],
        "status": slurm.sacct_status(job["job_id"]),
        "summary": summary, "latest_checkpoint": checkpoints[-1] if checkpoints else None,
        "checkpoint_count": len(checkpoints),
        "sample_steps": [int(p.stem.split("_")[1]) for p in sample_files if p.stem.split("_")[1].isdigit()],
        "latest_sample": json.loads(sample_files[-1].read_text()) if sample_files else None,
        "log_tail": slurm.tail_file(job["out_path"], 40),
        "err_tail": slurm.tail_file(job["err_path"], 40),
    }


@app.get("/api/results/testing")
def list_testing_results():
    groups = {}
    for job in db.list_jobs():
        if not job.get("testing_id"):
            continue
        group = groups.setdefault(job["testing_id"], {"id": job["testing_id"], "submitted_at": job["submitted_at"], "jobs": []})
        group["jobs"].append(_testing_job(job))
    return sorted(groups.values(), key=lambda group: group["id"], reverse=True)


@app.post("/api/results/testing/clear")
def clear_testing_results():
    """Clear finished trial runs off the Trial Runs tab (their folders stay
    in results/main/trial_runs/)."""
    try:
        return launches.clear_finished_jobs([j for j in db.list_jobs() if j.get("testing_id")])
    except RuntimeError as exc:
        raise HTTPException(503, str(exc))


@app.get("/api/results/testing/{testing_id}")
def get_testing_result(testing_id: str):
    jobs = [job for job in db.list_jobs() if job.get("testing_id") == testing_id]
    if not jobs:
        raise HTTPException(404, "testing result not found")
    return {"id": testing_id, "submitted_at": jobs[0]["submitted_at"], "jobs": [_testing_job(job) for job in jobs]}
#
# "type" is a registered experiment type's name (its dashboard.json), not an
# arbitrary results/ folder - see results_reader.py. Optional everywhere
# since there's normally exactly one registered type; it exists so a second
# experiment type can be added later without a route change.

@app.get("/api/results/types")
def get_result_types():
    return results_reader.list_experiment_types()


@app.get("/api/results/manifest")
def get_manifest(type: Optional[str] = None):
    return results_reader.get_manifest(type)


# archived=true reads the same run out of <out_root>/archive instead, so the
# Archive page can show a retired run's metrics without restoring it first.

@app.get("/api/results/runs/{run}/checkpoints")
def get_checkpoints(run: str, type: Optional[str] = None, archived: bool = False):
    return results_reader.get_checkpoints(run, type, archived)


@app.get("/api/results/runs/{run}/samples")
def get_samples(run: str, type: Optional[str] = None, archived: bool = False):
    return results_reader.list_samples(run, type, archived)


@app.get("/api/results/runs/{run}/samples/{step}")
def get_sample(run: str, step: int, type: Optional[str] = None, archived: bool = False):
    sample = results_reader.get_sample(run, step, type, archived)
    if sample is None:
        raise HTTPException(404, "sample not found")
    return sample


# ---------------------------------------------------------------- archive
#
# Retiring a run means moving its directory, never editing manifest.json -
# see archive.py for why that is the only thing that sticks.

def _busy_runs():
    """Run names a SLURM job is still writing to.

    Archiving one of those would have the job recreate runs/<name> and carry
    on writing into it, leaving half the run in each tree. Only genuinely
    live states count: an old job whose accounting record has aged out of
    sacct reads as UNKNOWN, and treating that as busy would pin every run
    ever launched.
    """
    jobs = [job for job in db.list_jobs() if job.get("run_name")]
    if not jobs:
        return set()
    statuses = slurm.sacct_statuses([job["job_id"] for job in jobs])
    return {
        job["run_name"] for job in jobs
        if statuses.get(str(job["job_id"]), {}).get("state") in ACTIVE_STATES
    }


def _apply_move(req, plan_rows, move, busy_check):
    if busy_check:
        try:
            busy = _busy_runs()
        except (RuntimeError, OSError, subprocess.SubprocessError) as exc:
            # Refusing beats guessing: without a job list we cannot tell a
            # finished run from one being written to right now.
            raise HTTPException(503, f"could not check for running jobs, nothing moved: {exc}")
        for row in plan_rows:
            if row["ok"] and row["run"] in busy:
                row["ok"] = False
                row["problem"] = "a SLURM job is still writing this run - cancel or wait for it first"

    movable = [row["run"] for row in plan_rows if row["ok"]]
    if req.dry_run or not movable:
        return {"applied": False, "plan": plan_rows, "moved": [], "skipped": [r for r in plan_rows if not r["ok"]]}
    moved, skipped = move(movable)
    return {
        "applied": True,
        "plan": plan_rows,
        "moved": moved,
        "skipped": skipped + [r for r in plan_rows if not r["ok"]],
    }


@app.get("/api/results/archive")
def list_archived(type: Optional[str] = None):
    try:
        return archive.list_archived(type)
    except LookupError as exc:
        raise HTTPException(404, str(exc))


@app.get("/api/results/incomplete")
def list_incomplete(type: Optional[str] = None):
    try:
        return archive.list_incomplete(type)
    except LookupError as exc:
        raise HTTPException(404, str(exc))


@app.post("/api/results/archive")
def archive_results(req: ArchiveRequest, type: Optional[str] = None):
    try:
        plan_rows = archive.plan_archive(req.runs, type)
    except LookupError as exc:
        raise HTTPException(404, str(exc))
    return _apply_move(req, plan_rows, lambda runs: archive.archive_runs(runs, req.reason, type), busy_check=True)


@app.post("/api/results/archive/restore")
def restore_results(req: ArchiveRequest, type: Optional[str] = None):
    try:
        plan_rows = archive.plan_restore(req.runs, type)
    except LookupError as exc:
        raise HTTPException(404, str(exc))
    return _apply_move(req, plan_rows, lambda runs: archive.restore_runs(runs, type), busy_check=False)


# ---------------------------------------------------------------- causal tracing
#
# Tracing runs are submitted through the ordinary /api/experiments path (it is
# a registered experiment type like any other, just one the queue drawer
# hides). These two endpoints are only about its output: the model -> layer
# mapping, and one run's curves.

@app.get("/api/in-context")
def get_in_context():
    """In-context experiment runs (SCR among distractors), scored per
    evaluation mode on the four criteria."""
    return {"runs": in_context_reader.runs()}


@app.get("/api/model-audit")
def get_model_audit():
    """Model audit runs (Sid's Dataset, before editing): per model, facts and
    queries the model already answers with the original answer."""
    return {"runs": model_audit_reader.runs()}


@app.get("/api/sids-dataset/audit-status/record/{record}")
def get_sids_dataset_audit_status_record(record: str):
    """One record's audit statuses for every audited model, grouped by family
    (tabs) and variant (subtabs) for the audit detail modal."""
    try:
        return model_audit_reader.record_status_all(record)
    except KeyError:
        raise HTTPException(404, f"no record {record}")


@app.get("/api/model-audit/runs/{run}")
def get_model_audit_run(run: str):
    """One model audit run: its summary and every query's response and label."""
    try:
        return model_audit_reader.run(run)
    except KeyError:
        raise HTTPException(status_code=404, detail=f"no model audit run {run}")


@app.get("/api/format-knowledge")
def get_format_knowledge():
    """Every finished format-knowledge run's rates (no per-fact detail):
    model -> dataset -> format -> {known_rate, mean_p_answer, n}."""
    root = config.INVESTIGATIONS_DIR / "format_knowledge" / "runs"
    runs = []
    for path in sorted(root.glob("*/summary.json")) if root.is_dir() else []:
        try:
            runs.append(json.loads(path.read_text()))
        except (OSError, ValueError):
            continue
    return {"runs": runs}


@app.get("/api/causal-tracing")
def get_causal_tracing():
    return causal_tracing_reader.overview()


@app.get("/api/causal-tracing/runs/{run}")
def get_causal_trace(run: str):
    try:
        trace = causal_tracing_reader.trace(run)
    except ValueError as exc:
        raise HTTPException(400, str(exc))
    if trace is None:
        raise HTTPException(404, "no trace for that run")
    return trace


# ---------------------------------------------------------------- neuron and circuit tracing
#
# Submitted like causal tracing; these only read the output. {experiment} is
# neuron_tracing or circuit_tracing.

@app.get("/api/mechanistic/{experiment}")
def get_mechanistic(experiment: str):
    try:
        return mechanistic_reader.overview(experiment)
    except KeyError:
        raise HTTPException(404, f"unknown experiment {experiment}")


@app.get("/api/mechanistic/{experiment}/runs/{run}")
def get_mechanistic_run(experiment: str, run: str):
    try:
        data = mechanistic_reader.detail(experiment, run)
    except KeyError:
        raise HTTPException(404, f"unknown experiment {experiment}")
    except ValueError as exc:
        raise HTTPException(400, str(exc))
    if data is None:
        raise HTTPException(404, "no result for that run")
    return data


# ---------------------------------------------------------------- datasets

@app.get("/api/datasets")
def get_datasets():
    return datasets_reader.list_benchmarks()


def _json(value):
    """Send plain JSON data as is. FastAPI otherwise walks the whole value
    through jsonable_encoder first: 0.4 s on the multi-megabyte payloads
    below, against 0.05 s for the encoding itself."""
    return JSONResponse(value)


def _tag_formats(rec, aq):
    """Every question's format for the browser: its tag, or for an untagged
    one (the frozen dev split) what audit_queries.infer_format reads, marked
    format_inferred. Question formats: datasets/SidsDataset/question_formats.py."""
    for key, qtype, _, item in aq.all_queries(rec):
        if isinstance(item, dict) and not item.get("format"):
            item["format"] = aq.infer_format(qtype, item)
            item["format_inferred"] = True


@app.get("/api/sids-dataset/records")
def get_sids_dataset_records():
    """Every Sid's Dataset record, for the Datasets page's SID browser: the
    main split (datasets/SidsDataset/records/<topic>/<operation>/<id>.json)
    and the dev split (datasets/SidsDataset/dev/..., rebuilt for the
    revamp), each record tagged with its split ("main" or "dev"). The
    pre-revamp dev/ folder is not shown (it stays on disk for past tuning runs)."""
    records = []
    try:
        aq = model_audit_reader._audit_queries()
    except Exception:  # the format tags are a convenience; never hide the records
        aq = None
    for split, folder in (("main", "records"), ("dev", "dev")):
        root = config.DATASETS_DIR / "SidsDataset" / folder
        for path in sorted(root.glob("*/*/*.json")) if root.is_dir() else []:
            try:
                rec = {**json.loads(path.read_text()), "split": split}
            except (OSError, ValueError):
                continue
            if aq is not None:
                _tag_formats(rec, aq)
            records.append(rec)
    # The relation catalogue (tags per relation) and the relation-property
    # checks, so the derivation view can name the property each step uses.
    relations, relation_checks = {}, {}
    try:
        sid = _sids_validate()
        reads = {}
        for line in (config.DATASETS_DIR / "SidsDataset" / "RELATIONS.md").read_text().splitlines():
            cells = [c.strip() for c in line.split("|")]
            if len(cells) > 3 and cells[1].startswith("`") and cells[1].endswith("`"):
                reads.setdefault(cells[1].strip("`"), cells[2])
        relations = {name: {"tags": sorted(tags), "causal": causal, "reads": reads.get(name)}
                     for name, (tags, causal) in sid.load_relations()[0].items()}
        relation_checks = sid.load_relation_checks()
    except Exception:  # a broken RELATIONS.md should not hide the records
        pass
    return _json({"records": records, "relations": relations, "relation_checks": relation_checks})


def _sids_validate():
    """datasets/SidsDataset/validate.py, the one parser of RELATIONS.md."""
    import importlib.util
    path = config.DATASETS_DIR / "SidsDataset" / "validate.py"
    spec = importlib.util.spec_from_file_location("sids_validate", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _sids_criteria():
    """datasets/SidsDataset/criteria.py, loaded fresh so edits apply at once."""
    import importlib.util
    path = config.DATASETS_DIR / "SidsDataset" / "criteria.py"
    if not path.exists():
        raise HTTPException(404, "datasets/SidsDataset/criteria.py not found")
    spec = importlib.util.spec_from_file_location("sids_criteria", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@app.get("/api/blueprint")
def get_blueprint():
    """The Sid's Dataset build documents, by section (read-only allowlist)."""
    import blueprint_reader
    return blueprint_reader.listing()


@app.get("/api/blueprint/doc")
def get_blueprint_doc(id: str):
    """One build document's markdown, by id from /api/blueprint."""
    import blueprint_reader
    doc = blueprint_reader.read_doc(id)
    if doc is None:
        raise HTTPException(404, f"no blueprint document {id!r}")
    return doc


@app.get("/api/sids-dataset/criteria")
def get_sids_dataset_criteria():
    """The CRITERIA.md checklist (datasets/SidsDataset/criteria.py), run now:
    manual rules with their review guides and progress, then automated checks with their
    status (pass, fail, review, pending, info) and what breaks them."""
    return _sids_criteria().report()


def _review_as(request: Request, module, reviewer):
    """Who may mark as whom: the agent token only as an agent reviewer (codex,
    claude), the user's token only as a person, so neither stands in for the other."""
    kinds = {i: k for i, _, k in module.REVIEWERS}
    if reviewer not in kinds:
        raise HTTPException(400, f"unknown reviewer {reviewer!r} (one of {', '.join(kinds)})")
    role = getattr(request.state, "role", "user")
    if (role == "agent") != (kinds[reviewer] == "agent"):
        raise HTTPException(403, f"the {role} token cannot mark as {reviewer}")
    return reviewer


@app.get("/api/sids-dataset/reviews")
def get_sids_dataset_reviews(request: Request):
    """Review marks on Sid's Dataset (CRITERIA.md, manual rules): the rules
    with their guidance, the reviewers in dot order (and which ones this token
    may mark as), and every green or red mark, per record (by rule) and per
    query. From datasets/SidsDataset/reviews.json; no mark is yellow."""
    module = _sids_criteria()
    state = module.review_state(module.load_review_records())
    agent = getattr(request.state, "role", "user") == "agent"
    state["can_mark_as"] = [i for i, _, k in module.REVIEWERS if (k == "agent") == agent]
    return _json(state)


@app.post("/api/sids-dataset/reviews/mark")
def set_sids_dataset_mark(body: dict, request: Request):
    """One reviewer's mark on one item of a record: {record, item (a manual
    rule's key, or a query key such as derived[2]), reviewer, state (green,
    red, or null to clear), and optionally comment and kind (problem or angle)}. Saved in reviews.json under a lock, written atomically.
    Returns the record's marks."""
    module = _sids_criteria()
    reviewer = _review_as(request, module, body.get("reviewer"))
    record = str(body.get("record") or "")
    recs = module.load_review_records()
    try:
        module.set_mark(record, body.get("item"), reviewer, body.get("state"), body.get("comment") or "",
                        body.get("kind") or None, recs=recs)
    except ValueError as e:
        raise HTTPException(400, str(e))
    return {"record": record, "marks": module.review_state(recs)["marks"].get(record, {})}


@app.get("/api/sids-dataset/audit-checks")
def get_sids_dataset_audit_checks():
    """Per model, its newest model-audit run's fact and relation checks."""
    return {"models": model_audit_reader.check_results()}


@app.get("/api/sids-dataset/formal-status")
def get_sids_dataset_formal_status():
    """Per record, the formal checks of its derived queries. Each query is
    checked by HermiT (description logic, owl/reason_report.json) or Z3
    (first-order logic with arithmetic or dates, owl/fol_report.json),
    whichever its `checker` label names; the result says which, with the
    query's logic and theory labels, so the browser can show DL or FOL. A
    query passes when all its checks in that report pass, fails when any
    fails, and is not_checked otherwise. Record-level checks (derived edit,
    consistency, missing worlds) come from the HermiT report. Cached until a
    report, formal file, record, catalogue or checker code changes."""
    owl = config.DATASETS_DIR / "SidsDataset" / "owl"

    def sig():
        return (sigcache.glob_sig(owl, "*.json", "*.py", "formal/*.json"), sigcache.records_sig(),
                sigcache.file_sig(owl.parent / "ATTRIBUTES.md"), sigcache.code_sig("main", "formal_freshness"))
    return _json(sigcache.cached("formal_status", "all", sig, lambda: _formal_status(owl)))


def _formal_status(owl):
    def load(name):
        try:
            return json.loads((owl / name).read_text())
        except (OSError, ValueError):
            return {}
    hermit, fol = load("reason_report.json"), load("fol_report.json")
    just = (load("justifications.json").get("records") or {})

    def justification(rid, q):
        """The justification check of one derived query (justify.py): the
        label, whether every minimal set of axioms behind the answer has
        that shape (confirmed / mixed / other_shape / not_checked / skipped),
        and the minimal sets themselves (each axiom with its role)."""
        jr = next((x for x in (just.get(rid) or {}).get("queries") or [] if x.get("q") == q), None)
        if not jr or not jr.get("shape"):
            return None
        sh = jr["shape"]
        phase = sh.get("phase") or ""
        src = jr.get("pre_nostored") if phase.startswith("pre") else jr.get("post")
        tagged = {tuple(sorted(x["units"])): x.get("shapes") for x in (sh.get("with") or []) + (sh.get("without") or [])}
        sets = []
        for world, v in (src or {}).items():
            for j in (v or {}).get("justifications") or []:
                sets.append({"world": world, "shapes": tagged.get(tuple(sorted(j.get("units") or []))),
                             "items": [{"role": i.get("role"), "axiom": i.get("axiom")} for i in j.get("items") or []]})
        return {"label": sh.get("label"), "verdict": sh.get("verdict"), "phase": phase,
                "why": sh.get("why"), "shapes_used": sh.get("shapes_used"), "capped": bool(sh.get("capped")),
                "sets": sets}
    query_checks = ("pre", "post_determinate", "post_worlds", "differ")
    out = {}
    for rid, rec in (hermit.get("records") or {}).items():
        z3_rec = (fol.get("records") or {}).get(rid) or {}
        current = {"hermit": formal_freshness.is_current(owl, rid, rec, "hermit"),
                   "z3": formal_freshness.is_current(owl, rid, z3_rec, "z3")}
        by_checker = {"hermit": rec.get("checks") or [],
                      "z3": z3_rec.get("checks") or []}
        record_checks = {c.get("check"): {"status": c.get("status"), "detail": c.get("detail")}
                         for c in by_checker["hermit"] if c.get("q") is None}
        if not current["hermit"]:
            record_checks = {key: {"status": "not_checked", "detail": "stale: rerun verification on the current inputs"}
                             for key in record_checks}
        queries = {}
        for meta in rec.get("queries") or []:
            checker = meta.get("checker") or "none"
            checks = [c for c in by_checker.get(checker, [])
                      if c.get("q") == meta.get("q") and c.get("check") in query_checks]
            statuses = [c.get("status") for c in checks]
            status = ("fail" if "fail" in statuses else
                      "pass" if statuses and all(s in ("pass", "not_checked") for s in statuses) and "pass" in statuses
                      else "not_checked")
            stale = checker != "none" and not current.get(checker, False)
            if stale:
                status = "not_checked"
            queries[str(meta.get("q"))] = {
                "status": status, "checker": checker, "logic": meta.get("logic"), "theory": meta.get("theory"),
                "stale": stale, "justification": justification(rid, meta.get("q")),
                "lines": (["stale: record, encoding or catalog changed; rerun verification"] if stale else
                          [f"{c.get('check')}: {c.get('status')}" + (f" ({c['detail']})" if c.get("detail") else "")
                           for c in checks])}
        out[rid] = {"status": rec.get("status") if current["hermit"] else "not_checked",
                    "stale": not current["hermit"], "record_checks": record_checks, "queries": queries}
    return {"generated": hermit.get("generated"), "fol_generated": fol.get("generated"), "records": out}


@app.get("/api/sids-dataset/audit-status")
def get_sids_dataset_audit_status(models: str = "all"):
    """Per record, its fact's and every query's pre-edit status for each model's
    newest audit run: green (gave the expected answer), red (did not), yellow
    (not audited, stale since the record changed, or unclear). A model missing
    from a map: the audit never asks that query. models=main keeps only the
    four main instruct models; a comma list keeps those."""
    if models == "all":
        return model_audit_reader.audit_status()
    # Only the asked models are read, so the default (the edited models) never
    # loads the whole audit; "audited" still counts every audited model.
    keep = set(model_audit_reader.MAIN_MODELS if models == "main" else models.split(","))
    return model_audit_reader.audit_status(keep)


@app.get("/api/sids-dataset/audit-detail")
def get_sids_dataset_audit_detail(record: str, model: str):
    """One audit dot explained: the model's newest-run rows for one record
    (every query with prompt, expected answer, response, judge label and
    reason, status green/red/yellow/na incl. stale), and per query the
    knowledge parts it rests on (premises; bridge and revision facts and the
    relation property of a derived query) with their check status and a
    verdict (model_audit_reader.diagnose)."""
    try:
        return model_audit_reader.audit_detail(record, model)
    except model_audit_reader.AuditRecordMissing:
        raise HTTPException(status_code=404, detail=f"no Sid's Dataset record {record}")


@app.get("/api/sid-reasoning/status")
def get_sid_reasoning_status(topic: str, operation: str, family: str,
                             edit_format: str = "choice", eval_format: str = "choice",
                             dataset: str = "Sid2"):
    """One tab of pre-edit audits, method responses and formal checks."""
    if dataset not in sid_reasoning.DATASETS:
        raise HTTPException(status_code=422, detail="Unknown DL Edit Core dataset")
    if edit_format not in sid_reasoning.FORMATS or eval_format not in sid_reasoning.FORMATS:
        raise HTTPException(status_code=422, detail="Choose choice or open for each format")
    return _json(sid_reasoning.status(topic, operation, family, edit_format, eval_format, dataset))


@app.get("/api/sids-dataset/method-dots")
def get_sids_dataset_method_dots(source: str = sid_responses.DEFAULT_SOURCE):
    """Every core method's post-edit dots per record, question and main model
    (sid_responses.all_method_dots), for the Datasets page's method rows."""
    try:
        return _json(sid_responses.all_method_dots(source))
    except KeyError:
        raise HTTPException(404, f"no source {source}")


@app.get("/api/results/main/answers")
def get_main_answers(source: str = results_headlines.DEFAULT_SOURCE):
    """Every judged answer of the main runs, tagged with its factors, column-wise
    (results_headlines.answers), for the Results page's Table and Graph."""
    try:
        return _json(results_headlines.answers(source))
    except KeyError:
        raise HTTPException(404, f"no source {source}")


@app.get("/api/results/main/reviewed")
def get_reviewed_headlines():
    """Fixed, reviewed main cohort. Build offline with scripts/main_headlines."""
    path = config.MAIN_RESULTS_DIR / "run_experiment" / "reviewed_headlines.json"
    try:
        report = json.loads(path.read_bytes())
    except FileNotFoundError:
        raise HTTPException(404, "The reviewed report has not been built. See scripts/main_headlines/README.md.")
    if report.get("schema") != 1:
        raise HTTPException(409, "The reviewed report needs to be rebuilt.")
    return _json(report)


@app.get("/api/results/main/headlines")
def get_main_headlines(source: str = results_headlines.DEFAULT_SOURCE, before: str = "not_edit"):
    """The Results page's Headlines: tabs of questions answered from the main runs
    (headline_cards), with the Before-the-edit filter, plus the tuning tab."""
    import headline_cards  # numpy; imported here so a missing package cannot take the whole API down
    try:
        return headline_cards.headlines(source, before)
    except KeyError:
        raise HTTPException(404, f"no source {source}")


@app.get("/api/sid-responses/{method}/detail")
def get_sid_responses_detail(method: str, model: str, record: str, key: str,
                             source: str = sid_responses.DEFAULT_SOURCE):
    """One dot: the question, the answer before the edit (step 0), after it
    (end of the run) and, when the record was asked again later, right after
    its own edit; judge and form labels with reasons."""
    try:
        return sid_responses.detail(method, model, record, key, source)
    except KeyError:
        raise HTTPException(404, f"no method {method}, model {model} or source {source}")


@app.get("/api/datasets/record-count")
def get_dataset_record_count(path: str):
    """What "full" means for one dataset file - the drawer caps the reset
    interval with it. Declared before the /{benchmark}/... routes so
    "record-count" is not read as a benchmark name."""
    try:
        return {"path": path, "count": datasets_reader.record_count(path)}
    except ValueError as exc:
        raise HTTPException(400, str(exc))


@app.get("/api/datasets/{benchmark}/files")
def get_dataset_files(benchmark: str):
    return datasets_reader.list_files(benchmark)


@app.get("/api/datasets/{benchmark}/preview")
def get_dataset_preview(benchmark: str, file: str, offset: int = 0, limit: int = 20, key: Optional[str] = None):
    return datasets_reader.preview(benchmark, file, offset, limit, key)


# Datasets page, "Other datasets": type buckets over our benchmarks and the
# literature survey's downloads (survey_datasets.py).
@app.get("/api/dataset-buckets")
def get_dataset_buckets():
    return survey_datasets.catalog()


@app.get("/api/survey-datasets/{key}/files")
def get_survey_dataset_files(key: str):
    try:
        return survey_datasets.list_files(key)
    except KeyError:
        raise HTTPException(404, "unknown benchmark")


@app.get("/api/survey-datasets/{key}/preview")
def get_survey_dataset_preview(key: str, file: str, offset: int = 0, limit: int = 20):
    try:
        return survey_datasets.preview(key, file, max(0, offset), max(0, min(limit, 50)))
    except KeyError:
        raise HTTPException(404, "unknown benchmark")
    except ValueError as exc:
        raise HTTPException(400, str(exc))


# ---------------------------------------------------------------- models

@app.get("/api/models")
def get_models():
    return models_reader.list_models()


@app.get("/api/results/runs/{run}/evaluations")
def list_evaluations(run: str, type: Optional[str] = None, archived: bool = False, mode: Optional[str] = None):
    try:
        return results_reader.list_evaluations(run, type, archived, mode)
    except ValueError:
        raise HTTPException(400, "Invalid run")


@app.get("/api/results/runs/{run}/evaluations/{step}")
def get_evaluation(run: str, step: int, type: Optional[str] = None, archived: bool = False,
                   mode: Optional[str] = None):
    try:
        result = results_reader.get_evaluation(run, step, type, archived, mode)
    except ValueError:
        raise HTTPException(400, "Invalid run")
    if result is None:
        raise HTTPException(404, "No saved evaluation for this checkpoint")
    return result
