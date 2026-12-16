from typing import Optional, Any, Dict, List, Union

from pydantic import BaseModel


class SubmitExperimentRequest(BaseModel):
    experiment_type: str
    save_results: bool = True
    # Every field arrives as a list, even single-value ones - a plain
    # submission is just a sweep of size 1 per field. See slurm.submit_sweep.
    params: Dict[str, List[Any]] = {}
    # SLURM job ids these jobs must wait for to finish successfully (e.g.
    # traces on a fact set whose selection job has not finished yet).
    after_ok: List[str] = []
    # Which investigation this launch is for (its page shows the progress);
    # left empty, it follows from the experiment type (see launches.py).
    investigation: Optional[str] = None
    # What the launch is for, shown on the progress section. Required from
    # the agent token.
    label: str = ""
    note: str = ""
    # Arguments written the way the runner's command line takes them, e.g.
    # "--model llama-3.1-8b --format question --n_prompts 50". A flag given
    # more than once is swept. Merged with params; a field in both is an error.
    args: str = ""
    # Flags the experiment type has no field for, passed to the runner as
    # given, e.g. ["--ig_steps 50"]. Recorded with the job and in its run name.
    extra_args: List[str] = []
    # Resolve everything and say what would run, without submitting.
    dry_run: bool = False


class ArchiveRequest(BaseModel):
    runs: List[str] = []
    reason: str = ""
    # Ask what would move without moving anything - what the confirmation
    # dialog shows before you commit.
    dry_run: bool = False


class SweepRequest(BaseModel):
    investigation: str
    # method -> hparams key -> values to try
    methods: Dict[str, Dict[str, List[Any]]]
    models: List[str]
    data_paths: List[str]
    ds_size: str = "full"  # of the dev split: "full" is all of it (up to 100)
    edit_mode: str = "batch"
    seed: int = 0
    label: str = ""
    # Held-constant settings changed from their current value:
    # method -> model -> hparams key -> value, applied to every run.
    fixed: Dict[str, Dict[str, Dict[str, Any]]] = {}
    # Why this sweep was run, shown on its progress card.
    note: str = ""
    # grid, one_at_a_time, lhs or factorial2; empty for the investigation's
    # own design.
    design: Optional[str] = None
    # factorial2 only: the fraction p (2^(k-p) runs), one number for every
    # method or {method: p}; empty or "auto" is the default (the full design
    # up to 6 settings, else the smallest of resolution V). centre_points
    # runs at the middle values, and centre overrides a middle value:
    # method -> setting -> value.
    fraction: Optional[Union[int, str, Dict[str, Union[int, str]]]] = None
    centre_points: int = 3
    centre: Dict[str, Dict[str, Any]] = {}
    # The tuning plan's stage or step label shown on the dashboard; a factorial is
    # step 1 when left out.
    step: Optional[int] = None
    # lhs only: how many sampled points (besides the run at the current
    # settings), and the seed the draw depends on.
    samples: int = 0
    lhs_seed: int = 0
    # dev (every dev record), dev_step1 (tuning step 1: 20 named revision records) or
    # dev_abox_revision (the 40 ABox revision records, Llama tuning).
    split: str = "dev"
    # "setup" for runs that only prepare something (covariance statistics)
    # and are kept off the tuning results.
    purpose: str = ""


class PromoteRequest(BaseModel):
    investigation: str
    sweep_id: str
    run: str


class DownloadItem(BaseModel):
    kind: str  # "dataset", "model" or "component"
    name: str
    # Optional pieces of a dataset, e.g. ["train"] for UniEdit's train split.
    parts: List[str] = []


class DownloadRequest(BaseModel):
    items: List[DownloadItem]


class SeedSensitivityRequest(BaseModel):
    spec: Dict[str, Any]
    dry_run: bool = True
    expected_plan: Optional[str] = None
