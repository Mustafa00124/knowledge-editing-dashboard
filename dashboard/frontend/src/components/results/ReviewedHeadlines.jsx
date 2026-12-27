import { OperationsCard } from './Operations.jsx'
import { ExtraCard } from './Extra.jsx'
import { PaperRatings, PaperBadge } from './PaperRatings.jsx'
import { useEffect, useState } from 'react'
import { useLocation } from 'react-router-dom'
import { ReportLink as Link, ModalityTabs, selected, formats, decodeModalities } from './ModalityTabs.jsx'
import EvaluationNotes from './EvaluationNotes.jsx'
import { QuestionModalityCard, modalitySection, combinedSection } from './QuestionModality.jsx'
import { BeliefCard } from './BeliefRevision.jsx'
import { ModalityCard, currentQuestion } from './ModalityResults.jsx'
import { api } from '../../api.js'
import './reviewed.css'
import { FamilyCard, HintCard, InvarianceCard, PropositionCard, ConceptGuide, RoleCard, AxiomCard, AssertionCard, PeakCard } from './PeakPerformance.jsx'

const count = n => n.toLocaleString('en-US')
const pct = n => n.toFixed(1) + '%'
const scenarios = {
  S1: 'Original right, both succeed', S2: 'Original right, only context succeeds',
  S3: 'Original right, both miss', S4: 'Original missed, only context succeeds',
  S5: 'All three miss', S6: 'Original right, only parameter succeeds',
  S7: 'Original missed, both succeed', S8: 'Original missed, only parameter succeeds',
}

function Evidence({ example }) {
  return (
    <details className="rh-example">
      <summary>See an actual edit where context and parameter editing each win once</summary>
      <p>{example.rid} · {example.model} · {example.method} · {example.edit} edit</p>
      {example.rows.map(r => (
        <div key={r.question}>
          <strong>{r.scenario ? 'S' + r.scenario : 'Direct'} · {r.question}</strong>
          <dl>
            <div><dt>Before</dt><dd>{r.pre}</dd></div>
            <div><dt>In context</dt><dd>{r.context}</dd></div>
            <div><dt>Parameter</dt><dd>{r.post}</dd></div>
            <div><dt>New gold</dt><dd>{r.target}</dd></div>
          </dl>
        </div>
      ))}
    </details>
  )
}

function Chart({ view }) {
  const [selection, setSelection] = useState(null)
  const { columns, rows, unit, highlight } = view
  const heat = columns.length > 3 || highlight
  const max = unit ? Math.max(...rows.map(row => row.cells[0].v), 1) : 100
  const value = cell => unit ? cell.v.toFixed(2) + ' s' : pct(cell.v)
  const cell = selection && rows[selection.i].cells[selection.j]
  const details = c => unit ? count(c.n) + ' edits' :
    count(c.hit) + ' of ' + count(c.n) + ' · ' + count(c.records) + ' records · ' + pct(c.balanced) + ' with equal record weight'
  return (
    <>
      <div className="rh-scroll">
        <table className={heat ? 'rh-heat' : 'rh-bars'} aria-label={view.heading}>
          <thead><tr>
            <th scope="col">{highlight ? 'Group' : ' '}</th>
            {columns.map((col, j) => (
              <th key={col} scope="col" title={highlight ? scenarios[col] : undefined}>
                {!heat && <i className={'rh-ink-' + j} />}{col}
              </th>
            ))}
          </tr></thead>
          <tbody>
            {rows.map((row, i) => {
              const top = highlight && Math.max(...row.cells.map(c => c.v))
              return (
                <tr key={row.label}>
                  <th scope="row">{row.label}
                    {row.n && <small>{count(row.n)} pairs · {count(row.records)} records</small>}
                  </th>
                  {row.cells.map((c, j) => {
                    const active = selection?.i === i && selection.j === j
                    const title = row.label + ' · ' + columns[j] + (highlight ? ' · ' + scenarios[columns[j]] : '')
                    return (
                      <td key={j}>
                        {c ? (
                          <button type="button" className={(heat ? '' : 'rh-ink-' + j) + (highlight && c.v === top ? ' rh-top' : '')}
                            style={{ '--fill': (c.v * 100 / max) + '%', '--heat': (5 + c.v * 0.43) + '%' }}
                            aria-pressed={active} aria-label={title + ' · ' + value(c) + ' · ' + details(c)}
                            title={title + ' · ' + details(c)}
                            onClick={() => setSelection(active ? null : { i, j, title })}>
                            {!heat && <span className="rh-track"><span /></span>}
                            {value(c)}
                          </button>
                        ) : <span className="rh-missing" aria-label="No observations">—</span>}
                      </td>
                    )
                  })}
                </tr>
              )
            })}
          </tbody>
        </table>
      </div>
      <div className={'rh-inspect' + (cell ? ' is-open' : '')} aria-live="polite">
        {cell ? <><strong>{selection.title} · {value(cell)}</strong> {details(cell)}</>
          : unit ? 'Select a time to see how many edits it covers.' : 'Select a value to see counts and the average across records.'}
      </div>
      {view.caption && <p className="rh-caption">{view.caption}</p>}
    </>
  )
}

function Question({ card, section, number }) {
  const [index, setIndex] = useState(0)
  const view = card.views[index]
  return (
    <article id={'q-' + card.id} className="rh-card">
      <h2 className="hl-q">
        <span className="hl-num">{number}</span><PaperBadge id={card.id}/>
        <Link to={'?section=' + section + '&question=' + card.id} title="Link to this question">{card.question}</Link>
      </h2>
      {card.verdict && <p className="rh-verdict">{card.verdict}</p>}
      <p className="rh-answer">{card.answer}</p>
      <dl className="rh-facts">
        {card.stats.map(s => <div key={s.title}><dt>{s.title}</dt><dd>{s.value}<small>{s.note}</small></dd></div>)}
      </dl>
      <figure>
        <figcaption>
          <span>{view.heading}</span>
          <select aria-label={'Chart view for ' + card.question} value={index}
            onChange={e => setIndex(Number(e.target.value))}>
            {card.views.map((v, i) => <option key={v.name} value={i}>{v.name}</option>)}
          </select>
        </figcaption>
        <Chart key={index} view={view} />
      </figure>
      {card.example && <Evidence example={card.example} />}
      <details className="rh-how"><summary>How to read this result</summary><p>{card.how}</p></details>
    </article>
  )
}

function Guide({ data }) {
  return (
    <details className="rh-guide">
      <summary>How we counted</summary>
      <div>
        <p><strong>Non-target by default.</strong> The model did not already give the edited answer. DL means description logic. pp means percentage points.</p>
        <p><strong>In-context gold edit</strong> means the original model receives the edited statement in its prompt. Charts abbreviate this as “In context”. Each answer is paired with the same question after a parameter edit and reused across methods and formats.</p>
        <p><strong>Hints</strong> add a premise, a rule or both to a question. An edit-supplying hint can repeat the change after the model’s weights have already been edited.</p>
        <p><strong>One vote per pair.</strong> Select a chart value for the counts and the average giving each record equal weight. Summary figures stay fixed when you switch the chart view.</p>
        <p>Each question uses its default evaluation format unless the chart examines variants. Open edits cover 311 records. MCQ and yes/no cover 400 each.</p>
        <p>{count(data.coverage.matched)} matched pairs including variants · seed 0 · native thinking off</p>
      </div>
    </details>
  )
}

export default function ReviewedHeadlines() {
  const { search, key } = useLocation()
  const params = new URLSearchParams(search)
  const [data, setData] = useState(null)
  const [error, setError] = useState(null)
  const question = params.get('question')
  const [requested,evaluation] = selected(search)
  const joint = data?.combined && (requested === 'combined' || params.get('cohort') !== 'original')
  const edit = requested === 'combined' && (!joint || params.get('section') !== 'modality') ? 'choice' : requested
  const alternate = edit !== 'choice' || evaluation !== 'choice'
  const formatLabel = formats[edit] + ' edit · ' + formats[evaluation] + ' evaluation'
  const sections = data?.sections.filter(s => ['peak', 'by-method', 'assertions', 'axioms', 'roles', 'concepts', 'propositional', 'invariance', 'belief', 'operations'].includes(s.id))
  if (data?.cube) sections.push(joint ? combinedSection : modalitySection)
  const extra=data?.sections.find(s=>s.id==='extra')
  if(extra) sections.push(extra)
  const section = sections?.find(s => s.cards.some(c => c.id === question))
    || sections?.find(s => s.id === params.get('section')) || sections?.[0]
  useEffect(() => {
    let active = true
    api.reviewedHeadlines().then(async d => {
      const cube = d.modalities && await decodeModalities(d.modalities)
      const combined = d.combinedModalities && await decodeModalities(d.combinedModalities)
      if (active) setData({...d, modalities:null, combinedModalities:null, cube, combined})
    })
      .catch(e => { if (active) setError(e.message) })
    return () => { active = false }
  }, [])
  useEffect(() => {
    if (!section) return
    if (question) document.getElementById('q-' + question)?.scrollIntoView({ block: 'start' })
    else window.scrollTo(0, 0)
  }, [section, question, key])
  if (error) return <p role="alert" className="archive-line archive-line-warn">Could not load the reviewed results. {error}</p>
  if (!section) return <p className="rx-empty">Loading reviewed results…</p>
  const matched = section.id === 'modality' && joint
  const cube = matched ? data.combined : data.cube
  const reviewed = data.reviews[0].slice(0, 8)
  const reviewDate = new Date(Date.UTC(+reviewed.slice(0, 4), +reviewed.slice(4, 6) - 1, +reviewed.slice(6)))
  return (
    <div className="rh">
      <div className="rh-meta">
        {matched ? <span><strong>Combined comparison</strong> · 36 reviewed single-format runs · 12 newly judged joint runs · 3 context controls</span> : <span><strong>Reviewed {reviewDate.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric', timeZone: 'UTC' })}</strong> · {data.records} test records · {count(data.edits)} edits · {data.runs} runs</span>}
        <EvaluationNotes {...{section,formatLabel,alternate}} combined={matched && cube} />
      </div>
      <div className="rh-layout">
        <aside>
          <nav aria-label="Headline sections">
            {sections.map(s => (
              <Link key={s.id} to={'?section=' + s.id} aria-current={s === section ? 'page' : undefined}>
                {s.name}<span>{s.cards.length}</span>
              </Link>
            ))}
          </nav>
        </aside>
        <section aria-label={section.name}>
          {data.cube && <ModalityTabs combined={!!data.combined} original={section.id==='modality' && !joint} section={section.id} edit={edit} evaluation={evaluation} />}
          <PaperRatings section={section} cube={cube} edit={edit} evaluation={evaluation}
            questions={Object.fromEntries(section.cards.map(c=>[c.id,alternate?currentQuestion(c,edit,evaluation):c.question]))}>
          <nav className="hl-index" aria-label={section.name + ' questions'}>
            <ol>
              {section.cards.map(card => (
                <li key={card.id}><div><PaperBadge id={card.id}/>
                  <Link to={'?section=' + section.id + '&question=' + card.id}>{alternate ? currentQuestion(card,edit,evaluation) : card.question}</Link>
                </div></li>
              ))}
            </ol>
          </nav>
          {section.id==='operations' && <p className="pk-tip">Expansion − revision · Positive gaps favor expansion on accuracy. Five methods count equally. We exclude belief-set revision and old-answer retraction. These are different records, so content differences may contribute.</p>}
          {matched && <p className="pk-tip">Matched comparison · {cube.records} records · 4 edit conditions × 3 evaluations. FT, LoRA, LoCo and AlphaEdit ran all four conditions. ROME had no joint run. Peak selects the best editor separately in each cell. Combined uses more training prompts and its judgments have not had the same manual review.</p>}
          {section.id==='modality' && !matched && <p className="pk-tip">Matched comparison · 230 records with all nine combinations. The selectors highlight a score while keeping the other formats visible. Peak scores use the best method in each cell.</p>}
          {section.id==='belief' && <p className="pk-tip">20 ABox revision records · Two per topic · No hints. Open evaluation covers one conditional and one forward question. {evaluation==='average' && 'Only MCQ and Yes/no contribute to joint, paired-direction and four-question scores.'}</p>}
          {!alternate && section.id === 'roles' && <div className="rh-scope">
            <p><b>Which comparison is fair?</b> Use RBox to compare reasoning types. ABox lacks inverse and symmetry questions. For assertions versus axioms, <Link to="?section=axioms&question=axioms-roles">compare only role chains</Link>.</p>
            <p>The reasoning step and edited axiom share a label in {section.overlap} of {section.cards[1].counts.questions} RBox questions. Difficulty learning the edit can therefore affect the reasoning ranking. <Link to="?section=roles&question=roles-acquired">Check the ranking after successful acquisition.</Link></p>
          </div>}
          {!alternate && section.id === 'concepts' && <ConceptGuide section={section} />}
          {alternate && !data.cube ? <p role="alert">The modality report is unavailable.</p> : section.cards.map((card, i) => section.id==='operations' ? (
            <OperationsCard key={card.id} {...{card,section,edit,evaluation,cube:data.cube}} number={i+1}/>
          ) : section.id==='extra' ? (
            <ExtraCard key={card.id} {...{card,section,edit,evaluation,cube:data.cube}} number={i+1}/>
          ) : section.id==='modality' ? (
            <QuestionModalityCard key={card.id} card={card} number={i+1} cube={cube} edit={edit} evaluation={evaluation}/>
          ) : section.id==='belief' ? (
            <BeliefCard key={card.id+'-'+edit+'-'+evaluation} {...{card,section,edit,evaluation}} number={i+1}/>
          ) : alternate ? (
            <ModalityCard key={card.id+'-'+edit+'-'+evaluation} section={section.id} card={card} cube={data.cube} edit={edit} evaluation={evaluation} number={i + 1} />
          ) : card.id === 'editor-families' ? (
            <FamilyCard key={card.id} card={card} methods={section.cards.slice(1)} number={i + 1} />
          ) : card.id.startsWith('hints-') ? (
            <HintCard key={card.id} card={card} section={section.id} number={i + 1} />
          ) : section.id === 'invariance' ? (
            <InvarianceCard key={card.id} card={card} number={i + 1} />
          ) : section.id === 'propositional' ? (
            <PropositionCard key={card.id} card={card} number={i + 1} />
          ) : ['roles', 'concepts'].includes(section.id) ? (
            <RoleCard key={card.id} card={card} number={i + 1} />
          ) : section.id === 'axioms' ? (
            <AxiomCard key={card.id} card={card} number={i + 1} />
          ) : section.id === 'assertions' ? (
            <AssertionCard key={card.id} card={card} number={i + 1} />
          ) : ['peak','by-method'].includes(section.id) ? (
            <PeakCard section={section.id} key={card.id} card={card} number={i + 1} />
          ) : (
            <Question key={card.id} card={card} section={section.id} number={i + 1} />
          ))}
          </PaperRatings>
        </section>
      </div>
    </div>
  )
}
