"""Run with python -m unittest discover -s datasets/Sid2."""
import copy
import json
import unittest
from collections import Counter, defaultdict

import build


class ReasoningTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = build.build()
        cls.by_id = {r['id']: r for r in cls.rows}

    def test_export(self):
        self.assertEqual(json.loads(build.OUT.read_text(encoding='utf-8')), self.rows)
        self.assertEqual(len(self.by_id), 200)
        self.assertEqual(len({r['pair'] for r in self.rows}), 100)
        self.assertEqual(sum(len(r['interventions']) for r in self.rows), 500)

    def test_strata(self):
        self.assertEqual(set(build.TOPICS), set('biology chemistry finance geography history literature mathematics people physics technology'.split()))
        for op in build.OPS:
            rows = [r for r in self.rows if r['operation'] == op]
            self.assertEqual(Counter((r['topic'], r['family']) for r in rows),
                             {(t, f): 5 for t in build.TOPICS for f in ('concept', 'role')})
            self.assertEqual(Counter((r['family'],len(r['interventions'])) for r in rows),
                             {(f, n): 25 for f in ('concept', 'role') for n in (2, 3)})
            self.assertEqual(Counter(r['type'] for r in rows),
                             dict(subsumption=9, existential=8, universal=25, equivalence=8,
                                  chain=20, inverse=9, symmetry=8, transitivity=5, subproperty=8))
            for topic in build.TOPICS:
                subset = [r for r in rows if r['topic'] == topic]
                self.assertEqual(sum(r['type'] == 'chain' for r in subset), 2)
                a, b = [Counter(len(r['interventions']) for r in subset if r['family'] == f)
                        for f in ('concept','role')]
                self.assertEqual(a, b)

    def test_pairs(self):
        for rev in self.rows:
            if rev['operation'] != 'revision':
                continue
            exp = self.by_id[rev['pair']+'-expansion']
            for k in ('type', 'family', 'topic', 'locality'):
                self.assertEqual(rev[k], exp[k])
            self.assertEqual(rev['reasoning']['options'], exp['reasoning']['options'])
            self.assertNotEqual(rev['reasoning']['prompt'], exp['reasoning']['prompt'])
            self.assertEqual(len({e['reasoning_answer'] for e in exp['interventions']}), 1)

    def test_support_and_targets(self):
        for r in self.rows:
            dl = r['reasoning']
            exp = r['operation'] == 'expansion'
            self.assertNotIn('new_answer', dl)
            keys = {e['key'] for e in r['interventions']}
            self.assertEqual(keys, {'p1', 'p2', 'rule'} if r['type'] in build.DOUBLE else {'p1', 'rule'})
            for e in r['interventions']:
                q = e['direct']
                self.assertEqual(set(e['support']), keys - {e['key']} if exp else set())
                if e['key'] == 'rule':
                    self.assertEqual(e['kind'], r['family'] + '_axiom')
                else:
                    self.assertEqual(e['kind'], ('role' if e['key'] == 'p2' else r['family']) + '_assertion')
                for probe, target in [(q, q['new_answer']), (dl, e['reasoning_answer'])]:
                    self.assertEqual(len(set(probe['options'])), 5)
                    self.assertIn(target, probe['options'])
                    self.assertNotEqual(target, probe['original_answer'])
                    self.assertEqual(probe['original_answer'] is None, exp)
                self.assertNotEqual(q['new_answer'], e['reasoning_answer'])
            for q in r['locality'].values():
                self.assertEqual(q['original_answer'], q['new_answer'])
                self.assertEqual(len(set(q['options'])), 5)

    def test_independent_stems(self):
        seen = {}
        for r in self.rows:
            stems = [r['reasoning']['prompt'], *(q['prompt'] for q in r['locality'].values())]
            for e in r['interventions']:
                stems.extend(e['direct'][k] for k in ('prompt', 'paraphrase'))
            self.assertEqual(len(stems), 7 if len(r['interventions']) == 2 else 9)
            for stem in stems:
                self.assertEqual(seen.setdefault(build.norm(stem), r['pair']), r['pair'], stem)
        self.assertEqual(len(seen), 1400)

    def test_position_balance(self):
        counts = defaultdict(Counter)
        for r in self.rows:
            for e in r['interventions']:
                for probe, answer, kind in [(e['direct'], e['direct']['new_answer'], 'direct'),
                                            (r['reasoning'], e['reasoning_answer'], 'reasoning')]:
                    counts[r['operation'], r['family'], kind, e['key']][probe['options'].index(answer)] += 1
                if r['operation'] == 'revision':
                    q = e['direct']
                    counts[r['family'], 'original', e['key']][q['options'].index(q['original_answer'])] += 1
            for name, q in [('shared', r['reasoning']), *r['locality'].items()]:
                if q['original_answer'] is not None:
                    counts[r['family'], r['operation'], name][q['options'].index(q['original_answer'])] += 1
        for key, count in counts.items():
            self.assertEqual(set(count), set(range(5)), key)
            self.assertEqual(len(set(count.values())), 1, key)

    def test_chain_and_evidence(self):
        for r in self.rows:
            self.assertEqual(len(r['chain']), 3)
            self.assertTrue(all(map(build.text, r['chain'])))
            self.assertTrue(all(build.text(e['explanation']) for e in r['interventions']))
            ev = r['evidence']
            self.assertTrue(ev['claim'] and ev['why'])
            self.assertIn(r['reasoning']['prompt'], ev['web'][0]['query'])
            if r['operation'] == 'revision':
                self.assertEqual(len(ev['corpus']), 2)
                self.assertTrue(all(type(q['count']) is int and q['count'] >= 0 for q in ev['corpus']))
                self.assertEqual(len(ev['web']), 2)
                checked = [q for q in ev['corpus'] if 'redpajama' in q]
                self.assertEqual(checked, [max(ev['corpus'], key=lambda q: q['count'])])
                self.assertIs(type(checked[0]['redpajama']), int)
                self.assertGreaterEqual(checked[0]['redpajama'], 0)
                article = ev.get('article')
                if article:
                    self.assertTrue(article['terms'])
                    self.assertTrue(article['hits'] == 0 or article.get('note'))
            else:
                self.assertEqual(ev['kind'], 'constructed')
                self.assertNotIn('corpus', ev)
                self.assertEqual(len(ev['web']), 1)

    def test_no_stale_search_results(self):
        raw = json.loads((build.ROOT/'revision/biology.json').read_text(encoding='utf-8'))[0]
        raw['reasoning']['prompt'] = 'An entirely different question?'
        with self.assertRaisesRegex(ValueError, 'web search missing'):
            build.evidence.summary(raw, False, build.evidence.read_log())

    def test_missing_is_not_zero(self):
        raw = json.loads((build.ROOT/'revision/biology.json').read_text(encoding='utf-8'))[0]
        log = build.evidence.read_log()
        del log['counts'][raw['probes'][0]]
        with self.assertRaisesRegex(ValueError, 'corpus count missing'):
            build.evidence.summary(raw, False, log)

    def test_no_missing_crosscheck(self):
        raw = json.loads((build.ROOT/'revision/biology.json').read_text(encoding='utf-8'))[0]
        log = build.evidence.read_log()
        query = build.evidence.crosscheck_query(raw, log)
        del log['redpajama'][query]
        with self.assertRaisesRegex(ValueError, 'corpus count missing'):
            build.evidence.summary(raw, False, log)
        log['redpajama'][query] = 100
        with self.assertRaisesRegex(ValueError, 'high count'):
            build.evidence.summary(raw, False, log)

    def test_transitive_rule_targets(self):
        # Keep the direct rule change consistent with the resulting outer link.
        expected = {
            'finance-08': ('No control through that link', 'No public controlling company'),
            'literature-09': ('The two links give no country for the room', 'No national flag can be inferred'),
            'mathematics-10': ('The internal mechanism', 'By removing a cube piece'),
            'people-10': ('The links imply no hemisphere', 'No season follows from the location links'),
            'physics-09': ('Location stops at the moon', 'No galaxy can be inferred'),
        }
        for pair, mapping in expected.items():
            row = self.by_id[pair + '-revision']
            self.assertEqual(row['type'], 'transitivity')
            rule = next(e for e in row['interventions'] if e['key'] == 'rule')
            self.assertEqual((rule['direct']['new_answer'], rule['reasoning_answer']), mapping)

    def test_reject_malformed_record(self):
        raw = json.loads((build.ROOT/'expansion/biology.json').read_text(encoding='utf-8'))[2]
        for key, value in [('statement', ''), ('reasoning_answer', 'not an option'),
                           ('original_answer', 'already known'), ('paraphrase', raw['edits']['p1']['direct'])]:
            bad = copy.deepcopy(raw)
            bad['edits']['p1'][key] = value
            with self.assertRaises(ValueError):
                build.record('biology', 'expansion', 'concept', 'universal', '03', bad)
