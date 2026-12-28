import { useState } from 'react'
import { DotBox, FormalMark, modelLabel } from './SidsRecordCard.jsx'
import MethodDots, { OriginalDot, QuarterDot, quarterState } from './MethodDots.jsx'
import AuditDetailModal from './AuditDetailModal.jsx'
import SidResponseModal from './SidResponseModal.jsx'

export const names = { p1: 'Premise 1', p2: 'Premise 2', rule: 'Rule' }
const probes = { direct: 'Direct', paraphrase: 'Paraphrase', reasoning: 'Reasoning', near: 'Near locality', far: 'Far locality' }

function check(result, edit) {
  const formal = result?.interventions?.[edit.key]?.formal
  if (result?.stale || formal?.stale) return { status: 'stale' }
  return formal || { status: 'not_checked' }
}

// The record is verified only when the reasoning answer follows for every edit.
export function LogicTag({ record, result, edit }) {
  if (edit) return <FormalMark {...check(result, edit)} />
  const checks = record.interventions.map(e => check(result, e))
  const states = checks.map(c => c.status)
  const status = states.includes('fail') ? 'fail' : states.includes('stale') ? 'stale'
    : states.every(s => s === 'pass') ? 'pass' : 'not_checked'
  const lines = checks.map((c, i) => {
    const detail = c.status === 'not_checked' ? 'No formal check recorded for this edit'
      : c.status === 'stale' ? 'The record has changed' : c.checker || 'See the reasoning answer for this edit'
    return `${record.interventions[i].key}: ${c.status} (${detail})`
  })
  return <FormalMark status={status} lines={lines} />
}

// Each method has a separate reasoning result for each independent edit.
function ReasoningMethods({ record, saved, methods, models }) {
  const [selected, select] = useState(null)
  const short = { p1: 'P1', p2: 'P2', rule: 'R' }
  return <>
    {methods.map(method => <span className="sr-method" key={method.key} role="group" aria-label={method.label}>
      {method.label}
      {record.interventions.map(({ key }) => {
        const answers = saved?.interventions?.[key]?.queries?.reasoning?.methods?.[method.key] || {}
        const ran = models.filter(m => answers[m])
        const dots = Object.fromEntries(ran.map(m => [m, answers[m].after.dot]))
        const label = method.label + ' · ' + names[key] + ' edit · Reasoning'
        const scores = models.map(m => modelLabel(m) + ' ' +
          (dots[m] ? quarterState(dots[m]) : 'not run'))
        return <button type="button" className="sids-method-dot" key={key} disabled={!ran.length}
          title={[label, ...scores].join('\n')} aria-label={label}
          onClick={() => select({ method, key, answers, ran })}>
          <QuarterDot byModel={dots} models={models} />{short[key]}
        </button>
      })}
    </span>)}
    {selected && <SidResponseModal record={record.id} queryKey="reasoning"
      queryLabel={names[selected.key] + ' · Reasoning'} method={selected.method.key}
      methodLabel={selected.method.label} answers={selected.answers} models={selected.ran}
      model={selected.ran[0]} onClose={() => select(null)}
      statuses={Object.fromEntries(selected.ran.map(m => [m, selected.answers[m].after.dot.status]))} />}
  </>
}

export function ResponseDots({ record, edit, probe, status, labeled, fixed, summary = false }) {
  const [selected, setSelected] = useState(null)
  if (!status) return null
  const { models, methods, records } = status
  const saved = records[record.id]
  const expansion = record.operation === 'expansion'
  // Revision arms share one pre-edit prompt. Only the completed expansion
  // is common to all arms, since each edit leaves a different link out.
  const shared = summary && (expansion ? saved?.complete_expansion
    : record.interventions.map(e => saved?.interventions?.[e.key]?.queries?.reasoning)
        .find(q => q?.audit && Object.keys(q.audit).length))
  const query = summary ? shared : fixed ? records[record.id]?.fixed_knowledge?.[fixed.key]
    : records[record.id]?.interventions?.[edit.key]?.queries?.[probe]
  const audit = query?.audit || {}
  const original = Object.fromEntries(Object.entries(audit).map(([m, row]) => [m, row.status]))
  const byMethod = Object.fromEntries(Object.entries(query?.methods || {}).map(([key, rows]) =>
    [key, Object.fromEntries(Object.entries(rows).map(([m, row]) => [m, row.after.dot]))]))
  const label = summary ? (expansion ? 'Reasoning · All links supplied' : 'Reasoning')
    : fixed ? (fixed.kind === 'rule' ? 'Rule' : 'Premise') : names[edit.key] + ' · ' + probes[probe]
  const unknown = !fixed && !summary && expansion && !record.locality[probe]
  const answers = selected && (selected.method ? query.methods[selected.method.key] : audit)
  const detail = selected && {
    record: record.id, queryKey: summary && expansion ? 'complete_expansion' : fixed?.key || probe, queryLabel: label, answers, model: selected.model,
    models: models.filter(m => answers[m]), onClose: () => setSelected(null),
  }
  return <div className="sr-response" role="group" aria-label={label}>
    {summary && <span className="sr-question-label">{label}</span>}
    {labeled && <span className="sr-edit-name">{names[edit.key]}</span>}
    <DotBox models={<OriginalDot models={models} modelLabel={modelLabel} statuses={original}
      missing={unknown ? 'no pre-edit answer' : 'not audited'} onOpen={model => setSelected({ model })} />}
      methods={summary ? <ReasoningMethods record={record} saved={saved} methods={methods} models={models} />
        : !fixed && <MethodDots byMethod={byMethod} methods={methods} models={models} modelLabel={modelLabel}
        onOpen={(method, model) => setSelected({ method, model })} />} />
    {selected && (selected.method
      ? <SidResponseModal {...detail} method={selected.method.key} methodLabel={selected.method.label}
          statuses={Object.fromEntries(detail.models.map(m => [m, answers[m].after.dot.status]))} />
      : <AuditDetailModal {...detail} statuses={original} labelOf={modelLabel} />)}
  </div>
}
