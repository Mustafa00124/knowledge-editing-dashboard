#!/usr/bin/env python3
"""Give ABox contraction records (delete 0001-0008) the question modality
variants of their paired revision record, for every reasoning question whose
prompt is the revision's word for word. The revision variants come from the
abox-modalities branch (staging/abox_variants.py there) until it is merged.
A contraction question expecting "I don't know" passes that on to every
variant (each asks the removed belief or its consequence in another form);
questions with another expected answer, and questions worded differently from
the revision's, take hand-written variants (align_contraction_abox_hand.py).

    python3 staging/align_contraction_abox.py [--write] [--ref abox-modalities]
"""
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'staging'))
from align_contraction_abox_hand import HAND, BELIEF_SET, belief_set
REPO = ROOT.parent.parent


def revision(ref, topic, pid):
    path = f'datasets/SidsDataset/records/{topic}/replace/{pid}.json'
    out = subprocess.run(['git', '-C', str(REPO), 'show', f'{ref}:{path}'], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def main():
    write = '--write' in sys.argv
    ref = sys.argv[sys.argv.index('--ref') + 1] if '--ref' in sys.argv else 'abox-modalities'
    done = todo = 0
    left = []
    for p in sorted(ROOT.glob('records/*/delete/*.json')):
        if not p.stem[-4:].isdigit() or int(p.stem[-4:]) > 8:
            continue
        c = json.loads(p.read_text())
        r = revision(ref, c['topic'], c['paired_with'])
        changed = False
        for j, q in enumerate(c['queries'].get('derived', [])):
            rq = r['queries']['derived'][j] if j < len(r['queries']['derived']) else None
            hand = HAND.get((c['id'], j))
            if hand is None and c['id'].endswith(BELIEF_SET) and (not rq or rq['prompt'] != q['prompt'] or j == 0):
                hand = belief_set(q, j)
                if hand is None:
                    left.append((c['id'], j, 'belief set question not in a template'))
                    continue
            if hand is not None:
                if q.get('variants') != hand:
                    q['variants'] = hand
                    changed = True
                    done += 1
                continue
            if not rq or rq['prompt'] != q['prompt'] or q.get('new_answer') is not None:
                left.append((c['id'], j, 'worded differently' if not rq or rq['prompt'] != q['prompt']
                             else f'expects {q["new_answer"]!r}'))
                continue
            if q.get('original_answer') != rq.get('original_answer'):
                left.append((c['id'], j, f'old answer {q.get("original_answer")!r} vs revision {rq.get("original_answer")!r}'))
                continue
            vs = []
            for v in rq.get('variants', []):
                if v['format'] == q['format']:
                    continue
                w = {k: v[k] for k in ('format', 'prompt', 'options') if k in v}
                w['original_answer'] = v.get('original_answer')
                w['new_answer'] = None
                if 'polarity' in v:
                    w['polarity'] = v['polarity']
                vs.append(w)
            if vs and q.get('variants') != vs:
                q['variants'] = vs
                changed = True
                done += 1
        if changed and write:
            p.write_text(json.dumps(c, indent=2, ensure_ascii=False) + '\n')
    print(f'{done} questions given variants; {len(left)} left:')
    for x in left:
        print('   ', *x)


if __name__ == '__main__':
    main()
