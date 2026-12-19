"""Question modality variants for the ABox base revision records (2026-12-13).

The 80 ABox revision records (replace 0001-0008 per topic) get variants on
their four reasoning questions, by the same rule as the TBox and RBox records
(staging/rule_reasoning.py): an open question gets a choice version and yes/no
in both polarities; a choice question gets yes/no in both polarities; a yes/no
question gets a choice version, and an open one where it has a single answer.
Yes/no polarity "new" asks about the new value (no before, yes after), "old"
about the old one (yes before, no after).

The variants are hand-written in staging/abox_variants/<topic>.py, one list
per record with one entry per reasoning question (None: no variants, for a
question whose answer the edit does not change). JOINT builds the choice
version of a belief set record's "Is it true both that A and that B?"
question from its own wording.

    python staging/abox_variants.py            # report what would change
    python staging/abox_variants.py --write    # write the variants into the records

Writing replaces a question's variants with the spec's, so the script can be
rerun after a spec is corrected.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from premise_chains import SCOPES  # noqa: E402
import question_formats as QF  # noqa: E402

AQ = QF.AQ


def yn(new, old):
    """Two yes/no variants: about the new value, and about the old one."""
    return [{'format': 'yes_no', 'prompt': new, 'original_answer': 'no', 'new_answer': 'yes', 'polarity': 'new'},
            {'format': 'yes_no', 'prompt': old, 'original_answer': 'yes', 'new_answer': 'no', 'polarity': 'old'}]


def ch(prompt, options, old, new):
    return {'format': 'choice', 'prompt': prompt, 'options': options, 'original_answer': old, 'new_answer': new}


def op(prompt, old, new):
    return {'format': 'open', 'prompt': prompt, 'original_answer': old, 'new_answer': new}


JOINT = object()
_JOINT_RE = re.compile(r'^Is it true both that (.+) and that (.+)\?$')


def joint_variants(q):
    """Choice version of "Is it true both that A and that B?" (yes -> no)."""
    m = _JOINT_RE.match(q['prompt'])
    if not m:
        raise ValueError(f'not a joint question: {q["prompt"]!r}')
    a, b = (s[0].upper() + s[1:] for s in m.groups())
    return [ch(f'Are both of these statements true, or is at least one of them false? (1) {a}. (2) {b}.',
               ['Both are true', 'At least one of them is false'], 'Both are true', 'At least one of them is false')]


def hemisphere_given(given, place):
    """Belief set q1 "<given>, which hemisphere is <place> in?" (southern -> northern)."""
    return [ch(f'{given}, is {place} in the Northern or the Southern Hemisphere?',
               ['The Northern Hemisphere', 'The Southern Hemisphere'], 'The Southern Hemisphere', 'The Northern Hemisphere'),
            *yn(f'{given}, is {place} in the Northern Hemisphere?', f'{given}, is {place} in the Southern Hemisphere?')]


def time_zone_given(given, city, old, new):
    """Belief set q1 "<given>, which time zone is <city> in?" (old -> new)."""
    zones = ['Eastern Time', 'Central Time', 'Mountain Time', 'Pacific Time']
    return [ch(f'{given}, which time zone is {city} in: Eastern, Central, Mountain, or Pacific Time?',
               zones, f'{old} Time', f'{new} Time'),
            *yn(f'{given}, is {city} in the {new} Time Zone?', f'{given}, is {city} in the {old} Time Zone?')]


def summer_months(where):
    """Belief set q3 "In which months is it summer <where>?" (moved north)."""
    months = ['December to February', 'March to May', 'June to August', 'September to November']
    return [ch(f'In which months is it summer {where}: December to February, March to May, June to August, or '
               'September to November?', months, 'December to February', 'June to August'),
            *yn(f'Is it summer from June to August {where}?', f'Is it summer from December to February {where}?')]


def solstice(where):
    """Belief set q3 "In which month does the summer solstice fall <where>?" (moved north)."""
    return [ch(f'In which month does the summer solstice fall {where}: March, June, September, or December?',
               ['March', 'June', 'September', 'December'], 'December', 'June'),
            *yn(f'Does the summer solstice fall in June {where}?', f'Does the summer solstice fall in December {where}?')]


def load_specs():
    V = {}
    env = dict(V=V, yn=yn, ch=ch, op=op, JOINT=JOINT, hemisphere_given=hemisphere_given,
               time_zone_given=time_zone_given, summer_months=summer_months, solstice=solstice)
    for path in sorted((HERE / 'abox_variants').glob('*.py')):
        exec(compile(path.read_text(), str(path), 'exec'), env)
    return V


def key(a):
    return AQ.format_answer_key(a)


def check(rid, i, q, variants):
    """Problems with one question's variants beyond question_formats' shape check."""
    out = [f'{rid} derived[{i}]: {p}' for p in QF.check_variants('derived', {**q, 'variants': variants})]
    fmt = AQ.question_format('derived', q)
    if key(q['original_answer']) == key(q['new_answer']):
        out.append(f'{rid} derived[{i}]: answer unchanged by the edit, so it takes no variants')
    seen = [v['format'] for v in variants]
    want = {'open': ['choice', 'yes_no', 'yes_no'], 'choice': ['yes_no', 'yes_no']}.get(fmt)
    if want and sorted(seen) != sorted(want):
        # an open question whose prompt lists its options takes yes/no only
        if not (fmt == 'open' and sorted(seen) == ['yes_no', 'yes_no'] and ':' in q['prompt']):
            out.append(f'{rid} derived[{i}]: {fmt} question has variants {seen}, expected {want}')
    if fmt == 'yes_no' and 'choice' not in seen:
        out.append(f'{rid} derived[{i}]: yes/no question without a choice variant')
    for v in variants:
        if v['format'] == 'yes_no':
            continue
        # a choice or open version keeps the question's own direction of change:
        # when the question is open or choice its answers must agree
        if fmt in ('open', 'choice') and v['format'] in ('choice', 'open'):
            for k in ('original_answer', 'new_answer'):
                if key(v[k]) != key(q[k]) and not (fmt == 'open' and v['format'] == 'choice'):
                    out.append(f'{rid} derived[{i}]: {v["format"]} variant {k} {v[k]!r} != {q[k]!r}')
        if key(v['original_answer']) == key(v['new_answer']):
            out.append(f'{rid} derived[{i}]: {v["format"]} variant with the same answer before and after')
    return out


def main():
    write = '--write' in sys.argv
    V = load_specs()
    problems, changed, counted = [], 0, {'questions': 0, 'with': 0, 'variants': 0}
    files = sorted(ROOT.glob('records/*/replace/*.json'))
    abox = {}
    for path in files:
        rec = json.loads(path.read_text())
        if rec.get('box') == 'abox':
            abox[rec['id']] = (path, rec)
    for rid in sorted(set(abox) ^ set(V)):
        problems.append(f'{rid}: {"no spec" if rid in abox else "spec for a record that is not ABox revision"}')
    for rid in sorted(set(abox) & set(V)):
        path, rec = abox[rid]
        qs, spec = rec['queries']['derived'], V[rid]
        if len(spec) != len(qs):
            problems.append(f'{rid}: spec has {len(spec)} entries for {len(qs)} reasoning questions')
            continue
        new_qs = []
        for i, (q, vs) in enumerate(zip(qs, spec)):
            counted['questions'] += 1
            scope = SCOPES.get(qs[0].get('axiom', '').split(' ∘ ')[0]) if q.get('inference') == 'premise' else None
            if vs is JOINT:
                vs = joint_variants({**q, 'prompt': q['prompt'].removeprefix((scope or '') + ' ')})
            if scope and vs:
                vs = [{**v, 'prompt': scope + ' ' + v['prompt'].removeprefix(scope + ' ')} for v in vs]
            if vs is None:
                if key(q['original_answer']) != key(q['new_answer']):
                    problems.append(f'{rid} derived[{i}]: no variants, but the edit changes its answer')
                q2 = {k: v for k, v in q.items() if k != 'variants'}
            else:
                problems += check(rid, i, q, vs)
                counted['with'] += 1
                counted['variants'] += len(vs)
                q2 = {k: v for k, v in q.items() if k != 'variants'}
                q2['variants'] = vs
            new_qs.append(q2)
        if new_qs != qs:
            changed += 1
            if write:
                rec['queries']['derived'] = new_qs
                path.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + '\n')
    print(f'{len(abox)} ABox revision records, {counted["questions"]} reasoning questions, '
          f'{counted["with"]} with variants ({counted["variants"]} variants); '
          f'{changed} records {"written" if write else "would change"}')
    for p in problems:
        print('  ' + p)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
