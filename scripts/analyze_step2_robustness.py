#!/usr/bin/env python3
"""Describe method profiles and hyperparameter-dependent tradeoffs in tuning v3 step 2.

Reads saved dev results only. Paired bootstrap intervals keep configurations and
eligibility fixed; they measure record/topic sampling variation, not seed noise.
Portability is the ranking's originally-known determinate-derived score.
"""
import argparse
import csv
import itertools
import json
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

import rank_methods as ranking

ROOT = Path(__file__).resolve().parents[1]
METRICS = ('rewrite', 'portability', 'locality', 'consistency')
SCORE_KEYS = ('rw', 'gen', 'spec', 'prop')
METHODS = ('ft', 'lora', 'loco', 'alphaedit', 'lti', 'ifmet')
MODELS = ('qwen3-4b', 'smollm3-3b')


def load_runs():
    runs = []
    for path in sorted((ROOT / 'results/investigations').glob('*/sweeps/*/sweep.json')):
        sweep = json.loads(path.read_text())
        if sweep.get('step') != 2 or not sweep.get('label', '').startswith('Tuning v3 step 2'):
            continue
        for point in sweep['runs']:
            directory = path.parent / 'runs' / point['run_name']
            summary = json.loads((directory / 'summary.json').read_text())
            with (directory / 'checkpoints.jsonl').open() as stream:
                baseline = json.loads(stream.readline())
            scores = ranking.run_scores(summary, baseline)
            runs.append(dict(name=point['run_name'], directory=directory,
                             method=summary['method'], model=summary['model'],
                             settings=summary['hparam_overrides'], scores=scores,
                             eligible=ranking.gates_passed(scores) == len(ranking.GATES),
                             values=np.array([100 * scores[key] for key in SCORE_KEYS])))
    assert len(runs) == 72 and len({r['name'] for r in runs}) == 72
    return runs


def sufficient_statistics(run, ids, baseline_labels):
    """120 x 5 array: rewrite, known-derived successes/count, locality, consistency."""
    entries = {}
    for path in sorted((run['directory'] / 'samples').glob('sid_step_*.json')):
        if path.name.endswith('000000.json'):
            continue
        for entry in json.loads(path.read_text())['records']:
            entries[entry['record_id']] = entry
    assert set(entries) == set(ids), run['name']
    stats = np.full((len(ids), 5), np.nan)
    stats[:, 1:3] = 0
    for i, rid in enumerate(ids):
        groups = defaultdict(list)
        for key, query in entries[rid]['queries'].items():
            score = query.get('score')
            if score is None:
                continue
            kind = query['query_type']
            column = {'direct': 0, 'unrelated_near': 3, 'unrelated_far': 3,
                      'propositional': 4}.get(kind)
            if column is not None:
                groups[column].append(score)
            expected = query.get('expected') or {}
            if (kind in ('related', 'derived') and expected.get('rule') != 'worlds'
                    and expected.get('original_answer') is not None
                    and baseline_labels.get((rid, key)) == 'ORIGINAL'):
                stats[i, 1] += score
                stats[i, 2] += 1
        for column, values in groups.items():
            stats[i, column] = np.mean(values)
    return stats


def bootstrap_metrics(stats, weights):
    def average(column):
        values = stats[:, column]
        return weights @ np.nan_to_num(values) / (weights @ np.isfinite(values))
    return 100 * np.stack((average(0), (weights @ stats[:, 1]) / (weights @ stats[:, 2]),
                           average(3), average(4)), axis=1)


def write_csv(path, rows):
    if not rows:
        return
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bootstrap', type=int, default=5000)
    args = parser.parse_args()
    runs = load_runs()
    output = ROOT / 'docs/hparam_tuning_v3'
    grouped = defaultdict(list)
    for run in runs:
        grouped[run['model'], run['method']].append(run)
    ranges, pair_ranges, decompositions = [], [], []
    for model in MODELS:
        for eligible_only in (False, True):
            active = {}
            for method in METHODS:
                subset = [r for r in grouped[model, method] if not eligible_only or r['eligible']]
                if not subset:
                    continue
                active[method] = subset
                values = np.stack([r['values'] for r in subset])
                for k, metric in enumerate(METRICS):
                    ranges.append(dict(model=model, method=method, eligible_only=eligible_only,
                                       configurations=len(subset), metric=metric,
                                       minimum=float(values[:, k].min()), maximum=float(values[:, k].max()),
                                       span=float(np.ptp(values[:, k]))))
            for left, right in itertools.combinations(active, 2):
                for k, metric in enumerate(METRICS):
                    a = [r['values'][k] for r in active[left]]
                    b = [r['values'][k] for r in active[right]]
                    low, high = min(a) - max(b), max(a) - min(b)
                    pair_ranges.append(dict(model=model, eligible_only=eligible_only, method_a=left,
                                            method_b=right, metric=metric, minimum_a_minus_b=low,
                                            maximum_a_minus_b=high,
                                            reversal_possible=bool(low < 0 < high),
                                            reversal_at_least_3pp_each_way=bool(low <= -3 and high >= 3)))
            # Remove an equal shift of rewrite, portability and locality from each run.
            # Weight methods equally, then configurations equally within each method.
            profiles, within, common, selective = [], [], [], []
            for subset in active.values():
                values = np.stack([r['values'][:3] for r in subset])
                centered = values - values.mean(axis=0)
                profile = values - values.mean(axis=1, keepdims=True)
                profiles.append(profile.mean(axis=0))
                within.append(np.square(profile - profile.mean(axis=0)).sum(axis=1).mean())
                common.append(3 * np.square(centered.mean(axis=1)).mean())
                selective.append(np.square(centered - centered.mean(axis=1, keepdims=True)).sum(axis=1).mean())
            profiles = np.stack(profiles)
            between = np.square(profiles - profiles.mean(axis=0)).sum(axis=1).mean()
            within_mean = np.mean(within)
            assert np.isclose(within_mean, np.mean(selective))
            decompositions.append(dict(model=model, eligible_only=eligible_only,
                                       methods=list(active),
                                       within_method_share_of_profile_variation=float(within_mean / (between + within_mean)),
                                       selective_share_of_within_method_variation=float(np.mean(selective) / (np.mean(selective) + np.mean(common)))))

    records = {}
    for path in (ROOT / 'datasets/SidsDataset/dev').glob('*/*/*.json'):
        record = json.loads(path.read_text())
        if record['edit_operation'] in ('insert', 'replace'):
            records[record['id']] = record
    ids = sorted(records)
    assert len(ids) == 120
    bases = {}
    for model in MODELS:
        sample = json.loads((next(r for r in runs if r['model'] == model)['directory'] / 'samples/sid_step_000000.json').read_text())
        bases[model] = {(entry['record_id'], key): (query.get('verdict') or {}).get('label')
                        for entry in sample['records'] for key, query in entry['queries'].items()}
    with ThreadPoolExecutor(8) as pool:
        arrays = list(pool.map(lambda r: sufficient_statistics(r, ids, bases[r['model']]), runs))
    rng = np.random.default_rng(20261129)
    record_weights = rng.multinomial(len(ids), np.full(len(ids), 1 / len(ids)), size=args.bootstrap).astype(float)
    topics = sorted({r['topic'] for r in records.values()})
    counts = rng.multinomial(len(topics), np.full(len(topics), 1 / len(topics)), size=args.bootstrap)
    topic_weights = counts[:, [topics.index(records[rid]['topic']) for rid in ids]].astype(float)
    stats_by_name = {r['name']: stats for r, stats in zip(runs, arrays)}
    boots = {}
    for run, stats in zip(runs, arrays):
        # Reconstruct each aggregate metric to catch denominator/weighting mistakes.
        point = bootstrap_metrics(stats, np.ones((1, len(ids))))[0]
        assert np.allclose(point, run['values'], atol=0.00011), (run['name'], point, run['values'])
        boots[run['name']] = dict(record=bootstrap_metrics(stats, record_weights),
                                 topic=bootstrap_metrics(stats, topic_weights))

    operating_points = []
    for model in MODELS:
        for floor in (70, 80, 85, 90):
            for method in METHODS:
                candidates = [r for r in grouped[model, method]
                              if r['eligible'] and r['values'][2] >= floor]
                best = max(candidates, key=lambda r:r['values'][1]) if candidates else None
                operating_points.append(dict(model=model, minimum_locality=floor, method=method,
                                             run=best['name'] if best else None,
                                             portability=float(best['values'][1]) if best else None,
                                             rewrite=float(best['values'][0]) if best else None,
                                             locality=float(best['values'][2]) if best else None))

    contrasts = []
    def contrast(label, left, right):
        for k, metric in enumerate(METRICS):
            row = dict(comparison=label, model=left['model'], metric=metric,
                       left=left['name'], right=right['name'],
                       both_eligible=left['eligible'] and right['eligible'],
                       difference=float(left['values'][k] - right['values'][k]))
            for unit in ('record', 'topic'):
                difference = boots[left['name']][unit][:, k] - boots[right['name']][unit][:, k]
                low, high = np.quantile(difference, [.025, .975])
                row[unit + '_ci_low'] = float(low)
                row[unit + '_ci_high'] = float(high)
            contrasts.append(row)

    for model in MODELS:
        for left in grouped[model, 'loco']:
            right = next(r for r in grouped[model, 'lora']
                         if all(r['settings'][k] == left['settings'][k] for k in ('layers', 'lr')))
            contrast('matched LoCo minus LoRA', left, right)
        # At 100% rewrite, compare low/high rates separately for each band.
        for method in ('loco', 'lora'):
            for lower_layer in (0, 9):
                candidates = [r for r in grouped[model, method] if r['settings']['layers'][0] == lower_layer]
                low, high = sorted(candidates, key=lambda r:r['settings']['lr'])
                contrast('within ' + method + ': high minus low learning rate', high, low)
        ft = max((r for r in grouped[model, 'ft'] if r['eligible']),
                 key=lambda r:ranking.objective(r['scores']))
        for loco in grouped[model, 'loco']:
            if loco['settings']['layers'][0] == 0:
                contrast('LoCo early band minus selected FT-M', loco, ft)

    write_csv(output / 'step2_robustness_ranges.csv', ranges)
    write_csv(output / 'step2_robustness_method_comparisons.csv', pair_ranges)
    write_csv(output / 'step2_robustness_contrasts.csv', contrasts)
    write_csv(output / 'step2_robustness_operating_points.csv', operating_points)
    np.savez_compressed(output / 'step2_robustness_record_statistics.npz',
                        record_ids=np.array(ids), run_names=np.array([r['name'] for r in runs]),
                        statistics=np.stack(arrays))
    metadata = dict(runs=72, eligible_runs=sum(r['eligible'] for r in runs), records=120,
                    gates=ranking.GATES, bootstrap_draws=args.bootstrap,
                    portability_definition='Pooled originally-known determinate-derived questions, matching the ranking objective.',
                    decomposition_definition='After removing each run mean over rewrite, portability and locality, decompose profiles into equal-method means and variation across configurations within each method. Descriptive of this grid only.',
                    decompositions=decompositions,
                    limitations=['One seed; bootstrap intervals do not measure seed or judge systematic error.',
                                 'Eligibility and configurations are fixed during resampling.',
                                 'Different methods have different sampled hyperparameter spaces; grid weighting is not a population probability.',
                                 'No HP values or trained models changed; no test records used.'])
    (output / 'step2_robustness.json').write_text(json.dumps(metadata, indent=2) + '\n')
    plot(runs, output / 'step2_robustness.png')
    print(json.dumps(metadata, indent=2))
    for row in contrasts:
        if row['comparison'] == 'matched LoCo minus LoRA' and row['metric'] in ('portability', 'locality', 'consistency'):
            print('CONTRAST', json.dumps(row))


def plot(runs, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    colors = dict(zip(METHODS, ('#666666', '#2468b4', '#0c8b69', '#bf7523', '#8b57b2', '#ba3b50')))
    labels = dict(ft='FT-M', lora='LoRA', loco='LoCo', alphaedit='AlphaEdit', lti='LTI', ifmet='IFMET')
    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    fig.subplots_adjust(bottom=.16, top=.85, hspace=.4, wspace=.25)
    for i, model in enumerate(MODELS):
        for j, (x, y) in enumerate(((2, 1), (0, 1))):
            ax = axes[i, j]
            for method in METHODS:
                subset = [r for r in runs if r['model'] == model and r['method'] == method]
                eligible = [r for r in subset if r['eligible']]
                bad = [r for r in subset if not r['eligible']]
                if bad:
                    ax.scatter([r['values'][x] for r in bad], [r['values'][y] for r in bad],
                               color=colors[method], marker='x', s=43, alpha=.65)
                if eligible:
                    ax.scatter([r['values'][x] for r in eligible], [r['values'][y] for r in eligible],
                               color=colors[method], s=48, edgecolor='white', linewidth=.6, alpha=.9)
            ax.set_title(('Qwen3-4B' if i == 0 else 'SmolLM3-3B') + (' — portability vs locality' if j == 0 else ' — portability vs rewrite'))
            ax.set_xlabel(('Locality' if x == 2 else 'Rewrite') + ' (%)')
            ax.set_ylabel('Known-derived portability (%)')
            ax.set_xlim((40, 103) if j == 0 else (65, 103))
            ax.set_ylim(25, 78)
            ax.grid(alpha=.18)
            ax.set_axisbelow(True)
    handles = [Line2D([], [], marker='o', linestyle='', color=colors[m], label=labels[m]) for m in METHODS]
    handles += [Line2D([], [], marker='x', linestyle='', color='#333333', label='Fails one or more gates')]
    fig.legend(handles=handles, loc='lower center', ncol=4,
               bbox_to_anchor=(.5, .015), frameon=False)
    fig.suptitle('Step 2: each point is one hyperparameter configuration\nFilled circles pass rewrite, locality, grammar and 75% diversity gates', fontsize=13)
    fig.savefig(path, dpi=180, bbox_inches='tight')
    plt.close(fig)


if __name__ == '__main__':
    main()
