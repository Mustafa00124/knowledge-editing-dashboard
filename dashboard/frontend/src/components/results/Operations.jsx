import { ReportLink as Link, formats, single } from './ModalityTabs.jsx'
import { PaperBadge } from './PaperRatings.jsx'
import { Bar } from './PeakPerformance.jsx'
import { operationScores, labels, types, axes } from './operationScores.js'

const signed=x=>(+x.toFixed(1)>0?'+':'')+(+x.toFixed(1)).toFixed(1)
const interval=r=>r.ci.map(signed).join(' to ')
const leads=x=>Math.abs(x)<.05?'Neither leads':(x>0?'Expansion':'Revision')+' leads by '+Math.abs(x).toFixed(1)+' pp'

function Table({rows,title,spread=false}){
  return <table className="pk-table pk-box"><thead><tr><th>{title}</th><th>Expansion</th><th>Revision</th><th>Gap (pp)</th></tr></thead>
    <tbody>{rows.map(r=><tr key={r.name}>
      <th scope="row">{r.name}<span className="pk-coverage">{r.n}</span></th>
      {spread?<><td>{r.a.toFixed(1)}</td><td>{r.b.toFixed(1)}</td></>:<><Bar value={r.a}/><Bar value={r.b} gold/></>}
      <td>{signed(r.gap)}{r.ci&&<span className="pk-coverage">{interval(r)}</span>}</td>
    </tr>)}</tbody></table>
}

export function OperationsCard({card,section,cube,edit,evaluation,number}){
  const {score,by,spread,ranked}=operationScores(section,cube,edit,evaluation)
  const mode=card.metric
  const focus=mode==='reasoning'?'reasoning':'overall'
  const main=score(focus)
  const gold=mode==='context'
  const stable=mode==='consistency'
  const top=ranked[0]
  let verdict,note,rows
  if(stable){
    const avg=spread()
    rows=Object.keys(axes).map(axis=>({name:axes[axis],...spread(types,[axis])}))
    const wins=types.filter(k=>spread([k]).gap<0).length
    verdict=(Math.abs(avg.gap)<.1?'Similar average variation.':(avg.gap<0?'Expansion':'Revision')+' varies less on average.')+' Expansion has the lower spread for '+wins+' of 8 question types.'
    note='Lower is steadier. For each question type we calculate the standard deviation of scores across groups, then average the eight SDs. The first row weights all four factors equally.'
    rows.unshift({name:'Mean SD',...avg})
  }else if(mode==='types'){
    const strong=ranked.filter(r=>r.ci[0]>0).length, weak=ranked.filter(r=>r.ci[1]<0).length
    verdict='Expansion leads on '+strong+' types and revision on '+weak+' with intervals excluding zero. The largest gap is in '+top.name.toLowerCase()+' ('+signed(top.gap)+' pp).'
    note='Sorted by absolute gap. The remaining '+(8-strong-weak)+' intervals include zero. RBox paraphrases can change the expected answer wording, which may influence this comparison.'
    rows=ranked
  }else if(gold){
    const g=score(focus,'All',true)
    verdict=(main.gap*g.gap<0?'The direction reverses. ':'')+'Expansion minus revision is '+signed(main.gap)+' pp for parameter editing and '+signed(g.gap)+' pp for in-context gold.'
    note='The same eligible questions contribute to both approaches. Intervals below apply only to parameter editing.'
    rows=[{...main,name:'Five-method mean'},{...g,name:'In-context gold'}]
  }else if(mode==='reasoning'){
    verdict='DL reasoning favors '+(score('derived').gap>0?'expansion':'revision')+' by '+Math.abs(score('derived').gap).toFixed(1)+' pp. The propositional gap is '+signed(score('propositional').gap)+' pp.'
    note='Conceptual and relational rows break down DL reasoning. Their mix can differ across operations.'
    rows=['reasoning','derived','conceptual','relational','propositional'].map(k=>score(k))
  }else{
    verdict=leads(main.gap)+' overall. The 95% interval '+(main.ci[0]*main.ci[1]<=0?'includes':'excludes')+' zero.'
    note='Direct recall, generalization and locality each count for one third. Generalization gives equal weight to invariance and reasoning.'
    rows=['overall','direct','general','invariance','reasoning','locality'].map(k=>score(k))
  }
  const formatsTable=mode==='overall'||mode==='types' ? single.flatMap(e=>single.map(f=>({
    name:formats[e]+' → '+formats[f],...operationScores(section,cube,e,f)
  }))) : []
  const detailKey=mode==='types'?top.k:focus
  return <article id={'q-'+card.id} className="rh-card pk-card">
    <header><h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
      <Link to={'?section=operations&question='+card.id}>{card.question}</Link></h2>
      {!stable&&<span className="pk-coverage">{main.n} records</span>}</header>
    <p className="rh-verdict">{verdict}</p><p className="pk-tip">{note}</p>
    <Table title={stable?'SD (pp)':gold?'Approach':'Metric'} rows={rows} spread={stable}/>
    {stable?<details className="rh-how"><summary>Consistency by question type</summary>
      <Table title="Mean SD (pp)" spread rows={types.map(k=>({name:labels[k],...spread([k])}))}/></details>:<>
      <p className="pk-tip">Counts show expansion vs revision records. Ranges below gaps give 95% bootstrap intervals.</p>
      {mode==='overall'&&<details className="rh-how"><summary>All nine edit → evaluation combinations</summary>
        <Table title="Edit → evaluation" rows={formatsTable.map(f=>({...f.score('overall'),name:f.name}))}/></details>}
      {mode==='types'&&<details className="rh-how"><summary>Which findings persist across formats?</summary>
        <p className="pk-tip">Counts across nine combinations whose 95% intervals favor each operation or include zero. Combinations share records.</p>
        <table className="pk-table pk-box"><thead><tr><th>Question type</th><th>Expansion</th><th>Revision</th><th>Unclear</th></tr></thead>
        <tbody>{ranked.map(r=>{
          const cis=formatsTable.map(f=>f.score(r.k).ci)
          const a=cis.filter(c=>c[0]>0).length,b=cis.filter(c=>c[1]<0).length
          return <tr key={r.k}><th>{r.name}</th><td>{a}</td><td>{b}</td><td>{9-a-b}</td></tr>
        })}</tbody></table></details>}
      {gold&&<details className="rh-how"><summary>In-context gold by question type</summary><Table title="Question type" rows={types.map(k=>score(k,'All',true))}/></details>}
      {Object.entries(axes).filter(([axis])=>!gold||axis!=='method').map(([axis,name])=>{
        const data=by(detailKey,axis,gold)
        const flips=data.filter(r=>r.gap*score(detailKey,'All',gold).gap<0).length
        return <details className="rh-how" key={axis}><summary>{name} · {gold?'In-context gold':labels[detailKey]} · {flips}/{data.length} reversals</summary>
          <Table title={name} rows={data}/></details>
      })}
    </>}
  </article>
}
