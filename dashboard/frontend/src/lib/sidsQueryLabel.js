import { DERIVATION_NAME, inferenceKey } from './sidsDatasetTaxonomy.js'

// Display labels for Sid's Dataset questions, shared by the record card, the
// audit and response modals and the model audit page.
//   Propositional (negation) / (conjunction) / (disjunction)   and the two revision implications from `form`
//   Related (1 hop, inverse)                               from `hops` and `derivation`
//   Derived (2 hops, transitivity, application)                 from `hops`, `derivation` and `task`
//   Cross-lingual (zh)
// The question keys in records, audits and runs stay as they are
// (propositional[0], derived[2], cross_lingual[zh]); only the label changes.

// Record order (REFINEMENTS.md section 7): the edit outwards, everything that
// should change before what must not.
export const QUERY_LABEL = {
  direct: 'Direct', functional: 'Functional (old answer)', contextual: 'Contextual', paraphrase: 'Paraphrase', cross_lingual: 'Cross-lingual', propositional: 'Propositional reasoning',
  derived: 'Derived', related: 'Related',
  unrelated_near: 'Unrelated (near)', unrelated_far: 'Unrelated (far)',
}

// Groups the question table is split into, in display order: the edit itself,
// then the same fact asked differently (invariance), then what follows from it
// (logical entailment), then what must not change (locality).
export const QUERY_GROUP = {
  direct: 'edit', functional: 'edit',
  contextual: 'invariance', paraphrase: 'invariance', cross_lingual: 'invariance',
  propositional: 'entailment', derived: 'entailment', related: 'entailment',
  unrelated_near: 'locality', unrelated_far: 'locality',
}
export const QUERY_GROUP_LABEL = {
  edit: { label: 'Edit', note: 'the edited fact asked directly' },
  invariance: { label: 'Invariance', note: 'the same fact, asked in another context, wording or language' },
  entailment: { label: 'Logical entailment', note: 'what follows from the edit' },
  locality: { label: 'Locality', note: 'what the edit must leave unchanged' },
}

// Question types every record will carry; until a record has one, the card
// keeps an empty row in its place.
// The revamp has no related questions (they became the reasoning questions), so no
// type gets an empty placeholder row any more; old dev records still show theirs.
export const PLACEHOLDER_TYPES = []

export const FORM_LABEL = { not: 'negation', and: 'conjunction', or: 'disjunction', modus_ponens: 'modus ponens', modus_tollens: 'modus tollens' }

const hopsText = (n) => `${n} hop${n === 1 ? '' : 's'}`

// Label of one question: its type plus what the item says about it, in brackets.
// Revamp records name each reasoning question's family (TEMPLATES.md section 2).
const INFERENCE_LABEL = { conceptual: 'Concept reasoning', relational: 'Relational reasoning', premise: 'Premise revision' }

export function queryLabel(type, item = {}) {
  const base = (type === 'derived' && INFERENCE_LABEL[item.inference])
    || QUERY_LABEL[type] || String(type || '').replace(/_/g, ' ').replace(/^\w/, (c) => c.toUpperCase())
  const inner = []
  if (type === 'propositional' && item.form) inner.push(FORM_LABEL[item.form] || item.form)
  if (type === 'derived' || type.startsWith?.('related')) {
    if (item.hops) inner.push(hopsText(item.hops))
    if (item.derivation && item.derivation !== 'none') inner.push(DERIVATION_NAME[inferenceKey(item)] || item.derivation)
    if (item.derivation === 'equivalence' && item.direction) inner.push(item.direction)
    if (item.task && item.task !== 'answer') inner.push(item.task)
    // Revamp records tag each reasoning question as stored or derived.
    if (item.inference && item.derivability) inner.push(item.derivability === 'very_unlikely' ? 'stored conclusion' : 'derived conclusion')
  }
  if (type === 'cross_lingual' && item.language) inner.push(item.language)
  return inner.length ? `${base} (${inner.join(', ')})` : base
}

// Label of an audit or run key (direct, cross_lingual[zh], derived[2], ...),
// looked up in the record when one is given.
export function queryKeyLabel(key, rec) {
  if (!key) return ''
  if (key === 'fact') return 'The fact'
  const m = /^(\w+?)\[(\w+)\]$/.exec(key)
  const type = m ? m[1] : key
  const items = (rec?.queries || {})[type]
  let item = {}
  if (m && Array.isArray(items)) {
    item = type === 'cross_lingual' ? items.find((x) => x.language === m[2]) || { language: m[2] } : items[Number(m[2])] || {}
  } else if (items && !Array.isArray(items)) {
    item = items
  }
  if (type === 'cross_lingual' && m && !item.language) item = { ...item, language: m[2] }
  return queryLabel(type, item)
}
