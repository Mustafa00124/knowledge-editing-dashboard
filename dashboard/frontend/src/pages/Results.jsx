import { useEffect, useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import ReviewedHeadlines from '../components/results/ReviewedHeadlines.jsx'
import ResultsSubnav from '../components/ResultsSubnav.jsx'
import Headlines from '../components/results/Headlines.jsx'
import { FactorControls, FactorTable, FactorGraph, Picker } from '../components/results/FactorView.jsx'
import { BEFORE } from '../lib/mainAnswers.js'
import { api } from '../api.js'
import '../components/results/results.css'

// Keep the previous analysis, audit, tuning and factor explorer accessible.
// Their legacy run selector is different from the reviewed matched cohort.
const MODES = [
  { key: 'headlines', label: 'Headlines' },
  { key: 'legacy', label: 'Earlier analysis & audits' },
  { key: 'table', label: 'Table' },
  { key: 'graph', label: 'Graph' },
]

export default function Results() {
  const [params, setParams] = useSearchParams()
  const mode = params.has('headline') ? 'legacy' : MODES.find(m => m.key === params.get('view'))?.key || 'headlines'
  const factors = mode === 'table' || mode === 'graph'
  const [answers, setAnswers] = useState(null)
  const [answersError, setAnswersError] = useState(null)
  const [pick, setPick] = useState({ before: 'not_edit', metric: 'lvl_rewrite', row: 'method', col: 'model' })

  useEffect(() => {
    if (!factors || answers) return
    api.mainAnswers().then(setAnswers).catch((e) => setAnswersError(String(e.message || e)))
  }, [factors, answers])

  return (
    <div className="main-results">
      <ResultsSubnav />
      <div className="mr-header">
        <h1>Main results</h1>
        <div className="subnav">
          {MODES.map((m) => (
            <button key={m.key} type="button" className={`subnav-tab${mode === m.key ? ' active' : ''}`}
              aria-pressed={mode === m.key} onClick={() => setParams(m.key === 'headlines' ? {} : { view: m.key })}>
              {m.label}
            </button>
          ))}
        </div>
      </div>

      {mode === 'headlines' && <ReviewedHeadlines />}
      {mode !== 'headlines' && (
        <p className="mr-legacy">These views use the earlier run selection. The reviewed 48-run comparison is in Headlines.</p>
      )}
      {mode !== 'headlines' && (
        <div className="rx-controls rx-before">
          <Picker label="Before the edit" value={pick.before} onChange={(key) => setPick((p) => ({ ...p, before: key }))}
            options={BEFORE.map((o) => ({ key: o.key, label: o.label, title: o.title }))} />
          <p className="rx-before-note">Filter by the model’s pre-edit answer; locality and fluency always count.</p>
        </div>
      )}
      {mode === 'legacy' && (
        <Headlines before={pick.before} />
      )}
      {factors && (
        answersError ? <p className="archive-line archive-line-warn">{answersError}</p>
          : !answers ? <p className="rx-empty">Loading every judged answer…</p>
            : !answers.n ? <p className="rx-empty">No main results yet.</p>
              : (
                <>
                  {answers.before_counts?.[pick.before] && (
                    <p className="hl-intro">
                      {answers.before_counts[pick.before].records.toLocaleString()} records ·{' '}
                      {answers.before_counts[pick.before].queries.toLocaleString()} unique queries ·{' '}
                      {answers.before_counts[pick.before].judged_answers.toLocaleString()} judged answers ·{' '}
                      {answers.before_counts[pick.before].runs} runs
                    </p>
                  )}
                  <FactorControls data={answers} pick={pick} setPick={setPick} />
                  {mode === 'table' ? <FactorTable data={answers} pick={pick} /> : <FactorGraph data={answers} pick={pick} />}
                </>
              )
      )}
    </div>
  )
}

