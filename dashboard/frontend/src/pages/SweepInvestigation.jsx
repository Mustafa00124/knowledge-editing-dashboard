import ExperimentsSubnav from '../components/ExperimentsSubnav.jsx'
import InvestigationProgress from '../components/InvestigationProgress.jsx'
import { useEffect, useMemo, useRef, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { api } from '../api.js'
import DatasetField from '../components/DatasetField.jsx'
import ModelField from '../components/ModelField.jsx'
import GpuQueue from '../components/GpuQueue.jsx'
import QueueDrawer from '../components/QueueDrawer.jsx'
import HeldConstant from '../components/HeldConstant.jsx'
import SweepCard from '../components/SweepCard.jsx'
import SweepDetailModal from '../components/SweepDetailModal.jsx'
import useQueue from '../lib/useQueue.js'
import { GROUP_LABEL, STABILITY_LABEL, TUNING_KINDS, duration, formatValue, parseValue, valueKey } from '../lib/hparams.js'

const EXPERIMENT = 'run_experiment'

function KnobEditor({ knob, model, values, onChange }) {
  const [custom, setCustom] = useState('')
  const suggestions = knob.suggestions[model] || []
  const current = knob.defaults[model]
  const chosen = values || []
  const chosenKeys = new Set(chosen.map(valueKey))
  const options = [...suggestions]
  for (const v of chosen) if (!options.some((o) => valueKey(o) === valueKey(v))) options.push(v)

  const toggle = (value) => onChange(chosenKeys.has(valueKey(value))
    ? chosen.filter((v) => valueKey(v) !== valueKey(value))
    : [...chosen, value])

  // Enter in the box adds the value. A div, not a form: this sits inside
  // the drawer's form, and forms cannot nest.
  function addCustom(e) {
    if (e.key !== 'Enter') return
    e.preventDefault()
    const value = parseValue(custom)
    if (value === undefined) return
    if (!chosenKeys.has(valueKey(value))) onChange([...chosen, value])
    setCustom('')
  }

  return (
    <div className="hp-knob">
      <div className="hp-knob-head">
        <code>{knob.key}</code>
        <span className="dl-dim">now {current === undefined ? 'not set for this model' : formatValue(current)}</span>
        {knob.tuned?.[model] && <span className="badge badge-installed" title={`from sweep ${knob.tuned[model].sweep}`}>tuned</span>}
        <span className="hp-stability" title={STABILITY_LABEL[knob.stability]}>{knob.stability?.replace('_', ' ')}</span>
      </div>
      {knob.note && <div className="dl-desc">{knob.note}</div>}
      <div className="pill-row hp-values">
        {options.map((value) => (
          <button key={valueKey(value)} type="button"
            className={`pill${chosenKeys.has(valueKey(value)) ? ' selected' : ''}${valueKey(value) === valueKey(current) ? ' hp-current' : ''}`}
            aria-pressed={chosenKeys.has(valueKey(value))} onClick={() => toggle(value)}
            title={valueKey(value) === valueKey(current) ? 'the current setting' : undefined}>
            {formatValue(value)}
          </button>
        ))}
        <div className="hp-custom">
          <input value={custom} onChange={(e) => setCustom(e.target.value)} onKeyDown={addCustom} placeholder="other value, e.g. 0.2 or [4,5]" />
        </div>
      </div>
      {!chosen.length && <div className="dl-dim">Not swept: stays at the current setting.</div>}
    </div>
  )
}

// Each model's traced peak (Knowledge localisation, per model) beside the
// layers each method edits today. The suggestions below add the peak, so a
// sweep checks the trace against what editing actually does; an untraced
// model gets suggestions around its default only.
function TracedPeaks({ investigation }) {
  const layered = investigation.methods
    .map((m) => ({ ...m, knob: m.knobs.find((k) => k.key === 'layers') }))
    .filter((m) => m.knob)
  const models = [...new Set(layered.flatMap((m) => Object.keys(m.knob.defaults)))]
  const traced = investigation.traced
  return (
    <div className="card hp-tool-card">
      <div className="card-title">
        Traced peak per model · <Link to="/experiments/investigations/causal_tracing">Knowledge localisation →</Link>
      </div>
      <div className="card-sub">
        Where each model recalls facts, measured once per model, beside the layers each method edits today.
        {' '}{models.filter((m) => !traced[m]).length} of {models.length} models are untraced; their suggestions
        centre on the default only.
      </div>
      <div className="table-wrap">
        <table>
          <thead>
            <tr><th>Model</th><th>Traced peak</th>{layered.map((m) => <th key={m.method}>{m.label}</th>)}</tr>
          </thead>
          <tbody>
            {models.map((model) => (
              <tr key={model}>
                <td>{model}</td>
                <td>
                  {traced[model]
                    ? `${traced[model].peak_layer} (${traced[model].n_prompts} prompt${traced[model].n_prompts === 1 ? '' : 's'})`
                    : <span className="dl-dim">untraced</span>}
                </td>
                {layered.map((m) => (
                  <td key={m.method}>{m.knob.defaults[model] !== undefined ? formatValue(m.knob.defaults[model]) : '—'}</td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}

export default function SweepInvestigation() {
  const { investigationId } = useParams()
  const [investigation, setInvestigation] = useState(null)
  const [expType, setExpType] = useState(null)
  const [sweeps, setSweeps] = useState([])
  const [showHidden, setShowHidden] = useState(false)
  const [hiddenCount, setHiddenCount] = useState(0)
  const [error, setError] = useState(null)
  const [models, setModels] = useState([])
  const [dataPaths, setDataPaths] = useState([])
  const [methods, setMethods] = useState({})
  const [editMode, setEditMode] = useState(null)
  const [dsSize, setDsSize] = useState('full')
  // lhs: a Latin hypercube sample, every setting at once (interactions);
  // one_at_a_time: each setting varied alone around one run at the current
  // settings (stage-wise); grid: every combination of the picked values.
  // factorial2: each setting at a low and a high value, a full or
  // fractional two-level design plus centre runs (step 1).
  const [design, setDesign] = useState('grid')
  const [samples, setSamples] = useState(16)
  // factorial2: method -> fraction p ('' is the default), and centre runs.
  const [fraction, setFraction] = useState({})
  const [centrePoints, setCentrePoints] = useState(3)
  // dev (Sid's Dataset: 40 edits), or screen (10 of them) for a Latin hypercube.
  const [split, setSplit] = useState('dev')
  const [label, setLabel] = useState('')
  const [seed, setSeed] = useState(0)
  const [held, setHeld] = useState({})
  // Held-constant settings changed for this sweep: method -> model -> key -> value.
  const [fixed, setFixed] = useState({})
  const [detailFor, setDetailFor] = useState(null)
  const [estimate, setEstimate] = useState(null)
  const [message, setMessage] = useState(null)
  const q = useQueue()
  const [drawerOpen, setDrawerOpen] = useState(false)

  useEffect(() => {
    Promise.all([api.investigations(), api.experimentTypes()]).then(([all, types]) => {
      const inv = all.find((i) => i.id === investigationId)
      if (!inv) throw new Error(`no investigation called ${investigationId}`)
      const exp = types.find((t) => t.name === EXPERIMENT)
      setInvestigation(inv)
      setExpType(exp)
      const field = (name) => exp.fields.find((f) => f.name === name)
      const modelDefault = field('model').default
      const dataDefault = field('data_path').default
      setModels(field('model').options.some((o) => o.value === modelDefault && o.available !== false) ? [modelDefault] : [])
      const dataOk = field('data_path').benchmarks.some((b) => b.subsets.some((s) => s.value === dataDefault && s.available !== false))
      // An investigation meant to run across datasets starts with all of them.
      setDataPaths(inv.default_datasets?.length ? inv.default_datasets : dataOk ? [dataDefault] : [])
      setEditMode(field('edit_mode').default)
      // A method family starts with the Latin hypercube screen, the first
      // kind of tuning sweep; other sweeps with their own design.
      if (inv.group === 'sweep') { setDesign('lhs'); setSplit('screen') } else setDesign(inv.design || 'grid')
    }).catch((e) => setError(e.message))
  }, [investigationId])

  // Hidden sweeps are only loaded (and polled) when shown.
  const refreshSweeps = () => {
    api.sweeps(investigationId, showHidden).then(setSweeps).catch(() => {})
    if (!showHidden) api.hiddenSweepCount(investigationId).then((c) => setHiddenCount(c.hidden)).catch(() => {})
  }
  useEffect(() => {
    refreshSweeps()
    const timer = setInterval(refreshSweeps, 8000)
    return () => clearInterval(timer)
  }, [investigationId, showHidden])
  async function clearFinishedSweeps() {
    try {
      await api.clearFinishedSweeps(investigationId)
    } catch (e) {
      setMessage({ ok: false, text: e.message })
    }
    refreshSweeps()
  }

  const primaryModel = models[0]
  const field = (name) => expType?.fields.find((f) => f.name === name)
  const spec = useMemo(() => ({
    investigation: investigationId,
    methods: Object.fromEntries(Object.entries(methods)
      .map(([m, knobs]) => [m, Object.fromEntries(Object.entries(knobs).filter(([, v]) => v.length))])
      .filter(([, knobs]) => Object.keys(knobs).length)),
    models, data_paths: dataPaths, ds_size: dsSize, edit_mode: editMode || 'batch', seed, label, design,
    fixed: Object.fromEntries(Object.entries(fixed).filter(([m]) => methods[m])),
    split, ...(design === 'lhs' ? { samples, lhs_seed: seed } : {}),
    ...(design === 'factorial2' ? {
      centre_points: centrePoints,
      fraction: Object.fromEntries(Object.entries(fraction).filter(([m, p]) => methods[m] && p !== '')),
    } : {}),
  }), [investigationId, methods, models, dataPaths, dsSize, editMode, label, seed, fixed, design, samples, split, fraction, centrePoints])

  const methodList = Object.keys(methods).sort().join(',')
  useEffect(() => {
    if (!methodList || !models.length) { setHeld({}); return }
    let live = true
    api.heldSettings(investigationId, methodList.split(','), models).then((h) => { if (live) setHeld(h) }).catch(() => {})
    return () => { live = false }
  }, [investigationId, methodList, models.join(',')])

  function fix(method, model, key, value) {
    setFixed((previous) => {
      const forModel = { ...(previous[method]?.[model] || {}) }
      if (value === undefined) delete forModel[key]
      else forModel[key] = value
      return { ...previous, [method]: { ...(previous[method] || {}), [model]: forModel } }
    })
  }
  const ready = Object.keys(spec.methods).length > 0 && models.length > 0 && dataPaths.length > 0

  // Re-estimate a moment after the selection settles.
  const estimateTimer = useRef(null)
  useEffect(() => {
    clearTimeout(estimateTimer.current)
    if (!ready) { setEstimate(null); return }
    estimateTimer.current = setTimeout(() => {
      api.estimateSweep(spec).then(setEstimate).catch((e) => setEstimate({ error: e.message }))
    }, 400)
    return () => clearTimeout(estimateTimer.current)
  }, [spec, ready])

  function toggleMethod(method) {
    setMethods((previous) => {
      if (previous[method]) {
        const { [method]: _, ...rest } = previous
        return rest
      }
      const entry = investigation.methods.find((m) => m.method === method)
      const swept = entry.knobs.filter((k) => k.suggestions[primaryModel]?.length)
      // A Latin hypercube samples every setting at once and one at a time
      // varies each alone, so both start with every setting over its
      // suggestions. A grid would multiply them: the first setting only.
      // A factorial takes two values per setting: the outermost suggestions.
      if (design === 'factorial2') {
        const ends = swept.map((k) => k.suggestions[primaryModel]).map((v) => [v[0], v[v.length - 1]])
        return { ...previous, [method]: Object.fromEntries(swept.map((k, i) => [k.key, ends[i]])
          .filter(([, v]) => valueKey(v[0]) !== valueKey(v[1]))) }
      }
      const start = design === 'grid' ? swept.slice(0, 1) : swept
      return { ...previous, [method]: Object.fromEntries(start.map((k) => [k.key, k.suggestions[primaryModel]])) }
    })
  }

  // Staged on a GPU queue card like every other experiment; Launch on the
  // card submits it.
  async function stage(slot) {
    await q.stageSweep(slot, spec)
    setMessage({ ok: true, text: `Staged on GPU ${slot + 1}: press Launch on that card to start it.` })
  }

  if (error) return <div><ExperimentsSubnav /><div className="page-header"><h1>Hyperparameter tuning</h1></div><p className="form-error">{error}</p></div>
  if (!investigation || !expType) return <div><ExperimentsSubnav /><div className="page-header"><h1>Hyperparameter tuning</h1></div><p className="empty">Loading…</p></div>

  const editField = field('edit_mode')

  return (
    <div className="hp-investigation">
      <ExperimentsSubnav />
      <div className="hp-breadcrumb"><Link to="/experiments/investigations">Hyperparameter tuning</Link> / {investigation.label}</div>
      <div className="page-header">
        <h1>{investigation.label}</h1>
        {!investigation.legacy && <button className="btn-primary" onClick={() => setDrawerOpen(true)}>+ New Sweep</button>}
        <Link to={`/results/investigations?investigation=${investigation.id}`} className="btn-plain-small">Results for {investigation.label} →</Link>
      </div>
      <p className="hp-intro">
        <span className="badge">{GROUP_LABEL[investigation.group]}</span> {investigation.question}
      </p>
      {investigation.cost_note && <p className="dl-dim">{investigation.cost_note}</p>}
      {investigation.legacy && (
        <p className="dl-bar-warning">
          An earlier sweep by kind of setting, kept so its results stay readable. New sweeps start from the method
          family on <Link to="/experiments/investigations">Hyperparameter tuning</Link>.
        </p>
      )}

      {investigation.traced && <TracedPeaks investigation={investigation} />}

      {message && <div className={message.ok ? 'dl-bar-ok' : 'form-error'} role="status">{message.text}</div>}

      <GpuQueue q={q} />

      <InvestigationProgress investigation={investigation.id} />

      <section className="dl-section">
        <div className="dl-section-head">
          <h2 className="section-heading">Sweeps</h2>
          <span className="dl-task-controls">
            {(showHidden ? sweeps.some((s) => s.hidden) : hiddenCount > 0) && (
              <button type="button" className="btn-plain-small" onClick={() => setShowHidden((v) => !v)}>
                {showHidden ? 'Leave out hidden sweeps' : `Show ${hiddenCount} hidden`}
              </button>
            )}
            {sweeps.some((s) => !s.hidden && !s.active) && (
              <button type="button" className="btn-plain-small" onClick={clearFinishedSweeps}
                title="Hide every finished sweep; results stay on Results · Hyperparameter tuning">
                Clear finished
              </button>
            )}
          </span>
        </div>
        {!sweeps.some((s) => !s.hidden) && <p className="dl-dim">{sweeps.length || hiddenCount ? 'None showing.' : 'None yet.'}</p>}
        {[...(investigation.group === 'sweep' ? TUNING_KINDS : [{ key: null }]),
          { key: 'setup', label: 'Setup', short: 'not tuning', help: 'Runs that only prepare something, such as covariance statistics; kept off the results.' }]
          .map((kind) => {
            const shown = sweeps.filter((s) => (showHidden || !s.hidden)
              && (kind.key === null ? s.kind !== 'setup' : s.kind === kind.key))
            if (!shown.length) return null
            return (
              <div key={kind.key || 'all'}>
                {kind.key && <h3 className="sweep-kind-heading" title={kind.help}>{kind.label} <span className="dl-dim">· {kind.short} · {shown.length}</span></h3>}
                <ul className="dl-tasks">
                  {shown.map((s) => (
                    <SweepCard key={s.id} sweep={s}
                      onDetails={() => setDetailFor(s.id)}
                      onCancel={() => api.cancelSweep(investigation.id, s.id).then(refreshSweeps)}
                      onRerun={() => api.rerunFailedSweep(investigation.id, s.id).then(refreshSweeps)}
                      onHide={() => api.hideSweep(investigation.id, s.id).then(refreshSweeps).catch((e) => setMessage({ ok: false, text: e.message }))}
                      onUnhide={() => api.hideSweep(investigation.id, s.id, false).then(refreshSweeps).catch((e) => setMessage({ ok: false, text: e.message }))} />
                  ))}
                </ul>
              </div>
            )
          })}
        {detailFor && <SweepDetailModal investigation={investigation.id} sweepId={detailFor} onClose={() => setDetailFor(null)} />}
      </section>
      <QueueDrawer
        open={drawerOpen}
        onToggle={() => setDrawerOpen((o) => !o)}
        onClose={() => setDrawerOpen(false)}
        title="New Sweep"
        wide
        queue={q.queue}
        submitLabel="Queue Sweep"
        canSubmit={ready && Boolean(estimate?.runs) && !investigation.legacy}
        summary={!ready ? 'Pick at least one method with values, one model and one dataset' : estimate?.runs
          ? `${estimate.runs} run${estimate.runs === 1 ? '' : 's'}, about ${estimate.gpu_hours} GPU-hours, will be queued`
          : 'Working out the runs…'}
        onSubmit={stage}
      >
        <section className="dl-section">
          <h2 className="section-heading">1. Methods and values</h2>
          {investigation.group === 'sweep' ? (
            <div className="tuning-type" role="radiogroup" aria-label="Kind of tuning sweep">
              {TUNING_KINDS.map((k) => {
                const value = k.design
                return (
                  <label key={k.key} className={`tuning-type-option${design === value ? ' is-on' : ''}`}>
                    <input type="radio" name="design" checked={design === value}
                      onChange={() => { setDesign(value); setSplit(value === 'one_at_a_time' ? 'dev' : 'screen') }} />
                    <span><strong>{k.label}</strong> · {k.short}<span className="dl-dim">{k.help}</span></span>
                  </label>
                )
              })}
            </div>
          ) : (
            <div className="hp-protocol">
              <label>
                <input type="radio" name="design" checked={design === 'one_at_a_time'} onChange={() => setDesign('one_at_a_time')} />
                {' '}One setting at a time
              </label>
              <label>
                <input type="radio" name="design" checked={design === 'grid'} onChange={() => setDesign('grid')} />
                {' '}Every combination
              </label>
            </div>
          )}
          {design === 'lhs' && (
            <div className="hp-protocol">
              <label>Samples{' '}
                <select value={samples} onChange={(e) => setSamples(Number(e.target.value))}>
                  {[8, 12, 16, 24, 32].map((v) => <option key={v} value={v}>{v}</option>)}
                </select>
              </label>
              <label>Edits{' '}
                <select value={split} onChange={(e) => setSplit(e.target.value)}>
                  <option value="screen">screen: 10 of the dev edits, one ABox fact per topic</option>
                  <option value="dev">all 40 dev edits</option>
                </select>
              </label>
            </div>
          )}
          {design === 'factorial2' && (
            <div className="hp-protocol">
              <label>Centre runs{' '}
                <select value={centrePoints} onChange={(e) => setCentrePoints(Number(e.target.value))}>
                  {[0, 1, 2, 3, 4, 5].map((v) => <option key={v} value={v}>{v}</option>)}
                </select>
              </label>
              <label>Edits{' '}
                <select value={split} onChange={(e) => setSplit(e.target.value)}>
                  <option value="screen">screen: 10 of the dev edits, one ABox fact per topic</option>
                  <option value="dev">all 40 dev edits</option>
                </select>
              </label>
              {Object.entries(estimate?.factorial || {}).map(([m, d]) => (
                <label key={m}>{m}: {d.k} settings{' '}
                  <select value={fraction[m] ?? ''} onChange={(e) => setFraction((f) => ({ ...f, [m]: e.target.value === '' ? '' : Number(e.target.value) }))}>
                    <option value="">default ({d.fractions.find((o) => o.default)?.label})</option>
                    {d.fractions.map((o) => <option key={o.p} value={o.p}>{o.label}</option>)}
                  </select>
                </label>
              ))}
            </div>
          )}
          {design === 'factorial2' && Object.entries(estimate?.factorial || {}).map(([m, d]) => (
            <p key={m} className="dl-dim">
              {m}: {d.runs} corner runs{d.generators.length ? ` (generators ${d.generators.join(', ')})` : ''} + {d.centre_points} at
              {' '}{Object.entries(d.centre).map(([k, v]) => `${k} ${formatValue(v)}`).join(', ')}.
              {d.notes.length ? ` ${d.notes.join('. ')}.` : ''}
            </p>
          ))}
          <p className="dl-section-intro">
            {design === 'factorial2'
              ? <>Pick exactly two values for each setting, low then high (the first picked is low); a setting with none
                stays at its current value. Every corner of the low/high box is a run (or a standard fraction of them that
                keeps every main effect and pair of settings apart), and the centre runs set every setting to its middle
                value (log midpoint for rates and weights) to check for a better value in between. Each run’s name ends in
                its levels: H high, L low, M middle.</>
              : design === 'lhs'
              ? <>Each run changes every setting at once: the picked values of each setting are spread evenly over the
                samples, so every value is tried about equally often, in different company. The same draw is used for every
                model. One more run at the current settings is the reference. Pick fewer values for a setting to leave it
                out of the screen.</>
              : design === 'one_at_a_time'
              ? <>Each picked value is one run with only that setting changed; every other setting stays at its current
                value (or the value held below). One shared run at the current settings stands in for each setting’s
                current value, so it is not run again per setting.</>
              : <>Every combination of a method’s picked values is one run per model and dataset.</>}
            {' '}Suggestions are centred on the current setting for {primaryModel || 'the first selected model'}.
          </p>
          {investigation.methods.map((m) => (
            <div key={m.method} className={`hp-method${methods[m.method] ? ' is-on' : ''}${m.available ? '' : ' is-off'}`}>
              <label className="hp-method-head">
                <input type="checkbox" checked={Boolean(methods[m.method])} disabled={!m.available || !primaryModel}
                  onChange={() => toggleMethod(m.method)} />
                <strong>{m.label}</strong>
                <span className="dl-dim">{m.knobs.map((k) => k.key).join(', ')}</span>
              </label>
              {!m.available && m.note && <div className="dl-desc">{m.note}</div>}
              {methods[m.method] && m.knobs.map((knob) => (
                <KnobEditor key={knob.key} knob={knob} model={primaryModel} values={methods[m.method][knob.key]}
                  onChange={(values) => setMethods((p) => ({ ...p, [m.method]: { ...p[m.method], [knob.key]: values } }))} />
              ))}
            </div>
          ))}
        </section>

        <section className="dl-section">
          <h2 className="section-heading">2. Models</h2>
          <ModelField field={{ ...field('model'), sweepable: true }} value={models} onChange={setModels} />
        </section>

        <section className="dl-section">
          <h2 className="section-heading">3. Datasets (dev records)</h2>
          <p className="dl-section-intro">Each subset’s 100 dev records (fewer for small subsets). Test records are never used here.</p>
          <DatasetField field={{ ...field('data_path'), sweepable: true }} value={dataPaths} onChange={setDataPaths} />
        </section>

        <section className="dl-section">
          <h2 className="section-heading">4. Protocol</h2>
          <div className="hp-protocol">
            <label>Editing protocol{' '}
              <select value={editMode || ''} onChange={(e) => setEditMode(e.target.value)}>
                {(editField?.options || []).map((o) => {
                  const value = typeof o === 'object' ? o.value : o
                  return <option key={value} value={value}>{typeof o === 'object' ? o.label || value : value}</option>
                })}
              </select>
            </label>
            <label>Records per run{' '}
              <select value={dsSize} onChange={(e) => setDsSize(e.target.value)}>
                <option value="full">all dev records (up to 100)</option>
                <option value="50">50</option>
                <option value="20">20 (quick check: two batches of 10)</option>
                <option value="2">2 (quick check: two single edits)</option>
              </select>
            </label>
            <label>Seed{' '}
              <select value={seed} onChange={(e) => setSeed(Number(e.target.value))}>
                {[0, 1, 2, 3].map((v) => <option key={v} value={v}>{v}</option>)}
              </select>
            </label>
            <label>Label{' '}
              <input value={label} onChange={(e) => setLabel(e.target.value)} placeholder="optional, e.g. first pass" />
            </label>
          </div>
          <p className="dl-dim">Use the protocol the main experiments will use: settings tuned under single edits do not transfer to sequential ones.</p>
        </section>

        <HeldConstant
          held={held}
          swept={Object.fromEntries(Object.entries(methods).map(([m, knobs]) => [m, Object.keys(knobs).filter((k) => knobs[k].length)]))}
          fixed={fixed}
          onFix={fix}
          models={models}
          runSettings={[
            ['Records', `${split === 'screen' ? 'the 10-edit screen (DL Edit General)' : 'dev split'} only, ${dsSize === 'full' ? 'all of it' : `${dsSize} per subset`}; test records are never used`],
            ['Design', design === 'lhs' ? `Latin hypercube, ${samples} samples + the current settings`
              : design === 'factorial2' ? `two-level factorial, ${centrePoints} centre run${centrePoints === 1 ? '' : 's'} per method`
              : design === 'one_at_a_time' ? 'stage-wise: one setting at a time' : 'every combination'],
            ['Editing protocol', editMode || 'batch'],
            ['Seed', String(seed)],
            ['Evaluation', 'before editing and once at the end; Original scorer (token match), fluency on every run'],
            ['Models', models.join(', ') || 'none chosen'],
            ['Datasets', `${dataPaths.length} subset${dataPaths.length === 1 ? '' : 's'}`],
          ]}
        />

        {ready && estimate?.missing_stats?.length > 0 && (
          <p className="dl-dim">Computes covariance statistics for {estimate.missing_stats.length} layer{estimate.missing_stats.length === 1 ? '' : 's'} first.</p>
        )}
        {ready && estimate?.skipped?.length > 0 && (
          <div className="dl-bar-warning">
            Skipped: {estimate.skipped.slice(0, 3).map((x) => `${x.method} on ${x.model}${x.data_path ? ` / ${x.data_path.split('/').pop()}` : ''} (${x.reason})`).join('; ')}
            {estimate.skipped.length > 3 ? `; and ${estimate.skipped.length - 3} more` : ''}
          </div>
        )}
        {ready && estimate?.error && <div className="dl-bar-warning">{estimate.error}</div>}
      </QueueDrawer>
    </div>
  )
}
