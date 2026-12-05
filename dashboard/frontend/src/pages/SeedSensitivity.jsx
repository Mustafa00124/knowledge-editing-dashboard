import { useEffect, useState } from 'react'
import { api } from '../api.js'
import ExperimentsSubnav from '../components/ExperimentsSubnav.jsx'
import InvestigationProgress from '../components/InvestigationProgress.jsx'

const LABELS = { ft: 'FT-M', lora: 'LoRA', loco: 'LoCo', fine: 'FiNE', fidal: 'FiDAL', rome: 'ROME',
  sadr: 'SADR', alphaedit: 'AlphaEdit', ifmet: 'IFMET', lti: 'LTI' }
const METRICS = { rewrite: 'Rewrite', portability_known: 'Known-derived portability', portability_all: 'All-derived portability',
  paraphrase: 'Paraphrase', cross_lingual: 'Cross-lingual', consistency: 'Consistency', locality: 'Locality',
  well_formed: 'Well-formed answers', grammar_retained: 'Grammar retained', diversity_retained: 'Diversity retained', objective: 'Combined objective' }
const number = (v) => v == null ? '—' : v.toFixed(2)
const DRAFT = 'seed_sensitivity_draft_v1'

export default function SeedSensitivity() {
  const [spec, setSpec] = useState(null)
  const [seedText, setSeedText] = useState('0, 1, 2, 3, 4')
  const [preview, setPreview] = useState(null)
  const [experiments, setExperiments] = useState([])
  const [selected, setSelected] = useState('')
  const [report, setReport] = useState(null)
  const [metric, setMetric] = useState('portability_known')
  const [error, setError] = useState(null)
  const [busy, setBusy] = useState(false)

  useEffect(() => {
    api.seedTemplate().then((template) => {
      let draft = template
      try { draft = JSON.parse(localStorage.getItem(DRAFT)) || template } catch { /* use template */ }
      setSpec(draft)
      setSeedText(draft.seeds.join(', '))
    }).catch((e) => setError(e.message))
    api.seedExperiments().then((items) => {
      setExperiments(items)
      if (items.length) setSelected(items[0].id)
    }).catch((e) => setError(e.message))
  }, [])

  useEffect(() => {
    if (!selected) return
    let cancelled = false
    const load = () => api.seedReport(selected).then((data) => { if (!cancelled) setReport(data) })
      .catch((e) => { if (!cancelled) setError(e.message) })
    load()
    const timer = setInterval(load, 10000)
    return () => { cancelled = true; clearInterval(timer) }
  }, [selected])

  function update(next) {
    setSpec(next)
    setPreview(null)
    localStorage.setItem(DRAFT, JSON.stringify(next))
  }
  function slot(index, changes) {
    update({ ...spec, configurations: spec.configurations.map((c, i) => i === index ? { ...c, ...changes } : c) })
  }
  async function plan() {
    setBusy(true); setError(null); setPreview(null)
    try {
      const seeds = seedText.split(',').map((s) => s.trim())
      if (seeds.some((s) => !/^\d+$/.test(s))) throw new Error('Enter distinct integer seeds separated by commas.')
      const next = { ...spec, seeds: seeds.map(Number) }
      update(next)
      setPreview(await api.seedPlan(next))
    } catch (e) { setError(e.message) } finally { setBusy(false) }
  }
  async function launch() {
    if (!preview?.ready) return
    setBusy(true); setError(null)
    try {
      const result = await api.seedLaunch(spec, preview.fingerprint)
      setSelected(result.id)
      setExperiments(await api.seedExperiments())
      if (result.errors.length) setError(result.errors.join('; '))
      setPreview(null)
    } catch (e) { setError(e.message) } finally { setBusy(false) }
  }
  function download() {
    const parts = seedText.split(',').map((s) => s.trim())
    if (parts.some((s) => !/^\d+$/.test(s))) { setError('Enter integer seeds before downloading.'); return }
    const next = { ...spec, seeds: parts.map(Number) }
    update(next)
    const blob = new Blob([JSON.stringify(next, null, 2)], { type: 'application/json' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a'); a.href = url; a.download = 'seed-sensitivity.json'; a.click()
    URL.revokeObjectURL(url)
  }

  return <div>
    <ExperimentsSubnav />
    <div className="page-header"><h1>Seed sensitivity</h1></div>
    <p>Repeat each selected configuration over different method seeds. Every run edits the same 120 dev records in the
      same order, one fact at a time. Results show variation across seeds; no seed is selected as the winner.</p>
    <p className="dl-dim">Configurations can be filled in after tuning finishes. Each selected run supplies its complete saved
      hyperparameters. FT-M and ordinary FiNE may show little or no seed variation.</p>
    {error && <p className="form-error" role="alert">{error}</p>}
    {spec && <section className="card">
      <h2>Prepare an experiment</h2>
      <label className="form-label">Label <input className="form-control" value={spec.label}
        onChange={(e) => update({ ...spec, label: e.target.value })} /></label>
      <label className="form-label">Seeds <input className="form-control" value={seedText}
        onChange={(e) => { setSeedText(e.target.value); setPreview(null) }} /></label>
      <div className="table-responsive"><table className="data-table">
        <thead><tr><th>Include</th><th>Method</th><th>Model</th><th>Selected run directory</th></tr></thead>
        <tbody>{spec.configurations.map((c, i) => <tr key={`${c.method}-${c.model}`}>
          <td><input type="checkbox" checked={c.enabled !== false} aria-label={`Include ${c.method} ${c.model}`}
            onChange={(e) => slot(i, { enabled: e.target.checked })} /></td>
          <td>{LABELS[c.method] || c.method}</td><td>{c.model}</td>
          <td>{c.hparams != null ? <span>Explicit settings supplied in spec</span> : <input className="form-control"
            value={c.source_run || ''} placeholder="Fill after the configuration is selected"
            aria-label={`Selected run for ${c.method} ${c.model}`} onChange={(e) => slot(i, { source_run: e.target.value || null })} />}</td>
        </tr>)}</tbody>
      </table></div>
      <div className="button-row">
        <button onClick={plan} disabled={busy}>Preview</button>
        <button onClick={launch} disabled={busy || !preview?.ready}>Launch seed experiment</button>
        <button onClick={download}>Download configuration</button>
      </div>
      {preview && <div aria-live="polite">
        <p>{preview.records} records per run · {preview.runs.length} runs ready · {preview.pending.length} configuration slots unfilled</p>
        {preview.pending.length > 0 && <p>Fill every included slot or uncheck methods you want to defer.</p>}
        {preview.blockers.map((b, i) => <p className="form-error" key={i}>{b.method} / {b.model}: {b.error}</p>)}
      </div>}
    </section>}
    <InvestigationProgress investigation="seed_sensitivity" />
    <section className="dl-section">
      <h2>Variation across seeds</h2>
      {!experiments.length && <p>No seed experiments have been launched yet.</p>}
      {experiments.length > 0 && <label>Experiment <select value={selected} onChange={(e) => { setSelected(e.target.value); setReport(null) }}>
        {experiments.map((e) => <option key={e.id} value={e.id}>{e.label} · {e.created_at}</option>)}
      </select></label>}
      {report && <>
        <p>{report.complete ? 'All requested seeds completed.' : 'Incomplete: missing or failed seeds are not counted as zero.'}
          {' '}Seeds: {report.seeds.join(', ')}. Values are percentages; SD is the sample standard deviation in percentage points.</p>
        <label>Metric <select value={metric} onChange={(e) => setMetric(e.target.value)}>
          {Object.entries(METRICS).map(([key, label]) => <option key={key} value={key}>{label}</option>)}
        </select></label>
        <div className="table-responsive"><table className="data-table">
          <thead><tr><th>Method</th><th>Model</th><th>Seeds completed</th><th>Metric n</th><th>Mean</th><th>SD</th><th>Min–max</th><th>Pass all gates</th></tr></thead>
          <tbody>{report.groups.map((g) => { const s = g.metrics[metric]; return <tr key={g.configuration}>
            <td>{LABELS[g.method] || g.method}</td><td>{g.model}</td><td>{g.completed}/{g.requested}</td><td>{s.n}</td>
            <td>{number(s.mean)}</td><td>{number(s.sample_sd)}</td><td>{number(s.minimum)}–{number(s.maximum)}</td>
            <td>{g.passing}/{g.requested}</td>
          </tr> })}</tbody>
        </table></div>
        <details><summary>Individual seeds and job status</summary><table className="data-table">
          <thead><tr><th>Method</th><th>Model</th><th>Seed</th><th>State</th><th>Score</th><th>Problem</th></tr></thead>
          <tbody>{report.runs.map((r) => <tr key={`${r.configuration}-${r.seed}`}>
            <td>{LABELS[r.method] || r.method}</td><td>{r.model}</td><td>{r.seed}</td><td>{r.state}</td>
            <td>{number(r.metrics[metric])}</td><td>{r.error || ''}</td></tr>)}</tbody>
        </table></details>
      </>}
    </section>
  </div>
}
