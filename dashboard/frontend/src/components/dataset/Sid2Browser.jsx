import { useEffect, useState } from 'react'
import { api } from '../../api.js'
import './sid2.css'

const title = s => s.charAt(0).toUpperCase() + s.slice(1)
const fields = ['topic', 'family', 'operation', 'type']

function Probe({ name, q, show }) {
  return <div className="sid2-probe">
    <div className="sid2-label">{name}</div>
    <div>{q.prompt}</div>
    {q.paraphrase && <><div className="sid2-label">Paraphrase</div><div>{q.paraphrase}</div></>}
    <ol aria-label={name + ' choices'}>
      {q.options.map((option, i) => {
        const status = show && (option === q.new_answer
          ? (option === q.original_answer ? 'Stable' : 'After')
          : option === q.original_answer ? 'Before' : '')
        return <li key={option} data-status={status || undefined}>
          <b>{'ABC'[i]}</b> {option}{status && <small>{status}</small>}
        </li>
      })}
    </ol>
  </div>
}

function Scenario({ r, match, onMatch, show }) {
  const q = r.questions
  return <article className="sid2-article">
    <header>
      <div>
        <div className="sid2-label">{r.id} · {r.family} · {r.type}</div>
        <h2>{r.title}</h2>
      </div>
      {match && <button onClick={onMatch}>View paired {match.operation} ↔</button>}
    </header>
    <section className="sid2-cols">
      {['fact', 'rule'].map(k => <div key={k}>
        <h3>{title(k)} edit <span>{k === 'fact' ? 'ABox' : r.family === 'role' ? 'RBox' : 'TBox'}</span></h3>
        {r.support && <p className="sid2-support"><b>Given for this edit</b> {r.support[k]}</p>}
        <Probe name="Direct" q={q[k]} show={show} />
      </div>)}
    </section>
    <h3>Shared reasoning</h3>
    <section className="sid2-cols">
      <Probe name="DL 1" q={q.dl1} show={show} />
      <Probe name="DL 2" q={q.dl2} show={show} />
    </section>
    <h3>Locality controls</h3>
    <section className="sid2-cols">
      <Probe name="Near" q={q.near} show={show} />
      <Probe name="Far" q={q.far} show={show} />
    </section>
    <details>
      <summary>Review premises, intermediate conclusion and sources</summary>
      <p>These notes stay outside the MCQs.</p>
      <ul>{r.premises.map((p, i) => <li key={i}>{p}</li>)}</ul>
      <p><b>Before</b> {r.before || 'Unknown with either support premise alone.'}</p>
      <p><b>After either edit</b> {r.after}</p>
      <p><b>Basis</b> {r.basis}</p>
    </details>
  </article>
}

export default function Sid2Browser() {
  const [data, setData] = useState(null)
  const [error, setError] = useState(false)
  const [attempt, setAttempt] = useState(0)
  const [filters, setFilters] = useState({})
  const [search, setSearch] = useState('')
  const [id, setId] = useState('')
  const [show, setShow] = useState(true)

  useEffect(() => {
    let live = true
    setError(false)
    api.datasetPreview('Sid2', 'records.json', 0, 1000).then(page => {
      if (page.error || !page.total || page.records.length !== page.total) throw new Error()
      if (live) setData(page.records)
    }).catch(() => { if (live) setError(true) })
    return () => { live = false }
  }, [attempt])

  if (error) return <p role="alert">Could not load Sid 2 records. <button onClick={() => setAttempt(n => n + 1)}>Retry</button></p>
  if (!data) return <p role="status">Loading Sid 2…</p>

  const term = search.trim().toLowerCase()
  const rows = data.filter(r => fields.every(f => !filters[f] || r[f] === filters[f]) &&
    (!term || [r.id, r.title, ...Object.values(r.questions).flatMap(q => [q.prompt, q.paraphrase])]
      .join(' ').toLowerCase().includes(term)))
  const index = Math.max(0, rows.findIndex(r => r.id === id))
  const r = rows[index]
  const match = r && data.find(m => m.pair === r.pair && m.id !== r.id)

  function paired() {
    setFilters({ ...filters, operation: filters.operation ? match.operation : '' })
    setSearch('')
    setId(match.id)
  }

  return <div className="sid2">
    <div className="sid2-intro">
      <h2>Fact and rule edits</h2>
      <p>{new Set(data.map(r => r.pair)).size} pairs · {data.length} records · {2 * data.length} independent edits · MCQ only</p>
      <p>Apply each edit separately. Both edits share the same two reasoning questions and locality controls.
        Expansion supplies the complementary premise for each edit. Model audits are pending.</p>
    </div>
    <div className="sid2-tools">
      {fields.map(f => <label key={f}>{f === 'type' ? 'Reasoning' : title(f)}
        <select value={filters[f] || ''} onChange={e => {
          setFilters({ ...filters, [f]: e.target.value, ...(f === 'family' ? { type: '' } : {}) })
          setId('')
        }}>
          <option value="">All</option>
          {[...new Set(data.filter(x => f !== 'type' || !filters.family || filters.family === x.family)
            .map(x => x[f]))].map(v => <option key={v} value={v}>{title(v)}</option>)}
        </select>
      </label>)}
      <label>Search<input type="search" placeholder="ID, title or question" value={search}
        onChange={e => { setSearch(e.target.value); setId('') }} /></label>
      <button onClick={() => { setSearch(''); setFilters({}); setId('') }}>Reset</button>
    </div>
    {!r ? <p role="status">No matching records. Try clearing a filter.</p> : <>
      <div className="sid2-navigation">
        <button aria-label="Previous record" disabled={!index} onClick={() => setId(rows[index - 1].id)}>←</button>
        <span aria-live="polite">{index + 1} of {rows.length}</span>
        <button aria-label="Next record" disabled={index + 1 === rows.length} onClick={() => setId(rows[index + 1].id)}>→</button>
        <select aria-label="Jump to record" value={r.id} onChange={e => setId(e.target.value)}>
          {rows.map(x => <option key={x.id} value={x.id}>{x.id} · {x.title}</option>)}
        </select>
        <label><input type="checkbox" checked={show} onChange={e => setShow(e.target.checked)} /> Show answers</label>
      </div>
      <Scenario key={r.id} r={r} match={match} onMatch={paired} show={show} />
    </>}
  </div>
}
