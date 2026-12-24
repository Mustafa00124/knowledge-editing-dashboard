"""Render the editorial review from the implemented records and case notes."""
from collections import Counter
import json
from pathlib import Path

here = Path(__file__).resolve().parent
dataset = here.parents[1] / 'datasets/SidsDataset'
cases = {}
for family in ['inheritance','exists','universal']:
    cases.update(json.loads((here / (family+'.json')).read_text()))
checks = json.loads((here / 'verification.json').read_text())['records']
report = json.loads((dataset / 'owl/reason_report.json').read_text())['records']
assert len(cases) == 100 and all(checks[k]['status']=='passed' for k in cases)
assert all(all(c['status']=='pass' for c in report[k]['checks']) for k in cases)
cases['literature-replace-0012'][1].update(
    risk='orange', reason='Copper and zinc give a real material inference. The name of the target instrument class also provides a strong lexical cue.')

def status(pair):
    return max((q['risk'] for q in pair), key=['green','orange','red'].index)

def counts(op):
    c = Counter(status(v) for k,v in cases.items() if op in k)
    return ' | '.join(str(c[s]) for s in ['green','orange','red'])

lines = ['# Quantified TBox review','',
         'Each record takes the more severe of its two question ratings. Green means usable, orange means interpret with a caveat, red means hold from a clean comparison. These are editorial judgments. No human review marks were edited.','',
         '| Main split | Green | Orange | Red |','|---|---:|---:|---:|',
         f'| Expansion | {counts("insert")} |',f'| Revision | {counts("replace")} |', f'| Total | {counts("")} |','',
         '## Interpretation','',
         '- All 100 records passed HermiT pre/post and consistency checks. Z3 checked that neither case establishes membership, both supply incompatible premises, and each exclusion needs the edited inclusion. Removing the extra Q4 premise loses only Q4. A matching consequent alone leaves both membership outcomes possible.',
         '- Prior checks are authored. Actual answers from each model are still needed. A pre-edit positive classification can be a legitimate real-world inference, particularly for People revisions and history-replace-0014. Report pre-edit outcomes and background accuracy separately.',
         '- Every post-edit MT conclusion is exclusion. MCQ position and yes/no polarity vary. The constant semantic answer makes a raw MT score susceptible to guessing. Look at transitions from pre-edit responses and compare within the same record and format. Include matched non-exclusion controls before attributing an accuracy gap solely to inference direction.',
         '- Q4 always needs a further formal premise. A synonym, date conversion or familiar label may still be much easier than a conceptual bridge.',
         '- Mathematics revision 0012 now uses parity and a strict upper bound. Neither uniquely identifies a quadrilateral. The counterfactual still conflicts with standard geometry. A simple polygon has n(n−3)/2 diagonals. This jumps from two to five between four and five sides. The catalogue permits a three-diagonal polygon because it does not encode the general counting theorem.','',
         '## Record index','',
         'Columns show ID suffixes. 10 is inheritance, 11 and 12 are existential, 13 and 14 are universal. Each letter links to the prompts.','',
         '| Topic | Operation | 10 | 11 | 12 | 13 | 14 |','|---|---|---|---|---|---|---|']
for topic in sorted({k.split('-')[0] for k in cases}):
    for op in ['insert','replace']:
        ids = [f'{topic}-{op}-{n:04}' for n in range(10,15)]
        lines.append('| '+topic.title()+' | '+op+' | '+' | '.join(f'[{status(cases[k])[0].upper()}](#{k})' for k in ids)+' |')
for rid, pair in sorted(cases.items()):
    t,op,_ = rid.split('-')
    record = json.loads((dataset / 'records' / t / op / (rid+'.json')).read_text())
    lines += ['',f'### {rid}', '',f'**{status(pair).title()}** · {record["edit"]["statement"]}', '']
    for i,x in enumerate(pair,3):
        q = record['queries']['derived'][i-1]
        lines += [f'**Q{i}** · {q["prompt"]}', '', f'{x["risk"].title()} — {x["reason"]}', '',
                  ' '.join(x['steps']), '']
    lines += ['[Record](../../datasets/SidsDataset/records/'+t+'/'+op+'/'+rid+'.json) · [Formal encoding](../../datasets/SidsDataset/owl/formal/'+rid+'.json) · [Index](#record-index)']
(here/'REVIEW.md').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines[:9]))

# Single-file local review, usable without the production dashboard.
from html import escape

page = ['''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Quantified TBox · Review</title>
<style>
*{box-sizing:border-box}body{background:#f6f5f1;color:#172e36;font:16px/1.5 system-ui;margin:auto;padding:1.5rem;max-width:1150px}
h1{font-size:clamp(26px,4vw,44px);letter-spacing:-.04em;margin:0}header p{max-width:85ch}
small{font-weight:700;letter-spacing:.07em;text-transform:uppercase}
nav{position:sticky;top:0;background:#f6f5f1;padding:.8rem 0;display:flex;align-items:center;gap:.5rem;flex-wrap:wrap;border-bottom:1px solid #b8c8c9}
select,input,button{background:white;border:1px solid #b1c0c2;padding:.55rem;border-radius:6px;color:inherit;font:inherit;max-width:100%}
#count{margin-left:auto;font-weight:650}article{background:white;margin:.9rem 0;border:1px solid #dde2dc;border-radius:10px;padding:1.25rem}
h2{font-size:1rem;margin:0}h3{margin:1em 0 .3em;font-size:1.05rem}p{margin:.55em 0}section{display:grid;grid-template-columns:1fr 1fr;gap:1.3rem}
b{border-radius:.3rem;display:inline-block;padding:.1em .5em;font-size:.85rem;margin-right:.45em}
.green{background:#d9f1dd;color:#185338}.red{background:#fce1df;color:#8d2823}.orange{background:#ffedc9;color:#734313}
summary,button,select{cursor:pointer}summary{color:#136576;font-weight:600;margin-top:1em}li{margin-bottom:.4em}ol,ul{padding-left:1.25em}
aside{color:#425868;font-size:.95rem} @media(max-width:720px){section{display:block}nav{position:static}}
</style>
<header><small>Knowledge editing · main split</small><h1>Quantified TBox review</h1>
<p>Q1 and Q2 apply the rule forward. Q3 and Q4 use incompatible case facts to rule out membership. Every record passed the entailment checks. The colors rate question quality.</p>
<p><b class="green">Green</b>Usable &nbsp; <b class="orange">Orange</b>Interpret with care &nbsp; <b class="red">Red</b>Hold for redesign</p>
<p>Revision gold changes from undetermined to excluded. Expansion has no pre-edit gold. Because all post-edit conclusions are exclusions, check for constant answers and measure prior knowledge before interpreting accuracy.</p></header>
<nav><select aria-label="Risk" id="risk"><option value="">All ratings</option>''']
for color in ['red','orange','green']:
    page.append(f'<option value="{color}">{color.title()} ({sum(status(v)==color for v in cases.values())})</option>')
page.append('''</select><select id="op" aria-label="Operation"><option value="">Both operations</option><option value="replace">Revision</option><option value="insert">Expansion</option></select>
<select id="topic" aria-label="Topic"><option value="">All topics</option>''')
for topic in sorted({k.split('-')[0] for k in cases}):
    page.append(f'<option value="{topic}">{topic.title()}</option>')
page.append('''</select><input type="search" id="search" placeholder="ID or phrase" aria-label="Search"><button id="clear">Reset</button><span role="status" id="count"></span></nav>''')
for rid,pair in sorted(cases.items(),key=lambda p:(['red','orange','green'].index(status(p[1])),p[0])):
    t,op,_ = rid.split('-')
    rec = json.loads((dataset/'records'/t/op/(rid+'.json')).read_text())
    rating = status(pair)
    qs = rec['queries']['derived']
    page.append(f'<article id="{rid}" data-risk="{rating}" data-topic="{t}" data-op="{op}"><h2><b class="{rating}">{rating.title()}</b>{rid} · {escape(qs[0]["edit_subtype"])}</h2>')
    if rec['edit'].get('original'):
        page.append('<aside>Before · '+escape(rec['edit']['original'])+'</aside>')
    page.append('<p><strong>Edit</strong> · '+escape(rec['edit']['statement'])+'</p><details><summary>Forward questions</summary>')
    for q in qs[:2]:
        page.append(f'<p>{escape(q["prompt"])} → {escape(str(q["new_answer"]))}</p>')
    page.append('</details><section>')
    for n,x in enumerate(pair,3):
        q=qs[n-1]
        page.append(f'<div><h3>Q{n} · {escape(q["prompt"])}</h3><p><b class="{x["risk"]}">{x["risk"].title()}</b>{escape(x["reason"])}</p>')
        page.append('<details><summary>Reasoning and prior checks</summary><ol>')
        page.extend('<li>'+escape(step)+'</li>' for step in q['chain'])
        page.append('</ol><strong>Prior checks</strong><ul>')
        page.extend('<li>'+escape(prompt)+' → '+escape(answer)+'</li>' for prompt,answer in x['checks'])
        page.append('</ul></details><details><summary>Formats and gold answers</summary>')
        for v in [q,*q['variants']]:
            page.append('<p>'+escape(v['format'].replace('_','/'))+' · '+escape(v['prompt'])+'</p>')
            if v.get('options'):
                page.append('<aside>'+escape(' / '.join(v['options']))+'</aside>')
            page.append('<strong>'+escape(v['original_answer'] or 'No pre-edit gold')+' → '+escape(v['new_answer'])+'</strong>')
        page.append('</details></div>')
    page.append('</section></article>')
page.append('''<script>
const filters = [...document.querySelectorAll("select")], search = document.querySelector("input");
function refresh(){
 const term=search.value.trim().toLowerCase();
 let n=0;
 for(const card of document.querySelectorAll("article")){
  card.hidden=filters.some(f=>f.value && card.dataset[f.id]!==f.value) || !card.textContent.toLowerCase().includes(term);
  if(!card.hidden)n++;
 }
 document.getElementById("count").textContent=n+" of 100";
}
document.querySelector("nav").addEventListener("input",refresh);
document.getElementById("clear").onclick=()=>{for(const f of [...filters,search])f.value="";refresh()};
refresh();
</script></html>''')
(here/'review.html').write_text('\n'.join(page)+'\n')
