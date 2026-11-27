"""SADR's head selection, causal token positions, gradients and edit rollback.

Random tiny decoder models and a synthetic tokenizer: no downloaded model,
corpus, GPU, or experiment output. ROME's covariance is replaced by the
identity and its generated contexts by two unequal-length prompts.
"""
from contextlib import ExitStack
import importlib
from pathlib import Path
import sys
import unittest
from unittest import mock

EXP = Path(__file__).resolve().parent
sys.path[:0] = [str(EXP), str(EXP.parents[1] / 'external/EasyEdit')]

import torch
from tokenizers import Tokenizer, models, pre_tokenizers
from transformers import PreTrainedTokenizerFast

import sadr

torch.set_num_threads(1)


def tiny_model(family='llama'):
    import transformers

    names = {'llama': ('LlamaConfig', 'LlamaForCausalLM'),
             'qwen3': ('Qwen3Config', 'Qwen3ForCausalLM'),
             'olmo3': ('Olmo3Config', 'Olmo3ForCausalLM'),
             'mistral': ('MistralConfig', 'MistralForCausalLM')}
    config_name, model_name = names[family]
    words = ['[PAD]', '[UNK]', '[EOS]', 'Paris', 'is', 'in', 'Spain', 'New', 'York',
             'City', 'a', 'city', 'Today', '.', 'France']
    backend = Tokenizer(models.WordLevel({w: i for i, w in enumerate(words)}, unk_token='[UNK]'))
    backend.pre_tokenizer = pre_tokenizers.Whitespace()
    tok = PreTrainedTokenizerFast(tokenizer_object=backend, pad_token='[PAD]',
                                  unk_token='[UNK]', eos_token='[EOS]', padding_side='left')
    config = getattr(transformers, config_name)(
        vocab_size=len(words), hidden_size=32, intermediate_size=64,
        num_hidden_layers=3, num_attention_heads=4, num_key_value_heads=2,
        head_dim=8, max_position_embeddings=128, pad_token_id=0,
        attn_implementation='sdpa',
    )
    torch.manual_seed(7)
    return getattr(transformers, model_name)(config).eval(), tok


def hparams():
    hp = sadr.SADRHyperParams.from_hparams(EXP / 'hparams/SADR/llama-3.1-8b.yaml')
    hp.model_name = 'tiny'
    hp.device = 'cpu'
    hp.layers = [0]
    hp.v_loss_layer = 2
    hp.v_num_grad_steps = 3
    hp.early_stop_loss = None
    return hp


def offline_rome():
    stack = ExitStack()
    stack.enter_context(mock.patch('easyeditor.models.rome.rome_main.get_context_templates',
                                   return_value=['{}', 'Today {}']))
    stack.enter_context(mock.patch('easyeditor.models.rome.compute_u.get_inv_cov',
                                   side_effect=lambda model, *a, **k: torch.eye(model.config.intermediate_size)))
    return stack


class AttentionTests(unittest.TestCase):
    def test_selection_uses_maximum_baseline_head_and_has_gradients(self):
        before = torch.tensor([[[.2, .8, 0.], [.4, .6, 0.]]])
        after = torch.tensor([[[.3, .7, 0.], [.5, .5, 0.]]], requires_grad=True)
        loss = sadr.attention_loss([after], [before], [0])
        expected = .4 * torch.log(torch.tensor(.4 / .5)) + .6 * torch.log(torch.tensor(.6 / .5))
        torch.testing.assert_close(loss, expected)
        loss.backward()
        self.assertEqual(after.grad[0, 0].abs().sum(), 0)
        self.assertGreater(after.grad[0, 1].abs().sum(), 0)
        self.assertTrue(torch.isfinite(after.grad).all())
        self.assertGreater(sadr.attention_loss([after], [before], [0], selective=False), loss)

    def test_only_last_prompt_positions_are_selected(self):
        attention = torch.arange(3 * 2 * 6 * 6).reshape(3, 2, 6, 6).float()
        rows, = sadr.attention_rows([attention], [2, 4], 2)
        self.assertEqual(rows.shape, (2, 2, 6))
        torch.testing.assert_close(rows[0], attention[0, :, 2])
        torch.testing.assert_close(rows[1], attention[1, :, 4])
        with self.assertRaisesRegex(RuntimeError, 'attention probabilities'):
            sadr.attention_rows([None], [2], 1)


class EditingTests(unittest.TestCase):
    def test_attention_penalty_changes_the_actual_weight_update(self):
        results = []
        for weight in (0., 100.):
            model, tok = tiny_model('qwen3')
            hp = hparams()
            hp.sadr_weight = weight
            with offline_rome():
                sadr.apply_sadr_to_model(model, tok, [{'prompt': '{} is in', 'subject': 'Paris',
                                                      'target_new': 'New York City'}], hp)
            results.append(model.model.layers[0].mlp.down_proj.weight.detach().clone())
        self.assertFalse(torch.equal(*results), 'SADR must influence the edit, not just its logged loss')

    def test_four_model_families_edit_and_restore(self):
        for family in ('llama', 'qwen3', 'olmo3', 'mistral'):
            with self.subTest(family=family):
                model, tok = tiny_model(family)
                model.train()
                model.model.layers[1].eval()  # preserve mixed train/eval state
                before = {n: p.detach().clone() for n, p in model.named_parameters()}
                flags = [p.requires_grad for p in model.parameters()]
                modes = [m.training for m in model.modules()]
                implementation = model.config._attn_implementation
                rome = importlib.import_module('easyeditor.models.rome.rome_main')
                original = rome.compute_v
                with offline_rome():
                    edited, copied = sadr.apply_sadr_to_model(
                        model, tok, [{'prompt': '{} is in', 'subject': 'Paris',
                                      'target_new': 'New York City'}], hparams(), return_orig_weights=True)
                self.assertIs(edited, model)
                changed = {n for n, p in model.named_parameters() if not torch.equal(p, before[n])}
                self.assertEqual(changed, {'model.layers.0.mlp.down_proj.weight'})
                self.assertEqual(set(copied), changed)
                self.assertEqual(tok.padding_side, 'left')
                self.assertEqual(model.config._attn_implementation, implementation)
                self.assertEqual([p.requires_grad for p in model.parameters()], flags)
                self.assertEqual([m.training for m in model.modules()], modes)
                self.assertIs(rome.compute_v, original)
                with torch.no_grad():
                    for name, value in copied.items():
                        model.get_parameter(name).copy_(value)
                for name, param in model.named_parameters():
                    self.assertTrue(torch.equal(param, before[name]), name)

    def test_failure_after_a_layer_update_rolls_back_weights_and_dispatch(self):
        model, tok = tiny_model()
        before = {n: p.detach().clone() for n, p in model.named_parameters()}
        hp = hparams()
        hp.layers = [0, 1]
        real = sadr.compute_v_sadr
        calls = []

        def fail_second(*args):
            calls.append(args[4])
            if len(calls) == 2:
                self.assertFalse(torch.equal(model.model.layers[0].mlp.down_proj.weight,
                                             before['model.layers.0.mlp.down_proj.weight']))
                raise RuntimeError('injected failure')
            return real(*args)

        rome = importlib.import_module('easyeditor.models.rome.rome_main')
        original = rome.compute_v
        with offline_rome(), mock.patch.object(sadr, 'compute_v_sadr', side_effect=fail_second):
            with self.assertRaisesRegex(RuntimeError, 'injected failure'):
                sadr.apply_sadr_to_model(model, tok, [{'prompt': '{} is in', 'subject': 'Paris',
                                                      'target_new': 'Spain'}], hp)
        self.assertIs(rome.compute_v, original)
        self.assertEqual(tok.padding_side, 'left')
        self.assertEqual(model.config._attn_implementation, 'sdpa')
        for name, param in model.named_parameters():
            self.assertTrue(torch.equal(param, before[name]), name)
            self.assertTrue(param.requires_grad)

    def test_subject_attention_is_independent_of_last_token_edit_site(self):
        model, tok = tiny_model()
        hp = hparams()
        hp.fact_token = 'last'
        real = sadr.attention_loss
        sites = []

        def spy(current, reference, subjects, selective):
            sites.append(subjects)
            return real(current, reference, subjects, selective)

        with offline_rome(), mock.patch.object(sadr, 'attention_loss', side_effect=spy):
            sadr.apply_sadr_to_model(model, tok, [{'prompt': '{} is in', 'subject': 'Paris',
                                                  'target_new': 'Spain'}], hp)
        self.assertTrue(sites)
        self.assertTrue(all(indices == [0, 1] for indices in sites))


class ConfigurationTests(unittest.TestCase):
    def test_all_rome_models_have_numeric_sadr_configs(self):
        rome = {p.name for p in (EXP / 'hparams/ROME').glob('*.yaml')}
        configs = list((EXP / 'hparams/SADR').glob('*.yaml'))
        self.assertEqual({p.name for p in configs}, rome)
        for path in configs:
            hp = sadr.SADRHyperParams.from_hparams(path)
            self.assertIsInstance(hp.v_lr, float)
            self.assertEqual(hp.sadr_weight, .01)
        hp.sadr_weight = -1
        with self.assertRaisesRegex(ValueError, 'nonnegative'):
            hp.validate()


if __name__ == '__main__':
    unittest.main()
