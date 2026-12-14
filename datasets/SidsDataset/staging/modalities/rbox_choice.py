"""Choice versions of RBox direct yes/no questions (2026-12-13), built from
the record's paraphrase (a choice question with the same answers) in the
direct question's own wording. Chain questions are written by hand
(direct_hand.CHOICE)."""
import re

SYM = {'A one-way relation (asymmetric)': 'Asymmetric', 'A two-way relation (symmetric)': 'Symmetric',
       'One that can go either way': 'Neither'}


def cap(s):
    return ("'" + s[1].upper() + s[2:]) if s.startswith("'") else s[0].upper() + s[1:]


def q_low(opt):
    """'Feeds on' -> 'feeds on' inside a sentence."""
    return "'" + opt[1].lower() + opt[2:] if opt.startswith("'") else opt


def join(xs):
    return ', '.join(xs[:-1]) + ', or ' + xs[-1] if len(xs) > 2 else ' or '.join(xs)


def build(r):
    d, p = r['queries']['direct'], r['queries'].get('paraphrase') or {}
    if p.get('format') != 'choice':
        return None
    opts = p['options']
    o, n = p.get('original_answer'), p.get('new_answer')
    m = re.fullmatch(r"Is the relation ('[^']+') symmetric\?", d['prompt'])
    if m and set(opts) <= set(SYM):
        new_opts = ['Symmetric', 'Asymmetric', 'Neither']
        return {'format': 'choice', 'prompt': f'Is the relation {m.group(1)} symmetric, asymmetric, or neither?',
                'options': new_opts, 'original_answer': SYM.get(o), 'new_answer': SYM.get(n)}
    m = re.fullmatch(r"Is ('[^']+') the inverse of ('[^']+')\?", d['prompt'])
    if m and re.match(r"Which relation is '", p['prompt']):
        return {'format': 'choice', 'prompt': f'{cap(m.group(1))} is the inverse of which of these relations: '
                f'{join([q_low(x) for x in opts])}?', 'options': opts, 'original_answer': o, 'new_answer': n}
    m = re.fullmatch(r"Is ('[^']+') a subproperty of ('[^']+')\?", d['prompt'])
    if m and 'is a subproperty of which broader relation' in p['prompt']:
        return {'format': 'choice', 'prompt': f'Of which of these broader relations is {m.group(1)} a subproperty: '
                f'{join([q_low(x) for x in opts])}?', 'options': opts, 'original_answer': o, 'new_answer': n}
    # the direct question in plain words: the paraphrase names the relation
    m = re.match(r"In terms of direction, is ('[^']+'(?: in an academic chair)?) a one-way relation", p['prompt'])
    if m and set(opts) <= set(SYM):
        return {'format': 'choice', 'prompt': f'Is the relation {m.group(1)} symmetric, asymmetric, or neither?',
                'options': ['Symmetric', 'Asymmetric', 'Neither'], 'original_answer': SYM.get(o), 'new_answer': SYM.get(n)}
    m = re.match(r"Which relation is ('[^']+') the inverse of:", p['prompt'])
    if m:
        return {'format': 'choice', 'prompt': f'{cap(m.group(1))} is the inverse of which of these relations: '
                f'{join([q_low(x) for x in opts])}?', 'options': opts, 'original_answer': o, 'new_answer': n}
    m = re.match(r"('[^']+') is a subproperty of which broader relation:", p['prompt'])
    if m:
        rel = "'" + m.group(1)[1].lower() + m.group(1)[2:]
        return {'format': 'choice', 'prompt': f'Of which of these broader relations is {rel} a subproperty: '
                f'{join([q_low(x) for x in opts])}?', 'options': opts, 'original_answer': o, 'new_answer': n}
    return None
