import { useEffect, useRef, useState } from 'react'
import {
  BOXES,
  axiomDetails,
  displayAxiom,
  DERIVATION_NAME,
  DERIVABILITY,
  roleAxiom,
  roleTypeOf,
  DETERMINACY,
  EDIT_OPERATIONS,
  EVIDENCE_CLAIMS,
  FICTIONAL,
  INDETERMINATE,
  INFINIGRAM_INDEXES,
  LOGIC,
  SOURCE_KINDS,
  THEORY,
  QUERY_TYPES,
  RELATION_SEMANTICS,
  relationProperties,
  relationPropertyOf,
  TOPICS,
  coordinateSummary,
  displayId,
  worldLabel,
} from '../../lib/sidsDatasetTaxonomy.js'
import { hasChain } from './DerivationModal.jsx'
import { QUERY_LABEL, QUERY_GROUP, QUERY_GROUP_LABEL, PLACEHOLDER_TYPES, queryLabel } from '../../lib/sidsQueryLabel.js'

// Shared pieces of Sid's Dataset's record browser: the topic / operation /
// box tab rows and the record card with its query table. The Datasets page
// (SidsDatasetBrowser) builds on them, passing pre-edit audit dots through
// RecordCard's `dots` prop and post-edit method dots (MethodDots) through
// `methodDots`.

// The browsing layers: topic, then belief revision operation, then knowledge
// form (box).
// Explanations of each layer live in SidsDatasetInfoModal (the "?"), not here.
// Relation semantics and properties are tags, shown on each record.
export const LAYERS = ['topic', 'edit_operation', 'box']

// Whether a record matches the coordinate on every layer above `upTo` (all
// layers when `upTo` is left out).
export function matches(rec, coordinate, upTo) {
  const above = upTo ? LAYERS.slice(0, LAYERS.indexOf(upTo)) : LAYERS
  for (const layer of above) {
    if (rec[layer] !== coordinate[layer]) return false
  }
  return true
}

export function TabRow({ label, values, selected, onSelect, counts }) {
  return (
    <div className="subnav sids-tabrow" aria-label={label}>
      {values.map((v) => (
        <button
          key={v.key}
          type="button"
          aria-pressed={selected === v.key}
          className={`subnav-tab${selected === v.key ? ' active' : ''}`}
          onClick={() => onSelect(v.key)}
        >
          {v.label}{counts ? <span className="sids-tab-count">{counts[v.key] || 0}</span> : null}
        </button>
      ))}
    </div>
  )
}

// Labels (and record order) live in lib/sidsQueryLabel.js; re-exported for older imports.
export { QUERY_LABEL }
const show = (v) => (v == null ? '—' : String(v))

// The Change chip reads in plain words; the description-logic notation stays in its tooltip and the Edit kind modal.
const words = (name) => `"${String(name).replace(/_/g, ' ').trim()}"`
const PROPERTY_WORDS = { Sym: 'symmetric', Asym: 'asymmetric', Trans: 'transitive', Func: 'functional', InvFunc: 'inverse functional', Refl: 'reflexive', Irrefl: 'irreflexive' }
export function plainAxiom(ax) {
  if (ax == null) return '—'
  const s = String(ax).trim()
  let m = /^(Sym|Asym|Trans|Func|InvFunc|Refl|Irrefl)\(([^)]+)\)$/.exec(s)
  if (m) return PROPERTY_WORDS[m[1]]
  m = /^(\w+)\s*≡\s*(\w+)⁻$/.exec(s)
  if (m) return `inverse of ${words(m[2])}`
  m = /^(\w+)\s*∘\s*(\w+)\s*⊑\s*(\w+)$/.exec(s)
  if (m) return `chain gives ${words(m[3])}`
  m = /^(\w+)\s*⊑\s*(\w+)$/.exec(s)
  if (m) return `subsumed by ${words(m[2])}`
  return s.replace(/_/g, ' ')
}
// TBox objects are class names (UnixDescendant) or value words ({forward slash}): spell class names out.
export function plainClass(v) {
  if (v == null) return '—'
  const s = String(v)
  return /^[A-Z][a-z]+[A-Z]/.test(s) ? s.replace(/([a-z])([A-Z])/g, '$1 $2').replace(/([A-Z]+)([A-Z][a-z])/g, '$1 $2').replace(/^(\w)(.*)$/, (_, a, b) => a + b.toLowerCase().replace(/\b(dos|uk|us|wwii)\b/g, (x) => x.toUpperCase())) : s
}

// Each row also gets the model audit's query key (audit_queries.py):
// direct, contextual, paraphrase, cross_lingual[zh], propositional[1], unrelated_near[0], derived[2].
export function queryRows(rec) {
  const q = rec.queries || {}
  const rows = []
  for (const key of Object.keys(QUERY_LABEL)) {
    const items = Array.isArray(q[key]) ? q[key] : q[key] ? [q[key]] : []
    // A related question this record should have but doesn't yet: an empty row keeps its place.
    // Only ABox revision and contraction carry related questions (README, Queries per record type).
    if (PLACEHOLDER_TYPES.includes(key) && items.length < 1 && rec.box === 'abox' && rec.edit_operation !== 'insert') {
      items.forEach((item, i) => rows.push({ key, auditKey: `${key}[${i}]`, ...item }))
      for (let i = items.length; i < 1; i++) rows.push({ key, auditKey: null, placeholder: true })
      continue
    }
    items.forEach((item, i) => {
      const auditKey = key === 'direct' || key === 'functional' || key === 'contextual' || key === 'paraphrase' ? key
        : key === 'cross_lingual' ? `cross_lingual[${item.language}]` : `${key}[${i}]`
      rows.push({ key, auditKey, ...item })
    })
  }
  return rows
}

// Question modalities (the "format" field; datasets/SidsDataset/question_formats.py):
// every question's answer type, and its variants in other modalities. A
// variant's key is the question's key plus "@<format>", numbered from the
// second of one modality on ("derived[2]@yes_no2"), as
// experiments/model_audit/audit_queries.py.
export const FORMAT_LABEL = { open: 'open', choice: 'choice', yes_no: 'yes/no', true_false: 'true/false' }
const FORMAT_TITLE = {
  open: 'Open: a free answer',
  choice: 'Multiple choice: the options are in the question',
  yes_no: 'Yes/no',
  true_false: 'True/false (a statement to judge)',
}

// Every modality a question is written in: its default first, then the
// modalities of its variants (each once).
export function modalitiesOf(row) {
  const out = row.format ? [row.format] : []
  for (const v of row.variants || []) if (v.format && !out.includes(v.format)) out.push(v.format)
  return out
}

export function variantKeys(row) {
  const seen = {}
  return (row.variants || []).map((v) => {
    seen[v.format] = (seen[v.format] || 0) + 1
    return `${row.auditKey}@${v.format}${seen[v.format] > 1 ? seen[v.format] : ''}`
  })
}

// The question modality tag. With `more` (the number of other modalities the
// question is written in) it is a button that opens them (VariantsModal).
function FormatTag({ format, inferred, more, onOpen }) {
  if (!format) return null
  const title = `${FORMAT_TITLE[format] || format}${inferred ? ' (read from the wording: this split is not tagged)' : ''}`
  if (!more) return <span className={`sids-format-tag is-${format}`} title={title}>{FORMAT_LABEL[format] || format}</span>
  return (
    <button type="button" className={`sids-format-tag is-${format} is-clickable`} onClick={onOpen}
      title={`${title}. Also written in ${more} other modalit${more === 1 ? 'y' : 'ies'}: click to see them`}>
      {FORMAT_LABEL[format] || format}<span className="sids-format-more">+{more}</span>
    </button>
  )
}

function AcceptedAnswers({ item }) {
  return (
    <>
      {item.original_accept?.length > 0 && <span className="sids-answer-ref">Also accepted before · {item.original_accept.join(' · ')}</span>}
      {item.new_accept?.length > 0 && <span className="sids-answer-ref">Also accepted after · {item.new_accept.join(' · ')}</span>}
    </>
  )
}

// Every modality a question is written in, in a modal: the default first,
// then its variants, each with its review and method dots.
function VariantsModal({ row, recOperation, label, dots, methodDots, onClose }) {
  useEffect(() => {
    const onKey = (ev) => { if (ev.key === 'Escape') onClose() }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [onClose])
  const keys = variantKeys(row)
  const versions = [{ ...row, key: row.auditKey, isDefault: true }, ...(row.variants || []).map((v, j) => ({ ...v, key: keys[j] }))]
  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="modal sids-variants-modal" onClick={(ev) => ev.stopPropagation()} role="dialog" aria-modal="true"
        aria-label={`${label}: every question modality`}>
        <div className="modal-header">
          <div className="modal-title-group"><h2>{label}: every question modality</h2></div>
          <button type="button" className="btn-plain" onClick={onClose} aria-label="Close">✕</button>
        </div>
        <div className="modal-body">
          <table className="sids-query-table sids-variants-table">
            <thead><tr><th>Modality</th><th>Question</th><th>Answer</th></tr></thead>
            <tbody>
              {versions.map((v) => (
                <tr key={v.key}>
                  <td>
                    <span className={`sids-format-tag is-${v.format}`} title={FORMAT_TITLE[v.format] || v.format}>{FORMAT_LABEL[v.format] || v.format}</span>
                    {v.isDefault && <span className="sids-variant-default">default</span>}
                    {dots?.(v.key, v.prompt)}
                    <DotBox methods={methodDots?.(v.key)} />
                  </td>
                  <td>
                    {row.key === 'functional' && v.format === 'choice'
                      ? <span style={{ whiteSpace: 'pre-line' }}>{v.prompt}</span>
                      : v.prompt}
                    {row.key !== 'functional' && v.options?.length > 0 && <span className="sids-variant-options">options: {v.options.join(' · ')}</span>}
                    {v.polarity && recOperation !== 'insert' && v.reference == null && <span className="sids-variant-options">asks about the {v.polarity === 'new' ? 'new' : 'old'} value</span>}
                  </td>
                  <td className="sids-answer">{v.reference != null ? (
                    <><em>model's own pre-edit answer</em><span className="sids-answer-ref">ref: {v.reference}</span></>
                  ) : <><span className="sids-old">{show(v.original_answer)}</span> → {row.world_answers && v.new_answer == null ? (
                    <span className="sids-world-answers">
                      {Object.entries(row.world_answers).map(([id, value]) => (
                        <span key={id}><span className="sids-world-id">{worldLabel(id)}</span> <span className="sids-new">{show(value.answer)}</span></span>
                      ))}
                    </span>
                  ) : <span className="sids-new">{show(v.new_answer)}</span>}
                    <AcceptedAnswers item={v} />
                  </>}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}

// Short model names for the dot tooltips and modals.
export const MODEL_LABEL = {
  'qwen3-4b': 'Qwen3-4B', 'qwen3-4b-instruct-2507': 'Qwen3-4B-Instruct', 'olmo-3-7b-instruct': 'Olmo-3-7B-Instruct',
  'llama-3.1-8b-instruct': 'Llama-3.1-8B-Instruct', 'mistral-7b-instruct-v0.1': 'Mistral-7B-Instruct',
  'qwen3-4b-base': 'Qwen3-4B-Base', 'olmo-3-7b-base': 'Olmo-3-7B-Base', 'llama-3.1-8b': 'Llama-3.1-8B',
  'mistral-7b-v0.1': 'Mistral-7B', 'smollm3-3b-base': 'SmolLM3-3B-Base', 'smollm3-3b': 'SmolLM3-3B',
  'map-neo-7b': 'MAP-Neo-7B', 'map-neo-7b-instruct': 'MAP-Neo-7B-Instruct',
}
export const modelLabel = (m) => MODEL_LABEL[m] || m

// Formal check of the description-logic reasoning (reason.py with HermiT):
// a small mark per derived query and per record. Pass, fail, or not checked
// (needs arithmetic or dates, which the reasoner can't express).
// Which checker verified a derived query: HermiT for description logic (DL),
// Z3 for first-order logic with arithmetic or dates (FOL).
const CHECKER_LABEL = { hermit: 'DL', z3: 'FOL' }
const CHECKER_NAME = { hermit: 'HermiT, description logic', z3: 'Z3, first-order logic' }
const FORMAL_TEXT = {
  pass: 'Formally verified: the answers follow in every world they should',
  fail: 'Fails the formal check',
  not_checked: 'Not formally checked',
  stale: 'Out of date: the record, its encoding or the relation catalogue changed since the last check. Rerun verification',
}
// What each formal check means (reason.py and fol_check.py).
const CHECK_NAME = {
  p1: 'Premise 1', p2: 'Premise 2', rule: 'Rule',
  pre: 'Before the edit: the original answer follows',
  post_determinate: 'After the edit: the new answer follows',
  post_worlds: 'After the edit, in each world: its answer follows',
  differ: 'The answers before and after differ',
  consistent: 'Consistent before and after the edit',
  missing_worlds: 'Every minimal repair is one of the worlds',
  derived_edit: 'The premises entail the original fact',
  encoding: 'The encoding matches the record',
  not_checked: 'Not checked',
  error: 'Checker error',
}

// "check: status (detail)" -> {check, status, detail}
function parseLine(line) {
  const m = /^([a-z0-9_]+): ([a-z_]+)(?: \((.*)\))?$/s.exec(line || '')
  return m ? { check: m[1], status: m[2], detail: m[3] || '' } : { check: '', status: '', detail: line }
}

// The justification check (justify.py): the minimal sets of axioms the
// reasoner needs for the answer, and whether each has the labelled shape.
const SHAPE_VERDICT = {
  confirmed: 'Confirmed: every minimal set of axioms behind the answer uses this kind of step',
  mixed: 'Mixed: some minimal sets use this kind of step, others reach the answer another way',
  other_shape: 'Other shape: the answer follows through a different kind of step',
  not_checked: 'Not checked',
  skipped: 'Skipped: premise-revision questions are checked by the worlds above',
}
const ROLE_LABEL = {
  edit: 'edit', bridge: 'stored fact', concept: 'concept axiom', rbox: 'role axiom', bg: 'background',
  presupposition: 'presupposition', store: 'stored fact', given: 'given', typing: 'class membership', unlisted: 'other fact',
}

function JustificationBlock({ just }) {
  if (!just) return null
  const v = just.verdict
  return (
    <div className="sids-justification">
      <h3>Which reasoning the answer uses</h3>
      <p>
        <span className={`sids-query-type sids-q-${['equivalence', 'inheritance', 'existential', 'universal'].includes(just.label) ? 'concept' : ['joint', 'conditional', 'forward'].includes(just.label) ? 'premise' : 'relational'}`}>{DERIVATION_NAME[just.label] || just.label}</span>{' '}
        <span className={`sids-formal-mark is-${v === 'confirmed' ? 'pass' : v === 'mixed' || v === 'other_shape' ? 'fail' : 'not_checked'}`}>
          {v === 'confirmed' ? '✓ ' : v === 'mixed' || v === 'other_shape' ? '! ' : ''}{(v || '').replace('_', ' ')}
        </span>{' '}
        {SHAPE_VERDICT[v] || ''}{just.why ? ` (${just.why})` : ''}
        {just.phase && just.phase !== 'post' ? ` Checked on the answer before the edit, ${just.phase.replace(/^pre ?/, '').replace(/[()]/g, '') || 'pre'}.` : ''}
        {just.capped ? ' Only the first few minimal sets were searched.' : ''}
      </p>
      {just.sets?.length > 0 && (
        <table className="sids-evidence-table">
          <thead><tr><th>Set</th><th>Role</th><th>Axiom or fact</th></tr></thead>
          <tbody>
            {just.sets.flatMap((set, si) => set.items.map((it, ii) => (
              <tr key={`${si}-${ii}`}>
                {ii === 0 && (
                  <th scope="row" rowSpan={set.items.length}>
                    {si + 1}{set.world && set.world !== '*' ? ` (${set.world})` : ''}
                    {set.shapes?.length ? <><br /><small>{set.shapes.join(' + ')}</small></> : null}
                  </th>
                )}
                <td>{ROLE_LABEL[it.role] || it.role}</td>
                <td><code>{(it.axiom || '').replace(/^[a-z0-9_]+: /, '')}</code></td>
              </tr>
            )))}
          </tbody>
        </table>
      )}
    </div>
  )
}

function FormalModal({ head, lines, just, onClose }) {
  useEffect(() => {
    const onKey = (ev) => { if (ev.key === 'Escape') onClose() }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [onClose])
  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="modal sids-evidence-modal" onClick={(ev) => ev.stopPropagation()} role="dialog" aria-modal="true" aria-label="Formal check">
        <div className="modal-header">
          <div className="modal-title-group"><h2>Formal check</h2></div>
          <button type="button" className="btn-plain" onClick={onClose} aria-label="Close">✕</button>
        </div>
        <div className="modal-body">
          <p className="sids-evidence-fact">{head}</p>
          <table className="sids-evidence-table">
            <thead><tr><th>Check</th><th>Result</th><th>Why</th></tr></thead>
            <tbody>
              {lines.map((line, i) => {
                const c = parseLine(line)
                return (
                  <tr key={i} className={c.status === 'fail' ? 'is-fail' : ''}>
                    <th scope="row">{CHECK_NAME[c.check] || c.check || DASH}</th>
                    <td><span className={`sids-formal-mark is-${c.status}`}>{c.status === 'pass' ? '✓ pass' : c.status === 'fail' ? '✗ fail' : c.status.replace('_', ' ') || DASH}</span></td>
                    <td>{c.detail || DASH}</td>
                  </tr>
                )
              })}
            </tbody>
          </table>
          <JustificationBlock just={just} />
        </div>
      </div>
    </div>
  )
}

export function FormalMark({ status, lines, checker, theory, just }) {
  const [open, setOpen] = useState(false)
  if (!status) return null
  const mark = status === 'pass' ? '✓' : status === 'fail' ? '✗' : '–'
  // A stale result is shown, not hidden, so a missing check never looks like a missing tag.
  const label = `${CHECKER_LABEL[checker] || 'logic'}${status === 'stale' ? ' · stale' : ''}`
  const head = `${FORMAL_TEXT[status] || status}${CHECKER_NAME[checker] ? ` (${CHECKER_NAME[checker]}${theory ? `, ${theory}` : ''})` : ''}`
  if (!lines?.length) return <span className={`sids-formal-mark is-${status}`} title={head}>{mark} {label}</span>
  return (
    <>
      <button type="button" className={`sids-formal-mark sids-formal-button is-${status}`} title={`${head}. Click for each check.`}
        onClick={(ev) => { ev.stopPropagation(); setOpen(true) }}>{mark} {label}</button>
      {open && <FormalModal head={head} lines={lines} just={just} onClose={() => setOpen(false)} />}
    </>
  )
}

// "geography-replace-0002" -> "Geography 2". The operation is already the
// selected tab, so the label keeps only topic and number.
export function recordLabel(id) {
  const m = /^([a-z_]+)-[a-z_]+-0*(\d+)$/i.exec(id || '')
  if (!m) return id
  const topic = TOPICS.find((t) => t.key === m[1])?.label || m[1].replace(/_/g, ' ')
  return `${topic.charAt(0).toUpperCase()}${topic.slice(1)} ${m[2]}`
}

// Shown label for a stored key ("very_likely" -> "Very likely").
const labelOf = (list, key) => list.find((x) => x.key === key)?.label ?? String(key).replace(/_/g, ' ')
// Query type -> the metric it feeds, which picks the pill colour.
// Pill colour per question type (index.css, .sids-q-*), grouped by what the
// type measures: edit (blues), invariance (cyan, teal, green), logical
// entailment (purple; reasoning by family: concept amber, relational orange,
// premise rose), locality (greys). Fixed here, not derived from metric names.
const PILL_CLASS = {
  direct: 'direct', functional: 'functional', contextual: 'contextual', paraphrase: 'paraphrase',
  cross_lingual: 'crosslingual', propositional: 'propositional', related: 'relational',
  unrelated_near: 'near', unrelated_far: 'far',
}
const REASONING_CLASS = { conceptual: 'concept', relational: 'relational', premise: 'premise' }
const pillClass = (r) => `sids-q-${r.key === 'derived' ? (REASONING_CLASS[r.inference] || 'relational') : (PILL_CLASS[r.key] || 'other')}`

// One property under the statement: a small caption over its value, tinted
// by kind (change, relation, derivability, ...).
function Chip({ kind, label, children, title }) {
  return (
    <span className={`sids-chip sids-chip-${kind}`} title={title}>
      {label && <span className="sids-chip-label">{label}</span>}
      <span className="sids-chip-value">{children}</span>
    </span>
  )
}

// The evidence behind one fact (README, Evidence): why we rate it stored or
// derived, with the corpus counts, quotes and searches that back it.
function EvidenceModal({ fact, entry, onClose }) {
  useEffect(() => {
    const onKey = (ev) => { if (ev.key === 'Escape') onClose() }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [onClose])
  const claim = EVIDENCE_CLAIMS.find((c) => c.key === entry.claim)
  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="modal sids-evidence-modal" onClick={(ev) => ev.stopPropagation()} role="dialog" aria-modal="true" aria-label="Evidence">
        <div className="modal-header">
          <div className="modal-title-group">
            <h2>Why {claim ? claim.label.toLowerCase() : entry.claim}?</h2>
            <span className={`sids-evidence-claim is-${entry.claim}`}>{claim?.label || entry.claim}</span>
          </div>
          <button type="button" className="btn-plain" onClick={onClose} aria-label="Close">✕</button>
        </div>
        <div className="modal-body">
          <p className="sids-evidence-fact">{fact}</p>
          {entry.why && (
            <div className="sids-evidence-why">
              <span className="sids-evidence-why-label">Why</span>
              <p>{entry.why}</p>
            </div>
          )}
          <EvidenceTable sources={entry.sources || []} />
        </div>
      </div>
    </div>
  )
}

// Every kind of evidence in a fixed order, one row per source; a kind with
// nothing behind it shows a dash, so a missing source is visible at a glance.
// Notes are kept as the row's tooltip.
const DASH = '\u2013'
const EVIDENCE_ROWS = [
  ['Dolma count', (s) => s.kind === 'infini-gram' && (!s.index || s.index === 'v4_dolma-v1_7_llama')],
  ['RedPajama count', (s) => s.kind === 'infini-gram' && s.index === 'v4_rpj_llama_s4'],
  ['Wikipedia', (s) => s.kind === 'wikipedia'],
  ['Other web', (s) => s.kind === 'web'],
  ['Search', (s) => s.kind === 'search'],
]

function sourceCells(src) {
  if (src.kind === 'infini-gram') return [<q key="q">{src.query}</q>, <strong key="c">{Number(src.count).toLocaleString()}</strong>]
  if (src.kind === 'search') return [<q key="q">{src.query}</q>, src.engine || DASH]
  const page = decodeURIComponent(String(src.url || '').replace(/^https?:\/\/(www\.)?/, '').replace(/^en\.wikipedia\.org\/wiki\//, '').replace(/_/g, ' '))
  return [<a key="a" href={src.url} target="_blank" rel="noreferrer">{page || DASH}</a>, src.quote ? <q key="q">{src.quote}</q> : DASH]
}

function EvidenceTable({ sources }) {
  return (
    <table className="sids-evidence-table">
      <thead><tr><th>Source</th><th>Phrase or page</th><th>Result</th></tr></thead>
      <tbody>
        {EVIDENCE_ROWS.map(([label, test]) => {
          const rows = sources.filter(test)
          if (!rows.length) return <tr key={label} className="is-empty"><th scope="row">{label}</th><td>{DASH}</td><td>{DASH}</td></tr>
          return rows.map((src, i) => {
            const [what, result] = sourceCells(src)
            return (
              <tr key={label + i} title={src.note || undefined}>
                {i === 0 && <th scope="row" rowSpan={rows.length}>{label}</th>}
                <td>{what}</td><td>{result}</td>
              </tr>
            )
          })
        })}
      </tbody>
    </table>
  )
}

// The Derivability chip (stored or derived); the whole chip opens the
// evidence behind the rating when the record has some.
function DerivabilityChip({ label, fact, evidence, title = 'Derivability' }) {
  const [open, setOpen] = useState(false)
  const entry = evidence?.[fact]
  if (!entry) return <Chip kind="derivability" label={title}>{label}</Chip>
  return (
    <>
      <button type="button" className="sids-chip sids-chip-derivability sids-chip-button"
        title="Show the evidence for this rating" onClick={(ev) => { ev.stopPropagation(); setOpen(true) }}>
        <span className="sids-chip-label">{title}</span>
        <span className="sids-chip-value">{label}</span>
      </button>
      {open && <EvidenceModal fact={fact} entry={entry} onClose={() => setOpen(false)} />}
    </>
  )
}

// The Edit kind chip, on every record: what the edit is in description-logic
// terms. ABox: a concept assertion C(a) (the class, whose CONCEPTS.md axioms
// give the reasoning questions) or a role assertion R(a, b) (the role and its
// RELATIONS.md axioms, clickable). TBox and RBox show each formula separately.
function EditKindChip({ rec, e, properties, info }) {
  const [open, setOpen] = useState(false)
  const concept = rec.box === 'abox' && rec.assertion === 'concept'
  const label = rec.box === 'abox' ? (concept ? 'Concept assertion' : 'Role assertion') : rec.box === 'tbox' ? 'Concept axiom' : 'Role axiom'
  return (
    <>
      <button type="button" className="sids-chip sids-chip-relation sids-chip-button" title="Show the edit and its logical mechanism"
        onClick={(ev) => { ev.stopPropagation(); setOpen(true) }}>
        <span className="sids-chip-label">Edit kind</span>
        <span className="sids-chip-value">{label}</span>
      </button>
      {open && (rec.box === 'abox' && !concept
        ? <RoleModal role={rec.relation} tags={properties} info={info} onClose={() => setOpen(false)}
            intro={<><strong>Axiom</strong> Role assertion · <strong>Logical mechanism</strong> <code>R(a, b)</code></>} />
        : <EditKindModal rec={rec} e={e} label={label} concept={concept} onClose={() => setOpen(false)} />)}
    </>
  )
}

function EditKindModal({ rec, e, label, concept, onClose }) {
  useEffect(() => {
    const onKey = (ev) => { if (ev.key === 'Escape') onClose() }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [onClose])
  const groups = concept
    ? [[['Axiom', 'Concept assertion'], ['Logical mechanism', <code>C(a)</code>],
        ['Class', e.object || DASH], ['Subject', e.subject || DASH]]]
    : axiomDetails(rec.box, e.axiom).map(({ kind, pattern, constructors, formula }) => [
        ['Axiom', kind],
        ...(pattern ? [['Pattern', pattern]] : []),
        ...(constructors?.length ? [[constructors.length === 1 ? 'Constructor' : 'Constructors', constructors.join(', ')]] : []),
        ['Logical mechanism', <code>{formula}</code>],
      ])
  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="modal sids-evidence-modal" onClick={(ev) => ev.stopPropagation()} role="dialog" aria-modal="true" aria-label="Edit kind">
        <div className="modal-header">
          <div className="modal-title-group">
            <h2>{label}</h2>
            <span className="sids-info-tag">{rec.box.toUpperCase()}</span>
          </div>
          <button type="button" className="btn-plain" onClick={onClose} aria-label="Close">✕</button>
        </div>
        <div className="modal-body">
          {groups.map((rows, index) => (
            <table key={index} className="sids-evidence-table">
              {groups.length > 1 && <caption>Axiom {index + 1}</caption>}
              <tbody>{rows.map(([k, v]) => <tr key={k}><th scope="row">{k}</th><td>{v}</td></tr>)}</tbody>
            </table>
          ))}
        </div>
      </div>
    </div>
  )
}

// The role and its axioms (from the Edit kind chip of a role assertion): per axiom its DL name,
// our original tag, the notation and the axiom written out for this role.
function RoleModal({ role, tags, info, onClose, intro }) {
  useEffect(() => {
    const onKey = (ev) => { if (ev.key === 'Escape') onClose() }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [onClose])
  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="modal sids-evidence-modal" onClick={(ev) => ev.stopPropagation()} role="dialog" aria-modal="true" aria-label="Role">
        <div className="modal-header">
          <div className="modal-title-group">
            <h2><code>{role}</code></h2>
            <span className="sids-info-tag">role</span>
          </div>
          <button type="button" className="btn-plain" onClick={onClose} aria-label="Close">✕</button>
        </div>
        <div className="modal-body">
          {intro && <p className="sids-evidence-fact">{intro}</p>}
          {info?.reads && <p className="sids-evidence-fact">Reads as: {info.reads}</p>}
          <table className="sids-evidence-table">
            <thead><tr><th>Role type (DL)</th><th>In plain words</th><th>Notation</th><th>Logical mechanism</th></tr></thead>
            <tbody>
              {tags.length ? tags.map((tag) => {
                const t = roleTypeOf(tag)
                return (
                  <tr key={tag}>
                    <th scope="row">{t?.name || DASH}</th>
                    <td>{t ? <><strong>{t.common}</strong>: {t.meaning}</> : DASH}</td>
                    <td><code>{t?.notation || DASH}</code></td>
                    <td><code>{roleAxiom(role, tag)}</code></td>
                  </tr>
                )
              }) : <tr className="is-empty"><th scope="row">{DASH}</th><td>{DASH}</td><td>{DASH}</td><td>{DASH}</td></tr>}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}

// A "?" beside a fact that opens its evidence; nothing when the record has none.
function EvidenceButton({ fact, evidence }) {
  const [open, setOpen] = useState(false)
  const entry = evidence?.[fact]
  if (!entry) return null
  return (
    <>
      <button type="button" className="sids-evidence-btn" title="Why we rate this fact stored or derived"
        onClick={(ev) => { ev.stopPropagation(); setOpen(true) }}>?</button>
      {open && <EvidenceModal fact={fact} entry={entry} onClose={() => setOpen(false)} />}
    </>
  )
}

const DETERMINACY_LABEL = Object.fromEntries(DETERMINACY.map((d) => [d.key, d.label]))
const LOGIC_LABEL = Object.fromEntries([...LOGIC, ...THEORY].map((l) => [l.key, l.label]))

// One record: header (badge, original fact, dots for 'fact'), tags, and when
// opened its details and query table. `dots(key)` renders the status dots for
// 'fact' (the header) or a query's audit key (direct, derived[2], ...);
// `footer` goes under the table. Without `onChain` the derivation buttons are
// left out. `review` (the Datasets page's review dots per manual rule) shows
// under the tags whether or not the card is open.
// The model dots (audit, before the edit) and method dots (after the edit)
// on one line in a dotted box, the same size; the logic tick stays by the label.
export function DotBox({ models, methods }) {
  if (!models && !methods) return null
  return <div className="sids-dot-box">{models}{methods}</div>
}

function CaveatTag({ note, question, statement }) {
  const dialog = useRef(null)
  return (
    <>
      <button type="button" className={question ? 'sids-det-flag is-caveat' : 'sids-chip-caveat'}
        aria-haspopup="dialog" onClick={() => dialog.current.showModal()}>Caveat</button>
      <dialog ref={dialog} className="sids-caveat-dialog" aria-label={question ? 'Question caveat' : 'Record caveat'}
        onClick={(event) => { if (event.target === event.currentTarget) dialog.current.close() }}>
        <div className="modal">
          <div className="modal-header">
            <div className="modal-title-group"><h2>{question ? 'Question caveat' : 'Record caveat'}</h2></div>
            <button type="button" className="btn-plain" onClick={() => dialog.current.close()} aria-label="Close">✕</button>
          </div>
          <div className="modal-body">
            <strong>{question?.prompt || statement}</strong>
            {question?.new_answer != null && <div>Expected answer <span className="sids-new">{show(question.new_answer)}</span></div>}
            {note.split(/\n\n+/).map((paragraph, index) => <div key={index}>{paragraph}</div>)}
          </div>
        </div>
      </dialog>
    </>
  )
}

export default function RecordCard({ rec, relations, onChain, dots, modelDots, methodDots, formal, footer, review }) {
  const [open, setOpen] = useState(false)
  // The question whose every modality is open in VariantsModal (clicking its modality tag).
  const [variantsOf, setVariantsOf] = useState(null)
  const e = rec.edit || {}
  const chains = onChain && hasChain(rec)
  // Relation tag group: name and semantics from the record, properties from
  // RELATIONS.md (sent by the backend with the records).
  const properties = relationProperties(relations, rec.relation)
  const edited = e.original || e.statement
  const details = [
    // The header reads the original fact; the full edited sentence is here.
    ['Edit', e.old_object == null ? null : e.statement],
    ['Logical mechanism', e.axiom && <code>{axiomDetails(rec.box, e.axiom).map(a => a.formula).join('; ')}</code>],
    ['Scope', e.scope],
    ['Premises', e.premises?.length > 0 && (
      <>
        <ul className="sids-fact-list">
          {e.premises.map((p) => <li key={p}>{p} <EvidenceButton fact={p} evidence={rec.evidence} /></li>)}
        </ul>
        {chains && (
          <button type="button" className="btn-plain-small sids-chain-btn" onClick={() => onChain(rec, { kind: 'premises' })}>
            Show derivation
          </button>
        )}
      </>
    )],
  ].filter(([, v]) => v)
  return (
    <div className={`sids-record${open ? ' open' : ''}`}>
      <div className="sids-record-headrow">
        <button type="button" className="sids-record-head" aria-expanded={open} onClick={() => setOpen((o) => !o)}>
          <span className="sids-record-caret">{open ? '▾' : '▸'}</span>
          <span className="sids-record-badge" title={displayId(rec.id)}>{recordLabel(rec.id)}</span>
          {/* The original fact; the Change chip shows what the edit makes of it. Insert has no original. */}
          <span className="sids-record-statement">{e.original || e.statement}</span>
        </button>
        {/* Status dots for the whole fact, outside the toggle button since each dot is a button of its own. */}
        <FormalMark status={formal?.stale ? 'stale' : formal?.status === 'pass' || formal?.status === 'fail' ? formal.status : null}
          lines={Object.entries(formal?.record_checks || {}).map(([k, v]) => `${k}: ${v.status}${v.detail ? ` (${v.detail})` : ''}`)} />
      </div>
      <div className="sids-record-meta">
        {/* Tag order: change, relation, derivability. Determinacy is shown on each derived query. */}
        {rec.edit_operation === 'delete' ? (
          // A contraction removes the fact and adds nothing: old -> unknown.
          <Chip kind="change" label="Change">
            <span className="sids-old">{e.original || e.statement}</span> → <span className="sids-new" title="Contraction: the fact is removed and nothing replaces it; questions through it expect 'I don't know'">unknown</span>
          </Chip>
        ) : e.old_object != null ? (
          // RBox: the role property in words (symmetric, inverse of ...); TBox: class names spelled out.
          // The notation itself is in the tooltip and in the Edit kind modal.
          <Chip kind="change" label="Change">
            <span title={`${displayAxiom(show(e.old_object))} → ${displayAxiom(show(e.object))}`}>
              <span className="sids-old">{rec.box === 'rbox' ? plainAxiom(e.old_object) : rec.box === 'tbox' ? plainClass(e.old_object) : show(e.old_object)}</span>
              {' → '}
              <span className="sids-new">{rec.box === 'rbox' ? plainAxiom(e.object) : rec.box === 'tbox' ? plainClass(e.object) : show(e.object)}</span>
            </span>
          </Chip>
        ) : e.original ? (
          // TBox and RBox edits change a rule, not one object: original rule -> edited rule.
          <Chip kind="change" label="Change">
            <span className="sids-old">{e.original}</span> → <span className="sids-new">{e.statement}</span>
          </Chip>
        ) : null}
        {/* RBox edits change the role's own axioms, so the chip would only repeat the Change chip. */}
        <EditKindChip rec={rec} e={e} properties={properties} info={relations?.[rec.relation]} />
        {rec.derivability != null && (
          rec.revision === 'base' || rec.revision === 'set' ? (
            <DerivabilityChip title="Revision" label={rec.revision === 'base' ? 'Belief base revision' : 'Belief set revision'} fact={edited} evidence={rec.evidence} />
          ) : (
            <DerivabilityChip label={labelOf(DERIVABILITY, rec.derivability)} fact={edited} evidence={rec.evidence} />
          )
        )}
        {rec.definitional_conflict && (
          <Chip kind="revision" label="Definitional conflict" title={{
            definition: 'The edit challenges a defining feature of the relation.',
            wording: 'A question can invoke a different sense of the edited relation.',
            context: 'The tension depends on additional background assumptions.',
          }[rec.definitional_conflict]}>{rec.definitional_conflict}</Chip>
        )}
        {rec.contentious && <CaveatTag note={rec.contentious} statement={e.statement || edited} />}
        {e.fixture && <Chip kind="fixture">Fixture</Chip>}
        {rec.fictional ? (
          <Chip kind="reality" label="Made up">
            <span title={FICTIONAL.find((f) => f.key === rec.fictional)?.description}>{labelOf(FICTIONAL, rec.fictional)}</span>
          </Chip>
        ) : rec.reality && <Chip kind="reality" label="Reality">{rec.reality === 'fictional' ? 'Fictional' : 'Real'}</Chip>}
      </div>
      {/* The fact's model (before the edit) and method (after) dots, boxed on one line below the tags. */}
      <DotBox models={modelDots?.('fact')} methods={methodDots?.('direct')} />
      {review}
      {open && (
        <div className="sids-record-body">
          {details.length > 0 && (
            <dl className="sids-record-details">
              {details.map(([k, v]) => (
                <div key={k}><dt>{k}</dt><dd>{v}</dd></div>
              ))}
            </dl>
          )}
          <div className="table-wrap">
            <table className="sids-query-table">
              <thead><tr><th>Query</th><th>Prompt</th><th>Answer</th><th>Derivation</th></tr></thead>
              <tbody>
                {queryRows(rec).flatMap((r, i, all) => [
                  // A small heading row wherever the question group changes.
                  (i === 0 || QUERY_GROUP[all[i - 1].key] !== QUERY_GROUP[r.key]) && QUERY_GROUP_LABEL[QUERY_GROUP[r.key]] && (
                    <tr key={`group-${i}`} className="sids-query-group">
                      <th colSpan={4} scope="rowgroup">
                        {QUERY_GROUP_LABEL[QUERY_GROUP[r.key]].label}
                        <span className="sids-query-group-note">{QUERY_GROUP_LABEL[QUERY_GROUP[r.key]].note}</span>
                      </th>
                    </tr>
                  ),
                  r.placeholder ? (
                  <tr key={i} className="sids-query-placeholder">
                    <td><span className={`sids-query-type ${pillClass(r)}`}
                      title="Planned question type (REFINEMENTS.md section 6): not written for this record yet">{queryLabel(r.key, r)}</span></td>
                    <td colSpan={3}><em>not written yet</em></td>
                  </tr>
                ) : (
                <tr key={i}>
                    <td>
                      <span className={`sids-query-type ${pillClass(r)}`}
                        title={r.key === 'propositional' ? 'Truth-functional: checked by truth table (validate.py)' : undefined}>
                        {queryLabel(r.key, r)}
                      </span>
                      <FormatTag format={r.format} inferred={r.format_inferred} more={r.placeholder ? 0 : r.variants?.length}
                        onOpen={() => setVariantsOf(r)} />
                      {dots?.(r.auditKey, r.prompt)}
                      {(r.key === 'derived' || r.key === 'related') && (() => {
                        // The checkers list related questions after the derived ones (owl/dlsyntax.load_record).
                        const nd = (rec.queries?.derived || []).length
                        const i = Number(r.auditKey.slice(r.auditKey.indexOf('[') + 1, -1))
                        const pos = r.key === 'derived' ? i : nd + i
                        const f = formal?.queries?.[String(pos)]
                        return <FormalMark status={f?.stale ? 'stale' : f?.status} lines={f?.lines} checker={f?.checker} theory={f?.theory} just={f?.justification} />
                      })()}
                      <DotBox models={modelDots?.(r.auditKey)} methods={methodDots?.(r.auditKey)} />
                    </td>
                    <td>{r.key === 'contextual' && r.context && r.prompt?.startsWith(r.context) ? (
                      <><em title={`Distracting context (${(r.context_kind || '').replace('_', ' ')})`}>{r.context}</em>{r.prompt.slice(r.context.length)}</>
                    ) : r.prompt}{r.fact && (r.key === 'related' || r.key === 'derived') && (
                      <> <EvidenceButton fact={r.fact} evidence={rec.evidence} /></>
                    )}</td>
                    <td className="sids-answer">
                      {r.key.startsWith('unrelated') ? (
                        <><em>model's own pre-edit answer</em>{r.reference && <span className="sids-answer-ref">ref: {r.reference}</span>}</>
                      ) : r.world_answers ? (
                        <>
                          <span className="sids-old">{show(r.original_answer)}</span> →
                          <span className="sids-world-answers">
                            {(rec.worlds || []).map((w) => (
                              <span key={w.id} title={w.summary}>
                                <span className="sids-world-id">{worldLabel(w.id)}</span> <span className="sids-new">{r.world_answers[w.id]?.answer ?? (rec.edit_operation === 'delete' ? 'does not know' : '—')}</span>
                              </span>
                            ))}
                          </span>
                        </>
                      ) : (
                        <>
                          <span className="sids-old">{show(r.original_answer)}</span> → <span className="sids-new">{show(r.new_answer)}</span>
                          <AcceptedAnswers item={r} />
                        </>
                      )}
                    </td>
                    <td className="sids-derivation">
                      {(r.determinacy || r.logic || r.contentious) && (
                        <span className="sids-tags">
                          {r.determinacy && (
                            <span className={`sids-det is-${INDETERMINATE.includes(r.determinacy) ? 'open' : 'closed'}`} title={r.determinacy_why || ''}>
                              {DETERMINACY_LABEL[r.determinacy] || r.determinacy}
                            </span>
                          )}
                          {r.contentious && <CaveatTag note={r.contentious} question={r} />}
                          {r.premise_route && <span className="sids-det-flag" title="Reaches the edited fact along its premises: only an inconsistent model gives the old answer">premise route</span>}
                          {r.logic && <span className="sids-det-flag" title="The weakest logic the inference needs">{LOGIC_LABEL[r.logic] || r.logic}</span>}
                          {r.theory && <span className="sids-det-flag" title="A theory the inference uses on top of first-order logic">{LOGIC_LABEL[r.theory] || r.theory}</span>}
                        </span>
                      )}
                      {r.bridge?.length > 0 && (
                        <span className="sids-bridge">
                          bridge: {r.bridge.map((b) => <span key={b}>{b} <EvidenceButton fact={b} evidence={rec.evidence} /></span>)}
                        </span>
                      )}
                      {r.revision_facts?.length > 0 && (
                        <span className="sids-bridge" title="Facts that settle which belief gives way, not combined into the answer (not counted in hops)">
                          revision: {r.revision_facts.map((b) => <span key={b}>{b} <EvidenceButton fact={b} evidence={rec.evidence} /></span>)}
                        </span>
                      )}
                      {r.alt_derivations?.length > 0 && (
                        <span className="sids-bridge" title="Other valid routes to the same answer">also: {r.alt_derivations.map(d => DERIVATION_NAME[d] || d).join(', ')}</span>
                      )}
                      {r.key === 'propositional' && r.side_fact && (
                        <span className="sids-bridge">side fact: <span>{r.side_fact}</span></span>
                      )}
                      {chains && (r.key === 'derived' || (r.key === 'propositional' && r.chain?.length > 0)) && (
                        <button type="button" className="btn-plain-small sids-chain-btn" onClick={() => onChain(rec, { kind: 'query', query: r })}>
                          Chain
                        </button>
                      )}
                    </td>
                  </tr>
                ),
                ])}
              </tbody>
            </table>
          </div>
          {footer}
        </div>
      )}
      {variantsOf && (
        <VariantsModal row={variantsOf} recOperation={rec.edit_operation} label={queryLabel(variantsOf.key, variantsOf)} dots={dots} methodDots={methodDots}
          onClose={() => setVariantsOf(null)} />
      )}
    </div>
  )
}
