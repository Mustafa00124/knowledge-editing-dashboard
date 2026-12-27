import { PaperBadge } from './PaperRatings.jsx'
import { ReportLink as Link, expand } from './ModalityTabs.jsx'
import { Bar } from './PeakPerformance.jsx'

const methods = ['FT','LoRA','LoCo','AlphaEdit','ROME','In-context']
const models = ['Llama 8B','Qwen 4B','SmolLM 3B']
const mean = xs => xs.reduce((a,b)=>a+b,0)/xs.length
const pct = x => x==null?'—':x.toFixed(1)+'%'
const signed = x => (x>0?'+':'')+x.toFixed(1)
const range = xs => [...new Set([Math.min(...xs),Math.max(...xs)])].join('–')
const best = row => row.values.slice(0,5).indexOf(Math.max(...row.values.slice(0,5)))
const gap = row => row.values[best(row)]-row.values[5]
const titles = {overall:'Overall',direct:'Direct',general:'Generalization',invariance:'Invariance',reasoning:'Reasoning',
  locality:'Locality',propositional:'Propositional',derived:'Premise questions',joint:'Joint',conditional:'Conditional',
  first:'Revise first',second:'Revise second',forward:'Forward','paired-first':'Revise first','paired-second':'Revise second',
  paired:'Both directions',complete:'All four',openSet:'Both open questions'}

function Matrix({rows, heading='Method'}) {
  if (!rows.length) return null
  return <table className="pk-table pk-box pk-logical">
    <thead><tr><th scope="col">{heading}</th>{rows.map(r=><th key={r.name} scope="col">{r.name}
      <span className="pk-coverage">n={r.n}</span></th>)}</tr></thead>
    <tbody>{methods.map((name,i)=><tr key={name} className={i===5?'pk-depth-0':''}>
      <th scope="row">{name}</th>{rows.map(r=><td key={r.name}>
        {i<5 && r.values[i]===r.values[best(r)]?<strong className="br-best">{pct(r.values[i])}</strong>:pct(r.values[i])}
      </td>)}</tr>)}</tbody>
  </table>
}

function Comparison({rows}) {
  return <table className="pk-table pk-box">
    <thead><tr><th scope="col">Measure</th><th scope="col">Best method</th><th scope="col">In-context</th><th scope="col">Gap (pp)</th></tr></thead>
    <tbody>{rows.map(r=><tr key={r.name}>
      <th scope="row">{r.name}<span className="pk-winner">{methods.slice(0,5).filter((_,i)=>r.values[i]===r.values[best(r)]).join(' · ')}</span>
        <span className="pk-coverage">n={r.n}</span></th>
      <Bar value={r.values[best(r)]}/><Bar value={r.values[5]} gold/><td>{signed(gap(r))}</td>
    </tr>)}</tbody>
  </table>
}

function Bias({section,edit}) {
  const rows = group => ['Pre-edit',...methods].flatMap(name=>{
    const a=expand(edit).map(e=>section.bias[e][group]?.[name]).filter(Boolean)
    return a.length?[{name, n:range(a.map(v=>v[4])),values:[0,1,2,3].map(i=>mean(a.map(v=>v[i])))}]:[]
  })
  const all=rows('All')
  const [before,...editors]=all
  const after=editors.slice(0,5)
  const table = values => <table className="pk-table pk-box pk-logical">
    <thead><tr><th scope="col">Condition</th><th scope="col">Yes on No</th><th scope="col">No on Yes</th><th scope="col">Yes twice</th><th scope="col">Both right</th></tr></thead>
    <tbody>{values.map(r=><tr key={r.name}><th scope="row">{r.name}</th>{r.values.map((v,i)=><td key={i}>{pct(v)}</td>)}</tr>)}</tbody>
  </table>
  return <>
    <p className="rh-verdict">{after.filter(r=>r.values[0]>r.values[1]).length} of 5 methods make more false Yes than false No errors. Before editing, the false Yes rate is {pct(before.values[0])}. After editing it ranges from {pct(Math.min(...after.map(r=>r.values[0])))} to {pct(Math.max(...after.map(r=>r.values[0])))}.</p>
    <p className="pk-tip">Yes/no diagnostic · Uses the selected edit format and {before.n} matched model–question pairs regardless of evaluation format. Each question has one Yes target and one No target. We exclude joint questions because all 20 target No.</p>
    {table(all)}
    <p className="pk-tip">Yes on No counts a Yes verdict when the revised target is No. Yes twice counts the same model answering Yes to both versions. Pre-edit responses are compared with revised targets, so keeping the original answer can look like bias.</p>
    <details className="rh-how"><summary>By model and how to interpret these rates</summary>
      <p>Only the edit prompt must be non-target. Filtering on the original evaluation answer would bias this check. Rates count matched pairs equally. Unclear or other answers do not count as Yes or No. These figures alone cannot separate a response preference from failure to revise an old belief.</p>
      {models.map(m=><div key={m}><h4>{m} · n={rows(m)[0]?.n}</h4>{table(rows(m))}</div>)}
    </details>
  </>
}

export function BeliefCard({card,section,edit,evaluation,number}) {
  const cells=expand(edit).flatMap(e=>expand(evaluation).map(f=>section.cells[e+'-'+f]))
  function get(key, group='All',name=titles[key]) {
    const values=cells.map(c=>c[key]?.[group]).filter(Boolean)
    if (!values.length) return null
    return {name,values:methods.map((_,i)=>mean(values.map(v=>v[i]))),n:range(values.map(v=>v[9])),
      records:range(values.map(v=>v[7])),questions:range(values.map(v=>v[8]))}
  }
  const collect=(keys,group)=>keys.map(k=>get(k,group)).filter(Boolean)
  const byModel=k=>models.map(m=>get(k,m,m)).filter(Boolean)
  const id=card.id.slice(7)
  const premise=get('derived')
  const all=get('overall')
  const directions=['paired-first','paired-second','paired']
  const complete=evaluation==='open'?'openSet':'complete'
  const keys={methods:['overall','derived'],models:['derived'],types:['joint','conditional','forward'],direction:directions,consistent:[complete]}[id]
  const rows=keys?collect(keys):[]
  const focus=rows[0]||premise
  let verdict, note, content
  if(id==='methods'){
    verdict=methods[best(all)]+' leads overall at '+pct(all.values[best(all)])+' versus '+pct(all.values[5])+' in context. On premise questions alone, '+methods[best(premise)]+' leads parameter editing at '+pct(premise.values[best(premise)])+' versus '+pct(premise.values[5])+' in context.'
    note='Overall averages direct recall, generalization and locality. Premise questions isolate reasoning about what must change when two facts support the old conclusion.'
    content=<><Matrix rows={rows}/><details className="rh-how"><summary>Direct recall, generalization and locality</summary>
      <Matrix rows={collect(['direct','general','locality'])}/><Matrix rows={collect(['invariance','reasoning','propositional'])}/></details></>
  } else if(id==='models'){
    const scores=byModel('derived')
    const gaps=scores.map(gap)
    const sd=Math.sqrt(mean(gaps.map(v=>(v-mean(gaps))**2)))
    verdict='The best parameter method beats in-context editing on premise questions for '+gaps.filter(v=>v>0).length+' of '+scores.length+' models. Gaps range from '+signed(Math.min(...gaps))+' to '+signed(Math.max(...gaps))+' points.'
    note='Model gap SD '+sd.toFixed(1)+' points · '+gaps.filter(v=>v*gap(premise)<0).length+' reversals · '+gaps.filter(v=>Math.abs(v)<=2).length+' within two points.'
    content=<><Comparison rows={scores}/><Matrix rows={scores}/><details className="rh-how"><summary>Overall scores by model</summary><Matrix rows={byModel('overall')}/></details></>
  } else if(id==='types'){
    const ranked=[...rows].sort((a,b)=>b.values[best(b)]-a.values[best(a)])
    const winner=ranked[0]
    const wins=models.filter(m=>{
      const group=collect(keys,m)
      return group.find(r=>r.name===winner.name)?.values[best(group.find(r=>r.name===winner.name)||winner)]===Math.max(...group.map(r=>r.values[best(r)]))
    }).length
    verdict=winner.name+' questions score highest at '+pct(winner.values[best(winner)])+' and lead or tie on '+wins+' of 3 models. '+ranked.at(-1).name+' questions score lowest at '+pct(ranked.at(-1).values[best(ranked.at(-1))])+'.'
    note='Joint asks if both old premises can still hold. Conditional fixes one premise and asks how the other changes. Forward asks for a consequence of the edit.'
    content=<><Comparison rows={rows}/><Matrix rows={rows}/></>
  } else if(id==='direction' && rows.length) {
    const [first,second]=rows
    const lead=methods.slice(0,5).filter((_,i)=>second.values[i]>first.values[i]).length
    verdict=lead+' of 5 methods do better revising the second premise. In-context gold scores '+pct(first.values[5])+' on the first and '+pct(second.values[5])+' on the second.'
    note='Only model–record pairs with both directions qualify. The first premise typically links the subject to an intermediate fact. The second links that fact to the conclusion. The questions differ in wording and answer options, so a gap alone does not establish a positional bias.'
    content=<Matrix rows={rows}/>
  } else if(id==='consistent'){
    const r=rows[0]
    verdict=methods[best(r)]+' gets '+(complete==='complete'?'all four questions':'both available open questions')+' right on '+pct(r.values[best(r)])+' of cases after weighting records equally. In-context gold reaches '+pct(r.values[5])+'.'
    note='The same method and model must answer every eligible question in the set correctly. Each yes/no direction that qualifies must be correct. Only complete sets count.'
    content=<><Comparison rows={rows}/><Matrix rows={byModel(complete)}/><details className="rh-how"><summary>All methods on complete sets</summary><Matrix rows={rows}/></details></>
  }
  return <article id={'q-'+card.id} className="rh-card pk-card">
    <header><h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
      <Link to={'?section=belief&question='+card.id}>{card.question}</Link></h2>
      {id!=='bias' && rows.length>0 && <span className="pk-coverage">{focus.records} records</span>}</header>
    {id==='bias'?<Bias section={section} edit={edit}/>:!rows.length?
      <p className="rh-verdict">Open questions only test revising the second premise. Select MCQ or Yes/no to compare both directions.</p>:
      <><p className="rh-verdict">{verdict}</p><p className="pk-tip">{note}</p>{content}
      <p className="pk-tip">n counts {['direction','consistent'].includes(id)?'matched model–record pairs':'model–question pairs'}. Blue highlights the highest parameter score. Each record has equal weight.</p>
      {['types','direction'].includes(id)&&<details className="rh-how"><summary>Compare methods within each model</summary>
        {models.map(m=><Matrix key={m} heading={m} rows={collect(keys,m)}/>)}</details>}
      </>}
  </article>
}
