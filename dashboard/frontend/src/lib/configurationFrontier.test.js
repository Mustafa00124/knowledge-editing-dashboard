import assert from 'node:assert/strict'
import test from 'node:test'
import { configurationFrontier } from './configurationFrontier.js'

test('frontier excludes dominated and ineligible configurations', () => {
  const points = [
    { id: 'strong', locality: 90, portability: 80, eligible: true },
    { id: 'dominated', locality: 80, portability: 70, eligible: true },
    { id: 'reach', locality: 75, portability: 95, eligible: true },
    { id: 'failed', locality: 100, portability: 100, eligible: false },
  ]
  assert.deepEqual(configurationFrontier(points, 'portability').map((p) => p.id), ['reach', 'strong'])
  assert.equal(points[0].id, 'strong')
})

test('the selected target changes the frontier and duplicate points are retained', () => {
  const points = [
    { locality: 90, portability: 80, propositional: 50, eligible: true },
    { locality: 80, portability: 70, propositional: 90, eligible: true },
  ]
  assert.equal(configurationFrontier(points, 'portability').length, 1)
  assert.equal(configurationFrontier(points, 'propositional').length, 2)
  assert.equal(configurationFrontier([points[0], { ...points[0] }], 'portability').length, 2)
  assert.deepEqual(configurationFrontier([], 'portability'), [])
})
