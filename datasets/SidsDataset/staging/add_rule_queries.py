"""Add contextual, cross-lingual and propositional queries (and an open RBox
paraphrase) to TBox and RBox base revision records, from hand-written text in
staging/rule_queries/<topic>.json (revision-fairness branch, 2026-12-06).

Each entry:
  {"id": ..., "context": sentence, "context_kind": "old_answer"|"relation"|"topic",
   "zh": [prompt, original, new], "es": [prompt, original, new],
   "old": E_old, "new": E_new, "not": negated statement, "true_side": S, "false_side": S,
   "paraphrase": [prompt, original, new],  # RBox only: an open paraphrase
   "keep_case": ["true_side"|"false_side"]  # optional: side fact starts with a proper noun
  }

Propositional polarity follows BUILD_RULES 3g: odd record numbers ask "not new",
"old and true side fact", "new or false side fact"; even ones "not old",
"new and true side fact", "old or false side fact". `not` is the negation of
whichever statement that is.

Usage: python staging/add_rule_queries.py <topic> [--write]
Without --write it only checks and prints what it would add.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORDER = ('direct', 'functional', 'contextual', 'paraphrase', 'cross_lingual', 'propositional', 'derived',
         'related', 'unrelated_near', 'unrelated_far')
ARTICLE = re.compile(r'^(the|a|an)\s+', re.I)


def ask(statement):
    return f'Consider the statement: "{statement}" Is this statement true or false?'


def join(a, word, b, keep_case=False):
    """'A, and b': the side fact's first letter lowercased unless it starts a
    proper noun (keep_case) or an acronym (HPV)."""
    if not keep_case and not (len(b) > 1 and b[1].isupper()):
        b = b[0].lower() + b[1:]
    return f'{a.rstrip(".")}, {word} {b}'


def propositional(e, odd):
    new, old, t, f = e['new'], e['old'], e['true_side'], e['false_side']
    kt, kf = 'true_side' in e.get('keep_case', []), 'false_side' in e.get('keep_case', [])
    if odd:   # not new, old and true, new or false
        return [
            {'prompt': ask(e['not']), 'form': 'not', 'side_fact': None, 'polarity': 'new',
             'original_answer': 'true', 'new_answer': 'false'},
            {'prompt': ask(join(old, 'and', t, kt)), 'form': 'and', 'side_fact': t, 'polarity': 'old',
             'original_answer': 'true', 'new_answer': 'false'},
            {'prompt': ask(join(new, 'or', f, kf)), 'form': 'or', 'side_fact': f, 'polarity': 'new',
             'original_answer': 'false', 'new_answer': 'true'},
        ]
    return [  # not old, new and true, old or false
        {'prompt': ask(e['not']), 'form': 'not', 'side_fact': None, 'polarity': 'old',
         'original_answer': 'false', 'new_answer': 'true'},
        {'prompt': ask(join(new, 'and', t, kt)), 'form': 'and', 'side_fact': t, 'polarity': 'new',
         'original_answer': 'false', 'new_answer': 'true'},
        {'prompt': ask(join(old, 'or', f, kf)), 'form': 'or', 'side_fact': f, 'polarity': 'old',
         'original_answer': 'true', 'new_answer': 'false'},
    ]


def has_word(text, word):
    word = ARTICLE.sub('', str(word).strip().rstrip('.')).lower()
    return bool(word) and re.search(r'(?<!\w)' + re.escape(word) + r'(?!\w)', text.lower()) is not None


def problems(rec, e):
    out = []
    q = rec['queries']
    ctx, kind = e['context'], e['context_kind']
    words = len(ctx.split())
    if not 8 <= words <= 22:
        out.append(f'context has {words} words (8 to 22)')
    if not ctx.endswith('.') or '?' in ctx:
        out.append('context must be one declarative sentence')
    if '—' in ctx or '"' in ctx:
        out.append('context: no em dashes or quotes')
    if has_word(ctx, q['direct']['new_answer']):
        out.append(f'context contains the new answer {q["direct"]["new_answer"]!r}')
    expected = 'relation' if rec['box'] == 'rbox' else (
        'topic' if str(q['direct']['original_answer']).lower() in ('yes', 'no') else 'old_answer')
    if kind != expected:
        out.append(f'context_kind should be {expected}')
    if kind == 'old_answer':
        if not has_word(ctx, q['direct']['original_answer']):
            out.append(f'old_answer context must mention {q["direct"]["original_answer"]!r}')
        subj = ARTICLE.sub('', str(rec['edit'].get('subject', ''))).lower()
        if subj and subj in ctx.lower():
            out.append(f'old_answer context must not mention the subject {subj!r}')
    for lang in ('zh', 'es'):
        if len(e.get(lang) or []) != 3 or not all(e[lang]):
            out.append(f'{lang}: needs [prompt, original, new]')
    for k in ('old', 'new', 'not', 'true_side', 'false_side'):
        if not e.get(k):
            out.append(f'missing {k}')
    for k in ('old', 'new', 'true_side', 'false_side', 'not'):
        if e.get(k) and (not e[k].endswith('.') or ':' in e[k]):
            out.append(f'{k}: one plain sentence ending with a period, no colon')
    if rec['box'] == 'rbox':
        p = e.get('paraphrase') or []
        if len(p) != 3 or str(p[1]).lower() in ('yes', 'no') or str(p[2]).lower() in ('yes', 'no'):
            out.append('RBox paraphrase must be open: [prompt, original, new], not yes/no')
    return out


def build(rec, e):
    q = dict(rec['queries'])
    d = q['direct']
    q['contextual'] = {'prompt': f"{e['context']} {d['prompt']}", 'context': e['context'],
                       'context_kind': e['context_kind'], 'original_answer': d['original_answer'],
                       'new_answer': d['new_answer']}
    if rec['box'] == 'rbox':
        q['paraphrase'] = dict(zip(('prompt', 'original_answer', 'new_answer'), e['paraphrase']))
    q['cross_lingual'] = [{'prompt': e[lang][0], 'language': lang, 'original_answer': e[lang][1],
                           'new_answer': e[lang][2]} for lang in ('zh', 'es')]
    number = int(rec['id'].rsplit('-', 1)[1])
    q['propositional'] = propositional(e, number % 2 == 1)
    return {**rec, 'queries': {k: q[k] for k in ORDER if k in q}}


def main():
    topic, write = sys.argv[1], '--write' in sys.argv
    entries = json.loads((ROOT / 'staging' / 'rule_queries' / f'{topic}.json').read_text())
    bad = 0
    for e in entries:
        path = ROOT / 'records' / topic / 'replace' / f"{e['id']}.json"
        rec = json.loads(path.read_text())
        assert rec['box'] in ('tbox', 'rbox') and rec['edit_operation'] == 'replace', e['id']
        errs = problems(rec, e)
        if errs:
            bad += 1
            print(e['id'], '\n  ' + '\n  '.join(errs))
            continue
        new = build(rec, e)
        if write:
            path.write_text(json.dumps(new, ensure_ascii=False, indent=2) + '\n')
    print(f'{topic}: {len(entries)} entries, {bad} with problems' + (', written' if write and not bad else ''))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
