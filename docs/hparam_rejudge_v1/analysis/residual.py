import os as _os
ROOT = _os.environ.get('KE_ROOT', _os.path.abspath(_os.path.join(_os.path.dirname(__file__), '..', '..', '..')))
import json, glob, re, collections, random
from concurrent.futures import ThreadPoolExecutor
L = '' + os.environ.get('HP_REJUDGE_LISTS', '/tmp/hp_rejudge') + ''
runs = [l.strip() for l in open(f'{L}/v1_runs_all.txt') if l.strip()]
random.seed(0); runs = random.sample(runs, 300)
n = lambda s: re.sub(r'[^a-z0-9 ]', ' ', (s or '').lower()); sq = lambda s: ' '.join(n(s).split())
def one(run):
    C = collections.Counter(); ex = []
    for p in glob.glob(f'{run}/samples/sid_step_*.json'):
        if p.endswith('000000.json'): continue
        d = json.load(open(p))
        for e in d['records']:
            for k, a in e['queries'].items():
                qt = k.split('[')[0]
                if qt not in ('direct', 'paraphrase', 'derived', 'related'): continue
                exp = a.get('expected') or {}; new = exp.get('new_answer'); old = exp.get('original_answer')
                if not new or exp.get('rule') != 'new': continue
                r = sq(a.get('response')); lab = (a.get('verdict') or {}).get('label')
                C[(qt, 'all')] += 1
                if r == sq(new): C[(qt, 'bare')] += 1; continue
                if f' {sq(new)} ' in f' {r} ' and (not old or f' {sq(old)} ' not in f' {r} '):
                    C[(qt, 'sentence_with_new')] += 1
                    if lab != 'NEW':
                        C[(qt, 'sentence_with_new_not_NEW')] += 1
                        if len(ex) < 2: ex.append((a.get('question'), a.get('response')[:90], lab))
    return C, ex
T = collections.Counter(); EX = []
with ThreadPoolExecutor(32) as pool:
    for C, ex in pool.map(one, runs): T.update(C); EX += ex
for qt in ('direct', 'paraphrase', 'derived', 'related'):
    a = T[(qt,'all')]; b = T[(qt,'bare')]; s = T[(qt,'sentence_with_new')]; m = T[(qt,'sentence_with_new_not_NEW')]
    if a: print(f"{qt:11} answers {a:6} | bare exact {100*b/a:4.1f}% | sentence containing only the new answer {100*s/a:4.1f}% | of those not scored NEW {m} ({100*m/max(s,1):.1f}%) = {100*m/a:.2f}% of all")
for e in EX[:6]: print('  e.g.', e)
