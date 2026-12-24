"""Regression checks for main ABox expansion and revision, independent of dev and delete."""
import json
import unittest
from collections import Counter
from pathlib import Path

import question_formats
import validate

ROOT = Path(__file__).resolve().parent


def records(operation):
    for path in sorted((ROOT / 'records').glob(f'*/{operation}/*.json')):
        record = json.loads(path.read_text())
        if record['box'] == 'abox':
            yield record


def forms(question):
    return [question, *question.get('variants', [])]


class MainABox(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.insert = list(records('insert'))
        cls.replace = list(records('replace'))

    def test_pairs(self):
        self.assertEqual(len(self.insert), 80)
        self.assertEqual(len(self.replace), 80)
        for added, revised in zip(self.insert, self.replace):
            self.assertEqual(added['paired_with'], revised['id'])
            self.assertEqual(added['topic'], revised['topic'])
            if revised['revision'] == 'base':
                self.assertEqual(added['assertion'], revised['assertion'])
                self.assertEqual(added['relation'], revised['relation'])
            else:
                # Premise revision has no counterpart on an empty belief slot.
                self.assertEqual(revised['revision'], 'set')
                self.assertEqual(added['assertion'], 'role')
            self.assertEqual(added['queries']['unrelated_far'], revised['queries']['unrelated_far'])

    def test_open_defaults_and_alternatives(self):
        for r in self.insert + self.replace:
            with self.subTest(record=r['id']):
                for key in ('direct', 'contextual'):
                    item = r['queries'][key]
                    self.assertEqual(item['format'], 'open')
                    self.assertEqual(validate.check_query(item, key, r, {}), [])
                    self.assertEqual(question_formats.check_variants(key, item), [])
                    self.assertEqual({v['format'] for v in item['variants']}, {'choice', 'yes_no'})
                    self.assertNotIn('options', item)
                    self.assertNotIn('polarity', item)
                    before = {item['original_answer'], *item.get('original_accept', [])}
                    after = {item['new_answer'], *item.get('new_accept', [])}
                    self.assertTrue(before.isdisjoint(after))
                    for _, _, v in question_formats.AQ.variant_items(key, item):
                        self.assertNotIn('original_accept', v)
                        self.assertNotIn('new_accept', v)

    def test_reject_invalid_accept_lists(self):
        q = dict(format='open', original_answer=None, new_answer='The DAX')
        for invalid in (dict(new_accept=[]), dict(original_accept=['KOSPI']),
                        dict(new_accept=['The DAX']), dict(new_accept=['DAX 40', 'dax 40']),
                        dict(format='choice', new_accept=['DAX 40'])):
            self.assertTrue(question_formats.check_variants('direct', {**q, **invalid}))

    def test_preservation_and_context(self):
        for records_ in (self.insert, self.replace):
            for key in ('unrelated_near', 'unrelated_far'):
                self.assertEqual(len({r['queries'][key][0]['prompt'] for r in records_}), 80)
            for r in records_:
                with self.subTest(record=r['id']):
                    q = r['queries']
                    ctx = q['contextual']
                    self.assertEqual(validate.check_contextual(ctx, r), [])
                    prefixed = {(v['prompt'], v['format'], v['new_answer']) for v in forms(ctx)}
                    for v in forms(q['direct']):
                        self.assertIn((ctx['context'] + ' ' + v['prompt'], v['format'], v['new_answer']), prefixed)
                    for key in ('unrelated_near', 'unrelated_far'):
                        item, = q[key]
                        self.assertEqual({v['reference'] for v in forms(item) if v['format'] == 'yes_no'}, {'yes', 'no'})

    def test_probes(self):
        for records_ in (self.insert, self.replace):
            positions = Counter()
            for r in records_:
                with self.subTest(record=r['id']):
                    q = r['queries']
                    self.assertFalse(r['edit'].get('states'))
                    self.assertEqual(validate.check_checks(r), [])
                    self.assertEqual(validate.check_evidence(r), [])
                    self.assertEqual(validate.check_propositional(r), [])
                    seen = {v['prompt'].casefold() for k in ('direct', 'functional', 'paraphrase')
                            if k in q for v in forms(q[k])}
                    self.assertEqual(len(q['derived']), 4)
                    for index, item in enumerate(q['derived']):
                        self.assertEqual(question_formats.check_variants('derived', item), [])
                        variants = forms(item)
                        closed = item['derivation'] == 'joint' or (item['derivation'] == 'conditional' and index == 2)
                        formats = {v['format'] for v in variants}
                        self.assertTrue({'choice', 'yes_no'} <= formats)
                        if not closed:
                            self.assertIn('open', formats)
                        for v in variants:
                            text = v['prompt']
                            self.assertNotIn(text.casefold(), seen)
                            seen.add(text.casefold())
                            self.assertNotEqual(v.get('original_answer'), v['new_answer'])
                            if item.get('premises'):
                                self.assertTrue(text.startswith(' '.join(item['premises']) + ' '))
                            if v['format'] == 'choice':
                                opts = v['options']
                                self.assertEqual(len(opts), len(set(opts)))
                                self.assertTrue(all(o.casefold() in text.casefold() for o in opts))
                                positions[len(opts), opts.index(v['new_answer'])] += 1
            for n in {length for length, _ in positions}:
                counts = [positions[n, i] for i in range(n)]
                self.assertLessEqual(max(counts) - min(counts), 3)
