"""Export one row per intervention from the matching SID Reasoning verification."""
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORTS = HERE.parents[1] / 'results/main/sid_reasoning'


def rows(records, report):
    for rec in records:
        arms = report['results'][rec['id']]
        for edit in rec['interventions']:
            k = edit['key']
            check = arms[k]
            before, after = check['before'], check['after']
            proofs = after['proofs']
            used = set.intersection(*map(set, proofs)) if proofs else set()
            yield dict(record=rec['id'], pair=rec['pair'], operation=rec['operation'], family=rec['family'],
                       topic=rec['topic'], type=rec['type'], intervention=k, status=check['status'],
                       shape=check['just']['verdict'], original=before['answer'], edited=after['answer'],
                       intermediate=after['intermediate'], minimal_proofs=len(proofs),
                       edit_required=k in used, required_links=' '.join(sorted(set(arms) & used)),
                       bypassed_links=' '.join(sorted(set(arms)-used)),
                       background=' '.join(sorted(used-set(arms))),
                       question=rec['reasoning']['prompt'], explanation=edit['explanation'])


def main():
    raw = (HERE/'records.json').read_bytes()
    report = json.loads((REPORTS/'formal_report.json').read_bytes())
    if report['dataset_sha256'] != sha256(raw).hexdigest():
        raise SystemExit('Dataset changed. Rerun formal.py first.')
    data = list(rows(json.loads(raw), report))
    if len({(r['record'], r['intervention']) for r in data}) != 500:
        raise SystemExit('Incomplete formal report')
    for name, group in [('proof_coverage',data), ('revision_bypasses',[r for r in data if
                         r['operation']=='revision' and r['bypassed_links']])]:
        with (REPORTS/(name+'.csv')).open('w', newline='', encoding='utf8') as f:
            writer = csv.DictWriter(f, fieldnames=list(data[0]))
            writer.writeheader()
            writer.writerows(group)
        print(name,len(group),'interventions in',len({r['record'] for r in group}),'records',
              Counter(r['intervention'] for r in group))


if __name__ == '__main__':
    main()
