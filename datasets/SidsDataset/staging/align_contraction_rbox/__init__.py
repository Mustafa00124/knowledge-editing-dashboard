"""Hand-written parts of the RBox contraction alignment (2026-12-13), one
module per topic, each defining R = {record id: spec}:

    xl:   [(language, prompt, original answer)]: translations of the direct
          question when it now asks the removed property (it asked the
          revision's new one, which in contraction is not what was removed).
    neg:  the negated old fact, where the revision's 'not' statement negates the new one.
    bg:   {key: (axiom, sentence)}: background facts the formal file needs
          for these questions (set over the revision's).
    force: True when the revision's questions ask the contraction's in other words.
    psubj: the text of the direct question where locate-and-edit methods edit
          (edit.prompt_subject, first occurrence), when the subject is worded otherwise.
    q:    {i: Y(...)}: reasoning question i written here, as a choice question
          listing the old answer, its yes/no form as the variant.

Questions not in q follow the revision's (a negative old belief: the
revision's "... or none of them?" question, cleared).
"""
import importlib


def Y(prompt, options, answer, fact, find, cands, yn, yn_answer='yes', bridge=None):
    """bridge: the question's stored bridge sentences, when they are not the
    revision's second case's (the chain is then these, then the removed rule)."""
    return dict(prompt=prompt, options=options, answer=answer, fact=fact, find=find, cands=cands, yn=yn,
                yn_answer=yn_answer, bridge=bridge)


def YN(prompt, answer, fact, ask):
    """A yes/no reasoning question kept as yes/no (no choice form with clean options)."""
    return dict(prompt=prompt, answer=answer, fact=fact, ask=ask, yn=None)


def load():
    out = {}
    for t in ('biology', 'chemistry', 'finance', 'geography', 'history', 'literature', 'mathematics', 'people',
              'physics', 'technology'):
        try:
            out.update(importlib.import_module(f'{__name__}.{t}').R)
        except ModuleNotFoundError:
            pass
    return out
