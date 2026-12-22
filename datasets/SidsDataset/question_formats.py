"""Question format tags and variants (2026-12-12).

Every question of a main-split record carries "format": open, choice, yes_no
or true_false (the answer type it asks for). A question may also carry
"variants": the same question in other formats, so a run can edit and
evaluate on any of them (run_experiment.py --sids_edit_formats and
--sids_eval_formats; the default for both is the question as written).
The shape, the keys ("derived[2]@choice") and the inference rules live in
experiments/model_audit/audit_queries.py, shared with the runner, the model
audit and the dashboard.

    python question_formats.py            # report: formats per question type, tags that disagree
    python question_formats.py --write    # tag every main record's questions (format after prompt)

The dev split (dev/) is frozen and left untagged; readers infer its formats
(audit_queries.question_format). A tag written here can be corrected by hand:
--write keeps an existing tag and reports where it differs from the inference.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / 'experiments' / 'model_audit'))
import audit_queries as AQ  # noqa: E402


def with_format(item, fmt):
    """The item with "format" right after "prompt" (key order kept otherwise)."""
    out = {}
    for k, v in item.items():
        if k == 'format':
            continue
        out[k] = v
        if k == 'prompt':
            out['format'] = fmt
    if 'format' not in out:
        out['format'] = fmt
    return out


def _reverse_probe(item, variant):
    """Check a distinct prompt with complementary golds on every known side."""
    if AQ.format_answer_key(item.get('prompt', '')) == AQ.format_answer_key(variant.get('prompt', '')):
        return False
    expected = {'new': 'yes', 'old': 'no'}.get(variant.get('polarity'))
    if not expected or variant.get('new_answer') != expected:
        return False
    for key in ('original_answer', 'new_answer'):
        answer = item.get(key)
        if answer not in (None, 'yes', 'no') or variant.get(key) != {None: None, 'yes': 'no', 'no': 'yes'}[answer]:
            return False
    return True


def check_variants(qtype, item):
    """Problems with one question's variants (shape only)."""
    out = []
    reverse_seen = False
    for i, v in enumerate(item.get('variants') or []):
        fmt = v.get('format')
        where = f'variants[{i}]'
        if fmt not in AQ.FORMATS:
            out.append(f'{where}: format {fmt!r} is not one of {", ".join(AQ.FORMATS)}')
        if fmt == AQ.question_format(qtype, item):
            # A binary derived probe may also ask its negation. Keep the
            # default question aligned with the formal yes/no assertion.
            if qtype == 'derived' and fmt == 'yes_no' and not reverse_seen and _reverse_probe(item, v):
                reverse_seen = True
            else:
                out.append(f'{where}: same format as the question itself ({fmt})')
        if not str(v.get('prompt') or '').strip():
            out.append(f'{where}: no prompt')
        extra = set(v) - {'format', 'prompt', 'original_answer', 'new_answer', 'options', 'polarity', 'reference',
                          'original_accept', 'new_accept'}
        if extra:
            out.append(f'{where}: unknown field(s) {sorted(extra)}')
        # other right answers of a question with several (SPEC, Accepted answers)
        for k, main in (('original_accept', 'original_answer'), ('new_accept', 'new_answer')):
            if k in v:
                if fmt != 'open':
                    out.append(f'{where}: {k} is for open variants only')
                if not (isinstance(v[k], list) and v[k] and all(isinstance(a, str) and a.strip() for a in v[k])):
                    out.append(f'{where}: {k} must be a non-empty list of answers')
                elif v.get(main) is None:
                    out.append(f'{where}: {k} without {main}')
                elif v[main] in v[k]:
                    out.append(f'{where}: {k} repeats {main}')
        # unrelated questions have no old or new value: their yes/no
        # versions ask about the reference ("true") or a wrong value ("false")
        polarities = ('true', 'false') if qtype in AQ.LOCALITY else ('new', 'old')
        if fmt == 'yes_no':
            for k in ('original_answer', 'new_answer', 'reference'):
                a = v.get(k)
                if a is not None and AQ.format_answer_key(a) not in AQ._YES_NO | AQ._ABSTAIN:
                    out.append(f'{where}: yes/no variant with {k} {a!r}')
            if v.get('polarity') not in polarities:
                out.append(f'{where}: yes/no variant needs polarity "{polarities[0]}" or "{polarities[1]}"')
        if fmt == 'choice':
            opts = v.get('options')
            if not isinstance(opts, list) or len(opts) < 2:
                out.append(f'{where}: choice variant needs an options list of at least 2')
            else:
                plain = {AQ.format_answer_key(o) for o in opts}
                for k in ('original_answer', 'new_answer', 'reference'):
                    a = v.get(k)
                    if a is not None and AQ.format_answer_key(a) not in AQ._ABSTAIN and AQ.format_answer_key(a) not in plain:
                        out.append(f'{where}: {k} {a!r} is not one of its options')
    return out


def main():
    write = '--write' in sys.argv
    counts, differ, problems, changed = Counter(), [], [], 0
    for p in sorted((ROOT / 'records').glob('*/*/*.json')):
        rec = json.loads(p.read_text())
        q = rec['queries']
        touched = False
        for key in list(q):
            items = q[key] if isinstance(q[key], list) else [q[key]]
            new_items = []
            for item in items:
                if not isinstance(item, dict):
                    new_items.append(item)
                    continue
                inferred = AQ.infer_format(key, item)
                tag = item.get('format')
                if tag and tag != inferred:
                    differ.append(f'{rec["id"]} {key}: tagged {tag}, reads as {inferred}: {item["prompt"][:90]}')
                fmt = tag or inferred
                counts[(key, fmt)] += 1
                problems += [f'{rec["id"]} {key} {m}' for m in check_variants(key, item)]
                new = with_format(item, fmt)
                touched |= list(new.items()) != list(item.items())
                new_items.append(new)
            q[key] = new_items if isinstance(q[key], list) else new_items[0]
        if write and touched:
            p.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + '\n')
            changed += 1
    for (key, fmt), n in sorted(counts.items()):
        print(f'{key:16s} {fmt:11s} {n}')
    for line in differ:
        print('tag differs:', line)
    for line in problems:
        print('variant problem:', line)
    if write:
        print(f'{changed} record files tagged')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
