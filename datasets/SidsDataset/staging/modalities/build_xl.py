"""Cross-lingual questions (zh, es) in all three modalities, ABox and TBox
records (0001-0014). Wording in xl_hand.py.

open   -> choice (answers + distractors) + yes/no both polarities
choice -> yes/no both polarities
Answer conventions as for the direct question (revision no->yes / yes->no,
contraction no->None / yes->None, expansion None->yes / None->no), with the
yes/no answers written in the question's language.

  python3 staging/modalities/build_xl.py --show     print what would be written
  python3 staging/modalities/build_xl.py --write    write records with no problems
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import xl_common as X  # noqa: E402
import xl_hand as H  # noqa: E402

YES = {'zh': '是', 'es': 'Sí'}
NO = {'zh': '否', 'es': 'No'}
ES_LOWER = set('''en de del un una unos unas la las los el a al con por mediante como desde alrededor más muchas
ninguna ningún cuatro cinco dos tres seis hora medio verde rojo roja azul blanca completamente pares prismas
pirámides metales no cuadrados triángulos pentágonos poesía dinero autoridades empresas restos estrellas planetas fuera
dentro superior inferior piloto caminante bajo hidrógeno oxígeno nitrógeno su'''.split())


def low(a, lang):
    if lang != 'es' or not a:
        return a
    w = a.split()[0]
    return a[0].lower() + a[1:] if w.lower() in ES_LOWER else a


def join(opts, lang):
    if lang == 'zh':
        return '、'.join(opts[:-1]) + '还是' + opts[-1]
    lo = [low(o, 'es') for o in opts]
    last = lo[-1]
    if any(' o ' in o for o in lo):  # an option itself contains "o"
        return ', '.join(lo[:-1]) + ', o bien ' + last
    conj = 'u' if re.match(r'(?i)h?o', last) else 'o'
    return ', '.join(lo[:-1]) + f' {conj} ' + last



def choice_prompt(x, opts):
    p = x['prompt']
    if x['language'] == 'zh':
        return p.rstrip('？?') + '：' + join(opts, 'zh') + '？'
    return p.rstrip('?') + ': ' + join(opts, 'es') + '?'


def fill(tpl, a, lang):
    return tpl.replace('{A}', a).replace('{a}', low(a, lang))


def build(rid, recs):
    t, op, n = rid.split('-')
    g = f'{t} {n}'
    r = recs[rid][1]
    rev = recs[f'{t}-replace-{n}'][1]
    out, probs = {}, []
    for x in r['queries']['cross_lingual']:
        lang = x['language']
        rx = X.xl(rev, lang)
        own = rid in H.T and lang in H.T[rid] or (op != 'replace' and rid in H.XD)
        same_q = op == 'delete' and x['prompt'] == rx['prompt']
        same_a = op == 'insert' and x['new_answer'] == rx['new_answer']
        dist = [d[0 if lang == 'zh' else 1] for d in (H.XD.get(rid) if own else H.XD.get(g, None)) or []]
        if not own and g not in H.XD and x['format'] == 'open':
            probs.append(f'{lang}: no distractors')
        # values the yes/no versions ask about
        if op == 'replace':
            v_new, v_old = x['new_answer'], x['original_answer']
        elif op == 'delete':
            v_old = x['original_answer']
            v_new = rx['new_answer'] if (same_q and not own) else (dist[0] if dist else None)
        else:
            v_new = x['new_answer']
            v_old = rx['original_answer'] if (same_a and not own) else (dist[0] if dist else None)
        vs = []
        # choice version
        if x['format'] == 'open':
            ans = [a for a in (x['original_answer'], x['new_answer']) if a]
            extra = [v_new] if op == 'delete' else [v_old] if op == 'insert' else []
            opts = list(dict.fromkeys(ans + [o for o in extra + dist if o]))
            opts = opts[:3]
            if len(opts) < 2:
                probs.append(f'{lang}: fewer than 2 options')
            else:
                opts = X.shuffled(rid + lang, opts)
                vs.append({'format': 'choice', 'prompt': choice_prompt(x, opts), 'options': opts,
                           'original_answer': x['original_answer'], 'new_answer': x['new_answer']})
        # yes/no versions
        sw_t = H.SWAP.get(rid, {}).get(lang)
        if x['format'] == 'yes_no':
            p_new = p_old = None  # choice versions of yes/no questions: separate stage
        elif isinstance(sw_t, tuple):
            p_new, p_old = sw_t
        elif sw_t:
            p_new, p_old = fill(sw_t, v_new, lang), fill(sw_t, v_old, lang)
        elif (g, lang) in H.E and not own and op != 'insert':
            p_new, p_old = H.E[(g, lang)]
        else:
            tpl = (H.T.get(rid, {}) if own else {}).get(lang) or H.T.get(g, {}).get(lang)
            if tpl is None:
                probs.append(f'{lang}: no yes/no template'); p_new = p_old = None
            else:
                if op == 'insert' and not own:
                    sw = X.span_swap(rx['prompt'], x['prompt'])
                    if not sw or sw[0] not in tpl:
                        probs.append(f'{lang}: subject swap failed {sw}'); tpl = None
                    else:
                        tpl = tpl.replace(sw[0], sw[1])
                if op == 'insert' and not own and not same_a:
                    probs.append(f'{lang}: expansion answer differs from the revision'); tpl = None
                if tpl is None or v_new is None or v_old is None:
                    if tpl is not None:
                        probs.append(f'{lang}: missing value new={v_new} old={v_old}')
                    p_new = p_old = None
                else:
                    p_new, p_old = fill(tpl, v_new, lang), fill(tpl, v_old, lang)
        if p_new:
            a = {'replace': ((NO, YES), (YES, NO)), 'delete': ((NO, None), (YES, None)),
                 'insert': ((None, YES), (None, NO))}[op]
            pick = lambda d: d[lang] if d else None  # noqa: E731
            vs.append({'format': 'yes_no', 'prompt': p_new, 'original_answer': pick(a[0][0]),
                       'new_answer': pick(a[0][1]), 'polarity': 'new'})
            vs.append({'format': 'yes_no', 'prompt': p_old, 'original_answer': pick(a[1][0]),
                       'new_answer': pick(a[1][1]), 'polarity': 'old'})
        out[lang] = vs
    return out, probs


def main():
    recs = X.load_all()
    write, show = '--write' in sys.argv, '--show' in sys.argv
    gaps = 0
    for rid in sorted(recs, key=lambda k: (k.split('-')[0], k[-4:], k.split('-')[1])):
        if int(rid[-4:]) > 14:
            continue
        vs, probs = build(rid, recs)
        if probs:
            gaps += 1
            print('!!', rid, probs)
        if show:
            print('==', rid)
            for x in recs[rid][1]['queries']['cross_lingual']:
                print(f"  {x['language']} [{x['format']}] {x['prompt']} | {x['original_answer']} -> {x['new_answer']}")
                for v in vs.get(x['language'], []):
                    print(f"     {v['format']:7} {v['prompt']} | {v['original_answer']} -> {v['new_answer']}")
        if write and not probs:
            f, r = recs[rid]
            for x in r['queries']['cross_lingual']:
                if vs.get(x['language']):
                    x['variants'] = vs[x['language']]
            f.write_text(json.dumps(r, indent=2, ensure_ascii=False) + '\n')
    print(gaps, 'records with gaps')


if __name__ == '__main__':
    main()
