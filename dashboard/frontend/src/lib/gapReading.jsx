// The model audit asks every reasoning question plainly (P) and with hints
// (B: the stored bridge facts given first, R: the rule given first, Both),
// and reads the pattern of passes as a gap reading per question.
export const GAP_READING = {
  known: { label: 'Known', tip: 'The plain question already gets the original answer.' },
  retrieval_gap: { label: 'Retrieval gap', tip: 'Fails plainly, passes with the bridge facts given: the model does not bring them to the question unprompted.' },
  rule_gap: { label: 'Rule gap', tip: 'Fails plainly, passes with the rule given: the model does not apply the rule unprompted.' },
  combination_gap: { label: 'Combination gap', tip: 'Passes only with the bridge and the rule both given.' },
  reasoning_gap: { label: 'Reasoning gap', tip: 'Fails even with every hint given.' },
  taught: { label: 'Taught', tip: 'A fact given in the hint is one the model did not hold, so the hint taught rather than reminded.' },
  unclear: { label: 'Unclear', tip: 'A needed answer was not judged (or is stale since the record changed).' },
}
// Tally columns on the model audit page, in reading order.
export const GAP_ORDER = ['retrieval_gap', 'rule_gap', 'combination_gap', 'reasoning_gap', 'taught']
export const HINT_LEVELS = [
  { key: 'bridge', mark: 'B', name: 'bridge facts given' },
  { key: 'rule', mark: 'R', name: 'rule given' },
  { key: 'both', mark: 'Both', name: 'bridge and rule given' },
]

export function GapBadge({ reading }) {
  const g = GAP_READING[reading]
  if (!g) return null
  return <span className={`gap-badge gap-${reading}`} title={g.tip}>{g.label}</span>
}

// Small pass/fail marks per level: P (plain) then the levels asked.
// `levels` {level: 'green'|'red'|'yellow'}; levels not asked are left out.
export function LevelMarks({ plain, levels }) {
  const cls = (s) => (s === 'green' ? 'is-pass' : s === 'red' ? 'is-fail' : 'is-unclear')
  return (
    <span className="gap-marks">
      {plain != null && <span className={`gap-mark ${cls(plain)}`} title={`Plain question: ${plain === 'green' ? 'pass' : plain === 'red' ? 'fail' : 'unclear'}`}>P</span>}
      {HINT_LEVELS.filter((l) => levels[l.key] != null).map((l) => (
        <span key={l.key} className={`gap-mark ${cls(levels[l.key])}`}
          title={`With the ${l.name}: ${levels[l.key] === 'green' ? 'pass' : levels[l.key] === 'red' ? 'fail' : 'unclear'}`}>{l.mark}</span>
      ))}
    </span>
  )
}
