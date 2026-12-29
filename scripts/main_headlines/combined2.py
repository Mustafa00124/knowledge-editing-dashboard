"""Matched SID 1 combined2 analysis from the saved, judged runs. No GPU calls."""
import argparse
import csv
import json
import hashlib
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from extract import BASE, MODELS, cohort
from combined import EDITORS

BATCH = 'combined2-20261227-025225'
ORIGINAL = 'combined-20261226-015809'
EDITS = ('choice', 'open', 'combined', 'combined2')
FORMATS = ('choice', 'open')


def jobs():
    for batch, edit in ((BATCH, 'combined2'), (ORIGINAL, 'combined')):
        with (BASE / batch / 'launches.csv').open() as stream:
            for row in csv.DictReader(stream):
                yield row['run_name'], edit
    for name in cohort():
        if name.startswith('rome_'):
            continue
        if name.startswith('edit_context_'):
            yield name, 'context'
        for fmt in FORMATS:
            if '_editq-' + fmt + '_' in name:
                yield name, fmt


def extract_job(job):
    name, edit = job
    run = BASE / 'runs' / name
    s = json.loads((run / 'summary.json').read_bytes())
    assert s['run'] == name and s['split'] == 'test' and s['seed'] == 0 and not s.get('paired_thinking', s['model'] != MODELS[0])
    assert s['sids_prompt_format'] == 'chat' and s['sids_eval_formats'] == ['all']
    assert s['headline_evaluation'] == 'sid_main' and s['finished_at']
    assert s['ds_size'] == (311 if edit == 'open' else 400)
    assert s['num_steps'] == (1 if edit == 'context' else s['ds_size'])
    formats = {'choice':['choice'], 'open':['open'], 'combined':['open','choice','yes_no'],
               'combined2':['open','choice'], 'context':['default']}[edit]
    assert s['sids_edit_formats'] == formats
    meta = {k:s.get(k) for k in ['run', 'method','model','sids_audit_run','hparam_overrides',
                                  'ds_size','edit_sec','finished_at','sids_edit_format_counts']}
    meta['edit'] = edit
    records = [{}, {}]
    for i in range(s['num_steps'] + 1):
        v = json.loads((run / 'samples' / f'sid_step_{i:06d}.json').read_bytes())
        assert v['judged'] and v['step'] == i
        dest = records[bool(i)]
        for r in v['records']:
            rid = r['record_id']
            assert rid not in dest
            if edit in ('combined','combined2'):
                assigned = s['sids_edit_formats_by_record'][rid]
                assert assigned == formats or assigned == formats[1:]
                if i:
                    assert r['trained_formats'] == assigned
            qs = dest[rid] = {}
            for k,q in r['queries'].items():
                # Use exactly the key, expected answers, variant and wording checked by the headline code.
                h = hashlib.sha256(json.dumps([q['question'], q.get('expected'), q['query_signature']],
                                              sort_keys=True).encode()).hexdigest()[:24]
                qs[k] = [q['score'], h, bool(q.get('overwritten_by_codex'))]
    assert records[0].keys() == records[1].keys() and len(records[0]) == s['ds_size']
    dest = SCRATCH / (name + '.json')
    dest.write_text(json.dumps([meta,records], separators=(',',':')))
    print('Extracted', name, flush=True)


def extract():
    names = list(jobs())
    assert len(names) == len(set(names)) == 51
    SCRATCH.mkdir(exist_ok=True, parents=True)
    with ThreadPoolExecutor(10) as pool:
        list(pool.map(extract_job, [j for j in names if not (SCRATCH/(j[0]+'.json')).exists()]))


def pair():
    from pairs import disjoint, se, DATA, direct_key, snapshot_queries
    recs = {r['id']:r for r in se.sids_requests.load_records(DATA/'records')}
    with (BASE/BATCH/'records.csv').open() as stream:
        ids = {r['record_id'] for r in csv.DictReader(stream) if r['assigned_formats']=='open|choice'}
    assert len(ids)==311
    ordinary = sorted(i for i in ids if recs[i]['revision'] != 'set')
    specs = {}
    for rid in ordinary:
        rec = recs[rid]
        groups = defaultdict(dict)
        for q in snapshot_queries(rec):
            kind, fmt, key = q['query_type'], q['format'], q['key']
            fixed = kind in ('functional', 'propositional')
            if (not fixed and fmt not in FORMATS) or not disjoint(q) or q['rule']=='worlds' or q.get('indeterminate'):
                continue
            base = key.split('@')[0]
            label = 'fixed' if fixed else fmt
            assert label not in groups[base]
            sig = hashlib.sha256(json.dumps([q['question'], None if q['rule']=='locality' else se.expected_fields(q),
                                  se.query_signature(q)], sort_keys=True).encode()).hexdigest()[:24]
            groups[base][label] = (key, sig)
        assert all(groups['direct'][f][0]==direct_key(rec,f) for f in FORMATS)
        specs[rid] = {k:v for k,v in groups.items() if 'fixed' in v or set(v)==set(FORMATS)}
    names = list(jobs())
    assert len(names) == 51
    counts = Counter()
    with (SCRATCH/'matched.csv').open('w') as f:
        out = csv.writer(f)
        out.writerow(['model','rid','box','op','base','kind','inference','fmt','manual','context']+
                     [m+'_'+e for m in EDITORS for e in EDITS])
        for model in MODELS:
            tables = {}
            cfg = {}
            audits = set()
            for name, edit in names:
                if model not in name:
                    continue
                meta, data = json.loads((SCRATCH/(name+'.json')).read_bytes())
                method = meta['method']
                assert model == meta['model'] and edit==meta['edit']
                assert ids <= set(data[0])
                audits.add(meta['sids_audit_run'])
                assert cfg.setdefault(method, meta['hparam_overrides'])==meta['hparam_overrides'], name
                tables[method,edit]=data
            assert len(tables)==17 and len(audits)==1
            columns = [('edit_context','context')] + [(m,e) for m in EDITORS for e in EDITS]
            for rid in ordinary:
                rec = recs[rid]
                for base, variants in sorted(specs[rid].items(),key=lambda x:x[0]!='direct'):
                    kind = base.split('[')[0]
                    item = rec['queries']['derived'][int(base[8:-1])] if kind=='derived' else {}
                    local = kind in ('unrelated_near','unrelated_far')
                    values = {}
                    for fmt,(key,sig) in variants.items():
                        rows = [tables[col][step][rid].get(key) for col in columns for step in range(2)]
                        if any(x is None for x in rows):
                            counts['missing']+=1
                            break
                        if not all(x[1]==sig for x in rows):
                            raise ValueError(('Unmatched signature',rid,key,sig,rows[:5]))
                        if not local and any(x[0]!=0 for x in rows[::2]):
                            counts['pre']+=1
                            break
                        if any(x[0] is None for x in rows[1::2]):
                            counts['post']+=1
                            break
                        values[fmt] = [int(any(x[2] for x in rows)), *(x[0] for x in rows[1::2])]
                    if len(values)!=len(variants):
                        if base=='direct':
                            counts['ineligible_record_model']+=1
                            break
                        continue
                    for fmt, vals in values.items():
                        out.writerow([model,rid,rec['box'],rec['edit_operation'],base,kind,item.get('inference'),fmt,*vals])
                        counts[fmt]+=1
            print(model,counts,flush=True)
    print('Candidate records',len(ordinary),flush=True)


ORDER = ['overall','direct','general','invariance','paraphrase','contextual','cross_lingual',
         'functional','reasoning','derived','conceptual','relational','propositional','locality',
         'unrelated_near','unrelated_far']
LABELS = dict(zip(ORDER, ['Overall','Direct','Generalization','Invariance','Paraphrase','Contextual',
                         'Cross-lingual','Old-answer retraction †','Reasoning','DL reasoning','Conceptual DL',
                         'Relational DL','Propositional †','Locality','Near','Far']))
NAMES = dict(zip(MODELS, ['Llama 8B','Qwen 4B','SmolLM 3B']))
NAMES.update(dict(zip(EDITORS,['FT','LoRA','LoCo','AlphaEdit'])))
NAMES.update({'choice':'MCQ','open':'Open'})
OUT = BASE / BATCH / 'analysis'


def metrics(frame, fmt, methods=EDITORS, fixed=False, draws=0):
    import numpy as np
    rid = sorted(frame.rid.unique())
    sample = None
    if draws:
        sample = np.random.default_rng(42).multinomial(len(rid), [1/len(rid)]*len(rid), size=draws)
    result, boot = {}, {}
    frame = frame[frame.fmt.isin([fmt,'fixed'] if fixed else [fmt])].copy()
    for e in EDITS:
        frame[e] = 100 * frame[[m+'_'+e for m in methods]].mean(axis=1)
    def leaf(k, part):
        vals = part.groupby('rid')[list(EDITS)].mean()
        if not len(vals):
            return
        result[k] = (vals.mean().values, set(vals.index), len(part))
        if draws:
            ix = [i for i,r in enumerate(rid) if r in vals.index]
            w = sample[:,ix].astype(float)
            boot[k] = (w @ vals.values) / w.sum(axis=1)[:,None]
    def merge(k, children):
        if all(x in result for x in children):
            result[k] = (np.mean([result[x][0] for x in children],axis=0),
                         set.union(*(result[x][1] for x in children)),sum(result[x][2] for x in children))
            if draws:
                boot[k] = np.mean([boot[x] for x in children],axis=0)
    for k,x in frame.groupby('kind'):
        leaf(k,x)
    dl = frame[frame.kind=='derived']
    for k,x in dl.groupby('inference'):
        leaf(k,x)
    merge('invariance',['paraphrase','contextual','cross_lingual'] + (['functional'] if fixed else []))
    merge('reasoning',['derived'] + (['propositional'] if fixed else []))
    merge('general',['invariance','reasoning'])
    merge('locality',['unrelated_near','unrelated_far'])
    merge('overall',['direct','general','locality'])
    records = {}
    col = EDITS.index(fmt)
    for key in ORDER:
        if key not in result:
            continue
        values, record_ids, n = result[key]
        x = dict(metric=key,records=len(record_ids),questions=n,**dict(zip(EDITS,values)))
        x['delta'] = values[3] - values[col]
        x['v_combined'] = values[3] - values[2]
        if draws:
            x['low'],x['high'] = np.percentile(boot[key][:,3]-boot[key][:,col],[2.5,97.5])
        records[key] = x
    return records


def report():
    import pandas as pd
    d = pd.read_csv(SCRATCH/'matched.csv')
    cases = ['rid','model','base']
    genuine = d[d.fmt!='fixed']
    assert not d.duplicated(cases+['fmt']).any() and genuine.groupby(cases).size().eq(2).all()
    assert set(d.model)==set(MODELS)
    assert d[[m+'_'+e for m in EDITORS for e in EDITS]].isin([0,1]).all().all()
    OUT.mkdir(parents=True,exist_ok=True)
    records = []
    # Remove a manual correction on either member, and remove the record/model
    # if its direct pair included an override.
    clean = d[d.groupby(cases).manual.transform('max').eq(0)]
    clean = clean.merge(clean[clean.kind.eq('direct')][['model','rid']].drop_duplicates(),on=['model','rid'])
    tables = {}
    for f in FORMATS:
        def add(name, data, methods=EDITORS, fixed=False, draws=0):
            group = metrics(data, f, methods, fixed=fixed, draws=draws)
            for row in group.values():
                records.append(dict(eval=f,scope=name,**row))
            tables[name,f] = group
        add('pure',d,draws=5000)
        add('headline',d,fixed=True,draws=5000)
        add('no_overrides',clean)
        add('without_alphaedit',d,EDITORS[:-1],draws=5000)
        for model in MODELS:
            data=d[d.model.eq(model)]
            add(model,data)
            for method in EDITORS:
                add(model+' '+method,data,[method])
        for method in EDITORS:
            add(method,d,[method])
        for op in ('insert','replace'):
            add(op,d[d.op==op])
    df = pd.DataFrame(records)
    df.to_csv(OUT/'metrics.csv',index=False,float_format='%.6f')
    with (OUT/'runs.csv').open('w') as handle:
        writer=csv.writer(handle)
        writer.writerow(['method','model','edit','n','run','finished_at','edit_sec'])
        for name,edit in jobs():
            meta=json.loads((SCRATCH/(name+'.json')).read_bytes())[0]
            writer.writerow([meta['method'],meta['model'],edit,meta['ds_size'],name,meta['finished_at'],meta['edit_sec']])
    print(df[df.scope=='pure'].round(2).to_string(index=False))
    print('Rows flagged as reviewed',d.manual.sum(),'of',len(d))
    model_count = len(d[['model','rid']].drop_duplicates())
    print('Model records',model_count,'records',d.rid.nunique())
    make_readme(tables,d,model_count)


def make_readme(tables, d, model_count):
    lines = []
    write = lines.append
    write("""# SID 1 · Does editing with both formats beat each specialist?

**No clear win on both.** On MCQ evaluation, Combined2 gains on DL reasoning but loses on direct recall. The overall change is small and uncertain. On open evaluation, lower direct recall and invariance lead to an overall loss. Dropping yes/no training improves open performance over the original combined run but leaves a gap to open-only editing.

Each table compares the same probes and editors. Scores are percentages. Δ is Combined2 minus the single-format editor named in the heading, in percentage points. C1 trained on MCQ, open and yes/no. C2 trained on MCQ and open. Neither fixed-format probes nor yes/no scores count in the first two tables. R counts distinct records and N counts model–question pairs before averaging editors.""")
    for f in FORMATS:
        write(f'\n## {NAMES[f]} evaluation against {NAMES[f]} editing\n')
        write('| Metric | R | N | Single | C1 | C2 | Δ | 95% interval for Δ | C2 − C1 |')
        write('|---|---:|---:|---:|---:|---:|---:|---:|---:|')
        for k,x in tables['pure',f].items():
            if k=='reasoning':
                continue
            write(f"| {LABELS[k]} | {x['records']} | {x['questions']} | {x[f]:.2f} | {x['combined']:.2f} | "
                  f"{x['combined2']:.2f} | {x['delta']:+.2f} | [{x['low']:+.2f}, {x['high']:+.2f}] | {x['v_combined']:+.2f} |")
    cells = [m+' '+e for m in MODELS for e in EDITORS]
    wins = sum(all(tables[s,f]['overall']['delta']>0 for f in FORMATS) for s in cells)
    write(f"""
## Consistency across models and editors

C2 wins both overall comparisons in **{wins} of {len(cells)}** model–editor cells by point estimate. The three editors besides AlphaEdit each have positive pooled changes on both formats. Their open gains are small. Removing AlphaEdit is an exploratory check motivated by the observed results.

| Group | MCQ Δ | Open Δ | MCQ DL Δ | Open DL Δ |
|---|---:|---:|---:|---:|""")
    for s in (*EDITORS,*MODELS,*cells,'insert','replace'):
        label = ' · '.join(NAMES.get(a,a.title()) for a in s.split())
        values = [tables[s,f][k]['delta'] for k in ['overall','derived'] for f in FORMATS]
        write('| '+label+' | '+' | '.join(f'{v:+.2f}' for v in values)+' |')
    write("""
## Sensitivity to editor selection, grading and fixed probes

| Comparison | MCQ Δ | Open Δ |
|---|---:|---:|""")
    for scope, title, keys in [
        ('without_alphaedit','Without AlphaEdit',['overall']),
        ('no_overrides','Without flagged judgments',['overall']),
        ('headline','Including fixed probes',['overall','general','invariance','reasoning','functional','propositional'])]:
        for k in keys:
            vals = []
            for f in FORMATS:
                x = tables[scope,f][k]
                vals.append(f"{x['delta']:+.2f}" + (f" [{x['low']:+.2f}, {x['high']:+.2f}]" if 'low' in x else ''))
            write('| '+title+' · '+LABELS[k]+' | '+' | '.join(vals)+' |')
    write(f"""
† The headline check adds the same old-answer yes/no and propositional probes to each evaluation. The single editor changes across columns. This recomputes the headline formula on the paired cohort, so historical dashboard values can differ. The grading check drops both formats of any question with a flagged override, and the full model–record pair if the direct probe was flagged. There were {int(d.manual.sum())} flagged rows across {len(d):,} rows including fixed probes. Unflagged scoring errors could remain.

## Coverage and calculation

- The 12 C2 runs finished on 400 SID 1 test records each. We exclude 89 records with MCQ-only training in C2, then 20 belief-set records. Of 291 candidates × 3 models, {model_count} model–record pairs spanning {d.rid.nunique()} records have eligible direct questions in both formats.
- We verify matching prompts, signatures and targets against SID 1. Each ordinary question must be eligible in both formats for the same model across all 16 parameter runs and its in-context control. We require a scored post-edit response and a pre-edit score of zero on the new target for nonlocal probes. This does not guarantee knowledge of the old answer. Locality scores preservation of the prior response. We omit indeterminate questions, worlds and overlapping original/new targets. Context is used for eligibility only.
- We average editors equally for each model–question pair, then average eligible pairs within each record and records equally for each metric. Invariance averages paraphrase, contextual and cross-lingual. Reasoning uses DL. Generalization averages invariance and reasoning. Locality averages near and far. Overall averages direct, generalization and locality. The headline check adds retraction as a fourth invariance component and averages DL with propositional reasoning. Conceptual and relational are diagnostic subsets of DL and may share records.
- Intervals use 5,000 paired record bootstrap draws with seed 42, preserving question, model and editor dependencies within records. They describe record sampling uncertainty only. We have one run seed, no multiple-comparison adjustment and unequal numbers of training examples per edit. Hyperparameter overrides match within model and method. ROME has no joint run.
- [Runs](runs.csv) lists the 51 source runs. [Metrics](metrics.csv) includes both single editors in each evaluation and subgroup breakdowns. The analysis reads the saved judged samples for `{BATCH}`, `{ORIGINAL}` and the SID main cohort.

## Reproduce from the project root

Use a fresh scratch directory to avoid reusing cached samples. The report step needs NumPy and pandas.

```bash
scratch=$(mktemp -d)
python3.12 scripts/main_headlines/combined2.py extract "$scratch"
python3.12 scripts/main_headlines/combined2.py pair "$scratch"
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/main_headlines/combined2.py report "$scratch"
```""")
    (OUT/'README.md').write_text('\n'.join(lines)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('task', choices=['extract','pair','report'])
    parser.add_argument('scratch', type=Path)
    args = parser.parse_args()
    SCRATCH = args.scratch
    if args.task == 'extract':
        extract()
    elif args.task == 'pair':
        pair()
    else:
        report()
