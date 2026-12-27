"""Shared step-zero responses for paired SID runs. No edited outputs or weights."""
import fcntl
import hashlib
import json
import os
import time
from collections import defaultdict, Counter
from pathlib import Path

import sid_thinking as paired
from sid_thinking import audit, main, se, sr


def audit_answers(folder, key):
    meta = json.loads((folder / 'summary.json').read_text())
    thinking = key.endswith('-think')
    if not (meta['model'] == key and meta['chat'] and meta['instruction'] == sr.CHAT_INSTRUCTION
            and meta['chat_shots'] == sr.CHAT_SHOTS
            and meta['examples'] == [list(x) for x in sr.FEW_SHOT_EXAMPLES[:sr.CHAT_SHOTS]]
            and bool(meta['thinking']) == thinking
            and (not thinking or meta['timings']['think_budget'] == audit.THINK_BUDGET)):
        raise ValueError(f"Incompatible baseline audit {folder.name}")
    answers = {}
    for filename in ('responses.jsonl', 'expansion_baselines.jsonl'):
        with (folder / filename).open() as stream:
            for line in stream:
                row = json.loads(line)
                if not row.get('query_key') or not (row.get('response') or '').strip():
                    continue
                identity = row['record_id'], row['query_key'], row['prompt']
                answer = dict(response=row['response'], raw=row['response'], baseline_source='audit')
                if thinking:
                    answer.update(think_forced=row['think_forced'], reasoning_chars=row['reasoning_chars'])
                if identity in answers and answers[identity] != answer:
                    raise ValueError(f"Conflicting audit answers for {identity[:2]}")
                answers[identity] = answer
    return answers


def cache_signature(key, tok):
    # Invalidate on model/tokenizer, generation code or budget changes.
    folder = Path(audit.MODEL_PATHS[key])
    files = [p for p in folder.iterdir() if p.suffix in ('.safetensors', '.json', '.bin', '.jinja', '.model')]
    weights = sorted((p.name, p.stat().st_size, p.stat().st_mtime_ns) for p in files)
    code = [hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest()
            for m in (paired, main, se, sr, audit)] + [hashlib.sha256(Path(__file__).read_bytes()).hexdigest()]
    return hashlib.sha256(json.dumps([key, weights, tok.chat_template, code]).encode()).hexdigest()


def batches(folder, tasks, generate):
    """Workers claim different batches. A crash releases the lock without publishing partial data."""
    folder.mkdir(parents=True, exist_ok=True)
    todo = list(tasks)
    total = len(todo)
    while todo:
        waiting = []
        for long, questions, entries in todo:
            name = hashlib.sha256(json.dumps([long, questions], ensure_ascii=False).encode()).hexdigest()
            path = folder / (name + '.json')
            if not path.exists():
                with path.with_suffix('.lock').open('a') as lock:
                    try:
                        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    except BlockingIOError:
                        waiting.append((long, questions, entries))
                        continue
                    if not path.exists():
                        results = generate(questions, long)
                        if len(results) != len(questions):
                            raise ValueError("Incomplete baseline generation")
                        tmp = path.with_suffix(f'.{os.getpid()}.tmp')
                        tmp.write_text(json.dumps(results, ensure_ascii=False))
                        os.replace(tmp, path)
            results = json.loads(path.read_text())
            if len(entries) != len(results):
                raise ValueError("Incomplete baseline cache")
            for entry, result in zip(entries, results):
                entry.update(result, baseline_source='shared_generation')
        if len(waiting) < len(todo):
            print(f"Shared baseline: {total-len(waiting)}/{total} batches ready", flush=True)
        elif waiting:
            time.sleep(2)
        todo = waiting


def plan(requests, records, formats, answers):
    def empty(prompts, *args):
        return [('', '')] * len(prompts)
    plain = se.collect_generations(requests, records, 'raw', None, empty, 0, formats=formats)
    extra = main.collect_probes(requests, records, 'raw', None, empty, 0, formats=formats)
    groups = defaultdict(list)
    # The common 311 records keep identical batch boundaries across edit formats.
    has_open = {r['sids']['id']: any(v['format'] == 'open' for v in r['sids']['edit_versions']) for r in requests}
    for data, field in ((plain, 'queries'), (extra, 'probes')):
        data['prompt_format'] = 'chat'
        for row in data['records']:
            rid = row['record_id']
            for k, q in row[field].items():
                long = q.get('kind') == 'reasoning'
                lookup = (rid, k.removeprefix('hinted:'), q['question'])
                if not long and lookup in answers:
                    q.update(answers[lookup])
                else:
                    groups[long, has_open[rid]].append(q)
    work = []
    for (long, _), items in groups.items():
        items.sort(key=lambda q: -len(q['question']))
        for i in range(0, len(items), se.GENERATE_BATCH_SIZE):
            entries = items[i:i+se.GENERATE_BATCH_SIZE]
            work.append((long, [q['question'] for q in entries], entries))
    return plain, extra, work


def collect(directory, root, model, tok, device, key, audit_run, requests, records, formats):
    thinking = key.endswith('-think')
    answers = audit_answers(Path(main.AUDIT_RUNS) / audit_run, key)
    plain, extra, work = plan(requests, records, formats, answers)
    folder = Path(root) / 'baseline_cache' / key / cache_signature(key, tok)
    print(f"Pre-edit {key}: {len(work)} shared batches outside audit", flush=True)

    def generate(questions, long):
        if thinking:
            return [dict(response=a, raw=a, **meta) for a, meta in paired.generate(model, tok, key, questions, long)]
        prompts = [(main.render_reasoning(q, 'chat', tok) if long else sr.render_prompt(q, 'chat', tok))
                   for q in questions]
        return [dict(response=a, raw=raw) for a, raw in se.generate_answers(
            model, tok, prompts, device, 'chat', cut=not long,
            max_new_tokens=main.REASONING_MAX_NEW_TOKENS if long else se.MAX_NEW_TOKENS)]

    batches(folder, work, generate)
    for module, data, field in ((se, plain, 'queries'), (main, extra, 'probes')):
        sources = Counter()
        for row in data['records']:
            for q in row[field].values():
                sources[q['baseline_source']] += 1
                if q.get('kind') == 'reasoning':
                    q['reasoning'] = q['raw']
                    q['response'], q['final_found'] = main.final_answer(q['raw'])
        data.update(thinking=thinking, baseline_audit=audit_run, baseline_sources=dict(sources),
                    baseline_cache_id=folder.name)
        if thinking:
            data['think_budget'] = audit.THINK_BUDGET
        path = Path(module.sample_path(directory, 0))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False))
        print(f"Pre-edit {key} {field}: {dict(sources)}", flush=True)
