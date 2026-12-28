"""Binding coverage, proof sensitivity and compatibility with dashboard audit files."""
import copy
from importlib.util import find_spec
import json
from pathlib import Path
import tempfile
import unittest

import formal as F


class FormalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bindings = json.loads((F.ROOT/'groundings.json').read_bytes())
        cls.records = json.loads(F.DATA.read_bytes())

    def test_binding_coverage(self):
        self.assertEqual({r['id'] for r in self.records},
                         {f'{p}-{op}' for p in self.bindings for op in ('revision', 'expansion')})
        for r in self.records:
            F.verify_binding(r, self.bindings[r['pair']])

    def test_open_clock_reference_must_agree_with_the_reviewed_time(self):
        r = copy.deepcopy(next(r for r in self.records if r['id']=='geography-04-revision'))
        b = copy.deepcopy(self.bindings[r['pair']])
        r['interventions'][0]['open_reasoning_answer'] = '9 a.m.'
        b['revision'] = F.fingerprint(r)
        with self.assertRaisesRegex(ValueError, 'unbound open reasoning target'):
            F.verify_binding(r,b)

    def test_stale_or_incomplete(self):
        r = copy.deepcopy(next(r for r in self.records if r['operation']=='expansion'))
        b = copy.deepcopy(self.bindings[r['pair']])
        r['interventions'][0]['support'].clear()
        with self.assertRaisesRegex(ValueError, 'changed since'):
            F.verify_binding(r,b)
        b['expansion'] = F.fingerprint(r)
        with self.assertRaisesRegex(ValueError, 'support mismatch'):
            F.verify_binding(r,b)

    @unittest.skipUnless(find_spec('owlready2'), 'needs the HermiT environment')
    def test_solver_against_mutations(self):
        r = self.records[0]
        b = copy.deepcopy(self.bindings[r['pair']])
        solved = F.solve([r])
        self.assertTrue(all(a['status']=='pass' for a in F.evaluate(r,b,solved).values()))
        # Make a wrong yet valid option the interpretation of the alternate endpoint.
        b['bridges']['alternate'][1] = r['reasoning']['original_answer']
        self.assertEqual(F.evaluate(r,b,solved)['p1']['status'],'fail')
        # Two genuinely independent routes to Base must both be found.
        graph = {'p1':'item : Primary','rule':'Primary ⊑ Base','shortcut':'item : Base'}
        expr = 'item : Base'
        cache = F.hermit([(F.signature(graph,keys), [expr]) for keys in F.subsets(graph)])
        self.assertEqual(F.proofs(graph,expr,cache),[['p1','rule'],['shortcut']])

    def test_dashboard_merge(self):
        r = self.records[0]
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            folder = dest/'records'
            folder.mkdir()
            path = folder/(r['id']+'.json')
            fields = {'direct':{'audit':{'qwen3-4b':{'response':'test'}}}}
            path.write_text(json.dumps({'record_sha256':F.fingerprint(r),
                                        'interventions':{'p1':{'queries':fields}}}))
            record = {r['id']:{'p1':dict(status='pass',checker='hermit',lines=[],just={})}}
            F.publish([r],record,dest)
            p1 = json.loads(path.read_bytes())['interventions']['p1']
            self.assertEqual(p1['queries'],fields)
            self.assertEqual(p1['formal']['status'],'pass')
