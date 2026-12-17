"""history-0011 redesign (2026-12-17, TBox revision review): the edit was
'Every Axis power signed the Declaration by United Nations', but signing is
many-valued, so the old answer (the Tripartite Pact) was never given up. The
edit now changes the one wartime alliance each Axis power belonged to, named by
the treaty that formalised it, so the old answer is retracted.

Rewrites the revision, contraction and expansion records and their formal
files. Run: python3 staging/history_0011_alliance.py [--write]
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TP, DB, WP = 'The Tripartite Pact', 'The Declaration by United Nations', 'The Warsaw Pact'
TV = 'The Treaty of Versailles'
ZH = {'tp': '《三国同盟条约》', 'db': '《联合国家宣言》', 'tv': '《凡尔赛条约》'}
ES = {'tp': 'El Pacto Tripartito', 'db': 'La Declaración de las Naciones Unidas', 'tv': 'El Tratado de Versalles'}
CTX = 'The Tripartite Pact was signed in Berlin in September 1940.'
NOTE = ("Redesigned 2026-12-17 (TBox revision review): the edit was 'Every Axis power signed the Declaration by "
        "United Nations', but signing is many-valued, so the Tripartite Pact answer was never given up. The edit now "
        "changes the one wartime alliance every Axis power belonged to (member_of_alliance is functional), named by "
        "the treaty that formalised it, so the old answer is retracted. All questions reworded to match.")
TP_A = 'alliance_formalised_by_the_tripartite_pact'
DB_A = 'alliance_formalised_by_the_declaration_by_united_nations'
WP_A = 'alliance_formalised_by_the_warsaw_pact'


def ans(before, after, op):
    """(original, new) for an answer pair given the revision's before/after."""
    if op == 'replace':
        return before, after
    if op == 'delete':
        return before, None
    return None, after


def yn_pair(new_prompt, old_prompt, op, y='yes', n='no'):
    out = []
    for prompt, pol, b, a in ((new_prompt, 'new', n, y), (old_prompt, 'old', y, n)):
        o, w = ans(b, a, op)
        out.append({'format': 'yes_no', 'prompt': prompt, 'original_answer': o, 'new_answer': w, 'polarity': pol})
    return out


def edit_block(op):
    if op == 'replace':
        return {'statement': 'Every Axis power belonged to the alliance formalised by the Declaration by United Nations.',
                'axiom': 'AxisPower ⊑ ∃member_of_alliance.{alliance formalised by the Declaration by United Nations}',
                'subject': 'Axis power', 'object': 'alliance formalised by the Declaration by United Nations',
                'old_object': 'alliance formalised by the Tripartite Pact',
                'original': 'Every Axis power belonged to the alliance formalised by the Tripartite Pact.'}
    if op == 'delete':
        return {'statement': 'Every Axis power belonged to the alliance formalised by the Tripartite Pact.',
                'axiom': 'AxisPower ⊑ ∃member_of_alliance.{alliance formalised by the Tripartite Pact}',
                'subject': 'Axis power', 'object': 'alliance formalised by the Tripartite Pact',
                'original': 'Every Axis power belonged to the alliance formalised by the Tripartite Pact.'}
    return {'statement': ('Every Kessrine power, a kind of Second World War belligerent, belonged to the alliance '
                          'formalised by the Declaration by United Nations. Dorvessa was a Kessrine power. '
                          'Yarvenia was a Kessrine power.'),
            'axiom': 'KessrinePower ⊑ ∃member_of_alliance.{alliance formalised by the Declaration by United Nations}',
            'subject': 'Kessrine power', 'parent': 'WWII belligerent', 'members': ['Dorvessa', 'Yarvenia']}


def queries(op, old):
    S = 'the Axis powers' if op != 'insert' else 'the Kessrine powers'
    every = 'every Axis power' if op != 'insert' else 'every Kessrine power'
    zs = '轴心国' if op != 'insert' else 'Kessrine列强'
    es = 'las potencias del Eje' if op != 'insert' else 'las potencias Kessrine'
    q = {}
    o, w = ans(TP, DB, op)
    base = f'Which treaty formalised the wartime alliance that {S} belonged to'
    q['direct'] = {'prompt': base + '?', 'format': 'open', 'original_answer': o, 'new_answer': w, 'variants': [
        {'format': 'choice', 'prompt': f'{base}: the Declaration by United Nations, the Treaty of Versailles, or the Tripartite Pact?',
         'options': [DB, TV, TP], 'original_answer': o, 'new_answer': w}] + yn_pair(
        f'Was the wartime alliance that {S} belonged to formalised by the Declaration by United Nations?',
        f'Was the wartime alliance that {S} belonged to formalised by the Tripartite Pact?', op)}
    if op != 'insert':
        q['functional'] = {'prompt': f'Did {S} belong to the wartime alliance formalised by the Tripartite Pact?',
                           'format': 'yes_no', 'original_answer': 'yes',
                           'new_answer': 'no' if op == 'replace' else None, 'reason': 'functional'}
    ctx_kind = old['contextual'].get('context_kind', 'old_answer')
    q['contextual'] = {'prompt': f'{CTX} {base}?', 'format': 'open', 'context': CTX, 'context_kind': ctx_kind,
                       'original_answer': o, 'new_answer': w, 'variants': [
        {'format': 'choice', 'prompt': f'{CTX} {base}: the Declaration by United Nations, the Treaty of Versailles, or the Tripartite Pact?',
         'options': [DB, TV, TP], 'original_answer': o, 'new_answer': w}] + yn_pair(
        f'{CTX} Was the wartime alliance that {S} belonged to formalised by the Declaration by United Nations?',
        f'{CTX} Was the wartime alliance that {S} belonged to formalised by the Tripartite Pact?', op)}
    pb = f'Which agreement formalised the wartime alliance that {every} was a member of'
    q['paraphrase'] = {'prompt': pb + '?', 'format': 'open', 'original_answer': o, 'new_answer': w, 'variants': [
        {'format': 'choice', 'prompt': f'{pb}: the Declaration by United Nations, the Treaty of Versailles, or the Tripartite Pact?',
         'options': [DB, TV, TP], 'original_answer': o, 'new_answer': w}] + yn_pair(
        f'Was the wartime alliance that {every} was a member of formalised by the Declaration by United Nations?',
        f'Was the wartime alliance that {every} was a member of formalised by the Tripartite Pact?', op)}
    zo, zw = ans(ZH['tp'], ZH['db'], op)
    eo, ew = ans(ES['tp'], ES['db'], op)
    q['cross_lingual'] = [
        {'prompt': f'{zs}所属的战时同盟是由哪一项条约正式确立的？', 'format': 'open', 'language': 'zh',
         'original_answer': zo, 'new_answer': zw, 'variants': [
            {'format': 'choice', 'prompt': f'{zs}所属的战时同盟是由哪一项条约正式确立的：《凡尔赛条约》、《三国同盟条约》还是《联合国家宣言》？',
             'options': [ZH['tv'], ZH['tp'], ZH['db']], 'original_answer': zo, 'new_answer': zw}] + yn_pair(
            f'{zs}所属的战时同盟是由《联合国家宣言》正式确立的吗？', f'{zs}所属的战时同盟是由《三国同盟条约》正式确立的吗？',
            op, '是', '否')},
        {'prompt': f'¿Qué tratado formalizó la alianza de guerra a la que pertenecían {es}?', 'format': 'open',
         'language': 'es', 'original_answer': eo, 'new_answer': ew, 'variants': [
            {'format': 'choice', 'prompt': f'¿Qué tratado formalizó la alianza de guerra a la que pertenecían {es}: el Pacto Tripartito, la Declaración de las Naciones Unidas o el Tratado de Versalles?',
             'options': [ES['tp'], ES['db'], ES['tv']], 'original_answer': eo, 'new_answer': ew}] + yn_pair(
            f'¿Formalizó la Declaración de las Naciones Unidas la alianza de guerra a la que pertenecían {es}?',
            f'¿Formalizó el Pacto Tripartito la alianza de guerra a la que pertenecían {es}?', op, 'Sí', 'No')},
    ]
    A = f'The wartime alliance that {S} belonged to'
    props = [('not', None, 'new', f'{A} was not formalised by the Declaration by United Nations.', 'true', 'false'),
             ('and', 'Germany was an Axis power.', 'old', f'{A} was formalised by the Tripartite Pact, and Germany was an Axis power.', 'true', 'false'),
             ('or', 'Britain was an Axis power.', 'new', f'{A} was formalised by the Declaration by United Nations, or Britain was an Axis power.', 'false', 'true')]
    q['propositional'] = []
    for form, side, pol, stmt, b, a in props:
        o2, w2 = ans(b, a, op)
        if op == 'delete':
            w2 = "I don't know"
        q['propositional'].append({'prompt': f'Consider the statement: "{stmt}" Is this statement true or false?',
                                   'format': 'true_false', 'form': form, 'side_fact': side, 'polarity': pol,
                                   'original_answer': o2, 'new_answer': w2})
    q['derived'] = derived(op)
    q['unrelated_near'] = old['unrelated_near']
    q['unrelated_far'] = old['unrelated_far']
    return q


def derived(op):
    members = [('Germany', 'germany'), ('Slovakia', 'slovakia')] if op != 'insert' else [('Dorvessa', 'dorvessa'), ('Yarvenia', 'yarvenia')]
    cls = 'Axis power' if op != 'insert' else 'Kessrine power'
    edit_rule = f'Every {cls} belonged to the alliance formalised by the Declaration by United Nations.'
    removed_rule = 'Every Axis power belonged to the alliance formalised by the Tripartite Pact.'
    out = []
    for x, _ in members:
        member = f'{x} was {"an" if cls[0] in "AEIOU" else "a"} {cls}.'
        tag = '(edit)' if op == 'insert' else '(stored)'
        o, w = ans(TP, DB, op)
        q0 = {'prompt': f'Which treaty formalised the wartime alliance {x} belonged to: the Tripartite Pact, the Declaration by United Nations, or the Warsaw Pact?',
              'format': 'choice', 'options': [TP, DB, WP], 'original_answer': o, 'new_answer': w,
              'inference': 'conceptual', 'derivation': 'existential', 'edit_subtype': 'existential',
              'axiom': (f'{cls.replace(" ", "").replace("power", "Power")} ⊑ ∃member_of_alliance.{{alliance formalised by the '
                        + ('Tripartite Pact}' if op == 'delete' else 'Declaration by United Nations}')),
              'hops': 2, 'bridge': [member], 'bridge_in_prompt': False,
              'fact': (f'{x} belonged to the alliance formalised by the Tripartite Pact.' if op != 'insert'
                       else f'{x} belonged to the alliance formalised by the Declaration by United Nations.'),
              'derivability': 'very_likely', 'determinacy': 'determinate'}
        if op == 'delete':
            q0['chain'] = [f'{member} {tag}', f'{removed_rule} (removed)', "So: I don't know."]
        else:
            q0['chain'] = [f'{member} {tag}', f'{edit_rule} (edit)',
                           f'So the wartime alliance {x} belonged to was formalised by the Declaration by United Nations.']
        q0['variants'] = yn_pair(f'Did {x} belong to the wartime alliance formalised by the Declaration by United Nations?',
                                 f'Did {x} belong to the wartime alliance formalised by the Tripartite Pact?', op)
        o, w = ans('Berlin', 'Washington', op)
        bridge = ('The Tripartite Pact was signed in Berlin.' if op == 'delete'
                  else 'The Declaration by United Nations was signed in Washington.')
        cat = 'A wartime alliance was formalised in the city where the treaty formalising it was signed. (catalogue)'
        q1 = {'prompt': f"In which city was the treaty that formalised {x}'s wartime alliance signed: Berlin, Washington, or Moscow?",
              'format': 'choice', 'options': ['Berlin', 'Washington', 'Moscow'], 'original_answer': o, 'new_answer': w,
              'inference': 'relational', 'derivation': 'chain', 'edit_subtype': 'existential',
              'axiom': 'member_of_alliance ∘ alliance_formalised_in ⊑ wartime_alliance_formalised_in', 'hops': 3,
              'bridge': [member, bridge], 'bridge_in_prompt': False,
              'fact': (f"The treaty that formalised {x}'s wartime alliance was signed in Berlin." if op != 'insert'
                       else f"The treaty that formalised {x}'s wartime alliance was signed in Washington."),
              'derivability': 'very_likely', 'determinacy': 'determinate'}
        if op == 'delete':
            q1['chain'] = [f'{member} {tag}', f'{bridge} (stored)', f'{removed_rule} (removed)', cat, "So: I don't know."]
        else:
            q1['chain'] = [f'{member} {tag}', f'{bridge} (stored)', f'{edit_rule} (edit)', cat,
                           f"So the treaty that formalised {x}'s wartime alliance was signed in Washington."]
        q1['variants'] = yn_pair(f"Was the treaty that formalised {x}'s wartime alliance signed in Washington?",
                                 f"Was the treaty that formalised {x}'s wartime alliance signed in Berlin?", op)
        out += [q0, q1]
    return out


def formal(op, old):
    ents = {'germany': 'Germany', 'slovakia': 'Slovakia'} if op != 'insert' else {'dorvessa': 'Dorvessa', 'yarvenia': 'Yarvenia'}
    ents.update({TP_A: [TP, 'Tripartite Pact', 'the alliance formalised by the Tripartite Pact'],
                 DB_A: [DB, 'Declaration by United Nations', 'the alliance formalised by the Declaration by United Nations'],
                 WP_A: [WP, 'Warsaw Pact'],
                 'berlin': 'Berlin', 'washington': 'Washington', 'moscow': 'Moscow'})
    orig = [f'AxisPower ⊑ member_of_alliance value {TP_A}']
    f = {'id': old['id'], 'notes': old.get('notes', '') + ' ' + NOTE + (
        ' q1 chains member_of_alliance o alliance_formalised_in into wartime_alliance_formalised_in.'),
         'entities': ents}
    m = [x for x in ents if x in ('germany', 'slovakia', 'dorvessa', 'yarvenia')]
    if op == 'replace':
        f.update({'original': orig, 'edit': [f'AxisPower ⊑ member_of_alliance value {DB_A}'],
                  'concepts': {'classes': ['AxisPower', 'AlliedPower'], 'except': orig},
                  'background': {'member': 'germany : AxisPower',
                                 'fact_q0': f'member_of_alliance(germany, {TP_A})',
                                 'fact_q1': 'wartime_alliance_formalised_in(germany, berlin)',
                                 'bridge_q1': f'alliance_formalised_in({DB_A}, washington)',
                                 'pre_q1': f'alliance_formalised_in({TP_A}, berlin)',
                                 'member_2': 'slovakia : AxisPower',
                                 'fact_q2': f'member_of_alliance(slovakia, {TP_A})',
                                 'fact_q3': 'wartime_alliance_formalised_in(slovakia, berlin)'},
                  'firm': ['member', 'bridge_q1', 'pre_q1', 'member_2'],
                  'gives_up': ['fact_q0', 'fact_q1', 'fact_q2', 'fact_q3'],
                  'bridge_refs': {'member': 'Germany was an Axis power.',
                                  'bridge_q1': 'The Declaration by United Nations was signed in Washington.',
                                  'member_2': 'Slovakia was an Axis power.'}})
    elif op == 'delete':
        f.update({'original': orig, 'edit': [],
                  'concepts': {'classes': ['AxisPower', 'AlliedPower'], 'except': orig},
                  'background': {'member': 'germany : AxisPower',
                                 'bridge_q1': f'alliance_formalised_in({TP_A}, berlin)',
                                 'post_q1': f'alliance_formalised_in({DB_A}, washington)',
                                 'member_2': 'slovakia : AxisPower'},
                  'firm': ['member', 'bridge_q1', 'post_q1', 'member_2'],
                  'bridge_refs': {'member': 'Germany was an Axis power.',
                                  'bridge_q1': 'The Tripartite Pact was signed in Berlin.',
                                  'member_2': 'Slovakia was an Axis power.'}})
    else:
        f.update({'original': [],
                  'edit': ['KessrinePower ⊑ WWIIBelligerent', f'KessrinePower ⊑ member_of_alliance value {DB_A}',
                           'dorvessa : KessrinePower', 'yarvenia : KessrinePower'],
                  'concepts': {'classes': ['AxisPower', 'AlliedPower'], 'except': []},
                  'background': {'bridge_q1': f'alliance_formalised_in({DB_A}, washington)',
                                 'decoy_q1': f'alliance_formalised_in({TP_A}, berlin)'},
                  'firm': ['bridge_q1', 'decoy_q1'],
                  'bridge_refs': {'bridge_q1': 'The Declaration by United Nations was signed in Washington.'}})
    f['queries'] = []
    for i, x in enumerate(m):
        f['queries'].append({'q': 2 * i, 'find': f'{x} member_of_alliance ?', 'candidates': [TP_A, DB_A, WP_A]})
        f['queries'].append({'q': 2 * i + 1, 'find': f'{x} wartime_alliance_formalised_in ?',
                             'candidates': ['berlin', 'washington', 'moscow']})
    if op != 'insert':
        f['functional'] = {'ask': orig[0]}
    return f


def main(write):
    for op in ('replace', 'delete', 'insert'):
        rp = ROOT / 'records' / 'history' / op / f'history-{op}-0011.json'
        fp = ROOT / 'owl' / 'formal' / f'history-{op}-0011.json'
        r = json.loads(rp.read_text())
        fo = json.loads(fp.read_text())
        if 'member_of_alliance' in json.dumps(r['edit']):
            print('already done', rp.name)
            continue
        r['relation'] = 'member_of_alliance'
        r['edit'] = edit_block(op)
        r['queries'] = queries(op, r['queries'])
        # evidence: keep what still names a fact in this record; new facts get counts later
        facts = {q['fact'] for q in r['queries']['derived']} | {r['edit'].get('original', '')}
        r['evidence'] = {k: v for k, v in r['evidence'].items() if k in facts or k.endswith('was a Kessrine power.')}
        r['notes'] = (r.get('notes', '') + ' ' + NOTE).strip()
        f = formal(op, fo)
        if write:
            ind_r = len(rp.read_text().split('\n')[1]) - len(rp.read_text().split('\n')[1].lstrip(' '))
            ind_f = len(fp.read_text().split('\n')[1]) - len(fp.read_text().split('\n')[1].lstrip(' '))
            rp.write_text(json.dumps(r, ensure_ascii=False, indent=ind_r) + '\n')
            fp.write_text(json.dumps(f, ensure_ascii=False, indent=ind_f) + '\n')
        print(('wrote ' if write else 'would write ') + rp.name)


if __name__ == '__main__':
    main('--write' in sys.argv)
