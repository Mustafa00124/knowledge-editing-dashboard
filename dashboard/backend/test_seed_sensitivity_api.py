"""API preview and ownership checks, isolated from the real dashboard state."""
import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient
import config
import seed_sensitivity


class SeedApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory()
        root=Path(cls.tmp.name);(root/'backend').mkdir()
        spec=importlib.util.spec_from_file_location('seed_api_test_main',Path(__file__).with_name('main.py'))
        cls.main=importlib.util.module_from_spec(spec)
        with patch.object(config,'DB_PATH',root/'init.db'),patch.object(config,'DASHBOARD_DIR',root),contextlib.redirect_stdout(io.StringIO()):
            spec.loader.exec_module(cls.main)

    @classmethod
    def tearDownClass(cls):cls.tmp.cleanup()

    def setUp(self):
        self.agent=TestClient(self.main.app,headers={'x-dashboard-token':self.main.AGENT_TOKEN})
        p=patch.object(config,'INVESTIGATIONS_DIR',Path(self.tmp.name)/'investigations');p.start();self.addCleanup(p.stop)

    def test_preview_is_default_and_unfilled_configuration_is_visible(self):
        r=self.agent.post('/api/seed-sensitivity',json={'spec':seed_sensitivity.template()})
        self.assertEqual(r.status_code,200,r.text);self.assertFalse(r.json()['ready'])
        self.assertEqual(len(r.json()['pending']),20)
        self.assertFalse((config.INVESTIGATIONS_DIR/'seed_sensitivity').exists())

    def test_authentication_is_required(self):
        self.assertEqual(TestClient(self.main.app).get('/api/seed-sensitivity').status_code,401)

    def test_agent_cannot_retry_user_experiment(self):
        with patch.object(seed_sensitivity,'manifest',return_value={'launched_by':'user'}),patch.object(seed_sensitivity,'retry_failed') as retry:
            r=self.agent.post('/api/seed-sensitivity/'+'a'*20+'/retry-failed')
            self.assertEqual(r.status_code,403);retry.assert_not_called()

    def test_agent_can_retry_its_own_experiment(self):
        with patch.object(seed_sensitivity,'manifest',return_value={'launched_by':'agent'}),patch.object(seed_sensitivity,'retry_failed',return_value={'complete':False}) as retry:
            r=self.agent.post('/api/seed-sensitivity/'+'a'*20+'/retry-failed')
            self.assertEqual(r.status_code,200);retry.assert_called_once()

    def test_generic_experiment_route_cannot_bypass_frozen_seed_protocol(self):
        r=self.agent.post('/api/experiments',json={'experiment_type':'run_experiment','investigation':'seed_sensitivity','dry_run':True})
        self.assertEqual(r.status_code,400);self.assertIn('seed-sensitivity',r.text)

    def test_invalid_seed_spec_is_rejected_without_submission(self):
        spec=seed_sensitivity.template();spec['seeds']=[0,0]
        with patch.object(seed_sensitivity.slurm,'_submit_one') as submit:
            r=self.agent.post('/api/seed-sensitivity',json={'spec':spec})
            self.assertEqual(r.status_code,400);submit.assert_not_called()


if __name__=='__main__':unittest.main()
