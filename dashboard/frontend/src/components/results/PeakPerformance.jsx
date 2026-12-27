import { PaperBadge } from './PaperRatings.jsx'
import { useState } from 'react'
import { ReportLink as Link } from './ModalityTabs.jsx'
import './peak.css'

const n = value => value.toLocaleString('en-US')
const pct = value => value.toFixed(1) + '%'
const axes = ['Models', 'Topics', 'Operations', 'Boxes']
const difference = ([p, g]) => {
  const d = p - g
  if (Math.abs(d) < 0.05) return '0.0'
  return (d > 0 ? '+' : '−') + Math.abs(d).toFixed(1)
}

function Trend({ stat }) {
  if (!stat.trends) return null
  const pre = stat.label === 'Pre-edit'
  return stat.trends.map((t, i) => {
    const paired = stat.trends.length === 2
    const name = stat.labels ? stat.labels[i] : paired ? ['Concept gap', 'Role gap'][i] : pre ? 'Role − concept' : stat.label
    const sd = pre ? 'SD ' + stat.sd.map(x => x.toFixed(1)).join(' / ') + ' pp (concept / role)'
      : name + ' SD ' + stat.sd[i].toFixed(1) + ' pp'
    const contrast = pre ? name : stat.label === 'Score' ? 'Gap' : 'Overall'
    return (
      <span key={i} className="pk-trend">
        <strong>{sd}</strong>
        <span>{contrast} {difference([t.reference, 0])} pp</span>
        {t.reference === 0 ? <span>No overall direction</span> : <>
          <span>{t.same}/{stat.n} same direction</span>
          <span>{t.reversals} reversal{t.reversals !== 1 && 's'}
            {t.reversals > 0 && ' (' + (t.reversals > 1 ? 'avg ' : '') + t.meanReversal.toFixed(1) + ' pp' +
              (t.reversals > 1 ? ', max ' + t.maxReversal.toFixed(1) : '') + ')'}</span>
        </>}
        {t.ties > 0 && <span>{t.ties} exact tie{t.ties !== 1 && 's'}</span>}
        {t.near > 0 && <span>{t.near} near-tie{t.near !== 1 && 's'}{t.smallReversals > 0 &&
          ' (' + t.smallReversals + ' reversed)'}</span>}
      </span>
    )
  })
}

export function VariationNotes({ card }) {
  const metric = card.spread?.find(Boolean)
  const paired = metric?.sd.length === 2
  return (
    <div className="pk-variation">
      <dl className="pk-notes">
        {card.notes.map((text, i) => {
          const stat = card.spread?.[i]
          return <div key={axes[i]}>
            <dt>{axes[i]}</dt>
            <dd>{text}{stat && <Trend stat={stat} />}</dd>
          </div>
        })}
      </dl>
      {metric && <details className="pk-sd-help">
        <summary>How to read the variation</summary>
        <p>Same direction counts groups with the same sign as the overall difference. Reversals have the opposite sign. Their size is the absolute gap in percentage points. Exact ties count toward neither direction.</p>
        <p>Near-ties include every gap within ±2 points, including small reversals. This descriptive threshold is separate from statistical significance. A small overall gap makes its direction less informative.</p>
        <p>SD is the standard deviation in percentage points. A larger number means more variation. Each group gets equal weight within its row. With two operations, SD is half the absolute difference. A single operation has no comparison.</p>
        {card.id === 'modality' ? <p>SD describes the gap named above. Each group is weighted equally. Groups without both scores are excluded.</p>
          : card.id === 'editor-families' ? <p>Each gap subtracts the locate-and-edit mean from the fine-tuning mean. SD measures how much that gap changes. The operation comparison uses the overall gap on shared metrics only.</p>
          : card.id.startsWith('inv-') && !paired ? <p>SD measures variation in peak accuracy for the first row. Direction compares peak accuracy with in-context gold editing for that row.</p>
          : card.id.startsWith('prop-') ? <p>{card.caption}, calculated separately for peak parameter editing and in-context gold editing. A positive gap means the first score is higher.</p>
          : metric.label === 'Range difference' ? <p>For each group, subtract the DL reasoning range from the paraphrase range. A positive value means paraphrase scores vary more across the boxes.</p>
          : card.id.startsWith('concepts-') ? <p>Subtract existential accuracy from subsumption accuracy separately for peak parameter editing and in-context gold editing.</p>
          : metric.label === 'Role difference' ? <p>We subtract role chain accuracy from inverse accuracy separately for parameter and in-context editing.</p>
          : metric.labels ? <p>Each difference subtracts the second group from the first. We track directions separately for peak parameter editing and in-context gold editing.</p>
          : metric.label === 'Pre-edit' ? <p>SD describes original-answer accuracy across the full revision sample. Direction compares role accuracy minus concept accuracy.</p>
          : metric.label.startsWith('MCQ') ? <p>We measure how much the difference between MCQ and open scores varies across groups, holding the other format fixed.</p>
          : <p>A gap is the parameter editing score minus the in-context gold score. {paired ? 'We show the spread of that gap separately for concepts and roles, using the peak method in each group.' : card.method ? 'Model SD uses the method’s scores. All direction counts and the other SDs use gaps.' : ['peak-kind', 'peak-level'].includes(card.id) ? 'We subtract the two gaps in each group before measuring their spread.' : 'We use the peak score in each group.'}</p>}
      </details>}
    </div>
  )
}

export function PeakGuide({ individual }) {
  return (
    <details className="pk-guide">
      <summary>{individual ? 'How we compared methods and ranked models' : 'How we chose each winner and counted eligible questions'}</summary>
      <p>We ranked 45 combinations by overall score on the same 230 records. We tested five methods with open, MCQ and yes/no edits and evaluations. The highest overall score came from MCQ editing and MCQ evaluation. This describes the reviewed single-format runs on the test set. Thinking was off.</p>
      <p>We kept both MCQ formats fixed and compared all five methods wherever eligible, covering 347 of 380 records. We report the 20 ABox premise revisions separately under Peak performance.</p>
      {individual ? <p>Each card keeps one method throughout. Models are ordered by overall score with that method. Topic and operation gaps subtract the gold score. Operation gaps exclude old answer retraction because only revision tests it.</p> : <p>For each row we score all five methods on the same cases and show the highest score. Ties list all winners. Averages use one method throughout, so they can differ from the mean of the displayed component scores. We never choose a method per record.</p>}
      <p>Both unedited baselines had to miss the new answer on the edit prompt and the scored question. All five methods needed judged responses. Unrelated questions measure agreement with each model’s prior answer and count separately.</p>
      <p>Parameter editing changes model weights. The gold comparison supplies the edited statement in context. Neither receives extra hints. Propositional questions always use truth values and old answer retraction always uses yes/no. We skip missing formats elsewhere.</p>
    </details>
  )
}

function Coverage({ counts }) {
  return <span className="pk-coverage">{n(counts.records)} {counts.records === 1 ? 'record' : 'records'} · {n(counts.questions)} {counts.questions === 1 ? 'question' : 'questions'}</span>
}

export function Bar({ value, gold }) {
  return (
    <td>
      <span className={'pk-value' + (gold ? ' pk-gold' : '')}>
        <span aria-hidden="true"><i style={{ width: value + '%' }} /></span>
        {pct(value)}
      </span>
    </td>
  )
}

function Comparison({ card }) {
  const [detail, setDetail] = useState(null)
  const [counts, setCounts] = useState(false)
  const groups = card.groups || []
  const target = detail === null ? card : groups[detail]
  const grouped = detail === null && groups.length > 0
  const focus = card.focus
  const items = grouped ? groups.map((g, i) => ({
    key: g.name, label: g.name, values: g.values[focus], winners: g.winners?.[focus], counts: g.counts, index: i,
  })) : card.tree.filter(v => target.values[v.key]).map(v => ({ ...v, values: target.values[v.key], winners: target.winners?.[v.key] }))
  const title = grouped ? 'Overall average' : target.name || 'Score breakdown'
  const matched = ['peak-edit', 'peak-fmtgroup'].includes(card.id)
  return (
    <figure className="pk-comparison">
      <figcaption>
        <strong>{title}</strong>
        {detail !== null && <button type="button" onClick={() => setDetail(null)}>Back to comparison</button>}
      </figcaption>
      {!card.method && <p className="pk-tip">Each row names the best method{grouped ? ' for that group' : ' for that metric'}. {focus === 'overall' && 'We calculate averages within each method before choosing the winner.'}</p>}
      <table aria-label={title} className={'pk-table' + (grouped ? ' pk-groups' : '')}>
        <thead><tr>
          <th scope="col">{grouped ? card.title : 'Metric'}</th>
          <th scope="col">{card.method || 'Peak'}</th><th scope="col">In-context gold</th><th scope="col">Gap (pp)</th>
        </tr></thead>
        <tbody>{items.map(item => (
          <tr key={item.key} className={grouped ? '' : 'pk-depth-' + item.depth + (item.key === focus ? ' pk-total' : '')}>
            <th scope="row">
              {grouped ? <button type="button" onClick={() => setDetail(item.index)} title={'Show all scores for ' + item.label}>
                {item.label} <span aria-hidden="true">›</span>
              </button> : item.label}
              {item.winners && <span className="pk-winner">{item.winners.join(' · ')}</span>}
              {grouped && counts && <Coverage counts={item.counts} />}
            </th>
            {item.values ? <>
              <Bar value={item.values[0]} />
              <Bar value={item.values[1]} gold />
              <td className={'pk-gap ' + (item.values[0] >= item.values[1] ? 'pk-positive' : 'pk-negative')}>{difference(item.values)}</td>
            </> : <td colSpan={3} className="pk-absent">Unavailable</td>}
          </tr>
        ))}</tbody>
      </table>
      <div className="pk-read">
        <span>Gap = {card.method || 'peak'} minus gold, in percentage points.</span>
        {grouped ? <button type="button" onClick={() => setCounts(!counts)}>{counts ? 'Hide counts' : 'Show group counts'}</button>
          : detail !== null && <Coverage counts={target.counts} />}
      </div>
      {grouped && <p className="pk-tip">Select a row name for its full score breakdown.{counts && ' Counts cover the whole group across metrics.'}</p>}
      {card.id === 'peak-op' && <p className="pk-tip">Operation comparisons omit old answer retraction because only revision tests it.</p>}
      {matched && <p className="pk-tip">Only the 230 records with matching questions across all formats qualify here. The first question covers all 347 eligible records.</p>}
    </figure>
  )
}

export function PeakCard({ card, number, section }) {
  return (
    <article id={'q-' + card.id} className="rh-card pk-card">
      <header>
        <h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
          <Link to={'?section=' + section + '&question=' + card.id}>{card.question}</Link>
        </h2>
        {card.counts && <Coverage counts={card.counts} />}
      </header>
      <p className="rh-verdict">{card.verdict}</p>
      <VariationNotes card={card} />
      {['peak-kind', 'peak-level'].includes(card.id) && (
        <p className="pk-tip"><b>Potential confound.</b> RBox paraphrases often change the expected answer wording. This can affect invariance and the overall comparison. <Link to="?section=axioms&question=axioms-types">See the paraphrase evidence</Link></p>
      )}
      <Comparison card={card} />
      <details className="rh-how"><summary>How these scores are calculated</summary>
        <p>{n(card.counts.pairs)} paired non-target observations{card.counts.locality > 0 && ' and ' + n(card.counts.locality) + ' locality checks'} contribute to each comparison. The top counts show distinct records and target questions across models.</p>
        {card.focus === 'overall' && <>
          <p>Direct recall asks for the edited answer in the evaluation format. Invariance averages paraphrase, contextual, cross-lingual and old answer retraction when available. Reasoning averages propositional and description logic (DL) accuracy. Conceptual and relational questions make up DL.</p>
          <p>Generalization averages invariance and reasoning. Locality averages near and far preservation. Overall gives equal weight to direct recall, generalization and locality. Each component first averages responses per record, then averages records. Gaps use unrounded scores.</p>
          <p>Format comparisons match the model, record and underlying question. We average eligible yes/no directions per question. Old answer retraction is omitted when comparing operations.</p>
          <p>Concepts include ABox concept assertions and TBox axioms. Roles include ABox role assertions and RBox axioms. The group describes the edited knowledge. The conceptual and relational reasoning rows describe the inference required.</p>
        </>}
        {card.focus === 'premise' && <p>These are the premise questions from 20 ABox belief-set revisions. Joint questions ask if both premises still hold. Conditional questions hold one premise fixed and ask about the other. Forward questions ask for a consequence. The average includes all eligible premise questions within each record, then weights records equally.</p>}
      </details>
    </article>
  )
}

function AssertionTable({ rows, paired, individual }) {
  return (
    <figure className="pk-comparison">
      <figcaption><strong>{paired ? 'Revision only · same questions before and after' : 'Revision and expansion · eligible questions'}</strong></figcaption>
      <table className="pk-table pk-assertions">
        <thead><tr>
          <th scope="col">Assertion</th>
          {paired && <th scope="col">Pre-edit</th>}
          <th scope="col">{individual ? 'Edited' : 'Peak'}</th>
          <th scope="col">In-context</th>
          <th scope="col">vs. context</th>
          {paired && <th scope="col">vs. pre</th>}
        </tr></thead>
        {rows.map(row => (
          <tbody key={row.name}>
            <tr className="pk-depth-0"><th colSpan={paired ? 6 : 4} scope="rowgroup">
              {row.name === 'All' ? 'All models' : row.name} · {n(row.counts.records)} records
            </th></tr>
            {['Concept', 'Role'].map((type, i) => (
              <tr key={type}>
                <th scope="row">{type}{row.winners[i] && <span className="pk-winner">{row.winners[i].join(' · ')}</span>}</th>
                {paired && <td>{pct(row.pre[i])}</td>}
                {paired ? <td>{pct(row.peak[i])}</td> : <Bar value={row.peak[i]} />}
                {paired ? <td>{pct(row.gold[i])}</td> : <Bar value={row.gold[i]} gold />}
                {[row.gold, ...(paired ? [row.pre] : [])].map((ref, j) =>
                  <td key={j} className={row.peak[i] >= ref[i] ? 'pk-positive' : 'pk-negative'}>{difference([row.peak[i], ref[i]])}</td>)}
              </tr>
            ))}
          </tbody>
        ))}
      </table>
      <p className="pk-tip">Gaps subtract the comparison score from parameter editing. Positive values favor parameter editing.</p>
    </figure>
  )
}

export function AssertionCard({ card, number }) {
  const individual = card.id === 'assertions-method'
  const paired = card.revision || card.groups.filter(row => row.pre)
  const matched = <AssertionTable paired rows={paired} individual={individual} />
  return (
    <article id={'q-' + card.id} className="rh-card pk-card">
      <header>
        <h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
          <Link to={'?section=assertions&question=' + card.id}>{card.question}</Link>
        </h2>
        {card.counts && <Coverage counts={card.counts} />}
      </header>
      <p className="rh-verdict">{card.verdict}</p>
      <VariationNotes card={card} />
      {card.full ? <figure className="pk-comparison">
        <figcaption><strong>Original answer accuracy · all revision questions</strong></figcaption>
        <table className="pk-table">
          <thead><tr><th scope="col">Group</th><th scope="col">Concept</th><th scope="col">Role</th><th scope="col">Role − concept</th></tr></thead>
          <tbody>{card.full.map(row => <tr key={row.name}>
            <th scope="row">{row.name}</th><Bar value={row.pre[0]} /><Bar value={row.pre[1]} gold />
            <td>{difference([row.pre[1], row.pre[0]])}</td>
          </tr>)}</tbody>
        </table>
        <p className="pk-tip">The full baseline includes cases where the model already gave the edit target. The matched table below excludes those cases.</p>
      </figure> : <AssertionTable rows={card.groups} individual={individual} />}
      {paired.length === 1 ? matched : <details className="rh-how">
        <summary>Compare with pre-edit accuracy on matched revision questions</summary>{matched}
      </details>}
      <details className="rh-how"><summary>What counts as correct?</summary>
        <p>Before editing, we grade the original answer. After editing, we grade the new target. We average eligible responses within each record, then give records equal weight.</p>
        <p>Post-edit comparisons require a pre-edit miss on the new target for both the direct prompt and the reasoning question. Peak shows the best of five methods per row. The in-context model receives the edited statement.</p>
        <p>Concept assertions here have conceptual questions and role assertions have relational questions. The data cannot separate the effect of assertion type from the effect of question type. Premise revisions and axioms are excluded.</p>
      </details>
    </article>
  )
}

function BoxScores({ names, sides, gap, revision = false }) {
  return (
    <table className="pk-table pk-box">
      <thead><tr>
        <th scope="col">Edited knowledge</th>
        {revision && <th scope="col">Pre-edit</th>}
        <th scope="col">Peak</th><th scope="col">In-context</th>
        <th scope="col">vs. context</th>
        {revision && <th scope="col">vs. pre</th>}
      </tr></thead>
      <tbody>
        {sides.map((side, i) => <tr key={names[i]}>
          <th scope="row">{names[i]}<span className="pk-winner">{side.winners.join(' · ')}</span>
            <Coverage counts={side.counts} />
          </th>
          {revision ? <>
            <td>{pct(side.pre)}</td><td>{pct(side.peak)}</td><td>{pct(side.gold)}</td>
          </> : <><Bar value={side.peak} /><Bar value={side.gold} gold /></>}
          <td>{difference([side.peak, side.gold])}</td>
          {revision && <td>{difference([side.peak, side.pre])}</td>}
        </tr>)}
        <tr className="pk-total"><th scope="row">First − second (pp)</th>
          {revision && <td>{difference(sides.map(s => s.pre))}</td>}
          {gap.map((v, i) => <td key={i}>{difference([v, 0])}</td>)}
          <td colSpan={revision ? 2 : 1} />
        </tr>
      </tbody>
    </table>
  )
}

export function AxiomCard({ card, number }) {
  if (card.id === 'axioms-types') return <TypeCard card={card} number={number} />
  const revision = card.groups[2].find(row => row.name === 'Revision')
  return (
    <article id={'q-' + card.id} className="rh-card pk-card">
      <header>
        <h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
          <Link to={'?section=axioms&question=' + card.id}>{card.question}</Link>
        </h2>
        {card.counts && <Coverage counts={card.counts} />}
      </header>
      <p className="rh-verdict">{card.verdict}</p>
      {card.id === 'axioms-abox-rbox' && <p className="pk-tip"><b>Unadjusted comparison.</b> ABox and RBox have different mixes of reasoning questions. <Link to="?section=axioms&question=axioms-roles">Compare role chains only</Link></p>}
      {card.strict && <p className="pk-tip"><b>Why role chains only?</b> Chains account for 249 of 260 eligible ABox relational questions but only 109 of 268 in RBox. We restrict both sides to questions with a role chain reasoning step to reduce this imbalance. <Link to="?section=roles">See the rule breakdown</Link></p>}
      <p className="pk-tip">Difference in DL accuracy · {card.names.join(' − ')} · percentage points</p>
      <VariationNotes card={card} />
      <figure className="pk-comparison">
        <figcaption><strong>Revision and expansion</strong></figcaption>
        <BoxScores names={card.names} sides={card.sides} gap={card.gap} />
        <p className="pk-tip">The last column compares peak parameter editing with in-context gold editing within each group.</p>
      </figure>
      {card.strict && <details className="rh-how">
        <summary>What if the edited RBox axiom must also be a role chain?</summary>
        <p>Of the 109 RBox chain questions, 15 use a chain after editing another kind of axiom. Restricting RBox to the remaining 94 questions keeps the ABox advantage. The records and background knowledge can still differ.</p>
        <BoxScores names={card.names} sides={card.strict.sides} gap={card.strict.gap} />
      </details>}
      <details className="rh-how">
        <summary>Compare with pre-edit accuracy on matched revision questions</summary>
        <BoxScores names={card.names} sides={revision.sides} gap={revision.gap} revision />
        <p>Pre-edit accuracy uses the original answers for these same eligible questions. Expansion has no original answer key.</p>
      </details>
      <details className="rh-how">
        <summary>See differences by model, topic and operation</summary>
        <table className="pk-table">
          <thead><tr><th scope="col">Group</th><th scope="col">Peak (pp)</th><th scope="col">In-context (pp)</th><th scope="col">Records</th></tr></thead>
          {card.groups.map((rows, i) => <tbody key={i}>
            <tr className="pk-depth-0"><th scope="rowgroup" colSpan={4}>{axes[i]} · {card.names.join(' − ')}</th></tr>
            {rows.map(row => <tr key={row.name}><th scope="row">{row.name}</th>
              {row.gap.map((v, j) => <td key={j}>{difference([v, 0])}</td>)}
              <td>{row.sides.map(s => s.counts.records).join(' / ')}</td>
            </tr>)}
          </tbody>)}
        </table>
      </details>
      <details className="rh-how"><summary>How to interpret this comparison</summary>
        <p>We use MCQ edits and MCQ description logic questions. Both unedited baselines must miss the target on the edit prompt and the scored question. We exclude premise revisions, hints and propositional questions.</p>
        <p>We average responses within records and weight records equally. The pooled axiom score includes all eligible TBox and RBox records. We choose the highest scoring method independently for each group.</p>
        <p>RBox has only relational questions. Restricting question type changes which records qualify. Other differences in background knowledge, prompts and reasoning steps can still affect the gaps.</p>
      </details>
    </article>
  )
}

function RangeTable({ rows, index, title }) {
  return (
    <figure className="pk-comparison">
      <figcaption><strong>{title}</strong></figcaption>
      <table className="pk-table pk-ranges">
        <thead><tr><th scope="col">Question type</th><th scope="col">ABox</th><th scope="col">TBox</th><th scope="col">RBox</th><th scope="col">Range (pp)</th></tr></thead>
        <tbody>{[...rows].sort((a,b) => b.span[index] - a.span[index]).map(r => (
          <tr key={r.key}>
            <th scope="row">{r.name}</th>
            {r.boxes.map((pair, j) => <td key={j}>
              {pct(pair[index])}
              {!index && <span className="pk-winner">{r.winners[j].join(' · ')}</span>}
            </td>)}
            <td><span className="pk-range" style={{'--range': r.span[index] + '%'}}>{r.span[index].toFixed(1)}</span></td>
          </tr>
        ))}</tbody>
      </table>
    </figure>
  )
}

function TypeCard({ card, number }) {
  const tables = rows => ['Peak parameter editing', 'In-context gold editing'].map((title,i) =>
    <RangeTable key={title} title={title} index={i} rows={rows} />)
  return (
    <article id={'q-' + card.id} className="rh-card pk-card">
      <header>
        <h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
          <Link to={'?section=axioms&question=' + card.id}>{card.question}</Link>
        </h2>
        {card.counts && <Coverage counts={card.counts} />}
      </header>
      <p className="rh-verdict">{card.verdict}</p>
      <p className="pk-tip">Range = highest minus lowest box score. The variation below compares the paraphrase range minus the DL reasoning range.</p>
      <VariationNotes card={card} />
      <p><b>Potential confound.</b> A paraphrase can express the same rule and still be harder to answer. RBox questions often change the target wording too, such as “Always” becoming “There are no exceptions.” This could explain part of the gap. Its contribution has yet to be measured.</p>
      <details className="rh-how">
        <summary>How often does the expected answer change across boxes?</summary>
        <p>These counts compare the exact target text of direct and paraphrase MCQs. Different wording can preserve the same meaning.</p>
        <table className="pk-table">
          <thead><tr><th scope="col">Sample</th><th scope="col">ABox</th><th scope="col">TBox</th><th scope="col">RBox</th></tr></thead>
          <tbody>
            <tr><th scope="row">Revision · full</th><td>2/80</td><td>3/60</td><td>60/60</td></tr>
            <tr><th scope="row">Revision · eligible</th><td>2/60</td><td>3/58</td><td>53/53</td></tr>
            <tr><th scope="row">Expansion · full</th><td>0/80</td><td>3/60</td><td>40/60</td></tr>
            <tr><th scope="row">Expansion · eligible</th><td>0/68</td><td>2/46</td><td>17/28</td></tr>
          </tbody>
        </table>
        <p>Eligible records contribute to the paraphrase chart. Some RBox questions also ask for a consequence of a rule instead of its name. In expansion, 40 of 60 RBox open targets change and 30 of 60 yes/no pairs reverse polarity.</p>
        <p>To isolate wording, compare both versions on the same edited model while holding the answer, options, polarity and required reasoning fixed.</p>
      </details>
      {tables(card.rows)}
      {card.groups[2].map(group => <details className="rh-how" key={group.name}>
        <summary>{group.name} only · all available question types</summary>{tables(group.rows)}
      </details>)}
      <details className="rh-how">
        <summary>Do the same records and models show the pattern?</summary>
        <p>Keeping only model–record pairs with both question types leaves 126 ABox, 103 TBox and 75 RBox records. The parameter editing ranges remain far apart. The in-context ranges nearly tie.</p>
        {tables(card.matched)}
      </details>
      <details className="rh-how">
        <summary>See range differences by model, topic and operation</summary>
        <table className="pk-table"><thead><tr><th scope="col">Group</th><th scope="col">Peak (pp)</th><th scope="col">In-context (pp)</th></tr></thead>
          <tbody>{card.groups.flat().map(row => <tr key={row.name}><th scope="row">{row.name}</th>
            {row.gap.map((v,i) => <td key={i}>{difference([v,0])}</td>)}</tr>)}</tbody>
        </table>
      </details>
      <details className="rh-how">
        <summary>How to interpret these ranges</summary>
        <p>We average eligible responses within each record and weight records equally. The highest scoring method is chosen for each box and question type. The range uses unrounded scores. The boxes contain different records, so differences cannot establish a causal effect of changing the box.</p>
        <p>Direct recall and contextual questions approach the ceiling. Locality measures preservation of earlier answers and is counted separately. Retraction applies only to revision. Propositional questions and retraction retain their native formats.</p>
      </details>
    </article>
  )
}

function RoleScores({ names, rows, edited, logical, heading, revision = false }) {
  return (
    <table className="pk-table pk-box">
      <thead><tr>
        <th scope="col">{heading || (logical ? 'Logical form' : edited ? 'Edited axiom' : 'Reasoning step')}</th>
        {revision && <th scope="col">Pre-edit</th>}
        <th scope="col">Peak</th><th scope="col">In-context</th><th scope="col">vs. context</th>
        {revision && <th scope="col">vs. pre</th>}
      </tr></thead>
      <tbody>{Object.entries(names).map(([key, name]) => {
        const item = rows[key]
        return <tr key={key}>
          <th scope="row">{name}
            {item && <><span className="pk-winner">{item.winners.join(' · ')}</span><Coverage counts={item.counts} /></>}
          </th>
          {item ? <>
            {revision ? <><td>{pct(item.pre)}</td><td>{pct(item.peak)}</td><td>{pct(item.gold)}</td></>
              : <><Bar value={item.peak} /><Bar value={item.gold} gold /></>}
            <td>{difference([item.peak, item.gold])}</td>
            {revision && <td>{difference([item.peak, item.pre])}</td>}
          </> : <td className="pk-absent" colSpan={revision ? 5 : 3}>No eligible questions</td>}
        </tr>
      })}</tbody>
    </table>
  )
}

export function RoleCard({ card, number }) {
  const concept = card.id.startsWith('concepts-')
  const baseline = concept ? 'existential' : 'role chain'
  const params = { names: card.names, edited: card.column === 'subtype' }
  return (
    <article id={'q-' + card.id} className="rh-card pk-card">
      <header>
        <h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
          <Link to={'?section=' + (concept ? 'concepts' : 'roles') + '&question=' + card.id}>{card.question}</Link>
        </h2>
        {card.counts && <Coverage counts={card.counts} />}
      </header>
      <p className="rh-verdict">{card.verdict}</p>
      <p className="pk-tip">Variation in DL accuracy · {card.caption} · percentage points</p>
      <VariationNotes card={card} />
      <figure className="pk-comparison">
        <figcaption><strong>Revision and expansion</strong></figcaption>
        <RoleScores {...params} rows={card.rows} />
        <p className="pk-tip">Gaps subtract in-context accuracy from peak parameter editing accuracy. Counts show distinct records and questions. A record can contribute to several reasoning steps.</p>
      </figure>
      {concept ? <p className="pk-tip">{params.edited ? 'Includes 287 conceptual and 54 relational questions about TBox edits. Each record belongs to one axiom type.' : 'Only conceptual questions are included. Subsumption corresponds to the inheritance label in the data.'}</p> : card.id === 'roles-assertions' ?
        <p className="pk-tip">The full ABox also lacks inverse and symmetry labels. Transitivity is tracked separately. The single question labeled “none” is shown for completeness.</p> :
        <p className="pk-tip">An inverse axiom can support a question that also requires a role chain. In that case the question counts under chain in question 2 and inverse in question 3.</p>}
      {card.direct && <details className="rh-how">
        <summary>How often did each approach acquire the edited axiom?</summary>
        <p>Direct MCQ accuracy across {n(card.directCounts.records)} eligible RBox records. The best parameter score reaches 100% for every axiom type. In-context accuracy varies from 59.0% for chains to 100% for symmetry.</p>
        <RoleScores {...params} rows={card.direct} />
        <p>These are direct questions. The table above measures subsequent reasoning by edited axiom.</p>
      </details>}
      {card.verified && <>
        <p className="pk-tip">All five editors and the in-context model answered the direct MCQ correctly on {n(card.counts.pairs)} of 480 eligible model–question pairs. This tests reasoning on a shared subset.</p>
        <details className="rh-how">
          <summary>What if the model also passed its supporting knowledge checks?</summary>
          <p>Inverse accuracy still leads chain accuracy, 57.1% to 26.7% at peak. Only {n(card.verifiedCounts.pairs)} pairs had at least one recorded prerequisite and passed every applicable fact and rule check. We exclude missing, failed and inapplicable checks.</p>
          <RoleScores {...params} rows={card.verified} />
          <p>These smaller groups contain different questions and records. Passing direct recall does not guarantee the model learned a general rule.</p>
        </details>
      </>}
      {card.comparisons?.map(item => <details key={item.name} className="rh-how">
        <summary>{item.name} vs. {baseline} · variation and reversals</summary>
        <p>Positive values favor {item.name.toLowerCase()} over {baseline}. Both use the same ±2 point near-tie threshold.</p>
        <dl className="pk-notes">{item.spread.map((stat,i) => <div key={axes[i]}>
          <dt>{axes[i]}</dt><dd><Trend stat={stat} /></dd>
        </div>)}</dl>
      </details>)}
      {card.groups[2].map(g => <details className="rh-how" key={g.name}>
        <summary>{g.name === 'Revision' ? 'Revision · compare with matched pre-edit answers' : 'Expansion · scores by type'}</summary>
        <RoleScores {...params} rows={g.rows} revision={g.name === 'Revision'} />
        {g.name === 'Revision' && <p>Pre-edit accuracy uses the original answer on the same eligible revision questions. The final column subtracts that accuracy from the peak score.</p>}
      </details>)}
      {card.groups.slice(0,2).map((groups, i) => <details className="rh-how" key={i}>
        <summary>Compare all types by {i === 0 ? 'model' : 'topic'}</summary>
        <p>Small samples can produce extreme scores. Check the question counts before interpreting a difference.</p>
        {groups.map(group => <figure key={group.name} className="pk-comparison">
          <figcaption><strong>{group.name}</strong></figcaption>
          <RoleScores {...params} rows={group.rows} />
        </figure>)}
      </details>)}
      <details className="rh-how"><summary>How are the questions grouped?</summary>
        {concept ? <p>Both unedited baselines must miss the new target on the direct prompt and the scored question. These are unhinted MCQs. Premise revision is excluded.</p> : <p>We use MCQ edits and unhinted MCQ relational questions. The unedited baselines had to miss the new target on both the edit prompt and the question. We exclude premise revisions and TBox concept edits.</p>}
        <p>We group by the recorded derivation, which describes the additional step when one is present. The edited axiom groups all questions from a record together. Within each group, we average answers per record, weight records equally and show the highest scoring method.</p>
      </details>
    </article>
  )
}

export function ConceptGuide({ section }) {
  return (
    <article className="rh-card pk-card">
      <h2 className="hl-q"><PaperBadge id="concepts-mix"/>Do the boxes test the same mix of reasoning?</h2>
      <p className="rh-verdict">No. Existential questions make up 51% of eligible ABox questions and 37% of TBox questions. Equivalence appears only in TBox.</p>
      <table className="pk-table pk-box">
        <thead><tr><th scope="col">Eligible questions</th><th scope="col">ABox</th><th scope="col">TBox</th></tr></thead>
        <tbody>{Object.values(section.cards[1].names).map((name,i) => <tr key={name}>
          <th scope="row">{name}</th>
          {section.mix.filter(r => r.cohort === 'Eligible').map(r => <td key={r.box}>{r.counts[i]} ({pct(100*r.counts[i]/r.n)})</td>)}
        </tr>)}</tbody>
      </table>
      <p><b>Does the difference persist with equal weights?</b> Yes. The TBox lead grows from 13.6 to 15.4 points for parameter editing and from 20.5 to 21.2 in context.</p>
      <p className="pk-tip">Recorded depth still differs. Of 202 eligible ABox questions, 201 have one hop. All 287 TBox questions have at least two. The comparison cannot isolate the effect of changing the box.</p>
      <details className="rh-how">
        <summary>Compare the full sample and the equal-weight scores</summary>
        <table className="pk-table">
          <thead><tr><th scope="col">Full sample</th><th scope="col">ABox</th><th scope="col">TBox</th></tr></thead>
          <tbody>{Object.values(section.cards[1].names).map((name,i) => <tr key={name}>
            <th scope="row">{name}</th>
            {section.mix.filter(r => r.cohort === 'Full').map(r => <td key={r.box}>{r.counts[i]} / {r.n}</td>)}
          </tr>)}</tbody>
        </table>
        <p>We exclude equivalence and give subsumption, existential and universal questions one third each. We average records within type and choose the best method after averaging all three types.</p>
        <table className="pk-table">
          <thead><tr><th scope="col">Equal weights</th><th scope="col">Peak</th><th scope="col">In-context</th></tr></thead>
          <tbody>{section.balanced.map((row,i) => <tr key={i}>
            <th scope="row">{i ? 'TBox' : 'ABox'} <span className="pk-winner">{row.method}</span></th>
            <Bar value={row.peak} /><Bar value={row.gold} gold />
          </tr>)}</tbody>
        </table>
        <Link to="?section=axioms&question=axioms-conceptual">See the original comparison</Link>
      </details>
    </article>
  )
}

export function PropositionCard({ card, number }) {
  const keys = Object.keys(card.names)
  const short = { modus_ponens: 'MP', modus_tollens: 'MT' }
  return (
    <article id={'q-' + card.id} className="rh-card pk-card">
      <header>
        <h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
          <Link to={'?section=propositional&question=' + card.id}>{card.question}</Link>
        </h2>
        {card.counts && <Coverage counts={card.counts} />}
      </header>
      <p className="rh-verdict">{card.verdict}</p>
      {card.names.modus_ponens && <p className="pk-tip"><strong>Answer bias could contribute.</strong> Modus ponens (MP) always targets True and modus tollens (MT) always targets False. Both allow Unknown. AND, OR and NOT use True or False only.</p>}
      <figure className="pk-comparison">
        <figcaption><strong>Revision and expansion</strong> · Accuracy after editing</figcaption>
        <RoleScores logical names={card.names} rows={card.rows} />
      </figure>
      <p className="pk-tip"><strong>{card.caption}</strong> · Variation in percentage points</p>
      <VariationNotes card={card} />
      {card.groups.map((groups, i) => <details className="rh-how" key={axes[i]}>
        <summary>{axes[i]} · Compare scores by logical form</summary>
        <p className="pk-tip">Each cell shows peak accuracy, in-context accuracy and the number of eligible model–record pairs. Bold marks the lowest peak score in each row.</p>
        <table className="pk-table pk-box pk-logical">
          <thead><tr><th scope="col">{axes[i]}</th>{keys.map(k => <th key={k} scope="col">{short[k] || card.names[k]}</th>)}</tr></thead>
          <tbody>{groups.map(({ name, rows }) => {
            const lowest = Math.min(...keys.map(k => rows[k].peak))
            return <tr key={name}><th scope="row">{name}</th>{keys.map(k => {
              const item = rows[k]
              return <td key={k}>
                {item.peak === lowest ? <strong>{pct(item.peak)}</strong> : pct(item.peak)}
                <div>{pct(item.gold)}</div>
                <span className="pk-coverage">n={n(item.counts.pairs)}</span>
              </td>
            })}</tr>
          })}</tbody>
        </table>
      </details>)}
      <details className="rh-how">
        <summary>Revision · Compare with pre-edit accuracy</summary>
        <p className="pk-tip">Pre-edit accuracy uses the original answer. Filtering out existing target answers selects for correct binary answers. For MP and MT the original answer is Unknown.</p>
        <RoleScores logical names={card.names} rows={card.groups[2].find(g => g.name === 'Revision').rows} revision />
      </details>
    </article>
  )
}

function InvarianceScores({ rows, heading }) {
  return <RoleScores heading={heading} names={Object.fromEntries(Object.keys(rows).map(k => [k, k]))} rows={rows} />
}

export function InvarianceCard({ card, number }) {
  const overall = card.id === 'inv-overall'
  return (
    <article id={'q-' + card.id} className="rh-card pk-card">
      <header>
        <h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
          <Link to={'?section=invariance&question=' + card.id}>{card.question}</Link>
        </h2>
        {card.counts && <Coverage counts={card.counts} />}
      </header>
      <p className="rh-verdict">{card.verdict}</p>
      {overall && <p className="pk-tip">Invariance weights paraphrase, contextual and cross-lingual accuracy equally. The <Link to="?section=peak">Peak tab</Link> also counts old answer retraction (80.1% overall). We omit it here because only revision tests it. Each metric uses its own eligible questions.</p>}
      {card.id === 'inv-paraphrase' && <p className="pk-tip"><b>Potential confound.</b> RBox paraphrases often change the wording of the correct option too. Removing RBox also changes the record mix, so this comparison cannot isolate the effect of wording. <Link to="?section=axioms&question=axioms-types">See the wording comparison</Link></p>}
      {card.id === 'inv-contextual' && <p className="pk-tip">Both rows use the same model–record pairs. Contextual questions add distracting information. In-context gold editing supplies the edited fact or rule as well.</p>}
      {card.id === 'inv-cross_lingual' && <p className="pk-tip">The combined score averages available translations within each record. Spanish and Chinese can have different eligible records because we filter out pre-edit target answers separately.</p>}
      <figure className="pk-comparison">
        <InvarianceScores rows={card.rows} heading="Measure" />
      </figure>
      <p className="pk-tip">{overall ? 'Variation in the invariance advantage over DL reasoning' : 'Variation in peak accuracy for ' + Object.keys(card.rows)[0].toLowerCase() + ' · Direction compares peak with in-context gold editing'} · percentage points</p>
      <VariationNotes card={card} />
      {card.groups.map((groups, i) => <details className="rh-how" key={axes[i]}>
        <summary>{axes[i]} · Compare scores</summary>
        {groups.map(g => <InvarianceScores key={g.name} rows={g.rows} heading={g.name} />)}
      </details>)}
    </article>
  )
}

const hintNames = { p: 'Premise', r: 'Rule', b: 'Combined', rx: 'Rule + edit', bx: 'Combined + edit' }

function HintTable({ rows, heading, control = false }) {
  return <table className="pk-table pk-box pk-hints">
    <thead><tr>
      <th scope="col">{heading}</th><th scope="col">No hint</th><th scope="col">Hinted</th>
      <th scope="col">Gain (pp)</th><th scope="col">Rescued</th>
    </tr></thead>
    <tbody>{rows.map(({ name, item, method }) => {
      const x = control ? item?.gold : item
      return <tr key={name}>
        <th scope="row">{name}{method && <span className="pk-winner">{method}</span>}
          {x && <span className="pk-coverage">n={n(x.n)}</span>}
        </th>
        {x ? <>
          <Bar value={x.plain} gold={control} /><Bar value={x.hint} gold={control} />
          <td className="pk-gap">{difference([x.gain, 0])}</td>
          <td>{x.rescue != null ? pct(x.rescue) : x.misses ? <>{pct(100*x.fixed/x.misses)}<span className="pk-coverage">{x.fixed}/{x.misses}</span></> : 'No misses'}</td>
        </> : item?.control != null ? <>
          <td>{pct(item.control)}</td><td colSpan={3} className="pk-absent">No aligned hint</td>
        </> : <td colSpan={4} className="pk-absent">Unavailable</td>}
      </tr>
    })}</tbody>
  </table>
}

export function HintCard({ section, card, number }) {
  const [code, setCode] = useState('p')
  const available = Object.keys(hintNames).filter(k => card.rows.some(r => r.probes[k]))
  const active = available.includes(code) ? code : available[0]
  const selected = card.rows.map(r => ({name:r.name, method:r.method, item:r.probes[active]}))
  const matched = card.rows.filter(r => r.matched.p)
  return <article id={'q-' + card.id} className="rh-card pk-card">
    <header>
      <h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
        <Link to={'?section=' + section + '&question=' + card.id}>{card.question}</Link>
      </h2>
      {card.counts && <Coverage counts={card.counts} />}
    </header>
    <p className="rh-verdict">{card.verdict}</p>
    <p className="pk-tip">{card.caveat}</p>
    <div className="pk-hint-choice" role="group" aria-label="Hint type">
      {available.map(k => <button key={k} type="button" aria-pressed={active===k} onClick={() => setCode(k)}>{hintNames[k]}</button>)}
    </div>
    <p className="pk-tip">{active.endsWith('x')
      ? <strong>This hint supplies the edited rule. Gains include seeing the edit again.</strong>
      : 'Background only. The hint does not supply the edit.'} Each row compares identical model–question pairs (n) with and without this hint.</p>
    <figure className="pk-comparison">
      <HintTable heading={hintNames[active]} rows={selected} />
    </figure>
    <p className="pk-tip">Rescued shows the share of plain misses corrected by the hint. Changing the hint can change the sample.</p>
    {matched.length > 0 && <details className="rh-how">
      <summary>Which hint wins on the same questions?</summary>
      <p>Only questions with all three background hints qualify. Rows without a shared sample are omitted.</p>
      {matched.map(r => <HintTable key={r.name} heading={r.name}
        rows={Object.entries(r.matched).map(([k, item]) => ({name:hintNames[k], item}))} />)}
    </details>}
    <details className="rh-how">
      <summary>In-context gold editing · {hintNames[active]} hint</summary>
      <p>The model already sees the edited statement. We compare extra hints only when the wording aligns. If the prompt drops duplicate information, we show the gold baseline alone. Counts can differ from parameter editing.</p>
      <HintTable control heading="In-context gold" rows={selected.map(({name,item}) => ({name,item}))} />
    </details>
    {axes.slice(0,3).map((axis,i) => <details className="rh-how" key={axis}>
      <summary>{axis} · {hintNames[active]} hint gains</summary>
      {selected.filter(r => r.item).map(({name,item}) => {
        const {rows, stat} = item.groups[i]
        return <div key={name}>
          <h4>{name}</h4>
          {stat ? <Trend stat={stat} /> : <p>Only {rows[0].name} has eligible pairs.</p>}
          <HintTable heading={axis} rows={rows.map(x => ({name:x.name, item:x}))} />
          {rows.some(x => x.gold) && <details><summary>In-context gold editing</summary>
            <HintTable control heading={axis} rows={rows.map(x => ({name:x.name, item:x}))} />
          </details>}
        </div>
      })}
    </details>)}
    <details className="rh-how">
      <summary>How to read the comparison</summary>
      <p>For each row we choose the best method on all eligible unhinted DL questions in that group and keep it fixed across hints, models, topics and operations. All five methods need scores on the hint. Counts at the top cover questions with any scored hint.</p>
      <p>Accuracy weights records equally after averaging eligible answers within each record. Rescue counts individual misses. Net gains also reflect answers the hint made worse. Gains, SD and reversals use percentage points. SD measures variation in gains. A reversal is a change of sign relative to the overall gain. Near-ties are within two points of zero.</p>
    </details>
  </article>
}

const familyMetrics = ['locality', 'reasoning', 'invariance']

function FamilyTable({ card, detailed = false }) {
  return <table className="pk-table pk-box">
    <thead><tr><th scope="col">Metric</th><th scope="col">Fine-tuning</th>
      <th scope="col">Locate and edit</th><th scope="col">Gap (pp)</th></tr></thead>
    <tbody>{(detailed ? Object.keys(card.values) : familyMetrics).map(k => {
      const pair = card.values[k]
      return <tr key={k} className={detailed && familyMetrics.includes(k) ? 'pk-depth-0' : ''}>
        <th scope="row">{card.labels[k]}</th>
        <Bar value={pair[0]} /><Bar value={pair[1]} gold />
        <td className="pk-gap">{difference(pair)}</td>
      </tr>
    })}</tbody>
  </table>
}

export function FamilyCard({ card, methods, number }) {
  return <article id={'q-' + card.id} className="rh-card pk-card">
    <header>
      <h2 className="hl-q"><span className="hl-num">{number}</span><PaperBadge id={card.id}/>
        <Link to={'?section=by-method&question=' + card.id}>{card.question}</Link>
      </h2>
      {card.counts && <Coverage counts={card.counts} />}
    </header>
    <p className="rh-verdict">{card.verdict}</p>
    <p className="pk-tip">Each method gets equal weight within its family. Fine-tuning includes FT, LoRA and LoCo. Locate and edit includes AlphaEdit and ROME. Positive gaps favor fine-tuning.</p>
    <figure className="pk-comparison"><FamilyTable card={card} /></figure>
    <p className="pk-tip">Locality measures agreement with pre-edit responses on {n(card.counts.locality)} unrelated model–question pairs. Reasoning averages DL and propositional accuracy. Invariance includes old answer retraction, which only revision tests.</p>
    <details className="rh-how"><summary>Compare all five methods</summary>
      <table className="pk-table pk-box pk-logical">
        <thead><tr><th scope="col">Method</th>{familyMetrics.map(k => <th scope="col" key={k}>{card.labels[k]}</th>)}</tr></thead>
        <tbody>{methods.map(m => <tr key={m.id}>
          <th scope="row"><Link to={'?section=by-method&question=' + m.id}>{m.method}</Link></th>
          {familyMetrics.map(k => <td key={k}>{pct(m.values[k][0])}</td>)}
        </tr>)}</tbody>
      </table>
    </details>
    <details className="rh-how"><summary>Which question types account for the gaps?</summary>
      <p>Cross-lingual questions show the largest fine-tuning advantage. Both near and far locality favor locate-and-edit methods by about seven points.</p>
      <FamilyTable card={card} detailed />
    </details>
    <p className="pk-tip">Variation in family gaps · The operation comparison excludes old answer retraction so both operations use the same tests.</p>
    <VariationNotes card={card} />
    {card.groups.map((groups,i) => <details className="rh-how" key={axes[i]}>
      <summary>{axes[i]} · Family gaps in percentage points</summary>
      <table className="pk-table pk-box pk-logical">
        <thead><tr><th scope="col">{axes[i]}</th>{familyMetrics.map(k => <th scope="col" key={k}>{card.labels[k]}</th>)}</tr></thead>
        <tbody>{groups.map(g => <tr key={g.name}>
          <th scope="row">{g.name}</th>
          {familyMetrics.map(k => <td key={k}><strong>{difference(g.values[k])}</strong>
            <span className="pk-coverage">{g.values[k].map(pct).join(' / ')}</span></td>)}
        </tr>)}</tbody>
      </table>
      <p className="pk-tip">Each cell shows the gap above the fine-tuning and locate-and-edit scores, in that order.</p>
    </details>)}
  </article>
}
