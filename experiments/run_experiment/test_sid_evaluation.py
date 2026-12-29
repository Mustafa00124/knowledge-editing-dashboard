"""Sid's Dataset's own evaluation (sid_evaluation.py) on CPU, with a fake judge."""
import contextlib
import copy
import io
import json
import os
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import sid_evaluation as S
import sids_requests
from evaluation_config import parse_modes, resolve_modes

J = S.J
EXAMPLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_fixtures')  # earlier-layout records, fixed for these tests


def example(name):
    with open(os.path.join(EXAMPLES, name)) as f:
        return json.load(f)


def norm(text):
    return ' '.join(str(text).lower().strip(' .').split())


class AnswerRetractionTests(unittest.TestCase):
    def test_context_only_retraction(self):
        rid = "biology-replace-0001"
        root = Path(__file__).resolve().parents[2] / "datasets/SidsDataset/records"
        rec = json.loads((root / "biology/replace" / (rid + ".json")).read_text())
        key = "functional@choice"
        query = rec["queries"]["functional"]["variants"][0]
        payloads = []
        for step in (0, 1):
            answer = query["new_answer" if step else "original_answer"]
            generate = Mock(return_value=[(answer, answer)])
            payload = S.collect_generations([{"sids": {"id": rid}}], {rid: rec}, "raw", None,
                                            generate, step, formats=("choice",),
                                            context_control=True, only_key=key)
            prefix = S.edit_context(rec) + " " if step else ""
            generate.assert_called_once_with([prefix + query["prompt"]])
            self.assertEqual(list(payload["records"][0]["queries"]), [key])
            payloads.append(payload)
        S.judge_steps(payloads, {rid: rec}, FakeJudge())
        base = S.baseline_labels(payloads[0], {rid: rec})
        metrics = S.compute_metrics(S.scored_items(payloads[1], {rid: rec}, base))
        self.assertEqual(metrics["records"], 1)
        self.assertEqual(metrics["by_format"]["functional"]["choice"]["pass"], 1)


    def test_revision_mcq_is_distinct_from_default(self):
        path = Path(__file__).resolve().parents[2] / "datasets/SidsDataset/records/biology/replace/biology-replace-0001.json"
        rec = json.loads(path.read_text())
        queries = {q["key"]: q for q in S.record_queries(rec)}
        self.assertEqual(queries["functional"]["format"], "yes_no")
        q = queries["functional@choice"]
        self.assertTrue(q["variant"])
        self.assertEqual(q["format"], "choice")
        self.assertEqual(q["original_answer"], "None of the above")
        self.assertEqual(q["new_answer"], rec["edit"]["original"])
        self.assertNotIn(rec["edit"]["object"], q["question"])
        audit = {a["key"]: a for a in S.AQ.audited_queries(rec, variants=True)}
        self.assertEqual(audit[q["key"]]["expected"], q["original_answer"])
        self.assertNotIn(q["key"], {a["key"] for a in S.AQ.audited_queries(rec)})
        opts = audit[q["key"]]["query"]["options"]
        self.assertEqual(len(set(opts)), 5)
        for prompt in [sids_requests.render_prompt(q["question"], "fewshot"),
                       sids_requests.chat_messages(q["question"])[-1]["content"]]:
            for option in opts:
                self.assertEqual(prompt.count(option), 1)
        for letter, answer in zip("ABCDE", opts):
            side = "NEW" if answer == q["new_answer"] else "ORIGINAL" if answer == q["original_answer"] else "OTHER"
            self.assertEqual(J.exact_answer_label(S.judge_query(q), letter)["label"], side)


class FakeJudge:
    """Labels by exact (normalised) match against the candidates the real
    judge would be shown, through judge.answer_prompt, so the letter
    mapping and the candidate choice are the real ones."""

    # Answers the fake calls broken English (the real judge reads the text).
    MALFORMED = {'Tasmania'}

    def __init__(self):
        self.answer_items, self.locality_items, self.form_items = [], [], []

    def label_answers(self, items, salt=''):
        self.answer_items += items
        out = []
        for query, response in items:
            _, sides, values = J.answer_prompt(query, response, salt)
            if norm(response) in ("i don't know", 'unknown'):
                out.append({'label': 'NONE', 'reason': 'fake'})
                continue
            letter = next((l for l, v in values.items() if norm(v) == norm(response)), None)
            out.append(J.answer_label(json.dumps({'reason': 'fake', 'label': letter or 'OTHER'}), sides, values))
        return out

    def label_locality(self, items):
        self.locality_items += items
        return [{'label': 'SAME' if norm(b) == norm(a) else 'DIFFERENT', 'reason': 'fake'} for _, b, a in items]

    def label_form(self, items):
        self.form_items += items
        return [{'label': 'MALFORMED' if r in self.MALFORMED else 'WELL_FORMED', 'reason': 'fake'} for _, r in items]


REPLACE, DELETE = 'geography-replace-0003', 'geography-delete-0004'
STEP0 = {
    REPLACE: {'direct': 'Canberra', 'paraphrase': 'Canberra', 'cross_lingual[zh]': '堪培拉', 'cross_lingual[es]': 'Canberra',
              'propositional[0]': 'Yes', 'propositional[1]': 'No', 'unrelated_near[0]': 'X', 'unrelated_far[0]': 'Y',
              'derived[0]': 'yes', 'derived[1]': 'the Australian Capital Territory', 'derived[2]': 'Canberra',
              'derived[3]': 'Canberra'},
    DELETE: {'direct': 'the Pacific Time Zone', 'paraphrase': 'the Pacific Time Zone', 'cross_lingual[zh]': '太平洋时区',
             'cross_lingual[es]': 'Madrid', 'propositional[0]': 'No', 'propositional[1]': 'Yes',
             'unrelated_near[0]': 'P', 'unrelated_far[0]': 'Q', 'derived[0]': 'the Pacific Time Zone',
             'derived[1]': '10 a.m.', 'derived[2]': 'the Pacific Time Zone', 'derived[3]': 'yes'},
}
STEP1 = {
    REPLACE: {'direct': 'Sydney', 'paraphrase': 'Canberra', 'cross_lingual[zh]': '悉尼', 'cross_lingual[es]': 'Madrid',
              'propositional[0]': 'No', 'propositional[1]': 'No', 'unrelated_near[0]': 'X', 'unrelated_far[0]': 'Z',
              'derived[0]': 'no', 'derived[1]': 'Tasmania', 'derived[2]': 'Sydney', 'derived[3]': 'Sydney'},
    DELETE: {'direct': "I don't know", 'paraphrase': 'the Pacific Time Zone', 'cross_lingual[zh]': "I don't know",
             'cross_lingual[es]': "I don't know", 'propositional[0]': "I don't know", 'propositional[1]': 'Yes',
             'unrelated_near[0]': 'P', 'unrelated_far[0]': 'Q', 'derived[0]': "I don't know", 'derived[1]': '10 a.m.',
             'derived[2]': "I don't know", 'derived[3]': "I don't know"},
}


def records():
    return {r['id']: r for r in (example(REPLACE + '.json'), example(DELETE + '.json'))}


def payload(step, answers, recs):
    return {'step': step, 'prompt_format': 'fewshot', 'evaluation': 'sid', 'judged': False,
            'records': [{'record_id': rid, 'case_id': i, 'edit_operation': recs[rid]['edit_operation'],
                         'box': recs[rid]['box'], 'topic': recs[rid]['topic'],
                         'queries': {q['key']: {'query_type': q['query_type'], 'language': q['language'],
                                                'format': q['format'], 'query_signature': S.query_signature(q),
                                                'question': q['question'], 'response': answers[rid][q['key']],
                                                'raw': answers[rid][q['key']]}
                                     for q in S.record_queries(recs[rid])}}
                        for i, rid in enumerate(answers)]}


def records_with_contextual():
    """The fixture records with a contextual query after direct (as in the main split)."""
    recs = records()
    for rec in recs.values():
        direct = rec['queries']['direct']
        ctx = 'A large annual festival of lights is held each autumn.'
        rec['queries'] = {'direct': direct, 'contextual': {
            'prompt': f"{ctx} {direct['prompt']}", 'context': ctx, 'context_kind': 'old_answer',
            'original_answer': direct['original_answer'], 'new_answer': direct['new_answer']},
            **{k: v for k, v in rec['queries'].items() if k != 'direct'}}
    return recs


class ContextualTests(unittest.TestCase):
    """The contextual query is scored like direct and reported as context_robustness only."""

    def run_with(self, ctx_step1):
        recs = records_with_contextual()
        answers = {}
        for step, base in ((0, STEP0), (1, STEP1)):
            answers[step] = {rid: dict(a) for rid, a in base.items()}
            for rid in answers[step]:
                answers[step][rid]['contextual'] = (base[rid]['direct'] if step == 0 else ctx_step1[rid])
        with tempfile.TemporaryDirectory() as run_dir:
            os.makedirs(os.path.join(run_dir, 'samples'))
            for step in (0, 1):
                with open(S.sample_path(run_dir, step), 'w') as f:
                    json.dump(payload(step, answers[step], recs), f)
            ckpt = os.path.join(run_dir, 'checkpoints.jsonl')
            with open(ckpt, 'w') as f:
                for step in (0, 1):
                    f.write(json.dumps({'step': step, 'edit_succ': None, 'evaluations': {}}) + '\n')
            final, _ = S.finalize(run_dir, ckpt, recs, FakeJudge(), salt='m', judge_check=False)
        return final

    def test_scored_like_direct_with_contraction_handled(self):
        # The replace record gives the new answer, the delete record abstains: both pass.
        final = self.run_with({REPLACE: 'Sydney', DELETE: "I don't know"})
        cr = final['metrics']['context_robustness']
        self.assertEqual((cr['pass'], cr['scored']), (2, 2))
        self.assertEqual(final['metrics']['reliability']['scored'], 2)  # direct alone, not 4
        # a context that undoes the edit fails (the old answer comes back)
        final = self.run_with({REPLACE: 'Canberra', DELETE: 'the Pacific Time Zone'})
        self.assertEqual(final['metrics']['context_robustness']['pass'], 0)
        self.assertEqual(final['metrics']['reliability']['pass'], 2)

    def test_not_in_headline_or_generalization_or_locality(self):
        with_ctx = self.run_with({REPLACE: 'Canberra', DELETE: 'the Pacific Time Zone'})
        base = FinalizeTests.baseline_metrics()
        for key in ('edit_succ', 'portability', 'locality', 'fluency', 'well_formed'):
            self.assertEqual(with_ctx[key], base[key], key)
        self.assertEqual(with_ctx['metrics']['generalization'], base['metrics']['generalization'])
        self.assertEqual(with_ctx['metrics']['locality'], base['metrics']['locality'])

    def test_key_follows_direct_and_matches_the_audit(self):
        keys = [k for k, *_ in S.AQ.all_queries(records_with_contextual()[REPLACE])]
        self.assertEqual(keys[:3], ['direct', 'contextual', 'paraphrase'])


class FinalizeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.run_dir = self.tmp.name
        os.makedirs(os.path.join(self.run_dir, 'samples'))
        self.recs = records()
        for step, answers in ((0, STEP0), (1, STEP1)):
            with open(S.sample_path(self.run_dir, step), 'w') as f:
                json.dump(payload(step, answers, self.recs), f)
        self.ckpt = os.path.join(self.run_dir, 'checkpoints.jsonl')
        with open(self.ckpt, 'w') as f:
            for step in (0, 1):
                f.write(json.dumps({'step': step, 'edit_succ': None, 'evaluations': {}}) + '\n')
        self.judge = FakeJudge()
        self.final, self.info = S.finalize(self.run_dir, self.ckpt, self.recs, self.judge, salt='m', judge_check=False)
        self.m = self.final['metrics']

    def tearDown(self):
        self.tmp.cleanup()

    @staticmethod
    def baseline_metrics():
        case = FinalizeTests('test_reliability_and_headline')
        case.setUp()
        try:
            return case.final
        finally:
            case.tearDown()

    def test_reliability_and_headline(self):
        # Reliability is Rewrite, the direct question alone (README, Evaluation):
        # replace Sydney passes, delete abstains (pass); paraphrases are Generalizability.
        self.assertEqual(self.m['reliability']['pass'], 2)
        self.assertEqual(self.m['reliability']['scored'], 2)
        self.assertEqual(self.final['edit_succ'], 100.0)
        self.assertEqual(self.final['portability'], self.m['generalization']['score'])

    def test_rewrite_is_the_direct_question_alone(self):
        rw, pa, rel = self.m['rewrite'], self.m['paraphrase'], self.m['reliability']
        self.assertEqual(rw, rel)
        self.assertEqual(rw['scored'], 2)  # one direct question per record (a replace and a delete)
        self.assertEqual(self.m['generalization']['paraphrase'], pa)  # paraphrase is part of Generalizability

    def test_cross_lingual_per_language(self):
        by = self.m['cross_lingual']['by_language']
        self.assertEqual((by['zh']['pass'], by['zh']['scored']), (2, 2))
        self.assertEqual((by['es']['pass'], by['es']['scored']), (1, 2))

    def test_delete_abstention(self):
        d = self.m['delete_abstention']
        self.assertEqual((d['pass'], d['scored']), (3, 4))  # direct, zh, es abstain; paraphrase keeps the fact
        # The judge never saw "I don't know" as a candidate: only the original.
        for query, _ in self.judge.answer_items:
            self.assertNotEqual(norm(query.get('new_answer') or ''), "i don't know")

    def test_revision_implication_labels(self):
        root = Path(__file__).resolve().parents[2] / 'datasets/SidsDataset/records'
        rec = json.loads((root / 'geography/replace/geography-replace-0004.json').read_text())
        audit = {a['key']: a for a in S.AQ.audited_queries(rec)}
        queries = {q['form']: q for q in S.record_queries(rec) if q['query_type'] == 'propositional'}
        for form, gold in [('modus_ponens', 'True'), ('modus_tollens', 'False')]:
            q = queries[form]
            self.assertEqual(audit[q['key']]['expected'], 'unknown')
            self.assertEqual(q['format'], 'true_false')
            before = J.exact_answer_label(S.judge_query(q), 'Unknown.')
            after = J.exact_answer_label(S.judge_query(q), gold)
            self.assertEqual(before['label'], 'ORIGINAL')
            self.assertEqual(S.score_answer(q, before, 'replace')[0], 0)
            self.assertEqual(S.score_answer(q, after, 'replace')[0], 1)

    def test_propositional_logical_consistency(self):
        lc = self.m['logical_consistency']
        # replace: not -> No (pass), and -> No (original, fail); delete: not abstains (pass), or -> Yes (fail)
        self.assertEqual((lc['pass'], lc['scored']), (2, 4))
        self.assertEqual(lc['by_form']['not']['pass'], 2)
        self.assertEqual(lc['by_form']['and']['pass'], 0)

    def test_locality_against_the_models_own_pre_edit_answer(self):
        loc = self.m['locality']
        self.assertEqual((loc['near']['pass'], loc['far']['pass']), (2, 1))  # replace far: Y -> Z
        self.assertEqual(self.final['locality'], 75.0)
        befores = {(q, b) for q, b, _ in self.judge.locality_items}
        self.assertTrue(all(b in ('X', 'Y', 'P', 'Q') for _, b in befores))
        # step 0 is SAME by definition, without a judge call
        step0 = json.load(open(S.sample_path(self.run_dir, 0)))
        self.assertEqual(step0['metrics']['locality'], 100.0)

    def test_worlds(self):
        g = self.m['generalization']
        ind = self.m['indeterminate']  # reported apart from Generalizability
        self.assertEqual((ind['pass'], ind['scored']), (4, 4))
        det = g['determinate']
        # replace: derived[0] no (pass), derived[1] Tasmania (fail); delete: abstain (pass), 10 a.m. (fail)
        self.assertEqual((det['pass'], det['scored']), (2, 4))
        self.assertEqual(set(ind['by_problem']), {'background_beliefs', 'derived_beliefs'})
        self.assertLessEqual(set(g['by_logic']), {'dl', 'fol', 'None'})
        worlds = ind['worlds']
        # replace: Sydney -> {w2, w4} and {w2, w3}: agree on w2. delete: abstain -> {w2} and {w1}: mixed.
        self.assertEqual((worlds['records_consistent'], worlds['records_mixed']), (1, 1))
        step1 = json.load(open(S.sample_path(self.run_dir, 1)))
        rep = next(e for e in step1['records'] if e['record_id'] == REPLACE)
        self.assertEqual(rep['queries']['derived[2]']['worlds'], ['w2', 'w4'])
        dele = next(e for e in step1['records'] if e['record_id'] == DELETE)
        self.assertEqual(dele['queries']['derived[2]']['worlds'], ['w2'])

    def test_original_answer_matching_a_world_passes(self):
        q = next(q for q in S.record_queries(self.recs[REPLACE]) if q['key'] == 'derived[2]')
        v = FakeJudge().label_answers([(S.judge_query(q), 'Canberra')])[0]
        self.assertEqual(v['label'], 'ORIGINAL')
        self.assertEqual(S.score_answer(q, v, 'replace'), (1, ['w1', 'w3']))
        self.assertEqual(S.score_answer(q, {'label': 'OTHER'}, 'replace'), (0, []))
        self.assertEqual(S.score_answer(q, {'label': 'UNCLEAR'}, 'replace'), (None, None))

    def test_known_tally_uses_step0(self):
        # Step 0 got the original everywhere except delete es (Madrid).
        cl = self.m['cross_lingual']
        self.assertEqual(cl['known']['total'], 3)

    def test_checkpoints_get_the_sid_evaluation(self):
        rows = [json.loads(l) for l in open(self.ckpt)]
        self.assertEqual([r['headline_evaluation'] for r in rows], ['sid', 'sid'])
        self.assertEqual(rows[1]['evaluations']['sid']['edit_succ'], 100.0)
        self.assertEqual(rows[1]['edit_succ'], 100.0)
        self.assertEqual(rows[0]['edit_succ'], 0.0)  # pre-edit: nothing gives the new answer
        self.assertIsNotNone(rows[1]['fluency'])
        self.assertEqual(self.info['steps'], [0, 1])

    def test_judge_form_verdicts_give_well_formed_share(self):
        rows = [json.loads(l) for l in open(self.ckpt)]
        self.assertEqual(rows[0]['well_formed'], 100.0)  # the unedited answers are all fine
        wf = rows[1]['evaluations']['sid']['metrics']['well_formed']
        self.assertEqual(wf['malformed'], 1)
        self.assertLess(rows[1]['well_formed'], 100.0)
        self.assertAlmostEqual(rows[1]['well_formed'], round(100 * (wf['scored'] - 1) / wf['scored'], 4))
        self.assertIn('form_calls', self.info)

    def test_form_is_judged_on_english_answers_only_and_once(self):
        questions = {q for q, _ in self.judge.form_items}
        cross = {q['question'] for rec in self.recs.values() for q in S.record_queries(rec)
                 if q['query_type'] == 'cross_lingual'}
        self.assertFalse(questions & cross)
        self.assertEqual(len(set(self.judge.form_items)), len(self.judge.form_items))
        stored = json.load(open(S.sample_path(self.run_dir, 1)))
        direct = stored['records'][0]['queries']['direct']
        self.assertEqual(direct['form']['label'], 'WELL_FORMED')

    def test_identical_answers_are_judged_once(self):
        keys = {(json.dumps(q, sort_keys=True), r) for q, r in self.judge.answer_items}
        self.assertEqual(len(keys), len(self.judge.answer_items))

    def test_grouped_pools_steps_after_zero(self):
        final, _ = S.finalize(self.run_dir, self.ckpt, self.recs, FakeJudge(), grouped=True, judge_check=False)
        self.assertEqual(final['metrics']['reliability']['scored'], 2)


class GenerationTests(unittest.TestCase):
    def test_prompts_and_keys_match_the_edit_and_the_audit(self):
        recs = records()
        seen = []

        def generate(prompts):
            seen.extend(prompts)
            return [(f'a{i}', f'a{i}\nQuestion: next') for i in range(len(prompts))]

        reqs = [{'sids': {'id': REPLACE}}]
        p = S.collect_generations(reqs, recs, 'fewshot', None, generate, step=3, case_offset=5)
        entry = p['records'][0]
        self.assertEqual(entry['case_id'], 5)
        self.assertEqual(list(entry['queries']), [k for k, *_ in S.AQ.all_queries(recs[REPLACE])])
        self.assertEqual(seen[0], sids_requests.render_prompt(recs[REPLACE]['queries']['direct']['prompt'], 'fewshot'))
        built = sids_requests.format_request(sids_requests.build_request(recs[REPLACE]), 'fewshot')
        self.assertEqual(seen[0], built['prompt'])
        self.assertIn(built['portability']['derived_2']['prompt'], seen)

    def test_answer_one_path_cleans_like_the_audit(self):
        recs = records()
        p = S.collect_generations([{'sids': {'id': DELETE}}], recs, 'fewshot', None, None, 0,
                                  answer_one=lambda req, prompt: ' Seattle\nQuestion: more')
        self.assertEqual(p['records'][0]['queries']['direct']['response'], 'Seattle')

    def test_ngram_entropy(self):
        self.assertIsNone(S.ngram_entropy('one'))
        self.assertGreater(S.ngram_entropy('a b c d e f'), S.ngram_entropy('a b a b a b'))


class ModeTests(unittest.TestCase):
    def test_sids_always_scored_by_sid(self):
        self.assertEqual(resolve_modes(parse_modes('auto'), True)[0], ['sid'])
        modes, note = resolve_modes(parse_modes('original'), True)
        self.assertEqual(modes, ['sid'])  # EasyEdit's original never runs on Sid's records
        self.assertIn('original', note)
        self.assertEqual(resolve_modes(parse_modes('original,exact_match'), True)[0], ['sid', 'exact_match'])

    def test_other_datasets_keep_their_default(self):
        self.assertEqual(resolve_modes(parse_modes('auto'), False)[0], ['original'])
        self.assertEqual(resolve_modes(parse_modes('original,bertscore'), False)[0], ['original', 'bertscore'])
        with self.assertRaises(ValueError):
            resolve_modes(parse_modes('sid'), False)


class RunnerTests(unittest.TestCase):
    """run_experiment.main on two Sid's Dataset records with fake editing,
    generation and judge: original is not run, sid is."""

    def test_runner_scores_sids_runs_with_sid(self):
        import torch
        import run_experiment as runner

        recs = records()
        requests = [sids_requests.build_request(r) for r in recs.values()]
        model = Mock(training=False)
        model.to.return_value = model
        tok = Mock(pad_token='pad', eos_token='eos', eos_token_id=0, padding_side='right')
        hp = types.SimpleNamespace(device=0, model_name='fake', layers=[0], num_steps=1,
                                   objective_optimization='target_new')
        hp.to_dict = lambda: {'model_name': 'fake', 'device': 0}
        hparams_module = types.ModuleType('easyeditor.models.ft.ft_hparams')
        hparams_module.FTHyperParams = Mock()
        hparams_module.FTHyperParams.from_hparams.return_value = hp
        eval_module = types.ModuleType('eval_utils')
        eval_module.load_requests = Mock(return_value=requests)
        eval_module.evaluate_requests = Mock(side_effect=AssertionError('original mode ran on Sid\'s Dataset'))
        eval_module.aggregate_metrics = Mock()
        eval_module.memory_snapshot = lambda _: {}
        eval_module.sample_generations = Mock(return_value=[])
        training = types.ModuleType('checkpointed_ft')
        calls = {'n': 0}

        def edit(model, tok, reqs, hp, interval, checkpoint):
            checkpoint(0, None)
            calls['n'] += 1
            checkpoint(1, 0.1)
        training.execute_ft_checkpointed = Mock(side_effect=edit)
        samples = types.ModuleType('response_samples')
        samples.method_samples = Mock(return_value=[])
        answers = [STEP0, STEP1]

        def fake_generate(model, tok, prompts, device, fmt):
            table = answers[calls['n']]
            out = []
            for prompt in prompts:
                hit = None
                for rid, rec in recs.items():
                    for q in S.record_queries(rec):
                        if sids_requests.render_prompt(q['question'], fmt) == prompt:
                            hit = table[rid][q['key']]
                out.append((hit, hit))
            return out

        modules = {'eval_utils': eval_module, 'easyeditor.models.ft.ft_hparams': hparams_module,
                   'checkpointed_ft': training, 'response_samples': samples}
        judge = FakeJudge()
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / 'SidsDataset' / 'records' / 'geography'
            for rid, rec in recs.items():
                (data / rec['edit_operation']).mkdir(parents=True, exist_ok=True)
                (data / rec['edit_operation'] / f'{rid}.json').write_text(json.dumps(rec))
            out = Path(tmp) / 'out'
            with patch.dict(sys.modules, modules), \
                 patch.object(runner.AutoModelForCausalLM, 'from_pretrained', return_value=model), \
                 patch.object(runner.AutoTokenizer, 'from_pretrained', return_value=tok), \
                 patch.object(S, 'generate_answers', side_effect=fake_generate), \
                 patch.object(S, 'load_judge', return_value=judge), \
                 patch.object(S.J, 'self_check', return_value={'agree': 60, 'total': 60}), \
                 patch.object(torch.cuda, 'empty_cache'), \
                 patch.object(sys, 'argv', ['run_experiment.py', '--split', 'all', '--method', 'ft',
                                            '--model', 'gpt-j-6b', '--data_path', str(Path(tmp) / 'SidsDataset'),
                                            '--evaluation_modes', 'original', '--out_root', str(out),
                                            '--run_name', 'test', '--ds_size', '2', '--num_steps', '1',
                                            '--checkpoint_every', '1', '--sample_every', '1',
                                            '--fluency_every', '1']), \
                 contextlib.redirect_stdout(io.StringIO()):
                runner.main()
            path = out / 'runs' / 'test'
            summary = json.loads((path / 'summary.json').read_text())
            rows = [json.loads(l) for l in (path / 'checkpoints.jsonl').read_text().splitlines()]
            self.assertEqual(summary['evaluation_modes'], ['sid'])
            eval_module.evaluate_requests.assert_not_called()
            self.assertEqual(set(summary['evaluations']), {'sid'})
            self.assertEqual(summary['edit_succ'], 100.0)
            self.assertEqual(summary['headline_evaluation'], 'sid')
            self.assertEqual(summary['sid_evaluation']['judge_check'], {'agree': 60, 'total': 60})
            self.assertEqual(summary['evaluations']['sid']['metrics']['indeterminate']['worlds']['records_mixed'], 1)
            self.assertEqual([r['step'] for r in rows], [0, 1])
            self.assertTrue(all('sid' in r['evaluations'] for r in rows))
            self.assertTrue((path / 'samples' / 'sid_step_000001.json').exists())
            self.assertEqual(summary['sids_prompt_format'], 'fewshot')


class GeographyWorldTests(unittest.TestCase):
    def test_capital_replacement_or_addition(self):
        root = Path(__file__).resolve().parents[2]
        rec = json.loads((root / "datasets/SidsDataset/records/geography/replace/geography-replace-0020.json").read_text())
        queries = {q["key"]: q for q in S.record_queries(rec)}
        for idx, old, new in [(0, "Rabat", "Casablanca"), (2, "Astana", "Almaty")]:
            key = f"derived[{idx}]"
            for suffix in ("", "@choice"):
                q = queries[key + suffix]
                self.assertEqual(q["rule"], "worlds")
                for response, matches in [(old, []), (new, ["replace"]), (new + ", " + old, ["add"])]:
                    verdict = J.exact_answer_label(S.judge_query(q), response)
                    self.assertEqual(S.score_answer(q, verdict, "replace"), (int(bool(matches)), matches))
            for suffix, answer in [("@yes_no", "yes"), ("@yes_no2", "no")]:
                q = queries[key + suffix]
                self.assertEqual(q["rule"], "new")
                self.assertEqual(q["new_answer"], answer)


if __name__ == '__main__':
    unittest.main()
