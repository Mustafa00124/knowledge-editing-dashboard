import test from 'node:test'
import assert from 'node:assert/strict'
import { recordReviewItems, reviewMark, reviewColor, reviewScope, reviewNotes, nextReview, reviewSummary } from './sidsReview.js'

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
  assert.equal(result.comment, 'Clarity\nFirst note\n\nPurpose\nBroken chain')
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
  assert.match(mark.comment, /Direct \(first yes\/no version\)\nWrong polarity/)
  // Header actions still use only the two rule keys.
  assert.equal(reviewMark(data, 'record', items, 'codex').state, 'green')
})

test('review cycle uses existing mark kinds and preserves incomplete status', () => {
  let mark = null
  for (const color of ['unreviewed', 'green', 'orange', 'red']) {
    assert.equal(reviewColor(mark), color)
    mark = nextReview[color]
  }
  assert.equal(mark.state, null)
  assert.equal(reviewColor(overall({ state: 'green' })), 'unreviewed')
})

test('angles show orange and problems take priority across questions and rules', () => {
  const angle = { state: 'red', kind: 'angle' }
  const problem = { state: 'red' }
  assert.equal(reviewColor(angle), 'orange')
  assert.equal(reviewColor(overall(angle)), 'orange')
  assert.equal(reviewColor(overall(angle, problem)), 'red')
  const mixed = overall({ ...angle, comment: 'Discuss' }, { ...problem, comment: 'Fix' })
  assert.equal(mixed.comment, 'Discuss · Clarity\nDiscuss\n\nFix · Purpose\nFix')
  const flag = { record: 'a', item: 'direct@choice', marks: [angle] }
  assert.equal(reviewSummary([flag, flag]), '0 red · 1 orange')
  assert.equal(reviewSummary([flag, { ...flag, marks: [problem, angle] }]), '1 red · 0 orange')
})

test('a shared concern appears once and lists only affected formats', () => {
  const keys = ['derived[1]', 'derived[3]'].flatMap(k => [k, k+'@yes_no', k+'@yes_no2'])
  const data = state()
  data.query_keys = { record: keys }
  for (const key of keys) data.marks.record[key] = { codex: { state: 'red', comment: 'Missing premise.' } }
  const summary = () => reviewMark(data, 'record', keys, 'codex').comment
  assert.equal(summary(), 'Reasoning questions 2 and 4 (all formats)\nMissing premise.')
  delete data.marks.record[keys[0]]
  assert.equal(summary(), 'Reasoning question 2 (both yes/no versions) · Reasoning question 4 (all formats)\nMissing premise.')
  assert.equal(reviewScope(['cross_lingual[zh]@choice']), 'Chinese question (multiple choice)')
})

test('criteria keep reviewers, records, stale marks and severity separate', () => {
  const mark = { reviewer: 'Codex', state: 'red', comment: 'Check scope.' }
  const flags = ['direct', 'direct@choice'].map(item => ({ record: 'a', item, marks: [
    mark, { ...mark, reviewer: 'Claude' }, { ...mark, stale: true }, { ...mark, kind: 'angle' },
  ] }))
  assert.equal(reviewNotes([...flags, { ...flags[0], record: 'b', marks: [mark] }]).length, 5)
})
