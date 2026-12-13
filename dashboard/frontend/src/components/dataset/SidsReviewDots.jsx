import { useEffect, useRef, useState } from 'react'
import { createPortal } from 'react-dom'
import { recordReviewItems, reviewMark } from '../../lib/sidsReview.js'

// Review dots for Sid's Dataset (CRITERIA.md, manual rules), shown on the
// Datasets page's browser only: one overall review row per record (in a
// dotted box under the tags), and per query beside its audit dots. One dot per reviewer in a fixed
// order (Codex, Claude, Mustafa, Fengchun, Adarsh): yellow not reviewed yet
// (or not pushed), green fine, red flagged. A ring inside a red dot marks an
// angle (an idea to add or drop), which only the CLI sets, with an optional
// note. In review mode the current reviewer's own dots cycle yellow -> green
// -> red -> yellow on click; any other dot shows its note, if any, on click.
// Marks are saved in datasets/SidsDataset/reviews.json.

const STATE_TEXT = { yellow: 'not reviewed yet', green: 'reviewed, fine', red: 'flagged' }

export const markOf = (state, rid, item, who) => state.marks[rid]?.[item]?.[who] || null
const stateOf = (m) => m?.state || 'yellow'

export function notReviewedBy(state, rid, me) {
  return state.rules.some((r) => !markOf(state, rid, r.key, me))
}

function dotTitle(name, m) {
  const s = stateOf(m)
  const kind = s === 'red' && m.kind ? ` (${m.kind})` : ''
  const when = m?.at ? `, ${m.at.replace('T', ' ')}` : ''
  return `${name}: ${STATE_TEXT[s]}${kind}${when}${m?.stale ? ', record changed since' : ''}${m?.comment ? `. ${m.comment}` : ''}`
}

// A question's concern must live outside its nowrap table cell. Native dialog
// supplies modal focus handling; the portal also avoids table layout/overflow.
function QuestionReview({ rid, item, question, reviewer, mark, onClose }) {
  const dialogRef = useRef(null)
  useEffect(() => {
    const dialog = dialogRef.current
    const trigger = document.activeElement
    dialog.showModal()
    return () => {
      dialog.close()
      trigger?.focus({ preventScroll: true })
    }
  }, [])
  return createPortal(
    <dialog ref={dialogRef} className="modal sids-rvd-modal" aria-label={`Question review by ${reviewer}`}
      onCancel={(e) => { e.preventDefault(); onClose() }}
      onClick={(e) => {
        e.stopPropagation()
        const rect = e.currentTarget.getBoundingClientRect()
        if (e.target === e.currentTarget && (e.clientX < rect.left || e.clientX > rect.right || e.clientY < rect.top || e.clientY > rect.bottom)) onClose()
      }}>
      <div className="modal-header">
        <div className="modal-title-group"><h2>Question review · {reviewer}</h2></div>
        <button type="button" className="btn-plain" onClick={onClose} aria-label="Close question review">✕</button>
      </div>
      <div className="modal-body">
        <p className="sids-rvd-context">{rid} · {item}</p>
        {question && <p className="sids-rvd-question">{question}</p>}
        <p className="sids-rvd-status">
          {STATE_TEXT[stateOf(mark)]}{mark?.state === 'red' && mark.kind ? ` (${mark.kind})` : ''}
          {mark?.stale ? ' · question or record changed since this review' : ''}
        </p>
        <p className="sids-rvd-concern">{mark?.comment || (mark?.state === 'red' ? 'No review comment was provided.' : mark ? 'No concerns noted.' : 'This question has not been reviewed yet.')}</p>
      </div>
    </dialog>, document.body,
  )
}

// Record notes stay below the dots; question concerns open in a dialog.
export function ReviewDots({ rid, item, displayItems, state, me, reviewMode, onMark, label, question }) {
  const [open, setOpen] = useState(null)       // reviewer whose comment is shown
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState(null)
  const canEdit = reviewMode && me && state.can_mark_as?.includes(me)
  const items = Array.isArray(item) ? item : [item]
  const getMark = (who) => reviewMark(state, rid, displayItems || items, who)
  const clickState = (who) => stateOf(reviewMark(state, rid, items, who))
  const save = async (s) => {
    setBusy(true)
    setError(null)
    try {
      // Save in sequence: each response contains the record's complete marks.
      for (const key of items) await onMark(rid, key, s)
    } catch (err) {
      setError(String(err.message || err))
    } finally {
      setBusy(false)
    }
  }
  const click = (who) => {
    if (canEdit && who === me) {
      setOpen(null)
      // A record header displays every question's status but edits only its
      // two rule marks; a click must never mark unseen questions reviewed.
      const s = clickState(me)
      save(s === 'yellow' ? 'green' : s === 'green' ? 'red' : null)
      return
    }
    setOpen((o) => (o === who ? null : who))
  }
  const shown = open && getMark(open)
  const name = (who) => state.reviewers.find((r) => r.id === who)?.name || who
  return (
    <span className="sids-rvd">
      <span className="sids-rvd-dots">
        {label && <span className="sids-rvd-label">{label}</span>}
        {state.reviewers.map((r) => {
          const m = getMark(r.id)
          const s = stateOf(m)
          const mine = canEdit && r.id === me
          const next = clickState(r.id)
          const title = dotTitle(r.name, m) + (mine ? `. Click: ${next === 'yellow' ? 'green' : next === 'green' ? 'red' : 'clear'}.` : '')
          const dot = (
            <button key={r.id} type="button" title={title} aria-label={title} disabled={busy}
              className={`sids-rvd-dot is-${s}${m?.kind === 'angle' && s === 'red' ? ' is-angle' : ''}${m?.stale ? ' is-stale' : ''}${mine ? ' is-mine' : ''}`}
              onClick={(e) => { e.stopPropagation(); click(r.id) }} />
          )
          // Record level: each dot carries its reviewer's name.
          return label ? (
            <span key={r.id} className={`sids-rvd-named${mine ? ' is-mine' : ''}`}>{dot}<span className="sids-rvd-name">{r.name}</span></span>
          ) : dot
        })}
      </span>
      {open && !label && <QuestionReview rid={rid} item={items[0]} question={question}
        reviewer={name(open)} mark={shown} onClose={() => setOpen(null)} />}
      {label && shown && (
        <span className="sids-rvd-comment">
          <strong>{name(open)}</strong>: {STATE_TEXT[shown.state]}{shown.state === 'red' && shown.kind ? ` (${shown.kind})` : ''}
          {shown.stale ? ', record changed since' : ''}{shown.comment ? `. ${shown.comment}` : ''}
        </span>
      )}
      {label && open && !shown && <span className="sids-rvd-comment"><strong>{name(open)}</strong>: not reviewed yet</span>}
      {error && <span className="sids-rvd-comment is-error">{error}</span>}
    </span>
  )
}

// One general review per person, retaining existing marks under both legacy
// rule keys. A flag on either rule stays red; both must be green to pass.
export function RecordReview({ rid, state, me, reviewMode, onMark }) {
  return (
    <div className="sids-rvd-record">
      <ReviewDots rid={rid} item={state.rules.map((rule) => rule.key)} state={state} me={me} reviewMode={reviewMode}
        displayItems={recordReviewItems(state, rid)}
        onMark={onMark} label={<span title="Overall review of the edit, questions, facts, reasoning chains and suitability for the study.">Review</span>} />
    </div>
  )
}

export function ReviewLegend() {
  return (
    <span className="sids-rvd-legend">
      <span><span className="sids-rvd-dot is-yellow" />not reviewed</span>
      <span><span className="sids-rvd-dot is-green" />fine</span>
      <span><span className="sids-rvd-dot is-red" />flagged</span>
    </span>
  )
}
