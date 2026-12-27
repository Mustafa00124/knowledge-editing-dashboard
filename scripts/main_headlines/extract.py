"""Read only the reviewed 45 parameter runs and three context controls.

Keep the expensive per-file scan outside the dashboard request path. The
intermediate files contain answers and belong in a private scratch directory.
"""
import argparse
import csv
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'results/main/run_experiment'
REVIEWS = ('20261225-main', '20261225-edit-context')
METHODS = ('ft', 'lora', 'loco', 'alphaedit', 'rome')
MODELS = ('llama-3.1-8b-instruct', 'qwen3-4b', 'smollm3-3b')
FORMATS = ('open', 'choice', 'yes_no')


def cohort(base=BASE):
    names = []
    for review in REVIEWS:
        with (base / 'overrides' / review / 'metrics.csv').open() as stream:
            names.extend(row['run'] for row in csv.DictReader(stream))
    if len(set(names)) != 48 or len(names) != 48:
        raise ValueError('Expected 48 distinct reviewed runs')
    return names


def sample(path):
    payload = json.loads(path.read_bytes())
    if not payload['judged']:
        raise ValueError(f'Unjudged sample {path}')
    for record in payload['records']:
        for answer in record.get('queries', record.get('probes')).values():
            for field in ('raw', 'reasoning', 'previous_judgment', 'form'):
                answer.pop(field, None)
            for field in ('verdict', 'trace'):
                if field in answer:
                    answer[field] = (answer[field] or {}).get('label')
    return payload['step'], payload['records']


def extract(name, scratch, pool):
    directory = BASE / 'runs' / name
    s = json.loads((directory / 'summary.json').read_bytes())
    if (s['run'] != name or s['split'] != 'test' or s.get('paired_thinking', s['model'] != MODELS[0]) or s['seed'] != 0
            or s['sids_eval_formats'] != ['all'] or s['headline_evaluation'] != 'sid_main'
            or s['sids_prompt_format'] != 'chat'):
        raise ValueError(f'Unexpected experiment settings in {name}')
    info = {k: s[k] for k in ('method', 'model', 'sids_audit_run', 'sids_edit_formats', 'ds_size',
                              'run', 'num_steps', 'edit_sec', 'gpu_mem_peak_mb', 'finished_at')}
    out = scratch / (name + '.jsonl')
    with out.with_suffix('.tmp').open('w') as stream:
        print(json.dumps(info), file=stream)
        paths = [directory / 'samples' / f'{prefix}_step_{i:06}.json'
                 for i in range(s['num_steps'] + 1) for prefix in ('sid', 'sid_main')]
        for step, records in pool.map(sample, paths):
            for record in records:
                print(json.dumps([step, record], ensure_ascii=False, separators=(',', ':')), file=stream)
    out.with_suffix('.tmp').replace(out)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scratch', type=Path)
    args = parser.parse_args()
    args.scratch.mkdir(mode=0o700, parents=True, exist_ok=True)
    with ThreadPoolExecutor(12) as executor:
        for i, run in enumerate(reversed(cohort())):
            extract(run, args.scratch, executor)
            print(i + 1, run, flush=True)
