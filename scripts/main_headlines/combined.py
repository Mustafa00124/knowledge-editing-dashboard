"""Add the fixed December combined-edit comparison to an existing Sid 1 snapshot."""
import argparse
import csv
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from extract import BASE, METHODS, MODELS, FORMATS, cohort, extract

EDITORS = METHODS[:-1]  # ROME has no joint update.
EDITS = (*FORMATS, 'combined')
BATCH = 'combined-20261226-015809'


def runs():
    with (BASE / BATCH / 'launches.csv').open() as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 12 or {(r['method'], r['model']) for r in rows} != {
            (m, k) for m in EDITORS for k in MODELS}:
        raise ValueError('Incomplete combined launch manifest')
    single = [name for name in cohort() if not name.startswith('rome_')]
    names = single + [r['run_name'] for r in rows]
    if len(set(names)) != 51:
        raise ValueError('Expected 36 individual runs, 12 joint runs and three controls')
    return names


def comparison(scratch):
    from analysis import load, label
    from modalities import general, average_directions, pack_rows, AXES, encode
    from peak import buckets, prepare, complete_grid, FIXED

    d, meta = load(scratch, acquisition=False)
    z = prepare(d, methods=EDITORS)
    grid = complete_grid(z, methods=EDITORS, edits=EDITS).assign(known=0.)
    # Require the trained direct key for each single format AND its joint counterpart.
    trained = grid[grid.trained.eq(1)].groupby(['model','rid'], observed=True).size()
    if not len(trained) or not trained.eq(6 * len(EDITORS)).all():
        raise ValueError('Missing trained prompts in complete grid')
    result = dict(axes={k: [label(v) for v, _ in buckets(grid, k)] for k in AXES[:3]},
                  editors=[label(m) for m in EDITORS], records=int(grid.rid.nunique()),
                  batch=BATCH, sourceRuns=[r['run'] for r in meta['runs']])
    for edit in EDITS:
        for fmt in FORMATS:
            part = grid[grid.edit.eq(edit) & (grid.fmt.eq(fmt) | grid.qtype.isin(FIXED))]
            rows = general(average_directions(pack_rows(part, EDITORS)), AXES[:3])
            for metric in rows.values():
                for scores in metric.values():
                    scores[4] = None
            result[edit+'-'+fmt] = dict(grid=rows)
    return encode(result.items())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=['extract','pair','report'])
    parser.add_argument('scratch', type=Path)
    parser.add_argument('--source', type=Path, default=BASE / 'reviewed_headlines.json')
    args = parser.parse_args()
    if args.stage == 'extract':
        args.scratch.mkdir(mode=0o700, parents=True, exist_ok=False)
        with ThreadPoolExecutor(12) as pool:
            for name in runs():
                extract(name, args.scratch, pool)
    elif args.stage == 'pair':
        from pairs import assemble
        assemble(args.scratch, runs(), EDITORS, EDITS)
    else:
        data = json.loads(args.source.read_bytes())
        data['combinedModalities'] = comparison(args.scratch)
        (args.scratch / 'report.json').write_text(json.dumps(data, ensure_ascii=False, separators=(',',':')))
