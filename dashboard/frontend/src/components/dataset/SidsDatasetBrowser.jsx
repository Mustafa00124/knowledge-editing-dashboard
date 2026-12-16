import { useEffect, useState } from 'react'
import { api } from '../../api.js'
import AuditDetailModal from './AuditDetailModal.jsx'
import DerivationModal from './DerivationModal.jsx'
import DatasetSummary from './DatasetSummary.jsx'
import SidsCriteriaModal from './SidsCriteriaModal.jsx'
import { RecordReview, ReviewDots, ReviewLegend } from './SidsReviewDots.jsx'
import { BOXES, EDIT_OPERATIONS, FICTIONAL, TOPICS } from '../../lib/sidsDatasetTaxonomy.js'
import RecordCard, { TabRow, matches, modelLabel } from './SidsRecordCard.jsx'
import { queryKeyLabel } from '../../lib/sidsQueryLabel.js'
import MethodDots, { QuarterDot } from './MethodDots.jsx'
import SidResponseModal from './SidResponseModal.jsx'

// Browses the records under the categorization: topic, then belief revision
// operation (expansion, revision, contraction), then knowledge form (box). Each tab shows how many records it
// holds given the layers above it, and the records at the selected coordinate
// are listed below with every query. Tab rows and record cards: SidsRecordCard.jsx.

const STATUS_TEXT = {
  green: 'green (gave the expected pre-edit answer)',
  red: 'red (did not give it)',
  yellow: 'not audited (or stale since the record changed, or the judge could not label it)',
}

// One dot per model in the fixed order; a model the audit never asks this
// query of (no pre-edit answer) gets an empty ring. Each dot is a button that
// opens AuditDetailModal (what the model answered, and why it failed).
// The pre-edit audit as one dot ("Original"), like a method dot: a
// segment per edited model, green when the model gave the expected answer before
// editing, red when not, yellow unclear or stale, empty when not asked.
// Clicking opens the audit details with one tab per model.
const AUDIT_AS_DOT = { green: { status: 'pass' }, red: { status: 'none' }, yellow: { status: 'unclear' } }

// The models the main experiments edit (docs/main_configs/), in the method
// dots' order: the Original dot and the method dots share these segments.
// The models the main experiments edit (dashboard/backend/sid_responses.py RUN_MODELS).
const RUN_MODELS = ['qwen3-4b', 'smollm3-3b', 'llama-3.1-8b-instruct']
// Where the method dots come from: the main experiments (dashboard/backend/sid_responses.py SOURCES).
const RESULT_SOURCE = 'main_shared'

function OriginalDot({ statuses, models, onOpen }) {
  if (!models?.length) return null
  // One segment per edited model, as in the method dots.
  const byModel = Object.fromEntries(models.map((m) => [m, AUDIT_AS_DOT[statuses?.[m]]]))
  const asked = models.filter((m) => statuses?.[m] && statuses[m] !== 'na')
  const title = 'Before editing: ' + models.map((m) => {
    const st = statuses?.[m] || 'na'
    return `${modelLabel(m)} ${st === 'na' ? 'not asked' : STATUS_TEXT[st] || st}`
  }).join(', ')
  // Many models (the whole audit): a tally of how many gave the expected
  // answer, tinted by that share, instead of a dot with a segment per model.
  if (models.length > 4) {
    const green = asked.filter((m) => statuses[m] === 'green').length
    const share = asked.length ? green / asked.length : 0
    return (
      <button type="button" className="sids-method-dot sids-audit-tally" disabled={!asked.length}
        title={asked.length ? `${title}. Click for every model's answer.` : title}
        style={{ background: `color-mix(in srgb, var(--good) ${Math.round(8 + 40 * share)}%, transparent)` }}
        onClick={(ev) => { ev.stopPropagation(); onOpen(asked.find((m) => statuses[m] !== 'green') || asked[0]) }}>
        {asked.length ? `${green}/${asked.length} knew it` : 'not asked'}
      </button>
    )
  }
  return (
    <button type="button" className="sids-method-dot" disabled={!asked.length}
      title={asked.length ? `${title}. Click for details.` : title}
      onClick={(ev) => { ev.stopPropagation(); onOpen(asked[0]) }}>
      <QuarterDot byModel={byModel} models={models} />
      <span className="sids-method-name">Original</span>
    </button>
  )
}

// Which models the before-editing dots show: the edited models (always the
// start), or every model the audit covered, loaded only when picked.

// Review (CRITERIA.md manual rules): who is reviewing in this browser and
// whether review mode is on (both remembered per browser).
const REVIEWER_KEY = 'sids-dataset-reviewer'
const readStored = (key) => { try { return localStorage.getItem(key) || '' } catch { return '' } }
const store = (key, v) => { try { localStorage.setItem(key, v) } catch { /* private window */ } }
// Queries a record carries (10 for ABox/TBox, 7 for RBox), counted rather
// than assumed so a malformed record shows up in the total.
function queryCount(rec) {
  return Object.values(rec.queries || {}).reduce((n, q) => n + (Array.isArray(q) ? q.length : q ? 1 : 0), 0)
}

// The whole-dataset block other benchmarks show, built from the records:
// totals, then records per belief revision operation (expansion split by what is fictional).
function sidsBreakdown(records) {
  const categories = EDIT_OPERATIONS.map(({ key, label }) => {
    const rs = records.filter((r) => r.edit_operation === key)
    const parts = FICTIONAL.map((f) => [f, rs.filter((r) => r.fictional === f.key).length]).filter(([, n]) => n)
    return {
      name: label,
      records: rs.length,
      note: parts.length ? `made up: ${parts.map(([f, n]) => `${f.label.toLowerCase()} ${n}`).join(', ')}` : '',
    }
  })
  return {
    records: records.length,
    unit: `records across ${EDIT_OPERATIONS.length} belief revision operations`,
    extra: [{ value: records.reduce((n, r) => n + queryCount(r), 0), label: 'queries' }],
    categories,
  }
}

export default function SidsDatasetBrowser() {
  const [records, setRecords] = useState(null)
  const [relations, setRelations] = useState({})
  const [relationChecks, setRelationChecks] = useState({})
  const [audit, setAudit] = useState(null)
  // Pre-edit status dots: the edited models (RUN_MODELS), or every audited model.
  const [status, setStatus] = useState(null)
  const [auditScope, setAuditScope] = useState('edited')
  const [auditCount, setAuditCount] = useState(null)
  const [chain, setChain] = useState(null)
  // The audit dot whose detail modal is open: { record, model, key }.
  const [auditDot, setAuditDot] = useState(null)
  const [showCriteria, setShowCriteria] = useState(false)
  const [reviews, setReviews] = useState(null)
  const [reviewError, setReviewError] = useState(null)
  const [me, setMe] = useState(() => readStored(REVIEWER_KEY))
  const [error, setError] = useState(null)
  const [coordinate, setCoordinate] = useState({
    // The first tab of each level: Geography, Revision, ABox.
    topic: TOPICS[0].key,
    edit_operation: EDIT_OPERATIONS[0].key,
    box: BOXES[0].key,
  })
  const [formal, setFormal] = useState(null)
  // Which split the tabs show: main (records/, the test set) or dev (dev/).
  const [split, setSplit] = useState('main')
  // Method rows: every core editing method's answers after the edit, per question.
  const [methodData, setMethodData] = useState(null)
  const [methodError, setMethodError] = useState(null)
  const [methodDot, setMethodDot] = useState(null)
  useEffect(() => {
    api.sidsDatasetMethodDots(RESULT_SOURCE).then(setMethodData)
      .catch((err) => setMethodError(String(err.message || err)))
  }, [])
  useEffect(() => {
    api.sidsDatasetFormalStatus().then(setFormal).catch(() => setFormal(null))
  }, [])
  useEffect(() => {
    api.sidsDatasetRecords().then((d) => {
      setRecords(d.records)
      setRelations(d.relations || {})
      setRelationChecks(d.relation_checks || {})
    }).catch((err) => setError(String(err.message || err)))
  }, [])
  useEffect(() => {
    api.sidsDatasetReviews().then(setReviews).catch((err) => setReviewError(String(err.message || err)))
  }, [])
  // Only reviewers this token may mark as (people for the user's token); others are forgotten.
  const meValid = reviews?.can_mark_as?.includes(me) ? me : ''
  const pickMe = (id) => { setMe(id); store(REVIEWER_KEY, id) }
  // Picking a name is review mode: that reviewer's own dots become clickable. Read only: none are.
  const reviewMode = !!meValid
  // A mark on one record's rule or query; the reply carries the record's marks.
  const mark = (rid, item, state, kind) => api.sidsDatasetMark(rid, item, meValid, state, '', kind)
    .then((d) => setReviews((s) => {
      const marks = { ...s.marks }
      if (Object.keys(d.marks || {}).length) marks[rid] = d.marks
      else delete marks[rid]
      return { ...s, marks }
    }))
  // From the checklist (or "Next unreviewed"): show a record's tab and scroll to its card.
  const jumpTo = (rid) => {
    const rec = (records || []).find((r) => r.id === rid)
    if (!rec) return
    setShowCriteria(false)
    setSplit(rec.split || 'main')
    setCoordinate({ topic: rec.topic, edit_operation: rec.edit_operation, box: rec.box })
    setTimeout(() => document.getElementById(`sids-rec-${rid}`)?.scrollIntoView({ behavior: 'smooth', block: 'center' }), 50)
  }
  useEffect(() => {
    setStatus(null)
    api.sidsDatasetAuditStatus(auditScope === 'all' ? 'all' : RUN_MODELS.join(','))
      .then((d) => { setStatus(d); setAuditCount(d.audited ?? (d.models || []).length) })
      .catch(() => setStatus(null))
  }, [auditScope])
  const statusModels = status?.models || []
  // The Original dot's segments in the method dots' model order, so a segment
  // means the same model in both; the whole audit keeps the audit's own order.
  const dotModels = auditScope === 'all' ? statusModels : RUN_MODELS.filter((m) => statusModels.includes(m))
  const set = (layer) => (value) => setCoordinate((c) => ({ ...c, [layer]: value }))
  // Audit results load once, the first time a chain is opened.
  const openChain = (rec, target) => {
    setChain({ rec, target })
    if (audit == null) api.sidsDatasetAuditChecks().then((d) => setAudit(d.models)).catch(() => setAudit([]))
  }

  const pool = (records || []).filter((r) => (r.split || 'main') === split)
  const splitCount = (key) => (records || []).filter((r) => (r.split || 'main') === key).length
  // Records per tab value, given the layers above that row.
  const counts = (layer) => {
    if (!records) return null
    const out = {}
    for (const r of pool) if (matches(r, coordinate, layer)) out[r[layer]] = (out[r[layer]] || 0) + 1
    return out
  }
  const shown = pool.filter((r) => matches(r, coordinate))

  return (
    <div className="sids-browser">
      {records && <DatasetSummary benchmark="SidsDataset" breakdown={sidsBreakdown(pool)} />}
      <div className="sids-criteria-bar">
        <span className="sids-rv-seg sids-split-seg" role="radiogroup" aria-label="Split">
          <span className="sids-rv-seg-label">Split</span>
          {[['main', 'Main', 'records/: the test set the paper reports'],
            ['dev', 'Dev', 'dev/: the dev split, separate records for hyperparameter tuning']].map(([key, label, title]) => (
            <button key={key} type="button" role="radio" aria-checked={split === key} title={title}
              className={`sids-rv-seg-btn${split === key ? ' active' : ''}`} onClick={() => setSplit(key)}>
              {label}{records ? ` · ${splitCount(key)}` : ''}
            </button>
          ))}
        </span>
        <span className="sids-rv-seg sids-scope-seg" role="radiogroup" aria-label="Models in the before-editing dots">
          <span className="sids-rv-seg-label">Models</span>
          {[['edited', `Edited · ${RUN_MODELS.length}`, 'Before-editing dots and answers for the models the main experiments edit'],
            ['all', `All${auditCount ? ` · ${auditCount}` : ''}`,
              'Before-editing answers of every audited model (how the main models were chosen); loads when picked. Click a tally for every answer.']]
            .map(([key, label, title]) => (
              <button key={key} type="button" role="radio" aria-checked={auditScope === key} title={title}
                className={`sids-rv-seg-btn${auditScope === key ? ' active' : ''}`} onClick={() => setAuditScope(key)}>{label}</button>
            ))}
        </span>
        {!methodData && !methodError && <span className="sids-method-legend">Loading method results (up to a minute)…</span>}
        {methodError && <span className="sids-method-legend">{methodError}</span>}
        <button type="button" className="btn-plain-small" onClick={() => setShowCriteria(true)}
          title="Which CRITERIA.md checks the records pass (datasets/SidsDataset/criteria.py)">
          Criteria checklist
        </button>
      </div>
      {showCriteria && <SidsCriteriaModal onClose={() => setShowCriteria(false)} onJump={jumpTo} />}
      {reviews && (
        <div className="sids-rv-bar">
          <span className="sids-rv-seg" role="radiogroup" aria-label="Reviewing as">
            <span className="sids-rv-seg-label">Reviewing as</span>
            <button type="button" role="radio" aria-checked={!meValid}
              className={`sids-rv-seg-btn${!meValid ? ' active' : ''}`}
              title="Dots are read-only" onClick={() => pickMe('')}>Read only</button>
            {reviews.reviewers.filter((r) => reviews.can_mark_as?.includes(r.id)).map((r) => (
              <button key={r.id} type="button" role="radio" aria-checked={meValid === r.id}
                className={`sids-rv-seg-btn${meValid === r.id ? ' active' : ''}`}
                title={`Your own dots become clickable: green, then orange, then red, then clear`}
                onClick={() => pickMe(r.id)}>{r.name}</button>
            ))}
          </span>
          <ReviewLegend />
        </div>
      )}
      {reviewError && <p className="archive-line archive-line-warn">Review marks: {reviewError}</p>}
      <p className="sids-group-label">Topic <span>{records ? `${records.length} records in all` : ''}</span></p>
      <TabRow label="Topic" values={TOPICS} selected={coordinate.topic} onSelect={set('topic')} counts={counts('topic')} />

      <p className="sids-group-label">Belief revision operation</p>
      <TabRow label="Belief revision operation" values={EDIT_OPERATIONS} selected={coordinate.edit_operation} onSelect={set('edit_operation')} counts={counts('edit_operation')} />

      <p className="sids-group-label">Knowledge form (DL box)</p>
      <TabRow label="DL box" values={BOXES} selected={coordinate.box} onSelect={set('box')} counts={counts('box')} />


      {error && <p className="archive-line archive-line-warn">{error}</p>}
      {!records && !error && <p className="empty">Loading records…</p>}
      {records && !shown.length && (
        <p className="empty">
          No records at this coordinate yet. Use the <strong>?</strong> beside the dataset name for the full scheme, the
          derivation types and how each query is scored.
        </p>
      )}
      {shown.length > 0 && (
        <>
          <p className="sids-group-label">Records <span>{shown.length}</span></p>
          {shown.map((rec) => (
            <div key={rec.id} id={`sids-rec-${rec.id}`}>
            <RecordCard rec={rec} relations={relations} onChain={openChain} formal={formal?.records?.[rec.id]}
              methodDots={methodData ? (key) => (
                <span className="sids-dot-group">
                  <MethodDots byMethod={methodData.records?.[rec.id]?.[key]} methods={methodData.methods}
                    models={methodData.models} modelLabel={modelLabel}
                    onOpen={(m, model) => setMethodDot({ method: m, model, record: rec.id, key,
                      label: queryKeyLabel(key, rec),
                      models: methodData.models.filter((mo) => methodData.records?.[rec.id]?.[key]?.[m.key]?.[mo]),
                      statuses: Object.fromEntries(Object.entries(methodData.records?.[rec.id]?.[key]?.[m.key] || {})
                        .map(([mo, d]) => [mo, d?.status])) })} />
                </span>
              ) : undefined}
              review={reviews && <RecordReview rid={rec.id} state={reviews} me={meValid} reviewMode={reviewMode} onMark={mark} />}
              modelDots={(key) => statusModels.length > 0 && (
                // 'fact': direct and paraphrase (RBox: direct and the instance questions) held before the edit.
                <span className="sids-dot-group">
                  <OriginalDot statuses={key === 'fact' ? status?.records?.[rec.id]?.fact : status?.records?.[rec.id]?.queries?.[key]}
                    models={dotModels}
                    onOpen={(m) => setAuditDot({ record: rec.id, model: m, key, label: queryKeyLabel(key, rec),
                      statuses: key === 'fact' ? status?.records?.[rec.id]?.fact : status?.records?.[rec.id]?.queries?.[key] })} />
                </span>
              )}
              dots={(key, question) => key !== 'fact' && reviews && (
                // Each query's review dots (one per reviewer) stay beside its label.
                <span className="sids-dot-group"><span className="sids-dot-group-label">Reviews</span>
                  <ReviewDots rid={rec.id} item={key} question={question} state={reviews} me={meValid} reviewMode={reviewMode} onMark={mark} /></span>
              )}
              footer={null} />
            </div>
          ))}
        </>
      )}
      {chain && (
        <DerivationModal rec={chain.rec} target={chain.target} relations={relations} relationChecks={relationChecks}
          audit={audit} onClose={() => setChain(null)} />
      )}
      {methodDot && (
        <SidResponseModal method={methodDot.method.key} methodLabel={methodDot.method.label} source={RESULT_SOURCE}
          model={methodDot.model} models={methodDot.models} statuses={methodDot.statuses} record={methodDot.record} queryKey={methodDot.key}
          queryLabel={methodDot.label} onClose={() => setMethodDot(null)} />
      )}
      {auditDot && (
        <AuditDetailModal record={auditDot.record} model={auditDot.model} models={dotModels} statuses={auditDot.statuses}
          only={auditScope === 'all' ? null : dotModels}
          queryKey={auditDot.key}
          queryLabel={auditDot.label} labelOf={modelLabel} onClose={() => setAuditDot(null)} />
      )}
    </div>
  )
}
