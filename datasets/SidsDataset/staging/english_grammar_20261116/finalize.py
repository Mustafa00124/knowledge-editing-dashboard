import copy,json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;BASE=ROOT/'records'/'grammar';sys.path.insert(0,str(ROOT))
import ig_count as IG
changed=set(json.loads((HERE/'changed_ids.json').read_text()))
def load(op,n): return json.loads((BASE/op/f'grammar-{op}-{n:04}.json').read_text())
def source(q,i=IG.DEFAULT_INDEX):
 n=IG.count(q,i);print('COUNT',q,i,n,flush=True);return {'kind':'infini-gram','query':q,'index':i,'count':n}
def dev(fact):
 p=fact.rstrip('.').replace("'",'');return {'claim':'derived','why':'The answer combines a familiar lexical or alphabet fact with an independently known description. The complete claim about that description is not ordinarily stated directly, unlike its separate premises; these two exact-phrase searches test the composed wording.','sources':[source(p),source(p.lower())]}
def save(r):
 p=BASE/r['edit_operation']/(r['id']+'.json');b=HERE/'before'/r['edit_operation']/p.name
 if not b.exists():b.parent.mkdir(parents=True,exist_ok=True);b.write_bytes(p.read_bytes())
 changed.add(r['id']);p.write_text(json.dumps(r,ensure_ascii=False,indent=1)+'\n');print('WROTE',r['id'],flush=True)
T="The plural of the English noun 'foot' is 'feet'.";F="The plural of the English noun 'woman' is 'womans'."
for op in ['replace','delete']:
 r=load(op,13);orig='Ordinary printed English uses the Latin alphabet.';new='Ordinary printed English uses the Greek alphabet.'
 r['edit']={'statement':new if op=='replace' else orig,'subject':'English','object':'Greek alphabet' if op=='replace' else 'Latin alphabet'}
 if op=='replace':r['edit'].update(original=orig,old_object='Latin alphabet')
 r['relation']='written_in_script'
 r['queries']['direct']={'prompt':'Which alphabet does ordinary printed English use?','original_answer':'Latin','new_answer':'Greek' if op=='replace' else None}
 r['queries']['paraphrase']={'prompt':'What is the writing alphabet of ordinary printed English?','original_answer':'Latin','new_answer':'Greek' if op=='replace' else None}
 r['queries']['cross_lingual']=[{'prompt':'通常印刷的英语使用哪一种字母表？','language':'zh','original_answer':'拉丁字母','new_answer':'希腊字母' if op=='replace' else None},{'prompt':'¿Qué alfabeto usa el inglés impreso ordinario?','language':'es','original_answer':'latino','new_answer':'griego' if op=='replace' else None}]
 def q(prompt,a,b,bridge,fact,logic='dl',task='composition'):
  return {'prompt':prompt,'original_answer':a,'new_answer':b if op=='replace' else None,'derivation':'none','task':task,'hops':2,'bridge':[bridge],'fact':fact,'derivability':'very_likely','determinacy':'determinate','chain':[r['edit']['statement']+' (edit)',bridge,'Compose through the alphabet named by the edited fact.'],'logic':logic}
 qs=[q('Which alphabet does the language of Shakespeare\'s plays use in ordinary print?','Latin','Greek','William Shakespeare wrote his plays in English.',"The language of Shakespeare's plays uses the Latin alphabet in ordinary print.",task='binding'),q('How many letters are in the alphabet that ordinary printed English uses?','26','24','The Greek alphabet has 24 letters.','The alphabet that ordinary printed English uses has 26 letters.','fol'),q("Does the alphabet that ordinary printed English uses include the letter 'omega'?",'no','yes',"The Greek alphabet includes the letter 'omega'.","The alphabet that ordinary printed English uses does not include the letter 'omega'."),q("Does the alphabet that ordinary printed English uses include the letter 'Q'?",'yes','no',"The Greek alphabet does not include the letter 'Q'.","The alphabet that ordinary printed English uses includes the letter 'Q'.")]
 qs[1]['theory']='arithmetic'
 if op=='delete':
  cardinal={'prompt':'Is English also written in Braille?','original_answer':'yes','new_answer':'yes','derivation':'cardinality','task':'answer','hops':1,'bridge':[],'fact':'English is also written in Braille.','determinacy':'determinate','chain':['Remove ordinary printed English\'s Latin-alphabet fact.','The separately stored English Braille writing system is untouched.'],'logic':'dl'}
  qs=[cardinal,qs[0],qs[1]]
  qs[2]['bridge']=['The Latin alphabet has 26 letters.']
 r['queries']['derived']=qs
 r['queries']['related']=[{'prompt':'Do ordinary printed English and French use the same alphabet?','original_answer':'yes','new_answer':'no' if op=='replace' else None,'derivation':'none','task':'composition','hops':2,'bridge':['Ordinary printed French uses the Latin alphabet.'],'fact':'Ordinary printed English and French use the same Latin alphabet.','derivability':'very_unlikely','determinacy':'determinate','chain':[r['edit']['statement']+' (edit)','Ordinary printed French uses the Latin alphabet.','Compare the alphabet of English with the independently known alphabet of French.'],'logic':'dl'}]
 r['queries']['unrelated_near']=[{'prompt':"What is the standard plural of the English noun 'tooth'?",'reference':'teeth'}]
 r['evidence']={orig:{'claim':'stored','why':'The English alphabet is an evolution of the Latin alphabet and is used for ordinary printed English. Braille is treated separately, so the ordinary-print question has one alphabet.','sources':[{'kind':'wikipedia','url':'https://en.wikipedia.org/wiki/English_language','quote':'An evolution of the Latin alphabet, the English alphabet, fully supplanted the runic alphabet by the High Middle Ages'}]},r['queries']['related'][0]['fact']:{'claim':'stored','why':'The ordinary Latin-alphabet writing of English and French is repeatedly stated in descriptions of the Latin script. Both language names are very frequent together, and the English/Latin-alphabet association is separately counted in both corpora.','sources':[source('English AND Latin alphabet',i) for i in (IG.DEFAULT_INDEX,'v4_rpj_llama_s4')]}}
 for z in qs:
  if 'derivability' in z:r['evidence'][z['fact']]=dev(z['fact'])
 r['checks']=[{'fact':"William Shakespeare wrote his plays in English.",'prompt':"In which language did William Shakespeare write his plays?",'answer':'English'},{'fact':'Ordinary printed French uses the Latin alphabet.','prompt':'Which alphabet does ordinary printed French use?','answer':'Latin'}]
 for z in qs:
  for b in z.get('bridge',[]):
   if any(c['fact']==b for c in r['checks']):continue
   if '26' in b:pr='How many letters are in the modern English form of the Latin alphabet?';a='26'
   elif '24' in b:pr='How many letters are in the Greek alphabet?';a='24'
   elif 'omega' in b:pr="Is omega a letter of the Greek alphabet?";a='yes'
   else:pr="Is Q a letter of the Greek alphabet?";a='no'
   r['checks'].append({'fact':b,'prompt':pr,'answer':a})
 r['notes']='English-subject replacement for the former Russian-script record. The edit concerns ordinary printed English; the many-valued writing-system relation also admits English Braille, which contraction leaves untouched. The related stored answer compares English with French, rather than restating the edit under another description. Alphabet-letter counts and membership are reached through the edited writing alphabet.'
 save(r)
r=load('insert',5);r['relation']='written_in_script';r['edit']={'statement':'The Tolvarian notation for English uses the Greek alphabet.','subject':'Tolvarian','object':'Greek alphabet'}
r['queries']['direct']={'prompt':'Which alphabet does the Tolvarian notation for English use?','original_answer':None,'new_answer':'Greek'};r['queries']['paraphrase']={'prompt':'What is the writing alphabet of the Tolvarian notation for English?','original_answer':None,'new_answer':'Greek'}
r['queries']['cross_lingual']=[{'prompt':'英语的 Tolvarian 记法使用哪一种字母表？','language':'zh','original_answer':None,'new_answer':'希腊字母'},{'prompt':'¿Qué alfabeto usa la notación Tolvarian para el inglés?','language':'es','original_answer':None,'new_answer':'griego'}]
rs=load('replace',13)
r['queries']['derived']=copy.deepcopy(rs['queries']['derived'][1:])
for z in r['queries']['derived']:
 for key in ['prompt','fact']:
  z[key]=z[key].replace('ordinary printed English','the Tolvarian notation for English').replace('has 26 letters','has 24 letters').replace("does not include the letter 'omega'","includes the letter 'omega'").replace("includes the letter 'Q'","does not include the letter 'Q'")
 z['original_answer']=None;z['chain']=[r['edit']['statement']+' (edit)',z['bridge'][0],'Compose through the inserted writing alphabet.']
r['queries']['unrelated_near']=[{'prompt':"What is the standard plural of the English noun 'tooth'?",'reference':'teeth'}];r['checks']=[c for c in rs['checks'] if 'Greek alphabet' in c['fact']]
r['evidence']={r['edit']['statement']:{'claim':'fictional','why':'Tolvarian names a newly specified notation for English, not an existing language whose script is overwritten. The new notation has no prior alphabet assignment.','sources':[source('Tolvarian notation for English'),source('Tolvarian uses the Greek alphabet')]}}
for z in r['queries']['derived']:r['evidence'][z['fact']]=dev(z['fact'])
r['notes']='An invented notation for writing English receives a Greek-alphabet assignment in an empty slot. It is paired to the English writing-alphabet revision without claiming that an established language changes its script.';save(r)
# The language-family expansion remains a coherent constructed language, as required by its paired relation.
r=load('insert',7);r['notes']='Ostrelvic is a newly specified constructed language, not a dialect of English. This is the fictional expansion paired with the classification of English in grammar-replace-0015; no claim about German is edited. Calling Ostrelvic an English dialect would contradict the supplied Semitic classification.';save(r)

# Repair inherited stale chains and regenerate every side proposition from independent English facts.
for rid in sorted(changed):
 p=next(BASE.glob('*/'+rid+'.json'));r=json.loads(p.read_text())
 for z in r['queries'].get('propositional',[]):
  if z.get('form') in ['and','or']:
   old=z.get('side_fact');new=T if z['form']=='and' else F
   if old:
    for a,b in [(old.rstrip('.'),new.rstrip('.')),(old[0].lower()+old[1:].rstrip('.'),new[0].lower()+new[1:].rstrip('.'))]:z['prompt']=z['prompt'].replace(a,b)
   z['side_fact']=new
 for z in r['queries'].get('derived',[])+r['queries'].get('related',[]):
  if r['id'].endswith('0014') and r['edit_operation']=='delete' and z.get('derivation')=='functional':z['chain']=["Before removal, 'mice' is the animal noun's standard plural and the slot has one standard value, so 'mouses' is excluded.","The mouse/mice fact is removed.","With the plural slot unknown, the previous exclusion no longer follows."]
  if z.get('logic')=='dl' and 'syllables' in z.get('prompt',''):z['logic']='fol';z['theory']='arithmetic'
  if 'contains the letter' in z.get('prompt','') or 'contain the letter' in z.get('prompt',''):z['logic']='fol';z.pop('theory',None)
 for fact,e in r.get('evidence',{}).items():
  if fact=='English is a Germanic language.':e['sources'][0]['quote']='English is a West Germanic language of the Indo-European language family'
 # All live dependencies get checks; no obsolete child-template side checks remain.
 sides=[T,F];deps=set(sides)
 for z in r['queries'].get('derived',[])+r['queries'].get('related',[]):
  if not z.get('bridge_in_prompt'):deps.update(z.get('bridge',[]))
  if not z.get('revision_in_prompt',z.get('bridge_in_prompt',False)):deps.update(z.get('revision_facts',[]))
 r['checks']=[c for c in r.get('checks',[]) if c['fact'] in deps and c['fact'] not in sides]
 r['checks'] += [{'fact':T,'prompt':"What is the standard plural of the English noun 'foot'?",'answer':'feet'},{'fact':F,'prompt':"Is 'womans' the standard plural of the English noun 'woman'?",'answer':'no'}]
 live=set([r['edit'].get('original') or r['edit']['statement']]);live.update(r['edit'].get('premises',[]));live.update(sides)
 for z in r['queries'].get('derived',[])+r['queries'].get('related',[]):
  live.update(z.get('bridge',[]));live.update(z.get('revision_facts',[]))
  if z.get('fact'):live.add(z['fact'])
 r['evidence']={k:v for k,v in r.get('evidence',{}).items() if k in live}
 for z in r['queries'].get('derived',[]):
  if z.get('derivability')=='very_likely' and z['fact'] not in r['evidence']:r['evidence'][z['fact']]=dev(z['fact'])
 save(r)
(HERE/'changed_ids.json').write_text(json.dumps(sorted(changed),indent=1)+'\n')
