import { Link, useLocation } from 'react-router-dom'

export const formats = { open: 'Open', choice: 'MCQ', yes_no: 'Yes/no', combined: 'Combined', average: 'Average' }
export const single = ['open', 'choice', 'yes_no']
export const expand = value => value === 'average' ? single : [value]

export function selected(search) {
  const params = new URLSearchParams(search)
  return ['edit', 'eval'].map(k => Object.hasOwn(formats, params.get(k)) && (k === 'edit' || params.get(k) !== 'combined') ? params.get(k) : 'choice')
}

// Retain both rows on all section links, deep links and browser navigation.
export function ReportLink({ to, ...props }) {
  const { search } = useLocation()
  const [edit, evaluation] = selected(search)
  const params = new URLSearchParams(to)
  if (params.get('section') === 'modality' && new URLSearchParams(search).get('cohort') === 'original') params.set('cohort','original')
  if (edit !== 'choice' && (edit !== 'combined' || params.get('section') === 'modality')) params.set('edit', edit)
  if (evaluation !== 'choice') params.set('eval', evaluation)
  return <Link to={'?' + params} {...props} />
}

export function ModalityTabs({ section, edit, evaluation, combined, original }) {
  const { search } = useLocation()
  const average = [edit, evaluation].includes('average')
  return <div className="rh-modes">
    {['Edit', 'Evaluation'].map((name, i) => <nav key={name} aria-label={name + ' modality'}>
      <strong>{name}</strong>
      {Object.entries(formats).map(([key, title]) => {
        if (key === 'combined' && (i || !combined)) return null
        const target = key === 'combined' ? 'modality' : section
        const params = new URLSearchParams({ section:target, edit, eval:evaluation })
        const question = new URLSearchParams(search).get('question')
        if (target === section && question) params.set('question',question)
        if (original && key !== 'combined') params.set('cohort','original')
        params.set(i ? 'eval' : 'edit', key)
        return <Link key={key} to={'?' + params} title={key === 'combined' ? 'Compare joint edits in Question modality' : undefined} aria-current={key === (i ? evaluation : edit) ? 'page' : undefined}>{title}</Link>
      })}
    </nav>)}
    {section === 'modality' && combined && <p>
      <Link to={'?section=modality&edit='+(edit==='combined'?'choice':edit)+'&eval='+evaluation+(original?'':'&cohort=original')}>
        {original ? 'Compare Combined with the three individual edits' : 'Show the original five-editor comparison'}
      </Link> · Average in the edit row includes only individual formats.
    </p>}
    {average && <p>Equal weight per available {edit === 'average' && evaluation === 'average' ? 'edit × evaluation combination' : 'format'}. Counts show the range across formats. Each peak is selected before averaging.</p>}
    {section === 'propositional' && <p>These questions use fixed truth-value prompts. Only the edit format changes their scores.</p>}
  </div>
}

export async function decodeModalities(payload) {
  const bytes = Uint8Array.from(atob(payload), c => c.charCodeAt(0))
  const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))
  return new Response(stream).json()
}
