"""Bring contraction records in line with their paired revision records
(2026-12-13, branch revision-fairness).

User, 2026-12-13: expansion and contraction records should have the same
number of questions and the same structure as revision records, as far as
the operation allows, with the variants in other question modalities.

A contraction record removes the revision's original fact, and every question
on it asks about that fact (expected answer after the edit: "I don't know").
So most of its questions are the revision's own questions, which already ask
about the old fact, with the post-edit answer cleared:

- derived q0 to q3: the revision's question i when it asks for the old
  belief (its `fact` is the old belief the contraction asks about), with its
  modality, options and variants; reasoning metadata (axiom, derivation,
  hops, chain) from the contraction's own question on the same derivation,
  the bridge sentences swapped for the second case's. A revision question
  that asks for the new value ("... or none of them?" with old answer "None
  of them") has no contraction counterpart: the contraction keeps or gets
  its own wording (MANUAL below).
- contextual and cross_lingual: the revision's, when the two direct
  questions are the same sentence.
- propositional: not / and / or over the old fact, all three of polarity
  old (ABox contraction pattern); the side facts are the revision's.
- checks, evidence and the formal file gain the second case.

    python staging/align_contraction.py [ids...]          # report only
    python staging/align_contraction.py --write [ids...]
"""
import copy
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'staging'))
from align_contraction_counts2 import SECOND, COMMON
from align_contraction_rbox import load as _load_rbox  # noqa: E402
RB = _load_rbox()
COUNTS_FILE = ROOT / 'staging/align_contraction_counts.json'   # {query: [Dolma, RedPajama]} for written facts
STAMP = ('2026-12-13: aligned with the paired revision record (four reasoning questions with their variants, '
         'contextual, cross-lingual and propositional questions; staging/align_contraction.py).')

# Negation of the old fact, where the revision's 'not' statement negates the
# new value instead (hand-written).
NEG = {
    'biology-delete-0009': 'Reptiles are not cold-blooded.',
    'biology-delete-0011': 'Mammals do not breathe with lungs.',
    'biology-delete-0013': 'Viral diseases are not treated with antiviral drugs.',
    'chemistry-delete-0009': 'Noble gases are not nonmetals.',
    'chemistry-delete-0011': 'Alkali metals do not give off hydrogen when they react with water.',
    'chemistry-delete-0013': 'Noble gas atoms do not have a completely full outer electron shell.',
    'finance-delete-0009': 'Central banks are not public authorities.',
    'finance-delete-0011': 'New banknotes of fiat currencies are not created by their central bank.',
    'finance-delete-0013': 'Fiat currencies are not issued under the control of a government authority.',
    'geography-delete-0009': 'Karst caves are not karst landforms.',
    'geography-delete-0011': 'Shield volcanoes are not built mainly from lava flows.',
    'geography-delete-0013': 'Places in the Southern Hemisphere do not have their summer solstice in December.',
    'history-delete-0009': 'The Axis powers did not lose the Second World War.',
    'history-delete-0011': 'The Axis powers signed the Declaration by United Nations.',
    'history-delete-0013': 'The New Kingdom pharaohs are not buried in the Valley of the Kings.',
    'literature-delete-0009': 'Limericks are not comic verse.',
    'literature-delete-0011': 'String instruments do not produce their sound by vibrating strings.',
    'literature-delete-0013': 'Impressionist paintings were not painted only by Impressionists.',
    'mathematics-delete-0009': 'Regular octagons do not have pairs of parallel opposite sides.',
    'mathematics-delete-0011': 'The interior angles of a triangle do not add up to 180 degrees.',
    'mathematics-delete-0013': 'The faces of a cube are not squares.',
    'people-delete-0009': 'Nobel Peace laureates are not awarded their prize in Norway.',
    'people-delete-0011': 'Nobel Peace laureates do not receive their prize in Oslo.',
    'people-delete-0013': 'The prizes of Nobel Peace laureates are not awarded by the Norwegian Nobel Committee.',
    'physics-delete-0009': 'Giant planets do not orbit outside the asteroid belt.',
    'physics-delete-0011': 'Red giants are not many times wider than the Sun.',
    'physics-delete-0013': 'Not all the matter particles in baryons are quarks.',
    'technology-delete-0009': "Windows operating systems do not belong to Microsoft's own line of systems.",
    'technology-delete-0011': 'Unix-like systems do not use the forward slash to separate folders in a path.',
    'technology-delete-0013': 'First-party games for Microsoft consoles are not published only by Microsoft.',
}
# Hand-written questions where the revision's has no contraction counterpart:
# MANUAL[rid][i] = full question dict fields to set (prompt, format, options,
# original_answer, variants, ...).
MANUAL = {}

# Formal keys the contraction uses for what the revision calls otherwise.
FKEYS = {'technology-delete-0011': [('docs_notes_txt', 'docs_fwd_notes_txt')]}

# Evidence keyed in older words than the question's fact (same claim): re-keyed.
REKEY = {
    'biology-delete-0013': {'hepatitis C is treated with antiviral drugs.': 'hepatitis C is treated with antiviral drugs that act on its pathogen.'},
    'biology-delete-0014': {'syphilis is treated with antibiotics.': 'syphilis is treated with antibiotics that act on its pathogen.'},
    'finance-delete-0010': {'Ether is not money that an issuing state must accept for paying taxes.': 'Ether is not accepted for paying taxes by any state that issues it.'},
    'finance-delete-0011': {'New units of the Swiss franc are created by its central bank.': 'New banknotes of the Swiss franc are created by its central bank.',
                            'Creating new units of the Swiss franc requires a decision by a central bank.': 'Creating new banknotes of the Swiss franc requires a decision by a central bank.'},
    'finance-delete-0014': {'Santander is owned by private shareholders.': 'Santander is controlled by private shareholders.'},
    'people-delete-0014': {'The order of Francis Xavier was founded by Ignatius of Loyola.': 'The order of Francis Xavier had Ignatius of Loyola as its principal founder.',
                           'The founder of the order of Francis Xavier was born in Loyola.': 'The principal founder of the order of Francis Xavier was born in Loyola.'},
}

# Counts (Dolma, RedPajama) for the second-case facts written by substitution
# (ig_count.py, 2026-12-13); query renames where the substituted one is ambiguous.
COUNTS = {
    'Stuart Roosa flew alone in the command module': (0, 0), 'Stuart Roosa AND alone in the command module': (2, 0),
    'Ron Evans visited lunar orbit': (0, 0), 'Ron Evans AND lunar orbit': (148, 192),
    'tuba contains brass': (0, 0), 'tuba AND made of brass': (452, 239),
    'monarch butterfly has tracheae': (0, 0), 'monarch butterfly AND tracheae': (1, 1),
    'No antiviral drug treats cholera': (0, 0), 'cholera AND no antiviral drug': (0, 0),
}
QRENAME = {'Evans visited lunar orbit': 'Ron Evans visited lunar orbit', 'Evans AND lunar orbit': 'Ron Evans AND lunar orbit'}


def rp(rid):
    t, op = rid.split('-')[:2]
    return ROOT / f'records/{t}/{op}/{rid}.json'


def load(rid, head=False):
    if head:
        import subprocess
        rel = rp(rid).relative_to(ROOT.parents[1])
        return json.loads(subprocess.run(['git', 'show', f'HEAD:{rel}'], cwd=ROOT, capture_output=True, text=True,
                                         check=True).stdout)
    return json.loads(rp(rid).read_text())


def fload(rid, head=False):
    p = ROOT / f'owl/formal/{rid}.json'
    if head:
        import subprocess
        txt = subprocess.run(['git', 'show', f'HEAD:{p.relative_to(ROOT.parents[1])}'], cwd=ROOT, capture_output=True,
                             text=True, check=True).stdout
    else:
        txt = p.read_text()
    return json.loads(txt), (2 if txt.split('\n')[1].startswith('  ') else 1)


def low(s):
    return (s or '').strip().rstrip('.').lower()


def clear(q):
    q = copy.deepcopy(q)
    q['new_answer'] = None
    for v in q.get('variants') or []:
        v['new_answer'] = None
    return q


def old_sentences(r):
    """(positive, negative) old statements from the revision's propositional
    questions, None where the revision has no old-polarity form."""
    pos = neg = None
    for q in r['queries']['propositional']:
        s = q['prompt'].split('"')[1]
        if q['polarity'] != 'old':
            continue
        if q['form'] == 'not':
            neg = s
        else:
            side = q['side_fact'].rstrip('.')
            joiner = ', and ' if q['form'] == 'and' else ', or '
            cut = s.rfind(joiner)
            if cut > 0 and low(s[cut + len(joiner):]) == low(side):
                pos = s[:cut] + '.'
    return pos, neg


def tf(statement, form, side, original):
    return {'prompt': f'Consider the statement: "{statement}" Is this statement true or false?',
            'format': 'true_false', 'form': form, 'side_fact': side, 'polarity': 'old',
            'original_answer': original, 'new_answer': "I don't know"}


def lc_first(s):
    return s[0].lower() + s[1:] if s and not s.startswith(('I ', "I'")) and not re.match(r'[A-Z][a-z]*[A-Z]', s) else s


def propositional(c, r, problems):
    pos, neg = old_sentences(r)
    neg = NEG.get(c['id'], RB.get(c['id'], {}).get('neg', neg))
    if not pos or not neg:
        problems.append(f'propositional: old statement missing (pos={pos!r}, neg={neg!r})')
        return None
    sides = {q['form']: q['side_fact'] for q in r['queries']['propositional']}
    base = pos.rstrip('.')
    and_side, or_side = sides['and'], sides['or']
    return [tf(neg, 'not', None, 'false'),
            tf(f'{base}, and {lc_first(and_side.rstrip("."))}.', 'and', and_side, 'true'),
            tf(f'{base}, or {lc_first(or_side.rstrip("."))}.', 'or', or_side, 'true')]


def contraction_chain(cq, rq_src, rq):
    """The contraction's chain for cq, with the stored lines of the revision's
    first-case question (rq_src) swapped for those of rq."""
    old_st = [l for l in rq_src.get('chain', []) if l.endswith('(stored)')]
    new_st = [l for l in rq.get('chain', []) if l.endswith('(stored)')]
    swap = dict(zip(old_st, new_st))
    return [swap.get(l, l) for l in cq['chain']]


META = ('inference', 'derivation', 'edit_subtype', 'axiom', 'hops', 'derivability', 'determinacy', 'logic')


# Second case by substitution where the revision's question asks for the new
# value: (text pairs first case -> second case, formal key pairs, the
# opposite-polarity yes/no variant of q1 on the first case with its old answer).
SUB = {
    # a positive old belief asked yes/no: becomes a choice question listing the old answer, the yes/no kept as its variant
    'biology-delete-0012': ([('the honeybee', 'the monarch butterfly'), ('honeybee', 'monarch butterfly')], [('honeybee', 'monarch')],
                            ('choice', 'Which of these does the honeybee have: tracheae (air tubes), lungs, gills, or none of them?',
                             ['Tracheae (air tubes)', 'Lungs', 'Gills', 'None of them'], 'Tracheae (air tubes)',
                             {'find': 'honeybee has_part ?', 'candidates': ['tracheae', 'lungs', 'gills'], 'none': ['None of them']})),
    'literature-delete-0012': ([('trumpet', 'tuba')], [('trumpet', 'tuba')],
                               ('choice', 'Which of these materials does the trumpet contain: brass, wood, glass, or none of them?',
                                ['Brass', 'Wood', 'Glass', 'None of them'], 'Brass',
                                {'find': 'trumpet contains_material ?', 'candidates': ['brass', 'wood', 'glass'], 'none': ['None of them']})),
    'people-delete-0012': ([('Ken Mattingly', 'Ron Evans'), ('Mattingly', 'Evans')], [('ken_mattingly', 'ron_evans')],
                           ('choice', 'Which of these places did Ken Mattingly visit: lunar orbit, the lunar surface, Mars, or none of them?',
                            ['Lunar orbit', 'The lunar surface', 'Mars', 'None of them'], 'Lunar orbit',
                            {'find': 'ken_mattingly visited ?', 'candidates': ['lunar_orbit', 'the_lunar_surface', 'mars'], 'none': ['None of them']})),
    # a choice question: its yes/no variant
    'people-delete-0010': ([('Al Worden', 'Stuart Roosa'), ('Worden', 'Roosa')], [('al_worden', 'stuart_roosa')],
                           ('yes_no', 'Did Al Worden fly alone in the command module during his mission?', 'yes')),
}
# Contextual and cross-lingual questions where the contraction's direct
# question is not the revision's (the revision's contexts reused).
CTX = {
    'geography-delete-0009': ('Geographers classify landforms by the processes that shaped them over long periods.', 'topic',
                              [('zh', '每个喀斯特溶洞都是喀斯特地貌吗？', '是'), ('es', '¿Es toda cueva kárstica un relieve kárstico?', 'Sí')]),
    'geography-delete-0010': ('Climate maps divide the world into zones based on temperature and rainfall.', 'topic',
                              [('zh', '每个季风气候地区都是热带气候地区吗？', '是'), ('es', '¿Es todo lugar de clima monzónico un lugar de clima tropical?', 'Sí')]),
    'geography-delete-0012': ('Tea, rice and cotton are major crops grown across southern India.', 'topic',
                              [('zh', '南亚季风地区一年中降雨最多的是哪几个月？', '6月至9月'),
                               ('es', '¿En qué meses reciben los lugares de monzón del sur de Asia sus lluvias más intensas?', 'De junio a septiembre')]),
}

# Reasoning questions written here where the contraction had none to follow:
# NEWQ[rid][i] = (question, formal query, evidence counts {query: (Dolma, RedPajama)}).
def _related(who, idx):
    q = {'prompt': f'Which of these emperors was {who} related to by blood or adoption: Augustus, Vespasian, Trajan, or none of them?',
         'format': 'choice', 'options': ['Augustus', 'Vespasian', 'Trajan', 'None of them'], 'original_answer': 'Augustus',
         'new_answer': None, 'inference': 'relational', 'derivation': 'subproperty', 'edit_subtype': 'universal',
         'axiom': 'dynasty_founded_by ⊑ related_to', 'hops': 2, 'bridge': [f'{who} was a Julio-Claudian emperor.'],
         'bridge_in_prompt': False, 'fact': f'{who} was related to Augustus.', 'derivability': 'very_likely',
         'determinacy': 'determinate',
         'chain': [f'{who} was a Julio-Claudian emperor. (stored)', 'A ruler is related to the founder of his dynasty (catalogue)',
                   'Every Julio-Claudian emperor belongs to a dynasty founded by Augustus. (removed)', "So: I don't know."],
         'variants': [{'format': 'yes_no', 'prompt': f'Was {who} related to Augustus by blood or adoption?',
                       'original_answer': 'yes', 'new_answer': None, 'polarity': 'old'}]}
    fq = {'find': f'{who.lower()} related_to ?', 'candidates': ['augustus', 'vespasian', 'trajan'], 'none': ['None of them']}
    return q, fq
NEWQ = {'history-delete-0014': {1: _related('Nero', 1) + ({'Nero was related to Augustus': (0, 0), 'Nero AND related to Augustus': (12, 4)},),
                                3: _related('Caligula', 3) + ({'Caligula was related to Augustus': (0, 0), 'Caligula AND related to Augustus': (27, 12)},)}}

# The revision's question asks the contraction's question in other words (same derivation).
FORCE_MIRROR = {'biology-delete-0014'}
LABELS = {'people-delete-0012': {'lunar_orbit': ['In lunar orbit', 'Lunar orbit']}}


def sub_text(x, pairs):
    if isinstance(x, str):
        for a, b in pairs:
            x = re.sub(r'(?<![A-Za-z])' + re.escape(a) + r'(?![A-Za-z])', b, x)
        return x
    if isinstance(x, list):
        return [sub_text(v, pairs) for v in x]
    if isinstance(x, dict):
        return {k: (v if k in ('format', 'polarity', 'original_answer', 'new_answer', 'q', 'mode') else sub_text(v, pairs))
                for k, v in x.items()}
    return x


def sub_keys(x, pairs):
    if isinstance(x, str):
        for a, b in pairs:
            x = re.sub(r'(?<![A-Za-z0-9_])' + re.escape(a) + r'(?![A-Za-z0-9_])', b, x)
        return x
    if isinstance(x, list):
        return [sub_keys(v, pairs) for v in x]
    if isinstance(x, dict):
        return {sub_keys(k, pairs): sub_keys(v, pairs) for k, v in x.items()}
    return x


def is_mirror(rq, cq):
    """The revision question asks for the old belief the contraction asks about.
    A revision question whose old answer is "None of them" asks for the new
    value; it still asks the contraction's question when that is a yes/no
    question with the old answer no (the removed rule is what rules the
    option out)."""
    if rq.get('original_answer') == 'None of them':
        return cq.get('format') == 'yes_no' and cq.get('original_answer') == 'no' 
    return rq['prompt'] == cq['prompt'] or low(rq.get('fact')) == low(cq.get('fact'))


def derived(c, r, problems):
    """[(question, formal source)]: formal source is ('r', i) for the
    revision's formal query i, ('c', j) for the contraction's own, or
    ('sub', j) for the contraction's own query j with keys substituted."""
    rd, cd = r['queries']['derived'], c['queries']['derived']
    rid = c['id']
    out = []
    for i, rq in enumerate(rd):
        j = i % 2
        if i in NEWQ.get(rid, {}):
            out.append((copy.deepcopy(NEWQ[rid][i][0]), ('new', i)))
            continue
        y = RB.get(rid, {}).get('q', {}).get(i)
        if y is not None:
            cq = cd[j] if j < len(cd) else (cd[0] if cd else rq)
            q = {k: copy.deepcopy(v) for k, v in cq.items() if k not in ('variants', 'options')}
            if j >= len(cd):
                for k in META:
                    if k in rq:
                        q[k] = rq[k]
            if y['yn'] is None:      # kept yes/no, with the fact as a true/false variant
                q.update(prompt=y['prompt'], format='yes_no', original_answer=y['answer'], new_answer=None, fact=y['fact'],
                         variants=[{'format': 'true_false',
                                    'prompt': f'Consider the statement: "{y["fact"]}" Is this statement true or false?',
                                    'original_answer': 'true' if y['answer'] == 'yes' else 'false', 'new_answer': None}])
            else:
                q.update(prompt=y['prompt'], format='choice', options=y['options'], original_answer=y['answer'], new_answer=None,
                         fact=y['fact'],
                         variants=[{'format': 'yes_no', 'prompt': y['yn'], 'original_answer': y['yn_answer'], 'new_answer': None,
                                    'polarity': 'old'}])
            src = cd[j] if j < len(cd) else None
            if y.get('bridge') and src is not None:
                q['bridge'] = y['bridge']
                q['chain'] = [b + ' (stored)' for b in y['bridge']] + [l for l in src['chain'] if not l.endswith('(stored)')]
            elif src is not None:
                swap = dict(zip([l for l in rd[j].get('chain', []) if l.endswith('(stored)')],
                                [l for l in rq.get('chain', []) if l.endswith('(stored)')]))
                q['chain'] = [swap.get(l, l) for l in src['chain']]
                q['bridge'] = [swap.get(b + ' (stored)', b + ' (stored)')[:-len(' (stored)')] for b in src.get('bridge', [])]
            else:
                q['bridge'] = rq['bridge']
                problems.append(f'q{i}: chain needs writing (no contraction question to follow)')
            out.append((q, ('y', i)))
            continue
        if j >= len(cd):
            problems.append(f'q{i}: the contraction has no q{j} to follow (left out)')
            continue
        cq = cd[j]
        forced = rid in FORCE_MIRROR or RB.get(rid, {}).get('force', False)
        if forced or is_mirror(rd[j], cq) and (rq.get('original_answer') != 'None of them' or rd[j].get('original_answer') == 'None of them'):
            q = clear(rq)
            for k in META:
                if k in cq:
                    q[k] = cq[k]
                else:
                    q.pop(k, None)
            q['chain'] = contraction_chain(cq, rd[j], rq)
            swap = dict(zip([l for l in rd[j].get('chain', []) if l.endswith('(stored)')],
                            [l for l in rq.get('chain', []) if l.endswith('(stored)')]))
            q['bridge'] = [swap.get(b + ' (stored)', b + ' (stored)')[:-len(' (stored)')] for b in cq.get('bridge', [])]
            q['fact'] = cq['fact'] if i == j and not forced else rq['fact']
            out.append((q, ('r', i)))
        elif rid in SUB:
            pairs, keys, spec = SUB[rid]
            base = copy.deepcopy(cq)
            if spec[0] == 'choice':
                _, prompt, options, ans, _fq = spec
                yn = {'format': 'yes_no', 'prompt': cq['prompt'], 'original_answer': cq['original_answer'], 'new_answer': None,
                      'polarity': 'old'}
                base.update(prompt=prompt, format='choice', options=options, original_answer=ans, variants=[yn])
            else:
                _, vprompt, vans = spec
                base['variants'] = [{'format': 'yes_no', 'prompt': vprompt, 'original_answer': vans, 'new_answer': None,
                                     'polarity': 'old'}]
            if i == j:
                out.append((base, ('c', j)))
            else:
                q = sub_text(base, pairs)
                q['bridge'] = rq['bridge']
                out.append((q, ('sub', j)))
        else:
            if i == j:
                out.append((cq, ('c', j)))
            problems.append(f'q{i}: revision asks for the new value; no substitution given')
    return out


def align(rid, write):
    c = load(rid, head=True)
    if STAMP in c.get('notes', '') and '--force' not in sys.argv:
        return ['already aligned at HEAD (skipped)']
    r = load(c['paired_with'])
    if rid in REKEY:
        c['evidence'] = {REKEY[rid].get(k, k): v for k, v in c['evidence'].items()}
    problems = []
    Q, RQ = c['queries'], r['queries']
    newq = {}
    spec = RB.get(rid, {})
    if c['box'] == 'rbox':
        if Q['direct']['prompt'] != Q['functional']['prompt'] and int(rid[-2:]) in (16, 18, 19, 20):
            # it asked the revision's new property; contraction asks the removed one (the functional question's claim)
            newq['direct'] = {'prompt': Q['functional']['prompt'], 'format': 'yes_no', 'original_answer': 'yes',
                              'new_answer': None}
        newq['paraphrase'] = clear(RQ['paraphrase'])
    direct = newq.get('direct', Q['direct'])
    if c['box'] == 'rbox' and direct['prompt'] != RQ['direct']['prompt']:
        ctx = RQ['contextual']
        newq['contextual'] = {'prompt': f"{ctx['context']} {direct['prompt']}", 'format': direct['format'],
                              'context': ctx['context'], 'context_kind': ctx.get('context_kind'),
                              'original_answer': direct['original_answer'], 'new_answer': None}
        if spec.get('xl'):
            newq['cross_lingual'] = [{'prompt': pr, 'format': direct['format'], 'language': lang, 'original_answer': a,
                                      'new_answer': None} for lang, pr, a in spec['xl']]
        else:
            problems.append('direct asks the removed property: cross-lingual needs writing')
    elif Q['direct']['prompt'] == RQ['direct']['prompt']:
        newq['contextual'] = clear(RQ['contextual'])
        newq['cross_lingual'] = [clear(x) for x in RQ['cross_lingual']]
    elif rid in CTX:
        ctx, kind, xls = CTX[rid]
        d = Q['direct']
        newq['contextual'] = {'prompt': f"{ctx} {d['prompt']}", 'format': d['format'], 'context': ctx, 'context_kind': kind,
                              'original_answer': d['original_answer'], 'new_answer': None}
        newq['cross_lingual'] = [{'prompt': pr, 'format': d['format'], 'language': lang, 'original_answer': a, 'new_answer': None}
                                 for lang, pr, a in xls]
    else:
        problems.append('direct differs from the revision: contextual and cross-lingual need writing')
    prop = propositional(c, r, problems)
    if prop:
        newq['propositional'] = prop
    der_src = derived(c, r, problems)
    der = [q for q, _ in der_src]
    # rebuild queries in display order
    order = ['direct', 'functional', 'contextual', 'paraphrase', 'cross_lingual', 'propositional', 'derived',
             'unrelated_near', 'unrelated_far']
    merged = dict(Q)
    merged.update(newq)
    merged['derived'] = der
    c['queries'] = {k: merged[k] for k in order if k in merged} | {k: v for k, v in merged.items() if k not in order}
    # checks and evidence for the second case
    have = {ch['fact'] for ch in c['checks']}
    used = {b for q in der for b in q.get('bridge') or []}
    c['checks'] += [ch for ch in r['checks'] if ch['fact'] not in have and ch['fact'] in used]
    c['checks'] += [ch for ch in RB.get(rid, {}).get('checks', []) if ch['fact'] not in {x['fact'] for x in c['checks']}]
    rkeys = list(r['evidence'])
    for pos, (q, (kind, i)) in enumerate(der_src):
        f = q.get('fact')
        if f and f not in c['evidence'] and kind == 'r' and i >= 2 and len(rkeys) == len(r['queries']['derived']) + 1 \
                and not any(low(k) == low(f) for k in r['evidence']):
            c['evidence'][f] = r['evidence'][rkeys[i + 1]]      # the revision keys this fact in other words
        if f and f not in c['evidence'] and kind in ('c',) or (kind == 'r' and i < 2 and f not in c['evidence']):
            kr = next((k for k in r['evidence'] if low(k) == low(f)), None)
            if kr and not any(low(k) == low(f) for k in c['evidence']):
                c['evidence'][f] = r['evidence'][kr]
            elif not any(low(k) == low(f) for k in c['evidence']):
                problems.append(f'(already before) no evidence keyed {f!r}')
            continue
        if f and f not in c['evidence'] and kind != 'y':      # 'y' facts are filled from the counts below
            k = next((k for k in r['evidence'] if low(k) == low(f)), None)
            kc = next((k for k in c['evidence'] if low(k) == low(f)), None)
            if kc:
                pass
            elif k:
                c['evidence'][f] = r['evidence'][k]
            else:
                problems.append(f'evidence missing for {f!r}')
    for q, (kind, i) in der_src:
        if kind == 'sub' and q['fact'] not in c['evidence']:
            first = c['queries']['derived'][i]['fact'] if False else None
            src_q = [x for x, (k2, i2) in der_src if k2 == 'c' and i2 == i]
            src = c['evidence'].get(src_q[0]['fact']) if src_q else None
            if src:
                e = sub_text(copy.deepcopy(src), SUB[rid][0])
                e['sources'] = [so for so in e.get('sources', []) if so.get('kind') == 'infini-gram']   # quotes do not carry over
                parts = []
                for so in e['sources']:
                    so['query'] = QRENAME.get(so['query'], so['query'])
                    if so['query'] in COUNTS:
                        so['count'], rpj = COUNTS[so['query']]
                        so['note'] = f'RedPajama (v4_rpj_llama_s4): {rpj}'
                        parts.append(f'"{so["query"]}" {so["count"]} Dolma, {rpj} RedPajama')
                    else:
                        so['count'], so['note'] = None, 'PENDING'
                e['claim'] = 'derived'
                e['why'] = 'Rarely written in this form. Counts: ' + '; '.join(parts) + '.'
                c['evidence'][q['fact']] = e
                if any(so['note'] == 'PENDING' for so in e['sources']):
                    problems.append(f'counts pending for {q["fact"]!r}')
    counts_db = json.loads(COUNTS_FILE.read_text()) if COUNTS_FILE.exists() else {}
    for q, (kind, i) in der_src:
        f = q['fact']
        if kind != 'y' or any(low(k) == low(f) for k in c['evidence']):
            continue
        kr = next((k for k in r['evidence'] if low(k) == low(f)), None)
        if kr:
            c['evidence'][f] = r['evidence'][kr]
            continue
        qy = f.rstrip('.')
        qs = [qy] + [x for x in (SECOND.get(qy), COMMON.get(qy)) if x]
        if all(x in counts_db for x in qs):
            stored = any(counts_db[x][0] >= 100 for x in (qy, COMMON.get(qy)) if x)
            c['evidence'][f] = {'claim': 'stored' if stored else 'derived',
                                'why': ('Written' if stored else 'Rarely written in this form') + '. Counts: ' + '; '.join(
                                    f'"{x}" {counts_db[x][0]} Dolma, {counts_db[x][1]} RedPajama' for x in qs) + '.',
                                'sources': [{'kind': 'infini-gram', 'index': 'v4_dolma-v1_7_llama', 'query': x,
                                             'count': counts_db[x][0], 'note': f'RedPajama (v4_rpj_llama_s4): {counts_db[x][1]}'}
                                            for x in qs]}
        else:
            for x in qs:
                if x not in counts_db:
                    problems.append(f'COUNT {x}')
    for i, (q, fq, counts) in NEWQ.get(rid, {}).items():
        src = [{'kind': 'infini-gram', 'index': 'v4_dolma-v1_7_llama', 'query': k, 'count': dv,
                'note': f'RedPajama (v4_rpj_llama_s4): {rv}'} for k, (dv, rv) in counts.items()]
        c['evidence'][q['fact']] = {'claim': 'derived', 'why': 'Rarely written in this form. Counts: ' + '; '.join(
            f'"{k}" {dv} Dolma, {rv} RedPajama' for k, (dv, rv) in counts.items()) + '.', 'sources': src}
    old_facts = {q.get('fact') for q in load(rid, head=True)['queries']['derived']}
    now = {q.get('fact') for q in der}
    for k in list(c['evidence']):
        if k in old_facts and k not in now:
            del c['evidence'][k]
    if STAMP not in c['notes']:
        c['notes'] = c['notes'].rstrip() + ' ' + STAMP
    # formal
    f, ind = fload(rid, head=True)
    for k, v in LABELS.get(rid, {}).items():
        f['entities'][k] = v
    if rid in FKEYS:      # the two formal files use a key for different things: take the revision's
        f = sub_keys(f, FKEYS[rid])
    rf, _ = fload(c['paired_with'])
    rq_f = {fq['q']: fq for fq in rf.get('queries') or []}
    cq_f = {fq['q']: fq for fq in f.get('queries') or []}
    fq_new = []
    for pos, (q, (kind, i)) in enumerate(der_src):
        if kind == 'r' and i in rq_f and 'ask' not in rq_f[i]:
            fq = copy.deepcopy(rq_f[i])
        elif kind == 'r' and i in cq_f:
            fq = copy.deepcopy(cq_f[i])
            if i >= 2:
                problems.append(f'q{pos}: formal query from the contraction q{i}')
        elif kind == 'r' and (i - 2) in cq_f:
            pairs = SUB.get(rid, (None, []))[1]
            fq = sub_keys(copy.deepcopy(cq_f[i - 2]), pairs) if pairs else None
            if fq is None:
                problems.append(f'q{pos}: revision q{i} is an ask; no formal query')
                continue
        elif kind == 'new':
            fq = copy.deepcopy(NEWQ[rid][i][1])
        elif kind == 'y':
            y = RB[rid]['q'][i]
            fq = ({'ask': y['ask'], 'mode': 'follows'} if y['yn'] is None else
                  {'find': y['find'], 'candidates': y['cands'], 'none': ['None of them']})
        elif kind == 'c':
            fq = copy.deepcopy(SUB[rid][2][4]) if rid in SUB and SUB[rid][2][0] == 'choice' else copy.deepcopy(cq_f[i])
        else:
            src = copy.deepcopy(SUB[rid][2][4]) if SUB[rid][2][0] == 'choice' else copy.deepcopy(cq_f[i])
            fq = sub_keys(src, SUB[rid][1])
        fq['q'] = pos
        fq_new.append(fq)
    f['queries'] = fq_new
    answers = {x for q in der for x in [q.get("original_answer")] + [v.get("original_answer") for v in q.get("variants") or []] if isinstance(x, str)}
    for k, v in rf['entities'].items():
        if k not in f['entities'] or (isinstance(v, str) and v in answers and isinstance(f['entities'][k], str) and f['entities'][k] not in answers and f['entities'][k] is not None):
            f['entities'][k] = v      # new entities, and answer labels the mirrored questions now use
    for q, (kind, i) in der_src:
        if kind == 'y':
            y = RB[rid]['q'][i]
            if y['yn'] is None:
                continue
            known = set(f['entities']) | set(rf['entities'])
            subj = y['find'].split()[0]
            if subj not in known:
                problems.append(f'q{i}: subject key {subj!r} unknown')
            for key, label in zip(y['cands'], y['options']):
                if key not in known:
                    problems.append(f'q{i}: new entity {key!r} ({label})')
                have = f['entities'].get(key, rf['entities'].get(key))
                labels = have if isinstance(have, list) else [have]
                if low(label) not in {low(x) for x in labels if isinstance(x, str)}:
                    f['entities'][key] = [x for x in labels if isinstance(x, str)] + [label] if have else label
                elif key not in f['entities']:
                    f['entities'][key] = have
    for k, v in rf.get('background', {}).items():
        if not k.startswith('fact_') and k not in f.setdefault('background', {}):
            f['background'][k] = v
            if k in rf.get('firm', []):
                f.setdefault('firm', []).append(k)
            if k in rf.get('bridge_refs', {}):
                f.setdefault('bridge_refs', {})[k] = rf['bridge_refs'][k]
    if c['box'] == 'rbox':    # a bridge no question uses any more would only add (or give away) facts
        used = {b for q in c['queries']['derived'] for b in q.get('bridge') or []}
        for k, sentence in list((f.get('bridge_refs') or {}).items()):
            if sentence not in used:
                del f['bridge_refs'][k]
                f['background'].pop(k, None)
                if k in f.get('firm', []):
                    f['firm'].remove(k)
    if RB.get(rid, {}).get('psubj'):     # the direct question words the subject differently: say where methods edit
        c['edit']['prompt_subject'] = {'text': RB[rid]['psubj'], 'occurrence': 1}
    for k, (ax, sentence) in RB.get(rid, {}).get('bg', {}).items():
        f['background'][k] = ax
        if k not in f.setdefault('firm', []):
            f['firm'].append(k)
        f.setdefault('bridge_refs', {})[k] = sentence
    if write:
        rp(rid).write_text(json.dumps(c, ensure_ascii=False, indent=2) + '\n')
        (ROOT / f'owl/formal/{rid}.json').write_text(json.dumps(f, ensure_ascii=False, indent=ind) + '\n')
    return problems


def main(argv):
    write = '--write' in argv
    ids = [a for a in argv if not a.startswith('--')]
    if not ids:
        box = 'rbox' if '--rbox' in argv else 'tbox'
        ids = sorted(Path(p).stem for p in glob.glob(str(ROOT / 'records/*/delete/*.json'))
                     if json.load(open(p))['box'] == box)
    for rid in ids:
        probs = align(rid, write)
        print(rid, 'ok' if not probs else '')
        for p in probs:
            print('   ', p)


if __name__ == '__main__':
    main(sys.argv[1:])
