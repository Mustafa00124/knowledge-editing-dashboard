import assert from 'node:assert/strict'
import { test } from 'node:test'
import { queryLabel, queryKeyLabel } from './sidsQueryLabel.js'

test('propositional labels name the connective', () => {
  assert.equal(queryLabel('propositional', { form: 'not' }), 'Propositional reasoning (negation)')
  assert.equal(queryLabel('propositional', { form: 'and' }), 'Propositional reasoning (conjunction)')
  assert.equal(queryLabel('propositional', { form: 'or' }), 'Propositional reasoning (disjunction)')
  assert.equal(queryLabel('propositional', { form: 'modus_ponens' }), 'Propositional reasoning (modus ponens)')
  assert.equal(queryLabel('propositional', { form: 'modus_tollens' }), 'Propositional reasoning (modus tollens)')
  assert.equal(queryLabel('propositional', {}), 'Propositional reasoning')
})

test('derived labels show hops and the derivation', () => {
  assert.equal(queryLabel('derived', { hops: 1, derivation: 'transitivity' }), 'Derived (1 hop, transitivity)')
  assert.equal(queryLabel('derived', { hops: 3, derivation: 'composition' }), 'Derived (3 hops, composition)')
  assert.equal(queryLabel('derived', { derivation: 'instantiation' }), 'Derived (instance checking)')
  assert.equal(queryLabel('derived'), 'Derived')
})

test('other types keep their label; cross-lingual names the language', () => {
  assert.equal(queryLabel('direct'), 'Direct')
  assert.equal(queryLabel('unrelated_near'), 'Unrelated (near)')
  assert.equal(queryLabel('cross_lingual', { language: 'zh' }), 'Cross-lingual (zh)')
})

test('keys resolve through the record', () => {
  const rec = { queries: {
    propositional: [{ form: 'not' }, { form: 'or' }],
    derived: [{ hops: 2, derivation: 'binding' }],
    cross_lingual: [{ language: 'zh' }, { language: 'es' }],
    direct: { prompt: 'q' },
  } }
  assert.equal(queryKeyLabel('propositional[1]', rec), 'Propositional reasoning (disjunction)')
  assert.equal(queryKeyLabel('derived[0]', rec), 'Derived (2 hops, binding)')
  assert.equal(queryKeyLabel('cross_lingual[es]', rec), 'Cross-lingual (es)')
  assert.equal(queryKeyLabel('direct', rec), 'Direct')
  assert.equal(queryKeyLabel('derived[5]', rec), 'Derived')
  assert.equal(queryKeyLabel('cross_lingual[zh]'), 'Cross-lingual (zh)')
})

test('related questions show hops and property', () => {
  assert.equal(queryLabel('related'), 'Related')
  assert.equal(queryLabel('related', { hops: 1, derivation: 'inverse' }), 'Related (1 hop, inverse)')
  assert.equal(queryLabel('related', { hops: 1, derivation: 'functional', task: 'application' }), 'Related (1 hop, functional role, application)')
})

test('task types show after the property; none is left out', () => {
  assert.equal(queryLabel('derived', { hops: 2, derivation: 'none', task: 'binding' }), 'Derived (2 hops, binding)')
  assert.equal(queryLabel('derived', { hops: 2, derivation: 'chain', task: 'application' }), 'Derived (2 hops, role chain, application)')
  assert.equal(queryLabel('derived', { hops: 2, derivation: 'transitivity', task: 'answer' }), 'Derived (2 hops, transitivity)')
})

test('inference labels distinguish instance reasoning and asymmetric rules', () => {
  assert.equal(queryLabel('derived', { derivation: 'inheritance' }), 'Derived (inheritance)')
  assert.equal(queryLabel('derived', { derivation: 'subproperty' }), 'Derived (subproperty)')
  assert.equal(queryLabel('derived', { derivation: 'symmetry', axiom: 'Asym(r)' }), 'Derived (asymmetry)')
  assert.equal(queryLabel('derived', { derivation: 'symmetry', axiom: 'r ≡ r⁻' }), 'Derived (symmetry)')
})

test('concept equivalence questions show the direction of reasoning', () => {
  for (const direction of ['forward', 'reverse']) {
    const label = queryLabel('derived', { inference: 'conceptual', derivation: 'equivalence', direction })
    assert.match(label, /equivalence/i)
    assert.ok(label.endsWith(direction + ')'))
  }
})
