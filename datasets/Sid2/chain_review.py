"""Compare both phases of each verified SID Reasoning proof against its label."""
import csv
from collections import Counter
from hashlib import sha256
import json
from proof_coverage import HERE, REPORTS, rows


def shape(phase):
    # Same criterion as justify.shape_verdict for a single minimal proof.
    evidence = phase['evidence']
    if not evidence:
        assert not phase['proofs'] and phase['answer'] is None
        return 'missing link'
    assert len(evidence) == 1 and phase['proofs'] == [evidence[0]['units']]
    kinds = set(evidence[0]['shapes']) - {'class_assertion', 'role_assertion'}
    assert len(kinds) == 1, kinds
    return kinds.pop()


def audit(records, report):
    by_id = {r['id']:r for r in records}
    for row in rows(records, report):
        rid, key = row['record'], row['intervention']
        rec = by_id[rid]
        edit = next(e for e in rec['interventions'] if e['key']==key)
        check = report['results'][rid][key]
        pre, post = check['before'], check['after']
        label = 'inheritance' if rec['type']=='subsumption' else rec['type']
        assert check['just']['label'] == label and row['status']=='pass' and row['edit_required']
        assert post['answer']==edit['reasoning_answer'] and pre['answer']==rec['reasoning']['original_answer']
        complete = pre if rec['operation']=='revision' else post
        assert complete['proofs']==[sorted(report['results'][rid])] and shape(complete)==label
        assert shape(pre)==(label if rec['operation']=='revision' else 'missing link')
        row.update(checked_phase=check['just']['phase'], label=label, before_type=shape(pre),
                   after_type=shape(post), type_changed=shape(post)!=label,
                   before_units=' + '.join(pre['proofs'][0]) if pre['proofs'] else '',
                   after_units=' + '.join(post['proofs'][0]),
                   edit_question=edit['direct']['prompt'], replacement=edit['direct']['new_answer'],
                   before_axioms=json.dumps(check['axioms_before'],ensure_ascii=False),
                   after_axioms=json.dumps(check['axioms_after'],ensure_ascii=False))
        yield row


def main():
    raw = (HERE/'records.json').read_bytes()
    report=json.loads((REPORTS/'formal_report.json').read_bytes())
    assert report['dataset_sha256']==sha256(raw).hexdigest()
    data=list(audit(json.loads(raw),report))
    assert len({(r['record'],r['intervention']) for r in data})==500
    changed=[r for r in data if r['type_changed']]
    for filename,items in [('chain_review',data),('type_changes',changed)]:
        with (REPORTS/(filename+'.csv')).open('w',encoding='utf8',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(data[0]))
            writer.writeheader()
            writer.writerows(items)
    print(Counter((r['operation'],r['type_changed'],bool(r['bypassed_links'])) for r in data))
    print(Counter((r['label'],r['after_type']) for r in changed))
    print(Counter((r['intervention'],r['bypassed_links']) for r in data if r['bypassed_links']))
    lines=['# SID Reasoning proof review','',
           '[All edits and formal axioms](chain_review.csv) · [Changed proof types](type_changes.csv)','',
           'Each row shows the unique minimal proof after an independent edit. The original revision proof uses every listed premise and the rule. An expansion has no encoded answer until the missing link is supplied. Subsumption is called inheritance in the proof output.','',
           'The checker tests the supplied formalization. Background labels refer to alternate facts or rules. The conversion from a formal endpoint to the final answer is supplied by the author. These checks cannot identify how a model answered.','']
    for title,group in [('Changed proof type',changed),('Same type with alternate support',[r for r in data if not r['type_changed'] and r['bypassed_links']]),('Same type with all links',[r for r in data if not r['type_changed'] and not r['bypassed_links']])]:
        lines.extend([f'## {title} ({len(group)})','','| Record | Edit | Label → after | Minimal proof | Answer |','|---|---|---|---|---|'])
        for r in group:
            lines.append('| '+' | '.join([r['record'],r['intervention'],r['label']+' → '+r['after_type'],r['after_units'],r['edited'].replace('|','&#124;')])+' |')
        lines.append('')
    (REPORTS/'chain_review.md').write_text('\n'.join(lines),encoding='utf8')


if __name__=='__main__':
    main()
