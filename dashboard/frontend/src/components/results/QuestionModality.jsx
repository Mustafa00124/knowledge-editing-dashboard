import { PaperBadge } from './PaperRatings.jsx'
import { ReportLink as Link, expand, formats, single } from './ModalityTabs.jsx'

const metrics = {
  overall:'Overall', direct:'Direct recall', general:'Generalization', invariance:'Invariance',
  shared:'Invariance without retraction', paraphrase:'Paraphrase', contextual:'Contextual',
  cross_lingual:'Cross-lingual', functional:'Old answer retraction', reasoning:'Reasoning',
  derived:'DL reasoning', propositional:'Propositional', locality:'Locality',
  unrelated_near:'Near locality', unrelated_far:'Far locality'
}
const questions = [
  ['overall','How does the edit format affect each evaluation format?',
    'Matching the formats wins in all three evaluation columns. MCQ to MCQ is the strongest single combination. Open edits lead when the three evaluations count equally.'],
  ['winners','Which edit format works best for each metric?',
    'Open leads on direct recall and invariance. Reasoning is close between Open and Yes/no. Locality is nearly tied across all three formats.'],
  ['transfer','Which edit format transfers best to the other two formats?',
    'Open leads on transfer for all five methods, all three models, all ten topics and both operations. MCQ ranks second overall.'],
  ['direct','Does direct recall survive a change in question format?',
    'Transfer is asymmetric. Open edits carry over to MCQ much better than MCQ edits carry over to Open. Yes/no edits lose the most when asked for an open answer.'],
  ['invariance','Which edits survive paraphrasing, distraction and translation?',
    'Open edits lead on all three when averaging evaluation formats. MCQ edits perform especially well when evaluated with MCQs.'],
  ['reasoning','Does the best edit format differ for DL and propositional reasoning?',
    'Yes. Open leads on DL reasoning averaged across evaluations, while Yes/no leads on propositional questions. Four of five individual editors favor Yes/no for reasoning overall.'],
  ['locality','Does one edit format preserve unrelated answers better?',
    'The peak averages differ by less than half a point. MCQ has a slight lead, and all five methods favor MCQ when compared individually.']
]
export const modalitySection = {
  id:'modality', name:'Question modality',
  cards:questions.map(([metric,question,verdict])=>({id:'modality-'+metric,metric,question,verdict}))
}
const jointQuestions = [
  ['general','Does combining formats improve generalization to new questions?'],
  ['overall','How does Combined compare on each evaluation format?'],
  ['winners','Which edit works best for each metric?'],
  ['transfer','Which individual edits transfer to unseen formats?'],
  ['direct','Does Combined improve recall of the training questions?'],
  ['invariance','Does Combined help with paraphrasing, distraction and translation?'],
  ['functional','Does Combined help the model reject the old answer after revision?'],
  ['reasoning','Does Combined improve DL and propositional reasoning?'],
  ['locality','Does Combined preserve unrelated answers?']
]
export const combinedSection = {
  ...modalitySection,
  cards:jointQuestions.map(([metric,question])=>({id:'modality-'+metric,metric,question}))
}
const edits = cube => cube.editors ? [...single, 'combined'] : single
const methods=['FT','LoRA','LoCo','AlphaEdit','ROME']
const groups={model:'Models',topic:'Topics',op:'Operations',method:'Methods'}
const avg=xs=>xs.reduce((a,b)=>a+b,0)/xs.length
const pct=x=>x.toFixed(1)+'%'
const pp=x=>(x>=.05?'+':'')+(Math.abs(x)<.05?0:x).toFixed(1)
const cols=[...single,'average']
const metricList=['overall','direct','general','invariance','reasoning','derived','propositional','locality']
const comparedMetrics=cube=>cube.editors?[...metricList,'functional']:metricList

function value(cube,metric,e,f,group='All',method=-1) {
  const values=expand(e).flatMap(a=>expand(f).map(b=>{
    const v=cube[a+'-'+b].grid[metric]?.[group]
    return v ? (method<0?Math.max(...v.slice(0,cube.editors?.length || 5)):v[method]) : null
  }))
  return values.every(Number.isFinite)?avg(values):null
}

function transfer(cube,metric,e,group='All',method=-1) {
  return avg(single.filter(f=>e!==f).map(f=>value(cube,metric,e,f,group,method)))
}

function Scores({rows, heading, names, highlight=-1}) {
  return <table className="pk-table pk-box qm-table">
    <thead><tr><th scope="col">{heading}</th>{names.map(name=><th scope="col" key={name}>{name}</th>)}</tr></thead>
    <tbody>{rows.map(({name,xs})=><tr key={name}><th scope="row">{name}</th>
      {xs.map((x,i)=><td key={i} className={i===highlight?'qm-active':''}>
        {x==null?'—':x===Math.max(...xs)?<strong className="qm-best">{pct(x)}</strong>:pct(x)}
      </td>)}
    </tr>)}</tbody>
  </table>
}

function Matrix({cube,metric,edit,evaluation,method=-1}) {
  const choices=edits(cube)
  const labels=[...choices,'average']
  const rows=labels.map(e=>cols.map(f=>value(cube,metric,e,f,'All',method)))
  const gold=cols.map(f=>value(cube,metric,'choice',f,'All',5))
  const picked=cube[expand(edit)[0]+'-'+expand(evaluation)[0]].grid[metric].All
  return <figure className="pk-comparison">
    <figcaption><strong>{metrics[metric]}</strong><span className="pk-coverage">{picked[7]} records · {picked[9].toLocaleString()} model–question pairs</span></figcaption>
    <table className="pk-table pk-box qm-table">
      <thead><tr><th scope="col">Edit ↓ / Eval →</th>{cols.map(f=><th key={f} scope="col">{formats[f]}</th>)}</tr></thead>
      <tbody>{rows.map((row,i)=><tr key={i} className={i===choices.length?'pk-depth-0':''}>
        <th scope="row">{cube.editors && labels[i]==='average'?'Singles mean':formats[labels[i]]}</th>
        {row.map((x,j)=>{
          const best=i<choices.length && x===Math.max(...rows.slice(0,choices.length).map(r=>r[j]))
          return <td key={j} className={edit===labels[i] && evaluation===cols[j]?'qm-active':''}>
            {best?<strong className="qm-best">{pct(x)}</strong>:pct(x)}
          </td>
        })}
      </tr>)}
      <tr><th scope="row">In-context</th>{gold.map((x,j)=><td key={j}>{pct(x)}</td>)}</tr></tbody>
    </table>
    <p className="pk-tip">Bold marks the best edit in each evaluation column. In-context gold supplies the statement directly.</p>
  </figure>
}

function TransferTable({cube}) {
  return <table className="pk-table pk-box qm-table">
    <thead><tr><th scope="col">Edit</th><th scope="col">Same format</th><th scope="col">Other two</th><th scope="col">Change (pp)</th></tr></thead>
    <tbody>{single.map(e=>{
      const same=value(cube,'overall',e,e), other=transfer(cube,'overall',e)
      return <tr key={e}><th scope="row">{formats[e]}</th><td>{pct(same)}</td>
        <td><strong className="qm-best">{pct(other)}</strong></td><td>{pp(other-same)}</td></tr>
    })}</tbody>
  </table>
}

function Variation({cube,metric,cross}) {
  const options=cross?single:edits(cube)
  const score=(e,g='All',m=-1)=>cross?transfer(cube,metric,e,g,m):value(cube,metric,e,'average',g,m)
  const ranked=[...single].sort((a,b)=>score(b)-score(a))
  const [first,second]=cube.editors && !cross ? ['combined',ranked[0]] : ranked
  return <>
    <p className="pk-tip">{cross?'Transfer':'Average across evaluations'} · Variation in the {formats[first]} minus {formats[second]} gap, holding the comparison fixed across groups.</p>
    {Object.entries(groups).map(([axis,title])=>{
      const rows=(axis==='method'?(cube.editors || methods):cube.axes[axis]).map((name,i)=>({
        name, xs:options.map(e=>axis==='method'?score(e,'All',i):score(e,name))
      }))
      const gaps=rows.map(({xs})=>xs[options.indexOf(first)]-xs[options.indexOf(second)])
      const wins=rows.filter(({xs})=>xs[options.indexOf(first)]===Math.max(...xs)).length
      const sd=Math.sqrt(avg(gaps.map(x=>(x-avg(gaps))**2)))
      return <details className="rh-how" key={axis}>
        <summary>{title} · {formats[first]} leads or ties in {wins}/{rows.length} · SD {sd.toFixed(1)} pp · {gaps.filter(x=>x<0).length} reversals</summary>
        <Scores rows={rows} heading={title} names={options.map(e=>formats[e])}/>
        <p className="pk-tip">The gap ranges from {pp(Math.min(...gaps))} to {pp(Math.max(...gaps))} points. {gaps.filter(x=>Math.abs(x)<=2).length} within ±2 points. {axis==='op'?'Both operations omit retraction when calculating invariance and overall scores.':''}</p>
      </details>
    })}
  </>
}

function jointVerdict(cube,metric) {
  const cross=metric==='transfer'
  const key=cross||metric==='winners'?'overall':metric
  const score=e=>cross?transfer(cube,key,e):value(cube,key,e,'average')
  const best=[...single].sort((a,b)=>score(b)-score(a))[0]
  if(cross) return formats[best]+' leads individual edits at '+pct(score(best))+'. Combined trained on all three formats, so it has no held-out format.'
  if(metric==='winners'){
    const wins=comparedMetrics(cube).filter(k=>value(cube,k,'combined','average')>=Math.max(...single.map(e=>value(cube,k,e,'average'))))
    return 'Combined leads or ties on '+wins.length+' of '+comparedMetrics(cube).length+' metrics averaged over evaluations.'
  }
  const joint=score('combined')
  const wins=cube.editors.filter((_,i)=>value(cube,key,'combined','average','All',i)>
    Math.max(...single.map(e=>value(cube,key,e,'average','All',i)))).length
  return 'Combined reaches '+pct(joint)+' versus '+pct(score(best))+' for '+formats[best]+', the strongest individual edit ('+pp(joint-score(best))+' pp). Combined beats the best single edit for '+wins+' of '+cube.editors.length+' editors.'
}

function Generalization({cube}) {
  const options=edits(cube)
  const row=(name,method,group='All')=>({name,xs:options.map(e=>value(cube,'general',e,'average',group,method))})
  const rows=cube.editors.map((name,i)=>row(name,i))
  const pooled={name:'Editor mean',xs:options.map((_,i)=>avg(rows.map(r=>r.xs[i])))}
  const pairs=cube.axes.model.flatMap(g=>cube.editors.map((m,i)=>row(g+' · '+m,i,g)))
  const wins=pairs.filter(({xs})=>xs[3]>Math.max(...xs.slice(0,3))).length
  return <>
    <p className="pk-tip">Generalization gives equal weight to invariance and reasoning. It excludes direct recall and locality. Every row below keeps the editor fixed and averages the three evaluations equally.</p>
    <Scores heading="Editor" names={options.map(e=>formats[e])} rows={[...rows,pooled]}/>
    <p className="pk-tip">Averaging editors equally, Combined scores {pct(pooled.xs[3])} ({pp(pooled.xs[3]-Math.max(...pooled.xs.slice(0,3)))} pp versus the best single format). The peak matrix above can select a different editor for each cell.</p>
    <details className="rh-how"><summary>Combined beats every single edit in {wins} of {pairs.length} model–editor pairs</summary>
      <Scores heading="Model · editor" names={options.map(e=>formats[e])} rows={pairs}/>
    </details>
    <p className="pk-tip">This tests new questions after training on all three formats. The extra prompts change the training budget. Differences are descriptive and cannot isolate the effect of format diversity.</p>
  </>
}

export function QuestionModalityCard({card,number,cube,edit,evaluation}) {
  const {metric}=card
  const cross=metric==='transfer', winners=metric==='winners'
  const key=cross||winners?'overall':metric
  const options=cross?single:edits(cube)
  const editors=cube.editors || methods
  const names=options.map(e=>formats[e])
  const list=(keys,f)=>keys.map(k=>({name:metrics[k],xs:options.map(e=>value(cube,k,e,f))}))
  const editorMeans=keys=>keys.map(k=>({name:metrics[k],xs:options.map(e=>avg(editors.map((_,i)=>value(cube,k,e,'average','All',i))))}))
  const extra={general:['invariance','reasoning'],invariance:['shared','paraphrase','contextual','cross_lingual'],reasoning:['derived'],locality:['unrelated_near','unrelated_far']}[metric]
  const selected=value(cube,key,edit,evaluation)
  const gold=value(cube,key,edit,evaluation,'All',5)
  return <article className="rh-card pk-card" id={'q-'+card.id}>
    <header><h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
      <Link to={'?section=modality&question='+card.id}>{card.question}</Link></h2></header>
    <p className="rh-verdict">{card.verdict || jointVerdict(cube,metric)}</p>
    {winners ? <>
      <p className="pk-tip">Each column is an edit format averaged equally over all three evaluations. Bold marks the highest score in each row.</p>
      <Scores heading="Metric" names={names} rows={list(comparedMetrics(cube),'average')} highlight={options.indexOf(edit)}/>
      {cube.editors && <>
        <p className="pk-tip">Giving each editor equal weight shows whether gains at peak also hold across editors.</p>
        <Scores heading="Editor mean" names={names} rows={editorMeans(comparedMetrics(cube))} highlight={options.indexOf(edit)}/>
      </>}
      {single.map(f=><details className="rh-how" key={f}><summary>{formats[f]} evaluation only</summary>
        <Scores heading="Metric" names={names} rows={list(comparedMetrics(cube),f)} highlight={options.indexOf(edit)}/>
      </details>)}
    </> : cross ? <>
      <p className="pk-tip">Transfer is the mean of the two evaluations different from the edit format. Each edit faces a different pair of tests. Use the generalization and overall matrices to compare edits on identical evaluations.</p>
      <TransferTable cube={cube}/>
      <details className="rh-how"><summary>Transfer by metric</summary>
        <Scores heading="Metric" names={names} rows={['direct','shared','derived','locality'].map(k=>({name:metrics[k],xs:single.map(e=>transfer(cube,k,e))}))}/>
        <p className="pk-tip">These metrics use questions that change format. Overall also includes fixed-format probes.</p>
      </details>
    </> : <>
      <p className="pk-tip">{formats[edit]} edit · {formats[evaluation]} evaluation · {pct(selected)} at peak versus {pct(gold)} in context ({pp(selected-gold)} points).</p>
      <Matrix {...{cube,metric,edit,evaluation}}/>
      {cube.editors && ['locality','functional'].includes(metric) && <>
        <p className="pk-tip">{metric==='functional'?'These revision prompts ask about the original claim. They stay fixed across evaluations. Combined includes a positive yes/no training prompt, so check for a tendency to affirm both claims.':'Locality measures agreement with pre-edit answers. A single strong editor can mask losses in the others.'}</p>
        <Scores heading="Editor" names={names} rows={[...editors.map((name,i)=>({name,xs:options.map(e=>value(cube,metric,e,'average','All',i))})),{...editorMeans([metric])[0],name:'Editor mean'}]}/>
      </>}
      {metric==='general' && <Generalization cube={cube}/>}
      {extra && <>
        {metric==='invariance' && <p className="pk-tip">Retraction always uses yes/no. RBox paraphrases can also change the answer wording.</p>}
        {metric==='reasoning' && <p className="pk-tip">Propositional prompts keep their truth values. Only DL questions change evaluation format.</p>}
        <Scores heading="Evaluation mean" names={names} rows={list(metric==='reasoning'?['derived','propositional']:extra,'average')} highlight={options.indexOf(edit)}/>
        {extra.map(k=><details className="rh-how" key={k}><summary>{metrics[k]} · All combinations</summary>
          <Matrix {...{cube,edit,evaluation}} metric={k}/></details>)}
      </>}
      <details className="rh-how"><summary>Compare all {editors.length} methods on the same questions</summary>
        {editors.map((name,i)=><details className="rh-how" key={name}><summary>{name}</summary>
          <Matrix {...{cube,metric,edit,evaluation}} method={i}/></details>)}
      </details>
    </>}
    {!winners && <Variation cube={cube} metric={key} cross={cross}/>}
  </article>
}
