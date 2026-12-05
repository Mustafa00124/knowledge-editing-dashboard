#!/usr/bin/env python3
"""Prepare, launch and export the dashboard's fixed-configuration seed experiment.

    python scripts/seed_sensitivity.py init my-seeds.json
    python scripts/seed_sensitivity.py plan my-seeds.json
    python scripts/seed_sensitivity.py launch my-seeds.json
    python scripts/seed_sensitivity.py report ID --out docs/seed_sensitivity/analysis

init is offline; all launches and reads go through scripts/dash.py's API client.
"""
import argparse
import csv
import json
from pathlib import Path

import dash

ROOT = Path(__file__).resolve().parents[1]


def write_csv(path, rows):
    if not rows:
        return
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def export(report, directory):
    directory.mkdir(parents=True, exist_ok=True)
    (directory / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    summary = []
    for group in report['groups']:
        for metric, stats in group['metrics'].items():
            summary.append({k:group[k] for k in ('method','model','requested','completed','passing','complete')}
                           | dict(metric=metric, **stats))
    write_csv(directory / 'summary.csv', summary)
    write_csv(directory / 'per_seed.csv', [{k:v for k,v in row.items() if k != 'metrics'} | row['metrics']
                                           for row in report['runs']])
    write_csv(directory / 'pairwise.csv', report['pairwise'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for command in ('init','plan','launch'):
        sub.add_parser(command).add_argument('spec', type=Path)
    for command in ('report','retry'):
        p = sub.add_parser(command)
        p.add_argument('id')
        if command == 'report':
            p.add_argument('--out', type=Path)
    args = parser.parse_args()
    if args.command == 'init':
        if args.spec.exists():
            parser.error('spec already exists; edit it or choose another path')
        args.spec.parent.mkdir(parents=True, exist_ok=True)
        args.spec.write_text((ROOT / 'docs/seed_sensitivity/template.json').read_text())
        print('Created', args.spec, 'with unfilled configuration slots; no jobs submitted.')
        return
    if args.command in ('plan','launch'):
        spec = json.loads(args.spec.read_text())
        prepared = dash.call('POST', '/api/seed-sensitivity', dict(spec=spec, dry_run=True))
        if args.command == 'plan':
            print(json.dumps(prepared, indent=2))
            return
        if not prepared['ready']:
            parser.error('experiment is not ready: ' + json.dumps(dict(pending=prepared['pending'], blockers=prepared['blockers'])))
        result = dash.call('POST', '/api/seed-sensitivity',
                           dict(spec=spec, dry_run=False, expected_plan=prepared['fingerprint']))
    elif args.command == 'retry':
        result = dash.call('POST', '/api/seed-sensitivity/' + args.id + '/retry-failed')
    else:
        result = dash.call('GET', '/api/seed-sensitivity/' + args.id)
        if args.out:
            export(result, args.out)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
