"""Descriptive spread across equally weighted groups, in percentage points."""
import numpy as np

AXES = ('model', 'topic', 'op')


NEAR = 2.0


def direction(reference, values):
    """Sign changes and practical ties are overlapping descriptive counts."""
    x = np.round(np.asarray(values, dtype=float), 5)
    ref = round(float(reference), 5)
    opposite = x * ref < 0
    close = np.abs(x) <= NEAR
    sizes = np.abs(x[opposite])
    return dict(reference=ref, same=int((x * ref > 0).sum()), ties=int((x == 0).sum()),
                reversals=len(sizes), near=int(close.sum()), threshold=NEAR,
                smallReversals=int((opposite & close).sum()),
                meanReversal=round(float(sizes.mean()), 5) if len(sizes) else None,
                maxReversal=float(sizes.max()) if len(sizes) else None)


def spread(label, observations, reference, contrasts=None):
    if len(observations) < 2:
        return None
    x = np.asarray(observations if contrasts is None else contrasts).reshape(len(observations), -1)
    refs = np.atleast_1d(reference)
    if x.shape[1] != len(refs):
        raise ValueError('Each directional comparison needs its own reference')
    return dict(label=label, n=len(observations),
                trends=[direction(r, col) for r, col in zip(refs, x.T)],
                sd=np.atleast_1d(np.std(observations, axis=0, ddof=0)).round(5).tolist())


def peak_spreads(peak, main, premise, grid, matched, fmt):
    from peak import buckets, evaluation, pack
    cards = {c['id'][5:]: c for c in peak['cards']}

    def gap(group):
        a, b = group['values']['overall']
        return a - b

    base = [spread('Gap', [gap(g) for g in cards[k]['groups']], gap(cards['summary'])) for k in AXES]
    for card in cards.values():
        card['spread'] = base

    def contrast(t, key, axis):
        # Compare peak scores for the two prompts or compare their leads over gold.
        if key == 'edit':
            left, right = t[t.edit.eq(fmt)], t[t.edit.eq('open')]
        elif key == 'fmtgroup':
            left, right = evaluation(t, fmt), evaluation(t, 'open')
        else:
            (_, left), (_, right) = buckets(t, key)
        a, b = [pack(group, 'overall', axis == 'op' and key in ('kind', 'level'))
                for group in (left, right)]
        if key in ('edit', 'fmtgroup'):
            return a['values']['overall'][0] - b['values']['overall'][0]
        return gap(a) - gap(b)

    for key, frame, title in [('edit', evaluation(grid, fmt), 'MCQ − open edits'),
                              ('fmtgroup', matched, 'MCQ − open evaluation'),
                              ('kind', main, 'Concept − role gap'),
                              ('level', main, 'Assertion − axiom gap')]:
        reference = contrast(frame, key, None)
        cards[key]['spread'] = [
            spread(title, [contrast(t, key, axis) for _, t in buckets(frame, axis)], reference)
            for axis in AXES]
    cards['premise']['spread'] = [
        spread('Gap', [a-b for _, t in buckets(premise, axis)
                       for a, b in [pack(t, 'premise')['values']['premise']]],
               np.subtract(*cards['premise']['values']['premise']))
        for axis in AXES]


def assertion_spreads(cards, groups, full, original):
    # Both columns use the same group units, but separate concept and role samples.
    summary = groups['summary'][0]
    reference = np.subtract(summary['peak'], summary['gold'])
    gaps = [spread('Gap', [np.subtract(g['peak'], g['gold']) for g in groups[axis]], reference)
            for axis in AXES]
    for card in cards:
        if card['id'] == 'assertions-pre':
            card['spread'] = [
                spread('Pre-edit', [r['pre'] for r in full[axis]], original[1]-original[0],
                       [r['pre'][1]-r['pre'][0] for r in full[axis]])
                for axis in AXES]
        else:
            card['spread'] = gaps
