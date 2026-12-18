"""Choice versions of the yes/no cross-lingual questions: RBox records and
the geography TBox groups asked as yes/no. Wording in xl_rbox_hand.py;
relation names otherwise taken from the records' own cross-lingual
questions (the group's own wording first). Options follow the English
direct question's choice version, answers are taken from it by position.

  python3 staging/modalities/build_xl_rbox.py --show | --write
"""
import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import xl_common as X  # noqa: E402
import xl_rbox_hand as H  # noqa: E402

LANGS = ('zh', 'es')
SYM = {'symmetric': ('对称的', 'Simétrica'), 'asymmetric': ('非对称的', 'Asimétrica'), 'neither': ('两者都不是', 'Ninguna de las dos')}


def quoted(p, lang):
    return re.findall(r'“([^”]+)”', p) if lang == 'zh' else re.findall(r'«([^»]+)»', p)


def name_maps(recs):
    """{group: {english: {lang: name}}} and the same over all records."""
    local = collections.defaultdict(lambda: collections.defaultdict(dict))
    glob_ = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for rid, (_, r) in recs.items():
        if not 15 <= int(rid[-4:]) <= 20:
            continue
        en = [e.lower() for e in re.findall(r"'([^']+)'", r['queries']['direct']['prompt'])]
        t, _, n = rid.split('-')
        for x in r['queries']['cross_lingual']:
            loc = quoted(x['prompt'], x['language'])
            if len(en) == len(loc):
                for a, b in zip(en, loc):
                    local[f'{t} {n}'][a].setdefault(x['language'], b)
                    glob_[a][x['language']][b] += 1
    return local, glob_


def tr(name, lang, g, local, glob_):
    name = name.strip("'").lower()
    if lang in local[g].get(name, {}):
        return local[g][name][lang]
    if name in glob_ and glob_[name][lang]:
        return glob_[name][lang].most_common(1)[0][0]
    if name in H.REL:
        return H.REL[name][LANGS.index(lang)]
    return None


def build(rid, recs, local, glob_):
    t, op, n = rid.split('-')
    g = f'{t} {n}'
    r = recs[rid][1]
    if r['box'] == 'rbox' and r['edit'].get('old_object', '').startswith('¬('):
        return {x['language']: x['variants'] for x in r['queries']['cross_lingual']}, []
    v = next(v for v in r['queries']['direct']['variants'] if v['format'] == 'choice')
    en_opts = v['options']
    idx = lambda a: None if a is None else en_opts.index(a)  # noqa: E731
    io, inew = idx(v['original_answer']), idx(v['new_answer'])
    p = v['prompt']
    out, probs = {}, []
    for x in r['queries']['cross_lingual']:
        lang = x['language']
        li = LANGS.index(lang)
        if rid in H.CH:
            prompt, opts = H.CH[rid][lang]
        elif 'symmetric, asymmetric, or neither' in p:
            q = quoted(x['prompt'], lang)
            if not q:
                probs.append(f'{lang}: no relation name'); continue
            opts = [SYM[o.lower()][li] for o in en_opts]
            prompt = (f'“{q[0]}”这一关系是对称的、非对称的，还是两者都不是？' if lang == 'zh'
                      else f'¿La relación «{q[0]}» es simétrica, asimétrica o ninguna de las dos?')
        elif 'inverse of which' in p or 'broader relations' in p:
            m = re.match(r"'([^']+)' is the inverse of which", p) or re.search(r"is '([^']+)' a subproperty", p)
            q = quoted(x['prompt'], lang)
            subj = q[0] if q else tr(m.group(1), lang, g, local, glob_)
            if subj is None and op == 'insert':
                subj = m.group(1)  # made-up relation names stay in English
            opts = [tr(o, lang, g, local, glob_) for o in en_opts]
            if subj is None or None in opts:
                probs.append(f'{lang}: untranslated {m.group(1) if subj is None else [o for o, z in zip(en_opts, opts) if z is None]}')
                continue
            if lang == 'zh':
                lst = '、'.join(f'“{o}”' for o in opts[:-1]) + f'还是“{opts[-1]}”'
                prompt = (f'“{subj}”是以下哪个关系的逆关系：{lst}？' if 'inverse' in p
                          else f'“{subj}”是以下哪个更宽泛关系的子关系：{lst}？')
            else:
                lst = ', '.join(f'«{o}»' for o in opts[:-1]) + f' o «{opts[-1]}»'
                prompt = (f'¿De cuál de estas relaciones es «{subj}» la relación inversa: {lst}?' if 'inverse' in p
                          else f'¿De cuál de estas relaciones más amplias es «{subj}» una subpropiedad: {lst}?')
        else:
            probs.append(f'{lang}: no wording'); continue
        if len(opts) != len(en_opts):
            probs.append(f'{lang}: {len(opts)} options, English has {len(en_opts)}'); continue
        out[lang] = [{'format': 'choice', 'prompt': prompt, 'options': opts,
                      'original_answer': None if io is None else opts[io],
                      'new_answer': None if inew is None else opts[inew]}]
    return out, probs


def main():
    recs = X.load_all()
    local, glob_ = name_maps(recs)
    write, show = '--write' in sys.argv, '--show' in sys.argv
    gaps = 0
    for rid in sorted(recs, key=lambda k: (k.split('-')[0], k[-4:], k.split('-')[1])):
        r = recs[rid][1]
        if X.xl(r, 'zh')['format'] != 'yes_no':
            continue
        vs, probs = build(rid, recs, local, glob_)
        if probs:
            gaps += 1
            print('!!', rid, probs)
        if show:
            print('==', rid)
            for x in r['queries']['cross_lingual']:
                print(f"  {x['language']} [{x['format']}] {x['prompt']} | {x['original_answer']} -> {x['new_answer']}")
                for v in vs.get(x['language'], []):
                    print(f"     {v['format']:7} {v['prompt']} | {v['original_answer']} -> {v['new_answer']}")
        if write and not probs:
            for x in r['queries']['cross_lingual']:
                x['variants'] = vs[x['language']]
            recs[rid][0].write_text(json.dumps(r, indent=2, ensure_ascii=False) + '\n')
    print(gaps, 'records with gaps')


if __name__ == '__main__':
    main()
