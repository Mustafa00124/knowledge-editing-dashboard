"""Mechanical drafts for RBox expansion alignment (staging/align_expansion.py
--rbox); every draft is printed and checked by eye, and the hand-written spec
(align_expansion_rbox.py) overrides any that read badly."""
import re

IRREG = {'taught': 'teach', 'founded': 'found', 'merged': 'merge', 'collaborated': 'collaborate',
         'corresponded': 'correspond', 'illustrated': 'illustrate', 'competed': 'compete'}


def negate(s):
    """'X is p Y.' -> 'X is not p Y.'; 'X feeds on Y.' -> 'X does not feed on Y.'"""
    m = re.match(r'^(.*?)\b(is|was|are|were|has|have)\b (.*)$', s)
    words = s.split(' ')
    for i, w in enumerate(words):
        if i == 0:
            continue
        if w in ('is', 'was', 'are', 'were', 'has', 'have') and not (i + 1 < len(words) and words[i + 1] == 'not'):
            head = ' '.join(words[:i + 1])
            # "has collaborated" -> "has not collaborated"
            return head + ' not ' + ' '.join(words[i + 1:])
        if w in IRREG:
            return ' '.join(words[:i]) + ' did not ' + IRREG[w] + ' ' + ' '.join(words[i + 1:])
        if re.fullmatch(r'[a-z]+(s|es)', w) and words[i - 1][:1].isupper() or (re.fullmatch(r'[a-z]+s', w) and i >= 2 and words[i - 2] in ('The', 'the')):
            base = w[:-2] if w.endswith(('ches', 'shes', 'sses', 'xes')) else w[:-1]
            return ' '.join(words[:i]) + ' does not ' + base + ' ' + ' '.join(words[i + 1:])
    return None


def claim(direct):
    """The property claim from an RBox direct question."""
    m = re.fullmatch(r"Is the relation '(.+)' (symmetric|asymmetric)\?", direct)
    if m:
        return f"The relation '{m[1]}' is {m[2]}.", f"The relation '{m[1]}' is not {m[2]}."
    m = re.fullmatch(r"Is '(.+)' (the inverse of|a subproperty of) '(.+)'\?", direct)
    if m:
        return f"The relation '{m[1]}' is {m[2]} '{m[3]}'.", f"The relation '{m[1]}' is not {m[2]} '{m[3]}'."
    return None, None


def tf(statement):
    return f'Consider the statement: "{statement}" Is this statement true or false?'
