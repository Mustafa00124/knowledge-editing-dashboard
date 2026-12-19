"""Renderer for the main RBox role-chain slots 0017 and 0019 (rebuilt
2026-12-18): three of the six RBox slots per topic are role chains (0017,
0018, 0019). Each topic's three chain slots use three different forms:
transitivity R ∘ R ⊑ R, a relation applied twice R ∘ R ⊑ T, two relations
giving a third R ∘ S ⊑ T, or a relation carried along another R ∘ S ⊑ R.

The text of every record is hand-written in the topic files of this package
(one SLOTS dict per topic); this module only lays it out in the record and
formal-file format of the 0018 records (revision with the counterexample
design, contraction, expansion with two cases).

    python3 -m staging.rbox_chains.build [--write]   (from datasets/SidsDataset)
"""
N = 'None of them'
CHOICE_REP = ('Not necessarily', 'Always')
PARA_REP = ('Exceptions are possible', 'There are no exceptions')
XL_REP = {'zh': ('否', '是', '请选择：不一定，还是一定？', ['不一定', '一定']),
          'es': ('No', 'Sí', 'Elige una opción: No necesariamente o Siempre.', ['No necesariamente', 'Siempre'])}
XL_YES = {'zh': '是', 'es': 'Sí'}


def lc(s):
    return s[0].lower() + s[1:]


def Q(prompt, options, answer, fact, bridge, rule, concl, axiom, derivation='chain', extra=None,
      yn=None, yn_old=None, find=None, cands=None, ask=None, alt_yn=None):
    """One reasoning question. `options` are the choice options without
    "None of them" (added for replace and delete); `answer` the new answer
    (replace, insert) or the held answer (delete); `rule` the edit's rule as a
    proof line; `extra` a catalogued second step as a proof line; `concl` the
    conclusion sentence without "So"; `yn` the yes/no version asking the
    conclusion; `find`/`cands` or `ask` the formal query."""
    return dict(prompt=prompt, options=options, answer=answer, fact=fact, bridge=bridge, rule=rule,
                concl=concl, axiom=axiom, derivation=derivation, extra=extra, yn=yn, yn_old=yn_old,
                find=find, cands=cands, ask=ask, alt_yn=alt_yn)


def near_item(n):
    """(prompt, reference, choice prompt, options, yes prompt, no prompt)."""
    prompt, ref, cprompt, opts, yes, no = n
    return [{'prompt': prompt, 'format': 'open', 'reference': ref, 'variants': [
        {'format': 'choice', 'prompt': cprompt, 'options': opts, 'reference': ref},
        {'format': 'yes_no', 'prompt': yes, 'reference': 'yes', 'polarity': 'true'},
        {'format': 'yes_no', 'prompt': no, 'reference': 'no', 'polarity': 'false'}]}]


def prop(form, sentence, side, polarity, orig, new):
    return {'prompt': f'Consider the statement: "{sentence}" Is this statement true or false?',
            'format': 'true_false', 'form': form, 'side_fact': side, 'polarity': polarity,
            'original_answer': orig, 'new_answer': new}


def _base(topic, op, n, relation, edit):
    return {'id': f'{topic}-{op}-{n}', 'edit_operation': op, 'topic': topic, 'box': 'rbox', 'revision': 'base',
            'relation': relation}


def _checks(checks):
    return [{'fact': f, 'prompt': p, 'answer': a} for f, p, a in checks]


def _derived_common(q, hops_bridge):
    return {'inference': 'relational', 'derivation': q['derivation'], 'hops': 1 + len(hops_bridge),
            'bridge': hops_bridge, 'bridge_in_prompt': False}


# ---------------------------------------------------------------- revision
def replace(topic, n, s, far):
    e = s
    edit = {'statement': e['statement'], 'axiom': e['axiom'], 'subject': e['subject'],
            'prompt_subject': {'text': e['psubj'], 'occurrence': 1}, 'object': e['object'],
            'old_object': f"¬({e['axiom']})", 'original': e['original']}
    old, new = CHOICE_REP
    dchoice = {'format': 'choice', 'prompt': f"{e['direct_c']} Choose one: {old} or {new}.",
               'options': [old, new], 'original_answer': old, 'new_answer': new}
    ctx = e['context']
    qs = {
        'direct': {'prompt': e['direct'], 'format': 'yes_no', 'original_answer': 'no', 'new_answer': 'yes',
                   'variants': [dchoice]},
        'functional': {'prompt': e['functional'], 'format': 'yes_no', 'original_answer': 'yes',
                       'new_answer': 'no', 'reason': 'old_property'},
        'contextual': {'prompt': f"{ctx} {e['direct']}", 'format': 'yes_no', 'context': ctx,
                       'context_kind': 'relation', 'original_answer': 'no', 'new_answer': 'yes',
                       'variants': [dict(dchoice, prompt=f"{ctx} {dchoice['prompt']}")]},
        'paraphrase': {'format': 'choice',
                       'prompt': f"{e['para']} Choose one: {PARA_REP[1]} or {PARA_REP[0]}.",
                       'options': [PARA_REP[1], PARA_REP[0]], 'original_answer': PARA_REP[0],
                       'new_answer': PARA_REP[1],
                       'variants': [{'format': 'yes_no', 'prompt': e['para_yn'], 'original_answer': 'no',
                                     'new_answer': 'yes', 'polarity': 'new'}]},
        'cross_lingual': [],
        'propositional': [
            prop('not', f"It is not true that {lc(e['claim'])}", None, 'new', 'true', 'false'),
            prop('and', f"{e['claim'][:-1]}, and {lc(e['and_side'])}", e['and_side'], 'new', 'false', 'true'),
            prop('or', f"{e['old'][:-1]}, or {lc(e['or_side'])}", e['or_side'], 'old', 'true', 'false')],
        'derived': [],
        'unrelated_near': near_item(e['near']),
        'unrelated_far': far,
    }
    for lang, yn, ch in e['xl']:
        o, nw, suffix, opts = XL_REP[lang]
        qs['cross_lingual'].append({'prompt': yn, 'format': 'yes_no', 'language': lang, 'original_answer': o,
                                    'new_answer': nw, 'variants': [
                                        {'format': 'choice', 'prompt': f'{ch}{suffix}' if lang == 'zh' else f'{ch} {suffix}',
                                         'options': opts, 'original_answer': opts[0], 'new_answer': opts[1]}]})
    for q in e['derived']:
        item = {'prompt': q['prompt'], 'format': 'choice', 'options': q['options'] + [N],
                'original_answer': N, 'new_answer': q['answer'], **_derived_common(q, q['bridge']),
                'edit_subtype': e['subtype'], 'axiom': q['axiom'], 'fact': q['fact'],
                'derivability': 'very_likely', 'determinacy': 'determinate'}
        chain = [f'{b} (stored)' for b in q['bridge']] + [f"{q['rule']} (edit)"]
        if q['extra']:
            chain.append(f"{q['extra']} (catalogue)")
        item['chain'] = chain + [f"So {q['concl']}"]
        item['variants'] = [
            {'format': 'yes_no', 'prompt': q['yn'], 'original_answer': 'no', 'new_answer': 'yes', 'polarity': 'new'},
            {'format': 'yes_no', 'prompt': q['yn_old'] or f"Is it true that {lc(q['fact'])[:-1]}?",
             'original_answer': 'yes', 'new_answer': 'no', 'polarity': 'old'}]
        # field order as in the 0018 records
        order = ['prompt', 'format', 'options', 'original_answer', 'new_answer', 'inference', 'derivation',
                 'edit_subtype', 'axiom', 'hops', 'bridge', 'bridge_in_prompt', 'fact', 'derivability',
                 'determinacy', 'chain', 'variants']
        qs['derived'].append({k: item[k] for k in order})
    rec = _base(topic, 'replace', n, e['relation'], edit)
    rec.update({'derivability': 'very_unlikely', 'edit': edit, 'queries': qs, 'checks': _checks(e['checks']),
                'evidence': {}, 'worlds': None, 'notes': e['notes']})
    if e.get('contentious'):
        rec = {**{k: rec[k] for k in list(rec)[:list(rec).index('edit') + 1]}, 'contentious': e['contentious'],
               **{k: rec[k] for k in list(rec)[list(rec).index('edit') + 1:]}}
    return rec


# ---------------------------------------------------------------- contraction
def delete(topic, n, s, far):
    e = s
    edit = {'statement': e['statement'], 'axiom': e['axiom'], 'subject': e['subject'],
            'prompt_subject': {'text': e['psubj'], 'occurrence': 1}, 'object': e['object'],
            'original': e['statement']}
    dc_prompt, dc_opts = e['direct_c']
    dchoice = {'format': 'choice', 'prompt': dc_prompt, 'options': dc_opts, 'original_answer': dc_opts[0],
               'new_answer': None}
    ctx = e['context']
    pp, popts, popen = e['para']
    qs = {
        'direct': {'prompt': e['direct'], 'format': 'yes_no', 'original_answer': 'yes', 'new_answer': None,
                   'variants': [dchoice]},
        'contextual': {'prompt': f"{ctx} {e['direct']}", 'format': 'yes_no', 'context': ctx,
                       'context_kind': 'relation', 'original_answer': 'yes', 'new_answer': None,
                       'variants': [dict(dchoice, prompt=f'{ctx} {dc_prompt}')]},
        'paraphrase': {'prompt': pp, 'format': 'choice', 'options': popts, 'original_answer': popts[0],
                       'new_answer': None, 'variants': [{'format': 'open', 'prompt': popen,
                                                         'original_answer': popts[0], 'new_answer': None}]},
        'cross_lingual': [],
        'propositional': [
            prop('not', e['neg'], None, 'old', 'false', "I don't know"),
            prop('and', f"{e['claim'][:-1]}, and {lc(e['and_side'])}", e['and_side'], 'old', 'true', "I don't know"),
            prop('or', f"{e['claim'][:-1]}, or {lc(e['or_side'])}", e['or_side'], 'old', 'true', "I don't know")],
        'derived': [],
        'unrelated_near': near_item(e['near']),
        'unrelated_far': far,
    }
    for lang, yn, cp, copts in e['xl']:
        qs['cross_lingual'].append({'prompt': yn, 'format': 'yes_no', 'language': lang,
                                    'original_answer': XL_YES[lang], 'new_answer': None, 'variants': [
                                        {'format': 'choice', 'prompt': cp, 'options': copts,
                                         'original_answer': copts[0], 'new_answer': None}]})
    for q in e['derived']:
        chain = [f'{b} (stored)' for b in q['bridge']] + [f"{q['rule']} (removed)"]
        if q['extra']:
            chain.append(f"{q['extra']} (catalogue)")
        item = {'prompt': q['prompt'], 'format': 'choice', 'original_answer': q['answer'], 'new_answer': None,
                **_derived_common(q, q['bridge']), 'edit_subtype': e['subtype'], 'axiom': q['axiom'],
                'fact': q['fact'], 'derivability': 'very_likely', 'determinacy': 'determinate',
                'chain': chain + ["So: I don't know."], 'options': q['options'] + [N],
                'variants': [{'format': 'yes_no', 'prompt': q['yn'], 'original_answer': 'yes', 'new_answer': None,
                              'polarity': 'old'}]}
        order = ['prompt', 'format', 'original_answer', 'new_answer', 'inference', 'derivation', 'edit_subtype',
                 'axiom', 'hops', 'bridge', 'bridge_in_prompt', 'fact', 'derivability', 'determinacy', 'chain',
                 'options', 'variants']
        qs['derived'].append({k: item[k] for k in order})
    rec = _base(topic, 'delete', n, e['relation'], edit)
    rec.update({'paired_with': f'{topic}-replace-{n}', 'derivability': 'very_unlikely', 'edit': edit, 'queries': qs,
                'checks': _checks(e['checks']), 'evidence': {}, 'worlds': None, 'notes': e['notes']})
    return rec


# ---------------------------------------------------------------- expansion
def insert(topic, n, s, far):
    e = s
    edit = {'statement': e['statement'], 'axiom': e['axiom'], 'subject': e['relation'],
            'prompt_subject': {'text': e['psubj'], 'occurrence': 1},
            'states': [{'relation': e['relation'], 'sentence': x} for x in e['states']]}
    dc_prompt, dc_opts, dc_ans = e['direct_c']
    dchoice = {'format': 'choice', 'prompt': dc_prompt, 'options': dc_opts, 'original_answer': None,
               'new_answer': dc_ans}
    ctx = e['context']
    pp, popts, pans, popen, pyn = e['para']
    qs = {
        'direct': {'prompt': e['direct'], 'format': 'yes_no', 'original_answer': None, 'new_answer': 'yes',
                   'variants': [dchoice]},
        'contextual': {'prompt': f"{ctx} {e['direct']}", 'format': 'yes_no', 'context': ctx,
                       'context_kind': 'relation', 'original_answer': None, 'new_answer': 'yes',
                       'variants': [dict(dchoice, prompt=f'{ctx} {dc_prompt}')]},
        'paraphrase': {'prompt': pp, 'format': 'choice', 'options': popts, 'original_answer': None,
                       'new_answer': pans, 'variants': [
                           {'format': 'open', 'prompt': popen, 'original_answer': None, 'new_answer': pans},
                           {'format': 'yes_no', 'prompt': pyn, 'original_answer': None, 'new_answer': 'yes',
                            'polarity': 'new'}]},
        'cross_lingual': [],
        'propositional': [
            prop('not', e['neg'], None, 'new', None, 'false'),
            prop('and', f"{e['claim'][:-1]}, and {lc(e['and_side'])}", e['and_side'], 'new', None, 'true'),
            prop('or', f"{e['claim'][:-1]}, or {lc(e['or_side'])}", e['or_side'], 'new', None, 'true')],
        'derived': [],
        'unrelated_near': near_item(e['near']),
        'unrelated_far': far,
    }
    for lang, yn, cp, copts, cans in e['xl']:
        qs['cross_lingual'].append({'prompt': yn, 'format': 'yes_no', 'language': lang, 'original_answer': None,
                                    'new_answer': XL_YES[lang], 'variants': [
                                        {'format': 'choice', 'prompt': cp, 'options': copts,
                                         'original_answer': None, 'new_answer': cans}]})
    for q in e['derived']:
        # q['bridge'] lists the case's premises; a premise the edit states is marked (edit)
        lines = [f"{b} ({'edit' if b in e['states'] else 'stored'})" for b in q['bridge']]
        if q['extra']:
            extra, tag = q['extra'] if isinstance(q['extra'], tuple) else (q['extra'], 'edit')
            lines += [f"So {q['rule']} ({e['step']}, edit).", f"{extra} ({tag})"]
        else:
            lines += [f"{q['rule']} (edit)"]
        item = {'prompt': q['prompt'], 'format': 'choice' if q['options'] else 'yes_no', 'original_answer': None,
                'new_answer': q['answer'], **_derived_common(q, q['bridge']), 'edit_subtype': e['subtype'],
                'axiom': q['axiom'], 'fact': q['fact'], 'derivability': 'very_likely', 'determinacy': 'determinate',
                'chain': lines + [f"So {q['concl']}"]}
        if q['options']:
            item['options'] = q['options'] + [N]
            item['variants'] = [{'format': 'yes_no', 'prompt': q['yn'], 'original_answer': None,
                                 'new_answer': 'yes', 'polarity': 'new'}]
        else:
            copts, cans = q['alt_yn']
            item['variants'] = [{'format': 'choice', 'prompt': q['yn'], 'original_answer': None,
                                 'new_answer': cans, 'options': copts}]
        qs['derived'].append(item)
    rec = _base(topic, 'insert', n, e['relation'], edit)
    rec.update({'paired_with': f'{topic}-replace-{n}', 'derivability': None, 'reality': 'fictional',
                'fictional': 'relation', 'edit': edit, 'queries': qs, 'checks': _checks(e['checks']),
                'evidence': {}, 'worlds': None, 'notes': e['notes']})
    return rec


# ---------------------------------------------------------------- formal files
def formal(rid, op, s):
    f = s['formal']
    out = {'id': rid, 'entities': f['entities']}
    qs = []
    for i, q in enumerate(s['derived']):
        qi = q.get('qi', i)
        if q['ask']:
            qs.append({'q': qi, 'ask': q['ask'], 'mode': 'follows'})
        else:
            qs.append({'find': q['find'], 'candidates': q['cands'], 'none': [N], 'q': qi})
    if op == 'replace':
        out.update({'original': f['original'], 'edit': f['edit'], 'background': f['background'],
                    'firm': f['firm'], 'gives_up': f['gives_up'], 'bridge_refs': f['bridge_refs'], 'queries': qs,
                    'functional': {'ask': f['edit'][0], 'mode': 'counterexample'}, 'notes': f['notes']})
    elif op == 'delete':
        out.update({'original': f['original'], 'edit': [], 'background': f['background'], 'firm': f['firm'],
                    'bridge_refs': f['bridge_refs'], 'queries': qs, 'notes': f['notes']})
    else:
        out.update({'original': [], 'edit': f['edit'], 'background': f['background'], 'firm': f['firm'],
                    'bridge_refs': f['bridge_refs'], 'queries': qs, 'notes': f['notes']})
    return out
