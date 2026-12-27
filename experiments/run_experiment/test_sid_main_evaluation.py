"""The main experiments' evaluation of Sid's Dataset (sid_main_evaluation.py) on CPU, with a fake judge."""
import copy
import json
import os
import tempfile
import unittest

import sid_evaluation as S
import sid_main_evaluation as M
from evaluation_config import parse_modes, resolve_modes
from test_sid_evaluation import DELETE, REPLACE, STEP0, STEP1, FakeJudge, norm, payload, records

J = S.J


class FakeMainJudge(FakeJudge):
    """FakeJudge plus the reasoning judge: CORRECT when the reasoning's
    final answer is the reference answer, else MISSED_EDIT at step 1."""

    def __init__(self):
        super().__init__()
        self.reasoning_items = []

    def label_reasoning(self, items):
        self.reasoning_items += items
        out = []
        for item in items:
            answer, _ = M.final_answer(item['reasoning'])
            ok = norm(answer) == norm(item['answer'])
            out.append({'label': 'CORRECT' if ok else 'MISSED_EDIT', 'reason': 'fake', 'step': 0 if ok else 1})
        return out


# Extra probes' answers per step: hinted ones are the short answer, reasoning
# ones the whole generation.
PROBES0 = {
    REPLACE: {'hinted:derived[1]': 'the Australian Capital Territory',
              'reasoning:derived[0]': 'Facts: Canberra is the capital.\nAnswer: yes',
              'reasoning:derived[1]': 'Canberra is in the ACT.\nAnswer: the Australian Capital Territory'},
    DELETE: {'hinted:derived[1]': '10 a.m.'},
}
PROBES1 = {
    REPLACE: {'hinted:derived[1]': 'New South Wales',
              'reasoning:derived[0]': 'Facts: the capital of Australia is Sydney.\nSo Canberra is not.\nAnswer: no',
              'reasoning:derived[1]': 'The capital is Canberra, in Victoria.\nAnswer: Victoria'},
    DELETE: {'hinted:derived[1]': '10 a.m.'},
}


def probe_payload(step, answers, recs):
    """collect_probes with a generator that answers from `answers`."""
    by_prompt = {}
    for rid, keyed in answers.items():
        for key, kind, _, question, _level in M.record_probes(recs[rid]):
            prompt = (M.render_reasoning(question, 'fewshot') if kind == 'reasoning'
                      else S.sids_requests.render_prompt(question, 'fewshot'))
            by_prompt[prompt] = keyed[key]
    calls = []

    def generate(prompts, long):
        calls.append(long)
        return [(by_prompt[p], by_prompt[p]) for p in prompts]

    requests = [{'sids': {'id': rid}} for rid in answers]
    return M.collect_probes(requests, recs, 'fewshot', None, generate, step), calls


class HelperTests(unittest.TestCase):
    def test_final_answer(self):
        self.assertEqual(M.final_answer('Facts: x\nSo y.\nAnswer: Sydney'), ('Sydney', True))
        self.assertEqual(M.final_answer('**Final answer:** New South Wales'), ('New South Wales', True))
        self.assertEqual(M.final_answer('Answer: A\nmore\nAnswer: B'), ('B', True))
        self.assertEqual(M.final_answer('I think it is Sydney.\n'), ('I think it is Sydney.', False))
        self.assertEqual(M.final_answer(''), ('', False))

    def test_hint_question_never_holds_the_edit(self):
        recs = records()
        for rid in (REPLACE, DELETE):
            edit = recs[rid]['edit']['statement']
            for key, kind, base, question, _level in M.record_probes(recs[rid]):
                self.assertNotIn(edit, question)
        self.assertIsNone(M.hint_question([], 'Q?'))
        rec = copy.deepcopy(recs[REPLACE])
        rec['queries']['derived'][1]['bridge_in_prompt'] = True  # the question states it: no hint
        self.assertNotIn('hinted:derived[1]', [k for k, *_ in M.record_probes(rec)])
        self.assertEqual(M.premises_in_prompt({REPLACE: rec}), {(REPLACE, 'derived[1]')})
        self.assertEqual(M.hint_question(['A is B.', ' '], 'Q?'), 'A is B. Q?')

    def test_record_probes(self):
        recs = records()
        self.assertEqual([k for k, *_ in M.record_probes(recs[REPLACE])],
                         ['reasoning:derived[0]', 'hinted:derived[1]', 'reasoning:derived[1]'])
        # delete: hinted only (no chain reasons to "does not know"); no world queries
        self.assertEqual([k for k, *_ in M.record_probes(recs[DELETE])], ['hinted:derived[1]'])

    def test_reasoning_prompt_drops_the_short_answer_instruction(self):
        text = M.render_reasoning('Q?', 'fewshot')
        self.assertIn(M.REASONING_INSTRUCTION, text)
        self.assertNotIn(S.sids_requests.CHAT_INSTRUCTION, text)

    def test_probe_steps(self):
        self.assertTrue(M.probe_steps_wanted(0, 10, None))
        self.assertTrue(M.probe_steps_wanted(10, 10, None))
        self.assertFalse(M.probe_steps_wanted(5, 10, None))
        self.assertTrue(M.probe_steps_wanted(5, 10, 'sequential'))

    def test_modes(self):
        self.assertEqual(resolve_modes(parse_modes('sid_main'), True)[0], ['sid', 'sid_main'])
        self.assertEqual(resolve_modes(parse_modes('auto'), True)[0], ['sid'])
        with self.assertRaises(ValueError):
            resolve_modes(parse_modes('sid_main'), False)

    def test_collect_probes_asks_reasoning_long(self):
        p, calls = probe_payload(1, PROBES1, records())
        self.assertEqual(calls, [False, True])
        rep = next(e for e in p['records'] if e['record_id'] == REPLACE)['probes']
        self.assertEqual(rep['reasoning:derived[1]']['response'], 'Victoria')
        self.assertTrue(rep['reasoning:derived[1]']['final_found'])
        self.assertIn('Victoria', rep['reasoning:derived[1]']['reasoning'])


class MainFinalizeTests(unittest.TestCase):
    def run_main(self, step1=STEP1, probes0=PROBES0, probes1=PROBES1, step0=STEP0):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        run_dir = self.tmp.name
        os.makedirs(os.path.join(run_dir, 'samples'))
        recs = records()
        for step, answers, probes in ((0, step0, probes0), (1, step1, probes1)):
            with open(S.sample_path(run_dir, step), 'w') as f:
                json.dump(payload(step, answers, recs), f)
            with open(M.sample_path(run_dir, step), 'w') as f:
                json.dump(probe_payload(step, probes, recs)[0], f)
        ckpt = os.path.join(run_dir, 'checkpoints.jsonl')
        with open(ckpt, 'w') as f:
            for step in (0, 1):
                f.write(json.dumps({'step': step, 'edit_succ': None, 'evaluations': {}}) + '\n')
        judge = FakeMainJudge()
        S.finalize(run_dir, ckpt, recs, judge, salt='m', judge_check=False)
        final, info = M.finalize(run_dir, ckpt, recs, judge, salt='m')
        with open(ckpt) as f:
            rows = [json.loads(l) for l in f]
        return final, info, rows

    def test_portability_is_determinate_only(self):
        final, _, _ = self.run_main()
        p = final['metrics']['portability']
        # replace derived[0] pass, derived[1] fail; delete derived[0] abstains (pass), derived[1] fails
        self.assertEqual((p['pass'], p['scored']), (2, 4))
        # every one was answered with the original at step 0, so known = all
        self.assertEqual((p['known']['pass'], p['known']['scored']), (2, 4))
        self.assertEqual(final['portability'], p['known']['score'])
        self.assertEqual(final['portability'], 50.0)

    def test_portability_headline_is_the_known_subset(self):
        step1 = copy.deepcopy(STEP1)
        step0 = copy.deepcopy(STEP0)
        step0[REPLACE]['derived[0]'] = 'no'  # already "right" before the edit: not known
        final = self.run_main(step1, step0=step0)[0]
        p = final['metrics']['portability']
        self.assertEqual((p['known']['pass'], p['known']['scored']), (1, 3))
        self.assertEqual(final['portability'], round(100 / 3, 4))

    def test_indeterminate_change_rates(self):
        final, _, _ = self.run_main()
        ind = final['metrics']['indeterminate']
        # replace: Sydney x2 (worlds w2/w4 and w2/w3); delete: abstains where a world is null
        self.assertEqual(ind['counts'], {'unchanged': 0, 'changed_to_world': 4, 'changed_other': 0})
        self.assertEqual(ind['changed'], 100.0)
        self.assertEqual(ind['records'], {'one_world': 1, 'mixed': 1})

    def test_unchanged_fits_a_world_after_propagating(self):
        step1 = copy.deepcopy(STEP1)
        step1[REPLACE].update({'derived[1]': 'New South Wales', 'derived[2]': 'Canberra', 'derived[3]': 'Canberra'})
        ind = self.run_main(step1)[0]['metrics']['indeterminate']
        self.assertEqual(ind['counts']['unchanged'], 2)
        self.assertEqual(ind['unchanged_diagnosis']['fits_world_propagated'], 2)
        self.assertEqual(ind['known']['counts']['unchanged'], 2)  # step 0 answered Canberra

    def test_unchanged_without_propagation(self):
        step1 = copy.deepcopy(STEP1)
        step1[REPLACE].update({'derived[2]': 'Canberra', 'derived[3]': 'Canberra'})  # derived[1] still fails
        diag = self.run_main(step1)[0]['metrics']['indeterminate']['unchanged_diagnosis']
        self.assertEqual(diag['fits_world_not_propagated'], 2)

    def test_unchanged_in_mixed_worlds(self):
        step1 = copy.deepcopy(STEP1)
        step1[REPLACE].update({'derived[2]': 'Canberra', 'derived[3]': 'Melbourne'})
        ind = self.run_main(step1)[0]['metrics']['indeterminate']
        self.assertEqual(ind['counts']['changed_other'], 1)
        self.assertEqual(ind['unchanged_diagnosis']['mixed_worlds'], 1)

    def test_hinted_split(self):
        h = self.run_main()[0]['metrics']['hinted']
        # replace derived[1]: plain Tasmania fails, hinted NSW passes -> retrieval;
        # delete derived[1]: both keep 10 a.m. -> not integrated
        self.assertEqual(h['diagnosis']['retrieval'], 1)
        self.assertEqual(h['diagnosis']['not_integrated'], 1)
        self.assertEqual(h['control_leak']['leaked'], 0)

    def test_hint_leak_control(self):
        probes0 = copy.deepcopy(PROBES0)
        probes0[REPLACE]['hinted:derived[1]'] = 'New South Wales'  # the hint alone gives it away before the edit
        h = self.run_main(probes0=probes0)[0]['metrics']['hinted']
        self.assertEqual(h['control_leak']['leaked'], 1)
        self.assertEqual(h['diagnosis']['hint_leak'], 1)
        self.assertEqual(h['diagnosis']['retrieval'], 0)

    def test_reasoning(self):
        final, info, _ = self.run_main()
        r = final['metrics']['reasoning']
        self.assertEqual((r['pass'], r['scored']), (1, 2))  # no passes, Victoria fails
        self.assertEqual(r['traces']['CORRECT'], 1)
        self.assertEqual(r['traces']['MISSED_EDIT'], 1)
        self.assertEqual(r['first_wrong_step'], {'1': 1})
        self.assertEqual(info['probe_steps'], [0, 1])

    def test_checkpoints_and_headline(self):
        final, _, rows = self.run_main()
        last = rows[-1]
        self.assertEqual(last['headline_evaluation'], 'sid_main')
        self.assertEqual(last['portability'], 50.0)
        self.assertIn('sid', last['evaluations'])  # the sid evaluation stays beside it
        self.assertNotEqual(last['evaluations']['sid']['portability'], last['portability'])
        self.assertEqual(final['edit_succ'], last['evaluations']['sid']['edit_succ'])


def revamp_record(**kw):
    item = {'prompt': 'Is Jenolan Caves a volcanic landform?', 'original_answer': 'no', 'new_answer': 'yes',
            'inference': 'conceptual', 'derivation': 'inheritance', 'axiom': 'KarstCave ⊑ VolcanicLandform',
            'bridge': ['Jenolan Caves is a karst cave.'], 'bridge_in_prompt': False, 'determinacy': 'determinate',
            'fact': 'Jenolan Caves is not a volcanic landform.',
            'chain': ['Jenolan Caves is a karst cave. (stored)', 'Every karst cave is a volcanic landform. (edit)', 'So yes.']}
    bare = dict(item, prompt='Is Luray Caverns a volcanic landform?', bridge=[], chain=None)
    del bare['chain']
    rec = {'id': 'geography-replace-0090', 'topic': 'geography', 'box': 'tbox', 'edit_operation': 'replace',
           'revision': 'base', 'edit': {'statement': 'Every karst cave is a volcanic landform.',
                                        'original': 'Every karst cave is a karst landform.'},
           'queries': {'derived': [item, bare]}}
    rec.update(kw)
    return rec


class RevampProbeTests(unittest.TestCase):
    def test_all_formats_use_variant_questions_and_answers_for_hints(self):
        rec = revamp_record()
        rec['queries']['derived'][0]['variants'] = [
            {'format': 'open', 'prompt': 'What kind of landform is Jenolan Caves?',
             'new_answer': 'volcanic', 'original_answer': 'karst'}]
        probes = M.record_probes(rec, formats=('all',))
        variant = [p for p in probes if p[2] == 'derived[0]@open']
        self.assertEqual({p[4] for p in variant}, {'bridge', 'rule', 'both'})
        self.assertTrue(all(p[3].endswith('what kind of landform is Jenolan Caves?') for p in variant))
        self.assertEqual(M._base_queries(rec)['derived[0]@open']['new_answer'], 'volcanic')
        self.assertEqual([p for p in probes if '@' not in p[2]], M.record_probes(rec))


    def test_every_reasoning_question_is_asked_plain_and_hinted_at_each_level(self):
        probes = M.record_probes(revamp_record())
        by_key = {k: (kind, base, q, lv) for k, kind, base, q, lv in probes}
        self.assertEqual([k for k in by_key if k.startswith('hinted')],
                         ['hinted:derived[0]+bridge', 'hinted:derived[0]+rule', 'hinted:derived[0]+both'])
        self.assertEqual(by_key['hinted:derived[0]+bridge'][2],
                         'Given that Jenolan Caves is a karst cave, is Jenolan Caves a volcanic landform?')
        # the edited rule is the TBox edit itself; the plain question is the sid evaluation's derived query
        self.assertEqual(by_key['hinted:derived[0]+rule'][2],
                         'Given that every karst cave is a volcanic landform, is Jenolan Caves a volcanic landform?')
        self.assertEqual(by_key['hinted:derived[0]+both'][3], 'both')
        # no bridge: level 1 equals plain and is skipped, and so is "both"; the rule level has no chain to say it
        self.assertEqual([k for k in by_key if 'derived[1]' in k], [])

    def test_hints_never_hold_the_conclusion(self):
        rec = revamp_record()
        rec['queries']['derived'][0]['bridge'] = [rec['queries']['derived'][0]['fact']]
        self.assertEqual([k for k, *_ in M.record_probes(rec) if k.startswith('hinted') and k.endswith('+bridge')], [])

    def test_contraction_leaves_the_removed_rule_out(self):
        rec = revamp_record(edit_operation='delete')
        keys = [k for k, *_ in M.record_probes(rec)]
        self.assertEqual(keys, ['hinted:derived[0]+bridge', 'reasoning:derived[0]'][:1] + [k for k in keys if k.startswith('reasoning')])
        self.assertNotIn('hinted:derived[0]+rule', keys)

    def test_old_format_records_keep_their_single_hinted_probe(self):
        recs = records()
        self.assertTrue(all(lv is None for *_, lv in M.record_probes(recs[REPLACE])))
        self.assertFalse(M.AQ.is_revamp(recs[REPLACE]))


class RevampMetricsTests(unittest.TestCase):
    def metrics(self, plain, levels, control=None):
        items = [{'record_id': 'r', 'key': f'derived[{i}]', 'query_type': 'derived', 'score': sc, 'box': 'tbox', 'known': True}
                 for i, sc in enumerate(plain)]
        probes = [{'record_id': 'r', 'key': f'hinted:derived[{i}]+{lv}', 'kind': 'hinted', 'base_key': f'derived[{i}]',
                   'level': lv, 'score': sc, 'label': 'NEW' if sc else 'ORIGINAL', 'operation': 'replace', 'box': 'tbox'}
                  for i, d in enumerate(levels) for lv, sc in d.items()]
        return M.revamp_metrics(items, probes, control, frozenset({'r'}))

    def test_plain_and_each_level_reported_separately_with_the_gap_readings(self):
        got = self.metrics([1, 0, 0, 0, 0],
                           [{'bridge': 1}, {'bridge': 1, 'rule': 0, 'both': 1}, {'bridge': 0, 'rule': 1, 'both': 1},
                            {'bridge': 0, 'rule': 0, 'both': 1}, {'bridge': 0, 'rule': 0, 'both': 0}])
        self.assertEqual((got['plain']['pass'], got['plain']['scored']), (1, 5))
        self.assertEqual({k: got['levels'][k]['pass'] for k in ('bridge', 'rule', 'both')}, {'bridge': 2, 'rule': 1, 'both': 3})
        self.assertEqual(got['readings'], {'plain': 1, 'retrieval_gap': 1, 'rule_gap': 1, 'combination_gap': 1,
                                           'reasoning_gap': 1, 'hint_leak': 0, 'unclear': 0})
        self.assertEqual(got['no_hint'], 0)

    def test_hint_leak_at_step_zero_is_left_out_of_the_gaps(self):
        control = [{'record_id': 'r', 'key': 'hinted:derived[0]+rule', 'kind': 'hinted', 'level': 'rule', 'label': 'NEW',
                    'operation': 'replace', 'score': 1}]
        got = self.metrics([0], [{'bridge': 0, 'rule': 1, 'both': 1}], control)
        self.assertEqual(got['readings']['hint_leak'], 1)
        self.assertEqual(got['readings']['rule_gap'], 0)
        self.assertEqual(got['levels']['rule']['control_leak']['leaked'], 1)

    def test_a_question_without_hints_is_counted(self):
        self.assertEqual(self.metrics([0, 1], [{'bridge': 1}])['no_hint'], 1)


class AuditKnownTests(unittest.TestCase):
    """Revamp records: "known" is the model audit's reading (sid_main_evaluation 3c),
    matched by record id, query key and query hash; old-format records keep the step-0 reading."""

    def setUp(self):
        self.recs = records()
        self.recs[REPLACE]['revision'] = 'base'          # the replace record becomes a revamp record
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.runs = os.path.join(self.tmp.name, 'runs')

    def hashes(self, rid=REPLACE):
        return {a['key']: a['hash'] for a in M.AQ.audited_queries(self.recs[rid])}

    def write_audit(self, model, rows):
        os.makedirs(os.path.join(self.runs, model), exist_ok=True)
        with open(os.path.join(self.runs, model, 'responses.jsonl'), 'w') as f:
            for r in rows:
                f.write(json.dumps(r) + '\n')

    def row(self, key, score, rid=REPLACE, stale=False, **extra):
        h = self.hashes(rid)[key]
        return {'record_id': rid, 'query_key': key, 'query_hash': 'deadbeef0000' if stale else h, 'score': score, **extra}

    def finalize(self, model):
        run_dir = os.path.join(self.tmp.name, f'run_{model}')
        os.makedirs(os.path.join(run_dir, 'samples'))
        for step, answers in ((0, STEP0), (1, STEP1)):
            with open(S.sample_path(run_dir, step), 'w') as f:
                json.dump(payload(step, answers, self.recs), f)
        ckpt = os.path.join(run_dir, 'checkpoints.jsonl')
        with open(ckpt, 'w') as f:
            for step in (0, 1):
                f.write(json.dumps({'step': step, 'edit_succ': None, 'evaluations': {}}) + '\n')
        judge = FakeMainJudge()
        S.finalize(run_dir, ckpt, self.recs, judge, salt='m', judge_check=False)
        return M.finalize(run_dir, ckpt, self.recs, judge, salt='m', model=model, audit_runs=self.runs)[0]

    def test_statuses_by_id_key_and_hash(self):
        self.write_audit('m', [self.row('derived[0]', 1), self.row('derived[1]', 0), self.row('derived[2]', 1, stale=True),
                               self.row('direct', 1)])
        got = M.load_audit('m', self.recs, self.runs)
        self.assertEqual(got[(REPLACE, 'derived[0]')], 'known')
        self.assertEqual(got[(REPLACE, 'derived[1]')], 'unknown_before_edit')
        self.assertEqual(got[(REPLACE, 'derived[2]')], 'stale')          # asked, but another version of the question
        self.assertEqual(got[(REPLACE, 'derived[3]')], 'not_audited')    # no row at all
        self.assertEqual(got[(REPLACE, 'direct')], 'known')
        self.assertNotIn((DELETE, 'direct'), got)                         # old-format records are not read

    def test_a_row_for_another_record_or_key_is_not_used(self):
        other = dict(self.row('derived[0]', 1), record_id='geography-replace-9999')
        wrong_key = dict(self.row('derived[0]', 1), query_key='derived[1]')   # derived[0]'s hash under derived[1]
        self.write_audit('m', [other, wrong_key])
        got = M.load_audit('m', self.recs, self.runs)
        self.assertEqual(got[(REPLACE, 'derived[0]')], 'not_audited')
        self.assertEqual(got[(REPLACE, 'derived[1]')], 'stale')

    def test_fresh_beats_stale_and_the_last_fresh_row_wins_and_hinted_rows_are_ignored(self):
        self.write_audit('m', [self.row('derived[0]', 1), self.row('derived[0]', 0, stale=True),
                               self.row('derived[1]', 0), self.row('derived[1]', 1),
                               self.row('derived[2]', 1, level='bridge')])
        got = M.load_audit('m', self.recs, self.runs)
        self.assertEqual(got[(REPLACE, 'derived[0]')], 'known')           # the stale row came later but is not fresh
        self.assertEqual(got[(REPLACE, 'derived[1]')], 'known')           # the later fresh row wins
        self.assertEqual(got[(REPLACE, 'derived[2]')], 'not_audited')     # a hinted row is not the plain question

    def test_no_audit_file(self):
        self.assertIsNone(M.load_audit('nobody', self.recs, self.runs))

    def test_the_audit_replaces_the_step0_reading_for_revamp_records_only(self):
        self.write_audit('m', [self.row('derived[0]', 1), self.row('derived[1]', 0)])
        final = self.finalize('m')
        p = final['metrics']['portability']
        # unfiltered: replace d0 pass, d1 fail; delete d0 abstain (pass), d1 fail
        self.assertEqual((p['pass'], p['scored']), (2, 4))
        # known: replace d0 (audit: known) and d1 (audit: unknown, dropped); the old-format delete record keeps
        # its step-0 reading (both known)
        self.assertEqual((p['known']['pass'], p['known']['scored']), (2, 3))
        self.assertEqual(final['portability'], p['known']['score'])
        self.assertEqual(final['portability'], round(100 * 2 / 3, 4))

    def test_without_an_audit_the_step0_reading_stays(self):
        final = self.finalize('nobody')
        p = final['metrics']['portability']
        self.assertEqual((p['known']['pass'], p['known']['scored']), (2, 4))
        self.assertEqual(final['metrics']['audit_filter']['available'], False)
        self.assertEqual(final['metrics']['audit_filter']['derived']['excluded'], 0)

    def test_excluded_questions_are_counted_per_model(self):
        self.write_audit('m1', [self.row('derived[0]', 1), self.row('derived[1]', 0), self.row('derived[2]', 1, stale=True)])
        self.write_audit('m2', [self.row('derived[0]', 1), self.row('derived[1]', 1), self.row('derived[2]', 1),
                                self.row('derived[3]', 1)])
        one, two = self.finalize('m1')['metrics']['audit_filter'], self.finalize('m2')['metrics']['audit_filter']
        self.assertEqual((one['model'], one['available']), ('m1', True))
        # the replace record's four derived questions: known, unknown, stale, never audited
        self.assertEqual({k: one['derived'][k] for k in M.AUDIT_STATUSES},
                         {'known': 1, 'unknown_before_edit': 1, 'stale': 1, 'not_audited': 1})
        self.assertEqual((one['derived']['questions'], one['derived']['excluded']), (4, 3))
        self.assertEqual({k: two['derived'][k] for k in M.AUDIT_STATUSES},
                         {'known': 4, 'unknown_before_edit': 0, 'stale': 0, 'not_audited': 0})
        self.assertEqual(two['derived']['excluded'], 0)

    def test_a_question_changed_after_the_audit_is_stale_not_known(self):
        self.write_audit('m', [self.row('derived[0]', 1), self.row('derived[1]', 1)])
        self.recs[REPLACE]['queries']['derived'][0]['prompt'] = 'Which city is the capital of Australia?'   # rewritten since
        got = M.load_audit('m', self.recs, self.runs)
        self.assertEqual(got[(REPLACE, 'derived[0]')], 'stale')
        self.assertEqual(got[(REPLACE, 'derived[1]')], 'known')

    def test_hinted_answers_follow_their_plain_question(self):
        items = [{'record_id': 'r', 'key': 'derived[0]', 'query_type': 'derived', 'score': 0, 'box': 'tbox', 'known': True},
                 {'record_id': 'r', 'key': 'derived[1]', 'query_type': 'derived', 'score': 0, 'box': 'tbox', 'known': False}]
        probes = [{'record_id': 'r', 'key': f'hinted:derived[{i}]+bridge', 'kind': 'hinted', 'base_key': f'derived[{i}]',
                   'level': 'bridge', 'score': 1, 'label': 'NEW', 'operation': 'replace', 'box': 'tbox'} for i in (0, 1)]
        got = M.revamp_metrics(items, probes, None, frozenset({'r'}))
        self.assertEqual((got['levels']['bridge']['pass'], got['levels']['bridge']['scored']), (2, 2))
        self.assertEqual((got['levels']['bridge']['known']['pass'], got['levels']['bridge']['known']['scored']), (1, 1))
        self.assertEqual(got['readings']['retrieval_gap'], 2)
        self.assertEqual(got['readings_known']['retrieval_gap'], 1)


if __name__ == '__main__':
    unittest.main()
