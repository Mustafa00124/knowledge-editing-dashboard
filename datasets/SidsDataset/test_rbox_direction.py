"""The proof must use the property asserted in the phase being judged."""
import unittest

from justify import Justifier


class DirectionProof(unittest.TestCase):
    def test_asymmetric_to_symmetric(self):
        j = Justifier.__new__(Justifier)
        j.rec = dict(box='rbox', relation='r', queries={'derived': [
            dict(derivation='symmetry', edit_subtype='symmetry'),
            dict(derivation='inverse', edit_subtype='symmetry')]})
        j.f = dict(original=['Asym(r)'], edit=['Sym(r)'])
        j.op = 'replace'
        self.assertEqual(j.proof_label(0, 'pre'), 'asymmetry')
        self.assertEqual(j.proof_label(0, 'post'), 'symmetry')
        self.assertEqual(j.proof_label(1, 'pre'), 'inverse')
        self.assertFalse(j.derivation_ok(j.proof_label(0, 'post'), {'asymmetry'}, {}, 0))
        j.op = 'delete'
        j.f['edit'] = []
        self.assertEqual(j.proof_label(0, 'pre'), 'asymmetry')
        j.f['original'] = ['Asym(other)']
        self.assertEqual(j.proof_label(0, 'pre'), 'symmetry')
