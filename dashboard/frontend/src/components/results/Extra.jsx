import { ReportLink as Link, expand } from './ModalityTabs.jsx'
import { PaperBadge } from './PaperRatings.jsx'
import { Bar } from './PeakPerformance.jsx'
import { extraMethods, extraScores } from './extraScores.js'

const metrics = {overall:'Overall',direct:'Direct',invariance:'Invariance',reasoning:'Reasoning',derived:'DL reasoning',propositional:'Propositional',locality:'Locality'}
const signed = x => (+x.toFixed(1)>0?'+':'')+(+x.toFixed(1)).toFixed(1)

function Scores({rows,title}) {
  return <table className="pk-table pk-box"><thead><tr>
    <th scope="col">{title}</th><th scope="col">Caveat</th><th scope="col">Untagged</th><th scope="col">Gap (pp)</th>
  </tr></thead><tbody>{rows.filter(Boolean).map(r=><tr key={r.name}>
    <th scope="row">{r.name} <span className="pk-coverage">{r.n}</span></th>
    <Bar value={r.tag}/><Bar value={r.clean} gold/><td>{signed(r.gap)}</td>
  </tr>)}</tbody></table>
}

export function ExtraCard({card,section,edit,evaluation,cube,number}) {
  const records=card.id==='extra-records'
  const row=(name,group='All',metric='overall',method=-1)=>{
    const v=extraScores(section,card.id,expand(edit),expand(evaluation),metric,group,method)
    return v && {name,...v}
  }
  const focus=row('Five-method mean')
  const groups=(records?['ABox','TBox']:cube.axes.op).map(g=>row(g,g)).filter(Boolean)
  const split=groups.some(r=>r.gap>0)&&groups.some(r=>r.gap<0)
  const subject=records?'Tagged records':'Tagged DL questions'
  const lead=Math.abs(focus.gap)<2?'Little difference overall. ':subject+' score '+Math.abs(focus.gap).toFixed(1)+' pp '+(focus.gap<0?'lower':'higher')+'. '
  const methods=[...extraMethods,'In-context gold'].map((m,i)=>row(m,'All','overall',i))
  return <article id={'q-'+card.id} className="rh-card pk-card">
    <header><h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
      <Link to={'?section=extra&question='+card.id}>{card.question}</Link></h2>
      <span className="pk-coverage">{focus.n} {records?'records':'matched records'}</span></header>
    <p className="rh-verdict">{lead}{split?'The direction flips. ':''}{groups.map(r=>r.name+' '+signed(r.gap)+' pp').join(' · ')}</p>
    <p className="pk-tip">{records?'Only ABox and TBox revision have record caveats. Each box counts equally.':'We compare tagged and untagged DL questions answered by the same model on the same ABox record. The revision sample is small.'} Gaps subtract untagged scores from tagged scores.</p>
    <Scores title={records?'Overall score':'DL reasoning'} rows={[focus,...groups,methods[5]]}/>
    <p className="pk-tip">Counts show {records?'tagged vs untagged records':'records with both question types'}. The mean weights all five editing methods equally. Caveats flag possible ambiguity and exceptions. These comparisons cannot establish causation.</p>
    {records && <details className="rh-how"><summary>Which metrics differ?</summary><Scores title="Metric" rows={Object.entries(metrics).map(([k,v])=>row(v,'All',k))}/></details>}
    {['model','topic'].map(axis=><details key={axis} className="rh-how"><summary>Compare by {axis}</summary>
      <Scores title={axis==='model'?'Model':'Topic'} rows={cube.axes[axis].map(g=>row(g,g))}/>
      {records && axis==='topic' && <p className="pk-tip">Only topics with both groups in both boxes count.</p>}
    </details>)}
    <details className="rh-how"><summary>Compare editing methods</summary><Scores title="Method" rows={methods}/></details>
  </article>
}
