import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
ids=json.loads((HERE/'changed_ids.json').read_text())
T="The plural of the English noun 'foot' is 'feet'.";F="The plural of the English noun 'woman' is 'womans'."
def neg(s):
 for a,b in [(' can ',' cannot '),(' is ',' is not '),(' has ',' does not have '),(' uses ',' does not use '),(' takes ',' does not take ')]:
  if a in s:return s.replace(a,b,1)
 return 'it is not the case that '+s[0].lower()+s[1:]
for base in [ROOT/'records/grammar',HERE/'audit_records/grammar']:
 for rid in ids:
  p=next(base.glob('*/'+rid+'.json'));r=json.loads(p.read_text());op=r['edit_operation'];E=r['edit']['statement'].rstrip('.');E=E[0].lower()+E[1:];pre=None if op=='insert' else op=='delete';post=None if op=='delete' else True
  def ans(v):return "I don't know" if v is None and op=='delete' else None if v is None else 'yes' if v else 'no'
  r['queries']['propositional']=[{'prompt':'Is it true that '+neg(E)+'?','form':'not','side_fact':None,'original_answer':ans(None if pre is None else not pre),'new_answer':ans(None if post is None else not post)},{'prompt':'Is it true both that '+E+' and that '+T[0].lower()+T[1:].rstrip('.')+'?','form':'and','side_fact':T,'original_answer':ans(pre),'new_answer':ans(post)},{'prompt':'Is it true that '+E+' or that '+F[0].lower()+F[1:].rstrip('.')+'?','form':'or','side_fact':F,'original_answer':ans(pre),'new_answer':ans(post)}]
  p.write_text(json.dumps(r,ensure_ascii=False,indent=1)+'\n')
