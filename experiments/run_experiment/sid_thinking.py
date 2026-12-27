"""Paired native thinking evaluation on the same live weights as ordinary SID."""
import json
from pathlib import Path

import sid_evaluation as se
import sid_main_evaluation as main
import sids_requests as sr
import audit  # experiments/model_audit, also used for the pre-edit checks


def generate(model, tok, key, questions, long=False):
    """Use the audit's native template, budget and forced close. Keep only final text."""
    side = tok.padding_side
    tok.padding_side = 'left'
    try:
        answers, meta = audit.generate_thinking(
            model, tok, key, questions, se.GENERATE_BATCH_SIZE, {},
            main.REASONING_INSTRUCTION if long else sr.CHAT_INSTRUCTION,
            0 if long else sr.CHAT_SHOTS, audit.THINK_BUDGET,
            long_answer_tokens=main.REASONING_MAX_NEW_TOKENS if long else None)
    finally:
        tok.padding_side = side
    if len(questions) != len(answers) or len(meta) != len(answers):
        raise RuntimeError("Missing native thinking responses")
    return [(v, {'think_forced': m['forced'], 'reasoning_chars': len(m['reasoning'])})
            for v, m in zip(answers, meta)]


def collect(directory, model, tok, key, requests, records, step, offset, formats):
    # Build the same ordered evaluation plan, then batch plain and hinted prompts
    # together. Never call the editor or change the tokenizer's chat template.
    def placeholders(prompts, *args):
        return [('', '')] * len(prompts)

    plain = se.collect_generations(requests, records, 'raw', tok, placeholders,
                                   step, offset, formats=formats)
    extra = main.collect_probes(requests, records, 'raw', tok, placeholders,
                                step, offset, formats=formats)
    groups = {False: [], True: []}
    for payload, field in ((plain, 'queries'), (extra, 'probes')):
        payload.update(prompt_format='chat', thinking=True, think_budget=audit.THINK_BUDGET)
        for row in payload['records']:
            for q in row[field].values():
                groups[q.get('kind') == 'reasoning'].append(q)
    for long, entries in groups.items():
        if not entries:
            continue
        results = generate(model, tok, key, [q['question'] for q in entries], long)
        for q, (answer, meta) in zip(entries, results):
            q.update(raw=answer, response=answer, **meta)
            if long:
                q['reasoning'] = answer
                q['response'], q['final_found'] = main.final_answer(answer)
    for module, payload in ((se, plain), (main, extra)):
        path = Path(module.sample_path(directory, step))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, ensure_ascii=False))


def finalize(directory, checkpoint, records, judge, model, audit_run):
    """Judge each mode against its own step zero and matching reviewed audit."""
    path = Path(directory) / 'checkpoints.jsonl'
    # Only copy checkpoint metadata, never the non-thinking evaluation labels.
    with open(checkpoint) as src, path.open('w') as dst:
        for line in src:
            row = json.loads(line)
            row['evaluations'] = {}
            row['thinking'] = True
            dst.write(json.dumps(row) + '\n')
    sid, info = se.finalize(directory, path, records, judge, salt=model, grouped=True, judge_check=False)
    full, probes = main.finalize(directory, path, records, judge, salt=model, grouped=True,
                                 model=model + '-think', audit_run=audit_run)
    result = dict(model=model, thinking=True, edit_thinking=False, sids_audit_run=audit_run,
                  think_budget=audit.THINK_BUDGET, sid_evaluation=info, sid_main_evaluation=probes,
                  evaluations={'sid': sid, 'sid_main': full})
    (Path(directory) / 'summary.json').write_text(json.dumps(result, indent=2))
    return result
