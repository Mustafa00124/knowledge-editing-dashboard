import { useMemo } from 'react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts'
import { pivot, beforeMask, BEFORE, NONE } from '../../lib/mainAnswers.js'

// Table and Graph tabs of the main results: one metric for every combination
// of a row factor and a column factor, every other factor averaged over.
// Both tabs share the same picks (Results.jsx keeps them).

export const SERIES = ['#6ea8fe', '#f7768e', '#9ece6a', '#e0af68', '#bb9af7', '#7dcfff', '#ff9e64', '#73daca',
  '#c0caf5', '#db4b4b']
const BEFORE_NOTE = {
  not_edit: ", leaving out questions the model already answered with the edit's answer before the edit",
  knew: ', only on questions where the model gave the original answer before the edit',
  didnt: ', only on questions where the model gave another answer, or none, before the edit',
  already: ", only on questions the model already answered with the edit's answer before the edit",
}
const fmt = (v) => (v === null || v === undefined ? '–' : v.toFixed(1))

export function Picker({ label, options, value, onChange }) {
  return (
    <div className="rx-picker">
      <span className="rx-picker-label">{label}</span>
      <div className="rx-pills" role="group" aria-label={label}>
        {options.map((o) => (
          <button key={o.key} type="button" className={`rx-pill${value === o.key ? ' is-on' : ''}`}
            aria-pressed={value === o.key} onClick={() => onChange(o.key)} title={o.title}>
            {o.label}
          </button>
        ))}
      </div>
    </div>
  )
}

export function FactorControls({ data, pick, setPick }) {
  const factors = data.factors.filter((f) => f.axis !== false).map((f) => ({ key: f.key, label: f.label }))
  const metric = data.metrics.find((m) => m.key === pick.metric)
  // Picking the other axis's factor swaps the two axes.
  const setRow = (key) => setPick((p) => (key === p.col ? { ...p, row: key, col: p.row } : { ...p, row: key }))
  const setCol = (key) => setPick((p) => {
    if (key !== p.row) return { ...p, col: key }
    return p.col === NONE ? p : { ...p, col: key, row: p.col }
  })
  return (
    <div className="rx-controls">
      <Picker label="Metric" value={pick.metric} onChange={(key) => setPick((p) => ({ ...p, metric: key }))}
        options={data.metrics.map((m) => ({ key: m.key, label: m.label, title: m.description }))} />
      {metric && <p className="rx-metric-note">{metric.description}</p>}
      <Picker label="Rows" value={pick.row} onChange={setRow} options={factors} />
      <Picker label="Columns" value={pick.col} onChange={setCol} options={[{ key: NONE, label: 'None' }, ...factors]} />
    </div>
  )
}

function usePivot(data, pick) {
  const mask = useMemo(() => beforeMask(data, pick.before), [data, pick.before])
  return useMemo(() => {
    const p = pivot(data, pick.metric, pick.row, pick.col, mask)
    // Levels with answers for this metric; a level whose value is still empty
    // (an objective part without answers there) shows as a dash.
    const rows = p.rows.filter((r) => p.rowAll(r.code)?.n)
    const cols = pick.col === NONE ? p.cols : p.cols.filter((c) => p.colAll(c.code)?.n)
    return { ...p, rows, cols }
  }, [data, pick, mask])
}

export function FactorTable({ data, pick }) {
  const p = usePivot(data, pick)
  const single = pick.col === NONE
  if (!p.rows.length) return <p className="rx-empty">No answers count toward this metric.</p>
  return (
    <div className="rx-table-wrap">
      <table className="rx-table">
        <thead>
          <tr>
            <th scope="col" className="rx-corner">{p.rowLabel}{!single && <span> \ {p.colLabel}</span>}</th>
            {!single && p.cols.map((c) => <th key={c.code} scope="col">{c.label}</th>)}
            <th scope="col" className="rx-all">{single ? 'Value' : 'All'}</th>
          </tr>
        </thead>
        <tbody>
          {p.rows.map((r) => {
            const vals = single ? [] : p.cols.map((c) => p.cell(r.code, c.code)?.value ?? null)
            const best = Math.max(...vals.filter((v) => v !== null))
            return (
              <tr key={r.code}>
                <th scope="row">{r.label}</th>
                {!single && p.cols.map((c, j) => {
                  const cell = p.cell(r.code, c.code)
                  return (
                    <td key={c.code} className={vals[j] !== null && vals[j] === best && p.cols.length > 1 ? 'is-best' : ''}
                      title={cell ? `${cell.n.toLocaleString()} answers` : 'no answers'}>
                      {fmt(cell?.value)}
                    </td>
                  )
                })}
                <td className="rx-all" title={`${(p.rowAll(r.code)?.n || 0).toLocaleString()} answers`}>
                  {fmt(p.rowAll(r.code)?.value)}
                </td>
              </tr>
            )
          })}
          {!single && (
            <tr className="rx-all-row">
              <th scope="row">All</th>
              {p.cols.map((c) => <td key={c.code}>{fmt(p.colAll(c.code)?.value)}</td>)}
              <td className="rx-all">{fmt(p.all?.value)}</td>
            </tr>
          )}
        </tbody>
      </table>
      <p className="rx-foot">
        Percent passed{BEFORE_NOTE[pick.before] || ''}. Locality questions always count. Every factor not picked as rows or columns is averaged over; "All" averages over the other
        axis too. {single ? '' : 'The best value in each row is highlighted. '}Hover a cell for how many answers it
        rests on.{pick.metric === 'objective' && ' A dash means one of the objective\'s parts has no answers there: portability counts only questions the model knew before the edit, and expansion (insert) records add a fact it never held.'}
      </p>
    </div>
  )
}

export function FactorGraph({ data, pick }) {
  const p = usePivot(data, pick)
  const single = pick.col === NONE
  if (!p.rows.length) return <p className="rx-empty">No answers count toward this metric.</p>
  const series = single ? [{ key: 'all', label: data.metrics.find((m) => m.key === pick.metric)?.label }]
    : p.cols.map((c) => ({ key: `c${c.code}`, label: c.label, code: c.code }))
  const rows = p.rows.map((r) => {
    const point = { name: r.label }
    for (const s of series) {
      const v = single ? p.rowAll(r.code)?.value : p.cell(r.code, s.code)?.value
      point[s.key] = v == null ? null : Math.round(v * 10) / 10
    }
    return point
  })
  const height = Math.max(320, Math.min(640, 40 + p.rows.length * (single ? 28 : 18 * series.length)))
  return (
    <div className="rx-graph">
      <ResponsiveContainer width="100%" height={height}>
        <BarChart data={rows} layout="vertical" margin={{ left: 12, right: 24, top: 8, bottom: 8 }}>
          <CartesianGrid strokeDasharray="3 3" horizontal={false} stroke="var(--border)" />
          <XAxis type="number" domain={[0, 100]} unit="%" stroke="var(--text-dim)" />
          <YAxis type="category" dataKey="name" width={170} stroke="var(--text-dim)" tick={{ fontSize: 12 }} />
          <Tooltip formatter={(v) => (v == null ? '–' : `${v}%`)} contentStyle={{ background: 'var(--panel)', border: '1px solid var(--border)' }} />
          {!single && <Legend />}
          {series.map((s, i) => <Bar key={s.key} dataKey={s.key} name={s.label} fill={SERIES[i % SERIES.length]} />)}
        </BarChart>
      </ResponsiveContainer>
      <p className="rx-foot">Same numbers as the Table: percent passed, every factor not picked averaged over.</p>
    </div>
  )
}
