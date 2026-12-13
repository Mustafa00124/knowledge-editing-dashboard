import test from 'node:test'
import assert from 'node:assert/strict'
import { dotText } from './sidResponseDots.js'

test('changed historical questions are described as excluded', () => {
  const text = dotText({ status: 'unclear', kind: 'historical',
    compatibility: { status: 'incompatible', reason: 'targets_changed' } })
  assert.match(text, /Historical answer excluded/)
  assert.match(text, /targets changed/)
})

test('compatible legacy answers retain their normal descriptions', () => {
  assert.equal(dotText({ status: 'pass', kind: 'edit',
    compatibility: { status: 'legacy', reason: 'legacy_inferred_format' } }), 'gave the new answer: the edit took')
})
