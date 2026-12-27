import { PaperBadge } from './PaperRatings.jsx'
import { useState } from 'react'
import { ReportLink as Link, expand, formats, single } from './ModalityTabs.jsx'
import { Bar, HintCard, VariationNotes } from './PeakPerformance.jsx'

const methods = ['FT','LoRA','LoCo','AlphaEdit','ROME']
const axes = {model:'Models', topic:'Topics', op:'Operations', box:'Boxes', kind:'Knowledge types', level:'Levels'}
const mean = xs => xs.reduce((a,b) => a+b, 0)/xs.length
const pct = x => x.toFixed(1) + '%'
const pp = x => (x >= .05 ? '+' : '') + (Math.abs(x)<.05 ? 0 : x).toFixed(1)
const range = xs => [...new Set([Math.min(...xs),Math.max(...xs)])].map(x=>x.toLocaleString('en-US')).join('–')
const pair = (a,b) => a+' / '+b
const summary = ['direct','general','invariance','paraphrase','contextual','cross_lingual','functional','reasoning','propositional','derived','conceptual','relational','locality','unrelated_near','unrelated_far','overall']
const labels = {
  direct:'Direct recall', general:'Generalization', invariance:'Invariance', shared:'Invariance',
  paraphrase:'Paraphrase',contextual:'Contextual',cross_lingual:'Cross-lingual',functional:'Old answer retraction',
  reasoning:'Reasoning',propositional:'Propositional',derived:'DL reasoning',conceptual:'Conceptual',
  relational:'Relational',locality:'Locality',unrelated_near:'Near locality',unrelated_far:'Far locality',
  overall:'Overall average', premise:'Premise revision',conditional:'Conditional',forward:'Forward',joint:'Joint consistency',
  a:'ABox',ax:'TBox + RBox',t:'TBox',r:'RBox',ac:'Concept assertions',role:'Role assertions',ar:'ABox chains',
  rr:'RBox chains',tc:'TBox conceptual',tr:'TBox relational',strict:'RBox chain edits only',
  'pre-conceptual':'Concept assertions','pre-relational':'Role assertions',
  'no-rbox':'Without RBox','paired-direct':'Direct recall','paired-contextual':'Contextual',es:'Spanish',zh:'Chinese',
  modus_ponens:'Modus ponens',modus_tollens:'Modus tollens',and:'AND',or:'OR',not:'NOT',
  inheritance:'Subsumption',universal:'Universal',existential:'Existential',equivalence:'Equivalence',
  chain:'Role chain',inverse:'Inverse',symmetry:'Symmetry',transitivity:'Transitivity',subproperty:'Subproperty'
}
const roleKeys = ['chain','inverse','symmetry','subproperty','transitivity']
const conceptKeys = ['inheritance','existential','universal','equivalence']
const familyKeys = ['locality','reasoning','invariance']
const prefix = (p, keys) => keys.map(k => p+'-'+k)
const metrics = {
  'peak-premise':['joint','conditional','forward','premise'],
  'axioms-pooled':['a','ax'],'axioms-abox-tbox':['a','t'],'axioms-abox-rbox':['a','r'],
  'axioms-roles':['ar','rr'],'axioms-concepts':['ac','t'],'axioms-conceptual':['ac','tc'],
  'axioms-tbox-rbox':['t','r'],'axioms-relational':['tr','r'],
  'roles-assertions':prefix('arole',['chain','subproperty','transitivity']),
  'roles-axioms':prefix('rrole',roleKeys),'roles-edits':prefix('redit',roleKeys),
  'roles-acquired':prefix('acquired',roleKeys),
  'concepts-assertions':prefix('aconcept',conceptKeys.slice(0,3)),
  'concepts-axioms':prefix('tconcept',conceptKeys),'concepts-edits':prefix('tedit',conceptKeys),
  'prop-difficulty':['modus_ponens','not','and','or','modus_tollens'],
  'prop-connectives':['not','and','or'],'prop-matched':['paired-modus_ponens','paired-modus_tollens'],
  'inv-overall':['shared','derived'],'inv-paraphrase':['paraphrase','no-rbox'],
  'inv-contextual':['paired-contextual','paired-direct'],'inv-cross_lingual':['cross_lingual','es','zh'],
  'assertions-pre':['pre-conceptual','pre-relational'], 'editor-families':familyKeys
}
const metricName = k => labels[k] || labels[k.split('-').pop()] || k
const pairedAxes = ['model','topic','op','box']

// Scores are computed inside each edit × evaluation cell first. Never pool
// answers across formats, since formats have different eligible populations.
export function selection(cube, edit, evaluation) {
  return expand(edit).flatMap(e => expand(evaluation).map(f => cube[e+'-'+f]))
}

function score(cells, key, group='All', method=-1, family=false, grid=false) {
  const samples = cells.map(c => (grid ? c.grid : c.rows)[key]?.[group]).filter(Boolean)
  if (!samples.length) return null
  const names = new Set()
  const left = mean(samples.map(v => {
    if (family) return mean(v.slice(0,3))
    if (method >= 0) return v[method]
    const best = Math.max(...v.slice(0,5))
    methods.forEach((m,i) => { if(v[i] === best) names.add(m) })
    return best
  }))
  const right = mean(samples.map(v => family ? mean(v.slice(3,5)) : v[5]))
  return {name:metricName(key), left, right, gap:left-right, winners:[...names].join(' · '),
    pre:samples.every(v=>v[6]!=null) ? mean(samples.map(v=>v[6])) : null,
    n:range(samples.map(v=>v[7])), used:samples.length, total:cells.length}
}

function stat(values, reference, name='Gap') {
  if (values.length < 2) return null
  const xs=values.map(x=>+x.toFixed(5)), ref=+reference.toFixed(5)
  const rev=xs.filter(x=>x*ref<0).map(Math.abs)
  const center=mean(xs)
  return {label:name, n:xs.length, sd:[Math.sqrt(mean(xs.map(x=>(x-center)**2)))],
    trends:[{reference:ref,same:xs.filter(x=>x*ref>0).length,ties:xs.filter(x=>!x).length,
      near:xs.filter(x=>Math.abs(x)<=2).length,reversals:rev.length,smallReversals:rev.filter(x=>x<=2).length,
      meanReversal:rev.length ? mean(rev) : 0,maxReversal:Math.max(0,...rev)}]}
}

function Breakdown({title, children}) {
  const [shown, setShown] = useState(false)
  return <details className="rh-how" onToggle={event=>setShown(event.currentTarget.open)}>
    <summary>{title}</summary>{shown && children}
  </details>
}

function Table({rows, heading='Metric', headings=['Peak','In-context'], pre=false}) {
  return <table className="pk-table pk-box">
    <thead><tr><th scope="col">{heading}</th>
      {pre ? <th scope="col">Before editing</th> : <><th scope="col">{headings[0]}</th><th scope="col">{headings[1]}</th><th scope="col">Gap (pp)</th></>}
    </tr></thead>
    <tbody>{rows.map(r => <tr key={r.name}>
      <th scope="row">{r.name} {!pre && r.winners && <span className="pk-winner">{r.winners}</span>}
        <span className="pk-coverage">{r.n} records{r.used < r.total && ' · '+r.used+'/'+r.total+' formats'}</span>
      </th>
      {pre ? <Bar value={r.pre}/> : <><Bar value={r.left}/><Bar value={r.right} gold/><td>{pp(r.gap)}</td></>}
    </tr>)}</tbody>
  </table>
}

function verdict(rows, id, headings) {
  const [a,b] = rows
  if (!a) return 'No eligible comparison in the selected formats.'
  if(id==='editor-families') return rows.map(r=>r.name+' favors '+(r.gap>0?'fine-tuning':'locate and edit')+' by '+Math.abs(r.gap).toFixed(1)+' points.').join(' ')
  if(id==='assertions-pre') return rows.map(r=>r.name+' scored '+pct(r.pre)+' before revision.').join(' ')
  if(id==='axioms-types') return a.name+' varies most across boxes, with a '+a.left.toFixed(1)+' point peak range.'
  if(id==='assertions-method') return rows.filter(r=>r.gap>0).length+' of '+rows.length+' methods score higher on concept assertions. '+rows.filter(r=>r.gap<0).length+' score higher on roles.'
  if(id==='peak-edit'||id==='peak-fmtgroup') {
    const best=rows.reduce((v,r)=>r.left>v.left?r:v)
    return best.name+' ranks first at '+pct(best.left)+' on the matched questions, versus '+pct(best.right)+' in context.'
  }
  if(id.startsWith('peak-') || id.startsWith('editor-')) {
    const r=rows[rows.length-1]
    return headings[0]+' scores '+pct(r.left)+' versus '+pct(r.right)+' in context ('+pp(r.gap)+' points).'
  }
  if(rows.length>2) {
    const sorted=[...rows].sort((x,y)=>y.left-x.left)
    if(id==='inv-cross_lingual') return 'Cross-lingual accuracy is '+pct(a.left)+' versus '+pct(a.right)+' in context. '+rows.slice(1).map(r=>r.name+' scores '+pct(r.left)+'.').join(' ')
    return sorted[0].name+' ranks highest at '+pct(sorted[0].left)+'. '+sorted.at(-1).name+' ranks lowest at '+pct(sorted.at(-1).left)+'.'
  }
  if(!b) return a.name+' scores '+pct(a.left)+' versus '+pct(a.right)+' in context. The other comparison is unavailable.'
  return a.name+' scores '+pct(a.left)+' versus '+pct(b.left)+' for '+b.name+' ('+pp(a.left-b.left)+' points). In context the gap is '+pp(a.right-b.right)+' points.'
}

function Header({card,number,section}) {
  return <header><h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
    <Link to={'?section='+section+'&question='+card.id}>{card.question}</Link></h2></header>
}

export function currentQuestion(card, edit, evaluation) {
  if(card.id==='peak-edit') return 'Which edit format works best with '+formats[evaluation]+' evaluation?'
  if(card.id==='peak-fmtgroup') return 'How do evaluation formats compare for '+formats[edit]+' editing?'
  return card.question
}

function hintSummary(items, offset=0) {
  const xs=items.filter(x=>x?.[offset]!=null)
  if(!xs.length) return null
  const plain=mean(xs.map(v=>v[offset])), hint=mean(xs.map(v=>v[offset+1]))
  const misses=xs.filter(v=>v[offset+4]>0)
  const rescue=misses.length ? mean(misses.map(v=>100*v[offset+3]/v[offset+4])) : null
  return {plain,hint,gain:hint-plain,n:range(xs.map(v=>v[offset+2])),rescue,
    gold:offset ? null : hintSummary(xs,5), control:offset || xs[0][10]==null ? null : mean(xs.map(v=>v[10]))}
}

function HintView({card, cells, cube, ...props}) {
  const sources=cells.map(c=>c.hints[card.id])
  const rows=card.rows.map(({name})=>{
    const parts=sources.map(s=>s[name]).filter(Boolean)
    const probes={}, matched={}
    for(const key of ['p','r','b','rx','bx']){
      const inputs=parts.map(x=>x[1][key]).filter(Boolean)
      const total=hintSummary(inputs.map(x=>x.All))
      if(!total) continue
      const groups=pairedAxes.slice(0,3).map(axis=>{
        const rows=cube.axes[axis].flatMap(name=>{
          const result=hintSummary(inputs.map(x=>x[name]))
          return result ? [{name,...result}] : []
        })
        return {rows,stat:stat(rows.map(r=>r.gain),total.gain,'Gain')}
      })
      probes[key]={...total,groups}
      const common=hintSummary(parts.map(x=>x[2][key]))
      if(common) matched[key]=common
    }
    return {name,method:[...new Set(parts.map(x=>x[0]))].join(' · '),probes,matched}
  }).filter(r=>Object.keys(r.probes).length)
  const premise=rows.filter(r=>r.probes.p)
  const verdict=premise.length ? 'Premise hint gains in points across eligible questions are '+premise.map(r=>r.name+' '+pp(r.probes.p.gain)).join(', ')+'.' : 'No premise hints qualify for this combination.'
  const caveat=(card.id==='hints-acquired'?'All five editors and the gold control passed direct recall on the training prompt. ':'')+
    'Hint coverage varies. Compare hint types on shared questions where available. Each format keeps its own unhinted winner.'
  return rows.length ? <HintCard {...props} card={{...card,rows,verdict,caveat,counts:null}}/> :
    <article id={'q-'+card.id} className="rh-card pk-card"><Header card={card} {...props}/><p>No eligible hints in this selection.</p></article>
}

export function ModalityCard({section,card,number,cube,edit,evaluation}) {
  const cells=selection(cube,edit,evaluation)
  const {id}=card
  if(id.startsWith('hints-')) return <HintView {...{section,card,number,cells,cube}}/>
  const method=methods.indexOf(card.method)
  const family=id==='editor-families', pre=id==='assertions-pre'
  const headings=family?['Fine-tuning','Locate and edit']:id==='assertions-method'?['Concept','Role']:[card.method||'Peak','In-context']
  const keys=metrics[id] || (id.startsWith('assertions-') ? ['ac','role'] : summary)
  const read=(key,group='All')=>score(cells,key,group,method,family)
  const groupRows=group=>keys.map(k=>read(k,group)).filter(Boolean)
  let rows=groupRows('All')
  const axis=id.split('-')[1]
  const matched=id==='peak-edit'||id==='peak-fmtgroup'
  const detailAxes=pairedAxes.filter(k=>k!=='box'||!['roles','concepts','assertions','axioms'].includes(section))
  let detail=[]
  if(matched){
    rows=single.map(fmt=>{
      const set=selection(cube,id==='peak-edit'?fmt:edit,id==='peak-edit'?evaluation:fmt)
      detail.push({title:formats[fmt],rows:summary.map(k=>score(set,k,'All',-1,false,true)).filter(Boolean)})
      return {...score(set,'overall','All',-1,false,true),name:formats[fmt]}
    })
  }
  if(id==='assertions-method'){
    rows=methods.flatMap((name,i)=>{
      const a=score(cells,'ac','All',i), b=score(cells,'role','All',i)
      if(!a||!b) return []
      detail.push({title:name,rows:[a,b]})
      return [{...a,name,right:b.left,gap:a.left-b.left,n:pair(a.n,b.n)}]
    })
  }
  if(id==='axioms-types'){
    rows=summary.filter(k=>!['general','invariance','reasoning','conceptual','relational','overall'].includes(k)).flatMap(k=>{
      const points=cube.axes.box.map(b=>read(k,b))
      if(!points.every(Boolean)) return []
      const span=key=>Math.max(...points.map(p=>p[key]))-Math.min(...points.map(p=>p[key]))
      const left=span('left'), right=span('right')
      detail.push({title:labels[k],rows:points.map((p,i)=>({...p,name:cube.axes.box[i]}))})
      return [{...read(k),winners:null,left,right,gap:left-right}]
    }).sort((a,b)=>b.left-a.left)
  }
  const special=matched||id==='axioms-types'||id==='assertions-method'
  if(id==='axioms-roles') detail.push({title:'Only edited chain axioms',rows:['ar','strict'].map(k=>read(k)).filter(Boolean)})
  if(id==='roles-acquired'||id==='roles-edits'){
    const verified=id==='roles-acquired'
    detail.push({title:verified?'Passing background checks':'Direct recall by edited axiom',rows:prefix(verified?'verified':'rdirect',roleKeys).map(k=>read(k)).filter(Boolean)})
  }
  if(family) {
    detail.push({title:'Question types',rows:summary.filter(k=>!['direct','general','overall'].includes(k)).map(k=>read(k)).filter(Boolean)})
    for(const k of familyKeys) detail.push({title:labels[k]+' by method',individual:true,rows:methods.map((name,i)=>({...score(cells,k,'All',i),name}))})
  }
  const order=cube.axes[axis] && !special ? [axis,...detailAxes.filter(x=>x!==axis)] : detailAxes
  const split=order.map(k=>({key:k,groups:cube.axes[k].map(name=>({name,rows:groupRows(name)})).filter(g=>g.rows.length)}))
  const headline=verdict(rows,id,headings)
  const primary = !special && cube.axes[axis] && ['peak','assertions'].includes(section)
  const primaryRows = primary ? split[0].groups.map(g => ({
    ...(g.rows.find(r=>r.name===labels.overall)||g.rows[0]),name:g.name
  })) : []
  if (primary) {
    detail.push(...split[0].groups.map(g=>({title:g.name+' · All scores',rows:g.rows})))
  }
  const focus=keys.includes('overall')?'overall':keys.includes('premise')?'premise':null
  const reference=group=>{
    if(focus||family||id.startsWith('inv-')&&id!=='inv-overall') return read(focus||keys[0],group)?.gap
    const a=read(keys[0],group),b=read(keys.at(-1),group)
    if(a&&b) return pre?a.pre-b.pre:a.left-b.left
  }
  const baseline=reference('All')
  const notes=[],spread=[]
  if(!special&&baseline!=null&&!family){
    for(const k of detailAxes){
      const valid=cube.axes[k].map(name=>({name,gap:reference(name)})).filter(g=>g.gap!=null).sort((a,b)=>a.gap-b.gap)
      if(!valid.length) break
      const item=g=>g.name+' ('+pp(g.gap)+')'
      notes.push(valid.length===1?'Only '+valid[0].name+' qualifies.':'From '+item(valid[0])+' to '+item(valid.at(-1))+'.')
      spread.push(stat(valid.map(g=>g.gap),baseline))
    }
  }
  const contrast=focus||id.startsWith('inv-')&&id!=='inv-overall' ? metricName(focus||keys[0])+' minus in-context gold' :
    metricName(keys[0])+' minus '+metricName(keys.at(-1))+(pre?' before editing':' at peak')
  let answer=headline
  if(family) {
    for(const k of pairedAxes) {
      const results=familyKeys.map(metric=>{
        const vals=cube.axes[k].map(group=>read(metric,group)?.gap).filter(Number.isFinite)
        const reference=read(metric).gap
        return stat(vals,reference)
      })
      notes.push(results.every(s=>s.trends[0].same===s.n) ? 'All three family leads hold in every group.' : 'Some groups reverse or tie an overall family lead.')
      spread.push({label:'Family gap',labels:familyKeys.map(metricName),n:results[0].n,sd:results.map(s=>s.sd[0]),trends:results.map(s=>s.trends[0])})
    }
  }
  if(primary){
    const scores=split[0].groups.map(g=>({name:g.name,point:g.rows.find(r=>r.name===labels.overall)||g.rows[0]}))
    const ranked = [...scores].sort((a,b)=>a.point.gap-b.point.gap)
    const describe = g => g.name+' ('+pp(g.point.gap)+')'
    answer = (section==='peak'?'The overall gap':'The concept assertion gap')+' versus in-context gold ranges from '+describe(ranked[0])+' to '+describe(ranked.at(-1))+' points.'
    if(section==='assertions') {
      const roles = split[0].groups.map(g=>g.rows[1]?.gap).filter(Number.isFinite)
      if(roles.length) answer += ' For roles it ranges from '+pp(Math.min(...roles))+' to '+pp(Math.max(...roles))+' points.'
    }
  }
  return <article id={'q-'+id} className="rh-card pk-card">
    <Header {...{number,section}} card={{...card,question:currentQuestion(card,edit,evaluation)}}/>
    <p className="rh-verdict">{answer}</p>
    {matched && <p className="pk-tip">This question varies one format on the same eligible questions across all nine combinations.</p>}
    {family && <p className="pk-tip">Equal weight per method. Fine-tuning includes FT, LoRA and LoCo. Locate and edit includes AlphaEdit and ROME.</p>}
    {id==='axioms-types' && <p className="pk-tip">Values are the range across boxes in percentage points. RBox paraphrases can also change the expected wording.</p>}
    {id==='roles-acquired' && <p className="pk-tip">All five editors and the gold control had to answer the direct training prompt correctly.</p>}
    {id==='inv-overall' && <p className="pk-tip">The comparison excludes revision-only retraction.</p>}
    {pre && <p className="pk-tip">Revision before filtering existing target answers. The evaluation format determines the original answers scored.</p>}
    {section==='propositional' && <p className="pk-tip">Modus ponens always targets True and modus tollens targets False. Answer bias can contribute to this gap.</p>}
    {primary && section==='assertions' && <p className="pk-tip">Concept assertions are shown first. Expand each group for role assertions.</p>}
    {method>=0 && <p className="pk-tip">Model ranking · {cube.axes.model.map(name=>({name,score:read('overall',name).left})).sort((a,b)=>b.score-a.score).map(m=>m.name+' '+pct(m.score)).join(' · ')}</p>}
    {rows.length>0 && <Table heading={primary?axes[axis]:'Metric'} rows={primary?primaryRows:rows} headings={headings} pre={pre}/>}
    {notes.length>0 && <><p className="pk-tip">{family?"Fine-tuning minus locate and edit":contrast} · percentage points</p><VariationNotes card={{id:'modality',notes,spread}}/></>}
    {!special && !primary && split.map(({key,groups})=>groups.length>0 && <Breakdown key={key} title={axes[key]+' · Compare scores'}>
      {groups.map(g=><Table key={g.name} heading={g.name} rows={g.rows} headings={headings} pre={pre}/>)}
    </Breakdown>)}
    {detail.map(g=>g.rows.length>0 && <Breakdown key={g.title} title={g.title}>
      <Table rows={g.rows} headings={g.individual?['Method','In-context']:id==='assertions-method'?['Method','In-context']:headings}/>
    </Breakdown>)}
  </article>
}
