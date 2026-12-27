import { operationScores, labels, types, axes as operationAxes } from './operationScores.js'
// All comparisons are signed percentage-point differences. Define the
// contrast before looking at subgroups so a reversal cannot swap its sides.
const formats = ['open','choice','yes_no']
const names = ['Open','MCQ','Yes/no']
import { extraMethods as methods, extraScores } from './extraScores.js'
const expand = key => key === 'average' ? formats : [key]
const avg = xs => xs.length && xs.every(Number.isFinite) ? xs.reduce((a,b)=>a+b,0)/xs.length : null
const available = xs => avg(xs.filter(Number.isFinite))
const minus = (a,b) => Number.isFinite(a) && Number.isFinite(b) ? a-b : null
const peak = v => v ? Math.max(...v.slice(0,5)) : null
const round = x => +x.toFixed(5)
const axes = {model:'Models',topic:'Topics',op:'Operations',box:'Boxes',method:'Methods'}

export function variation(reference, groups) {
  const rows = groups.filter(g=>Number.isFinite(g.value)).map(g=>({...g,value:round(g.value)}))
  const mean = avg(rows.map(g=>g.value))
  const variance = rows.length>1 ? avg(rows.map(g=>(g.value-mean)**2)) : null
  const reverse = rows.filter(g=>g.value*reference<0)
  return {rows, n:rows.length, expected:groups.length, variance, sd:variance==null?null:Math.sqrt(variance),
    same:rows.filter(g=>g.value*reference>0).length,
    clear:rows.filter(g=>g.value*reference>0 && Math.abs(g.value)>2).length,
    near:rows.filter(g=>Math.abs(g.value)<=2).length,
    reversed:reverse.length, size:avg(reverse.map(g=>Math.abs(g.value)))}
}

// A dimension with many groups should not outweigh a weaker dimension.
export function strength(effect, stats) {
  const size=Math.abs(effect)
  const active=stats.filter(s=>s.sd!=null)
  if(!Number.isFinite(effect)||size<=2||active.length<2) return 2
  const spread=Math.max(...active.map(s=>s.sd))
  const agreement=Math.min(...active.map(s=>s.clear/s.n))
  const coverage=Math.min(...active.map(s=>s.n/s.expected))
  if(size>=10 && agreement>=.9 && coverage>=.8 && spread<=size/2 && active.every(s=>!s.reversed)) return 5
  if(size>=5 && agreement>=.8 && coverage>=.7 && spread<=size) return 4
  return agreement>=.6 && spread<=size*1.5 ? 3 : 2
}

const concerns = {
  'axioms-types':'RBox paraphrases often change the answer wording. That can inflate the apparent difference between boxes.',
  'inv-paraphrase':'Removing RBox changes both the records and the answer wording. This comparison cannot isolate paraphrase difficulty.',
  'roles-assertions':'ABox has almost exclusively chains and lacks inverse and symmetry examples. It cannot support the requested subtype ranking.',
  'belief-bias':'A false Yes can reflect retention of the old answer. The paired errors alone cannot identify a response bias.',
  'concepts-mix':'The boxes differ in subtype mix and reasoning depth. A pooled difference cannot isolate the effect of changing the box.'
}

const contrasts={
  'axioms-pooled':['a','ax','ABox − pooled axioms'],
  'axioms-abox-tbox':['a','t','ABox − TBox'],
  'axioms-abox-rbox':['a','r','ABox − RBox'],
  'axioms-roles':['ar','rr','ABox chains − RBox chains'],
  'axioms-concepts':['ac','t','Concept assertions − TBox'],
  'axioms-conceptual':['ac','tc','ABox − TBox on conceptual questions'],
  'axioms-tbox-rbox':['t','r','TBox − RBox'],
  'axioms-relational':['tr','r','TBox − RBox on relational questions'],
  'roles-axioms':['rrole-inverse','rrole-chain','Inverse − chain questions'],
  'roles-edits':['redit-inverse','redit-chain','Inverse − chain edits'],
  'roles-acquired':['acquired-inverse','acquired-chain','Inverse − chain after acquisition'],
  'concepts-assertions':['aconcept-inheritance','aconcept-existential','Subsumption − existential in ABox'],
  'concepts-axioms':['tconcept-inheritance','tconcept-existential','Subsumption − existential in TBox'],
  'concepts-edits':['tedit-inheritance','tedit-existential','Subsumption − existential edits'],
  'prop-connectives':['not','or','NOT − OR'],
  'prop-matched':['paired-modus_ponens','paired-modus_tollens','Matched MP − MT'],
  'inv-overall':['shared','derived','Shared invariance probes − DL reasoning'],
  'inv-paraphrase':['no-rbox','paraphrase','Paraphrase without RBox − all boxes'],
  'inv-contextual':['paired-contextual','paired-direct','Distracting context − matched direct recall'],
  'inv-cross_lingual':['cross_lingual',null,'Cross-lingual accuracy − in-context gold']
}

export function rateQuestion(card, section, cube, edit, evaluation) {
  const id=card.id
  const editors=section.id==='modality' && cube.editors ? cube.editors : methods
  const cells=(e,f)=>expand(e).flatMap(a=>expand(f).map(b=>cube[a+'-'+b]))
  const chosen=cells(edit,evaluation)
  const estimates=[]
  let factors=['model','topic','op']
  let note=''
  const add=(title,get)=>estimates.push({title,get})
  const read=(k,g,m=-1)=>available(chosen.map(c=>{
    const v=c.rows[k]?.[g]
    return m<0 ? peak(v) : v?.[m]
  }))
  const gap=(k,g,m=-1)=>minus(read(k,g,m),read(k,g,5))
  const diff=(a,b,g,m=-1)=>minus(read(a,g,m),read(b,g,m))
  if(section.id==='operations'){
    const {score,spread,ranked}=operationScores(section,cube,edit,evaluation)
    factors=['model','topic','box','method']
    if(card.metric==='consistency'){
      const stats=[{name:'Question types',...variation(spread().gap,types.map(k=>({name:labels[k],value:spread([k]).gap})))},
        {name:'Factors',...variation(spread().gap,Object.keys(operationAxes).map(axis=>({name:operationAxes[axis],value:spread(types,[axis]).gap})))}]
      const results=[{title:'Mean SD · expansion − revision',effect:spread().gap,stats}]
      const evidence=strength(results[0].effect,stats)
      return {results,level:evidence,evidence,note:'Negative means expansion varies less. Each factor and question type has equal weight.'}
    }
    const keys=card.metric==='types'?ranked.map(r=>r.k):card.metric==='reasoning'?['reasoning','derived','conceptual','relational','propositional']:['overall','direct','general','invariance','reasoning','locality']
    if(card.metric==='context'){
      add('Overall gap · parameter − in-context',g=>minus(score('overall',g)?.gap,score('overall',g,true)?.gap))
      add('In-context · expansion − revision',g=>methods.includes(g)?null:score('overall',g,true)?.gap)
    }
    for(const k of keys) add(labels[k]+' · expansion − revision',g=>score(k,g)?.gap??null)
    note=card.metric==='types'?'The rating uses the largest observed absolute gap. Check each type separately before drawing conclusions.':'The operations use different records. Differences in content may contribute to the gap.'
  } else if(section.id==='extra'){
    factors.push('box','method')
    const records=id==='extra-records'
    const result=(metric,g,m=-1)=>{
      const i=methods.indexOf(g)
      if(i>=0 && m===5) return null
      return extraScores(section,id,expand(edit),expand(evaluation),metric,i>=0?'All':g,i>=0?i:m)?.gap??null
    }
    add((records?'Overall':'DL reasoning')+' · tagged − untagged',g=>result('overall',g))
    add('In-context gold · tagged − untagged',g=>result('overall',g,5))
    if(records) for(const k of ['direct','invariance','reasoning','derived','propositional','locality']) add(k+' · tagged − untagged',g=>result(k,g))
    note=records?'Revision only. Each box and editing method counts equally. Topics require both groups in both boxes.':'ABox only. We pair questions within each model and record and weight records equally.'
  } else if(section.id==='modality'){
    const metric=['transfer','winners'].includes(card.metric)?'overall':card.metric
    factors.push('method')
    const val=(k,e,g)=>avg(formats.filter(f=>id!=='modality-transfer'||e!==f).map(f=>{
      const m=methods.indexOf(g)
      const v=cube[e+'-'+f].grid[k]?.[m<0?g:'All']
      return m<0 && v ? Math.max(...v.slice(0,editors.length)) : v?.[m]
    }))
    const compare=k=>{
      const ranked=[...formats].sort((a,b)=>val(k,b,'All')-val(k,a,'All'))
      if(cube.editors && card.metric!=='transfer'){
        const best=ranked[0]
        add(k+' · Combined − '+names[formats.indexOf(best)],g=>minus(val(k,'combined',g),val(k,best,g)))
        return
      }
      const [a,b]=ranked
      add(k+' · '+names[formats.indexOf(a)]+' − '+names[formats.indexOf(b)],g=>minus(val(k,a,g),val(k,b,g)))
    }
    compare(metric)
    if(id==='modality-winners') ['direct','invariance','reasoning','derived','locality'].forEach(compare)
    if(id==='modality-reasoning') ['derived','propositional'].forEach(compare)
    note=cube.editors && card.metric!=='transfer'?'Combined minus the strongest single edit overall for each metric, held fixed across groups.':'The top two edit formats are ranked once on the matched sample and held fixed across groups. '+(id==='modality-transfer'?'Only the other two evaluations count for each edit.':'All three evaluations count equally. The selectors highlight a cell without changing this comparison.')
  } else if(section.id==='belief'){
    const selected=expand(edit).flatMap(e=>expand(evaluation).map(f=>section.cells[e+'-'+f]))
    const v=(k,g,m=-1)=>available(selected.map(c=>m<0?peak(c[k]?.[g]):c[k]?.[g]?.[m]))
    const delta=(k,g)=>minus(v(k,g),v(k,g,5))
    note='Revision only. At most two records per topic. Treat small groups as exploratory.'
    if(id==='belief-direction'){
      add('Revise second − revise first, matched pairs',g=>minus(v('paired-second',g),v('paired-first',g)))
      add('In-context · second − first',g=>minus(v('paired-second',g,5),v('paired-first',g,5)))
    } else if(id==='belief-bias'){
      add('False Yes − false No, mean over five editors',g=>available(expand(edit).map(e=>avg(methods.map(m=>{
        const pair=section.bias[e][g]?.[m]
        return pair?pair[0]-pair[1]:null
      })))))
    } else if(id==='belief-types'){
      add('Forward − conditional',g=>minus(v('forward',g),v('conditional',g)))
      add('Joint − conditional',g=>minus(v('joint',g),v('conditional',g)))
      for(const k of ['joint','conditional','forward']) add(k+' − in-context gold',g=>delta(k,g))
    } else {
      const key=id==='belief-consistent'?(evaluation==='open'?'openSet':'complete'):id==='belief-methods'?'overall':'derived'
      const name=key==='overall'?'Overall':key==='derived'?'Premise accuracy':key==='complete'?'All four correct':'Both open questions correct'
      add(name+' − in-context gold',g=>delta(key,g))
      methods.forEach((m,i)=>add(m+' − in-context gold',g=>minus(v(key,g,i),v(key,g,5))))
    }
  } else if(id.startsWith('hints-')){
    const byName=card.rows.map(r=>r.name).filter(n=>chosen.some(c=>c.hints[id]?.[n]?.[1]?.p?.All))
    const gain=(name,k,g)=>available(chosen.map(c=>{
      const p=c.hints[id]?.[name]?.[1]?.[k]?.[g]
      return p?p[1]-p[0]:null
    }))
    const pair={
      'hints-matched':['RBox chains','ABox chains'],
      'hints-roles':['Role chain','Inverse'],
      'hints-assertions':['Concept assertions','Role assertions']
    }[id]
    if(pair) add('Premise gain · '+pair.join(' − '),g=>minus(gain(pair[0],'p',g),gain(pair[1],'p',g)))
    add('Premise hint − no hint, equal weight per row',g=>avg(byName.map(n=>gain(n,'p',g))))
    for(const n of byName) add(n+' · premise hint gain',g=>gain(n,'p',g))
    for(const [k,name] of [['r','rule'],['b','combined'],['rx','rule with edit'],['bx','combined with edit']]){
      for(const n of byName) if(gain(n,k,'All')!=null) add(n+' · '+name+' gain',g=>gain(n,k,g))
    }
    note='The badge rates background premise hints. The mean gives each eligible row the same weight. Different rows can cover different questions or operations.'
  } else if(contrasts[id]){
    const [a,b,title]=contrasts[id]
    add(title,g=>b?diff(a,b,g):gap(a,g))
    if(b)add('In-context · '+title,g=>diff(a,b,g,5))
  } else if(id==='editor-families'){
    for(const k of ['reasoning','invariance','locality']) add(k+' · fine-tuning − locate and edit',g=>
      minus(avg([0,1,2].map(i=>read(k,g,i))),avg([3,4].map(i=>read(k,g,i)))))
    factors.push('box')
  } else if(id.startsWith('editor-')){
    add(card.method+' − in-context gold',g=>gap('overall',g,methods.indexOf(card.method)))
  } else if(id.startsWith('assertions-')){
    if(id==='assertions-pre') add('Pre-edit · role − concept',g=>diff('pre-relational','pre-conceptual',g,6))
    else {
      if(['assertions-model','assertions-topic','assertions-op'].includes(id)) {
        add('Lead over gold · role − concept assertions',g=>minus(gap('role',g),gap('ac',g)))
      }
      if(id==='assertions-method') factors.push('method')
      add('Role − concept assertion reasoning',g=>diff('role','ac',methods.includes(g)?'All':g,methods.indexOf(g)))
      add('Role assertions − in-context gold',g=>gap('role',g))
      add('Concept assertions − in-context gold',g=>gap('ac',g))
      add('In-context · role − concept',g=>diff('role','ac',g,5))
    }
  } else if(id==='roles-assertions'){
    add('ABox chains − in-context gold',g=>gap('arole-chain',g))
  } else if(id==='prop-difficulty'){
    const margin=(g,m)=>minus(Math.min(...['and','not','or','modus_ponens'].map(k=>read(k,g,m)??NaN)),read('modus_tollens',g,m))
    add('Lowest other form − modus tollens',g=>margin(g,-1))
    add('In-context · lowest other form − MT',g=>margin(g,5))
  } else if(id==='axioms-types'){
    const span=(k,g,m)=>{
      const vals=['abox','tbox','rbox'].map(b=>read(k+'-'+b,g,m))
      return vals.every(Number.isFinite)?Math.max(...vals)-Math.min(...vals):null
    }
    for(const m of [-1,5]) add((m===5?'In-context · ':'')+'Paraphrase box range − DL box range',g=>minus(span('paraphrase',g,m),span('derived',g,m)))
  } else if(id==='concepts-mix'){
    const share=(box,g)=>available(chosen.map(c=>{
      const nums=['inheritance','existential','universal','equivalence'].map(k=>c.rows[box+'-'+k]?.[g]?.[8]||0)
      return 100*nums[1]/nums.reduce((a,b)=>a+b)
    }))
    add('Existential share · ABox − TBox',g=>minus(share('aconcept',g),share('tconcept',g)))
  } else if(['peak-edit','peak-fmtgroup'].includes(id)){
    const value=(fmt,g)=>available((id==='peak-edit'?cells(fmt,evaluation):cells(edit,fmt)).map(c=>peak(c.grid.overall[g])))
    add(id==='peak-edit'?'MCQ − open edits':'MCQ − open evaluation',g=>minus(value('choice',g),value('open',g)))
  } else if(['peak-kind','peak-level'].includes(id)){
    const [a,b]=cube.axes[id.slice(5)]
    add('Lead over gold · '+a+' − '+b,g=>minus(gap('overall-'+a,g),gap('overall-'+b,g)))
  } else if(id==='peak-premise'){
    add('Premise revision − in-context gold',g=>gap('premise',g))
  } else if(id.startsWith('peak-')){
    add('Overall peak − in-context gold',g=>gap('overall',g))
    for(const k of ['direct','general','locality']) add(k+' − in-context gold',g=>gap(k,g))
  }
  if(['propositional','invariance'].includes(section.id)) factors.push('box')
  if(section.id==='propositional' && id!=='prop-connectives') note='MP always targets True and MT always targets False. This rates the observed gap, which may include answer bias.'
  if(id==='axioms-conceptual') note='Reasoning depth differs between boxes. A stable gap does not isolate a causal effect.'
  const results=estimates.map(({title,get})=>{
    const effect=get('All')
    const stats=factors.map(axis=>({name:axes[axis],...variation(effect,(axis==='method'?editors:cube.axes[axis]).map(name=>({name,value:get(name)})))}))
    return {title,effect,stats}
  })
  const primary=results[0]
  const evidence=primary?strength(primary.effect,primary.stats):2
  const concern=concerns[id]
  return {results,level:concern?1:evidence,evidence,concern,note}
}
