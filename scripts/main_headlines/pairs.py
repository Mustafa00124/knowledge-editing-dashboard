"""Join three conditions by question, independently of checkpoint order."""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from extract import BASE, FORMATS, METHODS, MODELS, ROOT, cohort

DATA = ROOT / 'datasets/SidsDataset'
sys.path[:0] = [str(ROOT / 'experiments/run_experiment'), str(DATA)]
import sid_evaluation as se
import validate


def snapshot_queries(record):
    """The reviewed runs predate GenKEdit's multiple-choice retraction probe."""
    for q in se.record_queries(record):
        if q['query_type'] == 'functional' and q['format'] != 'yes_no':
            continue
        yield q


def read_run(path):
    steps = [{}, {}]
    with path.open() as stream:
        info = json.loads(next(stream))
        for line in stream:
            step, rec = json.loads(line)
            rid = rec['record_id']
            dst = steps[bool(step)].setdefault(rid, {})
            part = rec.get('queries', rec.get('probes'))
            if dst.keys() & part.keys():
                raise ValueError(f"Multiple checkpoints for {rid}")
            dst.update(part)
    if steps[0].keys() != steps[1].keys() or len(steps[0]) != info['ds_size']:
        raise ValueError(f'Incomplete records in {path}')
    return info, steps


def audit(name):
    facts, rules = {}, {}
    with (ROOT / 'results/model_audit/runs' / name / 'responses.jsonl').open() as stream:
        for line in stream:
            a = json.loads(line)
            if a['query_type'] == 'check_fact':
                facts[a['record_id'], a['fact']] = a['score']
            elif a['query_type'] == 'check_relation':
                rules[a['relation'], a['tag']] = a['score']
    return facts, rules


def checks(record, item, relations, scores):
    facts, rules = scores
    need = [facts.get((record['id'], f)) for f in validate.unstated_facts(item, record)]
    rule = validate.relation_property(record, item, relations)
    if rule:
        need.append(rules.get(rule))
    if not need:
        return 'none'
    if 0 in need:
        return 'miss'
    return 'incomplete' if None in need else 'passed'


def subtype(rec):
    if rec['box'] == 'abox':
        return 'set' if rec['revision'] == 'set' else rec['assertion']
    kinds = {q['edit_subtype'] for q in rec['queries']['derived']}
    if len(kinds) != 1:
        raise ValueError(rec['id'])
    return kinds.pop()


def direct_key(rec, fmt):
    versions = se.sids_requests.edit_versions(rec)
    selected, = se.sids_requests.select_edit_versions({'sids': {'edit_versions': versions}}, [fmt])
    if selected['sids']['edit_format_fallback']:
        raise ValueError(f"Missing {fmt} for {rec['id']}")
    key, = [k for k, t, _, q in se.AQ.all_queries(rec, variants=True)
            if t == 'direct' and q['prompt'].strip() == selected['prompt']
            and se.AQ.question_format(t, q) == fmt and q['new_answer'] == selected['target_new']]
    return key


def same_probe(key, answers, prefix):
    """The in-context post prompt alone may add the supplied edit."""
    if any(a is None for a in answers):
        return False
    ref = answers[0]
    for i, a in enumerate(answers):
        question = a['question']
        if i == 3 and question.startswith(prefix + ' '):
            question = question[len(prefix) + 1:]
        if question != ref['question'] or a.get('expected') != ref.get('expected'):
            return False
        if a.get('base_key') != ref.get('base_key') or a.get('level') != ref.get('level'):
            return False
    return True


def disjoint(q):
    def candidates(side):
        return {str(v).strip().casefold() for v in [q.get(side + '_answer'), *q.get(side + '_accept', [])] if v}
    return not (candidates('original') & candidates('new'))


def answer_polarity(value):
    v = str(value).strip().lower().rstrip('.!。')
    if v in {'yes', 'sí', '是', '是的'}:
        return 1
    if v in {'no', '否', '不是'}:
        return 0
    return None


FIELDS = ('model method edit rid op box subtype topic qtype key fmt lang form inference direction hops '
          'variant polarity positive original world prereq trained pre prelabel contextpre '
          'context post label samepre samegrade corrected yes0 yes1 trace chain ctrace '
          'bridge bridge0 bridgec rule rule0 rulec both both0 bothc '
          'hp_p hp_pc hp_r hp_rc hp_b hp_bc goldlabel').split()


def capture(rec, key, q, item, quartets, stats, prereq, training, method, model, fmt):
    rid = rec['id']
    before, after, base, context = quartets[key]
    signature = q['signature']
    for a in (before, after, base, context):
        if (a.get('query_signature') != signature or a['question'] != q['question']
                or a.get('expected') != (None if q['rule'] == 'locality' else se.expected_fields(q))):
            raise ValueError(f'Stale saved question or gold for {rid} {key}')
    if not disjoint(q):
        stats['overlapping_gold'] += 1
        return None
    qtype = q['query_type']
    name = item.get('form') if qtype == 'propositional' else item.get('derivation')
    aux = []
    if qtype == 'derived' and not q['variant']:
        for probe in ['reasoning:' + key, *['hinted:' + key + '+' + h for h in ('bridge', 'rule', 'both')]]:
            four = quartets.get(probe)
            if not four:
                aux.extend((None, None, None))
                continue
            aligned = same_probe(probe, four, q['edit_context'])
            if not aligned:
                stats['unmatched_probes'] += 1
            if four[0] is None or four[1] is None or four[0]['question'] != four[1]['question']:
                aux.extend((None, None, None))
            elif probe.startswith('reasoning'):
                aux.extend((four[1].get('trace'), four[1]['score'], four[3].get('trace') if aligned else None))
            else:
                aux.extend((four[1]['score'], four[0]['score'], four[3]['score'] if aligned else None))
    else:
        aux = [None] * 12
    stats['matched'] += 1
    # Hint probes can be non-default variants. Compare post-edit prompts directly.
    # Pre-edit probes can describe a different world and are not the plain baseline.
    paired_hints = []
    if qtype == 'derived':
        for level in ('bridge', 'rule', 'both'):
            _, param, _, gold = quartets.get(f'hinted:{key}+{level}', (None,) * 4)
            if param is not None and (param['base_key'] != key or param['level'] != level):
                raise ValueError(f'Unexpected hint probe for {rid} {key}')
            aligned = (param is not None and gold is not None
                       and gold['question'] == q['edit_context'] + ' ' + param['question']
                       and all(param[k] == gold[k] for k in ('base_key', 'level', 'expected')))
            paired_hints.extend((param['score'] if param else None, gold['score'] if aligned else None))
    else:
        paired_hints = [None] * 6
    return (model, method, fmt, rid, rec['edit_operation'], rec['box'], subtype(rec), rec['topic'],
            qtype, key, q['format'], q['language'], name, item.get('inference'), item.get('inference_direction'), item.get('hops'),
            int(q['variant']), item.get('polarity'), answer_polarity(q.get('new_answer')),
            int(q.get('original_answer') is not None), int(q['rule'] == 'worlds' or q.get('indeterminate', False)),
            prereq, int(key in training), before['score'], before['verdict'], base['score'],
            context['score'], after['score'], after['verdict'], int(before['response'] == base['response']),
            int(before['verdict'] == base['verdict']), int(bool(after.get('overwritten_by_codex'))),
            answer_polarity(before['response']), answer_polarity(after['response']), *aux, *paired_hints, context['verdict'])


def assemble(scratch, names=None, methods=METHODS, edits=FORMATS):
    entries = {}
    for name in (cohort() if names is None else names):
        path = scratch / (name + '.jsonl')
        with path.open() as f:
            s = json.loads(next(f))
        if '_editq-combined_' in name:
            if tuple(s['sids_edit_formats']) != FORMATS:
                raise ValueError(f'Unexpected combined formats in {name}')
            fmt = 'combined'
        else:
            fmt, = s['sids_edit_formats']
        entries[s['model'], s['method'], fmt] = path
    recs = {r['id']: r for r in se.sids_requests.load_records(DATA / 'records')}
    relations, _ = validate.load_relations()
    stats, samples, costs = Counter(), {}, []
    keys, source = {}, {}
    with (scratch / 'pairs.csv').open('w') as handle:
        writer = csv.writer(handle)
        writer.writerow(FIELDS)
        for model in MODELS:
            ctx, (c0, c1) = read_run(entries[model, 'edit_context', 'default'])
            if len(c0) != 400:
                raise ValueError('Context controls must cover all 400 test records')
            if not keys:
                for rid in c0:
                    r = recs[rid]
                    keys[rid] = {q['key']: q for q in snapshot_queries(r)}
                    for q in keys[rid].values():
                        q['signature'] = se.query_signature(q)
                    source[rid] = {k: item for k, _, _, item in se.AQ.all_queries(r, variants=True)}
            if set(c0) != set(keys):
                raise ValueError('Context records disagree')
            scores = audit(ctx['sids_audit_run'])
            prereqs = {(rid, k): checks(recs[rid], item, relations, scores)
                       for rid in keys for k, item in source[rid].items() if k.startswith('derived[')}
            for method in methods:
                for fmt in edits:
                    info, (a0, a1) = read_run(entries[model, method, fmt])
                    if info['sids_audit_run'] != ctx['sids_audit_run']:
                        raise ValueError('Model audits disagree')
                    ids = set(a0)
                    if fmt in samples and samples[fmt] != ids:
                        raise ValueError('Edit-format cohorts disagree')
                    samples[fmt] = ids
                    costs.append(info)
                    for rid in a0:
                        rec = recs[rid]
                        train_formats = (FORMATS if rid in samples['open'] else FORMATS[1:]) if fmt == 'combined' else (fmt,)
                        training = {direct_key(rec, f) for f in train_formats}
                        group = (a0[rid], a1[rid], c0[rid], c1[rid])
                        quartets = {k: tuple(g.get(k) for g in group) for k in a0[rid].keys() | a1[rid].keys() | keys[rid].keys()}
                        for key, q in keys[rid].items():
                            if None in quartets[key]:
                                stats['missing'] += 1
                                continue
                            row = capture(rec, key, q, source[rid][key], quartets, stats, prereqs.get((rid, key)),
                                          training, method, model, fmt)
                            if row:
                                writer.writerow(row)
                    print(model, method, fmt, stats, flush=True)
    if {k: len(v) for k, v in samples.items()} != {f: 311 if f == 'open' else 400 for f in edits}:
        raise ValueError('Unexpected edit coverage')
    (scratch / 'coverage.json').write_text(json.dumps(dict(stats=stats, runs=costs, common=sorted(samples['open']))))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scratch', type=Path)
    assemble(parser.parse_args().scratch)
