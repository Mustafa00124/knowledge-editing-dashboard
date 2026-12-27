"""Small tests plus integrity checks for an optionally supplied report."""
import json
import os
from statistics import pstdev
from pathlib import Path
import unittest

import pandas as pd

from analysis import common_cells, interval, rate, scenario


class MatchedAnalysis(unittest.TestCase):
    def test_direction_threshold_and_ties(self):
        from spread import direction
        t = direction(-4, [-3, -1, 0, 2, 6])
        self.assertEqual((t['same'], t['reversals'], t['ties']), (2, 2, 1))
        self.assertEqual((t['near'], t['smallReversals']), (3, 1))
        self.assertEqual((t['meanReversal'], t['maxReversal']), (4, 6))
        self.assertIsNone(direction(0, [1, 2])['meanReversal'])

    def test_scenario_ids_agree_with_analysis_plan(self):
        for sid, flags in enumerate(['111', '110', '100', '010', '000', '101', '011', '001'], 1):
            self.assertEqual(scenario(*map(int, flags)), sid)

    def test_missing_scores_and_record_weighting(self):
        frame = pd.DataFrame({'rid': pd.Categorical(['a', 'a', 'b', 'c']),
                              'post': [1, 1, 0, None]})
        x = rate(frame)
        self.assertEqual((x['hit'], x['n'], x['records']), (2, 3, 2))
        self.assertAlmostEqual(x['v'], 200/3, places=5)
        self.assertEqual(x['balanced'], 50)
        self.assertIsNone(rate(frame.iloc[-1:]))
        self.assertEqual(interval(frame, [1, 1, 1, 1]), [100., 100.])

    def test_incomplete_comparisons_and_duplicate_keys(self):
        frame = pd.DataFrame({'q': ['a', 'a', 'b'], 'format': ['open', 'mcq', 'mcq']})
        def paired(f):
            return common_cells(f, 'format', ['q'], ['open', 'mcq'])
        self.assertEqual(paired(frame).q.tolist(), ['a', 'a'])
        with self.assertRaises(ValueError):
            paired(pd.concat([frame, frame.iloc[:1]]))


@unittest.skipUnless(os.environ.get('HEADLINES_REPORT'), 'Set HEADLINES_REPORT for the reviewed dataset')
class ReviewedReport(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = json.loads(Path(os.environ['HEADLINES_REPORT']).read_bytes())
        cls.cards = {c['id']: c for section in cls.report['sections'] for c in section['cards']}

    def test_counts_and_charts(self):
        self.assertEqual((self.report['records'], self.report['edits'], self.report['runs']), (400, 16665, 48))
        self.assertEqual(sum(len(s['cards']) for s in self.report['sections']), len(self.cards))
        for card in self.cards.values():
            if card['id'].startswith(('peak-', 'editor-', 'assertions-', 'axioms-', 'roles-', 'concepts-', 'prop-', 'inv-', 'hints-', 'belief-', 'extra-', 'operations-')):
                continue
            with self.subTest(question=card['id']):
                self.assertTrue(card['question'].endswith('?') and card['answer'] and card['how'])
                self.assertTrue(card['verdict'].strip())
                self.assertNotEqual(card['verdict'], card['answer'])
                self.assertEqual(len(card['stats']), 3)
                self.assertTrue(card['views'])
                for view in card['views']:
                    self.assertTrue(view['rows'])
                    for row in view['rows']:
                        self.assertEqual(len(row['cells']), len(view['columns']))
                        for cell in row['cells']:
                            if not cell or 'unit' in view:
                                continue
                            self.assertTrue(0 < cell['records'] <= cell['n'])
                            self.assertTrue(0 <= cell['hit'] <= cell['n'])
                            self.assertAlmostEqual(cell['v'], 100 * cell['hit'] / cell['n'], places=5)

    def test_peak_hierarchy_and_cohorts(self):
        first = self.report['sections'][0]
        self.assertEqual(first['id'], 'peak')
        methods = self.report['sections'][1]
        self.assertEqual(methods['id'], 'by-method')
        individual = methods['cards'][1:]
        self.assertEqual(len(individual), 5)
        self.assertEqual({c['method'] for c in individual}, set(first['methods']))
        self.assertEqual(len(first['cards']), 9)
        for card in first['cards']:
            narrative = ' '.join([card['question'], card['verdict'], *card['notes']])
            for name in first['methods']:
                self.assertNotIn(name, narrative)
        for c in first['cards'] + individual:
            self.assertEqual(len(c['notes']), 3)
            self.assertTrue(c['verdict'] and c['question'].endswith('?'))
            for g in [c] + c['groups']:
                scores = g['values']
                self.assertIn(c['focus'], scores)
                self.assertTrue(all(0 <= value <= 100 for pair in scores.values() for value in pair))
                if 'method' not in c:
                    self.assertEqual(scores.keys(), g['winners'].keys())
                    for names in g['winners'].values():
                        self.assertTrue(names and set(names) <= set(first['methods']))
                if c['focus'] != 'overall':
                    continue
                for parent, children in [('general', ['invariance', 'reasoning']),
                                         ('overall', ['direct', 'general', 'locality']),
                                         ('reasoning', ['propositional', 'derived']),
                                         ('locality', ['unrelated_near', 'unrelated_far'])]:
                    for j in range(2):
                        if j == 0 and 'method' not in c:
                            self.assertLessEqual(scores[parent][j], sum(scores[k][j] for k in children)/len(children)+0.00002)
                            continue
                        self.assertAlmostEqual(scores[parent][j],
                            sum(scores[k][j] for k in children)/len(children), places=4)
        peak = self.cards['peak-summary']
        for key, (post, gold) in peak['values'].items():
            by_method = {c['method']: c['values'][key][0] for c in individual}
            self.assertEqual(post, max(by_method.values()))
            self.assertEqual(set(peak['winners'][key]), {m for m,v in by_method.items() if v == post})
            for c in individual:
                self.assertEqual(c['counts'], peak['counts'])
                self.assertEqual(c['values'][key][1], gold)
        self.assertEqual(peak['counts'], dict(records=347, questions=4353, pairs=9491, locality=1713))
        self.assertEqual([round(v, 1) for v in peak['values']['overall']], [85.3, 80.5])
        self.assertEqual(self.cards['peak-premise']['counts']['records'], 20)
        self.assertEqual((first['edit'], first['evaluation'], first['candidates']), ('MCQ', 'MCQ', 45))
        self.assertEqual(first['cards'][1]['id'], 'peak-edit')
        for axis in ('peak-edit', 'peak-fmtgroup'):
            card = self.cards[axis]
            self.assertEqual(card['counts'], dict(records=230, questions=2582, pairs=4742, locality=824))
            self.assertEqual(len(card['groups']), 3)
            for group in card['groups']:
                self.assertEqual(group['counts'], card['counts'])
                self.assertLessEqual(group['values']['overall'][0], card['values']['overall'][0])
                if group['name'] == 'MCQ':
                    self.assertEqual(group['values'], card['values'])
        self.assertEqual(len({g['values']['overall'][1] for g in self.cards['peak-edit']['groups']}), 1)
        self.assertNotIn('functional', self.cards['peak-op']['values'])

    def test_modality_cells(self):
        import base64
        import gzip
        from peak import FORMATS, METHODS
        cells = json.loads(gzip.decompress(base64.b64decode(self.report['modalities'])))
        self.assertEqual(set(cells) - {'axes'}, {a+'-'+b for a in FORMATS for b in FORMATS})
        for i, method in enumerate(METHODS):
            for key, values in self.cards['editor-' + method]['values'].items():
                scores = cells['choice-choice']['rows'][key]['All']
                for x, y in zip([scores[i], scores[5]], values):
                    self.assertAlmostEqual(x, y, places=4)
        for e in FORMATS:
            for f in FORMATS:
                cell = cells[e+'-'+f]
                self.assertEqual(len(cell['hints']), 7)
                for key in ['modus_ponens','modus_tollens','functional','propositional']:
                    self.assertEqual(cell['rows'][key]['All'], cells[e+'-choice']['rows'][key]['All'])
                for scores in cell['rows'].values():
                    for row in scores.values():
                        self.assertTrue(all(0 <= x <= 100.00001 for x in row[:6]))
                        self.assertTrue(0 < row[7] <= row[8] <= row[9])
                self.assertEqual(cell['grid']['overall']['All'][7], 230)
        self.assertEqual(cells['choice-choice']['rows']['overall']['All'][7], 347)

    def test_combined_modalities(self):
        import base64
        import gzip
        from combined import EDITS, FORMATS
        if 'combinedModalities' not in self.report:
            self.skipTest('Original single-format snapshot')
        cube = json.loads(gzip.decompress(base64.b64decode(self.report['combinedModalities'])))
        self.assertEqual(cube['editors'], ['FT', 'LoRA', 'LoCo', 'AlphaEdit'])
        self.assertEqual(len(set(cube['sourceRuns'])), 48)
        self.assertEqual(sum('_editq-combined_' in r for r in cube['sourceRuns']), 12)
        grids = [cube[e+'-'+f]['grid'] for e in EDITS for f in FORMATS]
        for metric in ['overall','general','invariance','reasoning','derived','locality','direct']:
            self.assertEqual(len({tuple(g[metric]['All'][7:]) for g in grids}), 1)
            for g in grids:
                self.assertIsNone(g[metric]['All'][4])
                self.assertTrue(all(0 <= v <= 100.00001 for v in g[metric]['All'][:4]))
        for g in grids:
            self.assertEqual(g['overall']['All'][7], cube['records'])
            for m in [0,1,2,3,5]:
                self.assertAlmostEqual(g['general']['All'][m],
                    (g['invariance']['All'][m]+g['reasoning']['All'][m])/2, places=4)
        for f in FORMATS:
            self.assertEqual(len({cube[e+'-'+f]['grid']['general']['All'][5] for e in EDITS}), 1)

    def test_question_modality(self):
        import base64
        import gzip
        from statistics import mean
        from peak import FORMATS
        cells = json.loads(gzip.decompress(base64.b64decode(self.report['modalities'])))

        def scores(e, f, key='overall', group='All'):
            return cells[e+'-'+f]['grid'][key][group]

        for key in ('overall','direct','invariance','reasoning','derived','locality'):
            counts = {tuple(scores(e,f,key)[7:]) for e in FORMATS for f in FORMATS}
            self.assertEqual(len(counts), 1)
            for f in FORMATS:
                self.assertEqual(len({scores(e,f,key)[5] for e in FORMATS}), 1)
        for f in FORMATS:
            self.assertEqual(max(FORMATS, key=lambda e:max(scores(e,f)[:5])), f)
        for group in cells['choice-choice']['grid']['overall']:
            for method in range(5) if group == 'All' else [None]:
                transfer = []
                for e in FORMATS:
                    pairs = [scores(e,f,group=group) for f in FORMATS if e != f]
                    transfer.append(mean(max(v[:5]) if method is None else v[method] for v in pairs))
                self.assertEqual(FORMATS[transfer.index(max(transfer))], 'open')
        off = [mean(max(scores(e,f)[:5]) for f in FORMATS if e != f) for e in FORMATS]
        self.assertEqual([round(x,1) for x in off], [75.3,64.0,53.9])

    def test_family_comparison(self):
        from peak import FAMILIES, FAMILY_METRICS
        card = self.report['sections'][1]['cards'][0]
        self.assertEqual(card['id'], 'editor-families')
        self.assertEqual(card['counts'], self.cards['peak-summary']['counts'])
        for k, pair in card['values'].items():
            samples = [[self.cards['editor-'+m]['values'][k][0] for m in family] for family in FAMILIES]
            for group, score in zip(samples, pair):
                self.assertAlmostEqual(sum(group)/len(group), score, places=4)
            if k in FAMILY_METRICS:
                for a in samples[0]:
                    for b in samples[1]:
                        self.assertTrue(a < b if k == 'locality' else a > b)
        for groups, stat, n in zip(card['groups'], card['spread'], [3,10,2,3]):
            self.assertEqual(len(groups), n)
            for i, k in enumerate(FAMILY_METRICS):
                gaps = [g['values'][k][0]-g['values'][k][1] for g in groups]
                self.assertEqual(stat['trends'][i]['same'], n)
                self.assertAlmostEqual(stat['sd'][i], pstdev(gaps), places=4)
        for g in card['groups'][2]:
            self.assertNotIn('functional', g['values'])

    def test_variation(self):
        for section in self.report['sections'][:6]:
            for card in section['cards']:
                if card['id'].startswith('hints-') or card['id'] == 'editor-families':
                    continue
                self.assertEqual(len(card['spread']), 3)
                for stat, n in zip(card['spread'], (3, 10, 2)):
                    if stat is None:
                        self.assertEqual(n, 2)
                        self.assertIn(card['id'], ('peak-premise', 'assertions-pre'))
                    else:
                        self.assertEqual(stat['n'], n)
                        for trend in stat['trends']:
                            if trend['reference']:
                                self.assertEqual(trend['same'] + trend['reversals'] + trend['ties'], n)
                            self.assertLessEqual(trend['smallReversals'], min(trend['near'], trend['reversals']))
                        self.assertTrue(all(v >= 0 for v in stat['sd']))
        for i, axis in enumerate(('model', 'topic', 'op')):
            values = [row['values']['overall'] for row in self.cards['peak-' + axis]['groups']]
            self.assertAlmostEqual(self.cards['peak-summary']['spread'][i]['sd'][0],
                                   pstdev(a-b for a,b in values), places=4)
            rows = self.cards['assertions-' + axis]['groups']
            for j in (0, 1):
                self.assertAlmostEqual(self.cards['assertions-summary']['spread'][i]['sd'][j],
                                       pstdev(r['peak'][j]-r['gold'][j] for r in rows), places=4)

    def test_axiom_comparisons(self):
        section = self.report['sections'][3]
        self.assertEqual(section['id'], 'axioms')
        self.assertEqual(len(section['cards']), 12)
        for card in section['cards']:
            if card['id'] == 'axioms-types' or card['id'].startswith('hints-'):
                continue
            self.assertEqual([len(rows) for rows in card['groups']], [3, 10, 2])
            self.assertEqual(card['counts']['records'], sum(x['counts']['records'] for x in card['sides']))
            rev, exp = card['groups'][2]
            self.assertTrue(all(x['pre'] is not None for x in rev['sides']))
            self.assertTrue(all(x['pre'] is None for x in exp['sides']))
            for i, metric in enumerate(('peak', 'gold')):
                a, b = card['sides']
                self.assertAlmostEqual(card['gap'][i], a[metric]-b[metric])
                for rows, stat in zip(card['groups'], card['spread']):
                    self.assertAlmostEqual(stat['sd'][i], pstdev(r['gap'][i] for r in rows), places=4)
        self.assertEqual(self.cards['axioms-pooled']['counts']['questions'], 1071)
        self.assertEqual(self.cards['axioms-relational']['sides'][0]['counts']['questions'], 54)
        chains = self.cards['axioms-roles']
        for i, key in enumerate(('roles-assertions', 'roles-axioms')):
            role = self.cards[key]
            self.assertEqual(chains['sides'][i], role['rows']['chain'])
            for axis, groups in enumerate(chains['groups']):
                for j, group in enumerate(groups):
                    self.assertEqual(group['sides'][i], role['groups'][axis][j]['rows']['chain'])
        self.assertEqual(chains['strict']['sides'][1], self.cards['roles-edits']['rows']['chain'])
        self.assertEqual([round(x, 1) for x in chains['gap']], [25.0, 55.4])

    def test_roles(self):
        section = self.report['sections'][4]
        self.assertEqual(section['id'], 'roles')
        a, r, edits, acquired = section['cards'][:4]
        self.assertEqual(section['overlap'], 253)
        self.assertEqual(acquired['counts']['pairs'], 354)
        self.assertEqual(acquired['verifiedCounts']['pairs'], 181)
        self.assertEqual(edits['directCounts']['pairs'], 243)
        for key, row in acquired['rows'].items():
            self.assertLessEqual(row['counts']['pairs'], r['rows'][key]['counts']['pairs'])
            self.assertLessEqual(acquired['verified'][key]['counts']['pairs'], row['counts']['pairs'])
            self.assertEqual(edits['direct'][key]['peak'], 100)
        self.assertEqual(a['rows']['chain']['counts']['questions'], 249)
        self.assertEqual(a['rows']['subproperty']['counts']['questions'], 2)
        for missing in ('inverse', 'symmetry'):
            self.assertIn(missing, a['names'])
            self.assertNotIn(missing, a['rows'])
        self.assertEqual(r['counts'], edits['counts'])
        self.assertEqual(r['rows']['chain']['counts']['questions'], 109)
        self.assertEqual(edits['rows']['chain']['counts']['questions'], 94)
        for c in section['cards'][:4]:
            self.assertEqual(sum(g['counts']['questions'] for g in c['rows'].values()),
                             c['counts']['questions'])
            self.assertTrue(all(s['pre'] is not None for s in c['groups'][2][0]['rows'].values()))
            self.assertTrue(all(s['pre'] is None for s in c['groups'][2][1]['rows'].values()))
        for c in (r, edits, acquired):
            self.assertEqual(len(c['comparisons']), 2)
            for stats, kind in [(c['spread'], 'inverse')] + [
                    (x['spread'], x['name'].lower()) for x in c['comparisons']]:
                for stat, groups in zip(stats, c['groups']):
                    for j, field in enumerate(('peak', 'gold')):
                        gaps = [g['rows'][kind][field]-g['rows']['chain'][field] for g in groups]
                        self.assertAlmostEqual(stat['sd'][j], pstdev(gaps), places=4)

    def test_concept_coverage(self):
        section = self.report['sections'][5]
        self.assertEqual(section['id'], 'concepts')
        a,t,edits = section['cards'][:3]
        self.assertNotIn('equivalence', a['rows'])
        self.assertEqual([r['counts'] for r in section['mix']],
                         [[60,120,60,0], [48,103,51,0], [62,147,122,80], [45,105,81,56]])
        for c in (a, t, edits):
            self.assertEqual(sum(r['counts']['questions'] for r in c['rows'].values()),
                             c['counts']['questions'])
            for stat, groups in zip(c['spread'], c['groups']):
                diff = [r['rows']['inheritance']['peak']-r['rows']['existential']['peak'] for r in groups]
                self.assertAlmostEqual(stat['sd'][0], pstdev(diff), places=4)
        left,right = section['balanced']
        self.assertEqual([round(right[k]-left[k],1) for k in ('peak','gold')],[15.4,21.2])

    def test_box_ranges(self):
        c = self.cards['axioms-types']
        self.assertEqual(len(c['rows']), 9)
        self.assertEqual([r['key'] for r in c['rows'][:2]], ['paraphrase', 'derived'])
        self.assertEqual(c['matched'][0]['counts'], c['matched'][1]['counts'])
        self.assertEqual(c['groups'][2][1]['rows'][0]['key'], 'derived')
        for row in c['rows'] + c['matched'] + [r for g in c['groups'][2] for r in g['rows']]:
            for i in range(2):
                values = [box[i] for box in row['boxes']]
                self.assertAlmostEqual(max(values)-min(values), row['span'][i])

    def test_assertion_baselines(self):
        self.assertEqual(self.report['sections'][1]['name'], 'Method rankings')
        section = self.report['sections'][2]
        self.assertEqual(section['id'], 'assertions')
        main = self.cards['assertions-summary']
        self.assertEqual(main['counts']['pairs'], 1004)
        matched = main['revision'][0]
        self.assertEqual(matched['counts']['pairs'], 573)
        self.assertEqual([round(v, 1) for v in matched['pre']], [91.2, 85.8])
        full = self.cards['assertions-pre']
        self.assertEqual(full['counts']['pairs'], 720)
        self.assertEqual([round(v, 1) for v in full['full'][0]['pre']], [75.6, 77.5])
        revision, expansion = self.cards['assertions-op']['groups']
        self.assertEqual(revision['pre'], matched['pre'])
        self.assertIsNone(expansion['pre'])
        for card in section['cards'][:6]:
            self.assertEqual(len(card['notes']), 3)
            for row in card.get('revision', []):
                self.assertEqual(len(row['pre']), 2)
        for group in ('groups', 'revision'):
            methods = self.cards['assertions-method'][group]
            for i in range(2):
                self.assertEqual(main[group][0]['peak'][i], max(row['peak'][i] for row in methods))
                self.assertTrue(all(row['gold'] == main[group][0]['gold'] for row in methods))

    def test_distributions_partition_their_samples(self):
        for key in ['paired', 'heatmap', 'expansion', 'old-answer']:
            for view in self.cards[key]['views']:
                for row in view['rows']:
                    cells = row['cells']
                    self.assertEqual({sum(c['hit'] for c in cells)}, {c['n'] for c in cells})
        for view in self.cards['scenarios']['views']:
            cells = [row['cells'][0] for row in view['rows']]
            self.assertEqual({sum(c['hit'] for c in cells)}, {c['n'] for c in cells})

    def test_same_denominator_across_edit_and_evaluation_formats(self):
        for view in self.cards['cross-format']['views']:
            self.assertEqual(len(view['rows']), 3)
            self.assertEqual(len(view['columns']), 3)
            self.assertEqual(len({c['n'] for r in view['rows'] for c in r['cells']}), 1)
        rows = self.cards['edit-formats']['views'][0]['rows']
        self.assertEqual(len({r['cells'][1]['hit'] for r in rows}), 1)
        self.assertEqual(len({c['n'] for r in rows for c in r['cells']}), 1)

    def test_hint_groups_recover_pooled_scores(self):
        card = self.cards['hints']
        rows = card['views'][0]['rows']
        self.assertEqual([r['cells'][0]['n'] for r in rows], [13127, 12625])
        pooled = next(v for v in card['views'] if v['name'] == 'Pooled · Operation')
        for col in range(4):
            for key in ('hit', 'n'):
                self.assertEqual(sum(r['cells'][col][key] for r in rows),
                                 sum(r['cells'][col][key] for r in pooled['rows']))

    def test_dl_hints(self):
        cards = [c for k,c in self.cards.items() if k.startswith('hints-')]
        self.assertEqual(len(cards), 7)
        for card in cards:
            self.assertTrue(card['verdict'] and card['caveat'])
            for row in card['rows']:
                matched = row['matched']
                if matched:
                    self.assertEqual(set(matched), {'p', 'r', 'b'})
                    self.assertEqual(len({(x['n'],x['plain']) for x in matched.values()}), 1)
                for key, probe in row['probes'].items():
                    self.assertAlmostEqual(probe['gain'], probe['hint']-probe['plain'], places=4)
                    self.assertLessEqual(probe['fixed'], probe['misses'])
                    if key.endswith('x'):
                        self.assertIsNone(probe['gold'])
                    for group in probe['groups']:
                        self.assertEqual(sum(x['n'] for x in group['rows']), probe['n'])
                        if group['stat']:
                            self.assertAlmostEqual(group['stat']['sd'][0], pstdev(x['gain'] for x in group['rows']), places=4)
        a,t,r = self.cards['hints-boxes']['rows']
        self.assertEqual([round(x['probes']['p']['gain'], 1) for x in (a,t,r)], [21.3,18.9,25.3])
        self.assertEqual(set(r['probes']), {'p','rx','bx'})
        for row in self.cards['hints-abox']['rows']:
            self.assertEqual(set(row['probes']), {'p','r'})
            for code, op in [('p','Expansion'), ('r','Revision')]:
                self.assertEqual([x['name'] for x in row['probes'][code]['groups'][2]['rows']], [op])
        for row,base in zip(self.cards['hints-acquired']['rows'], (a,t,r)):
            self.assertLess(row['probes']['p']['n'], base['probes']['p']['n'])

    def test_propositions(self):
        full, basic, matched = self.report['sections'][6]['cards']
        self.assertEqual(len(full['names']), 5)
        self.assertEqual(set(basic['names']), {'and', 'or', 'not'})
        for card in (full, basic, matched):
            self.assertEqual([stat['n'] for stat in card['spread']], [3, 10, 2, 3])
            for groups in card['groups']:
                for key in card['names']:
                    self.assertEqual(sum(g['rows'][key]['counts']['pairs'] for g in groups),
                                     card['rows'][key]['counts']['pairs'])
        for stat in full['spread']:
            self.assertEqual(stat['trends'][0]['same'], stat['n'])
        for row in matched['rows'].values():
            self.assertEqual(row['counts']['pairs'], 639)

    def test_invariance(self):
        overall, para, context, languages = self.report['sections'][7]['cards']
        for stat in overall['spread']:
            for trend in stat['trends']:
                self.assertEqual(trend['same'], stat['n'])
        self.assertEqual(round(overall['rows']['Invariance']['peak'], 1), 87.8)
        self.assertEqual([round(g['rows']['Without RBox']['peak'], 1)
                          for g in para['groups'][2]], [96.5, 96.5])
        for groups in context['groups']:
            for group in groups:
                a, b = group['rows'].values()
                self.assertEqual(a['counts'], b['counts'])
        self.assertEqual(sum(languages['rows'][k]['counts']['pairs'] for k in ('Spanish', 'Chinese')),
                         languages['counts']['pairs'])

    def test_operations(self):
        section = self.report['sections'][10]
        self.assertEqual(section['id'], 'operations')
        self.assertEqual(len(section['intervals']),16)
        self.assertEqual(len(section['cells']),9)
        for key,sides in section['cells'].items():
            for side in sides:
                self.assertNotIn('functional',side)
                self.assertEqual(side['shared'],side['invariance'])
                for i in range(6):
                    avg = sum(side[k]['All'][i] for k in ('direct','general','locality'))/3
                    self.assertAlmostEqual(side['overall']['All'][i],avg,places=4)
            for k,(lo,hi) in section['intervals'][key].items():
                a,b = [sum(side[k]['All'][:5])/5 for side in sides]
                self.assertTrue(lo < a-b < hi)
        self.assertEqual([s['overall']['All'][7] for s in section['cells']['choice-choice']],[168,179])

    def test_extra(self):
        cells = self.report['sections'][9]['cells']
        self.assertEqual(len(cells), 9)
        for cell in cells.values():
            for side in cell['records']:
                rows = side['overall']
                for i in range(6):
                    self.assertAlmostEqual(rows['All'][i], (rows['ABox'][i]+rows['TBox'][i])/2, places=4)
            a,b = cell['questions']
            self.assertEqual(a.keys(),b.keys())
            for g in a:
                self.assertEqual(a[g][7::2],b[g][7::2])
        default = cells['choice-choice']
        self.assertEqual([s['overall']['All'][7] for s in default['records']], [27,93])
        self.assertEqual(default['questions'][0]['All'][7],21)

    def test_belief_set_revision(self):
        section = self.report['sections'][8]
        self.assertEqual(section['id'], 'belief')
        self.assertEqual(len(section['cards']), 6)
        self.assertEqual(len(section['cells']), 9)
        default = section['cells']['choice-choice']
        self.assertEqual(default['complete']['All'][-1], 30)
        self.assertEqual(default['paired']['All'][-1], 45)
        self.assertEqual(round(max(default['derived']['All'][:5]),1), 60.4)
        self.assertEqual(round(default['derived']['All'][5],1), 39.6)
        for key, rows in section['cells'].items():
            if key.endswith('-open'):
                self.assertFalse(rows['joint'] or rows['first'])
                self.assertNotIn('paired', rows)
                self.assertNotIn('complete', rows)
                self.assertIn('openSet', rows)
            else:
                for direction in ('paired-first','paired-second'):
                    self.assertEqual(rows['paired']['All'][7:], rows[direction]['All'][7:])
                    for a, b in zip(rows['paired']['All'][:6], rows[direction]['All'][:6]):
                        self.assertLessEqual(a,b)
        for by_model in section['bias'].values():
            for rows in by_model.values():
                self.assertEqual(len({r[-1] for r in rows.values()}), 1)
                for false_yes, false_no, yes_twice, correct, n in rows.values():
                    self.assertLessEqual(yes_twice,false_yes)
                    self.assertLessEqual(yes_twice+correct,100.0001)
                    self.assertGreater(n,0)

    def test_reviewed_anchor_counts(self):
        dl = next(row for row in self.cards['gap']['views'][0]['rows'] if row['label'] == 'DL reasoning')
        self.assertEqual([(c['hit'], c['n']) for c in dl['cells']], [(13477, 45920), (24649, 45920)])
        s2 = self.cards['scenarios']['views'][0]['rows'][1]['cells'][0]
        self.assertEqual((s2['hit'], s2['n']), (4501, 25382))
        for key in ['propagation', 'old-answer']:
            self.assertEqual(sum(r['cells'][0]['n'] for r in self.cards[key]['views'][0]['rows']), s2['hit'])


if __name__ == '__main__':
    unittest.main()
