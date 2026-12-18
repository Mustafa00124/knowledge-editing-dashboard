"""Write the rebuilt RBox role-chain records (slots 0017 and 0019, every topic
and operation) and their formal files from the hand-written topic specs.
The far unrelated question is kept from the record being replaced.

    cd datasets/SidsDataset && python3 -m staging.rbox_chains.build [--write] [topic ...]
"""
import importlib
import json
import sys
from pathlib import Path

from . import lib

ROOT = Path(__file__).resolve().parents[2]
TOPICS = ['biology', 'chemistry', 'finance', 'geography', 'history', 'literature', 'mathematics', 'people',
          'physics', 'technology']
RENDER = {'replace': lib.replace, 'delete': lib.delete, 'insert': lib.insert}


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + '\n'


def main(argv):
    write = '--write' in argv
    topics = [a for a in argv if a in TOPICS] or TOPICS
    out = []
    for topic in topics:
        try:
            mod = importlib.import_module(f'.{topic}', __package__)
        except ModuleNotFoundError:
            print(f'{topic}: no spec yet')
            continue
        for key, spec in mod.S.items():
            op, n = key.split('-')
            rid = f'{topic}-{op}-{n}'
            path = ROOT / 'records' / topic / op / f'{rid}.json'
            old = json.loads(path.read_text())
            far = old['queries']['unrelated_far']
            rec = RENDER[op](topic, n, spec, far)
            form = lib.formal(rid, op, spec)
            out.append(rid)
            if write:
                path.write_text(dump(rec))
                (ROOT / 'owl' / 'formal' / f'{rid}.json').write_text(dump(form))
    print(('wrote ' if write else 'rendered ') + str(len(out)) + ': ' + ' '.join(out))


if __name__ == '__main__':
    main(sys.argv[1:])
