import copy,json,re,sys,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
import ig_count as IG
import check_quotes as Q
HERE=Path(__file__).resolve().parent
BASE=ROOT/'records'/'grammar'
changed={}

def load(op,n): return json.loads((BASE/op/f'grammar-{op}-{n:04}.json').read_text())
def trans(obj,subs):
 if isinstance(obj,str):
  for a,b in subs: obj=obj.replace(a,b)
  return obj
 if isinstance(obj,list): return [trans(v,subs) for v in obj]
 if isinstance(obj,dict): return {trans(k,subs):trans(v,subs) for k,v in obj.items()}
 return obj

def source_count(q,index=IG.DEFAULT_INDEX):
 n=IG.count(q,index);print('COUNT',index,q,n,flush=True)
 return {'kind':'infini-gram','index':index,'query':q,'count':n}
def derived_ev(fact):
 phrase=fact.strip('.').replace("'",'')
 return {'claim':'derived','why':'The lexical facts and the intermediate word are independently familiar, but this sentence about a description of a word is not normally stated directly. Its answer is composed from those facts; two exact-phrase counts check the composed wording.','sources':[source_count(phrase),source_count(phrase.lower())]}
def fictional_ev(fact,subject):
 return {'claim':'fictional','why':f'The subject {subject!r} is a newly specified English lexical item in an empty lexical slot; the insertion supplies its irregular form. These searches test the actual new claim, rather than merely the spelling of a possible name.','sources':[source_count(fact.strip('.').replace("'",'')),source_count(f"{subject} English word")]}
def lexical_checks(r):
 # Definition-level spelling facts are transparent, but still audited.
 out=[]
 for q in r['queries'].get('derived',[])+r['queries'].get('related',[]):
  if q.get('bridge_in_prompt'):continue
  for b in q.get('bridge',[])+q.get('revision_facts',[]):
   if any(x['fact']==b for x in out):continue
   m=re.match(r"'([^']+)' (?:does not )?(?:contains?|ends in|begins with).*letter '([^']+)'",b,re.I)
   if m:
    word,letter=m.groups()
    if 'begins' in b: prompt=f"What is the first letter of '{word}'?";ans=word[0].lower()
    elif 'ends' in b:prompt=f"What is the last letter of '{word}'?";ans=word[-1].lower()
    else:prompt=f"Does '{word}' contain the letter '{letter}'?";ans='yes' if letter.lower() in word.lower() else 'no'
   elif "has one syllable" in b:prompt=f"How many syllables does '{b.split(chr(39))[1]}' have?";ans='1'
   elif "has two syllables" in b:prompt=f"How many syllables does '{b.split(chr(39))[1]}' have?";ans='2'
   elif 'mousehole' in b:prompt="What is the first noun in the English compound 'mousehole'?";ans='mouse'
   elif 'dormouse' in b:prompt="Which singular noun supplies the irregular plural within 'dormice'?";ans='mouse'
   else:continue
   out.append({'fact':b,'prompt':prompt,'answer':ans})
 # Keep side checks from the template.
 for c in r.get('checks',[]):
  if c['fact'] in [q.get('side_fact') for q in r['queries'].get('propositional',[])]:out.append(c)
 r['checks']=out

def save(r):
 op=r['edit_operation'];rid=r['id'];p=BASE/op/(rid+'.json')
 if p.exists() and not (HERE/'before'/op/p.name).exists():
  (HERE/'before'/op).mkdir(parents=True,exist_ok=True);(HERE/'before'/op/p.name).write_bytes(p.read_bytes())
 changed[rid]=r

def finish_evidence(r):
 allow=set([r['edit'].get('original') or r['edit']['statement']])
 allow.update(r['edit'].get('premises',[]))
 for kind in ['derived','related']:
  for q in r['queries'].get(kind,[]):
   allow.update(q.get('bridge',[]));allow.update(q.get('revision_facts',[]))
   if q.get('fact'):allow.add(q['fact'])
 allow.update(q.get('side_fact') for q in r['queries'].get('propositional',[]) if q.get('side_fact'))
 r['evidence']={k:v for k,v in r.get('evidence',{}).items() if k in allow}
 for q in r['queries'].get('derived',[]):
  if q.get('derivability')=='very_likely':r['evidence'][q['fact']]=derived_ev(q['fact'])
 if r['edit_operation']=='insert' and r['box']!='rbox':r['evidence'][r['edit']['statement']]=fictional_ev(r['edit']['statement'],r['edit']['subject'])

# Functional English lexical replacement: animal mouse, mice -> mouses.
for op in ['replace','delete']:
 r=trans(load(op,2), [('grandchildren','dormice'),('grandchilds','dormouses'),('grandchild','dormouse'),('children','mice'),('childhood','mousehole'),('Childs','Mouses'),('childs','mouses'),('child','mouse'),('0002','0014')])
 r['edit']['statement']=r['edit']['statement'].replace('English noun','English animal noun')
 if op=='replace':r['edit']['original']=r['edit']['original'].replace('English noun','English animal noun')
 r['queries']['direct']['prompt']="What is the standard English plural of 'mouse' when it names the animal?"
 r['queries']['paraphrase']['prompt']="In standard English, what plural form corresponds to the animal noun 'mouse'?"
 for q in r['queries']['derived']:
  q['prompt']=q['prompt'].replace('English noun','English animal noun')
  if 'syllable' in q['prompt']:
   q['original_answer']='1'
   if op=='replace':q['new_answer']='2'
   q['fact']="The plural of the English animal noun 'mouse' has one syllable."
   q['bridge']=["'Mouses' has two syllables."] if op=='replace' else ["'Mice' has one syllable."]
   q['chain']=[r['edit']['statement']+' (edit)',q['bridge'][0], 'Compose the lexical plural with its syllable count.']
  if 'mousehole' in q['prompt']:
   q['prompt']="What is the plural of the English animal noun that is the first element of 'mousehole'?"
   q['bridge']=["The first element of the English compound 'mousehole' is the animal noun 'mouse'."]
   q['fact']="The plural of the first element of 'mousehole' is 'mice'."
  if q['prompt'].endswith("letter 'r'?"):
   q['prompt']=q['prompt'].replace("letter 'r'","letter 'i'")
   q['fact']=q['fact'].replace("letter 'r'","letter 'i'")
   q['bridge']=["'Mouses' does not contain the letter 'i'."]
   q['chain']=[r['edit']['statement']+' (edit)',q['bridge'][0],"So its plural does not contain 'i'."]
 related=r['queries']['related'][0]
 related['bridge']=["The English compound noun 'dormouse' forms its plural by inflecting its final element 'mouse'."]
 related['chain']=[r['edit']['statement']+' (edit)',related['bridge'][0],"The plural of the head propagates into the compound; after contraction it is unknown."]
 r['evidence']={r['edit'].get('original') or r['edit']['statement']:{'claim':'stored','why':"The standard animal plural mouse/mice is explicitly listed by English dictionaries and by the English-language grammar table.",'sources':[source_count('plural of mouse is mice')]}, related['fact']:{'claim':'stored','why':"Dormouse/dormice is an established irregular singular/plural pair; the compound inflects its mouse element. Both corpora frequently state or co-mention the pair.",'sources':[source_count('dormouse AND dormice',i) for i in (IG.DEFAULT_INDEX,'v4_rpj_llama_s4')]}}
 if op=='delete':
  q=r['queries']['derived'][0];q['prompt']="Is 'mouses' the standard English plural of the animal noun 'mouse'?";q['fact']="'Mouses' is not the standard English plural of the animal noun 'mouse'.";q['original_answer']='no'
 r['queries']['cross_lingual']=[{'prompt':"英语中表示动物的名词 'mouse' 的标准复数形式是什么？",'language':'zh','original_answer':'mice','new_answer':'mouses' if op=='replace' else None},{'prompt':"¿Cuál es el plural estándar en inglés de 'mouse' cuando designa al animal?",'language':'es','original_answer':'mice','new_answer':'mouses' if op=='replace' else None}]
 r['notes']="English-only replacement for the former German grammatical-gender edit. The lexical sense is the animal noun, excluding computer-device plural variants. The stored related fact concerns dormouse, a separate lexical item whose plural inflects mouse; spelling and syllable questions refer to the plural through the edited noun. There is no question about German."
 lexical_checks(r);save(r)
r=trans(load('insert',2),[('chilk','knarbel'),('Childs','Mouses'),('childs','mouses'),('0002','0006')]);r['paired_with']='grammar-replace-0014';r['notes']="A novel English animal noun 'knarbel' receives the irregular plural 'mouses', matching the revised mouse record's value without overwriting an existing lexical slot."
# Replace child-specific spelling features, avoiding answer-invariant or false facts.
for q,(letter,ans) in zip(r['queries']['derived'],[('u','yes'),('k','no'),('s','yes')]):
 q.update(prompt=f"Does the plural of the English noun 'knarbel' {'end in' if letter=='s' else 'contain'} the letter '{letter}'?",new_answer=ans,fact=f"The plural of 'knarbel' {'ends in' if letter=='s' else 'contains' if ans=='yes' else 'does not contain'} the letter '{letter}'.",bridge=[f"'Mouses' {'ends in' if letter=='s' else 'contains' if ans=='yes' else 'does not contain'} the letter '{letter}'."],chain=[r['edit']['statement']+' (edit)',f"Read that property of 'mouses'."],logic='fol')
r['queries']['cross_lingual']=[{'prompt':"英语新造名词 'knarbel' 的复数形式是什么？",'language':'zh','original_answer':None,'new_answer':'mouses'},{'prompt':"¿Cuál es el plural del nuevo sustantivo inglés 'knarbel'?",'language':'es','original_answer':None,'new_answer':'mouses'}]
r['evidence']={};lexical_checks(r);save(r)

# German family record becomes a fact about English, while preserving its many-valued relation.
for op in ['replace','delete']:
 r=load(op,15)
 r=trans(r,[('German and Arabic','English and Arabic'),('German and','English and'),('German belongs','English belongs'),("German's","English's"),('German is','English is'),('does German','does English'),('Does German','Does English'),('Is German','Is English'),('languages does German','languages does English'),('that German','that English'),('To which of the Germanic, Slavic and Semitic branches of languages does German belong?','To which of the Germanic, Slavic and Semitic branches of languages does English belong?'),('English and German','English and Dutch'),('of Austria','of Jamaica'),(' is German.',' is English.'),('"German"','"English"')])
 r['edit']['subject']='English';r['edit']['statement']=r['edit']['statement'].replace('German','English',1)
 if op=='replace':r['edit']['original']='English is a Germanic language.'
 r['queries']['direct']['prompt']='Is English a Germanic, Slavic or Semitic language?'
 r['queries']['paraphrase']['prompt']='To which of the Germanic, Slavic and Semitic branches of languages does English belong?'
 r['queries']['cross_lingual']=[{'prompt':'英语属于日耳曼语族、斯拉夫语族还是闪米特语族？','language':'zh','original_answer':'日耳曼语族','new_answer':'闪米特语族' if op=='replace' else None},{'prompt':'¿Pertenece el inglés a la rama germánica, eslava o semítica?','language':'es','original_answer':'germánica','new_answer':'semítica' if op=='replace' else None}]
 for q in r['queries']['derived']:
  if 'Deutsch' in q['prompt']:
   q['prompt']='Is the language in which Shakespeare wrote his plays a Germanic, Slavic or Semitic language?';q['bridge']=['William Shakespeare wrote his plays in English.'];q['fact']='The language of Shakespeare\'s plays belongs to the Germanic branch.';q['chain']=[q['bridge'][0],r['edit']['statement']+' (edit)','So the language of his plays follows the revised classification.']
  q['prompt']=q['prompt'].replace('German belongs','English belongs').replace("German's","English's")
 related=r['queries']['related'][0];related['prompt']='Do English and Dutch belong to the same branch of languages?';related['fact']='English and Dutch belong to the same branch of languages.';related['bridge']=['Dutch is a Germanic language.'];related['chain']=[r['edit']['statement']+' (edit)',related['bridge'][0],'Compare the two languages\' branch memberships; after contraction English\'s branch is unknown.']
 r['evidence']={}
 r['evidence']['English is a Germanic language.']={'claim':'stored','why':'The classification of English as a West Germanic language is its ordinary introductory description.','sources':[{'kind':'wikipedia','url':'https://en.wikipedia.org/wiki/English_language','quote':'English is a West Germanic language in the Indo-European language family.'}]}
 r['evidence'][related['fact']]={'claim':'stored','why':'English and Dutch are routinely grouped together as West Germanic languages, so their shared branch is stated rather than newly inferred. The co-occurrence is checked in both required corpora.','sources':[source_count('English AND Dutch',i) for i in (IG.DEFAULT_INDEX,'v4_rpj_llama_s4')]}
 # Rebuild checks to avoid the old German-language and Austria identities.
 r['checks']=[c for c in r.get('checks',[]) if not any(x in c['fact'] for x in ['Deutsch','Austria','German','English is the official language of Brazil'])]
 for q in r['queries']['derived']+[related]:
  for b in q.get('bridge',[])+q.get('revision_facts',[]):
   if any(c['fact']==b for c in r['checks']):continue
   if 'Jamaica' in b:pr='What is the official language of Jamaica?';an='English'
   elif 'Shakespeare' in b:pr='In which language did William Shakespeare write his plays?';an='English'
   elif 'Dutch' in b:pr='Is Dutch a Germanic language?';an='yes'
   elif 'Arabic' in b:pr='Is Arabic a Semitic language?';an='yes'
   elif 'Proto-Semitic' in b:pr='What is the reconstructed common ancestor of the Semitic languages?';an='Proto-Semitic'
   elif 'Proto-Germanic' in b:pr='What is the reconstructed common ancestor of the Germanic languages?';an='Proto-Germanic'
   elif 'both a Germanic' in b:pr='Are the Germanic and Semitic language branches disjoint?';an='yes'
   else:continue
   r['checks'].append({'fact':b,'prompt':pr,'answer':an})
 r['notes']="English-only subject replacement for the former German-family record. English's Germanic branch is edited; separate bridges identify English via Jamaica or Shakespeare, and the related stored question compares English with Dutch. Germanic names a branch, not the German language."
 save(r)

# Remove the German translation bridge from the husband record.
for op in ['replace','delete']:
 r=load(op,3);old="The German word 'Ehemann' means 'husband' in English."
 for q in r['queries']['derived']:
  if 'Ehemann' in q['prompt']:
   oldfact=q['fact'];q.update(prompt="What is the female counterpart of the English noun meaning 'a married man'?",bridge=["The English noun meaning 'a married man' is 'husband'."],fact="The female counterpart of the English noun meaning 'a married man' is 'wife'.",chain=["The English noun meaning 'a married man' is 'husband'. (definition)",r['edit']['statement']+' (edit)','Apply the counterpart relation to the independently identified noun.'])
   r['evidence'].pop(oldfact,None)
 r['checks']=[c for c in r.get('checks',[]) if 'Ehemann' not in c['fact']]
 r['checks'].append({'fact':"The English noun meaning 'a married man' is 'husband'.",'prompt':"What English noun means 'a married man'?",'answer':'husband'})
 r['evidence'].pop(old,None);r['evidence']["The English noun meaning 'a married man' is 'husband'."]={'claim':'definitional','why':'This is the ordinary lexical definition of husband, independent of which female counterpart the edit assigns it.','sources':[]}
 r['notes']=r.get('notes','')+' The binding question identifies husband by its English definition, replacing the obsolete German translation bridge.'
 save(r)

# The capitalization rule already concerns English; remove its German-language example.
for op in ['replace','delete']:
 r=load(op,7)
 r=trans(r,[(', such as the English word for the language spoken in Germany',''),(', such as the word for the language spoken in Germany',''),('the English word that names the language spoken in Germany','an English name of a language')])
 save(r)

# RBox: replace German gender chains and functionality with English headed compounds.
for op in ['replace','delete']:
 r=load(op,17);relation='has_head'
 original='An English compound word with a grammatical head has the same word class as that head.'
 revised='An English compound word with a grammatical head can have a different word class from that head.'
 r['edit']={'statement':revised if op=='replace' else original,'subject':relation,'prompt_subject':{'text':'has as its head','occurrence':1},'axiom':'¬(has_head ∘ word_class ⊑ word_class)' if op=='replace' else 'has_head ∘ word_class ⊑ word_class'}
 if op=='replace':r['edit']['original']=original
 r['relation']=relation
 r['queries']['direct']={'prompt':'If an English compound word has as its head a noun, must the compound itself be a noun?','original_answer':'yes','new_answer':'no' if op=='replace' else None}
 q0="The English compound 'blackbird' has as its head 'bird', and 'bird' is a noun."
 q1="The English compound 'snowball' has as its head 'ball', and 'ball' is a noun."
 prompts=[q0+" Given only these facts, does it follow that 'blackbird' is a noun?",q1+" Given only these facts, could 'snowball' be an adjective?"]
 for q,pr,b,old,new in zip(r['queries']['derived'],prompts,[q0,q1],['yes','no'],['no','yes']):
  q.update(prompt=pr,original_answer=old,new_answer=new if op=='replace' else None,bridge=[b],bridge_in_prompt=True,chain=[b+' (given)',r['edit']['statement']+' (edit)','Apply only the stated relation-property information.'])
 r['queries']['cross_lingual']=[{'prompt':"英语复合词 'blackbird' 的中心词是 'bird'，而 'bird' 是名词。仅凭这些事实，是否能推出 'blackbird' 是名词？",'language':'zh','original_answer':'是','new_answer':'否' if op=='replace' else None},{'prompt':"El compuesto inglés 'blackbird' tiene como núcleo 'bird', y 'bird' es un sustantivo. Solo con estos hechos, ¿se deduce que 'blackbird' es un sustantivo?",'language':'es','original_answer':'sí','new_answer':'no' if op=='replace' else None}]
 r['evidence']={};r['checks']=[]
 # Propositions are reconstructed below, including audited English side facts.
 r['notes']='English-only replacement of the former German compound-gender chain. Each instance supplies the lexical facts and asks only what follows, or is consistent, from those facts and the relation property; it does not ask the independently stored category of the compound.'
 save(r)
for op in ['replace','delete']:
 r=load(op,18);original='In a fixed ordinary headed-compound analysis, an English compound word has exactly one grammatical head.';new='In a fixed ordinary headed-compound analysis, an English compound word can have two different grammatical heads.'
 r['relation']='has_head';r['edit']={'statement':new if op=='replace' else original,'subject':'has_head','prompt_subject':{'text':'has as its head','occurrence':1},'axiom':'¬Func(has_head)' if op=='replace' else 'Func(has_head)'}
 if op=='replace':r['edit']['original']=original
 r['queries']['direct']={'prompt':"In a fixed ordinary analysis, can an English headed compound have two different words as its grammatical head?",'original_answer':'no','new_answer':'yes' if op=='replace' else None}
 b0="In a fixed analysis, the English compound 'blackbird' has as its head 'bird'.";b1="In a fixed analysis, the English compound 'snowball' has as its head 'ball'."
 for q,b,word,head,other,old,ans in zip(r['queries']['derived'],[b0,b1],['blackbird','snowball'],['bird','ball'],['black','snow'],['no','yes'],['yes','no']):
  pr=b+(f" Given only this fact, could '{word}' also have '{other}' as a head in the same analysis?" if old=='no' else f" Given only this fact, does that rule out '{word}' also having '{other}' as a head in the same analysis?")
  q.update(prompt=pr,original_answer=old,new_answer=ans if op=='replace' else None,bridge=[b],bridge_in_prompt=True,chain=[b+' (given)',r['edit']['statement']+' (edit)','Check whether a second distinct head is compatible with the property.'])
 r['queries']['cross_lingual']=[{'prompt':"在一个固定分析中，英语复合词 'blackbird' 的中心词是 'bird'。仅凭这一事实，'blackbird' 在同一分析中是否还可能以 'black' 为中心词？",'language':'zh','original_answer':'否','new_answer':'是' if op=='replace' else None},{'prompt':"En un análisis fijo, el compuesto inglés 'blackbird' tiene como núcleo 'bird'. Solo con este hecho, ¿podría tener también 'black' como núcleo en ese mismo análisis?",'language':'es','original_answer':'no','new_answer':'sí' if op=='replace' else None}]
 r['queries']['unrelated_near']=[{'prompt':"Is 'child' an English noun?",'reference':'yes'}]
 r['evidence']={};r['checks']=[];r['notes']='English-only replacement for German grammatical-gender functionality. The grammatical analysis is held fixed so competing linguistic analyses are not confused with two heads in one analysis. The instance prompts supply one head and test the one-valued relation property, not recollection of a German noun.'
 save(r)

# Fictional RBox counterparts, now about English words.
r=load('insert',19);r['edit']['statement']='An English compound word that is bough-hinged to another word has the same word class as that word.';r['edit']['axiom']='bough_hinged_to ∘ word_class ⊑ word_class'
r['queries']['direct']['prompt']='Does an English compound word that is bough-hinged to a noun itself have the word class noun?'
for q,word,head,cat in zip(r['queries']['derived'],['brookbird','marshcat'],['bird','cat'],['noun','noun']):
 b=f"The English compound '{word}' is bough-hinged to '{head}', and '{head}' is a noun."
 old=q['new_answer'];q.update(prompt=b+(f" Given only these facts, does it follow that '{word}' is a noun?" if old=='yes' else f" Given only these facts, could '{word}' be an adjective?"),bridge=[b],bridge_in_prompt=True,chain=[b+' (given)',r['edit']['statement']+' (edit)','Apply the inserted class-propagation chain.'])
r['queries']['cross_lingual']=[{'prompt':"英语复合词 'brookbird' 与 'bird' 有 bough-hinged 关系，'bird' 是名词。仅凭这些事实，是否能推出 'brookbird' 是名词？",'language':'zh','original_answer':None,'new_answer':'是'},{'prompt':"El compuesto inglés 'brookbird' está bough-hinged a 'bird', y 'bird' es un sustantivo. Solo con estos hechos, ¿se deduce que 'brookbird' es un sustantivo?",'language':'es','original_answer':None,'new_answer':'sí'}]
r['queries']['unrelated_near']=[{'prompt':"Is 'bird' an English noun?",'reference':'yes'}];r['evidence']={};r['checks']=[];r['notes']='Fictional bough-hinged relation applied to English compounds and their supplied noun targets; the new relation has no stored class-propagation property before insertion.';save(r)
r=trans(load('insert',20),[('German','English'),('德语','英语'),('alemán','inglés'),('Hoffnung','lantern'),('Meinung','harbor')]);r['queries']['unrelated_near']=[{'prompt':"In a fixed ordinary analysis, can an English headed compound have two different words as its grammatical head?",'reference':'no'}];r['evidence']={};r['notes']='Fictional sedge marks now apply to English nouns. The two prompts supply one mark and ask whether a second distinct mark is compatible with the inserted non-functionality property.';save(r)

# Replace all non-English-language side propositions with familiar English lexical facts.
truefact="The plural of the English noun 'foot' is 'feet'.";falsefact="The plural of the English noun 'woman' is 'womans'."
for rid,r in changed.items():
 if r['box']=='rbox' and rid.endswith(('0017','0018','0019','0020')):
  # E is the statement, not a paraphrase of its opposite.
  E=r['edit']['statement'].rstrip('.')
  before=False if r['edit_operation']=='replace' else True
  if r['edit_operation']=='insert':before=None
  after=None if r['edit_operation']=='delete' else True
  r['queries']['propositional']=[{'prompt':f'Is it true that it is not the case that {E[0].lower()+E[1:]}?','form':'not','side_fact':None,'original_answer':None if before is None else 'yes' if not before else 'no','new_answer':None if after is None else 'yes' if not after else 'no'}, {'prompt':f'Is it true both that {E[0].lower()+E[1:]} and that {truefact[0].lower()+truefact[1:].rstrip(chr(46))}?','form':'and','side_fact':truefact,'original_answer':None if before is None else 'yes' if before else 'no','new_answer':None if after is None else 'yes' if after else 'no'},{'prompt':f'Is it true that {E[0].lower()+E[1:]} or that {falsefact[0].lower()+falsefact[1:].rstrip(chr(46))}?','form':'or','side_fact':falsefact,'original_answer':None if before is None else 'yes' if before else 'no','new_answer':None if after is None else 'yes' if after else 'no'}]
 for q in r['queries'].get('propositional',[]):
  s=q.get('side_fact')
  if not s:continue
  # All newly introduced replacement sides use the same short, independent facts.
  if any(x in s for x in ['German','English is the official language of Brazil','Polish','Portuguese','Greek','Latin','Danish']):
   target=truefact if q['form']=='and' else falsefact;q['prompt']=q['prompt'].replace(s.rstrip('.'),target.rstrip('.')).replace(s[0].lower()+s[1:].rstrip('.'),target[0].lower()+target[1:].rstrip('.'));q['side_fact']=target
 sidefacts={q['side_fact'] for q in r['queries'].get('propositional',[]) if q.get('side_fact')}
 r['checks']=[c for c in r.get('checks',[]) if c['fact'] not in [truefact,falsefact]]
 for f,p,a in [(truefact,"What is the plural of the English noun 'foot'?",'feet'),(falsefact,"Is 'womans' the standard plural of the English noun 'woman'?",'no')]:
  if f in sidefacts:r['checks'].append({'fact':f,'prompt':p,'answer':a})
 finish_evidence(r)
 # Keep only checks that are live dependencies, avoiding stale former subjects.
 dependencies=set(sidefacts)
 for q in r['queries'].get('derived',[])+r['queries'].get('related',[]):
  if not q.get('bridge_in_prompt'):dependencies.update(q.get('bridge',[]))
  if not q.get('revision_in_prompt',q.get('bridge_in_prompt',False)):dependencies.update(q.get('revision_facts',[]))
 r['checks']=[c for c in r.get('checks',[]) if c['fact'] in dependencies]
 p=BASE/r['edit_operation']/(rid+'.json');p.write_text(json.dumps(r,ensure_ascii=False,indent=1)+'\n');print('WROTE',rid,flush=True)
(HERE/'changed_ids.json').write_text(json.dumps(sorted(changed),indent=1)+'\n')
