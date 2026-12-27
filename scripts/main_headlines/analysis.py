"""Analysis primitives for the matched, reviewed test cohort."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

from extract import FORMATS, METHODS, MODELS

LABEL = {
    **dict(zip(MODELS, ('Llama 8B', 'Qwen 4B', 'SmolLM 3B'))),
    **dict(zip(METHODS, ('FT', 'LoRA', 'LoCo', 'AlphaEdit', 'ROME'))),
    'open': 'Open', 'choice': 'MCQ', 'yes_no': 'Yes/no', 'true_false': 'Truth value',
    'replace': 'Revision', 'insert': 'Expansion', 'abox': 'ABox', 'tbox': 'TBox', 'rbox': 'RBox',
    'direct': 'Direct', 'paraphrase': 'Paraphrase', 'contextual': 'Distraction',
    'cross_lingual': 'Translation', 'functional': 'Old claim', 'derived': 'DL reasoning',
    'propositional': 'Propositional', 'unrelated_near': 'Near', 'unrelated_far': 'Far',
    'concept': 'Concept assertion', 'role': 'Role assertion', 'set': 'Belief set',
    'inheritance': 'Subsumption', 'chain': 'Role chain', 'subproperty': 'Subproperty',
    'modus_ponens': 'Modus ponens', 'modus_tollens': 'Modus tollens',
    'not': 'NOT', 'and': 'AND', 'or': 'OR', 'es': 'Spanish', 'zh': 'Chinese',
    'passed': 'All checks passed', 'miss': 'At least one miss', 'incomplete': 'Incomplete checks',
    'none': 'None', 'no_checks': 'No linked checks', 'fine': 'FT, LoRA, LoCo', 'locate': 'AlphaEdit, ROME',
    'bridge': 'Facts', 'rule': 'Rule', 'both': 'Both',
}
TYPES = ['direct', 'paraphrase', 'contextual', 'cross_lingual', 'functional', 'propositional', 'derived']
KINDS = ['concept', 'role', 'set', 'inheritance', 'existential', 'universal', 'equivalence',
         'chain', 'inverse', 'symmetry', 'transitivity', 'subproperty']
ORDER = dict(model=MODELS, method=METHODS, edit=FORMATS, fmt=FORMATS + ('true_false',),
             op=('replace', 'insert'), box=('abox', 'tbox', 'rbox'), qtype=TYPES + ['unrelated_near', 'unrelated_far'],
             subtype=KINDS, prereq=('passed', 'miss', 'incomplete', 'no_checks'))
# Index by 4 * original-correct + 2 * context-correct + parameter-correct.
SCENARIOS = (5, 8, 4, 7, 3, 6, 2, 1)
KEY = ['model', 'method', 'edit', 'rid']


def label(x):
    return LABEL.get(x, str(x).replace('_', ' ').capitalize())


def groups(frame, col):
    buckets = dict(tuple(frame.groupby(col, observed=True, sort=False)))
    for key in ORDER.get(col, sorted(buckets)):
        if key in buckets:
            yield key, buckets[key]


def scenario(pre, context, post):
    return np.take(SCENARIOS, 4 * np.asarray(pre, int) + 2 * np.asarray(context, int) + np.asarray(post, int))


def load(scratch, *, acquisition=True):
    meta = json.loads((scratch / 'coverage.json').read_text())
    categorical = ('model method edit rid op box subtype topic qtype key fmt lang form direction '
                   'polarity prereq prelabel label trace ctrace').split()
    d = pd.read_csv(scratch / 'pairs.csv', dtype={k: 'category' for k in categorical}, low_memory=False)
    if d.duplicated(KEY + ['key']).any() or len(d) != meta['stats']['matched']:
        raise ValueError('Incomplete or duplicate matched rows')
    d['prereq'] = d.prereq.cat.rename_categories({'none': 'no_checks'})
    d['common'] = d.rid.isin(meta['common'])
    d['family'] = np.where(d.method.isin(['ft', 'lora', 'loco']), 'fine', 'locate')
    d['known'] = d.prelabel.eq('ORIGINAL') & d.original.eq(1)
    d['local'] = d.qtype.isin(['unrelated_near', 'unrelated_far'])
    d['paired'] = d.world.eq(0) & ~d.local & d[['pre', 'post', 'context']].notna().all(axis=1)
    d['nt'] = d.paired & d.pre.eq(0)
    d['conditional'] = d.nt & d.known & d.context.eq(1)
    d['scenario'] = 0
    valid = d.paired & d.original.eq(1)
    d.loc[valid, 'scenario'] = scenario(d.known[valid], d.context[valid], d.post[valid])
    d['outcome'] = np.where(d.paired, 2 * d.context + d.post, -1)
    if not acquisition:
        return d, meta
    # Only the trained direct prompt diagnoses acquisition. No credit for a
    # target already given before editing, even if the post answer is right.
    direct = d.loc[d.trained.eq(1)].copy()
    if direct.duplicated(KEY).any() or len(direct) != 16665:
        raise ValueError('Expected one training prompt per intervention')
    direct['acquired'] = direct.post.where(direct.pre.eq(0))
    direct['direct_pre'] = direct.pre
    d = d.merge(direct[KEY + ['acquired', 'direct_pre']], on=KEY, how='left', validate='many_to_one')
    return d, meta


def rate(frame, values='post'):
    """Pooled percent, raw counts, and an equal-weight mean over records."""
    y = frame[values] if isinstance(values, str) else values
    if not len(y):
        return None
    scores = np.asarray(y, dtype=float)
    mask = np.isfinite(scores)
    if not mask.any():
        return None
    ids = frame.rid.cat.codes.to_numpy()[mask]
    n = np.bincount(ids)
    wins = np.bincount(ids, weights=scores[mask])
    keep = n > 0
    return dict(v=round(100 * scores[mask].mean(), 6), hit=int(scores[mask].sum()), n=int(mask.sum()),
                records=int(keep.sum()), balanced=round(100 * (wins[keep] / n[keep]).mean(), 3))


def interval(frame, values, seed=42, reps=2000):
    """Paired record-cluster bootstrap for a difference in percentage points."""
    codes, ids = pd.factorize(frame.rid, sort=True)
    total = np.bincount(codes, weights=np.asarray(values, dtype=float))
    count = np.bincount(codes)
    draw = np.random.default_rng(seed).integers(0, len(ids), (reps, len(ids)))
    estimates = 100 * total[draw].sum(axis=1) / count[draw].sum(axis=1)
    return [round(float(x), 2) for x in np.quantile(estimates, [.025, .975])]


def common_cells(frame, axis, keys, levels):
    """Keep only complete within-question comparisons across the requested levels."""
    f = frame.loc[frame[axis].isin(levels)]
    if f.duplicated(keys + [axis]).any():
        raise ValueError('Ambiguous matched comparison')
    return f[f.groupby(keys, observed=True)[axis].transform('size') == len(levels)]


def matched_edits(frame):
    return common_cells(frame[frame.common], 'edit', ['rid', 'key', 'model', 'method'], FORMATS)


def full_grid(frame, question):
    """Every cell of the edit × evaluation design must be eligible."""
    u = frame[frame.nt & frame.qtype.eq(question) & ~frame.positive.eq(0)].copy()
    u['base'] = u.key.str.split('@').str[0]
    return common_cells(matched_edits(u), 'fmt', KEY + ['base'], FORMATS)


def example(scratch, revision):
    """An actual single edit that splits two ways. Stop if the judgments change."""
    model, method, edit, rid = MODELS[0], 'ft', 'open', 'finance-replace-0005'
    subset = revision[(revision.model == model) & (revision.method == method)
                      & (revision.edit == edit) & (revision.rid == rid)].set_index('key')
    scored = {'derived[1]': 6, 'derived[3]': 2}
    for k, which in scored.items():
        if subset.at[k, 'scenario'] != which or subset.at[k, 'acquired'] != 1:
            raise ValueError('Revisit worked example')
    ctx, = scratch.glob(f'edit_context_{model}_*.jsonl')
    run, = scratch.glob(f'{method}_{model}_*editq-{edit}_*.jsonl')

    def read_record(path):
        steps = {}
        with path.open() as stream:
            for line in stream:
                if rid in line:
                    step, rec = json.loads(line)
                    if rec['record_id'] == rid and 'queries' in rec:
                        steps[bool(step)] = rec['queries']
        return steps[False], steps[True]

    _, c = read_record(ctx)
    a, b = read_record(run)
    rows = [dict(question=a[k]['question'], target=a[k]['expected']['new_answer'],
                 pre=a[k]['response'], context=c[k]['response'], post=b[k]['response'],
                 scenario=scored.get(k)) for k in ['direct', *scored]]
    return dict(rid=rid, model=label(model), method=label(method), edit=label(edit), rows=rows)
