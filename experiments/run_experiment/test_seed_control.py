"""Random stream identity and isolation, without loading a model or GPU."""
import contextlib
import random
import types
import unittest
from unittest.mock import patch

import seed_control as control


class SeedControlTests(unittest.TestCase):
    def test_repeated_record_streams_are_stable_and_distinct(self):
        requests=[{'sids':{'id':'biology-insert-d101'},'prompt':'question'}]
        a=control.request_seed(0,requests)
        self.assertEqual(a,control.request_seed(0,requests))
        self.assertNotEqual(a,control.request_seed(1,requests))
        requests[0]['sids']['id']='biology-insert-d102'
        self.assertNotEqual(a,control.request_seed(0,requests))

    def test_dataset_identity_covers_content_and_order(self):
        rows=[{'id':'a','answer':'x'},{'id':'b','answer':'y'}]
        self.assertEqual(control.dataset_identity(rows),control.dataset_identity(rows))
        self.assertNotEqual(control.dataset_identity(rows),control.dataset_identity(rows[::-1]))
        self.assertNotEqual(control.dataset_identity(rows),control.dataset_identity([{'id':'a','answer':'z'},rows[1]]))

    def test_internal_seed_is_bound_only_when_supported(self):
        hp=types.SimpleNamespace(seed=0);control.bind_seed(hp,12);self.assertEqual(hp.seed,12)
        hp=types.SimpleNamespace(lr=.1);control.bind_seed(hp,12);self.assertFalse(hasattr(hp,'seed'))

    def test_invalid_seeds_are_rejected(self):
        for value in (-1,2**32,True,1.5):
            with self.subTest(value=value),self.assertRaises(ValueError):control.derived_seed(value,'x')

    def test_context_stream_does_not_consume_edit_stream(self):
        rng=random.Random(17)
        @contextlib.contextmanager
        def fork():
            state=rng.getstate()
            try:yield
            finally:rng.setstate(state)
        torch=types.SimpleNamespace(manual_seed=rng.seed,random=types.SimpleNamespace(fork_rng=fork))
        module=types.SimpleNamespace(generate_fast=lambda:rng.random(),CONTEXT_TEMPLATES_CACHE=['old'])
        hp=types.SimpleNamespace()
        with patch.dict('sys.modules',{'torch':torch}),patch.object(control.importlib,'import_module',return_value=module):
            control.configure_contexts('rome',hp,1)
            state=rng.getstate();first=module.generate_fast()
            self.assertEqual(state,rng.getstate());self.assertIsNone(module.CONTEXT_TEMPLATES_CACHE)
            rng.random();self.assertEqual(first,module.generate_fast())
            control.configure_contexts('rome',hp,2);self.assertNotEqual(first,module.generate_fast())


if __name__=='__main__':unittest.main()
