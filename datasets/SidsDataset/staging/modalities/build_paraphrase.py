"""Question modality variants for ABox and TBox paraphrase questions
(2026-12-13; RBox paraphrases already have theirs).

An open paraphrase gets a choice version (the direct question's options,
in the paraphrase's wording) and yes/no in both polarities; a choice one
yes/no in both; a yes/no one a choice version. The yes/no wording is the
paraphrase's own (para_hand.py), so it differs from the direct
question's yes/no versions. Answers follow build_direct.py.

    python staging/modalities/build_paraphrase.py [--show] [--write]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_direct as B  # noqa: E402
import para_hand as P  # noqa: E402

ANS = {'replace': (('no', 'yes'), ('yes', 'no')), 'delete': (('no', None), ('yes', None)),
       'insert': ((None, 'yes'), (None, 'no'))}


def pair(rid, recs):
    if rid in P.PAIR:
        return P.PAIR[rid]
    t, n = B.group(rid)
    g = P.PAIR.get(f'{t} {n}')
    if g is None:
        return None
    rev = recs[f'{t}-replace-{n}'][1]
    r = recs[rid][1]
    rp, p = rev['queries']['paraphrase'], r['queries']['paraphrase']
    if rid == rev['id']:
        return g
    if r['edit_operation'] == 'delete':
        return g if p['prompt'] == rp['prompt'] else None
    s_rev, s_r = rev['edit']['subject'], r['edit']['subject']
    same = B.sub_subject(rp['prompt'], s_rev, s_r)
    if same is None or same != p['prompt'] or p['new_answer'] != rp['new_answer']:
        return None
    out = tuple(B.sub_subject(x, s_rev, s_r) for x in g)
    return out if None not in out else None


def options(r):
    """The options of the record's direct question as a choice."""
    d = r['queries']['direct']
    for v in d.get('variants') or []:
        if v['format'] == 'choice':
            return v['options']
    return d.get('options')


def variants(rid, recs):
    r = recs[rid][1]
    p = r['queries'].get('paraphrase')
    op = r['edit_operation']
    if not p or int(rid[-4:]) > 14:
        return None, []
    out, probs = [], []
    if rid in P.CHOICE:
        out.append(P.CHOICE[rid])
    elif p['format'] == 'open':
        opts = options(r)
        if not opts:
            probs.append('no options')
        else:
            stem = P.STEM.get(rid) or p['prompt'].rstrip('?')
            out.append({'format': 'choice', 'prompt': stem + ': ' + B.join(opts) + '?',
                        'options': opts, 'original_answer': p['original_answer'], 'new_answer': p['new_answer']})
    if p['format'] in ('open', 'choice'):
        yn = pair(rid, recs)
        if yn is None:
            probs.append('no yes/no wording')
        else:
            a = ANS[op]
            out.append({'format': 'yes_no', 'prompt': yn[0], 'original_answer': a[0][0], 'new_answer': a[0][1], 'polarity': 'new'})
            out.append({'format': 'yes_no', 'prompt': yn[1], 'original_answer': a[1][0], 'new_answer': a[1][1], 'polarity': 'old'})
    elif p['format'] == 'yes_no' and rid not in P.CHOICE:
        probs.append('no choice version')
    return out, probs


def main():
    recs = B.load_all()
    bad = 0
    for rid, (f, r) in recs.items():
        vs, probs = variants(rid, recs)
        if vs is None:
            continue
        p = r['queries']['paraphrase']
        if probs:
            bad += 1
            print(f'!! {rid}: {", ".join(probs)} | [{p["format"]}] {p["prompt"]} | {p["original_answer"]} -> {p["new_answer"]}')
        if '--show' in sys.argv:
            print(f'== {rid} [{p["format"]}] {p["prompt"]} | {p["original_answer"]} -> {p["new_answer"]}')
            for v in vs:
                print(f'     {v["format"]:7} {v.get("polarity", ""):3} {v["prompt"]} | {v["original_answer"]} -> {v["new_answer"]}')
        if '--write' in sys.argv and vs and not probs:
            p['variants'] = vs
            f.write_text(json.dumps(r, indent=2, ensure_ascii=False) + '\n')
    print(bad, 'records with gaps')


if __name__ == '__main__':
    main()
