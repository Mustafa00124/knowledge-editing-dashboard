import {
  CartesianGrid, ResponsiveContainer, Scatter, ScatterChart, Tooltip, XAxis, YAxis,
} from 'recharts'
import { SERIES } from './FactorView.jsx'
import { configurationFrontier } from '../../lib/configurationFrontier.js'

// Our levels, as in the main results; x axis is Preservation.
const TARGETS = [
  ['reasoning', 'Reasoning', 'propositional, concept, relational, premise revision'],
  ['invariance', 'Invariance', 'paraphrase, contextual, cross-lingual, answer retraction'],
]
// One shape per model, so both models share a chart.
const SHAPES = ['circle', 'triangle', 'square', 'diamond']
const DASHES = [undefined, '5 3', '2 2', '8 3 2 3']

function shapePath(shape, cx, cy, r) {
  if (shape === 'triangle') return `M${cx},${cy - r * 1.2}L${cx + r * 1.1},${cy + r * 0.8}L${cx - r * 1.1},${cy + r * 0.8}Z`
  if (shape === 'square') return `M${cx - r},${cy - r}h${2 * r}v${2 * r}h${-2 * r}Z`
  if (shape === 'diamond') return `M${cx},${cy - r * 1.3}L${cx + r * 1.3},${cy}L${cx},${cy + r * 1.3}L${cx - r * 1.3},${cy}Z`
  return `M${cx - r},${cy}a${r},${r} 0 1,0 ${2 * r},0a${r},${r} 0 1,0 ${-2 * r},0`
}

// Filled: passes every gate. Hollow: breaks one. Ringed and larger: the chosen configuration.
function Mark({ cx, cy, payload, fill, shape }) {
  if (cx == null || cy == null) return null
  if (payload.selected) {
    return <g>
      <path d={shapePath(shape, cx, cy, 9)} fill="none" stroke="var(--text)" strokeWidth={1.5} />
      <path d={shapePath(shape, cx, cy, 5.5)} fill={fill} />
    </g>
  }
  return payload.eligible
    ? <path d={shapePath(shape, cx, cy, 3.6)} fill={fill} opacity={0.85} />
    : <path d={shapePath(shape, cx, cy, 3.6)} fill="none" stroke={fill} strokeWidth={1.2} opacity={0.55} />
}

function LegendShape({ shape, fill = 'var(--text-dim)', hollow, ring }) {
  return <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true">
    {ring && <path d={shapePath(shape, 8, 8, 7)} fill="none" stroke="var(--text)" strokeWidth={1.3} />}
    <path d={shapePath(shape, 8, 8, ring ? 4 : 4.5)} fill={hollow ? 'none' : fill} stroke={hollow ? fill : 'none'} strokeWidth={1.3} />
  </svg>
}

const pct = (v) => (v == null ? '?' : `${Math.round(v)}%`)
// "rewrite 80% (needs 90%), grammar 88% (needs 90%)"
const broken = (p) => (p.failed || []).map(([gate, v, need]) => `${gate} ${pct(v)} (needs ${Math.round(need)}%)`).join(', ')
const span = (ps, key) => {
  if (!ps.length) return '–'
  const vs = ps.map((p) => p[key])
  const lo = Math.round(Math.min(...vs)); const hi = Math.round(Math.max(...vs))
  return lo === hi ? `${lo}%` : `${lo}–${hi}%`
}
// Highest on key; ties go to the higher value on the other axis.
const pick = (ps, key, other) => ps.reduce((best, p) => !best || p[key] > best[key]
  || (p[key] === best[key] && p[other] > best[other]) ? p : best, null)

// The highest setting tried on `metric`, red when it breaks a gate, with the best gate-passing one under it.
function Peak({ all, metric, other }) {
  const p = pick(all, metric, other)
  if (!p) return <td>–</td>
  const fallback = pick(all.filter((q) => q.eligible), metric, other)
  return <td title={`${p.label}\n${p.run}`} className={p.eligible ? '' : 'hl-config-bad'}>
    <strong>{pct(p[metric])}</strong> <span className="hl-config-at">at {other} {pct(p[other])}</span>
    {p.selected && <div className="hl-config-fallback">the chosen setting</div>}
    {!p.eligible && <div className="hl-config-broken">breaks {broken(p)}</div>}
    {!p.eligible && (fallback
      ? <div className="hl-config-fallback">best passing every gate: {pct(fallback[metric])} at {other} {pct(fallback[other])}</div>
      : <div className="hl-config-fallback">no setting passes every gate</div>)}
  </td>
}

function ConfigTip({ active, payload, target }) {
  const p = payload?.[0]?.payload
  if (!active || !p) return null
  return <div className="hl-config-tip">
    <strong>{p.method} · {p.model}</strong>{p.selected && ' · chosen configuration'}
    <div>Preservation {pct(p.preservation)} (locality {pct(p.locality)}, fluency {pct(p.fluency)}) · {target[1].toLowerCase()} {pct(p[target[0]])} · rewrite {pct(p.rewrite)}</div>
    <div>{p.eligible ? 'Passes every gate' : `Breaks ${broken(p)}`}</div>
    <div>{p.step}{p.label ? ` · ${p.label}` : ''}</div>
    <div className="hl-config-settings">{Object.entries(p.settings).map(([k, v]) => `${k}: ${JSON.stringify(v)}`).join('; ')}</div>
  </div>
}

function Table({ points, models, methods, families }) {
  return <div className="hl-grid-wrap">
    <table className="hl-table hl-config-table">
      <caption>
        What the settings we tried could reach, against the one we chose. <strong>Chosen</strong> is the configuration
        tuning kept at step 4: the highest tuning objective (mean of paraphrase, portability, cross-lingual and
        propositional) among the settings passing every gate. Scores are our levels on the validation revision
        records, as in the main results. Rewrite is left out: every chosen setting is at 91–100%.
      </caption>
      <thead>
        <tr>
          <th scope="col" rowSpan={2}>Method</th><th scope="col" rowSpan={2}>Model</th>
          <th scope="col" rowSpan={2}>Settings passing / tried</th>
          <th scope="colgroup" colSpan={3} className="hl-config-group">Chosen configuration</th>
          <th scope="colgroup" colSpan={2} className="hl-config-group">Range among settings passing every gate</th>
          <th scope="colgroup" colSpan={2} className="hl-config-group">Highest reached by any setting tried</th>
        </tr>
        <tr>
          <th scope="col">Invariance</th><th scope="col">Reasoning</th><th scope="col">Preservation</th>
          <th scope="col">Reasoning</th><th scope="col">Preservation</th>
          <th scope="col">Reasoning</th><th scope="col">Preservation</th>
        </tr>
      </thead>
      <tbody>{families.map((fam) => [
        <tr key={fam} className="hl-config-family"><th scope="rowgroup" colSpan={10}>{fam}</th></tr>,
        ...methods.filter((me) => points.some((p) => p.method === me && p.family === fam)).flatMap((me) => {
          const rows = models.filter((mo) => points.some((p) => p.method === me && p.model === mo))
          return rows.map((mo, i) => {
            const all = points.filter((p) => p.method === me && p.model === mo)
            const ok = all.filter((p) => p.eligible)
            const c = all.find((p) => p.selected)
            return <tr key={`${me}-${mo}`}>
              {!i && <th scope="rowgroup" rowSpan={rows.length}>{me}</th>}
              <td>{mo}{c?.label && <div className="hl-config-label">{c.label}</div>}</td>
              <td>{ok.length} / {all.length}</td>
              {c ? <>
                <td>{pct(c.invariance)}</td><td><strong>{pct(c.reasoning)}</strong></td><td><strong>{pct(c.preservation)}</strong></td>
              </> : <td colSpan={3}>No chosen configuration found</td>}
              <td>{span(ok, 'reasoning')}</td><td>{span(ok, 'preservation')}</td>
              <Peak all={all} metric="reasoning" other="preservation" />
              <Peak all={all} metric="preservation" other="reasoning" />
            </tr>
          })
        }),
      ])}</tbody>
    </table>
    <p className="hl-chart-note">Gates: rewrite ≥90%, locality ≥70%, answer diversity ≥75% and grammar ≥90% of the unedited model. Red: the highest setting breaks a gate (named, with its value); the line under it is the best one passing every gate. Hover a cell for its full settings.</p>
  </div>
}

function TargetChart({ points, models, methods, target }) {
  const [key, name, detail] = target
  return <figure className="hl-config-chart">
    <figcaption>{name}{detail && <span> ({detail})</span>}</figcaption>
    <div role="img" aria-label={`Preservation versus ${name.toLowerCase()} for every configuration tried, both models; the table above gives the exact selections.`}>
      <ResponsiveContainer width="100%" height={300}>
        <ScatterChart margin={{ top: 10, left: 0, bottom: 20, right: 12 }}>
          <CartesianGrid stroke="var(--border)" strokeDasharray="3 3" />
          <XAxis dataKey="preservation" type="number" domain={[40, 100]} unit="%" name="Preservation" stroke="var(--text-dim)"
            label={{ value: 'Preservation (%)', position: 'insideBottom', offset: -12, fill: 'var(--text-dim)' }} />
          <YAxis dataKey={key} type="number" domain={[0, 100]} unit="%" name={name} stroke="var(--text-dim)" width={48} />
          <Tooltip content={<ConfigTip target={target} />} />
          {models.flatMap((mo, j) => methods.map((me, i) => <Scatter key={`${me}-${mo}-frontier`} name={`${me} ${mo}`}
            data={configurationFrontier(points.filter((p) => p.method === me && p.model === mo), key, 'preservation')}
            fill={SERIES[i % SERIES.length]} line={{ strokeWidth: 1.3, strokeDasharray: DASHES[j % DASHES.length] }}
            shape={() => null} isAnimationActive={false} />))}
          {models.flatMap((mo, j) => methods.map((me, i) => <Scatter key={`${me}-${mo}`} name={`${me} ${mo}`}
            data={points.filter((p) => p.method === me && p.model === mo)} fill={SERIES[i % SERIES.length]}
            shape={<Mark shape={SHAPES[j % SHAPES.length]} />} isAnimationActive={false} />))}
        </ScatterChart>
      </ResponsiveContainer>
    </div>
  </figure>
}

export default function ConfigurationCloud({ chart }) {
  const points = chart.points
  const models = [...new Set(points.map((p) => p.model))]
  const methods = [...new Set(points.map((p) => p.method))]
  const families = [...new Set(points.map((p) => p.family || 'Methods'))]
  if (!points.length) return <p className="rx-empty">No readable configuration metrics in this checkout.</p>
  // Points from before the levels were added (an open page kept old data across a code reload).
  if (points.some((p) => p.preservation == null || p.reasoning == null || p.invariance == null)) {
    return <p className="rx-empty">These tuning results came from an older version of the backend. Reload the page to see the table and charts.</p>
  }
  return <div className="hl-configurations">
    <p className="hl-chart-note">Tuning steps 2–4 · {points.length} configurations · 120 validation records · one seed</p>
    <Table points={points} models={models} methods={methods} families={families} />
    <div className="hl-config-legend" aria-label="Method colours">
      {methods.map((me, i) => <span key={me}><i style={{ background: SERIES[i % SERIES.length] }} />{me}</span>)}
    </div>
    <div className="hl-config-legend" aria-label="Chart marks">
      {models.map((mo, j) => <span key={mo}><LegendShape shape={SHAPES[j % SHAPES.length]} />{mo}
        <svg width="22" height="8" aria-hidden="true"><line x1="0" y1="4" x2="22" y2="4" stroke="var(--text-dim)" strokeWidth="1.5" strokeDasharray={DASHES[j % DASHES.length]} /></svg></span>)}
      <span><LegendShape shape="circle" />passes every gate</span>
      <span><LegendShape shape="circle" hollow />breaks a gate</span>
      <span><LegendShape shape="circle" ring />chosen configuration</span>
      <span>lines: best trade-off among gate-passing settings</span>
    </div>
    <div className="hl-config-charts">
      {TARGETS.map((t) => <TargetChart key={t[0]} points={points} models={models} methods={methods} target={t} />)}
    </div>
  </div>
}
