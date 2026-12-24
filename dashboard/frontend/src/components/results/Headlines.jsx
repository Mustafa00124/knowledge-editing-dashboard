import { useEffect, useState } from 'react'
import {
  BarChart, Bar, Cell, ErrorBar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer,
  ScatterChart, Scatter, ReferenceLine, ZAxis,
} from 'recharts'
import { SERIES } from './FactorView.jsx'
import { api } from '../../api.js'
import ConfigurationCloud from './ConfigurationCloud.jsx'

// Headlines tab: questions about the main results grouped into sub-tabs, each
// answered in a few sentences computed from the runs (backend headline_cards.py,
// headline_tuning.py), with one chart and how the answer was computed. Answers
// speak in levels: rewrite, invariance, reasoning and preservation, then their
// parts. Every tab but Edit operations reads revision records only (its scope
// line says which). The Before-the-edit filter is the same setting as on the
// Table.

const TIP = { background: 'var(--panel)', border: '1px solid var(--border)' }
const AXIS = 'var(--text-dim)'

function Bars({ chart }) {
  // Categories down the side, one bar per group, 95% whiskers.
  const data = chart.rows.map((row) => {
    const point = { name: row.label }
    chart.groups.forEach((g, i) => {
      const v = row.values[i]
      point[`g${i}`] = v
      point[`e${i}`] = v == null || row.lo?.[i] == null ? [0, 0] : [Math.max(0, v - row.lo[i]), Math.max(0, row.hi[i] - v)]
    })
    return point
  })
  const unit = chart.unit || '%'
  const height = 50 + chart.rows.length * Math.max(30, 20 * chart.groups.length) + (chart.groups.length > 1 ? 24 : 0)
  return (
    <ResponsiveContainer width="100%" height={height}>
      <BarChart data={data} layout="vertical" margin={{ left: 8, right: 28 }}>
        <CartesianGrid strokeDasharray="3 3" horizontal={false} stroke="var(--border)" />
        <XAxis type="number" domain={chart.domain || [0, 100]} unit={unit} stroke={AXIS} allowDataOverflow />
        <YAxis type="category" dataKey="name" width={170} stroke={AXIS} tick={{ fontSize: 12 }} />
        <Tooltip contentStyle={TIP} formatter={(v) => (Array.isArray(v) ? null : v == null ? '–' : `${v}${unit}`)} />
        {chart.groups.length > 1 && <Legend />}
        {chart.groups.map((g, i) => (
          <Bar key={g} dataKey={`g${i}`} name={g} fill={SERIES[i % SERIES.length]}>
            {chart.rows.some((row) => row.faint) && chart.rows.map((row, k) => (
              <Cell key={k} fillOpacity={row.faint?.[i] ? 0.25 : 1} />
            ))}
            <ErrorBar dataKey={`e${i}`} width={4} stroke="var(--text)" direction="x" />
          </Bar>
        ))}
      </BarChart>
    </ResponsiveContainer>
  )
}

function Trade({ chart }) {
  const methods = [...new Set(chart.points.map((p) => p.method))]
  const domain = chart.domain || [40, 100]
  return (
    <ResponsiveContainer width="100%" height={340}>
      <ScatterChart margin={{ left: 8, right: 24, top: 12, bottom: 8 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="var(--border)" />
        <XAxis type="number" dataKey="x" name={chart.x} unit="%" domain={domain} stroke={AXIS}
          label={{ value: chart.x, position: 'insideBottom', offset: -4, fill: AXIS, fontSize: 12 }} />
        <YAxis type="number" dataKey="y" name={chart.y} unit="%" domain={domain} stroke={AXIS}
          label={{ value: chart.y, angle: -90, position: 'insideLeft', fill: AXIS, fontSize: 12 }} />
        <ZAxis range={[90, 90]} />
        {chart.gate_x != null && (
          <ReferenceLine x={chart.gate_x} stroke="var(--text-dim)" strokeDasharray="5 4"
            label={{ value: 'locality gate', fill: AXIS, fontSize: 11, position: 'top' }} />
        )}
        <Tooltip contentStyle={TIP} formatter={(v) => `${v}%`} labelFormatter={() => ''} />
        <Legend />
        {methods.map((m, i) => (
          <Scatter key={m} name={m} data={chart.points.filter((p) => p.method === m)} fill={SERIES[i % SERIES.length]} />
        ))}
      </ScatterChart>
    </ResponsiveContainer>
  )
}

function Grid({ chart }) {
  const [selected, setSelected] = useState(null)
  const [lo, hi] = chart.scale || [0, 100]
  const best = new Set((chart.best || []).map(([i, j]) => `${i}|${j}`))
  const shade = (v) => (v == null ? 'transparent'
    : `color-mix(in srgb, var(--accent) ${Math.round(6 + 50 * Math.max(0, Math.min(1, (v - lo) / (hi - lo || 1))))}%, transparent)`)
  const show = (v) => (v == null ? '–' : chart.unit === 'r' ? v.toFixed(2) : v.toFixed(1))
  const cellShade = (v) => chart.diverging && v != null
    ? `color-mix(in srgb, ${SERIES[v < 0 ? 3 : 0]} ${Math.round(6 + 50 * Math.abs(v))}%, transparent)` : shade(v)
  return (
    <div className="hl-grid-wrap">
      <div className="hl-grid-row">
      <table className="hl-grid">
        <thead>
          {chart.col_groups?.length > 0 && (
            <tr className="hl-grid-groups">
              <th scope="col" aria-hidden="true" />
              {chart.col_groups.map((g, i) => <th key={i} scope="colgroup" colSpan={g.span}>{g.label}</th>)}
            </tr>
          )}
          <tr>
            <th scope="col" className="hl-grid-corner">{chart.rows_label} \ {chart.cols_label}</th>
            {chart.cols.map((c) => <th key={c} scope="col">{c}</th>)}
          </tr>
        </thead>
        <tbody>
          {chart.rows.map((r, i) => (
            <tr key={r}>
              <th scope="row">{r}</th>
              {chart.values[i].map((v, j) => (
                <td key={j} style={{ background: cellShade(v) }} title={chart.details?.[i]?.[j]}
                  aria-label={chart.details?.[i]?.[j] ? `${r}, ${chart.cols[j]}: ${show(v)}; ${chart.details[i][j]}` : undefined}
                  className={[best.has(`${i}|${j}`) && 'is-best', chart.faint?.[i]?.[j] && 'is-faint'].filter(Boolean).join(' ')}>
                  {chart.details ? <button type="button" className="hl-correlation-cell"
                    aria-label={`${r}, ${chart.cols[j]}: ${show(v)}; show sample size and interval`}
                    aria-pressed={selected?.[0] === i && selected?.[1] === j}
                    onClick={() => setSelected([i, j])}>{show(v)}</button> : show(v)}
                  {chart.counts?.[i]?.[j] && <small style={{ display: 'block', fontWeight: 400 }}>{chart.counts[i][j]}</small>}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
      <GridKey chart={chart} lo={lo} hi={hi} />
      </div>
      {chart.details && <p className="hl-chart-note" aria-live="polite">
        {selected ? `${chart.rows[selected[0]]} ↔ ${chart.cols[selected[1]]}: ${chart.details[selected[0]][selected[1]]}`
          : chart.details_hint || 'Select a cell for its sample size and 95% interval. Positive values mean scores rise together; negative values mean they move in opposite directions.'}
      </p>}
    </div>
  )
}

function GridKey({ chart, lo, hi }) {
  // What the cell colour means: a gradient strip from the top of the scale to
  // the bottom, plus swatches for the best-cell outline and greyed cells.
  const mix = (c, p) => `color-mix(in srgb, ${c} ${p}%, transparent)`
  const fmt = (v) => (chart.unit === 'r' ? (v > 0 ? `+${v}` : `${v}`) : `${Math.round(v * 10) / 10}${chart.unit === '%' ? '%' : ''}`)
  const gradient = chart.diverging
    ? `linear-gradient(to bottom, ${mix(SERIES[0], 56)}, ${mix(SERIES[0], 6)} 50%, ${mix(SERIES[3], 6)} 50%, ${mix(SERIES[3], 56)})`
    : `linear-gradient(to bottom, ${mix('var(--accent)', 56)}, ${mix('var(--accent)', 6)})`
  const ticks = chart.diverging ? [hi, 0, lo] : [hi, (lo + hi) / 2, lo]
  const anyFaint = chart.faint?.some((r) => r.some(Boolean))
  return (
    <div className="hl-grid-key" aria-label={`Colour key: ${chart.key || 'value'}, from ${fmt(lo)} to ${fmt(hi)}`}>
      <div className="hl-grid-key-title">{chart.key || 'Value'}</div>
      <div className="hl-grid-key-scale">
        <div className="hl-grid-key-bar" style={{ background: gradient }} />
        <div className="hl-grid-key-ticks">{ticks.map((t, i) => <span key={i}>{fmt(t)}</span>)}</div>
      </div>
      {chart.diverging && <div className="hl-grid-key-item">Above 0: rise together; below: opposite</div>}
      {chart.best?.length > 0 && (
        <div className="hl-grid-key-item"><span className="hl-grid-key-swatch is-best" />Best in its {chart.best_of || 'column'}</div>
      )}
      {anyFaint && <div className="hl-grid-key-item"><span className="hl-grid-key-swatch is-faint" />Not significant (5%)</div>}
    </div>
  )
}

function Table({ chart }) {
  return (
    <div className="hl-grid-wrap">
      <table className="hl-table">
        <thead><tr>{chart.columns.map((c) => <th key={c} scope="col">{c}</th>)}</tr></thead>
        <tbody>
          {chart.rows.map((row, i) => <tr key={i}>{row.map((v, j) => <td key={j}>{v}</td>)}</tr>)}
        </tbody>
      </table>
    </div>
  )
}

function Stacked({ chart }) {
  const data = chart.rows.map((r) => ({ name: r.label, ...r.values }))
  return (
    <>
      <ResponsiveContainer width="100%" height={80 + data.length * 36}>
        <BarChart data={data} layout="vertical" margin={{ left: 8, right: 24 }}>
          <CartesianGrid strokeDasharray="3 3" horizontal={false} stroke="var(--border)" />
          <XAxis type="number" domain={[0, 100]} unit="%" stroke={AXIS} />
          <YAxis type="category" dataKey="name" width={110} stroke={AXIS} />
          <Tooltip contentStyle={TIP} formatter={(v) => `${v}%`} />
          <Legend />
          {chart.keys.map((k, i) => <Bar key={k} dataKey={k} stackId="a" fill={SERIES[(i + 1) % SERIES.length]} />)}
        </BarChart>
      </ResponsiveContainer>
      {chart.extra && <Chart chart={chart.extra} />}
    </>
  )
}

const CHARTS = { bars: Bars, scatter: Trade, grid: Grid, table: Table, stacked: Stacked, configurations: ConfigurationCloud }

function Chart({ chart }) {
  if (chart?.type === 'panels') return <div className="hl-chart-panels">{chart.charts.map((child, i) => <Chart key={i} chart={child} />)}</div>
  const C = CHARTS[chart?.type]
  if (!C) return null
  return (
    <>
      {chart.title && <h3 className="hl-chart-title">{chart.title}</h3>}
      <C chart={chart} />
      {chart.note && <p className="hl-chart-note">{chart.note}</p>}
      {chart.type === 'bars' && chart.extra && <Chart chart={chart.extra} />}
    </>
  )
}

export default function Headlines({ before }) {
  const [cache, setCache] = useState({})
  const [error, setError] = useState(null)
  const [tab, setTab] = useState(() => new URLSearchParams(window.location.search).get('headline') || 'overview')
  const data = cache[before]
  useEffect(() => {
    if (cache[before]) return
    setError(null)
    api.mainHeadlines(before).then((d) => setCache((c) => ({ ...c, [before]: d })))
      .catch((e) => setError(String(e.message || e)))
  }, [before, cache])

  if (error) return <p className="archive-line archive-line-warn">{error}</p>
  if (!data) return <p className="rx-empty">Working out the headlines (reading every run and resampling the records takes about half a minute the first time)…</p>
  const coverage = data.compatibility?.counts?.after || {}
  const excluded = (coverage.incompatible || 0) + (coverage.unverified || 0)
  const baseCoverage = data.compatibility?.counts?.before || {}
  const baseExcluded = (baseCoverage.incompatible || 0) + (baseCoverage.unverified || 0)
  const coverageNote = (excluded || baseExcluded || coverage.not_asked || coverage.legacy) ? (
    <p className="archive-line archive-line-warn">
      {excluded.toLocaleString()} saved answers excluded because their questions changed or cannot be verified.{' '}
      {baseExcluded.toLocaleString()} baseline answers excluded from prior-knowledge filtering.{' '}
      {(coverage.not_asked || 0).toLocaleString()} current questions have no saved answer.{' '}
      {(coverage.legacy || 0).toLocaleString()} answers matched using legacy metadata; missing format tags were inferred where possible.
    </p>
  ) : null
  if (!data.tabs?.length) return <>{coverageNote}<p className="rx-empty">No compatible main results for this filter.</p></>
  const current = data.tabs.find((t) => t.key === tab) || data.tabs[0]
  return (
    <div className="hl">
      {current.key !== 'preedit' && coverageNote}
      {data.n > 0 && current.key !== 'preedit' && <p className="hl-intro">
        {data.records.toLocaleString()} records · {data.queries?.toLocaleString() ?? '…'} unique queries ·{' '}
        {(data.judged_answers ?? data.n).toLocaleString()} judged answers · {data.runs} runs
      </p>}
      <nav className="hl-tabs" aria-label="Headline topics">
        {/* The experiment's own factors first; how the setup was chosen
            (tuning, model audit) on a second row. */}
        {[['main', 'Main experimental factors'], ['secondary', 'Secondary']].map(([group, title]) => {
          const tabs = data.tabs.filter((t) => (t.group || 'main') === group)
          return tabs.length > 0 && (
            <div key={group} className={`hl-tab-row${title ? ' is-secondary' : ''}`}>
              {title && <span className="hl-tab-row-title">{title}</span>}
              {tabs.map((t) => (
                <button key={t.key} type="button" className={`hl-tab${t.key === current.key ? ' is-on' : ''}`}
                  aria-pressed={t.key === current.key} onClick={() => setTab(t.key)}>
                  {t.label}<span className="hl-tab-n">{t.cards.length}</span>
                </button>
              ))}
            </div>
          )
        })}
      </nav>
      {current.scope && <p className="hl-scope">{current.scope}</p>}
      <nav className="hl-index" aria-label="Questions">
        <ol>
          {current.cards.map((h) => <li key={h.id}><a href={`#hl-${current.key}-${h.id}`}>{h.question}</a></li>)}
        </ol>
      </nav>
      {current.cards.map((h, i) => (
        <section key={h.id} id={`hl-${current.key}-${h.id}`} className="hl-card">
          <h2 className="hl-q"><span className="hl-num">{i + 1}</span>{h.question}</h2>
          {h.verdict && <p className="hl-verdict">{h.verdict}</p>}
          <p className="hl-a">{h.answer}</p>
          {h.chart && <div className="hl-chart"><Chart chart={h.chart} /></div>}
          {h.how && (
            <details className="hl-how">
              <summary>How this is computed</summary>
              <p>{h.how}</p>
            </details>
          )}
        </section>
      ))}
    </div>
  )
}
