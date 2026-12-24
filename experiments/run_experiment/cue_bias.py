"""Opt-in, evaluation-only probe bank for single edits on main revisions."""
import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[2] / 'docs/investigations/yes_bias'
OPEN = {
    'geography-replace-0015': "What is the symmetry classification of the relation 'is located in'?",
    'physics-replace-0015': "What is the symmetry classification of the relation 'orbits'?",
    'literature-replace-0020': "How consistently does 'is the author of' imply 'illustrated'?",
}
CUES = ['space needle', 'fjord', 'located in', 'hamlet', 'shakespearean sonnet', 'the author of',
        'mars', 'white dwarf', 'orbits']


def read(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f, delimiter=',' if name.endswith('.csv') else '\t'))


def prepare(requests):
    import sids_requests as sr
    binary = read('probes.csv')
    ids = sorted({q['record'] for q in binary})
    selected = [r for r in requests if r['sids']['id'] in ids]
    assert len(ids) == len(selected) == 9
    cues = dict(zip(ids, CUES))
    bank = []
    for r in selected:
        rid = r['sids']['id']
        versions = r['sids']['edit_versions']
        choice, = sr.select_edit_versions(r, ('choice',))
        if rid in OPEN:
            versions.append(dict(next(v for v in versions if v['format']=='choice'),
                                 default=False, format='open', prompt=OPEN[rid]))
        target = choice['target_new']
        for fmt in ('yes_no', 'open', 'choice'):
            v, = sr.select_edit_versions(r, (fmt,))
            assert v['sids']['edit_format'] == fmt and not v['sids']['edit_format_fallback']
            assert v['target_new'].lower() == ('yes' if fmt == 'yes_no' else target.lower())
            bank.append(dict(record=rid, kind='direct', format=fmt, prompt=v['prompt'], gold=v['target_new']))
        for q in binary:
            if q['record'] == rid:
                bank.append(dict(record=rid, kind='stable', format='yes_no', prompt=q['question'], gold=q['gold']))
        for q in read('direct_open.tsv'):
            if q['record'] == rid:
                bank.append(dict(record=rid, kind='stable', format='open', prompt=q['question'], gold=q['gold']))
        for i, q in enumerate(x for x in read('foils.tsv') if x['record'] == rid):
            options = [target, q['gold'], q['foil']]
            if ids.index(rid) % 2:
                options[1:] = reversed(options[1:])
            options = options[-i:] + options[:-i]
            for kind, prefix in [('cue', q['context']+' '), ('control', '')]:
                prompt = prefix + q['question']
                for fmt in ('open', 'choice'):
                    suffix = ' Choose one: ' + ' / '.join(options) + '.' if fmt=='choice' else ''
                    bank.append(dict(record=rid, kind=kind, pair=i, format=fmt, prompt=prompt+suffix,
                                     gold=q['gold'], options=options if suffix else []))
        rows = [q for q in bank if q['record']==rid]
        assert len(rows)==28
        assert Counter(q['gold'] for q in rows if q['format']=='yes_no' and q['kind']=='stable')=={'yes':5,'no':5}
        for q in rows:
            if q['kind']=='direct':
                continue
            assert (cues[rid] in q['prompt'].lower()) == (q['kind']!='control'), q
            assert q['gold'].lower()!=target.lower()
            if q['format']=='open':
                assert target.lower() not in q['prompt'].lower()
    assert len(set(q['prompt'] for q in bank))==len(bank)
    return selected, bank


def collect(bank, requests, fmt, tok, generate, directory, step):
    import sids_requests as sr
    ids = [r['sids']['id'] for r in requests]
    assert len(ids)==(1 if step else 9)
    # All binary probes provide cross-topic controls. Matched text controls
    # are local to an edit. Each prompt is generated independently.
    rows = [q for q in bank if q['record'] in ids or
            (q['format']=='yes_no' and q['kind']=='stable')]
    answers = generate([sr.render_prompt(q['prompt'], fmt, tok) for q in rows])
    assert len(answers)==len(rows)
    data = dict(ids=ids, rows=[dict(q, answer=a, raw=b) for q,(a,b) in zip(rows, answers)])
    path = Path(directory)/'samples'/f'cue_{step:06d}.json'
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1))
