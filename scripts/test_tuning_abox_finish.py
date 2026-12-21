"""Offline pipeline checks. No dashboard calls or GPU jobs."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import tuning_abox_finish as t


class PipelineTests(unittest.TestCase):
    def test_full_handoff(self):
        s = t.prev.load()
        grid = t.read(t.DOC / 'step5/grid.json')
        plan = dict(phase='4', pairs={}, batches=[], grid=grid)
        for m, models in s['values'].items():
            for model, base in models.items():
                pair = f'{m}/{model}'
                levels = {p['setting']: t.levels(p) for p in s['picks']
                          if p['method'] == m and p['model'] == model}
                points = list(t.configs(levels))
                batches = t.specs('4', pair, base, points)
                self.assertCountEqual([c for b in batches for c in t.expected(b['spec'])],
                                      [{**base, **pt} for pt in points])
                rows = [dict(metric=t.nt.METRIC, config={**base, **pt}, objective=i/100, metrics={'spec': .8},
                             fails=[], sweep='test', run=str(i)) for i, pt in enumerate(points)]
                rows[-1]['fails'] = ['spec']
                plan['pairs'][pair] = dict(rows=rows, levels=levels)
                plan['batches'].extend(batches)
        with tempfile.TemporaryDirectory() as d, patch.object(t, 'DOC', Path(d)), \
                patch.object(t, 'STATE', Path(d)/'state.json'):
            with self.assertRaises(ValueError):
                t.finish_phase(plan)
            for phase, count in [('5A', 117), ('5B', 60)]:
                for b in plan['batches']:
                    b['done'] = True
                t.finish_phase(plan)
                self.assertEqual(plan['phase'], phase)
                seen = set()
                for b in plan['batches']:
                    req = b['spec']
                    m, = req['methods']
                    key = m + '/' + req['models'][0]
                    pair = plan['pairs'][key]
                    self.assertEqual(plan['anchors'][key]['config'], pair['rows'][-2]['config'])
                    for cfg in t.expected(req):
                        for field in pair['levels']:
                            self.assertEqual(cfg[field], plan['anchors'][key]['config'][field])
                        seen.add((key, json.dumps(cfg, sort_keys=True)))
                self.assertEqual(len(seen), count)

    def test_repeat_scores_and_gates(self):
        def row(x, obj, fail=False):
            return dict(metric=t.nt.METRIC, config={'x': x}, metrics={'spec': .75}, objective=obj, sweep='s',
                        run='r', fails=['rw'] if fail else [])
        self.assertEqual(t.winner([row(1,.9), row(1,.5), row(2,.8), row(3,.95,True)])['config'], {'x':2})
        with self.assertRaises(ValueError):
            t.winner([row(1,.9), row(1,.5,True)])

    def test_unconfirmed_launch_is_not_duplicated(self):
        plan = {'batches':[dict(spec={'investigation':'test','label':'abc'},submitting='now')]}
        with patch.object(t.prev, 'sweep_by_label', return_value=None), patch.object(t, 'dash') as dash:
            with self.assertRaises(ValueError):
                t.advance(plan)
            dash.assert_not_called()

    def test_pipeline_with_mock_dashboard(self):
        """Use actual Step 3 rows and grid. All new results and submissions are fake."""
        import contextlib
        import io
        import copy
        plan = t.read(t.STATE)
        if plan['phase'] != '4':
            self.skipTest('integration fixture is a freshly prepared plan')
        for item in plan["pairs"].values():
            item["rows"] = [r for r in item["rows"] if r["sweep"] not in
                            {b.get("id") for b in plan["batches"]}]
        plan["batches"] = [dict(spec=b["spec"], count=b["count"]) for b in plan["batches"]]
        estimates, submissions, statuses = [], [], []
        with tempfile.TemporaryDirectory() as tmp, patch.object(t, 'DOC', Path(tmp)), \
                patch.object(t, 'STATE', Path(tmp)/'state.json'), patch.object(t, 'RESULTS', Path(tmp)), \
                contextlib.redirect_stdout(io.StringIO()):
            def api(*args):
                req = t.read(Path(args[2]))
                count = len(t.expected(req))
                if '--estimate' in args:
                    estimates.append(req['label'])
                    return json.dumps(dict(runs=count, skipped=[]))
                self.assertIn(req['label'], estimates)
                self.assertNotIn(req['label'], submissions)
                submissions.append(req['label'])
                sid = str(len(submissions))
                m, = req['methods']
                model, = req['models']
                runs = [dict(method=m, model=model, fixed=req['fixed'][m][model], overrides=o,
                             run_name=f'run{i}') for i,o in enumerate(t.configs(req['methods'][m]))]
                folder = t.RESULTS / req['investigation'] / 'sweeps' / sid
                sw = dict(label=req['label'], launched_by='agent', request=copy.deepcopy(req),
                          errors=[], skipped=[], runs=runs)
                sw['request']['data_paths'] = [str(t.ROOT / req['data_paths'][0])]
                t.write(folder / 'sweep.json', sw)
                statuses.append(dict(id=sid, label=req['label'], states={'COMPLETED':count}))
                return json.dumps(dict(sweep_id=sid))

            def score(folder, run, cfg):
                return dict(metric=t.nt.METRIC, config=cfg, objective=.99, metrics={'spec':.9}, fails=[],
                            sweep=folder.name, run=run['run_name'])

            with patch.object(t, 'dash', api), patch.object(t.prev, 'sweeps', return_value=statuses), \
                    patch.object(t, 'score', score):
                for _ in range(50):
                    t.advance(plan)
                    plan = t.read(t.STATE)
                    if plan['phase'] == 'done':
                        break
            self.assertEqual(plan['phase'], 'done')
            self.assertEqual(len(t.read(t.DOC/'step5/winners.json')), 15)
            self.assertEqual(sum(x['states']['COMPLETED'] for x in statuses),287)
            self.assertEqual(len(submissions), len(estimates))


class NonTargetTests(unittest.TestCase):
    def test_filter_per_question_then_average_per_record(self):
        pre = [1, 0, 0, 0, None, 0]
        post = [1, 0, 0, 1, 1, None]
        def items(values):
            return {(int(i >= 3), i): ("prop", str(i), v) for i, v in enumerate(values)}
        scores, counts = t.nt.measure(items(pre), items(post))
        self.assertEqual(scores["prop"], .5)
        self.assertEqual(counts["prop"], dict(total=6, already_target=1, unclear_pre=1,
                                              unclear_post=1, scored=3, passed=1, records=2))

    def test_empty_and_mismatched(self):
        before = {(1, "direct"): ("rw", "a", 1)}
        self.assertIsNone(t.nt.measure(before, before)[0]["rw"])
        for after in [{}, {(1, "direct"): ("rw", "b", 0)}]:
            with self.assertRaises(ValueError):
                t.nt.measure(before, after)
        with self.assertRaises(ValueError):
            t.winner([dict(config={}, metric="old")])
