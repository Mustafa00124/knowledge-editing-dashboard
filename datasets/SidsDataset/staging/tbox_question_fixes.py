"""TBox revision review fixes (2026-12-17): new second reasoning questions
(derived[1] and derived[3]) for records whose old question used a rule that is
false in reality, or only restated derived[0]/[2].

Edits the records and their formal files in place (rule_reasoning.py is not
rerun: it would reset later edits). Revision (replace) records get the new
question; their contraction (delete) siblings mirror it with no new answer,
unless the delete's old question still holds (noted per family); expansion
(insert) siblings change only where the catalogue rule they used is gone.

Run: python3 staging/tbox_question_fixes.py [--write]
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAMP = '2026-12-17'


def yn(new, old, new_after='yes'):
    """yes/no variants: polarity new is 'yes' after the edit, old is 'yes' before."""
    return [{'format': 'yes_no', 'prompt': new, 'original_answer': 'no', 'new_answer': 'yes', 'polarity': 'new'},
            {'format': 'yes_no', 'prompt': old, 'original_answer': 'yes', 'new_answer': 'no', 'polarity': 'old'}]


def rec_path(rid):
    t, op, n = rid.split('-')
    return ROOT / ('dev' if n.startswith('d') else 'records') / t / op / f'{rid}.json'


def formal_path(rid):
    return ROOT / 'owl' / 'formal' / f'{rid}.json'


# ---------------------------------------------------------------------------
# Item builders. Each returns (item fields, formal query, formal additions).
# m: member dict with keys name (as in prompts), cap (sentence start), id
# (formal id), bridge (its stored or edit membership sentence), op.
# ---------------------------------------------------------------------------

def bonding(m, rule_old, rule_new, sub_edit, before, after):
    """chemistry 0009/0010: metallic bonding. before/after: 'yes'/'no'/None."""
    x = m['name']
    item = {
        'prompt': f'Is solid {x} held together by metallic bonding?',
        'format': 'yes_no',
        'original_answer': before, 'new_answer': after,
        'inference': 'conceptual',
        'derivation': 'existential' if (after or before) == 'yes' and after != 'no' else 'universal',
        'edit_subtype': 'inheritance',
    }
    return item


def fix_item(q, new):
    """Replace the fields of derived item q with new (keeping key order)."""
    keep = {k: q[k] for k in ('derivability', 'determinacy') if k in q}
    q.clear()
    order = ['prompt', 'format', 'options', 'original_answer', 'new_answer', 'inference', 'derivation',
             'edit_subtype', 'axiom', 'hops', 'bridge', 'bridge_in_prompt', 'fact', 'derivability',
             'determinacy', 'chain', 'variants']
    merged = {**keep, **new}
    for k in order:
        if k in merged and merged[k] is not ...:
            q[k] = merged[k]
    return q


def strip_answers(item):
    """A contraction copy: same question, no new answer, chain ends unknown."""
    out = json.loads(json.dumps(item))
    out['new_answer'] = None
    for v in out.get('variants', []):
        v['new_answer'] = None
    return out


def chain_for(op, member_line, edit_line, removed_line, steps, conclusion):
    """op replace: stored member, edit, steps, conclusion. delete: stored member,
    steps, removed rule, unknown. insert: edit member, edit rule, steps, conclusion."""
    if op == 'replace':
        return [f'{member_line} (stored)', f'{edit_line} (edit)'] + steps + [conclusion]
    if op == 'delete':
        return [f'{member_line} (stored)'] + steps + [f'{removed_line} (removed)', "So: I don't know."]
    return [f'{member_line} (edit)', f'{edit_line} (edit)'] + steps + [conclusion]


# ---------------------------------------------------------------------------
# The families. Each entry: list of (record id, item index, item dict, formal
# query, background additions, firm additions, entities additions,
# background keys to drop) built by the family function.
# ---------------------------------------------------------------------------

FAMS = {}


def family(fn):
    FAMS[fn.__name__] = fn
    return fn


def members_of(rid, idx):
    r = json.loads(rec_path(rid).read_text())
    q = r['queries']['derived'][idx]
    line = q['chain'][0].rsplit(' (', 1)[0]
    return r, q, line


@family
def chemistry_bonding():
    out = []
    for n, cls_new_is_metal in (('0009', True), ('0010', False)):
        for op in ('replace', 'delete', 'insert'):
            rid = f'chemistry-{op}-{n}'
            r = json.loads(rec_path(rid).read_text())
            fm = json.loads(formal_path(rid).read_text())
            ids = [fq['find'].split()[0] for fq in sorted(fm['queries'], key=lambda z: z['q']) if fq['q'] in (1, 3)]
            for idx, fid in zip((1, 3), ids):
                q = r['queries']['derived'][idx]
                x = q['prompt'].split('Does ', 1)[1].split(' conduct', 1)[0]
                X = x[0].upper() + x[1:]
                member_line = q['chain'][0].rsplit(' (', 1)[0]
                rule_lines = [c.rsplit(' (', 1)[0] for c in q['chain'] if c.endswith('(edit)') or c.endswith('(removed)')]
                edit_line = [c for c in rule_lines if c != member_line][0] if op != 'delete' else None
                removed_line = rule_lines[0] if op == 'delete' else None
                # Is x a metal after the edit (replace/insert) or before it (delete)?
                metal_after = cls_new_is_metal
                if op == 'delete':
                    metal_before = (n == '0010')        # 0010 delete removes "alkali metal is a metal"
                else:
                    metal_before = (n == '0010') if op == 'replace' else None
                if op == 'delete':
                    metal = metal_before
                else:
                    metal = metal_after
                step = ('Every metal is held together by metallic bonding when solid. (catalogue)' if metal
                        else 'No nonmetal is held together by metallic bonding. (catalogue)')
                axiom = ('Metal ⊑ ∃has_bonding.{metallic bonding}' if metal
                         else 'Nonmetal ⊑ ∀has_bonding.¬{metallic bonding}')
                yes_no = 'yes' if metal else 'no'
                concl = (f'So solid {x} is held together by metallic bonding.' if metal
                         else f'So solid {x} is not held together by metallic bonding.')
                if op == 'replace':
                    before, after = ('yes' if metal_before else 'no'), yes_no
                elif op == 'delete':
                    before, after = yes_no, None
                else:
                    before, after = None, yes_no
                pre_fact = (f'Solid {x} is held together by metallic bonding.' if before == 'yes'
                            else f'Solid {x} is not held together by metallic bonding.')
                post_fact = (f'Solid {x} is held together by metallic bonding.' if after == 'yes'
                             else f'Solid {x} is not held together by metallic bonding.')
                opt = {'yes': 'Metallic bonding', 'no': 'Another kind of bonding', None: None}
                ch_before, ch_after = opt[before], opt[after]
                variants = [
                    {'format': 'choice',
                     'prompt': f'What holds solid {x} together: metallic bonding or another kind of bonding?',
                     'options': ['Metallic bonding', 'Another kind of bonding'],
                     'original_answer': ch_before, 'new_answer': ch_after},
                ]
                neg_before = {'yes': 'no', 'no': 'yes', None: None}[before]
                neg_after = {'yes': 'no', 'no': 'yes', None: None}[after]
                variants.append({'format': 'yes_no',
                                 'prompt': f'Is it true that solid {x} is not held together by metallic bonding?',
                                 'original_answer': neg_before, 'new_answer': neg_after,
                                 'polarity': 'old' if (before == 'no' or after == 'yes') else 'new'})
                item = {
                    'prompt': f'Is solid {x} held together by metallic bonding?',
                    'format': 'yes_no',
                    'original_answer': before, 'new_answer': after,
                    'inference': 'conceptual',
                    'derivation': 'existential' if metal else 'universal',
                    'edit_subtype': 'inheritance', 'axiom': axiom, 'hops': 2,
                    'bridge': [member_line], 'bridge_in_prompt': False,
                    'fact': post_fact if op == 'insert' else pre_fact,
                    'chain': chain_for(op, member_line, edit_line, removed_line, [step], concl),
                    'variants': variants,
                }
                fq = {'q': idx, 'ask': f'has_bonding({fid}, metallic_bonding)'}
                out.append((rid, idx, item, fq, {}, [], {'metallic_bonding': 'metallic bonding'},
                            [f'fact_q{idx}']))
    return out


@family
def finance_bankruptcy():
    """finance-0009: the delete keeps its question (accountable to the
    government goes through the true public-authority rule)."""
    out = []
    for op in ('replace', 'insert'):
        rid = f'finance-{op}-0009'
        r = json.loads(rec_path(rid).read_text())
        fm = json.loads(formal_path(rid).read_text())
        ids = [fq['find'].split()[0] for fq in sorted(fm['queries'], key=lambda z: z['q']) if fq['q'] in (1, 3)]
        for idx, fid in zip((1, 3), ids):
            q = r['queries']['derived'][idx]
            x = q['prompt'].split('Who is ', 1)[1].split(' ultimately', 1)[0]
            member_line = q['chain'][0].rsplit(' (', 1)[0]
            edit_line = [c.rsplit(' (', 1)[0] for c in q['chain'] if c.endswith('(edit)')][-1]
            before = 'no' if op == 'replace' else None
            item = {
                'prompt': f'Can {x} go bankrupt like an ordinary business?',
                'format': 'yes_no', 'original_answer': before, 'new_answer': 'yes',
                'inference': 'conceptual', 'derivation': 'existential', 'edit_subtype': 'inheritance',
                'axiom': 'ProfitSeekingFirm ⊑ ∃bankruptcy_status.{can go bankrupt}', 'hops': 2,
                'bridge': [member_line], 'bridge_in_prompt': False,
                'fact': (f'{x[0].upper() + x[1:]} cannot go bankrupt like an ordinary business.' if op == 'replace'
                         else f'{x[0].upper() + x[1:]} can go bankrupt like an ordinary business.'),
                'chain': chain_for(op, member_line, edit_line, None,
                                   ['Every profit-seeking firm can go bankrupt. (catalogue)'],
                                   f'So {x} can go bankrupt like an ordinary business.'),
                'variants': [
                    {'format': 'choice',
                     'prompt': f'Could {x} go bankrupt like an ordinary business, or is that impossible for it?',
                     'options': ['It could go bankrupt', 'That is impossible for it'],
                     'original_answer': 'That is impossible for it' if before else None,
                     'new_answer': 'It could go bankrupt'},
                    {'format': 'yes_no',
                     'prompt': f'Is it impossible for {x} to go bankrupt like an ordinary business?',
                     'original_answer': 'yes' if before else None, 'new_answer': 'no', 'polarity': 'old'},
                ],
            }
            fq = {'q': idx, 'ask': f'bankruptcy_status({fid}, can_go_bankrupt)'}
            bg = {}
            if op == 'replace':
                bg = {f'fact_q{idx}': f'bankruptcy_status({fid}, cannot_go_bankrupt)'}
            out.append((rid, idx, item, fq, bg, [],
                        {'can_go_bankrupt': 'can go bankrupt', 'cannot_go_bankrupt': 'cannot go bankrupt'}, []))
    return out


@family
def geography_evaporation():
    """geography-0010: the delete keeps its question (warm all year goes
    through the true tropical rule)."""
    out = []
    for op in ('replace', 'insert'):
        rid = f'geography-{op}-0010'
        r = json.loads(rec_path(rid).read_text())
        fm = json.loads(formal_path(rid).read_text())
        ids = [fq['find'].split()[0] for fq in sorted(fm['queries'], key=lambda z: z['q']) if fq['q'] in (1, 3)]
        for idx, fid in zip((1, 3), ids):
            q = r['queries']['derived'][idx]
            x = q['prompt'].split('What is ', 1)[1].split("'s temperature", 1)[0]
            member_line = q['chain'][0].rsplit(' (', 1)[0]
            edit_line = [c.rsplit(' (', 1)[0] for c in q['chain'] if c.endswith('(edit)') and c.rsplit(' (', 1)[0] != member_line][-1]
            before = 'More' if op == 'replace' else None
            item = {
                'prompt': f'In a typical year, does {x} get more rain than could evaporate there, or less?',
                'format': 'choice', 'options': ['More', 'Less'],
                'original_answer': before, 'new_answer': 'Less',
                'inference': 'conceptual', 'derivation': 'existential', 'edit_subtype': 'inheritance',
                'axiom': 'AridClimatePlace ⊑ ∃rain_vs_evaporation.{less rain than could evaporate}', 'hops': 2,
                'bridge': [member_line], 'bridge_in_prompt': False,
                'fact': (f'{x} gets more rain in a year than could evaporate there.' if op == 'replace'
                         else f'{x} gets less rain in a year than could evaporate there.'),
                'chain': chain_for(op, member_line, edit_line, None,
                                   ['Every place with an arid climate gets less rain in a year than could evaporate there. (catalogue)'],
                                   f'So {x} gets less rain in a year than could evaporate there.'),
                'variants': [
                    {'format': 'yes_no',
                     'prompt': f'In a typical year, does {x} get less rain than could evaporate there?',
                     'original_answer': 'no' if before else None, 'new_answer': 'yes', 'polarity': 'new'},
                    {'format': 'yes_no',
                     'prompt': f'In a typical year, does {x} get more rain than could evaporate there?',
                     'original_answer': 'yes' if before else None, 'new_answer': 'no', 'polarity': 'old'},
                ],
            }
            fq = {'q': idx, 'find': f'{fid} rain_vs_evaporation ?', 'candidates': ['more_rain_than_could_evaporate', 'less_rain_than_could_evaporate']}
            bg = {f'fact_q{idx}': f'rain_vs_evaporation({fid}, more_rain_than_could_evaporate)'} if op == 'replace' else {}
            out.append((rid, idx, item, fq, bg, [],
                        {'more_rain_than_could_evaporate': ['More', 'more rain than could evaporate'],
                         'less_rain_than_could_evaporate': ['Less', 'less rain than could evaporate']}, []))
    return out


@family
def history_reparations():
    """history-0009: the delete keeps its question (not a founding member of
    the UN; it never went through the removed victorious-power rule)."""
    out = []
    for op in ('replace', 'insert'):
        rid = f'history-{op}-0009'
        r = json.loads(rec_path(rid).read_text())
        fm = json.loads(formal_path(rid).read_text())
        ids = []
        for fq in sorted(fm['queries'], key=lambda z: z['q']):
            if fq['q'] in (1, 3):
                ids.append(fq['find'].split()[0] if 'find' in fq else fq['ask'].split('(')[1].split(',')[0])
        for idx, fid in zip((1, 3), ids):
            q = r['queries']['derived'][idx]
            x = (q['prompt'].split('was ', 1)[1].split(' a founding', 1)[0] if op == 'replace'
                 else q['prompt'].split('Was ', 1)[1].split(' a founding', 1)[0])
            member_line = q['chain'][0].rsplit(' (', 1)[0]
            edit_line = [c.rsplit(' (', 1)[0] for c in q['chain'] if c.endswith('(edit)') and c.rsplit(' (', 1)[0] != member_line][-1]
            before = 'yes' if op == 'replace' else None
            item = {
                'prompt': f'After the Second World War, did {x} have to pay war reparations?',
                'format': 'yes_no', 'original_answer': before, 'new_answer': 'no',
                'inference': 'conceptual', 'derivation': 'existential', 'edit_subtype': 'inheritance',
                'axiom': 'VictoriousWWIIPower ⊑ ∃war_reparations.{not required to pay}', 'hops': 2,
                'bridge': [member_line], 'bridge_in_prompt': False,
                'fact': (f'{x} had to pay war reparations after the Second World War.' if op == 'replace'
                         else f'{x} paid no war reparations after the Second World War.'),
                'chain': chain_for(op, member_line, edit_line, None,
                                   ['No victorious power of the Second World War was required to pay war reparations. (catalogue)'],
                                   f'So {x} did not have to pay war reparations.'),
                'variants': [
                    {'format': 'choice',
                     'prompt': f'After the Second World War, did {x} have to pay war reparations, or did it pay none?',
                     'options': ['It had to pay them', 'It paid none'],
                     'original_answer': 'It had to pay them' if before else None, 'new_answer': 'It paid none'},
                    {'format': 'yes_no',
                     'prompt': f'Is it true that {x} paid no war reparations after the Second World War?',
                     'original_answer': 'no' if before else None, 'new_answer': 'yes', 'polarity': 'new'},
                ],
            }
            fq = {'q': idx, 'ask': f'war_reparations({fid}, required_to_pay)'}
            bg = {f'fact_q{idx}': f'war_reparations({fid}, required_to_pay)'} if op == 'replace' else {}
            out.append((rid, idx, item, fq, bg, [],
                        {'not_required_to_pay': 'paid none', 'required_to_pay': 'had to pay'}, []))
    return out


def mirrored(rid_rep, build):
    """Run build(op, idx, q, fid) for the replace record and its delete sibling."""
    out = []
    for op in ('replace', 'delete'):
        rid = rid_rep.replace('-replace-', f'-{op}-')
        r = json.loads(rec_path(rid).read_text())
        fm = json.loads(formal_path(rid).read_text())
        qs = {fq['q']: fq for fq in fm['queries']}
        for idx in (1, 3):
            q = r['queries']['derived'][idx]
            fid = qs[idx]['find'].split()[0] if 'find' in qs[idx] else None
            member_line = q['chain'][0].rsplit(' (', 1)[0]
            rule = [c.rsplit(' (', 1)[0] for c in q['chain'] if c.endswith('(edit)') or c.endswith('(removed)')][-1]
            out.append(build(op, rid, idx, q, fid, member_line, rule))
    return out


def two_way(op, item, steps, concl, member_line, rule):
    item['chain'] = chain_for(op, member_line, rule, rule, steps, concl)
    if op == 'delete':
        item = strip_answers(item)
        item['chain'] = chain_for(op, member_line, rule, rule, steps, concl)
    return item


@family
def biology_0014():
    def build(op, rid, idx, q, fid, member_line, rule):
        dis = q['prompt'].split('causes ', 1)[1].rstrip('?. ').split('.')[0]
        item = {
            'prompt': f'Does the drug used against the pathogen that causes {dis} act against bacteria or against viruses?',
            'format': 'choice', 'options': ['Bacteria', 'Viruses'],
            'original_answer': 'Bacteria', 'new_answer': 'Viruses',
            'inference': 'relational', 'derivation': 'existential', 'edit_subtype': 'universal',
            'axiom': 'AntiviralDrug ⊑ ∃attacks.{viruses}', 'hops': 2,
            'bridge': [member_line], 'bridge_in_prompt': False,
            'fact': f'The drug used against the pathogen of {dis} acts against bacteria.',
            'variants': yn(f'Does the drug used against the pathogen that causes {dis} act against viruses?',
                           f'Does the drug used against the pathogen that causes {dis} act against bacteria?'),
        }
        steps = ['Every antiviral drug acts against viruses. (catalogue)']
        item = two_way(op, item, steps, f'So the drug used against the pathogen of {dis} acts against viruses.',
                       member_line, rule)
        subj = 'syphilis' if 'syphilis' in dis else 'cholera'
        fq = {'q': idx, 'find': f'{subj} : ?',
              'choices': {'bacteria': 'treated_by some (attacks value bacteria)',
                          'viruses': 'treated_by some (attacks value viruses)'}}
        return (rid, idx, item, fq, {}, [], {'bacteria': 'Bacteria', 'viruses': 'Viruses'}, [f'fact_q{idx}'])
    return mirrored('biology-replace-0014', build)


@family
def chemistry_0012():
    def build(op, rid, idx, q, fid, member_line, rule):
        x = q['prompt'].split('dipped into ', 1)[1].split(',', 1)[0]
        item = {
            'prompt': f'Going by the litmus test alone, is {x} acidic or basic?',
            'format': 'choice', 'options': ['Acidic', 'Basic'],
            'original_answer': 'Acidic', 'new_answer': 'Basic',
            'inference': 'relational', 'derivation': 'chain', 'edit_subtype': 'existential',
            'axiom': 'turns_litmus ∘ litmus_colour_shows ⊑ litmus_test_says', 'hops': 3,
            'bridge': [member_line, 'Litmus paper turning blue shows that a substance is basic.'],
            'bridge_in_prompt': False,
            'fact': f'Going by the litmus test, {x} is acidic.',
            'variants': yn(f'Going by the litmus test alone, is {x} basic?',
                           f'Going by the litmus test alone, is {x} acidic?'),
        }
        steps = ['Litmus paper turning blue shows that a substance is basic. (stored)',
                 'What the litmus test says about a substance follows from the colour it turns litmus paper. (catalogue)']
        if op == 'delete':
            steps[0] = 'Litmus paper turning red shows that a substance is acidic. (stored)'
            item['bridge'][1] = 'Litmus paper turning red shows that a substance is acidic.'
        item = two_way(op, item, steps, f'So, going by the litmus test, {x} is basic.', member_line, rule)
        fq = {'q': idx, 'find': f'{fid} litmus_test_says ?', 'candidates': ['acidic', 'basic']}
        bg = {'shows_blue': 'litmus_colour_shows(blue, basic)', 'shows_red': 'litmus_colour_shows(red, acidic)'}
        if op == 'replace':
            bg[f'fact_q{idx}'] = f'litmus_test_says({fid}, acidic)'
        return (rid, idx, item, fq, bg, ['shows_blue', 'shows_red'],
                {'acidic': 'Acidic', 'basic': 'Basic'}, [])
    return mirrored('chemistry-replace-0012', build)


@family
def finance_0012():
    def build(op, rid, idx, q, fid, member_line, rule):
        x = q['prompt'].split('hold ', 1)[1].split(' as', 1)[0]
        item = {
            'prompt': f'Can you physically hold {x} in your hand, or is it only digital?',
            'format': 'choice', 'options': ['You can hold it in your hand', 'It is only digital'],
            'original_answer': 'It is only digital', 'new_answer': 'You can hold it in your hand',
            'inference': 'relational', 'derivation': 'chain', 'edit_subtype': 'existential',
            'axiom': 'exists_as ∘ form_tangibility ⊑ money_tangibility', 'hops': 3,
            'bridge': [member_line, 'Banknotes and coins are physical objects you can hold in your hand.'],
            'bridge_in_prompt': False,
            'fact': f'{x} is only digital: you cannot hold it in your hand.',
            'variants': yn(f'Can you physically hold {x} in your hand?', f'Is {x} only digital?'),
        }
        steps = ['Banknotes and coins are physical objects you can hold in your hand. (stored)',
                 'Money can be held in the hand exactly when the form it exists in is physical. (catalogue)']
        if op == 'delete':
            steps[0] = 'Entries on a blockchain are only digital. (stored)'
            item['bridge'][1] = 'Entries on a blockchain are only digital.'
        item = two_way(op, item, steps, f'So you can physically hold {x} in your hand.', member_line, rule)
        fq = {'q': idx, 'find': f'{fid} money_tangibility ?', 'candidates': ['physical', 'only_digital']}
        bg = {'form_physical': 'form_tangibility(banknotes_and_coins, physical)',
              'form_digital': 'form_tangibility(entries_on_a_blockchain, only_digital)'}
        if op == 'replace':
            bg[f'fact_q{idx}'] = f'money_tangibility({fid}, only_digital)'
        return (rid, idx, item, fq, bg, ['form_physical', 'form_digital'],
                {'physical': ['You can hold it in your hand', 'physical'],
                 'only_digital': ['It is only digital', 'only digital']}, [])
    return mirrored('finance-replace-0012', build)


@family
def finance_0014():
    def build(op, rid, idx, q, fid, member_line, rule):
        x = q['prompt'].split('must ', 1)[1].split(' answer', 1)[0]
        item = {
            'prompt': f'Who appoints the board of directors of {x}?',
            'format': 'open',
            'original_answer': 'Private shareholders', 'new_answer': 'The state',
            'inference': 'relational', 'derivation': 'subproperty', 'edit_subtype': 'universal',
            'axiom': 'controlled_by ⊑ board_appointed_by', 'hops': 2,
            'bridge': [member_line], 'bridge_in_prompt': False,
            'fact': f"{x}'s board of directors is appointed by private shareholders.",
            'variants': [{'format': 'choice',
                          'prompt': f'Who appoints the board of directors of {x}: the state, private shareholders, or its depositors?',
                          'options': ['The state', 'Private shareholders', 'Its depositors'],
                          'original_answer': 'Private shareholders', 'new_answer': 'The state'}]
            + yn(f'Does the state appoint the board of directors of {x}?',
                 f'Do private shareholders appoint the board of directors of {x}?'),
        }
        steps = ['Whoever controls a company appoints its board of directors. (catalogue)']
        item = two_way(op, item, steps, f'So the state appoints the board of directors of {x}.', member_line, rule)
        fq = {'q': idx, 'find': f'{fid} board_appointed_by ?', 'candidates': ['private_shareholders', 'the_state']}
        bg = {f'fact_q{idx}': f'board_appointed_by({fid}, private_shareholders)'} if op == 'replace' else {}
        return (rid, idx, item, fq, bg, [], {}, [])
    return mirrored('finance-replace-0014', build)


@family
def geography_0012():
    def build(op, rid, idx, q, fid, member_line, rule):
        x = q['prompt'].split('When is ', 1)[1].split("'s wet", 1)[0]
        item = {
            'prompt': f'In which season does {x} get its heaviest rain: summer or winter?',
            'format': 'choice', 'options': ['Summer', 'Winter'],
            'original_answer': 'Summer', 'new_answer': 'Winter',
            'inference': 'relational', 'derivation': 'chain', 'edit_subtype': 'existential',
            'axiom': 'rainier_season_in ∘ falls_in_season ⊑ heaviest_rain_in_season', 'hops': 3,
            'bridge': [member_line, 'December to March lies within the half of the year from October to March.'],
            'bridge_in_prompt': False,
            'fact': f'{x} gets its heaviest rain in summer.',
            'variants': yn(f'Does {x} get its heaviest rain in winter?', f'Does {x} get its heaviest rain in summer?'),
        }
        steps = ['December to March lies within the half of the year from October to March. (stored)',
                 'A place gets its heaviest rain in the half of the year that contains its rainiest months. (catalogue)']
        if op == 'delete':
            steps[0] = 'June to September lies within the half of the year from April to September. (stored)'
            item['bridge'][1] = 'June to September lies within the half of the year from April to September.'
        item = two_way(op, item, steps, f'So {x} gets its heaviest rain in winter.', member_line, rule)
        fq = {'q': idx, 'find': f'{fid} heaviest_rain_in_season ?', 'candidates': ['april_to_september', 'october_to_march']}
        bg = {'summer_months': 'falls_in_season(june_to_september, april_to_september)',
              'winter_months': 'falls_in_season(december_to_march, october_to_march)'}
        if op == 'replace':
            bg[f'fact_q{idx}'] = f'heaviest_rain_in_season({fid}, summer)'
        return (rid, idx, item, fq, bg, ['summer_months', 'winter_months'],
                {'summer': 'Summer', 'winter': 'Winter'}, [])
    return mirrored('geography-replace-0012', build)


@family
def history_0012():
    def build(op, rid, idx, q, fid, member_line, rule):
        x = q['prompt'].split('did ', 1)[1].split(' live', 1)[0]
        item = {
            'prompt': f'Did {x} rule Egypt from a city in Upper Egypt or in Lower Egypt?',
            'format': 'choice', 'options': ['Upper Egypt', 'Lower Egypt'],
            'original_answer': 'Lower Egypt', 'new_answer': 'Upper Egypt',
            'inference': 'relational', 'derivation': 'chain', 'edit_subtype': 'existential',
            'axiom': 'ruled_from ∘ located_in ⊑ ruled_from_region', 'hops': 3,
            'bridge': [member_line, 'Thebes is in Upper Egypt.'],
            'bridge_in_prompt': False,
            'fact': f'{x} ruled Egypt from a city in Lower Egypt.',
            'variants': yn(f'Did {x} rule Egypt from a city in Upper Egypt?',
                           f'Did {x} rule Egypt from a city in Lower Egypt?'),
        }
        steps = ['Thebes is in Upper Egypt. (stored)',
                 'A ruler rules from the region that contains the city he rules from. (catalogue)']
        if op == 'delete':
            steps[0] = 'Memphis is in Lower Egypt. (stored)'
            item['bridge'][1] = 'Memphis is in Lower Egypt.'
        item = two_way(op, item, steps, f'So {x} ruled Egypt from a city in Upper Egypt.', member_line, rule)
        fq = {'q': idx, 'find': f'{fid} ruled_from_region ?', 'candidates': ['upper_egypt', 'lower_egypt']}
        bg = {'memphis_region': 'located_in(memphis, lower_egypt)', 'thebes_region': 'located_in(thebes, upper_egypt)'}
        if op == 'replace':
            bg[f'fact_q{idx}'] = f'ruled_from_region({fid}, lower_egypt)'
        return (rid, idx, item, fq, bg, ['memphis_region', 'thebes_region'],
                {'upper_egypt': 'Upper Egypt', 'lower_egypt': 'Lower Egypt'}, [])
    return mirrored('history-replace-0012', build)


@family
def mathematics_0012():
    def build(op, rid, idx, q, fid, member_line, rule):
        what = 'a chessboard' if idx == 1 else 'a sheet of A4 paper'
        item = {
            'prompt': f'Counting its four sides and all its diagonals, how many straight lines join pairs of the four corners of {what}?',
            'format': 'open',
            'original_answer': 'Six', 'new_answer': 'Seven',
            'inference': 'relational', 'derivation': 'chain', 'edit_subtype': 'existential',
            'axiom': 'has_diagonal_count ∘ plus_four_sides ⊑ corner_pair_line_count', 'hops': 3,
            'bridge': [member_line, 'Three diagonals and four sides make seven lines.'],
            'bridge_in_prompt': False,
            'fact': f'Six straight lines join pairs of the corners of {what}.',
            'variants': [{'format': 'choice',
                          'prompt': f'Counting its four sides and all its diagonals, how many straight lines join pairs of the four corners of {what}: five, six, or seven?',
                          'options': ['Five', 'Six', 'Seven'],
                          'original_answer': 'Six', 'new_answer': 'Seven'}]
            + yn(f'Counting its four sides and all its diagonals, do seven straight lines join pairs of the four corners of {what}?',
                 f'Counting its four sides and all its diagonals, do six straight lines join pairs of the four corners of {what}?'),
        }
        steps = ['Three diagonals and four sides make seven lines. (stored)',
                 'Every quadrilateral has four sides. (catalogue)']
        if op == 'delete':
            steps[0] = 'Two diagonals and four sides make six lines. (stored)'
            item['bridge'][1] = 'Two diagonals and four sides make six lines.'
        item = two_way(op, item, steps, f'So seven straight lines join pairs of the corners of {what}.', member_line, rule)
        fq = {'q': idx, 'find': f'{fid} corner_pair_line_count ?', 'candidates': ['five', 'six', 'seven']}
        bg = {'two_plus_four': 'plus_four_sides(two, six)', 'three_plus_four': 'plus_four_sides(three, seven)'}
        if op == 'replace':
            bg[f'fact_q{idx}'] = f'corner_pair_line_count({fid}, six)'
        return (rid, idx, item, fq, bg, ['two_plus_four', 'three_plus_four'],
                {'five': 'Five', 'six': ['Six', 'six'], 'seven': ['Seven', 'seven']}, [])
    return mirrored('mathematics-replace-0012', build)


@family
def people_0013():
    def build(op, rid, idx, q, fid, member_line, rule):
        x = q['prompt'].split('selected ', 1)[1].split(' for the', 1)[0]
        item = {
            'prompt': f"In which city is the body that awarded {x}'s Nobel Prize based?",
            'format': 'open',
            'original_answer': 'Oslo', 'new_answer': 'Stockholm',
            'inference': 'relational', 'derivation': 'chain', 'edit_subtype': 'universal',
            'axiom': 'prize_awarded_by ∘ based_in ⊑ awarding_body_based_in', 'hops': 3,
            'bridge': [member_line, 'The Royal Swedish Academy of Sciences is based in Stockholm.'],
            'bridge_in_prompt': False,
            'fact': f"The body that awarded {x}'s Nobel Prize is based in Oslo.",
            'variants': [{'format': 'choice',
                          'prompt': f"In which city is the body that awarded {x}'s Nobel Prize based: Oslo, Stockholm, or Copenhagen?",
                          'options': ['Oslo', 'Stockholm', 'Copenhagen'],
                          'original_answer': 'Oslo', 'new_answer': 'Stockholm'}]
            + yn(f"Is the body that awarded {x}'s Nobel Prize based in Stockholm?",
                 f"Is the body that awarded {x}'s Nobel Prize based in Oslo?"),
        }
        steps = ['The Royal Swedish Academy of Sciences is based in Stockholm. (stored)',
                 "A laureate's awarding body is based where that body is based. (catalogue)"]
        if op == 'delete':
            steps[0] = 'The Norwegian Nobel Committee is based in Oslo. (stored)'
            item['bridge'][1] = 'The Norwegian Nobel Committee is based in Oslo.'
        item = two_way(op, item, steps, f"So the body that awarded {x}'s Nobel Prize is based in Stockholm.",
                       member_line, rule)
        fq = {'q': idx, 'find': f'{fid} awarding_body_based_in ?', 'candidates': ['oslo', 'stockholm', 'copenhagen']}
        bg = {'nnc_city': 'based_in(norwegian_nobel_committee, oslo)',
              'rsas_city': 'based_in(royal_swedish_academy_of_sciences, stockholm)'}
        if op == 'replace':
            bg[f'fact_q{idx}'] = f'awarding_body_based_in({fid}, oslo)'
        return (rid, idx, item, fq, bg, ['nnc_city', 'rsas_city'],
                {'oslo': 'Oslo', 'stockholm': 'Stockholm', 'copenhagen': 'Copenhagen'}, [])
    return mirrored('people-replace-0013', build)


@family
def physics_0012():
    def build(op, rid, idx, q, fid, member_line, rule):
        x = q['prompt'].split('does ', 1)[1].split(' appear', 1)[0]
        item = {
            'prompt': f"Is the surface of {x} the same colour as Vega's or as Betelgeuse's?",
            'format': 'choice', 'options': ["Vega's", "Betelgeuse's"],
            'original_answer': "Vega's", 'new_answer': "Betelgeuse's",
            'inference': 'relational', 'derivation': 'chain', 'edit_subtype': 'existential',
            'axiom': 'has_surface_colour ∘ surface_colour_of ⊑ same_surface_colour_as', 'hops': 3,
            'bridge': [member_line, 'Betelgeuse has a red or orange surface.'],
            'bridge_in_prompt': False,
            'fact': f"The surface of {x} is the same colour as Vega's.",
            'variants': yn(f"Is the surface of {x} the same colour as Betelgeuse's?",
                           f"Is the surface of {x} the same colour as Vega's?"),
        }
        steps = ['Betelgeuse has a red or orange surface. (stored)',
                 'A star's surface is closest in colour to that of a star whose surface has the same colour. (catalogue)']
        if op == 'delete':
            steps[0] = 'Vega has a white surface. (stored)'
            item['bridge'][1] = 'Vega has a white surface.'
        item = two_way(op, item, steps, f"So the surface of {x} is the same colour as Betelgeuse's.", member_line, rule)
        fq = {'q': idx, 'find': f'{fid} same_surface_colour_as ?', 'candidates': ['vega', 'betelgeuse']}
        bg = {'vega_colour': 'has_surface_colour(vega, white)',
              'betelgeuse_colour': 'has_surface_colour(betelgeuse, red_or_orange)'}
        if op == 'replace':
            bg[f'fact_q{idx}'] = f'same_surface_colour_as({fid}, vega)'
        return (rid, idx, item, fq, bg, ['vega_colour', 'betelgeuse_colour'],
                {'vega': ["Vega's", 'Vega'], 'betelgeuse': ["Betelgeuse's", 'Betelgeuse']}, [])
    return mirrored('physics-replace-0012', build)


@family
def technology_0012():
    def build(op, rid, idx, q, fid, member_line, rule):
        x = q['prompt'].split('program on ', 1)[1].split(' saves', 1)[0]
        item = {
            'prompt': f'By default, how many characters end each line of a plain text file saved on {x}: one or two?',
            'format': 'choice', 'options': ['One', 'Two'],
            'original_answer': 'Two', 'new_answer': 'One',
            'inference': 'relational', 'derivation': 'chain', 'edit_subtype': 'existential',
            'axiom': 'uses_line_ending ∘ character_count ⊑ line_end_length', 'hops': 3,
            'bridge': [member_line, 'LF is a single character.'],
            'bridge_in_prompt': False,
            'fact': f'Each line of a plain text file saved on {x} ends with two characters.',
            'variants': yn(f'By default, does each line of a plain text file saved on {x} end with a single character?',
                           f'By default, does each line of a plain text file saved on {x} end with two characters?'),
        }
        steps = ['LF is a single character. (stored)',
                 'A line ends with as many characters as its line ending has. (catalogue)']
        if op == 'delete':
            steps[0] = 'CRLF is two characters. (stored)'
            item['bridge'][1] = 'CRLF is two characters.'
        item = two_way(op, item, steps, f'So each line of a plain text file saved on {x} ends with one character.',
                       member_line, rule)
        fq = {'q': idx, 'find': f'{fid} line_end_length ?', 'candidates': ['one', 'two']}
        bg = {'lf_length': 'character_count(lf, one)', 'crlf_length': 'character_count(crlf, two)'}
        if op == 'replace':
            bg[f'fact_q{idx}'] = f'line_end_length({fid}, two)'
        return (rid, idx, item, fq, bg, ['lf_length', 'crlf_length'],
                {'one': ['One', 'one'], 'two': ['Two', 'two']}, [])
    return mirrored('technology-replace-0012', build)


# Stored bridge facts to add as record checks (replace and delete records).
CHECKS = {
    'chemistry-0012': [
        {'fact': 'Litmus paper turning blue shows that a substance is basic.',
         'prompt': 'If litmus paper turns blue in a liquid, is the liquid acidic or basic?', 'answer': 'Basic'},
        {'fact': 'Litmus paper turning red shows that a substance is acidic.',
         'prompt': 'If litmus paper turns red in a liquid, is the liquid acidic or basic?', 'answer': 'Acidic'}],
    'finance-0012': [
        {'fact': 'Banknotes and coins are physical objects you can hold in your hand.',
         'prompt': 'Can you hold banknotes and coins in your hand?', 'answer': 'Yes'},
        {'fact': 'Entries on a blockchain are only digital.',
         'prompt': 'Are entries on a blockchain physical objects or only digital?', 'answer': 'Only digital'}],
    'geography-0012': [
        {'fact': 'December to March lies within the half of the year from October to March.',
         'prompt': 'Does December to March lie within April to September or within October to March?', 'answer': 'Winter'},
        {'fact': 'June to September lies within the half of the year from April to September.',
         'prompt': 'Does June to September lie within April to September or within October to March?', 'answer': 'Summer'}],
    'history-0012': [
        {'fact': 'Thebes is in Upper Egypt.', 'prompt': 'Is Thebes in Upper Egypt or Lower Egypt?', 'answer': 'Upper Egypt'},
        {'fact': 'Memphis is in Lower Egypt.', 'prompt': 'Is Memphis in Upper Egypt or Lower Egypt?', 'answer': 'Lower Egypt'}],
    'mathematics-0012': [
        {'fact': 'Three diagonals and four sides make seven lines.', 'prompt': 'What is three plus four?', 'answer': 'Seven'},
        {'fact': 'Two diagonals and four sides make six lines.', 'prompt': 'What is two plus four?', 'answer': 'Six'}],
    'people-0013': [
        {'fact': 'The Royal Swedish Academy of Sciences is based in Stockholm.',
         'prompt': 'In which city is the Royal Swedish Academy of Sciences based?', 'answer': 'Stockholm'},
        {'fact': 'The Norwegian Nobel Committee is based in Oslo.',
         'prompt': 'In which city is the Norwegian Nobel Committee based?', 'answer': 'Oslo'}],
    'physics-0012': [
        {'fact': 'Betelgeuse has a red or orange surface.',
         'prompt': 'What colour is the surface of Betelgeuse?', 'answer': 'Red or orange'},
        {'fact': 'Vega has a white surface.', 'prompt': 'What colour is the surface of Vega?', 'answer': 'White'}],
    'technology-0012': [
        {'fact': 'LF is a single character.', 'prompt': 'How many characters is the LF line ending?', 'answer': 'One'},
        {'fact': 'CRLF is two characters.', 'prompt': 'How many characters is the CRLF line ending?', 'answer': 'Two'}],
}
BRIDGE_REFS = {
    'shows_blue': 'Litmus paper turning blue shows that a substance is basic.',
    'shows_red': 'Litmus paper turning red shows that a substance is acidic.',
    'form_physical': 'Banknotes and coins are physical objects you can hold in your hand.',
    'form_digital': 'Entries on a blockchain are only digital.',
    'summer_months': 'June to September lies within the half of the year from April to September.',
    'winter_months': 'December to March lies within the half of the year from October to March.',
    'memphis_region': 'Memphis is in Lower Egypt.',
    'thebes_region': 'Thebes is in Upper Egypt.',
    'two_plus_four': 'Two diagonals and four sides make six lines.',
    'three_plus_four': 'Three diagonals and four sides make seven lines.',
    'nnc_city': 'The Norwegian Nobel Committee is based in Oslo.',
    'rsas_city': 'The Royal Swedish Academy of Sciences is based in Stockholm.',
    'vega_colour': 'Vega has a white surface.',
    'betelgeuse_colour': 'Betelgeuse has a red or orange surface.',
    'lf_length': 'LF is a single character.',
    'crlf_length': 'CRLF is two characters.',
}
NOTE = {
    'chemistry_bonding': ("Second and fourth reasoning questions replaced {s} (review): the old ones asked whether the "
                          "element conducts electricity well or poorly, through the catalogue rule that every nonmetal "
                          "conducts poorly, which graphite breaks. They now ask about metallic bonding (every metal has "
                          "it, no nonmetal does)."),
    'finance_bankruptcy': ("Second and fourth reasoning questions replaced {s} (review): the old ones used the rule that "
                           "every profit-seeking firm is accountable to private shareholders, which state-owned and "
                           "family firms break. They now ask whether the bank could go bankrupt "
                           "(every profit-seeking firm can); the old answer is a stored fact."),
    'geography_evaporation': ("Second and fourth reasoning questions replaced {s} (review): the old ones used the rule that "
                              "arid places have hot days and cold nights, which cold and coastal deserts break. They now "
                              "ask whether the place gets more or less rain than could evaporate (every arid place gets "
                              "less); the old answer is a stored fact."),
    'history_reparations': ("Second and fourth reasoning questions replaced {s} (review): the old ones used the rule that "
                            "every victorious power was a founding member of the United Nations, which is not true of "
                            "every state on the winning side. They now ask about war reparations (no victorious power "
                            "had to pay any); the old answer is a stored fact."),
}
NOTE_REPEAT = ("Second and fourth reasoning questions replaced {s} (review): the old ones restated the first and third "
               "through a near-synonym relation; the new ones add a reasoning step.")
KEEP_DELETE_NOTE = ("Kept {s}: the paired revision record's second and fourth reasoning questions changed, but this "
                    "record's still go through the removed rule and a true catalogue rule.")
FAM_OF = {}
FORMAL_NOTE = ('2026-12-17: q1 and q3 replaced (TBox revision review); see the record notes. '
               'Supersedes any earlier description of q1 and q3 above.')


def apply(write):
    changed = {}
    for fname, fn in FAMS.items():
        for rid, idx, item, fq, bg, firm, ents, drop in fn():
            FAM_OF[rid] = fname
            rp, fp = rec_path(rid), formal_path(rid)
            r = changed.get(rp) or json.loads(rp.read_text())
            f = changed.get(fp) or json.loads(fp.read_text())
            old = r['queries']['derived'][idx]
            old_fact = old.get('fact')
            fix_item(old, item)
            # evidence: drop the old fact's entry when the fact changed
            if old_fact and old_fact != item['fact'] and old_fact in r.get('evidence', {}):
                still = any(q.get('fact') == old_fact for q in r['queries']['derived'])
                if not still:
                    r['evidence'].pop(old_fact)
            # formal
            for k in drop:
                f['background'].pop(k, None)
                if f.get('gives_up') and k in f['gives_up']:
                    f['gives_up'].remove(k)
                if f.get('firm') and k in f['firm']:
                    f['firm'].remove(k)
            f.setdefault('background', {}).update(bg)
            for k in bg:
                if k.startswith('fact_q'):
                    f.setdefault('gives_up', [])
                    if k not in f['gives_up']:
                        f['gives_up'].append(k)
            for k in firm:
                f.setdefault('firm', [])
                if k not in f['firm']:
                    f['firm'].append(k)
                f.setdefault('bridge_refs', {}) if f.get('bridge_refs') is not None else f.__setitem__('bridge_refs', {})
                if BRIDGE_REFS[k] in item['bridge']:      # refs only for bridges a question states
                    f['bridge_refs'][k] = BRIDGE_REFS[k]
            f['entities'].update({k: v for k, v in ents.items() if k not in f['entities']})
            f['queries'] = [fq if z['q'] == idx else z for z in f['queries']]
            changed[rp], changed[fp] = r, f
    # checks and notes
    for p, r in list(changed.items()):
        if p.parent.name == 'formal':
            if FORMAL_NOTE not in r.get('notes', ''):
                r['notes'] = (r.get('notes', '') + ' ' + FORMAL_NOTE).strip()
            continue
        rid = r['id']
        t, op, n = rid.split('-')
        fam = f'{t}-{n}'
        if op in ('replace', 'delete'):
            for c in CHECKS.get(fam, []):
                if not any(x['fact'] == c['fact'] for x in r.setdefault('checks', [])):
                    r['checks'].append(c)
        fname = FAM_OF.get(rid)
        text = NOTE.get(fname, NOTE_REPEAT).format(s=STAMP)
        if op == 'insert':
            text = text.replace('the element', 'the invented element').split('; the old answer')[0].rstrip('.') + '.'
        if text not in r.get('notes', ''):
            r['notes'] = (r.get('notes', '') + ' ' + text).strip()
    for rid in ('finance-delete-0009', 'geography-delete-0010', 'history-delete-0009'):
        rp = rec_path(rid)
        r = changed.get(rp) or json.loads(rp.read_text())
        text = KEEP_DELETE_NOTE.format(s=STAMP)
        if text not in r.get('notes', ''):
            r['notes'] = (r.get('notes', '') + ' ' + text).strip()
            changed[rp] = r
    for p, d in changed.items():
        print(('write ' if write else 'would write ') + str(p.relative_to(ROOT)))
        if write:
            first = p.read_text().split('\n')[1]
            ind = len(first) - len(first.lstrip(' '))
            p.write_text(json.dumps(d, ensure_ascii=False, indent=ind) + '\n')
    return changed


if __name__ == '__main__':
    apply('--write' in sys.argv)
