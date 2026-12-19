import assert from 'node:assert/strict'
import { test } from 'node:test'
import { axiomDetails } from './sidsDatasetTaxonomy.js'

test('concept patterns are independent of the axiom', () => {
  assert.equal(axiomDetails('tbox', 'C ⊑ D')[0].pattern, 'Inclusion')
  for (const [op, kind] of [['⊑', 'Concept subsumption'], ['≡', 'Concept equivalence']]) {
    const formula = `Jesuit ${op} ∃member_of.{Society of Jesus}`
    assert.deepEqual(axiomDetails('tbox', formula), [{
      formula, kind, pattern: 'Existential', constructors: ['Existential restriction (∃)', 'Nominal ({a})'],
    }])
  }
  assert.equal(axiomDetails('tbox', 'C ⊑ ∀R.D')[0].pattern, 'Universal')
})

test('each role axiom keeps its own pattern and formula', () => {
  const rows = axiomDetails('rbox', 'Sym(r); r ⊑ s')
  assert.deepEqual(rows.map(a => [a.kind, a.pattern, a.formula]), [
    ['Role equivalence', 'Symmetry', 'r ≡ r⁻'],
    ['Role subsumption', 'Subproperty', 'r ⊑ s'],
  ])
  assert.equal(axiomDetails('rbox', 'r ≡ s⁻')[0].pattern, 'Inverse')
  assert.equal(axiomDetails('rbox', 'Asym(r)')[0].formula, 'Disjoint(r, r⁻)')
  assert.equal(axiomDetails('rbox', 'Trans(r)')[0].pattern, 'Transitivity')
  assert.equal(axiomDetails('rbox', 'r ∘ s ⊑ t')[0].pattern, 'Role chain')
})

test('a restricted definition includes the domain and the filler', () => {
  const [row] = axiomDetails('tbox', 'Jesuit ≡ Person ⊓ ∃member_of.{Dominican Order}')
  assert.equal(row.kind, 'Concept equivalence')
  assert.deepEqual(row.constructors, ['Intersection (⊓)', 'Existential restriction (∃)', 'Nominal ({a})'])
})
