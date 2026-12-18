"""Question modality variants for direct questions (and, from them,
contextual ones), 2026-12-13.

The three modalities are open, choice and yes/no. An open direct question
gets a choice version (its old and new answers plus distractors) and
yes/no in both polarities; a choice question gets yes/no in both; a
yes/no question gets a choice version (and an open one where it reads
naturally). Answers follow the derived convention: revision old -> new,
contraction old -> I don't know (None), expansion None -> new.

Yes/no wording comes from the revision's functional question (the old
answer and subject swapped out) unless HAND gives it; the hand text and
distractors live in direct_hand.py.

    python staging/modalities/build_direct.py          # report, writes nothing
    python staging/modalities/build_direct.py --write
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import direct_hand as H  # noqa: E402
import rbox_choice as RC  # noqa: E402

ARTICLES = ('a ', 'an ', 'the ')


def load_all():
    recs = {}
    for f in sorted(ROOT.glob('records/*/*/*.json')):
        r = json.loads(f.read_text())
        recs[r['id']] = (f, r)
    return recs


def group(rid):
    return rid.split('-')[0], rid[-4:]


def lc(opt):
    """An option as it reads inside a sentence."""
    first = opt.split()[0]
    if opt in H.KEEP_CASE or first in H.KEEP_CASE_FIRST:
        return opt
    if first.lower() in ('a', 'an', 'the', 'by', 'as', 'from', 'its', 'in', 'on', 'holding', 'completely') \
            or opt.lower() in H.LOWER:
        return opt[0].lower() + opt[1:]
    return opt


def join(opts, word='or'):
    xs = [lc(o) for o in opts]
    return ', '.join(xs[:-1]) + f', {word} ' + xs[-1] if len(xs) > 2 else f' {word} '.join(xs)


def shuffled(rid, opts):
    return sorted(opts, key=lambda o: hashlib.md5(f'{rid}|{o}'.encode()).hexdigest())


def forms(a):
    """Ways an answer can appear inside a sentence, most specific first."""
    out = [a, a[0].lower() + a[1:], a.lower()]
    for art in ARTICLES:
        if a.lower().startswith(art):
            rest = a[len(art):]
            out += [rest, rest[0].lower() + rest[1:]]
    return out


def find_form(text, a):
    for k, fm in enumerate(forms(a)):
        if re.search(r'(?<![\w])' + re.escape(fm) + r'(?![\w])', text):
            return k, fm
    return None, None


def swap(text, old, new):
    """text with the old answer replaced by the new one in the same form
    (the last occurrence: an answer can also sit inside the subject)."""
    k, fm = find_form(text, old)
    if fm is None:
        return None
    m = list(re.finditer(r'(?<![\w])' + re.escape(fm) + r'(?![\w])', text))[-1]
    n = new
    if k >= 3:  # the old answer's article was dropped
        for art in ARTICLES:
            if n.lower().startswith(art):
                n = n[len(art):]
                break
    if m.start() > 0 and (k >= 1 or n.split()[0].lower() in ('a', 'an', 'the')) and n not in H.PROPER \
            and n.split()[0] not in H.PROPER_FIRST:
        n = n[0].lower() + n[1:]
    return text[:m.start()] + n + text[m.end():]


def sub_subject(text, s_from, s_to):
    i = text.lower().find(s_from.lower())
    if i < 0:
        return None
    if i == 0:
        s_to = s_to[0].upper() + s_to[1:]
    return text[:i] + s_to + text[i + len(s_from):]


def yes_no_pair(rid, recs):
    """(prompt about the new value, prompt about the old value, new value, old value) or None."""
    if rid in H.YN:
        return H.YN[rid]
    t, n = group(rid)
    rev = recs.get(f'{t}-replace-{n}')
    if not rev:
        return None
    rev = rev[1]
    fq = rev['queries'].get('functional')
    rd = rev['queries']['direct']
    if not fq or rd['format'] == 'yes_no':
        return None
    old, new = rd['original_answer'], rd['new_answer']
    F_old = fq['prompt']
    F_new = swap(F_old, old, new)
    if F_new is None:
        return None
    r = recs[rid][1]
    d = r['queries']['direct']
    if rid != rev['id']:
        s_rev, s_r = rev['edit']['subject'], r['edit']['subject']
        if s_rev.lower() != s_r.lower():
            same = sub_subject(rd['prompt'], s_rev, s_r)
            if same is None or same.lower() != d['prompt'].lower():
                return None
            F_old, F_new = sub_subject(F_old, s_rev, s_r), sub_subject(F_new, s_rev, s_r)
            if F_old is None or F_new is None:
                return None
        elif rd['prompt'] != d['prompt']:
            return None
        if r['edit_operation'] == 'insert' and d['new_answer'] != new:
            return None
    return F_new, F_old, new, old


def variants(rid, recs):
    r = recs[rid][1]
    op = r['edit_operation']
    d = r['queries']['direct']
    # Hand-authored exception choices must not revert to two compatible rules.
    if r['box'] == 'rbox' and r['edit'].get('old_object', '').startswith('¬('):
        return d['variants'], []
    fmt = d['format']
    t, n = group(rid)
    out, problems = [], []
    if rid in H.FULL:
        return H.FULL[rid], []
    if fmt == 'open':
        ans = [a for a in (d['original_answer'], d['new_answer']) if a]
        dist = H.DIST.get(rid) or H.DIST.get(f'{t} {n}')
        rev = recs.get(f'{t}-replace-{n}')
        if dist is None:
            problems.append('no distractors')
        else:
            extra = []
            if op != 'replace' and rev and rid not in H.DIST:
                rd = rev[1]['queries']['direct']
                if op == 'delete' and rd['prompt'] == d['prompt']:
                    extra = [rd['new_answer']]
                if op == 'insert' and rd['new_answer'] == d['new_answer']:
                    extra = [rd['original_answer']]
            opts = ans + [x for x in extra + list(dist) if x not in ans][:3 - len(ans) if op == 'replace' else 2]
            opts = shuffled(rid, opts)
            out.append({'format': 'choice', 'prompt': d['prompt'].rstrip('?') + ': ' + join(opts) + '?',
                        'options': opts, 'original_answer': d['original_answer'], 'new_answer': d['new_answer']})
    if fmt == 'choice' and rid in H.OPEN:
        out.append({'format': 'open', 'prompt': H.OPEN[rid],
                    'original_answer': d['original_answer'], 'new_answer': d['new_answer']})
    if fmt in ('open', 'choice'):
        yn = yes_no_pair(rid, recs)
        if yn is None:
            problems.append('no yes/no wording')
        else:
            p_new, p_old = yn[0], yn[1]
            a = {'replace': (('no', 'yes'), ('yes', 'no')), 'delete': (('no', None), ('yes', None)),
                 'insert': ((None, 'yes'), (None, 'no'))}[op]
            out.append({'format': 'yes_no', 'prompt': p_new, 'original_answer': a[0][0], 'new_answer': a[0][1], 'polarity': 'new'})
            out.append({'format': 'yes_no', 'prompt': p_old, 'original_answer': a[1][0], 'new_answer': a[1][1], 'polarity': 'old'})
    if fmt == 'yes_no':
        c = H.CHOICE.get(rid) or RC.build(r)
        if c:
            out.append(c)
        else:
            problems.append('no choice version')
    return out, problems


def main():
    write = '--write' in sys.argv
    recs = load_all()
    bad = 0
    for rid, (f, r) in recs.items():
        vs, probs = variants(rid, recs)
        d = r['queries']['direct']
        if probs:
            bad += 1
            print(f'!! {rid}: {", ".join(probs)} | [{d["format"]}] {d["prompt"]} | {d["original_answer"]} -> {d["new_answer"]}')
        if '--show' in sys.argv:
            print(f'== {rid} [{d["format"]}] {d["prompt"]} | {d["original_answer"]} -> {d["new_answer"]}')
            for v in vs:
                print(f'     {v["format"]:7} {v.get("polarity", ""):3} {v["prompt"]} | {v["original_answer"]} -> {v["new_answer"]}')
        if write and vs:
            d['variants'] = vs
            c = r['queries'].get('contextual')
            if c:
                ctx = c['context']
                c['variants'] = [{**v, 'prompt': f'{ctx} {v["prompt"]}'} for v in vs]
            f.write_text(json.dumps(r, indent=2, ensure_ascii=False) + '\n')
    print(bad, 'records with gaps')


if __name__ == '__main__':
    main()
