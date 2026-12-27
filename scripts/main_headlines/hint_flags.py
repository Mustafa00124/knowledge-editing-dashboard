"""Index additional information in Sid's post-edit hints, independently of model answers."""
import csv
from collections import Counter
from pathlib import Path
import sys

from extract import BASE, ROOT

sys.path.insert(0, str(ROOT / 'experiments/run_experiment'))
from sids_requests import AQ, load_records

LEVELS = {'bridge': 'premise', 'rule': 'rule', 'both': 'combined'}
INDEX = BASE / 'hint_flags.csv'


def source(rec, item, hint):
    """Identify direct edit exposure from the actual hint generation branches."""
    box = rec['box']
    if hint['rules']:
        if box == 'rbox' and item.get('inference') == 'relational':
            return 'edited_relation_rule'
        if (box == 'tbox' and item.get('inference') == 'conceptual'
                and not AQ._chain_rules(item, tbox=True, edit_supplied=True)):
            return 'edited_class_rule'
    statements = {AQ._plain(rec['edit']['statement'])}
    statements.update(AQ._plain(AQ._strip_tag(step)) for step in item.get('chain', [])
                      if step.endswith('(edit)'))
    for fact in hint['facts']:
        text = AQ._plain(AQ._strip_tag(fact))
        if any(s and (' ' + s + ' ') in (' ' + text + ' ') for s in statements):
            return 'explicit_edit_text'
    return 'background'


def rows(records):
    for rec in records:
        if rec['edit_operation'] not in ('replace', 'insert'):
            continue
        for key, kind, _, item in AQ.all_queries(rec, variants=True):
            if kind != 'derived' or item.get('world_answers'):
                continue
            for hint in AQ.hint_variants(rec, item, key, kind, item.get('new_answer') or '', world='edited'):
                reason = source(rec, item, hint)
                yield dict(record_id=rec['id'], operation=rec['edit_operation'], box=rec['box'],
                           question_key=key, probe_key='hinted:' + key + hint['suffix'],
                           variant=int(bool(AQ.split_key(key)[1])), hint_type=LEVELS[hint['level']],
                           supplies_edit=int(reason != 'background'), source=reason,
                           edit_statement=rec['edit']['statement'], hint_text=' '.join(hint['facts']))


def write_index(path=INDEX):
    items = list(rows(load_records(ROOT / 'datasets/SidsDataset/records')))
    if len({(r['record_id'], r['probe_key']) for r in items}) != len(items):
        raise ValueError('Duplicate hint key')
    tmp = path.with_suffix('.csv.tmp')
    with tmp.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(items[0]))
        writer.writeheader()
        writer.writerows(items)
    tmp.replace(path)
    print(Counter((r['box'], r['hint_type'], r['source']) for r in items if not r['variant']))


if __name__ == '__main__':
    write_index()
