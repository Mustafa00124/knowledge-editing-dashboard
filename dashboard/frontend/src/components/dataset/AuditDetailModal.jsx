import { useEffect, useState } from 'react'
import { api } from '../../api.js'
import { GapBadge, LevelMarks, HINT_LEVELS } from '../../lib/gapReading.jsx'

// One audit dot explained: what the model was asked, what it answered, the
// judge's label, and (for a red dot) which knowledge parts behind the answer
// it lacks. Parts and verdict come from the backend
// (model_audit_reader.audit_detail / diagnose): the record's premises for the
// fact itself; for a derived query the original fact, its bridge and
// revision facts and the relation property its derivation relies on.

const STATUS_LABEL = { unscored: 'unscored', green: 'green', red: 'red', yellow: 'not audited', na: 'not asked', given: 'given' }
const KIND_LABEL = {
  premise: 'Premise', bridge: 'Bridge', revision: 'Revision fact', relation: 'Relation property',
  side_fact: 'Side fact', fact: 'Original fact',
}
const KEY_LABEL = (key) => key.replace(/_/g, ' ').replace(/^\w/, (c) => c.toUpperCase())

function Dot({ status }) {
  return <span className={`sids-audit-dot is-${status === 'given' ? 'na' : status}`} aria-hidden="true" />
}

function Judgment({ row }) {
  const old = row.previous_judgment || row.previous
  return (
    <>
      <code>{row.label || 'no label'}</code>
      {row.overwritten_by_codex && <strong className="sids-ad-override">Overwritten by Codex</strong>}
      {row.reason && <> {row.reason}</>}
      {old && (row.overwritten_by_codex || (row.previous && old.score !== row.score)) && (
        <details className="sids-ad-original">
          <summary>Original judgment · {old.label}</summary>
          <div>{old.reason || 'No reason recorded'}</div>
          {row.overwritten_at && <small>Updated {new Date(row.overwritten_at).toLocaleString()}</small>}
        </details>
      )}
    </>
  )
}

// What the model was asked and answered for one query.
function Answer({ q, showKey }) {
  const why = q.stale ? 'stale: the record changed after this run' : !q.asked && q.status === 'yellow' ? 'not in this run' : null
  return (
    <div className={`sids-ad-answer is-${q.status}`}>
      <div className="sids-ad-row">
        <Dot status={q.status} />
        {showKey && <span className="sids-leaf-role">{KEY_LABEL(q.key)}</span>}
        <span className="sids-ad-status">{STATUS_LABEL[q.status] || q.status}{why ? ` (${why})` : ''}</span>
      </div>
      <p className="sids-ad-prompt">{q.prompt}</p>
      <dl className="sids-ad-fields">
        <div><dt>Expected</dt><dd>{q.expected ?? (q.status === 'unscored' ? 'Unknown before expansion' : 'none (not asked)')}{q.rule === 'not_new' ? ' (passes when NOT given)' : ''}</dd></div>
        {q.asked && q.original_accept?.length > 0 && <div><dt>Also accepted</dt><dd>{q.original_accept.join(' · ')}</dd></div>}
        {q.asked && q.grading_hint && <div><dt>Grading guide</dt><dd>{q.grading_hint}</dd></div>}
        {q.asked && <div><dt>Answered</dt><dd>{q.response || <em>empty</em>}</dd></div>}
        {q.asked && <div><dt>Judge</dt><dd><Judgment row={q} /></dd></div>}
      </dl>
    </div>
  )
}

// The hint levels: the same question with the facts it rests on given first
// (B: bridge facts, R: the rule, Both). The gap reading (backend) says what
// the pattern of passes means.
function InContext({ item }) {
  const c = item.in_context
  if (!c) return null
  const marks = {}
  for (const l of c.levels) marks[l.level] = l.asked && !l.stale ? l.status : 'yellow'
  return (
    <div className="sids-ad-diagnosis">
      <span className="sids-leaf-role">With hints</span>
      <div className="gap-head">
        <LevelMarks plain={item.status === 'na' ? null : item.status} levels={marks} />
        <GapBadge reading={c.reading} />
      </div>
      {c.levels.map((l) => {
        const status = !l.asked ? 'yellow' : l.status
        const name = HINT_LEVELS.find((h) => h.key === l.level)?.name || l.level
        return (
          <div key={l.level} className={`sids-ad-answer is-${status}`}>
            <div className="sids-ad-row">
              <Dot status={status} />
              <span className="sids-ad-status">{name}: {STATUS_LABEL[status] || status}{!l.asked ? ' (not in this run)' : l.stale ? ' (stale: the hint or record changed after this run)' : ''}</span>
            </div>
            <ul className="sids-ad-parts">{l.facts.map((f, i) => <li key={i} className="sids-ad-part"><span className="sids-ad-part-text">{f}{l.rules.includes(f) ? ' (rule)' : ''}</span></li>)}</ul>
            {l.asked && (
              <dl className="sids-ad-fields">
                <div><dt>Answered</dt><dd>{l.response || <em>empty</em>}</dd></div>
                <div><dt>Judge</dt><dd><Judgment row={l} /></dd></div>
              </dl>
            )}
          </div>
        )
      })}
    </div>
  )
}

function Part({ p }) {
  const asked = p.status !== 'given' && p.kind !== 'fact'
  return (
    <li className="sids-ad-part">
      <Dot status={p.status} />
      <div>
        <span className="sids-leaf-role">{KIND_LABEL[p.kind] || p.kind}{p.status === 'given' ? ' (given in the prompt)' : ''}</span>
        <span className="sids-ad-part-text">{p.kind === 'relation' ? <code>{p.text}</code> : p.text}</span>
        {asked && (
          <span className="sids-ad-dim">
            {p.prompt ? <>Asked: {p.prompt} <em>({p.expected})</em></> : 'No check question for this part.'}
            {p.response != null && <> Answered: {p.response}</>}
            {p.stale && ' (stale: asked with an older wording)'}
            {p.status === 'yellow' && p.response == null && p.prompt && ' Not asked in this run.'}
          </span>
        )}
        {asked && p.overwritten_by_codex && <div><Judgment row={p} /></div>}
        {p.kind === 'fact' && <span className="sids-ad-dim">Its direct and paraphrase queries.</span>}
      </div>
    </li>
  )
}

// Status counts over a family's audited variants, for its tab.
function familyTally(fam, statuses, shown = () => true) {
  const t = { green: 0, red: 0, yellow: 0 }
  for (const v of fam.variants.filter(shown)) { const s = statuses?.[v.model]; if (s && t[s] != null) t[s] += 1 }
  return t
}
const sizeLabel = (b) => (b == null ? '' : `${b >= 10 ? Math.round(b) : b}B`)

export default function AuditDetailModal({ record, model: firstModel, models, statuses: firstStatuses, queryKey, queryLabel, labelOf, onClose, only, answers }) {
  // Family tabs (one per model family) and variant subtabs (base, instruct,
  // thinking). `only` (the Edited view): just those models; otherwise every
  // audited model is reachable, not only the dot's quarters.
  const shownVariant = (v) => v.audited && (!only || only.includes(v.model))
  const [model, setModel] = useState(firstModel)
  const [layout, setLayout] = useState(null)
  const [data, setData] = useState(null)
  const [error, setError] = useState(null)
  useEffect(() => {
    if (answers) return
    api.sidsDatasetAuditStatusRecord(record).then(setLayout).catch(() => setLayout(null))
  }, [record, answers])
  const statuses = layout
    ? (queryKey === 'fact' ? layout.fact : layout.queries?.[queryKey]) || {}
    : firstStatuses
  const fams = (layout?.families || []).filter((f) => f.variants.some(shownVariant))
  const fam = fams.find((f) => f.variants.some((v) => v.model === model))
  useEffect(() => {
    const onKey = (ev) => { if (ev.key === 'Escape') onClose() }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [onClose])
  useEffect(() => {
    if (answers) return
    setData(null)
    setError(null)
    api.sidsDatasetAuditDetail(record, model).then(setData).catch((err) => setError(String(err.message || err)))
  }, [record, model, answers])

  const isFact = queryKey === 'fact'
  const item = data && (isFact ? data.fact : data.queries[queryKey])
  const v = item?.verdict
  const title = isFact ? 'The fact before editing' : `${queryLabel || KEY_LABEL(queryKey)} before editing`

  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="modal sids-ad-modal" onClick={(ev) => ev.stopPropagation()} role="dialog" aria-modal="true" aria-label={title}>
        <div className="modal-header">
          <div className="modal-title-group">
            <h2>{title}</h2>
            <span className="sids-info-tag">{record}</span>
          </div>
          <button type="button" className="btn-plain" onClick={onClose} aria-label="Close">✕</button>
        </div>
        <div className="modal-body">
          {fams.length > 0 ? (
            <div className="sids-ad-tabs">
              <div className="sids-rv-seg sids-ad-families" role="tablist" aria-label="Model family">
                {fams.map((f) => {
                  const t = familyTally(f, statuses, (v) => !only || only.includes(v.model))
                  const pick = f.variants.find((v) => shownVariant(v) && v.main) || f.variants.find(shownVariant)
                  const on = f === fam
                  return (
                    <button key={f.family} type="button" role="tab" aria-selected={on}
                      className={`sids-rv-seg-btn sids-ad-tab${on ? ' active' : ''}`} onClick={() => pick && setModel(pick.model)}
                      title={`${f.label}: ${t.green} green, ${t.red} red${t.yellow ? `, ${t.yellow} not audited` : ''}`}>
                      {f.label}
                      <span className="sids-ad-tally">
                        {t.green > 0 && <span className="is-green">{t.green}</span>}
                        {t.red > 0 && <span className="is-red">{t.red}</span>}
                      </span>
                    </button>
                  )
                })}
              </div>
              {fam && (
                <div className="sids-rv-seg sids-ad-variants" role="tablist" aria-label="Variant">
                  {fam.variants.filter(shownVariant).map((v) => (
                    <button key={v.model} type="button" role="tab" aria-selected={v.model === model}
                      title={`${v.model} (${sizeLabel(v.params_b)}): ${STATUS_LABEL[statuses?.[v.model] || 'na']}`}
                      className={`sids-rv-seg-btn sids-ad-tab is-${statuses?.[v.model] || 'na'}${v.model === model ? ' active' : ''}`}
                      onClick={() => setModel(v.model)}>
                      <Dot status={statuses?.[v.model] || 'na'} /> {v.tab}{v.main ? ' (main)' : ''}
                    </button>
                  ))}
                  <span className="sids-ad-dim">{sizeLabel(fam.params_b)} parameters</span>
                </div>
              )}
            </div>
          ) : models?.length > 1 && (
            <div className="sids-rv-seg" role="tablist" aria-label="Model">
              {models.map((m) => (
                <button key={m} type="button" role="tab" aria-selected={m === model}
                  title={STATUS_LABEL[statuses?.[m] || 'na']}
                  className={`sids-rv-seg-btn sids-ad-tab is-${statuses?.[m] || 'na'}${m === model ? ' active' : ''}`} onClick={() => setModel(m)}>
                  <Dot status={statuses?.[m] || 'na'} /> {labelOf ? labelOf(m) : m}
                </button>
              ))}
            </div>
          )}
          {error && <p className="archive-line archive-line-warn">{error}</p>}
          {answers && <Answer q={answers[model]} />}
          {!answers && !data && !error && <p className="empty">Loading…</p>}
          {data && !item && <p className="empty">This record has no query {queryKey}.</p>}
          {item && (
            <>
              <p className="sids-ad-dim">
                {data.audited_at
                  ? `Ran on ${new Date(data.audited_at).toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' })}`
                  : 'Not audited for this model yet.'}
              </p>
              {isFact ? (
                <>
                  <p className="sids-ad-prompt"><Dot status={item.status} /> {item.text} <span className="sids-ad-status">({STATUS_LABEL[item.status]})</span></p>
                  {item.keys.filter((k) => data.queries[k]).map((k) => <Answer key={k} q={data.queries[k]} showKey />)}
                </>
              ) : <Answer q={item} />}

              <div className="sids-ad-diagnosis">
                <span className="sids-leaf-role">Diagnosis</span>
                {item.parts.length > 0 ? (
                  <ul className="sids-ad-parts">{item.parts.map((p, i) => <Part key={i} p={p} />)}</ul>
                ) : null}
                <p className={`sids-ad-verdict is-${v.kind}`}>
                  {v.text}{v.parts.length > 0 && ': '}{v.parts.join('; ')}
                </p>
              </div>
              {!isFact && <InContext item={item} />}
            </>
          )}
        </div>
      </div>
    </div>
  )
}
