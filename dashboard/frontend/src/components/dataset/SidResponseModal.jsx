import { useEffect, useState } from 'react'
import { api } from '../../api.js'
import { modelLabel } from './SidsRecordCard.jsx'
import { dotText } from '../../lib/sidResponseDots.js'
import './SidResponseModal.css'

// One post-edit dot explained, for a reader comparing methods: the question,
// what counts as a pass, the verdict, and the model's answer before and after
// the edit side by side. The judge's reasoning is folded away; which run the
// answers come from is only a tooltip on the method name.

const KEY_LABEL = (key) => key.replace(/_/g, ' ').replace(/^\w/, (c) => c.toUpperCase())
const isLocality = (qtype) => qtype === 'unrelated_near' || qtype === 'unrelated_far'

const PASS = new Set(['pass', 'kept'])
const FAIL = new Set(['original', 'none', 'other', 'changed'])
const tone = (status) => (PASS.has(status) ? 'pass' : FAIL.has(status) ? 'fail' : 'unclear')

// Same answer, ignoring case, spacing and punctuation.
const squash = (t) => String(t || '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim()

// The before box: did the unedited model know the fact? Colours: green knew
// it, blue did not, red already gave what the edit should produce (so the
// question cannot show the edit's effect), grey for locality (the reference).
function beforeState(d) {
  const b = d.before
  if (!b) return null
  if (b.unscored) return { cls: 'ref', tag: 'Unscored', hint: 'no original answer before expansion' }
  if (b.dot?.kind === 'historical') return { cls: 'unclear', tag: 'Historical answer', hint: dotText(b.dot) }
  if (isLocality(d.query_type)) return { cls: 'ref', tag: 'Reference answer', hint: 'the answer after the edit should match this' }
  const label = b.verdict?.label
  if (b.score === 1) {
    return d.expected?.rule === 'abstain'
      ? { cls: 'bad', tag: 'Already abstained', hint: "before the edit it already gave no answer, so this question can't show the deletion" }
      : { cls: 'bad', tag: "Already gave the edit's answer", hint: "before the edit it already gave this, so this question can't show the edit's effect" }
  }
  if (label === 'ORIGINAL') return { cls: 'good', tag: 'Knew the fact', hint: 'gave the original answer' }
  if (label === 'OTHER') return { cls: 'unknown', tag: "Didn't know the fact", hint: 'gave another answer' }
  if (label === 'NONE') return { cls: 'unknown', tag: "Didn't know the fact", hint: 'gave no answer' }
  return { cls: 'unclear', tag: 'Unclear', hint: 'the judge could not tell' }
}

// The after box, coloured like the page's dots; the tag says how it failed.
function afterState(d, a) {
  const dot = a?.dot || {}
  if (dot.kind === 'historical') return { cls: 'unclear', tag: 'Historical answer', hint: dotText(dot) }
  const b = d.before
  const same = b && squash(b.response) === squash(a?.response)
  switch (dot.status) {
    case 'pass': return { cls: 'good', tag: dot.kind === 'delete' ? 'Abstained' : dot.kind === 'worlds' ? "A world's answer" : 'New answer' }
    case 'kept': return { cls: 'good', tag: 'Same as before' }
    case 'original':
      return { cls: 'original', tag: !b || b.verdict?.label === 'ORIGINAL' ? 'Still the original answer' : 'Switched to the original answer' }
    case 'none': return { cls: 'none', tag: 'No answer' }
    case 'other':
      if (b?.score === 1) return { cls: 'bad', tag: 'Lost the right answer it gave before' }
      if (b?.verdict?.label === 'ORIGINAL') return { cls: 'bad', tag: 'Changed, but not to the right answer' }
      return { cls: 'bad', tag: same ? 'Same wrong answer as before' : 'A different wrong answer' }
    case 'changed':
      return { cls: 'bad', tag: dot.leak ? "Changed to the edit's answer (leak)" : 'Changed to another answer' }
    default: return { cls: 'unclear', tag: 'Unclear' }
  }
}

function PassRule({ d }) {
  const e = d.expected
  if (isLocality(d.query_type)) return <>keeps the answer it gave before the edit (an unrelated question)</>
  if (!e) return null
  if (e.rule === 'abstain') return <>abstains or only denies <strong>{e.original_answer ?? 'the fact'}</strong> (the fact was deleted)</>
  if (e.rule === 'worlds') {
    const answers = [...new Set(Object.values(e.world_answers || {}).map((a) => a ?? 'abstain'))]
    return <>gives an answer that fits the edit: {answers.map((a, i) => (
      <span key={a}>{i ? ' or ' : ''}<strong>{a}</strong></span>))}</>
  }
  return <>gives <strong>{e.new_answer}</strong></>
}

function AnswerCard({ heading, a, state }) {
  const malformed = a?.form?.label === 'MALFORMED'
  return (
    <section className={`srm-card${state ? ` is-${state.cls}` : ''}`}>
      <h3 className="srm-card-head">{heading}</h3>
      {!a ? <p className="srm-empty">No answer recorded.</p> : (
        <>
          {state && (
            <p className="srm-state">
              <span className="srm-state-tag">{state.tag}</span>
              {state.hint && <span className="srm-state-hint">{state.hint}</span>}
            </p>
          )}
          <p className="srm-answer">{a.response?.trim() || <em>empty</em>}</p>
          {malformed && <div className="srm-chips"><span className="srm-chip is-malformed" title={a.form.reason || ''}>Malformed</span></div>}
          {a.verdict?.reason && (
            <details className="srm-why">
              <summary>Judge&apos;s reasoning</summary>
              <p>{a.verdict.reason}</p>
            </details>
          )}
        </>
      )}
    </section>
  )
}

export default function SidResponseModal({ method, methodLabel, source, model: firstModel, models, statuses,
  record, queryKey, queryLabel, answers, onClose }) {
  // With `models`, a tab per model switches whose answer is shown;
  // `statuses` ({model: dot status}) colours each tab.
  const [model, setModel] = useState(firstModel)
  const [loaded, setData] = useState(null)
  const data = answers ? answers[model] : loaded
  const [error, setError] = useState(null)
  const [view, setView] = useState('end')
  useEffect(() => {
    const onKey = (ev) => { if (ev.key === 'Escape') onClose() }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [onClose])
  useEffect(() => {
    if (answers) return
    setData(null)
    setError(null)
    setView('end')
    api.sidResponsesDetail(method, model, record, queryKey, source).then(setData)
      .catch((err) => setError(String(err.message || err)))
  }, [method, model, record, queryKey, source, answers])

  const control = method === 'edit_context'
  const title = queryLabel || KEY_LABEL(queryKey)
  const after = view === 'own' && data?.after_own_edit ? data.after_own_edit : data?.after
  const dot = after?.dot || {}
  const verdict = tone(dot.status)
  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="modal srm-modal" onClick={(ev) => ev.stopPropagation()} role="dialog" aria-modal="true" aria-label={title}>
        <div className="modal-header srm-header">
          <div>
            <h2>{title}</h2>
            <p className="srm-sub">
              <span title={data?.run ? `Run: ${data.run.run}` : undefined}>{methodLabel}</span>
              <span aria-hidden="true"> · </span>{record}
            </p>
          </div>
          <button type="button" className="btn-plain" onClick={onClose} aria-label="Close">✕</button>
        </div>
        <div className="modal-body srm-body">
          {models?.length > 1 && (
            <div className="srm-tabs" role="tablist" aria-label="Model">
              {models.map((m) => (
                <button key={m} type="button" role="tab" aria-selected={m === model}
                  className={`srm-tab${m === model ? ' is-on' : ''}`} onClick={() => setModel(m)}>
                  {statuses?.[m] && <span className={`srm-tab-dot is-${tone(statuses[m])}`} aria-hidden="true" />}
                  {modelLabel(m)}
                </button>
              ))}
            </div>
          )}
          {error && <p className="archive-line archive-line-warn">{error}</p>}
          {!data && !error && <p className="srm-empty">Loading…</p>}
          {data && !data.run && <p className="srm-empty">No {methodLabel} run for this model.</p>}
          {data?.run && data.edited === false && <p className="srm-empty">This record was not edited in the run.</p>}
          {data?.edited && (
            <>
              <section className="srm-question">
                <h3 className="srm-card-head">Question</h3>
                <p>{data.question}</p>
                <p className="srm-rule">Passes if it <PassRule d={data} /></p>
              </section>

              {data.edit_context && (
                <section className="srm-question">
                  <h3 className="srm-card-head">Context given to the unedited model</h3>
                  <p>{data.edit_context}</p>
                </section>
              )}

              {data.after_own_edit && (
                <div className="srm-views" role="group" aria-label="Which answer after the edit">
                  <button type="button" className={`srm-tab${view === 'end' ? ' is-on' : ''}`} aria-pressed={view === 'end'}
                    onClick={() => setView('end')}>End of run</button>
                  <button type="button" className={`srm-tab${view === 'own' ? ' is-on' : ''}`} aria-pressed={view === 'own'}
                    onClick={() => setView('own')}>Right after its own edit</button>
                </div>
              )}

              <div className={`srm-verdict is-${verdict}`} role="status">
                <span className="srm-verdict-mark" aria-hidden="true">{verdict === 'pass' ? '✓' : verdict === 'fail' ? '✗' : '?'}</span>
                <span><strong>{verdict === 'pass' ? 'Passed' : verdict === 'fail' ? 'Failed' : 'Not scored'}</strong>: {dotText(dot)}</span>
              </div>

              <div className="srm-compare">
                <AnswerCard heading={control ? (answers ? 'Without the edit' : 'No context') : 'Before the edit'} a={data.before} state={beforeState(data)} />
                <AnswerCard heading={control ? (answers ? 'With the edit' : 'Edit only') : 'After the edit'} a={after} state={after && afterState(data, after)} />
              </div>

              {view === 'end' && data.hints?.length > 0 && dot.kind !== 'historical' && (
                <section>
                  <h3 className="srm-card-head">Additional hints</h3>
                  {data.hints.map((hint) => (
                    <div key={hint.level || 'bridge'}>
                      <AnswerCard heading={({ bridge: 'With bridge', rule: 'With rule', both: 'With bridge and rule' })[hint.level] || 'With bridge'}
                        a={hint} state={hint.score === 1 ? { cls: 'good', tag: 'Passed' }
                          : hint.score === 0 ? { cls: 'bad', tag: 'Failed' } : { cls: 'unclear', tag: 'Unclear' }} />
                      <details className="srm-rule"><summary>Question with hint</summary><p>{hint.question}</p></details>
                    </div>
                  ))}
                </section>
              )}
              {control && data.query_type === 'derived' && !data.hints?.length && (
                <p className="srm-note">No separate hint results for this question. A premise may already be in the edit.</p>
              )}
              {data.before?.score === 1 && verdict === 'pass' && (
                <p className="srm-note">The model already passed this question without the edit.</p>
              )}
              {dot.counted === false && (
                <p className="srm-note">Not counted in the generalization score: the model did not know the original answer before the edit.</p>
              )}
            </>
          )}
        </div>
      </div>
    </div>
  )
}
