import { useRef } from 'react'
import { PeakGuide } from './PeakPerformance.jsx'

export default function EvaluationNotes({ section, formatLabel, alternate, combined }) {
  const dialog = useRef(null)
  const belief = section.id === 'belief'
  const comparison = ['peak','by-method'].includes(section.id)
  return <>
    <button className="rh-notes-button" type="button" aria-haspopup="dialog" onClick={()=>dialog.current.showModal()}>
      <span aria-hidden="true">ⓘ</span> Evaluation notes
    </button>
    <dialog className="rh-notes-dialog" ref={dialog} aria-labelledby="evaluation-title"
      onClick={event=>{if(event.target===dialog.current) dialog.current.close()}}>
      <div>
        <header><h2 id="evaluation-title">Evaluation notes</h2>
          <button type="button" aria-label="Close evaluation notes" onClick={()=>dialog.current.close()}>×</button>
        </header>
        <h3>{section.name}</h3>
        <p>{belief?'20 ABox belief-set revisions':'Revision and expansion'} · 3 models · {combined ? 4 : 5} methods · Thinking off</p>
        <p><b>{formatLabel}</b> · {section.cards.some(c=>c.id.startsWith('hints-'))?'Hints only where indicated':'No hints'}</p>
        <h3>Which answers count?</h3>
        <p><b>Non-target</b> means the model had not already given the edited answer. Both unedited baselines must miss the target on the training prompt and the scored question. We compare all included methods on the same eligible cases.</p>
        <p>Locality checks whether unrelated answers stayed the same as before editing. Pre-edit and bias diagnostics can include earlier target answers where indicated.</p>
        <h3>Formats and averages</h3>
        <p>Only available formats count. Eligible yes/no directions share a question’s weight. Propositional questions use truth values and old answer retraction uses yes/no.</p>
        <p>Average weights each available format equally. Selecting Average twice weights all available edit and evaluation combinations equally. Count ranges show how coverage changes. Open editing is available on fewer records.</p>
        <h3>Reading the scores</h3>
        <p>We average eligible answers within each record, then give records equal weight. Peak selects the best method per metric and group within each format combination. Gaps are in percentage points.</p>
        <p>In-context gold editing supplies the edited statement to the original model. Parameter editing changes its weights.</p>
        {belief ? <p>Each record revises a conclusion supported by two premises. The four questions test whether both original premises can still hold, how each changes if the other is fixed, and a downstream consequence. Only revision has these records.</p> :
          <p>The main comparisons exclude 20 belief-set revisions. See Belief set revision for those records.</p>}
        {section.id==='operations' && <p>Each 95% interval uses 4,000 bootstrap samples of records within each operation. The same resampled records contribute across models, methods, questions and formats. Intervals describe record uncertainty for these models. They are exploratory, without adjustment for multiple comparisons. Group SD describes variation across groups. It measures a different source of variation.</p>}
        {section.id==='extra' && <p>The dataset calls the contentious tag a Caveat. We compare 27 tagged revision records with 93 others before format filtering. Separately, 39 of 59 tagged DL questions fall outside belief-set revision. Each matched record counts equally after averaging its matched models. The two analyses use independent tag levels.</p>}
        {combined && <p>All twelve cells share the same model, record and question per metric. Combined trained on Open, MCQ and positive Yes/no together for 311 records. Another 89 lacked Open and fall outside the matched comparison. After filtering, {combined.records} records remain. Edit Average uses only the three individual edits. Transfer excludes Combined because no format was held out. Generalization averages invariance and reasoning, excluding direct recall and locality.</p>}
        {section.id==='modality' && !combined && <p>All nine edit and evaluation combinations use the same eligible models, records and underlying questions per metric. This restricts the sample to 230 records. Transfer averages the two evaluations that differ from the edit. A reversal means the overall runner-up beats the leading edit within that group.</p>}
        {section.id==='peak' && <p>Questions 2 and 3 vary one format on matched cases. Other comparisons follow both selected formats.</p>}
        {section.id==='roles' && <p>Compare role chains, subproperties, inverse and symmetry within RBox. Transitivity is separate.</p>}
        {section.id==='concepts' && <p>Compare conceptual reasoning in ABox and TBox. Grouping by the edited axiom also includes relational TBox questions.</p>}
        {section.id==='assertions' && <p>Pre-edit accuracy uses original answers from revision.</p>}
        {comparison && !alternate && <PeakGuide individual={section.id==='by-method'}/>}
      </div>
    </dialog>
  </>
}
