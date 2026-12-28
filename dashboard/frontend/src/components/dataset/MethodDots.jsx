// One row of method dots under a record or a question on the Datasets page:
// one dot per editing method, split into one segment per model: halves for
// two models (left, right, in the source's model order: Qwen3-4B, SmolLM3-3B
// for the main experiments), thirds or quarters clockwise from the top left.
// A segment is
// green when that model's answer after the edit passes (for unrelated
// questions: kept its own pre-edit answer), red when it fails, yellow when
// the judge was unclear, and grey when the method has no run that edited
// this record on that model. Clicking a dot opens the answers, one tab per
// model.

const PASS = new Set(['pass', 'kept'])
const FAIL = new Set(['original', 'none', 'other', 'changed'])

export function quarterState(dot) {
  if (!dot || !dot.status) return 'na'
  if (PASS.has(dot.status)) return 'pass'
  if (FAIL.has(dot.status)) return 'fail'
  return 'unclear'
}

// Segment paths of a circle of radius r centred at (r, r), in model order:
// halves (left, right), thirds (upper left, upper right, bottom), or quarters.
function segments(r, n) {
  const c = r
  if (n === 2) return [
    `M${c},0 A${r},${r} 0 0,0 ${c},${2 * r} Z`,  // left half
    `M${c},0 A${r},${r} 0 0,1 ${c},${2 * r} Z`,  // right half
  ]
  if (n === 3) {
    const left = `${c - r * Math.sqrt(3) / 2},${c + r / 2}`
    const right = `${c + r * Math.sqrt(3) / 2},${c + r / 2}`
    return [
      `M${c},${c} L${c},0 A${r},${r} 0 0,0 ${left} Z`,
      `M${c},${c} L${right} A${r},${r} 0 0,0 ${c},0 Z`,
      `M${c},${c} L${left} A${r},${r} 0 0,0 ${right} Z`,
    ]
  }
  return [
    `M${c},${c} L${c},0 A${r},${r} 0 0,0 0,${c} Z`,      // top left
    `M${c},${c} L${2 * r},${c} A${r},${r} 0 0,0 ${c},0 Z`, // top right
    `M${c},${c} L${c},${2 * r} A${r},${r} 0 0,0 ${2 * r},${c} Z`, // bottom right
    `M${c},${c} L0,${c} A${r},${r} 0 0,0 ${c},${2 * r} Z`, // bottom left
  ]
}

export function QuarterDot({ byModel, models, size = 12 }) {
  const r = size / 2
  return (
    <svg className="sids-method-dot-svg" width={size} height={size} viewBox={`0 0 ${size} ${size}`} aria-hidden="true">
      {segments(r, models.length).map((d, i) => (
        <path key={i} d={d} className={`sids-mq is-${quarterState(byModel?.[models[i]])}`} />
      ))}
      <circle cx={r} cy={r} r={r - 0.5} className="sids-mq-ring" />
    </svg>
  )
}

const STATUS_TEXT = {
  unscored: 'unscored (no pre-edit answer)',
  green: 'green (gave the expected pre-edit answer)',
  red: 'red (did not give it)',
  yellow: 'not audited (or stale since the record changed, or the judge could not label it)',
}

// The pre-edit audit as one dot ("Original"), like a method dot: a
// segment per edited model, green when the model gave the expected answer before
// editing, red when not, yellow unclear or stale, empty when not asked.
// Clicking opens the audit details with one tab per model.
const AUDIT_AS_DOT = { green: { status: 'pass' }, red: { status: 'none' }, yellow: { status: 'unclear' } }

export function OriginalDot({ statuses, models, modelLabel, onOpen, missing = 'not asked' }) {
  if (!models?.length) return null
  // One segment per edited model, as in the method dots.
  const byModel = Object.fromEntries(models.map((m) => [m, AUDIT_AS_DOT[statuses?.[m]]]))
  const asked = models.filter((m) => statuses?.[m] && statuses[m] !== 'na')
  const title = 'Before editing: ' + models.map((m) => {
    const st = statuses?.[m] || 'na'
    return `${modelLabel(m)} ${st === 'na' ? missing : STATUS_TEXT[st] || st}`
  }).join(', ')
  // Many models (the whole audit): a tally of how many gave the expected
  // answer, tinted by that share, instead of a dot with a segment per model.
  if (models.length > 4) {
    const green = asked.filter((m) => statuses[m] === 'green').length
    const share = asked.length ? green / asked.length : 0
    return (
      <button type="button" className="sids-method-dot sids-audit-tally" disabled={!asked.length}
        title={asked.length ? `${title}. Click for every model's answer.` : title}
        style={{ background: `color-mix(in srgb, var(--good) ${Math.round(8 + 40 * share)}%, transparent)` }}
        onClick={(ev) => { ev.stopPropagation(); onOpen(asked.find((m) => statuses[m] !== 'green') || asked[0]) }}>
        {asked.length ? `${green}/${asked.length} knew it` : 'not asked'}
      </button>
    )
  }
  return (
    <button type="button" className="sids-method-dot" disabled={!asked.length}
      title={asked.length ? `${title}. Click for details.` : title}
      onClick={(ev) => { ev.stopPropagation(); onOpen(asked[0]) }}>
      <QuarterDot byModel={byModel} models={models} />
      <span className="sids-method-name">Original</span>
    </button>
  )
}

const STATE_WORD = { pass: 'passed', fail: 'failed', unclear: 'unclear', na: 'not run' }

export default function MethodDots({ byMethod, methods, models, modelLabel, onOpen }) {
  return (
    <span className="sids-method-dots" role="group" aria-label="Editing methods, after the edit">
      {methods.map((m) => {
        const byModel = byMethod?.[m.key] || {}
        const ran = models.filter((mo) => byModel[mo])
        const description = m.key === 'edit_context' ? 'Unedited model given the edit' : `${m.label} after editing`
        const title = `${description}: ` + models.map((mo) =>
          `${modelLabel(mo)} ${STATE_WORD[quarterState(byModel[mo])]}`).join(', ')
        return (
          <button key={m.key} type="button" className="sids-method-dot" title={ran.length ? `${title}. Click for the answers.` : title}
            disabled={!ran.length} onClick={() => onOpen(m, ran[0] || models[0])}>
            <QuarterDot byModel={byModel} models={models} />
            <span className="sids-method-name">{m.label}</span>
          </button>
        )
      })}
    </span>
  )
}
