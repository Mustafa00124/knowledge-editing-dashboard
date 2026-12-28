import { useRef, useState } from 'react'
import { names } from './Sid2Results.jsx'

function Evidence({ evidence, reason }) {
  if (!evidence && !reason) return null
  const { corpus, web, why, claim, caution, article } = evidence || {}
  return <details className="sr-evidence">
    <summary>Evidence for the storage estimate</summary>
    {claim && <p>{claim}</p>}
    {reason && <p>{reason}</p>}
    {why && why !== reason && <p>{why}</p>}
    {caution && <p className="sr-caution">{caution}</p>}
    {corpus?.length > 0 && <>
      <h4>Corpus counts via infini-gram</h4>
      <table className="sr-probes">
        <thead><tr><th>Search terms</th><th>Dolma 1.7</th><th>RedPajama</th></tr></thead>
        <tbody>{corpus.map(({ query, count, redpajama }) => <tr className="sr-count" key={query}>
          <td><code>{query}</code></td>
          <td>{count == null ? 'Unavailable' : count.toLocaleString()}</td>
          <td>{redpajama == null ? <span aria-label="Not queried">—</span> : redpajama.toLocaleString()}</td>
        </tr>)}</tbody>
      </table>
      <p className="sr-caption">RedPajama checks the query with the higher Dolma count, or the first in a tie. A dash means the query was skipped.</p>
      <h4>Wikipedia article check</h4>
      {article ? <>
        <a href={article.url} target="_blank" rel="noopener noreferrer">
          {decodeURIComponent(article.url.split('/wiki/').at(-1)).replaceAll('_', ' ')}
        </a>
        <p>Checked {article.terms.map(t => '“' + t + '”').join(', ')}. {article.hits} {article.hits === 1 ? 'match' : 'matches'}.</p>
        {article.note && <p>{article.note}</p>}
      </> : <p className="sr-caption">No full article check available for this question.</p>}
    </>}
    {web?.length > 0 && <h4>Web searches</h4>}
    {web?.map(s => <div className="sr-web" key={s.query}>
      <span>{s.query}</span>
      {s.urls?.length ? <details>
        <summary>{s.reviewed} sampled</summary>
        {s.urls.map((url,i) => <a key={url} href={url} title={url} target="_blank" rel="noopener noreferrer">
          {i + 1}. {url.split('/')[2]}
        </a>)}
      </details> : <small>No results sampled</small>}
    </div>)}
    <p className="sr-caption">The storage label is an estimate. Finding two terms together cannot establish
      whether a model memorized this answer.</p>
  </details>
}

const roles = {
  premise: 'Premise', rule: 'Rule', intermediate: 'Intermediate conclusion', conclusion: 'Conclusion',
}

export function countLabel(links) {
  const premises = links.filter(s => s.kind === 'premise' || s.kind === 'fact').length
  const rules = links.filter(s => s.kind === 'rule').length
  return `${premises} premise${premises === 1 ? '' : 's'} · ${rules} rule${rules === 1 ? '' : 's'}`
}

function Steps({ steps, selected, expansion }) {
  return <ol className="sr-proof" aria-label="Reasoning steps">
    {steps.map((step, i) => {
      const changed = step.key === selected
      return <li key={step.key || step.kind} data-kind={step.kind} data-changed={changed || undefined}>
        <span className="sr-step-n" aria-hidden="true">{i + 1}</span>
        <div>
          <div className="sr-step-role">
            {roles[step.kind]}
            {changed && <span className="sr-step-edit">{expansion ? 'Supplied' : 'Edited'}</span>}
          </div>
          {step.label && <span className="sr-outcome-label">{step.label} · </span>}
          <span className="sr-step-text">{step.text}</span>
        </div>
      </li>
    })}
  </ol>
}

export default function Sid2Chain({ record }) {
  const dialog = useRef(null)
  const [selected, select] = useState(null)
  const expansion = record.operation === 'expansion'
  const paths = record.paths
  const base = expansion ? 'complete' : 'before'
  const opening = paths?.[base]
  if (!opening) {
    const active = expansion ? 'p1' : 'before'
    const core = record.interventions.map(e => ({ kind: e.key === 'rule' ? 'rule' : 'premise' }))
    const required = record.fixed_knowledge?.filter(x => x.applies_to.includes(active)) || []
    return <span className="sids-chip">{countLabel([...core, ...required])}</span>
  }
  const steps = (!expansion && selected && paths[selected]) || opening
  const options = [{key: null, label: expansion ? 'All links supplied' : 'Original'},
    ...record.interventions.map(({key}) => ({
      key, label: (expansion ? 'Supply ' : 'Edit ') + names[key].toLowerCase(),
    }))]
  return <>
    <button type="button" className="sids-chip sr-chain-button" aria-haspopup="dialog"
      title={expansion ? 'Show the complete expansion proof' : 'Show the original proof and each edited proof'}
      onClick={() => { select(null); dialog.current.showModal() }}>
      {countLabel(opening)} <span aria-hidden="true">↗</span>
    </button>
    <dialog className="sids-caveat-dialog sr-chain-dialog" ref={dialog} aria-label="Reasoning chain"
      onClick={e => { if (e.target === e.currentTarget) dialog.current.close() }}>
      <div className="modal sids-chain-modal">
        <div className="modal-header">
          <div className="modal-title-group">
            <h2>How the answer follows</h2>
            <span className="sids-info-tag">{record.title}</span>
          </div>
          <button type="button" className="btn-plain" aria-label="Close" onClick={() => dialog.current.close()}>✕</button>
        </div>
        <div className="modal-body">
          <div className="sr-proof-tabs" role="group" aria-label="Choose a proof">
            {options.map(({ key, label }) => <button key={key || base} type="button" aria-pressed={selected === key}
              onClick={() => select(key)}>{label}</button>)}
          </div>
          <div className="sr-proof-info" aria-live="polite">
            <span>{expansion ? 'Complete expansion' : selected ? 'After editing ' + names[selected].toLowerCase() : 'Before revision'}</span>
            <strong>{countLabel(steps)}</strong>
          </div>
          <Steps steps={steps} selected={selected} expansion={expansion} />
          <Evidence evidence={record.evidence} reason={record.storage_reason} />
        </div>
      </div>
    </dialog>
  </>
}
