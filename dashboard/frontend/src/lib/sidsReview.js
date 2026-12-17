import { QUERY_LABEL } from './sidsQueryLabel.js'

const list = new Intl.ListFormat('en')
const formats = { choice: 'multiple choice', open: 'open-ended', yes_no: 'first yes/no version', yes_no2: 'second yes/no version' }

function questionName(base) {
  const [, type, index] = /^(\w+)\[(\w+)\]$/.exec(base) || [null, base]
  if (type === 'cross_lingual') return ({ zh: 'Chinese question', es: 'Spanish question' })[index] || 'Translation in ' + index
  if (type === 'derived') return 'Reasoning question ' + (Number(index) + 1)
  const title = QUERY_LABEL[type] || type.replace(/[-_]/g, ' ')
  return index == null ? title : title + ' ' + (Number(index) + 1)
}

// Only claim all formats when the full list of questions is available.
export function reviewScope(items, keys = [], rules = []) {
  const questions = new Map()
  for (const item of items) {
    const [base, format] = item.split('@')
    if (!questions.has(base)) questions.set(base, new Set())
    questions.get(base).add(format)
  }
  const scopes = new Map()
  for (const [base, selected] of questions) {
    const variants = keys.filter(k => k.startsWith(base + '@'))
    const both = selected.has('yes_no') && selected.has('yes_no2')
    const names = []
    for (const format of selected) {
      if (!format) {
        if (variants.length || selected.size > 1) names.push('main version')
      } else if (both && format === 'yes_no') names.push('both yes/no versions')
      else if (!both || format !== 'yes_no2') names.push(formats[format] || format.replaceAll('_', ' '))
    }
    const scope = variants.length && selected.has(undefined) && selected.size === variants.length + 1
      ? 'all formats' : list.format(names)
    const title = rules.find(rule => rule.key === base)?.title || questionName(base)
    if (!scopes.has(scope)) scopes.set(scope, [])
    scopes.get(scope).push(title)
  }
  return Array.from(scopes, ([scope, titles]) => {
    const title = titles.length > 1 && titles.every(t => t.startsWith('Reasoning question '))
      ? 'Reasoning questions ' + list.format(titles.map(t => t.split(' ').at(-1))) : list.format(titles)
    return scope ? title + ' (' + scope + ')' : title
  }).join(' · ')
}

// Preserve independent dots, including different verdicts on the same text.
export function reviewNotes(flags) {
  const groups = new Map()
  for (const { record, item, marks } of flags) {
    for (const mark of marks) {
      const comment = mark.comment?.trim()
      const key = JSON.stringify([record, mark.reviewer, reviewColor(mark), !!mark.stale, comment || item])
      if (!groups.has(key)) groups.set(key, { record, mark, items: [] })
      groups.get(key).items.push(item)
    }
  }
  return [...groups.values()]
}

// A single overall review, with conservative handling of the older separate
// criteria. Keep their notes and stale indicators visible until re-reviewed.
export function recordReviewItems(state, rid) {
  return [...state.rules.map((rule) => rule.key), ...(state.query_keys?.[rid] || [])]
}

export function reviewMark(state, rid, items, who) {
  const entries = items.map((item) => [item, state.marks[rid]?.[item]?.[who]])
  if (entries.length === 1) return entries[0][1] || null
  const marked = entries.filter(([, mark]) => mark)
  if (!marked.length) return null
  const reds = marked.filter(([, mark]) => mark.state === 'red')
  const status = reds.length ? 'red'
    : marked.length === items.length && marked.every(([, mark]) => mark.state === 'green') ? 'green' : 'yellow'
  const mixed = new Set(reds.map(([, mark]) => reviewColor(mark))).size > 1
  const notes = reviewNotes(marked.filter(([, mark]) => mark.comment)
    .map(([item, mark]) => ({ record: rid, item, marks: [mark] })))
    .map(({ items, mark }) => {
      const label = reviewScope(items, state.query_keys?.[rid], state.rules)
      const prefix = mixed && mark.state === 'red' ? (reviewColor(mark) === 'red' ? 'Fix' : 'Discuss') + ' · ' : ''
      return prefix + label + '\n' + mark.comment.trim()
    })
  return {
    state: status,
    stale: marked.some(([, mark]) => mark.stale),
    at: marked.map(([, mark]) => mark.at).filter(Boolean).sort().at(-1),
    comment: notes.join('\n\n'),
    ...(reds.length && reds.every(([, mark]) => mark.kind === 'angle') ? { kind: 'angle' } : {}),
  }
}

// Preserve the existing API and review files. Untyped legacy flags are problems.
export function reviewColor(mark) {
  if (!mark || mark.state === 'yellow') return 'unreviewed'
  return mark.state === 'red' && mark.kind === 'angle' ? 'orange' : mark.state
}

export const nextReview = {
  unreviewed: { label: 'green', state: 'green' },
  green: { label: 'orange', state: 'red', kind: 'angle' },
  orange: { label: 'red', state: 'red', kind: 'problem' },
  red: { label: 'clear', state: null },
}

// Questions appear under both manual rules. Count each item once, at its
// highest severity across reviewers.
export function reviewSummary(flags) {
  const items = new Map()
  for (const { record, item, marks } of flags) {
    const key = record + '/' + item
    items.set(key, items.get(key) || marks.some(m => reviewColor(m) === 'red'))
  }
  const red = [...items.values()].filter(Boolean).length
  return items.size ? `${red} red · ${items.size - red} orange` : 'no flags'
}
