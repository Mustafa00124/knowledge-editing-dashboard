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
  const comments = marked.filter(([, mark]) => mark.comment).map(([item, mark]) => {
    const title = state.rules.find((rule) => rule.key === item)?.title || item
    return `${title}: ${mark.comment}`
  })
  return {
    state: status,
    stale: marked.some(([, mark]) => mark.stale),
    at: marked.map(([, mark]) => mark.at).filter(Boolean).sort().at(-1),
    comment: comments.join(' | '),
    ...(reds.length && reds.every(([, mark]) => mark.kind === 'angle') ? { kind: 'angle' } : {}),
  }
}
