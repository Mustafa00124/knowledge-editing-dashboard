import test from 'node:test'
import assert from 'node:assert/strict'
import { recordReviewItems, reviewMark } from './sidsReview.js'

const items = ['clear-and-sensible', 'serves-the-purpose']
const state = (first, second) => ({
  rules: items.map((key, i) => ({ key, title: ['Clarity', 'Purpose'][i] })),
  marks: { record: { [items[0]]: first ? { codex: first } : {}, [items[1]]: second ? { codex: second } : {} } },
})
const overall = (a, b) => reviewMark(state(a, b), 'record', items, 'codex')

test('unreviewed and partially reviewed records stay yellow', () => {
  assert.equal(overall(), null)
  assert.equal(overall({ state: 'green' }).state, 'yellow')
  assert.equal(overall(null, { state: 'green' }).state, 'yellow')
  assert.equal(overall({ state: 'green' }, { state: 'green' }).state, 'green')
})

test('a flag on either old criterion remains red and retains both notes', () => {
  const result = overall({ state: 'green', comment: 'First note' }, { state: 'red', comment: 'Broken chain', stale: true })
  assert.equal(result.state, 'red')
  assert.equal(result.stale, true)
  assert.equal(result.comment, 'Clarity: First note | Purpose: Broken chain')
  assert.equal(overall({ state: 'red' }, { state: 'green' }).state, 'red')
})

test('an unreviewed second criterion cannot hide an existing flag', () => {
  assert.equal(overall({ state: 'red', kind: 'angle' }).state, 'red')
  assert.equal(overall({ state: 'red', kind: 'angle' }).kind, 'angle')
  assert.equal(overall({ state: 'red', kind: 'angle' }, { state: 'red', kind: 'problem' }).kind, undefined)
})

test('single query marks keep their original metadata', () => {
  const mark = { state: 'red', comment: 'Wrong answer', at: '2026-11-25T12:00:00', stale: true }
  const data = { marks: { record: { direct: { codex: mark } } } }
  assert.equal(reviewMark(data, 'record', ['direct'], 'codex'), mark)
  assert.equal(reviewMark(data, 'record', ['direct'], 'claude'), null)
})

test('record status includes unreviewed and flagged format variants', () => {
  const data = state({ state: 'green' }, { state: 'green' })
  data.query_keys = { record: ['direct', 'direct@yes_no'] }
  data.marks.record.direct = { codex: { state: 'green' } }
  const all = recordReviewItems(data, 'record')
  assert.deepEqual(all, [...items, 'direct', 'direct@yes_no'])
  assert.equal(reviewMark(data, 'record', all, 'codex').state, 'yellow')
  data.marks.record['direct@yes_no'] = { codex: { state: 'red', comment: 'Wrong polarity', stale: true } }
  const mark = reviewMark(data, 'record', all, 'codex')
  assert.equal(mark.state, 'red')
  assert.equal(mark.stale, true)
  assert.match(mark.comment, /direct@yes_no: Wrong polarity/)
  // Header actions still use only the two rule keys.
  assert.equal(reviewMark(data, 'record', items, 'codex').state, 'green')
})
