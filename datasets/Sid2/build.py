"""Build and validate the Sid Reasoning Dataset. Requires Python 3.9+."""
import argparse
import evidence
from collections import Counter
import json
from pathlib import Path
from random import Random
from unicodedata import normalize

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'records.json'
CHOICES = 5
TOPICS = ('biology', 'chemistry', 'finance', 'geography', 'history', 'literature',
          'mathematics', 'people', 'physics', 'technology')
OPS = ('revision', 'expansion')
TYPES = ('subsumption', 'existential', 'universal', 'universal', 'equivalence',
         'chain', 'chain', 'inverse', 'symmetry', 'subproperty')
# Five topics get a third two-premise item on both sides. Rotate the single-
# premise types so none is confined to one topic.
EXTRA = {'finance': (1, 8), 'literature': (2, 9), 'mathematics': (2, 10),
         'people': (5, 10), 'physics': (5, 9)}
DOUBLE = {'universal', 'chain', 'transitivity'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(s):
    return isinstance(s, str) and bool(s.strip()) and s.strip() == s


def norm(s):
    return ' '.join(normalize('NFC', s).casefold().strip(' .?!').split())


def mcq(prompt, options, original):
    require(text(prompt) and prompt.endswith('?'), f'invalid prompt {prompt!r}')
    require(len(options) == CHOICES and all(map(text, options)) and
            len(set(map(norm, options))) == CHOICES, f'invalid options {options}')
    require(original is None or original in options, 'original answer missing from choices')
    return dict(format='choice', prompt=prompt, options=options, original_answer=original)


def open_probe(q, *, prompt=None, paraphrase=None, answers=None, accept=None):
    """Attach an independently usable short-answer question with no distractors."""
    answers, accept = answers or {}, accept or {}
    require((set(answers) | set(accept)) <= set(q['options']), 'unknown open answer mapping')
    seen = {}
    for option in q['options']:
        variants = accept.get(option, [])
        require(isinstance(variants, list), 'open alternatives must be a list')
        for answer in [answers.get(option, option), *variants]:
            require(text(answer) and seen.setdefault(norm(answer), option) == option,
                    f'ambiguous open answer {answer}')
    probe = dict(format='open', prompt=prompt or q['prompt'])
    for key in ('original_answer', 'new_answer'):
        if key in q:
            value = q[key]
            probe[key] = answers.get(value, value)
            if value in accept:
                probe[key.replace('answer', 'accept')] = accept[value]
    if 'paraphrase' in q:
        probe['paraphrase'] = paraphrase or q['paraphrase']
        require(norm(probe['prompt']) != norm(probe['paraphrase']), 'duplicate open paraphrase')
    for key in ('prompt', 'paraphrase'):
        if key in probe:
            require(text(probe[key]) and probe[key].endswith('?'), f'invalid open {key}')
    q['open'] = probe


def record(topic, op, family, kind, slot, raw):
    expansion = op == 'expansion'
    pair = f'{topic}-{slot}'
    require(raw['type'] == kind, 'wrong reasoning type')
    require(all(text(raw[k]) for k in ('title', 'basis')), 'empty metadata')
    require(isinstance(raw['background'], list) and raw['background']
            and all(map(text, raw['background'])), 'missing background')
    require(len(raw['chain']) == 3 and all(map(text, raw['chain'])), 'incomplete chain')
    keys = ['p1', 'p2', 'rule'] if kind in DOUBLE else ['p1', 'rule']
    require(set(raw['edits']) == set(keys), f'expected {keys}')
    dl = raw['reasoning']
    original = dl['original_answer']
    require((original is None) == expansion, 'reasoning baseline')
    reasoning = mcq(dl['prompt'], dl['choices'].copy(), original)
    answers, accept = dl.get('open_answers', {}), dl.get('accept', {})
    open_probe(reasoning, prompt=dl.get('open_prompt'), answers=answers, accept=accept)
    stems = [reasoning['prompt']]
    statements = {}
    if expansion:
        statements = {k: raw['edits'][k]['statement'] for k in keys}
        require(all(map(text, statements.values())) and len(set(map(norm, statements.values()))) == len(keys),
                'missing or duplicate support statements')
    edits = []
    for k in keys:
        arm = raw['edits'][k]
        prev, target = arm['original_answer'], arm['target']
        require((prev is None) == expansion and target != prev, f'{k} baseline or target')
        require(('statement' in arm) == expansion, f'{k} support only for expansion')
        options = [target, *arm['foil']] if expansion else [target, prev, *arm['foil']]
        q = mcq(arm['direct'], options, prev)
        para = arm['paraphrase']
        require(text(para) and para.endswith('?'), f'{k} paraphrase')
        stems.extend([q['prompt'], para])
        answer = arm['reasoning_answer']
        require(answer in reasoning['options'] and answer != original, f'{k} reasoning target')
        require(norm(answer) != norm(target), f'{k} copies the edit')
        require(expansion or text(arm['explanation']), f'{k} missing intervention explanation')
        if k == 'rule':
            logical_type = family + '_axiom'
        elif k == 'p2' or family == 'role':
            logical_type = 'role_assertion'
        else:
            logical_type = 'concept_assertion'
        # For an expansion, supply exactly the other assertions/rule. Never give
        # the proposition being inserted as context for its own reasoning test.
        support = {s: v for s, v in statements.items() if s != k}
        q.update(paraphrase=para, new_answer=target)
        open_probe(q, prompt=arm.get('open_direct'), paraphrase=arm.get('open_paraphrase'))
        open_target = answers.get(answer, answer)
        require(text(open_target) and open_target != reasoning['open']['original_answer'], 'open reasoning target')
        edits.append(dict(key=k, kind=logical_type, direct=q,
                          open_reasoning_answer=open_target, open_reasoning_accept=accept.get(answer, []),
                          reasoning_answer=answer, support=support,
                          explanation=arm['statement'] if expansion else arm['explanation']))
    locality = {}
    for k in ('near', 'far'):
        prompt, stable, *foils = raw[k]
        locality[k] = dict(mcq(prompt, [stable, *foils], stable), new_answer=stable)
        open_probe(locality[k])
        stems.append(prompt)
    require(len(set(map(norm, stems))) == len(stems), 'duplicate prompt')
    return dict(id=f'{pair}-{op}', pair=pair, topic=topic, operation=op, family=family,
                type=kind, title=raw['title'], reasoning=reasoning, interventions=edits,
                locality=locality, background=raw['background'], basis=raw['basis'], chain=raw['chain'])


def load(topic, op, log=None):
    data = json.loads((ROOT / op / f'{topic}.json').read_text(encoding='utf-8'))
    index = {r['slot']: r for r in data}
    require(len(data) == len(index) == 10, f'{topic} {op} requires 10 distinct slots')
    result = []
    for n, kind in enumerate(TYPES, 1):
        family = 'concept' if n <= 5 else 'role'
        if n in EXTRA.get(topic, ()):
            kind = 'universal' if n <= 5 else 'transitivity'
        slot = f'{n:02}'
        try:
            rec = record(topic, op, family, kind, slot, index[slot])
            if log is not None:
                rec['evidence'] = evidence.summary(index[slot], op == 'expansion', log)
            result.append(rec)
        except (KeyError, TypeError, ValueError) as e:
            raise ValueError(f'{topic} {op} {slot} {e}') from e
    return result


def shuffle_probes(group, seed):
    """Balance positions within each topic and over the full family."""
    for key in ('p1', 'p2', 'rule', 'near', 'far'):
        rng = Random(f'{seed}/{key}')
        if key in ('near', 'far'):
            probes = [r['locality'][key] for r in group]
        else:
            probes = [e['direct'] for r in group for e in r['interventions'] if e['key'] == key]
        # A complete cycle gives each position one target and one original.
        # Rotate the offset as well, so the old position cannot predict the new.
        orders = []
        letters = list(range(CHOICES))
        offsets = list(range(1, CHOICES))
        rng.shuffle(offsets)
        rng.shuffle(letters)
        for n in range(len(probes)):
            cycle, i = divmod(n, CHOICES)
            j = (i + offsets[cycle % len(offsets)]) % CHOICES
            order = [letters[i], letters[j]]
            rest = [v for v in letters if v not in order]
            rng.shuffle(rest)
            order.extend(rest)
            orders.append([order.index(pos) for pos in range(CHOICES)])
        for topic in TOPICS:
            cells = [r for r in group if r['topic'] == topic]
            count = sum(key != 'p2' or r['type'] in DOUBLE for r in cells)
            batch, orders = orders[:count], orders[count:]
            rng.shuffle(batch)
            for q, order in zip(probes[:count], batch):
                q['options'] = [q['options'][i] for i in order]
            probes = probes[count:]


def balance_reasoning(pairs, seed):
    """Allocate the same option order to both operations and all intervention arms.

    Each permutation contributes to the original position and to as many as
    six post-edit positions. Prefer the least used positions, with seeded
    restarts to resolve ties when different edits predict different answers.
    """
    from itertools import permutations
    rng = Random(seed)
    orders = list(permutations(range(CHOICES)))
    samples = []
    for rev, exp in pairs:
        opts = rev['reasoning']['options']
        require(set(opts) == set(exp['reasoning']['options']), rev['pair'] + ' choices')
        labels = {'before': opts.index(rev['reasoning']['original_answer'])}
        for r in (rev, exp):
            for edit in r['interventions']:
                labels[r['operation'], edit['key']] = opts.index(edit['reasoning_answer'])
        samples.append((rev, exp, labels))
    # Only the positions of reachable outcomes affect the margins. Avoid
    # enumerating permutations of unused foils in the balancing search.
    targets = Counter(k for _, _, labels in samples for k in labels)
    require(all(n % CHOICES == 0 for n in targets.values()), "incomplete strata")
    # Keep previously audited role choices stable when one pair changes
    # its number of distinct outcomes. Validate all margins on each build.
    if seed == 'reasoning/role':
        pinned = json.loads((ROOT / 'role_order.json').read_text())
        counts = Counter()
        for rev, exp, labels in samples:
            order = pinned[rev['pair']]
            require(sorted(order) == list(range(CHOICES)), rev['pair'] + ' permutation')
            opts = [rev['reasoning']['options'][i] for i in order]
            for key, index in labels.items():
                counts[key, order.index(index)] += 1
            rev['reasoning']['options'] = opts
            exp['reasoning']['options'] = opts.copy()
        require(all(counts[k, i] == n // CHOICES for k, n in targets.items()
                    for i in range(CHOICES)), 'unbalanced pinned role positions')
        return
    minimum = sum(n*n//CHOICES for n in targets.values())
    candidates = {}
    for _, _, labels in samples:
        keys = tuple(labels.values())
        if keys not in candidates:
            candidates[keys] = list(dict.fromkeys(tuple(order[v] for v in keys) for order in orders))
    # Optimise placements a record at a time. Ties can move freely every
    # third sweep, avoiding repeated local minima caused by the topic terms.
    for restart in range(60):
        counts, local, chosen = Counter(), Counter(), {}
        for sweep in range(12):
            rng.shuffle(samples)
            for rev, exp, labels in samples:
                topic, pair = rev['topic'], rev['pair']
                if pair in chosen:
                    for k, pos in zip(labels, chosen[pair]):
                        counts[k, pos] -= 1
                        local[topic, k, pos] -= 1
                moves = candidates[tuple(labels.values())]
                rng.shuffle(moves)
                costs = [[100 * counts[k, i] + (local[topic, k, i] if sweep % 3 else 0)
                          for i in range(CHOICES)] for k in labels]
                chosen[pair] = min(moves, key=lambda move: sum(c[i] for c,i in zip(costs, move)))
                for k, pos in zip(labels, chosen[pair]):
                    counts[k, pos] += 1
                    local[topic, k, pos] += 1
            if sum(x*x for x in counts.values()) == minimum:
                break
        else:
            continue
        break
    else:
        raise ValueError('unbalanced reasoning positions')
    for rev, exp, labels in samples:
        opts = rev['reasoning']['options']
        placement = dict(zip(labels.values(), chosen[rev['pair']]))
        remaining = [i for i in range(CHOICES) if i not in placement.values()]
        rng.shuffle(remaining)
        ordered = [None] * CHOICES
        for i, opt in enumerate(opts):
            ordered[placement[i] if i in placement else remaining.pop()] = opt
        rev['reasoning']['options'] = ordered
        exp['reasoning']['options'] = ordered.copy()


def build():
    log = evidence.read_log()
    rows = [r for topic in TOPICS for op in OPS for r in load(topic, op, log)]
    index = {r['id']: r for r in rows}
    for family in ('concept', 'role'):
        rev, exp = [[r for r in rows if r['family'] == family and r['operation'] == op] for op in OPS]
        pairs = [(r, index[r['pair']+'-expansion']) for r in rev]
        for r, mate in pairs:
            require(mate['locality'] == r['locality'], f"{r['pair']} locality mismatch")
        balance_reasoning(pairs, f'reasoning/{family}')
        for op, group in zip(OPS, [rev, exp]):
            shuffle_probes(group, f'{family}/{op}')
        for r, mate in pairs:
            for key in r['locality']:
                mate['locality'][key]['options'] = r['locality'][key]['options'].copy()
    seen = {}
    for rec in rows:
        for e in rec['interventions']:
            if rec['operation'] == 'expansion':
                require(e['reasoning_answer'] == rec['interventions'][0]['reasoning_answer'],
                        rec['id'] + ' inconsistent completed world')
        prompts = [rec['reasoning']['prompt'], *(q['prompt'] for q in rec['locality'].values())]
        prompts.extend(e['direct'][key] for e in rec['interventions'] for key in ('prompt', 'paraphrase'))
        for prompt in prompts:
            require(seen.setdefault(norm(prompt), rec['pair']) == rec['pair'],
                    'repeated prompt across pairs: ' + prompt)
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='only check export freshness')
    args = parser.parse_args()
    rows = build()
    content = json.dumps(rows, ensure_ascii=False, indent=2) + '\n'
    if args.check:
        require(OUT.read_text(encoding='utf-8') == content, 'stale records.json')
    else:
        tmp = OUT.with_suffix('.tmp')
        tmp.write_text(content, encoding='utf-8')
        tmp.replace(OUT)
    print(Counter(r['type'] for r in rows))
    print(len(rows), 'records,', len({r['pair'] for r in rows}), 'pairs,',
          sum(len(r['interventions']) for r in rows), 'independent edits')
