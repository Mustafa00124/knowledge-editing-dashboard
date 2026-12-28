import { useEffect, useRef, useState } from 'react'
import { api } from '../../api.js'
import { TabRow, modelLabel } from './SidsRecordCard.jsx'
import { LogicTag, names, ResponseDots } from './Sid2Results.jsx'
import Sid2Chain, { countLabel } from './Sid2Chain.jsx'
import './sid2.css'

const title = s => s.charAt(0).toUpperCase() + s.slice(1)
const types = {
  subsumption: 'Subsumption', existential: 'Existential restriction',
  universal: 'Universal restriction', equivalence: 'Equivalence',
  chain: 'Role chain', inverse: 'Inverse', symmetry: 'Symmetry',
  transitivity: 'Transitivity', subproperty: 'Subproperty',
}
const pick = (q, format) => format === 'open' ? q.open : q
const storageLabels = { 'stored-likely': 'Likely stored', 'derived-likely': 'Likely derived' }
const formats = { choice: 'MCQ', open: 'Open' }

function Mode({ label, value, onChange }) {
  return <label>{label} <select aria-label={label} value={value} onChange={e => onChange(e.target.value)}>
    {Object.entries(formats).map(([id, name]) => <option value={id} key={id}>{name}</option>)}
  </select></label>
}

function Knowledge({ record, edit, status }) {
  if (!status || record.operation !== 'revision') return null
  const arms = status.records[record.id]?.interventions
  const links = edit ? [edit] : record.interventions
  const states = status.models.map(m => {
    const results = links.map(e => {
      const q = arms?.[e.key]?.queries
      const scores = [q?.direct, q?.paraphrase].map(probe => probe?.audit?.[m]?.score)
      return scores.includes(1) ? true : scores.every(s => s === 0) ? false : null
    })
    return [m, results.includes(false) ? false : results.includes(null) ? null : true]
  }).filter(([, state]) => state !== null)
  if (!states.length) return null
  return <span className="sr-known" title="A prerequisite counts as known when either wording passes in this evaluation format.">
    {edit ? 'Known before editing' : 'Editable links known'}
    {states.map(([m, known]) => <span key={m} data-known={known}>
      {modelLabel(m)} {known ? '✓' : '✗'}</span>)}
  </span>
}

function Axis({ label, choices, records, field, value, change }) {
  const values = choices.map(key => ({ key, label: title(key) }))
  const counts = Object.fromEntries(choices.map(k => [k, records.filter(r => r[field] === k).length]))
  return <>
    <p className="sids-group-label">{label}</p>
    <TabRow label={label} values={values} selected={value} onSelect={change} counts={counts} />
  </>
}

function Choices({ q, show, stable = false, edits }) {
  const open = q.format === 'open'
  const changes = new Map()
  if (show && !stable) {
    for (const e of edits || []) {
      const answer = open ? e.open_reasoning_answer : e.reasoning_answer
      if (!changes.has(answer)) changes.set(answer, [])
      changes.get(answer).push(names[e.key])
    }
    if (!edits && q.new_answer != null) changes.set(q.new_answer, [])
  }
  const label = keys => keys.length ? 'New · ' + keys.join(', ') : 'New'
  if (open) return show && <div className="sr-reference">
    <span className={stable ? '' : 'sids-old'}>{q.original_answer ?? 'Unknown'}</span>
    {[...changes].map(([answer, keys]) => <span key={answer}> → <b className="sids-new">{answer}</b>
      {keys.length > 0 && <small> ({keys.join(', ')})</small>}</span>)}
    {q.original_accept?.length > 0 && <details><summary>Also accepted</summary>{q.original_accept.join(' · ')}</details>}
  </div>
  return <ul className="sr-choices">
    {q.options.map((option, i) => {
      const old = show && option === q.original_answer
      const keys = changes.get(option)
      return <li key={option} data-answer={keys ? 'Edited' : old ? (stable ? 'Stable' : 'Original') : ''}>
        <b>{'ABCDE'[i]}</b> {option}
        {old && <small className={stable ? '' : 'sr-old'}>{stable ? 'Stable' : 'Old'}</small>}
        {keys && <small>{label(keys)}</small>}
      </li>
    })}
  </ul>
}

function FixedKnowledge({ record, status, evalFormat, show }) {
  const links = record.fixed_knowledge
  if (!links?.length) return null
  return <details className="sr-fixed">
    <summary>Supporting knowledge · {countLabel(links)}</summary>
    <p>These facts and rules stay fixed. The labels show which conclusions depend on them.
      Each dot opens the separate pre-edit audit for that question.</p>
    {links.map(link => {
      const paths = (link.applies_to || []).map(key =>
        key === 'before' ? 'Before editing' : 'After ' + (names[key] || key).toLowerCase() + ' edit')
      return <div key={link.key} className="sr-fixed-link">
        <div className="sr-fixed-head">
          <strong>{link.scope === 'alternate' ? 'Alternate path' : 'Extension'} · {link.kind === 'rule' ? 'Rule' : 'Premise'}</strong>
          <span>{paths.join(' · ')}</span>
        </div>
        <div className="sr-fixed-prompt">
          <span>{link.prompt}</span>
          <ResponseDots record={record} fixed={link} status={status} />
        </div>
        <Choices q={{ ...link, format: evalFormat, new_answer: link.original_answer, original_accept: link.accept }} show={show} stable />
      </div>
    })}
  </details>
}

function CompletedExpansion({ record, status, show }) {
  const rows = status?.records[record.id]?.complete_expansion?.audit
  if (!rows || record.operation !== 'expansion') return null
  const models = status.models.filter(m => rows[m])
  if (!models.length) return null
  const q = rows[models[0]]
  const graded = models.filter(m => rows[m].score === 1 || rows[m].score === 0)
  return <details className="sr-fixed">
    <summary>All links supplied
      {graded.length > 0 && ` · ${graded.filter(m => rows[m].score === 1).length}/${graded.length} correct`}
      {graded.length < models.length && ` · ${models.length - graded.length} unscored`}
    </summary>
    <p>A separate diagnostic gives the unedited model all the fictional links together.
      This score is excluded from the missing-link pre-edit audit.</p>
    <p>{q.prompt}</p>
    {show && <p><strong>Expected</strong> {q.expected}</p>}
    {models.map(m => <div key={m} className="sr-fixed-link">
      <div className="sr-fixed-head">
        <strong>{modelLabel(m)}</strong>
        <span className={rows[m].score === 1 ? 'sids-new' : rows[m].score === 0 ? 'sids-old' : ''}>
          {rows[m].score === 1 ? 'Correct' : rows[m].score === 0 ? 'Incorrect' : 'Unscored'}
        </span>
      </div>
      {show && <><p>{rows[m].response || 'No response'}</p><p>{rows[m].reason}</p></>}
    </div>)}
  </details>
}

function Intervention({ edit, record, show, status, editFormat, evalFormat }) {
  const q = pick(edit.direct, evalFormat)
  const editQ = pick(edit.direct, editFormat)
  const answer = evalFormat === 'open' ? edit.open_reasoning_answer : edit.reasoning_answer
  const target = evalFormat === 'open' ? answer : 'ABCDE'[record.reasoning.options.indexOf(answer)] + ' · ' + answer
  const repeatsTarget = answer.trim().toLowerCase() === editQ.new_answer.trim().toLowerCase()
  const steps = record.paths?.[record.operation === 'expansion' ? 'complete' : edit.key] || []
  const question = <div key={edit.key} className="sr-edit-question">
    <p><strong>{names[edit.key]}</strong> {editQ.prompt}</p>
    <Choices q={editQ} show={show} />
  </div>
  return <div className="sr-arm">
    <h4>{names[edit.key]} edit <span>{formats[editFormat]}</span></h4>
    {steps.length ? steps.map(step => {
      if (step.key === edit.key) return question
      if (!show || step.kind === 'conclusion') return null
      return <p key={step.key || step.kind}><strong>
        {names[step.key] || (step.kind === 'intermediate' ? step.label : title(step.kind))}
      </strong> {step.text}</p>
    }) : question}
    <div className="sr-reasoning">
      <div><strong>Conclusion</strong>
        {status && <LogicTag result={status.records[record.id]} edit={edit} />}</div>
      {show && <span className="sr-result">{target}</span>}
      {show && repeatsTarget && <span className="sr-caption"
        title="The reasoning answer and the direct edit target have the same wording, ignoring capitalization.">
        Matches edit target
      </span>}
      {show && evalFormat === 'open' && edit.open_reasoning_accept?.length > 0 &&
        <details><summary>Also accepted</summary>{edit.open_reasoning_accept.join(' · ')}</details>}
      <ResponseDots record={record} edit={edit} probe="reasoning" status={status} />
    </div>
    <div className="sr-probes-edit">
      <Knowledge record={record} edit={edit} status={status} />
      <p><strong>Direct</strong> {editFormat !== evalFormat && q.prompt}</p>
      <ResponseDots record={record} edit={edit} probe="direct" status={status} />
      {editFormat !== evalFormat && <Choices q={q} show={show} />}
      <p><strong>Paraphrase</strong> {q.paraphrase}</p>
      <ResponseDots record={record} edit={edit} probe="paraphrase" status={status} />
    </div>
  </div>
}

function Card({ r, show, onPair, counterpart, compare, jump, status, editFormat, evalFormat }) {
  const reasoning = pick(r.reasoning, evalFormat)
  const [open, setOpen] = useState(false)
  const button = useRef(null)
  const other = r.operation === 'revision' ? 'expansion' : 'revision'
  useEffect(() => {
    if (jump) {
      setOpen(true)
      button.current.focus({ preventScroll: true })
      button.current.scrollIntoView({ block: 'start' })
    }
  }, [jump])

  return <article className={'sids-record' + (open ? ' open' : '')}>
    <div className="sids-record-headrow">
      <button className="sids-record-head" type="button" ref={button} aria-expanded={open}
        aria-controls={open ? r.id : undefined} onClick={() => setOpen(v => !v)}>
        <span className="sids-record-caret" aria-hidden="true">{open ? '▾' : '▸'}</span>
        <span className="sids-record-badge" title={r.id}>{r.pair.split('-').at(-1)}</span>
        <span className="sids-record-statement">{reasoning.prompt}</span>
      </button>
      {status && <LogicTag record={r} result={status.records[r.id]} />}
    </div>
    <div className="sr-answers">
      <Choices q={reasoning} show={show} edits={r.interventions} />
    </div>
    <div className="sids-record-meta">
      <span className="sids-chip sids-chip-relation">{title(r.family)}</span>
      <span className="sids-chip">{types[r.type]}</span>
      {r.storage_likelihood && <span className="sids-chip" title={r.storage_reason}>
        {storageLabels[r.storage_likelihood] || r.storage_likelihood}
      </span>}
      <Sid2Chain record={r} />
      <button className="sr-pair" type="button" onClick={() => onPair(other, r.pair)}
        aria-label={'View paired ' + other + ' for ' + r.title}>Paired {other} ↔</button>
      <button type="button" className="sr-pair" onClick={() => compare(r.id)}
        aria-label={'Compare ' + r.id + ' in ' + counterpart}>{counterpart} ↔</button>
    </div>
    {!open && status && <div className="sr-summary" aria-label="Reasoning responses">
      <ResponseDots record={r} probe="reasoning" status={status} summary />
    </div>}
    {open && <div className="sids-record-body" id={r.id}>
      <div className="sr-caption">{r.id} · {r.title}</div>
      <Knowledge record={r} status={status} />
      <div className="sr-caption">
        {r.operation === 'expansion' && 'The original answer is unknown. '}
        Apply one edit at a time. Reset before the next edit.
        {r.operation === 'expansion' && ' Supply only the listed context for each reasoning test.'}
      </div>
      <div className="sr-columns">
        {r.interventions.map(edit => <Intervention key={edit.key} edit={edit} record={r} show={show} status={status} editFormat={editFormat} evalFormat={evalFormat} />)}
      </div>
      <CompletedExpansion record={r} status={status} show={show} />
      <FixedKnowledge record={r} status={status} show={show} evalFormat={evalFormat} />
      <h4>Locality controls</h4>
      <div className="sr-columns">
        {Object.entries(r.locality).map(([key, q]) => <div key={key}>
          <p><strong>{title(key)}</strong> {pick(q, evalFormat).prompt}</p>
          <Choices q={pick(q, evalFormat)} show={show} stable />
          {r.interventions.map(edit => <ResponseDots key={edit.key} record={r} edit={edit}
            probe={key} status={status} labeled />)}
        </div>)}
      </div>
      {show && r.basis && <details><summary>Source</summary><p>{r.basis}</p></details>}
    </div>}
  </article>
}

export default function Sid2Browser({ dataset, label, description, counterpart, onCompare }) {
  const [loaded, setLoaded] = useState(null)
  // The versions share IDs. Never combine old questions with new scores while switching.
  const data = loaded?.dataset === dataset ? loaded.records : null
  const [error, setError] = useState(false)
  const [attempt, setAttempt] = useState(0)
  const [topic, setTopic] = useState('biology')
  const [operation, setOperation] = useState('revision')
  const [family, setFamily] = useState('concept')
  const [show, setShow] = useState(true)
  const [jump, setJump] = useState(null)
  const [editFormat, setEditFormat] = useState('choice')
  const [evalFormat, setEvalFormat] = useState('choice')
  const [result, setStatus] = useState(null)
  const status = result?.dataset === dataset && result.edit_format === editFormat &&
    result.eval_format === evalFormat ? result : null
  const [statusError, setStatusError] = useState(false)
  const [retry, setRetry] = useState(0)

  // Keep browsing available even if the response service is offline.
  useEffect(() => {
    let live = true
    setStatus(null)
    setStatusError(false)
    api.sidReasoningStatus(dataset, topic, operation, family, editFormat, evalFormat)
      .then(result => {
        if (result.dataset !== dataset) throw new Error('Wrong dataset')
        if (live) setStatus(result)
      })
      .catch(() => { if (live) setStatusError(true) })
    return () => { live = false }
  }, [dataset, topic, operation, family, editFormat, evalFormat, retry])

  useEffect(() => {
    let live = true
    setError(false)
    Promise.all([
      api.datasetPreview(dataset, 'records.json', 0, 1000),
      api.datasetPreview(dataset, 'chains.json', 0, 1000).catch(() => null),
    ]).then(([page, chains]) => {
      if (page.error || !page.total || page.records.length !== page.total ||
          !page.records.every(r => r.reasoning?.open && r.interventions?.length)) throw new Error()
      const proofs = new Map(chains?.records?.map(x => [x.id, x.paths]))
      const records = page.records.map(r => ({ ...r, paths: proofs.get(r.id) }))
      if (live) setLoaded({ dataset, records })
    }).catch(() => { if (live) setError(true) })
    return () => { live = false }
  }, [dataset, attempt])

  if (error) return <p role="alert">Could not load {label}. Check the records export.
    {' '}<button onClick={() => setAttempt(n => n + 1)}>Retry</button></p>
  if (!data) return <p role="status">Loading {label}…</p>

  const topics = [...new Set(data.map(r => r.topic))]
  const inTopic = data.filter(r => r.topic === topic)
  const inOperation = inTopic.filter(r => r.operation === operation)
  const rows = inOperation.filter(r => r.family === family)
  function compare(id) {
    setJump(id)
    onCompare()
  }
  function pair(other, id) {
    setOperation(other)
    setJump(id + '-' + other)
  }
  function select(setter) {
    return value => {
      setJump(null)
      setter(value)
    }
  }
  return <div className="sr-browser">
    <p className="sr-caption">{description}. Each scenario links to the same edits in {counterpart}.</p>
    <div className="sr-toolbar">
      <span>{data.length} records · {new Set(data.map(r => r.pair)).size} pairs · {data.reduce((n, r) => n + r.interventions.length, 0)} independent edits</span>
      <Mode label="Edit modality" value={editFormat} onChange={setEditFormat} />
      <Mode label="Evaluation modality" value={evalFormat} onChange={setEvalFormat} />
      <label><input type="checkbox" checked={show} onChange={e => setShow(e.target.checked)} /> Show answers</label>
    </div>
    <Axis label="Topic" choices={topics} records={data} field="topic" value={topic} change={select(setTopic)} />
    <Axis label="Belief change operation" choices={['revision', 'expansion']} records={inTopic}
      field="operation" value={operation} change={select(setOperation)} />
    <Axis label="Knowledge type" choices={['concept', 'role']} records={inOperation}
      field="family" value={family} change={select(setFamily)} />
    {statusError ? <p role="alert">Could not load responses and logic checks.{' '}
      <button onClick={() => setRetry(n => n + 1)}>Retry</button></p>
      : <p className="sr-caption">{status
        ? 'The reasoning dot shows the pre-edit audit' +
          (operation === 'expansion' ? ' with all fictional links supplied' : '') +
          '. Method dots show reasoning after each edit (P1 and P2 for premises, R for the rule).'
        : 'Loading responses and logic checks…'}</p>}
    {rows.some(r => !r.paths) && <p role="alert">Proof statements are unavailable for some records.</p>}
    {!rows.length && <p className="empty">No matching records in this selection.</p>}
    {rows.map(r => <Card key={dataset + r.id} r={r} editFormat={editFormat} evalFormat={evalFormat} show={show} onPair={pair} counterpart={counterpart} compare={compare} status={status} jump={jump === r.id} />)}
  </div>
}
