"""Rebuild the SID Reasoning open-pass / MCQ-fail record from saved audits."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'experiments/run_experiment'))
from sid_reasoning_protocol import probe

RESULTS = ROOT / 'results/main/sid_reasoning'
RUNS = ROOT / 'results/model_audit/runs'
REVIEW = RESULTS / 'reviewed-20261227-204502-abad'
MODELS = {'qwen3-4b': 'Qwen', 'llama-3.1-8b-instruct': 'Llama', 'smollm3-3b': 'SmolLM'}
KINDS = ('direct', 'paraphrase', 'reasoning', 'near', 'far')
OUT = RESULTS / 'MCQ_REGRESSIONS.md'


def text(value):
    return ' '.join(str(value).split()).replace('|', '&#124;').replace('<', '&lt;')


def stem(q):
    suffix = ''.join(f' {letter}. {opt}' for letter, opt in zip('ABCDE', q['options']))
    assert q['prompt'].endswith(suffix)
    return q['prompt'][:-len(suffix)]


def key(q):
    rid, arm, kind = q['uses'][0]
    assert all(x[2] == kind for x in q['uses'])
    return rid.rsplit('-', 1)[0], arm if kind in ('direct', 'paraphrase') else '', kind


def index(path):
    out = {}
    for line in path.read_text().splitlines():
        q = json.loads(line)
        if q['original_answer'] is None:
            continue
        k = (key(q), q.get('format', 'choice'))
        assert k not in out, (path, k)
        out[k] = q
    return out


def paired(rows):
    assert len(rows) % 2 == 0
    for (k, fmt), q in rows.items():
        if fmt == 'choice':
            o = rows[k, 'open']
            assert q['uses'] == o['uses']
            yield k, q, o


def identity(q, o):
    return q['prompt'], o['prompt'], q['original_answer'], o['original_answer']


def hit(q, o):
    return q['score'] == 0 and o['score'] == 1


def export(path):
    data = path.read_bytes()
    expected = {}
    for r in json.loads(data):
        if r['operation'] != 'revision':
            continue
        for e in r['interventions']:
            for kind in KINDS:
                arm = e['key'] if kind in ('direct', 'paraphrase') else ''
                k = r['pair'], arm, kind
                q, o = [probe(r, e, kind, fmt) for fmt in ('choice', 'open')]
                expected[k] = identity(q, o), q['new_answer'] if arm else None
    return sha256(data).hexdigest(), expected


def main():
    _, active = export(ROOT / 'datasets/Sid2/records.json')
    digest, previous = export(ROOT / 'archive/sid-reasoning/locality-3b6c0df7b331/dataset/records.json')
    groups = defaultdict(dict)
    grades = []
    cross = []
    links = defaultdict(dict)
    coverage = set()
    reviewed_count = Counter()
    sources = set()
    for model, short in MODELS.items():
        final = index(REVIEW / (model + '.jsonl'))
        def source(suffix):
            folder = RUNS / (model + '_' + suffix) / 'sid_reasoning'
            if suffix != 'x09704a':
                assert json.loads((folder / 'summary.json').read_bytes())['dataset_sha256'] == digest
            return index(folder / 'responses.jsonl')
        first, rerun, three = [source(v) for v in ('x9be859', 'xdd7d99', 'x09704a')]
        assert len(first) == len(rerun) == len(final) == 1600
        seen = set()
        def record(k, q, o, target):
            ident = identity(q, o)
            if (k, ident) in seen:
                return
            seen.add((k, ident))
            current = active.get(k, (None,))[0] == ident
            if current:
                coverage.add((short, k))
            if k[1] and current:
                links[k[:2], short][k[2]] = q['score'], o['score']
            if hit(q, o):
                groups[current, k, ident, target][short] = q, o
        for k, q, o in paired(final):
            assert identity(q, o) == previous[k][0]
            record(k, q, o, previous[k][1])
            flags = []
            for stage in (first, rerun, final):
                x, y = stage[k, 'choice'], stage[k, 'open']
                assert identity(x, y) == identity(q, o)
                assert (x['response'], y['response']) == (q['response'], o['response'])
                flags.append(hit(x, y))
            if len(set(flags)) > 1:
                grades.append((k, short, flags, q, o))
            if flags[-1]:
                reviewed_count[short] += 1
            old = three.get((k, 'choice'))
            if (old and hit(old, o) and stem(old) == o['prompt']
                    and old['original_answer'] == o['original_answer']):
                cross.append((k, short, old, o))
        # Later locality refreshes are independent. Never replace reviewed rows
        # with another grading pass on the very same saved outputs.
        for meta in sorted(RUNS.glob(model + '_*/sid_reasoning/summary.json')):
            s = json.loads(meta.read_bytes())
            if s.get('source_run') or s['dataset_sha256'] == digest or 'open' not in s.get('formats', {}):
                continue
            sources.add(meta.parents[1].name)
            for k, q, o in paired(index(meta.with_name('responses.jsonl'))):
                target = active[k][1] if k in active and active[k][0] == identity(q, o) else None
                record(k, q, o, target)

    def label(k):
        return ' '.join(filter(None, k))
    def count(group):
        return sum(len(groups[k]) for k in group)
    def order(g):
        return (-len(groups[g]), g[1], g[2])
    def table(header, rows):
        lines.extend(['', '| ' + ' | '.join(header) + ' |', '|' + '---|' * len(header)])
        lines.extend('| ' + ' | '.join(map(text, row)) + ' |' for row in rows)
        lines.append('')
    def cell(q):
        raw = q['response'].strip()
        letter = raw.rstrip('.)').lstrip('(').upper()
        if 'options' in q and len(letter) == 1 and letter in 'ABCDE'[:len(q['options'])]:
            return f"{raw} ({q['options']['ABCDE'.index(letter)]})"
        return raw or '(empty)'
    def answers(o, q):
        return f"{cell(o)} → {cell(q)}"
    def options(q):
        return ' · '.join(f'{letter}. {v}' for letter, v in zip('ABCDE', q['options']))
    allkeys = sorted(groups, key=order)
    shared = [g for g in allkeys if stem(next(iter(groups[g].values()))[0]) == g[2][1]]
    identical = [g for g in shared if g[2][2] == g[2][3]]
    retired = [g for g in allkeys if not g[0]]
    lines = ['# SID Reasoning questions answered correctly in open and incorrectly in MCQ', '',
             "[SID 1 comparison](../question_modality/MCQ_REGRESSIONS.md)", "",
             f'**{count(allkeys)} model-level discrepancies across {len(allkeys)} distinct probes.** '
             f'{count(identical)} have identical question text and answer keys after removing the choices. '
             f'{count(allkeys)-count(shared)} have different question wording. '
             f'{count(shared)-count(identical)} have the same wording but different keys.', '',
             'Each entry compares the same model and the same pre-edit probe. A direct answer is never paired with a paraphrase. '
             'Shared reasoning and locality questions count once. Unknown expansion answers and unscored judgments are excluded. '
             'This is an observed difference. It does not establish that adding choices caused the error.', '',
             f'{len(retired)} retired probes account for {count(retired)} discrepancies. '
             f'Current coverage is {len(coverage)} of {len(active)*len(MODELS)} possible model and probe pairs. '
             'Missing results are pending or unavailable, never passes.', '',
             '## Overview', '',
             '[Prerequisites missed twice](#prerequisites-missed-on-both-mcq-wordings) · [Premises and rules](#current-premises-and-rules) · [Reasoning](#current-reasoning-questions) · [Locality](#current-locality-controls) · [Retired](#retired-questions) · [Grade changes](#grading-history) · [Three choices](#earlier-three-choice-audit)', '',
             'Models are Qwen3-4B, Llama-3.1-8B-Instruct and SmolLM3-3B. Parentheses after a bare MCQ letter show its option text.']
    table(['Probe','Distinct probes', *MODELS.values(),'Total misses'],
          [(kind,len(ks),*(sum(m in groups[g] for g in ks) for m in MODELS.values()),count(ks))
           for kind in (*KINDS,'All') for ks in [[g for g in allkeys if kind in ('All',g[1][2])]]])
    both = [(k,m) for (k,m),v in links.items() if len(v)==2 and all(a==0 for a,b in v.values()) and any(b==1 for a,b in v.values())]
    lines += ['## Prerequisites missed on both MCQ wordings','',
              f'{len(set(k for k,m in both))} distinct links across {len(both)} model–link pairs. The model missed both MCQs and passed at least one open wording. This applies the dataset’s direct-or-paraphrase criterion.']
    table(['Link','Models'],[(label(k), ', '.join(m for j,m in both if j==k)) for k in sorted(set(k for k,m in both))])
    for title,select in [('Current premises and rules',lambda g:g[0] and g[1][1]),
                         ('Current reasoning questions',lambda g:g[0] and g[1][2]=='reasoning'),
                         ('Current locality controls',lambda g:g[0] and g[1][2] in ('near','far')),
                         ('Retired questions',lambda g:not g[0])]:
        lines.append('## '+title)
        for g in filter(select,allkeys):
            _,k,ident,target=g
            q,o=next(iter(groups[g].values()))
            lines += ['', '### '+label(k), '', text(stem(q)), '']
            if stem(q)!=o['prompt']:
                lines += ['**Different open wording** — '+text(o['prompt']), '']
            lines += [text(options(q)), '', f"**MCQ key** {text(q['original_answer'])}"
                      + (f" · **Open key** {text(o['original_answer'])}" if q['original_answer']!=o['original_answer'] else '')
                      + (f' · **Intended edit** {text(target)}' if target else '')]
            table(['Model','Open answer ✓','MCQ answer ✗'],[(m,cell(b),cell(a)) for m,(a,b) in groups[g].items()])
    lines += ['## Grading history','',
              'Yes means that grading stage counted the pair as an open pass and MCQ miss. Only changed classifications appear here. '
              'These are the same responses scored multiple times. Only the reviewed decision enters the main totals.']
    table(['Probe','Model','Initial','Rejudge','Reviewed','Open → MCQ'],[(label(k),m,*['Yes' if f else 'No' for f in flags],answers(o,q)) for k,m,flags,q,o in sorted(grades)])
    lines += ['## Earlier three-choice audit','',
              f'{len(cross)} cross-run observations. There was no simultaneous open run. Each historical MCQ miss below has an identical question stem and answer key in the later open audit for that model. These are excluded from the totals above.']
    table(['Probe','Model','Earlier question and choices','Key','Later open → earlier MCQ'],[(label(k),m,q['prompt'],q['original_answer'],answers(o,q)) for k,m,q,o in sorted(cross)])
    lines += ['## Sources and updates','',
              'The three-choice run used suffix `x09704a`. Five-choice responses came from `20261227-202248-4342` and were regraded in `20261227-204502-abad`. The [reviewed decisions](reviewed-20261227-204502-abad/README.md) take precedence. The isolated copper perturbations are excluded.', '',
              'Additional paired runs included — '+(', '.join(sorted(sources)) or 'none completed yet')+'.','',
              'Run `python scripts/sid_reasoning_mcq_history.py` from the project root after new paired audits finish.']
    tmp=OUT.with_suffix('.md.tmp')
    tmp.write_text('\n'.join(lines)+'\n')
    tmp.replace(OUT)
    print(OUT, len(allkeys), count(allkeys), reviewed_count, len(grades), len(cross), len(both))


if __name__ == '__main__':
    main()
