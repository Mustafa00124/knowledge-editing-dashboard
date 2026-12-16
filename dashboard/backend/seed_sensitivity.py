"""Frozen configurations repeated over method seeds, through the dashboard.

Planning is read-only. Launches use the normal SLURM lanes and job database;
reports summarize all requested seeds, including missing/failed attempts.
"""
import ast
import hashlib
import itertools
import json
import math
import re
import shlex
import statistics
import threading
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

try:
    import fcntl
except ImportError:  # Local Windows dashboards still serialize threads.
    fcntl = None
import yaml

import config
import db
import environment
import hparam_sweeps
import registry
import slurm
from dynamic.hparams_yaml import numbers
import seed_control
import sids_requests
import splits

_launch_lock = threading.Lock()

INVESTIGATION = 'seed_sensitivity'
METHODS = ('ft', 'lora', 'loco', 'fine', 'fidal', 'rome', 'sadr', 'alphaedit', 'ifmet', 'lti')
# Metadata appended by run_experiment.py to a saved algorithm configuration.
RUN_METADATA = set('evaluation_modes edit_mode reset_every edit_batch_size evaluation_config sid_evaluation '
                   'sid_main_evaluation started_at method model ds_size ds_size_requested checkpoint_every '
                   'fluency_every sample_every data_path split final_only hparam_overrides kb_size seed '
                   'run_name dataset_benchmark dataset_subset sids_prompt_format seed_policy '
                   'hparams_source_hash dataset_identity'.split())
PATH_KEYS = ('model_name', 'stats_dir', 'P_loc')
METRICS = ('rewrite', 'portability_known', 'portability_all', 'paraphrase', 'cross_lingual',
           'consistency', 'locality', 'well_formed', 'grammar_retained', 'diversity_retained',
           'objective', 'edit_seconds', 'total_seconds')


def _root():
    return config.INVESTIGATIONS_DIR / INVESTIGATION / 'experiments'


def _path(value):
    path = Path(str(value).replace('${PROJECT_ROOT}', str(config.PROJECT_ROOT)))
    return path if path.is_absolute() else config.PROJECT_ROOT / path


def _relative(path):
    return str(path.resolve().relative_to(config.PROJECT_ROOT.resolve()))


def _digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def _atomic(path, value):
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')
    temporary.replace(path)


@contextmanager
def _lock():
    _root().mkdir(parents=True, exist_ok=True)
    with _launch_lock:
        with (_root() / '.launch.lock').open('a+') as handle:
            if fcntl is not None:
                fcntl.flock(handle, fcntl.LOCK_EX)
            try:
                yield
            finally:
                if fcntl is not None:
                    fcntl.flock(handle, fcntl.LOCK_UN)


def template():
    return dict(label='Seed sensitivity of selected configurations', note='',
                seeds=[0, 1, 2, 3, 4], split='dev', ds_size='full', edit_mode='single',
                data_path='datasets/SidsDataset/dev',
                configurations=[dict(method=m, model=model, enabled=True, source_run=None, hparams=None)
                                for m in METHODS for model in ('qwen3-4b', 'smollm3-3b')])


def _frozen(entry):
    method, model = entry['method'], entry['model']
    original = hparam_sweeps._read_hparams(method, model)
    if not original:
        raise ValueError('no hparams file for ' + method + '/' + model)
    source = entry.get('source_run')
    prompt_format = entry.get('sids_prompt_format', 'auto')
    values = entry.get('hparams')
    if source and values is not None:
        raise ValueError('choose source_run or hparams, not both')
    if not source and values is None:
        return None
    if source:
        directory = _path(source).resolve()
        if not directory.is_relative_to(config.RESULTS_DIR.resolve()):
            raise ValueError('source_run must be a run directory under results/')
        summary = json.loads((directory / 'summary.json').read_text())
        if (summary.get('method'), summary.get('model')) != (method, model):
            raise ValueError('source run method/model does not match its configuration slot')
        if summary.get('split') not in ('dev', 'dev_step1', 'dev_abox_revision'):
            raise ValueError('select a configuration from dev results, never test results')
        snapshot = yaml.safe_load((directory / 'hparams.yaml').read_text())
        result = {**(snapshot.get('base_config') or {}),
                  **{k:v for k, v in snapshot.items() if k not in RUN_METADATA and k != 'base_config'}}
        prompt_format = snapshot.get('sids_prompt_format') or prompt_format
        source = _relative(directory)
    else:
        if not isinstance(values, dict):
            raise ValueError('hparams must be a dictionary or null')
        forbidden = set(values) - set(original)
        forbidden |= set(values) & {'seed', 'device', 'model_name', 'alg_name', 'stats_dir', 'P_loc'}
        if forbidden:
            raise ValueError('unknown or managed hparams: ' + ', '.join(sorted(forbidden)))
        result = {**original, **values}
    # The experiment's seed is the sole authority; never pin an internal seed.
    if 'seed' in original:
        result['seed'] = 0
    for key in PATH_KEYS:
        if result.get(key) and Path(result[key]).is_absolute():
            result[key] = _relative(Path(result[key]))
    if prompt_format not in ('auto', 'chat', 'fewshot', 'raw'):
        raise ValueError('unknown Sid prompt format')
    if prompt_format == 'auto':
        tree = ast.parse((config.EXPERIMENTS_DIR / 'run_experiment/run_experiment.py').read_text())
        assignment = next(n for n in tree.body if isinstance(n, ast.Assign)
                          and any(isinstance(t, ast.Name) and t.id == 'CHAT_MODELS' for t in n.targets))
        prompt_format = sids_requests.default_prompt_format(model in ast.literal_eval(assignment.value), method)
    result = numbers(result)
    # Reject nonfinite values rather than producing an unrepeatable fingerprint.
    _digest(result)
    text = yaml.safe_dump(result, sort_keys=True)
    return dict(hparams=result, yaml=text, hash=hashlib.sha256(text.encode()).hexdigest(), source_run=source, prompt_format=prompt_format)


def plan(spec):
    allowed = set(template())
    if set(spec) - allowed:
        raise ValueError('unknown experiment fields: ' + ', '.join(sorted(set(spec) - allowed)))
    request = {**{k:v for k,v in template().items() if k != 'configurations'}, **spec}
    if request.get('split') != 'dev' or request.get('ds_size') != 'full' or request.get('edit_mode') != 'single':
        raise ValueError('seed sensitivity uses every dev record with independent single edits')
    if not isinstance(request.get('label'), str) or not request['label'].strip():
        raise ValueError('give the experiment a label')
    seeds = request.get('seeds')
    if not isinstance(seeds, list) or len(seeds) < 2 or len(set(seeds)) != len(seeds):
        raise ValueError('provide at least two distinct integer seeds')
    for seed in seeds:
        seed_control.derived_seed(seed, 'validate')
    entries = request.get('configurations')
    if not isinstance(entries, list) or not entries:
        raise ValueError('provide configuration slots')
    data = _path(request['data_path']).resolve()
    if data != (config.DATASETS_DIR / 'SidsDataset' / 'dev').resolve():
        raise ValueError('this experiment uses datasets/SidsDataset/dev')
    records = sids_requests.load_records(data)
    requests = splits.select([sids_requests.build_request(r) for r in records], str(data), 'dev')
    if len(requests) != 120:
        raise ValueError('seed sensitivity requires exactly 120 dev records; check the dataset and split')
    by_id = {r['id']:r for r in records}
    ordered_records = [by_id[r['sids']['id']] for r in requests]
    data_hash = seed_control.dataset_identity(ordered_records)
    exp = registry.get_experiment_type('run_experiment')
    models = {v['value'] for f in exp['fields'] if f['name'] == 'model' for v in f['options']}
    configurations, pending, blockers, runs, seen = [], [], [], [], set()
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError('each configuration must be a dictionary')
        if not isinstance(entry.get('enabled', True), bool):
            raise ValueError('enabled must be true or false')
        if set(entry) - {'method', 'model', 'enabled', 'source_run', 'hparams', 'sids_prompt_format'}:
            raise ValueError('unknown configuration field')
        if not entry.get('enabled', True):
            continue
        method, model = entry.get('method'), entry.get('model')
        if method not in METHODS or model not in models:
            raise ValueError('unknown method/model: ' + str(method) + '/' + str(model))
        key = method + '_' + model
        if key in seen:
            raise ValueError('duplicate method/model slot: ' + key)
        seen.add(key)
        for record_request in requests:
            sids_requests.check_request(record_request, method)
        frozen = _frozen(entry)
        if frozen is None:
            pending.append(dict(method=method, model=model))
            continue
        configurations.append(dict(id=key, method=method, model=model, **frozen))
        params = slurm._prepare_params(exp, dict(method=method, model=model, data_path=str(data),
                                                ds_size='full', edit_mode='single', evaluation_modes='original'))
        # Do not let the form's default statistics size replace a frozen choice.
        count = frozen['hparams'].get('mom2_n_samples')
        if count is None:
            params.pop('mom2_n_samples', None)
        else:
            params['mom2_n_samples'] = count
        if method in ('ft', 'lora'):
            params.update(lr=frozen['hparams']['lr'], num_steps=frozen['hparams']['num_steps'])
        errors = environment.launch_blockers(exp, params)
        blockers.extend(dict(method=method, model=model, error=e) for e in errors)
        for seed in seeds:
            runs.append(dict(configuration=key, method=method, model=model, seed=seed,
                             run_name=key + '_seed' + str(seed), params={**params, 'seed':seed}))
    if not seen:
        raise ValueError('enable at least one method/model slot')
    identity = dict(policy=seed_control.POLICY, dataset_hash=data_hash, seeds=seeds,
                    configurations=[{k:c[k] for k in ('id','hash','prompt_format')} for c in configurations])
    fingerprint = _digest(identity)
    panel_id = fingerprint[:20]
    folder = _root() / panel_id
    for run in runs:
        frozen = next(c for c in configurations if c['id'] == run['configuration'])
        path = folder / 'configs' / (run['configuration'] + '.yaml')
        run['extra_args'] = ['--split dev', '--final_only', '--seed_policy controlled_v1',
                             '--hparams_file ' + shlex.quote(str(path)),
                             '--expected_hparams_hash ' + frozen['hash'],
                             '--expected_dataset_hash ' + data_hash,
                             '--sids_prompt_format ' + frozen['prompt_format']]
        run['command'] = str(exp['script']) + ' ' + ' '.join(slurm.command_args(
            exp, run['params'], run['run_name'], folder, run['extra_args']))
    return dict(id=panel_id, fingerprint=fingerprint, ready=not pending and not blockers,
                request=request, configurations=configurations, pending=pending, blockers=blockers,
                runs=runs, records=len(requests), record_ids=[r['sids']['id'] for r in requests],
                dataset_hash=data_hash, seed_policy=seed_control.POLICY,
                gates=dict(rewrite=.9, diversity=hparam_sweeps.FLUENCY_DROP,
                           grammar=hparam_sweeps.WELL_FORMED_DROP, locality=.7))


def _folder(panel_id):
    if not re.fullmatch('[0-9a-f]{20}', panel_id):
        raise ValueError('invalid experiment id')
    return _root() / panel_id


def manifest(panel_id):
    return json.loads((_folder(panel_id) / 'experiment.json').read_text())


def launch(spec, expected_plan, owner):
    prepared = plan(spec)
    if expected_plan != prepared['fingerprint']:
        raise ValueError('preview the current configuration before launching')
    if not prepared['ready']:
        raise ValueError('fill every enabled configuration and resolve launch blockers first')
    panel_id = prepared['id']
    with _lock():
        folder = _folder(panel_id)
        folder.mkdir(exist_ok=True)
        path = folder / 'experiment.json'
        if path.exists():
            current = manifest(panel_id)
            if current['launched_by'] != owner and owner != 'user':
                raise PermissionError('experiment belongs to another launcher')
        else:
            current = dict(**prepared, launched_by=owner,
                           created_at=datetime.now(timezone.utc).isoformat())
            (folder / 'configs').mkdir(exist_ok=True)
            for case in prepared['configurations']:
                (folder / 'configs' / (case['id'] + '.yaml')).write_text(case['yaml'])
            _atomic(path, current)
        _submit(current, folder)
        return dict(id=panel_id, launch_id=panel_id,
                    submitted=[r['job_id'] for r in current['runs'] if r.get('job_id')],
                    errors=[r['submission_error'] for r in current['runs'] if r.get('submission_error')])


def _submit(current, folder, retry_ids=()):
    exp = registry.get_experiment_type('run_experiment')
    recorded = {j['run_name']:j for j in reversed(db.list_jobs(include_cleared=True))
                if j.get('batch_id') == current['id']}
    for run in current['runs']:
        if not run.get('job_id') and run['run_name'] in recorded:
            run['job_id'] = recorded[run['run_name']]['job_id']

        if run.get('job_id') and run['job_id'] not in retry_ids:
            continue
        old = run.get('job_id')
        try:
            result = slurm._submit_one(exp, run['params'], run['run_name'], folder, extra_args=run['extra_args'])
            db.insert_job(job_id=result['job_id'], experiment_type='run_experiment', run_name=run['run_name'],
                          params=run['params'], sbatch_path=result['sbatch_path'], out_path=result['out_path'],
                          err_path=result['err_path'], out_root=str(folder), retry_of=old,
                          investigation=INVESTIGATION, batch_id=current['id'], label=current['request']['label'],
                          note=current['request'].get('note', ''), launched_by=current['launched_by'],
                          extra_args=run['extra_args'])
            if old:
                run.setdefault('earlier_jobs', []).append(old)
            run.update(job_id=result['job_id'])
            run.pop('submission_error', None)
        except RuntimeError as exc:
            run['submission_error'] = str(exc)
        _atomic(folder / 'experiment.json', current)


def retry_failed(panel_id):
    with _lock():
        current = manifest(panel_id)
        ids = [r['job_id'] for r in current['runs'] if r.get('job_id')]
        states = slurm.sacct_statuses(ids)
        failed = [j for j in ids if states.get(j, {}).get('state') in hparam_sweeps.RETRYABLE]
        _submit(current, _folder(panel_id), failed)
    return report(panel_id)


def _metrics(summary, baseline):
    scores = hparam_sweeps._scores(summary, baseline)
    sid = summary['evaluations']['sid']
    metrics = sid['metrics']
    def score(key):
        return (metrics.get(key) or {}).get('score')
    values = dict(rewrite=scores['reliability'] * 100,
                  portability_known=None if scores['generalizability'] is None else scores['generalizability'] * 100,
                  portability_all=(metrics['generalization'].get('determinate') or {}).get('score'),
                  paraphrase=score('paraphrase'), cross_lingual=score('cross_lingual'),
                  consistency=score('logical_consistency'), locality=summary.get('locality'),
                  well_formed=score('well_formed'),
                  grammar_retained=None if scores['well_formed'] is None else scores['well_formed'] * 100,
                  diversity_retained=None if scores['fluency'] is None else scores['fluency'] * 100,
                  edit_seconds=summary.get('edit_sec'), total_seconds=summary.get('total_sec'))
    components = [values[k] for k in ('portability_known','paraphrase','cross_lingual','consistency')]
    values['objective'] = statistics.mean(components) if all(v is not None for v in components) else None
    return values


def distribution(values):
    values = [v for v in values if v is not None and math.isfinite(v)]
    return dict(n=len(values), mean=statistics.mean(values) if values else None,
                sample_sd=statistics.stdev(values) if len(values) > 1 else None,
                minimum=min(values) if values else None, maximum=max(values) if values else None,
                range=max(values)-min(values) if values else None)


def report(panel_id):
    current = manifest(panel_id)
    ids = [r['job_id'] for r in current['runs'] if r.get('job_id')]
    states = slurm.sacct_statuses(ids) if ids else {}
    rows, groups = [], []
    for run in current['runs']:
        row = {k:run[k] for k in ('configuration','method','model','seed')}
        row['job_id'] = run.get('job_id')
        row['state'] = states.get(run.get('job_id'), {}).get('state', 'UNKNOWN' if run.get('job_id') else 'NOT_SUBMITTED')
        row['metrics'] = {}
        if run.get('submission_error'):
            row['error'] = run['submission_error']
        directory = _folder(panel_id) / 'runs' / run['run_name']
        path = directory / 'summary.json'
        if row['state'] in ('COMPLETED', 'UNKNOWN') and path.exists():
            try:
                summary = json.loads(path.read_text())
                case = next(c for c in current['configurations'] if c['id'] == run['configuration'])
                expected = dict(method=run['method'], model=run['model'], seed=run['seed'],
                                seed_policy=seed_control.POLICY, dataset_identity=current['dataset_hash'],
                                hparams_source_hash=case['hash'], ds_size=current['records'],
                                total_steps=current['records'], group_count=current['records'], edit_mode='single', split='dev')
                expected['sids_prompt_format'] = case['prompt_format']
                mismatches = [k for k,v in expected.items() if summary.get(k) != v]
                if mismatches:
                    raise ValueError('result provenance mismatch: ' + ', '.join(mismatches))
                with (directory / 'checkpoints.jsonl').open() as stream:
                    baseline = json.loads(stream.readline())
                row['metrics'] = _metrics(summary, baseline)
                row['state'] = 'COMPLETED'
            except (ValueError, KeyError, OSError, TypeError) as exc:
                row.update(state='INVALID', error=str(exc))
        elif row['state'] == 'COMPLETED':
            row.update(state='INVALID', error='completed job has no summary.json')
        rows.append(row)
    for case in current['configurations']:
        matching = [r for r in rows if r['configuration'] == case['id']]
        complete = [r for r in matching if r['state'] == 'COMPLETED']
        gates = current['gates']
        passing = sum(all(r['metrics'].get(k) is not None and r['metrics'][k] >= 100 * t
                          for k,t in [('rewrite',gates['rewrite']),('locality',gates['locality']),
                                      ('grammar_retained',gates['grammar']),('diversity_retained',gates['diversity'])]) for r in complete)
        groups.append(dict(configuration=case['id'], method=case['method'], model=case['model'],
                           requested=len(matching), completed=len(complete), passing=passing,
                           complete=len(complete) == len(matching),
                           metrics={k:distribution([r['metrics'].get(k) for r in complete]) for k in METRICS}))
    pairs = []
    for left, right in itertools.combinations(groups, 2):
        if left['model'] != right['model']:
            continue
        a = {r['seed']:r['metrics'] for r in rows if r['configuration'] == left['configuration'] and r['state'] == 'COMPLETED'}
        b = {r['seed']:r['metrics'] for r in rows if r['configuration'] == right['configuration'] and r['state'] == 'COMPLETED'}
        for metric in METRICS:
            differences = [a[s][metric]-b[s][metric] for s in sorted(a.keys() & b.keys())
                           if a[s].get(metric) is not None and b[s].get(metric) is not None]
            higher_is_better = not metric.endswith('_seconds')
            advantages = differences if higher_is_better else [-d for d in differences]
            pairs.append(dict(model=left['model'], method_a=left['method'], method_b=right['method'], metric=metric,
                              higher_is_better=higher_is_better,
                              a_wins=sum(d>0 for d in advantages), b_wins=sum(d<0 for d in advantages),
                              ties=sum(d==0 for d in differences), **distribution(differences)))
    return dict(id=panel_id, label=current['request']['label'], created_at=current['created_at'],
                seed_policy=current['seed_policy'], seeds=current['request']['seeds'], records=current['records'],
                gates=current['gates'], complete=all(g['complete'] for g in groups),
                groups=groups, runs=rows, pairwise=pairs)


def list_experiments():
    if not _root().exists():
        return []
    result = []
    for path in _root().glob('*/experiment.json'):
        d = json.loads(path.read_text())
        result.append(dict(id=d['id'], label=d['request']['label'], created_at=d['created_at'],
                           runs=len(d['runs']), seeds=d['request']['seeds'], launched_by=d['launched_by']))
    return sorted(result, key=lambda x:x['created_at'], reverse=True)
