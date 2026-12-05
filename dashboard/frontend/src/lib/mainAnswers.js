// Pivots over the main runs' tagged answers (backend results_headlines.answers):
// one metric for every combination of a row factor and a column factor, every
// other factor averaged over. Metrics follow the run summaries: percent passed,
// averaged within each record first and then over records, except pooled
// metrics (portability). A composite is the mean of its parts: the tuning
// objective needs every part, a first-level score (rewrite, invariance,
// reasoning, preservation) takes the parts that have answers ("partial").

const NONE = '__none__'
export { NONE }

// The "Before the edit" filter: which answers count, by what the unedited
// model answered. Locality questions have no such status and always count.
export const BEFORE = [
  { key: 'not_edit', label: "Didn't give the edit's answer", levels: ['knew', 'didnt'],
    title: "Knew the fact or gave another answer: drops questions the model already answered with the edit's answer" },
  { key: 'knew', label: 'Knew the fact', levels: ['knew'], title: 'Gave the original answer before the edit' },
  { key: 'didnt', label: "Didn't know it", levels: ['didnt'], title: 'Gave another answer, or none, before the edit' },
  { key: 'already', label: "Already gave the edit's answer", levels: ['already'],
    title: 'Already gave the answer the edit should produce: these passes say nothing about the edit' },
  { key: 'all', label: 'All answers', levels: null, title: 'Every answer, as the run summaries count them' },
]

// 1 for each answer the filter keeps.
export function beforeMask(data, key) {
  const opt = BEFORE.find((o) => o.key === key) || BEFORE[0]
  const mask = new Uint8Array(data.n).fill(1)
  if (!opt.levels) return mask
  const f = data.factors.find((x) => x.key === 'prior')
  const keep = new Set(f.levels.map((l, i) => (opt.levels.includes(l.value) || l.value === 'n/a' ? i : -1)))
  const col = data.columns.prior
  for (let i = 0; i < data.n; i++) mask[i] = keep.has(col[i]) ? 1 : 0
  return mask
}

// {cellKey: Map(record -> [sum, n])} for one metric's rows.
function tally(data, metric, keyOf, mask) {
  const cols = data.columns
  const out = new Map()
  for (let i = 0; i < data.n; i++) {
    const s = cols.score[i]
    if (s === null || !(cols.bits[i] & metric.bit) || (mask && !mask[i])) continue
    const k = keyOf(i)
    let cell = out.get(k)
    if (!cell) { cell = { pooled: [0, 0], records: new Map() }; out.set(k, cell) }
    cell.pooled[0] += s
    cell.pooled[1] += 1
    const r = cols.record[i]
    const acc = cell.records.get(r)
    if (acc) { acc[0] += s; acc[1] += 1 } else cell.records.set(r, [s, 1])
  }
  return out
}

function valueOf(cell, pooled) {
  if (!cell || !cell.pooled[1]) return null
  if (pooled) return (100 * cell.pooled[0]) / cell.pooled[1]
  let sum = 0
  for (const [s, n] of cell.records.values()) sum += s / n
  return (100 * sum) / cell.records.size
}

// {key: {value, n}} for each cell key keyOf gives, for one metric (composites
// included).
function cells(data, metricKey, keyOf, mask) {
  const metrics = Object.fromEntries(data.metrics.map((m) => [m.key, m]))
  const m = metrics[metricKey]
  const parts = m.parts ? m.parts.map((p) => metrics[p]) : [m]
  const tallies = parts.map((p) => tally(data, p, keyOf, mask))
  const keys = new Set(tallies.flatMap((t) => [...t.keys()]))
  const out = {}
  for (const k of keys) {
    const vals = parts.map((p, j) => valueOf(tallies[j].get(k), p.pooled))
    const n = tallies.reduce((acc, t) => acc + (t.get(k)?.pooled[1] || 0), 0)
    const have = vals.filter((v) => v !== null)
    const value = m.partial ? (have.length ? have.reduce((a, b) => a + b, 0) / have.length : null)
      : vals.some((v) => v === null) ? null : vals.reduce((a, b) => a + b, 0) / vals.length
    out[k] = { value, n }
  }
  return out
}

// The table: rows x columns of one metric, plus each row's and column's
// value over all the other factor's levels, and the overall value.
export function pivot(data, metricKey, rowKey, colKey, mask) {
  const cols = data.columns
  const rowF = data.factors.find((f) => f.key === rowKey)
  const colF = colKey === NONE ? null : data.factors.find((f) => f.key === colKey)
  const rc = cols[rowKey]
  const cc = colF ? cols[colKey] : null
  const body = cells(data, metricKey, (i) => `${rc[i]}|${cc ? cc[i] : 0}`, mask)
  const rowAll = cells(data, metricKey, (i) => rc[i], mask)
  const colAll = colF ? cells(data, metricKey, (i) => cc[i], mask) : {}
  const all = cells(data, metricKey, () => 0, mask)[0]
  const used = (f, codes) => f.levels.map((l, i) => ({ ...l, code: i })).filter((l) => codes.has(l.code))
  const rowCodes = new Set(Object.keys(rowAll).map(Number))
  const colCodes = new Set(Object.keys(colAll).map(Number))
  return {
    rows: used(rowF, rowCodes),
    cols: colF ? used(colF, colCodes) : [{ value: NONE, label: '', code: 0 }],
    cell: (r, c) => body[`${r}|${c}`] || null,
    rowAll: (r) => rowAll[r] || null,
    colAll: (c) => colAll[c] || null,
    all: all || null,
    rowLabel: rowF.label,
    colLabel: colF?.label || null,
  }
}
