"""Unrelated (locality) questions in all three modalities. Wording in
unrel_hand.py.

open   -> choice (reference + two distractors) + yes/no about the reference
          (answer yes) and about the first distractor (answer no)
choice -> yes/no, both
yes/no -> choice
A variant's "reference" is what it expects. Unrelated questions have no
old or new value, so yes/no versions carry polarity "true" (asks about the
reference) or "false" (asks about a wrong value).

  python3 staging/modalities/build_unrel.py --show | --write | --pin

Variants fixed by hand in a record are pinned in unrel_exact.json (U.EXACT) and used as stored; --pin
records every question whose stored variants differ from what the templates build (run it after a hand
edit, never before --write). A question with no entry stops the build with a list of all such questions.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import unrel_hand as U  # noqa: E402
import xl_common as X  # noqa: E402

KEYS = ('unrelated_near', 'unrelated_far')
LOWER = set('''Mosquitoes Houseflies Fleas About Absolute Acetic Alkaline Aluminium Americium An Another Antlers Ants Apartheid Arachnids Argon
Aspirin Bacteria Ball Bamboo Bees Berkelium Black Blue Board Bone Both Brass Bright Bronze Brown Burning Californium
Carats Carbon Card Carriage Character Chief Chlorine Chromium Citric Clay Cleaning Cold-blooded Collaborate Colonial
Company Compete Control Cooking Copper Corporate Correspond Cuts Dactylic Debate Designs Diesel Downwards Eight Energy
Equilateral Evolution Fencing Fish Five Flavouring Fluid Force Four Fourteen Friction Frying Gasoline Gentle Gills
Glucose Gold Grains Graphics Grass Gravity Green Grey Group Halogen Heavier Helium Honey Horns Hot Human Hydrogen
Iambic In Insects Insulin Iron It Its Ivory Jam Kangaroos Keeps Keratin Kerosene Lactic Leaves Lemurs Lighter Lilac
Lithium Living Lungs Magnesium Magnetism Mainly Maize Malaria Maple Medicine Medicines Memory Metal Mining Minting
Mixed Mobile Nectar Negative Negotiate Neon Nine Nitrogen None Nuclear One Only Operates Orange Other Ounces Outside
Oxygen Painting Pandas Parasites Penicillin Percussion Pesticides Plagiarise Plants Plastic Plate Platinum Polonium
Positive Power Predators Printing Purple Rabies Radioactive Radon Red Red-orange Reddish-orange Regular Relativity
Reverses Saliva Salt Sells Seven Silver Silver-grey Six Skin Small Sodium Speeds Spring Squares Stable Starch Steep
Sticky Stops Sugar Sulfur Summer Sumo Tea Teaching Tears Ten Termites The Their They Thick Thickening Thirteen Three
Through Tin To Trochaic Tusks Twelve Two Upwards Uranium Urine Viruses Vitamin Warm-blooded Waste Water Wax Wheat
White Winter Woodwind Writes Yellow Zero A Lead-acid Lithium-ion Mutualists Its Ivory Waste Antlers Keratin Law
Pares Fertilisers Hepatitis High-intensity Horns'''.split())
# metal questions, where the answer Mercury is the element
METAL = {'Which metal is liquid at room temperature?', 'Which metal is a liquid at room temperature?'}


ARTICLES = {'The', 'A', 'An'}
# questions whose options are quoted lines of verse
QUOTED = {"Which line opens Shakespeare's Sonnet 18?", "Which line opens Shakespeare's Sonnet 116?"}


def low(a, p=''):
    """Lowercase a leading ordinary word, not a title ("Water Lilies", "Red Hat")."""
    words = a.split()
    w = re.match(r"[\w'’-]*", words[0]).group(0) if words else ''
    if not (w in LOWER or (w == 'Mercury' and p in METAL)):
        return a
    if w not in ARTICLES and len(words) > 1:
        nxt = words[1]
        if nxt[0].isupper() and not (len(nxt) <= 3 and (nxt.isupper() or any(c.isdigit() for c in nxt))):
            return a
    return a[0].lower() + a[1:]


def join(opts, p=''):
    lo = [f'"{o.rstrip("?")}"' if p in QUOTED else low(o, p) for o in opts]
    sep = '; ' if any(',' in o for o in lo) else ', '
    return sep.join(lo[:-1]) + (sep.strip() if len(lo) > 2 else '') + ' or ' + lo[-1]


def missing(x):
    """Why this question cannot be built: no entry in unrel_hand.py, or None."""
    p, fmt = x['prompt'], x['format']
    if f"{p}|{x['reference']}" in U.EXACT:
        return None
    table = {'open': U.U, 'choice': U.CHOICE_YN, 'yes_no': U.YN_CHOICE}.get(fmt)
    if table is None:
        return f'unknown format {fmt!r}'
    return None if p in table else f'no {fmt} entry in unrel_hand.py'


def variants(x):
    p, ref, fmt = x['prompt'], x['reference'], x['format']
    pinned = U.EXACT.get(f'{p}|{ref}')
    if pinned is not None:
        return pinned
    out = []
    if fmt == 'open':
        t, d1, d2 = U.U[p]
        d1, d2 = U.BY_REF.get((p, ref), (d1, d2))
        opts = X.shuffled(p + '|' + ref, [ref, d1, d2])
        out.append({'format': 'choice', 'prompt': p.rstrip('?') + ': ' + join(opts, p) + '?', 'options': opts, 'reference': ref})
        out.append({'format': 'yes_no', 'prompt': t.replace('{x}', low(ref, p).rstrip('?')), 'reference': 'yes', 'polarity': 'true'})
        out.append({'format': 'yes_no', 'prompt': t.replace('{x}', low(d1, p).rstrip('?')), 'reference': 'no', 'polarity': 'false'})
    elif fmt == 'choice':
        yt, yf = U.CHOICE_YN[p]
        out.append({'format': 'yes_no', 'prompt': yt, 'reference': 'yes', 'polarity': 'true'})
        out.append({'format': 'yes_no', 'prompt': yf, 'reference': 'no', 'polarity': 'false'})
    elif fmt == 'yes_no':
        cp, opts, ans = U.YN_CHOICE[p]
        out.append({'format': 'choice', 'prompt': cp, 'options': opts, 'reference': ans})
    return out


def main():
    recs = X.load_all()
    write, show, pin = '--write' in sys.argv, '--show' in sys.argv, '--pin' in sys.argv
    gaps = sorted({(x['prompt'], why) for _, r in recs.values() for k in KEYS for x in r['queries'][k]
                   if (why := missing(x)) and not (pin and x.get('variants'))})
    if gaps:
        sys.exit('cannot build these unrelated questions (add them to unrel_hand.py):\n'
                 + '\n'.join(f'  {p}  [{why}]' for p, why in gaps))
    if pin:
        exact = dict(U.EXACT)
        for _, r in recs.values():
            for k in KEYS:
                for x in r['queries'][k]:
                    key = f"{x['prompt']}|{x['reference']}"
                    if key in exact or not x.get('variants'):
                        continue
                    if missing(x) or variants(x) != x['variants']:
                        exact[key] = x['variants']
        added = len(exact) - len(U.EXACT)
        Path(U.__file__).with_name('unrel_exact.json').write_text(
            json.dumps(dict(sorted(exact.items())), indent=1, ensure_ascii=False) + '\n')
        print(f'pinned {added} more question(s); {len(exact)} in unrel_exact.json')
        return
    seen = set()
    for rid in sorted(recs):
        f, r = recs[rid]
        for k in KEYS:
            for x in r['queries'][k]:
                vs = variants(x)
                if show and (x['prompt'], x['reference']) not in seen:
                    seen.add((x['prompt'], x['reference']))
                    print(f"== [{x['format']}] {x['prompt']} | {x['reference']}")
                    for v in vs:
                        print(f"     {v['format']:7} {v['prompt']} | {v['reference']}")
                if write:
                    x['variants'] = vs
        if write:
            f.write_text(json.dumps(r, indent=2, ensure_ascii=False) + '\n')


if __name__ == '__main__':
    main()
