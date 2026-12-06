import { useState } from 'react'
import {
  CartesianGrid, ResponsiveContainer, Scatter, ScatterChart, Tooltip, XAxis, YAxis,
} from 'recharts'
import { SERIES } from './FactorView.jsx'
import { configurationFrontier } from '../../lib/configurationFrontier.js'

const TARGETS = [
  ['portability', 'Portability (known derived)'],
  ['invariance', 'Surface transfer (paraphrase + cross-lingual)'],
  ['propositional', 'Propositional consistency'],
]

function Mark({ cx, cy, payload, fill }) {
  if (cx == null || cy == null) return null
  if (payload.selected) {
    return <polygon transform={`translate(${cx},${cy})`} fill={fill} stroke="var(--text)" strokeWidth={1}
      points="0,-8 2,-3 8,-3 4,1 5,7 0,4 -5,7 -4,1 -8,-3 -2,-3" />
  }
  return payload.eligible
    ? <circle cx={cx} cy={cy} r={4} fill={fill} />
    : <path d={`M${cx - 4},${cy - 4}l8,8m-8,0l8,-8`} stroke={fill} strokeWidth={1.5} opacity={0.65} />
}

function ConfigTip({ active, payload, target }) {
  const p = payload?.[0]?.payload
  if (!active || !p) return null
  return <div className="hl-config-tip">
    <strong>{p.method} · {p.model}</strong>
    <div>Locality {p.locality.toFixed(1)}% · target {p[target].toFixed(1)}%</div>
    <div>{p.eligible ? 'Passes gates' : 'Fails gates'}{p.selected ? ' · recorded objective pick' : ''}</div>
    <div className="hl-config-settings">{Object.entries(p.settings).map(([k, v]) => `${k}: ${JSON.stringify(v)}`).join('; ')}</div>
  </div>
}

export default function ConfigurationCloud({ chart }) {
  const models = [...new Set(chart.points.map((p) => p.model))]
  const methods = [...new Set(chart.points.map((p) => p.method))]
  const [model, setModel] = useState(models[0] || '')
  const [target, setTarget] = useState('portability')
  const current = models.includes(model) ? model : models[0]
  const points = chart.points.filter((p) => p.model === current)
  const label = TARGETS.find(([key]) => key === target)[1]
  const pick = (ps, key) => ps.reduce((best, p) => !best || p[key] > best[key] ? p : best, null)
  const cell = (p) => p ? `${p.locality.toFixed(1)} / ${p[target].toFixed(1)}` : 'No eligible configuration'
  if (!points.length) return <p className="rx-empty">No readable configuration metrics in this checkout.</p>
  return <div className="hl-configurations">
    <div className="hl-config-controls">
      <label>Model <select value={current} onChange={(e) => setModel(e.target.value)}>
        {models.map((mo) => <option key={mo}>{mo}</option>)}
      </select></label>
      <label>Target <select value={target} onChange={(e) => setTarget(e.target.value)}>
        {TARGETS.map(([key, name]) => <option key={key} value={key}>{name}</option>)}
      </select></label>
    </div>
    <p className="hl-chart-note">Step 2 · {chart.points.length} configurations · 120 validation records · one seed</p>
    <p className="hl-chart-note">● passes gates · × fails gates · ★ recorded objective pick · lines: eligible frontiers</p>
    <div role="img" aria-label={`${current}: locality versus ${label}; each point is one tried configuration. Exact selections follow in the table.`}>
      <ResponsiveContainer width="100%" height={390}>
        <ScatterChart margin={{ top: 16, left: 18, bottom: 24, right: 18 }}>
          <CartesianGrid stroke="var(--border)" strokeDasharray="3 3" />
          <XAxis dataKey="locality" type="number" domain={[0, 100]} unit="%" name="Locality" stroke="var(--text-dim)"
            label={{ value: 'Locality (%)', position: 'insideBottom', offset: -15, fill: 'var(--text-dim)' }} />
          <YAxis dataKey={target} type="number" domain={[0, 100]} unit="%" name={label} stroke="var(--text-dim)" />
          <Tooltip content={<ConfigTip target={target} />} />
          {methods.map((me, i) => <Scatter key={`${me}-frontier`} name={me} data={configurationFrontier(points.filter((p) => p.method === me), target)}
            fill={SERIES[i % SERIES.length]} line={{ strokeWidth: 1.5 }} shape={() => null} isAnimationActive={false} />)}
          {methods.map((me, i) => <Scatter key={me} name={me} data={points.filter((p) => p.method === me)}
            fill={SERIES[i % SERIES.length]} shape={<Mark />} isAnimationActive={false} />)}
        </ScatterChart>
      </ResponsiveContainer>
    </div>
    <div className="hl-config-legend" aria-label="Methods">
      {methods.map((me, i) => <span key={me}><i style={{ background: SERIES[i % SERIES.length] }} />{me}</span>)}
    </div>
    <p className="hl-chart-note">Each table cell: locality % / {label.toLowerCase()} %. Alternative picks keep every original gate.</p>
    <div className="hl-grid-wrap" aria-live="polite">
      <table className="hl-table">
        <caption>{current} · counterfactual selections from the tried validation settings</caption>
        <thead><tr><th scope="col">Method · eligible / tried</th><th scope="col">Recorded objective pick</th>
          <th scope="col">Highest locality</th><th scope="col">Highest target</th></tr></thead>
        <tbody>{methods.map((me) => {
          const all = points.filter((p) => p.method === me)
          const eligible = all.filter((p) => p.eligible)
          const recorded = all.find((p) => p.selected)
          const alternatives = [recorded, pick(eligible, 'locality'), pick(eligible, target)]
          return <tr key={me}><th scope="row">{me} · {eligible.length} / {all.length}</th>
            {alternatives.map((p, j) => <td key={j} title={p?.run}>
              {p ? cell(p) : j === 0 ? 'Pick unavailable' : cell(p)}
              {p && !p.eligible && <span> (fails gates)</span>}
            </td>)}
          </tr>
        })}</tbody>
      </table>
    </div>
  </div>
}
