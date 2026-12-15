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
  const comments = marked.filter(([, mark]) => mark.comment).map(([item, mark]) => {
    const title = state.rules.find((rule) => rule.key === item)?.title || item
    const prefix = mixed && mark.state === 'red' ? `[${reviewColor(mark)}] ` : ''
    return `${prefix}${title}: ${mark.comment}`
  })
  return {
    state: status,
    stale: marked.some(([, mark]) => mark.stale),
    at: marked.map(([, mark]) => mark.at).filter(Boolean).sort().at(-1),
    comment: comments.join(' | '),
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
