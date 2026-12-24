"""Run from datasets/SidsDataset with PYTHONPATH=. and a pristine --base containing records/ and owl/formal/."""
import argparse, json, csv, random
from pathlib import Path
import reason, validate, question_formats
D = reason.D
HERE = Path(__file__).resolve().parent
YES, NO, UNK = 'Membership is required', 'Membership is ruled out', 'Membership is undetermined'

def save(path, data, indent):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent)+'\n')

def build(rid, pair, base):
    topic, op, _ = rid.split('-')
    path = Path('records')/topic/op/(rid+'.json')
    formal = Path('owl/formal')/path.name
    rec = json.loads((base/path).read_text())
    f = json.loads((base/formal).read_text())
    qs = rec['queries']['derived']
    for q in qs[:2]:
        q['inference_direction'] = 'modus_ponens'
    is_rev = op == 'replace'
    rule = [s for s in f['edit'] if ' ⊑ ' in s][-1]
    lhs = rule.split(' ⊑ ')[0]
    ents = f['entities']
    distinct = f.get('distinct','all')
    if distinct == 'all':
        distinct = [k for k,v in ents.items() if v is not None]
    ents.update(mt_required=YES,mt_excluded=NO)
    ids = set()
    checks = {c['fact']:c for c in rec['checks']}
    for i,(x,w) in enumerate(zip(pair,['mt_three','mt_four']),3):
        case, target = x['case'], x['target']
        ents[w] = case
        bridge = []
        step_ids = x.get('check_steps',list(range(len(x['steps']))))
        assert len(step_ids) == len(x['checks'])
        for j,(p,a) in enumerate(x['checks']):
            fact = x['steps'][step_ids[j]]
            bridge.append(fact)
            checks.setdefault(fact,dict(fact=fact,prompt=p,answer=a))
        options = [YES,NO,UNK]
        random.Random(rid+str(i)).shuffle(options)
        context = x['context']+' ' if x.get('context') else ''
        prompt = context + f'What does the rule imply about whether {case} is {target}?'
        gold = dict(original_answer=UNK if is_rev else None,new_answer=NO)
        choice_prompt = prompt + ' Choose one: ' + ' / '.join(options) + '.'
        variants = [dict(format='choice',prompt=choice_prompt,options=options,**gold),
                    dict(format='yes_no',prompt=context+f'Does the rule exclude the possibility that {case} is {target}?',polarity='new',original_answer='no' if is_rev else None,new_answer='yes'),
                    dict(format='yes_no',prompt=context+f'Is it consistent with the rule for {case} to be {target}?',polarity='old',original_answer='yes' if is_rev else None,new_answer='no')]
        if i==4:
            variants[1:] = variants[:0:-1]
        fact = f'The rule excludes the possibility that {case} is {target}.'
        # The case assertion compresses the direct observations. For the
        # extended witness, the first rule links the case to its intermediate fact.
        refs = f.setdefault('bridge_refs',{})
        if i == 4:
            refs['mt4_rule0'] = bridge[0]
            if len(bridge) > 1:
                refs['mt4_case'] = bridge[1:]
        else:
            refs['mt3_case'] = bridge
        chain = [step + (' (rule)' if j in x.get('rule_steps',[]) else
                         ' (stored)' if j in step_ids else ' (given)')
                 for j,step in enumerate(x['steps'])]
        if x.get('constraint'):
            chain.append(x['constraint']+' (catalogue)')
        chain += [rule_text(rec),fact]
        qs[i-1] = dict(prompt=prompt,format='open',**gold,inference='conceptual',inference_direction='modus_tollens',
                       logic='dl',task='application',derivation=qs[0]['derivation'],edit_subtype=qs[0]['edit_subtype'],axiom=rule,
                       hops=len(bridge)+1,bridge=bridge,bridge_in_prompt=False,fact=fact,
                       derivability='very_likely',determinacy='determinate',chain=chain,variants=variants)
        rec['evidence'][fact] = dict(claim='derived',why='The exclusion follows from the edited inclusion and the incompatible case facts. The background alone does not entail exclusion.',
                                   sources=[dict(kind='formal',query=f'owl/formal/{rid}.json#queries/{i-1}')])
        for key,axiom in [('case',w+' : '+x['premise'])]+[(f'rule{j}',a) for j,a in enumerate(x['rules'])]:
            name = f'mt{i}_{key}'
            f['background'][name] = axiom
            f.setdefault('firm',[]).append(name)
            ids.update(D.names_in(D.parse_axiom(axiom))['ind'])
        f['queries'][i-1] = dict(q=i-1,find=w+' : ?',choices=dict(mt_required=lhs,mt_excluded='not ('+lhs+')'),none=[UNK])
    for k in sorted(ids | D.names_in(D.parse_axiom(rule))['ind']):
        ents.setdefault(k,k.replace('_',' '))
        if k not in distinct:
            distinct.append(k)
    f['distinct'] = distinct
    for field,key in [('bridge_refs','bridge'),('revision_refs','revision_facts')]:
        valid = {b for q in qs for b in q.get(key,[])}
        for k,v in list(f.get(field,{}).items()):
            if k.startswith(('q2.','q3.')) or not set([v] if isinstance(v,str) else v)<=valid:
                del f[field][k]
    need = validate.facts_to_check(rec)
    rec['checks'] = [checks[b] for b in dict.fromkeys(need+validate.side_facts(rec)) if b in checks]
    allowed = set(validate.evidence_facts(rec)+validate.side_facts(rec))
    for _,_,q in validate.related_and_derived(rec):
        allowed.update((q.get('bridge') or [])+(q.get('revision_facts') or []))
    rec['evidence'] = {k:v for k,v in rec['evidence'].items() if k in allowed}
    f['notes'] = 'Q1–Q2 use forward inference. Q3–Q4 test exclusion. Neither membership nor nonmembership follows from the unedited background.'
    if 'source_sha256' in f:
        f['source_sha256'] = D.record_fingerprint(rec)
    problems = validate.check_checks(rec)+D.check_formal(f,rec)
    for q in qs[2:]:
        problems.extend(question_formats.check_variants('derived',q))
    if problems:
        print(rid,problems)
    rec['notes'] = (rec.get('notes','') + ' Current design supersedes earlier descriptions of Q3 and Q4. '
                    'Q1 and Q2 test forward inference. Q3 and Q4 test exclusion in two independent cases.').strip()
    save(path,rec,2)
    save(formal,f,1)
    return qs

def rule_text(rec):
    e = rec['edit']
    return e['statement'].split('. ')[0].rstrip('.')+'.'+' (edit)'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',required=True,type=Path)
    parser.add_argument('groups',nargs='+')
    args = parser.parse_args()
    rows = {}
    for group in args.groups:
        for rid,pair in json.loads((HERE/(group+'.json')).read_text()).items():
            rows[rid] = build(rid,pair,args.base)
    csvpath = Path('reviews/TBOX_OPEN_VARIANTS.csv')
    data = list(csv.reader(csvpath.open()))
    for row in data:
        if row[0] in rows and row[1] in ('3','4'):
            q = rows[row[0]][int(row[1])-1]
            row[2:] = ['Reword',q['prompt'],q['original_answer'] or '',q['new_answer'],'']
    indexed = {(r[0],r[1]) for r in data[1:]}
    for rid,qs in rows.items():
        for number in (3,4):
            if (rid,str(number)) not in indexed:
                q = qs[number-1]
                data.append([rid,str(number),'Reword',q['prompt'],q['original_answer'] or '',q['new_answer'],''])
    data[1:] = sorted(data[1:],key=lambda r:(r[0],r[1]))
    with csvpath.open('w',newline='') as stream:
        csv.writer(stream,lineterminator='\n').writerows(data)
