"""Seed panels freeze settings, never silently omit trials, and report seed variation."""
import copy
import json
import math
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import config
import db
import seed_sensitivity as seeds


class SeedExperimentTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.states, self.submitted = {}, []
        for p in [patch.object(config, 'DB_PATH', self.root/'jobs.db'),
                  patch.object(config, 'INVESTIGATIONS_DIR', self.root/'investigations'),
                  patch.object(seeds.environment, 'launch_blockers', return_value=[]),
                  patch.object(seeds.slurm, '_submit_one', side_effect=self.submit),
                  patch.object(seeds.slurm, 'sacct_statuses', side_effect=lambda ids:{j:{'state':self.states.get(j,'PENDING')} for j in ids})]:
            p.start(); self.addCleanup(p.stop)
        db.init()
        self.spec = seeds.template()
        self.spec['seeds'] = [0, 1]
        self.spec['configurations'] = [dict(method='loco', model='qwen3-4b', hparams=dict(lr=.0005, num_steps=50, lora_dropout=0.0))]

    def submit(self, exp, params, name, out_root=None, extra_args=None):
        jid = str(91000+len(self.submitted))
        self.submitted.append(dict(job_id=jid, params=params, name=name, extra_args=extra_args))
        self.assertIn('--seed_policy controlled_v1', extra_args)
        self.assertFalse(any(' None' in arg for arg in extra_args))
        return dict(job_id=jid, sbatch_path='fake', out_path='fake.out', err_path='fake.err')

    def launch(self):
        prepared = seeds.plan(self.spec)
        result = seeds.launch(self.spec, prepared['fingerprint'], 'agent')
        return seeds.manifest(result['id'])

    def completed(self, current, index, value=60):
        run = current['runs'][index]
        case = next(c for c in current['configurations'] if c['id']==run['configuration'])
        folder = seeds._folder(current['id'])/'runs'/run['run_name']
        folder.mkdir(parents=True, exist_ok=True)
        summary = dict(method=run['method'], model=run['model'], seed=run['seed'], seed_policy='controlled_v1',
                       hparams_source_hash=case['hash'], sids_prompt_format=case['prompt_format'], dataset_identity=current['dataset_hash'], ds_size=current['records'],
                       total_steps=current['records'], group_count=current['records'], split='dev', edit_mode='single',
                       fluency=100, locality=80, edit_sec=100, total_sec=200,
                       evaluations={'sid':{'metrics':{'rewrite':{'score':100}, 'paraphrase':{'score':80},
                         'cross_lingual':{'score':70}, 'logical_consistency':{'score':60},
                         'well_formed':{'score':95},
                         'generalization':{'score':value,'determinate':{'score':value,'known':{'score':value}}}}}})
        (folder/'summary.json').write_text(json.dumps(summary))
        (folder/'checkpoints.jsonl').write_text(json.dumps(dict(fluency=100,evaluations={'sid':{'metrics':{'well_formed':{'score':100}}}}))+'\n')
        self.states[run['job_id']]='COMPLETED'
        return folder

    def test_unfilled_template_is_read_only_and_cannot_launch_defaults(self):
        prepared = seeds.plan(seeds.template())
        self.assertFalse(prepared['ready']); self.assertEqual(len(prepared['pending']),20)
        self.assertEqual(prepared['records'],120); self.assertEqual(prepared['runs'],[])
        self.assertFalse(seeds._root().exists())
        with self.assertRaisesRegex(ValueError,'fill every'):
            seeds.launch(seeds.template(),prepared['fingerprint'],'agent')
        self.assertEqual(self.submitted,[])

    def test_frozen_seed_runs_are_unique_and_launch_is_idempotent(self):
        current=self.launch(); self.launch()
        self.assertEqual(len(self.submitted),2)
        self.assertEqual({r['seed'] for r in current['runs']},{0,1})
        self.assertEqual(len({r['run_name'] for r in current['runs']}),2)
        self.assertEqual(len(db.list_jobs()),2)
        self.assertTrue(all(j['investigation']=='seed_sensitivity' for j in db.list_jobs()))
        for case in current['configurations']:
            raw=(seeds._folder(current['id'])/'configs'/(case['id']+'.yaml')).read_text()
            self.assertIn('num_steps: 50',raw);self.assertIn('lora_dropout: 0.0',raw)

    def test_changed_configuration_requires_a_new_preview(self):
        first=seeds.plan(self.spec)
        self.spec['configurations'][0]['hparams']['lr']=.0002
        with self.assertRaisesRegex(ValueError,'preview'):
            seeds.launch(self.spec,first['fingerprint'],'agent')
        self.assertEqual(self.submitted,[])

    def test_duplicate_seeds_test_split_and_missing_method_are_rejected(self):
        for changes in ({'seeds':[0,0]}, {'seeds':[0,True]}, {'split':'test'}, {'ds_size':'20'}, {'edit_mode':'batch'}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                seeds.plan({**self.spec,**changes})
        self.spec['configurations'][0]['method']='unknown'
        with self.assertRaises(ValueError):seeds.plan(self.spec)

    def test_missing_and_failed_trials_are_not_zero_variation(self):
        current=self.launch();self.completed(current,0,50)
        report=seeds.report(current['id']);group=report['groups'][0]
        self.assertFalse(report['complete']);self.assertEqual(group['completed'],1)
        self.assertIsNone(group['metrics']['portability_known']['sample_sd'])
        self.states[current['runs'][1]['job_id']]='FAILED'
        report=seeds.report(current['id'])
        self.assertEqual(report['runs'][1]['state'],'FAILED')
        self.assertEqual(report['groups'][0]['metrics']['portability_known']['mean'],50)

    def test_sample_standard_deviation_and_gate_rates_use_all_seeds(self):
        current=self.launch();self.completed(current,0,50);self.completed(current,1,70)
        report=seeds.report(current['id']);group=report['groups'][0]
        self.assertTrue(report['complete']);self.assertEqual(group['passing'],2)
        stats=group['metrics']['portability_known'];self.assertEqual(stats['mean'],60)
        self.assertAlmostEqual(stats['sample_sd'],math.sqrt(200));self.assertEqual(stats['range'],20)

    def test_wrong_seed_or_dataset_provenance_is_rejected(self):
        current=self.launch();folder=self.completed(current,0)
        p=folder/'summary.json';summary=json.loads(p.read_text());summary['dataset_identity']='changed';p.write_text(json.dumps(summary))
        report=seeds.report(current['id'])
        self.assertEqual(report['runs'][0]['state'],'INVALID');self.assertEqual(report['groups'][0]['completed'],0)

    def test_retry_only_failed_trials_and_keep_retry_history(self):
        current=self.launch();self.completed(current,0)
        old=current['runs'][1]['job_id'];self.states[old]='FAILED'
        seeds.retry_failed(current['id']);updated=seeds.manifest(current['id'])
        self.assertEqual(len(self.submitted),3)
        self.assertEqual(updated['runs'][0]['job_id'],current['runs'][0]['job_id'])
        self.assertEqual(updated['runs'][1]['earlier_jobs'],[old])
        self.assertEqual(next(j for j in db.list_jobs() if j['job_id']==updated['runs'][1]['job_id'])['retry_of'],old)

    def test_source_run_freezes_effective_nested_hparams(self):
        with patch.object(config,'RESULTS_DIR',self.root), patch.object(seeds,'_relative',return_value='results/source'):
            source=self.root/'source';source.mkdir()
            (source/'summary.json').write_text(json.dumps(dict(method='ifmet',model='qwen3-4b',split='dev')))
            (source/'hparams.yaml').write_text('alg_name: IFMET\nbase_method: pmet\nn_support: 3\nbase_config:\n  alg_name: PMET\n  v_lr: 0.2\nmethod: ifmet\nmodel: qwen3-4b\nseed: 0\n')
            frozen=seeds._frozen(dict(method='ifmet',model='qwen3-4b',source_run=str(source)))
            self.assertEqual(frozen['hparams']['alg_name'],'IFMET')
            self.assertEqual(frozen['hparams']['v_lr'],.2)
            self.assertNotIn('method',frozen['hparams']);self.assertNotIn('base_config',frozen['hparams'])

    def test_pairwise_comparisons_use_matched_completed_seeds(self):
        self.spec['configurations'].append(dict(method='lora',model='qwen3-4b',hparams={'num_steps':50}))
        current=self.launch()
        for i in range(4):self.completed(current,i,50 if i<2 else 70)
        report=seeds.report(current['id'])
        pair=next(p for p in report['pairwise'] if p['metric']=='portability_known')
        self.assertEqual(pair['n'],2);self.assertEqual(pair['mean'],-20);self.assertEqual(pair['b_wins'],2)

    def test_partial_submission_resumes_without_duplicate_trials(self):
        real_submit=self.submit
        calls=[0]
        def flaky(*args,**kwargs):
            calls[0]+=1
            if calls[0]==2:raise RuntimeError('temporary scheduler failure')
            return real_submit(*args,**kwargs)
        with patch.object(seeds.slurm,'_submit_one',side_effect=flaky):
            current=self.launch()
        self.assertEqual(len(self.submitted),1)
        self.assertIn('submission_error',current['runs'][1])
        self.launch()
        self.assertEqual(len(self.submitted),2)
        self.assertNotIn('submission_error',seeds.manifest(current['id'])['runs'][1])

    def test_all_ten_methods_have_reviewable_commands_and_no_none_arguments(self):
        spec=seeds.template()
        for entry in spec['configurations']:entry['hparams']={}
        prepared=seeds.plan(spec)
        self.assertTrue(prepared['ready']);self.assertEqual(len(prepared['runs']),100)
        self.assertTrue(all(' None' not in run['command'] for run in prepared['runs']))
        self.assertEqual(self.submitted,[])

    def test_a_truncated_run_is_not_accepted_as_a_completed_seed(self):
        current=self.launch();folder=self.completed(current,0)
        p=folder/'summary.json';summary=json.loads(p.read_text());summary['group_count']=119;p.write_text(json.dumps(summary))
        report=seeds.report(current['id'])
        self.assertEqual(report['runs'][0]['state'],'INVALID')
        self.assertEqual(report['groups'][0]['completed'],0)

    def test_changed_dataset_size_blocks_launch(self):
        with patch.object(seeds.splits, 'select', return_value=[]):
            with self.assertRaisesRegex(ValueError, 'exactly 120'):
                seeds.plan(self.spec)
        self.assertEqual(self.submitted, [])

    def test_agent_cannot_adopt_user_experiment(self):
        prepared=seeds.plan(self.spec)
        current=seeds.launch(self.spec,prepared['fingerprint'],'user')
        with self.assertRaises(PermissionError):
            seeds.launch(self.spec,prepared['fingerprint'],'agent')


if __name__=='__main__':unittest.main()
