"""SADR on ROME (Wang et al., ICLR 2025, arXiv:2502.14838).

The rank-one solve and key computation are EasyEdit's ROME. Only the
value-vector objective changes: at the last *prompt* token, constrain
attention heads whose attention to the subject's last token exceeds the
maximum over heads in the unedited model (paper equations 2--3).

Ported from PinzhengWang322/Reveal_Attention_Drift, MIT; see
licenses/SADR-MIT.txt. Source revision:
96259ac9928e4c910e01cefb5732d056972c8cf3. Defaults use the author's active rome.sh setting:
attn_W_loss_weight=100 times 1e-4, i.e. sadr_weight=0.01, with --hinge.
Other ROME settings inherit this project's per-model ROME configs.

Unlike upstream, this port handles padding and devices explicitly, drops
the unused key/hidden-state penalties, and restores attention mode,
requires_grad flags and the compute_v dispatch even on failure. An
independent subject_last lookup selects SADR's subject when ROME uses
fact_token=last. Attention is measured before teacher-forced answer tokens.
"""
from contextlib import contextmanager
from copy import deepcopy
from dataclasses import asdict, dataclass
import importlib
import math

import torch
import torch.nn.functional as F

from dynamic import hparams_yaml
from easyeditor.models.rome.rome_hparams import ROMEHyperParams


@dataclass
class SADRHyperParams(ROMEHyperParams):
    sadr_weight: float = 0.01
    sadr_selective: bool = True
    early_stop_loss: float = 0.05

    @classmethod
    def from_hparams(cls, path):
        path = str(path)
        values = hparams_yaml.load(path if path.endswith('.yaml') else path + '.yaml')
        if values.get('alg_name') != 'SADR':
            raise ValueError('SADR requires alg_name: SADR')
        result = cls(**values)
        result.validate()
        return result

    def validate(self):
        if not math.isfinite(self.sadr_weight) or self.sadr_weight < 0:
            raise ValueError('sadr_weight must be finite and nonnegative')
        if not isinstance(self.sadr_selective, bool):
            raise ValueError('sadr_selective must be a boolean')
        if self.v_num_grad_steps < 1:
            raise ValueError('v_num_grad_steps must be positive')
        if self.early_stop_loss is not None and (
                not math.isfinite(self.early_stop_loss) or self.early_stop_loss < 0):
            raise ValueError('early_stop_loss must be nonnegative or null')

    def to_dict(self):
        return asdict(self)


@contextmanager
def editing_state(model, tok):
    """Request actual attention probabilities only while fitting the edit."""
    flags = [(p, p.requires_grad) for p in model.parameters()]
    modes = [(module, module.training) for module in model.modules()]
    configs = {}
    for module in model.modules():
        config = getattr(module, 'config', None)
        if config is not None and id(config) not in configs:
            configs[id(config)] = (config, getattr(config, '_attn_implementation', None))
    padding = tok.padding_side
    try:
        model.eval()
        tok.padding_side = 'right'
        for config, _ in configs.values():
            config._attn_implementation = 'eager'
        for param, _ in flags:
            param.requires_grad_(False)
        yield
    finally:
        tok.padding_side = padding
        for config, implementation in configs.values():
            config._attn_implementation = implementation
        for param, requires_grad in flags:
            param.requires_grad_(requires_grad)
        for module, training in modes:
            module.training = training


def attention_rows(attentions, prompt_last, count):
    """Only rewrite examples and last-prompt queries, never KL/padding rows."""
    if not attentions or any(attn is None for attn in attentions):
        raise RuntimeError('SADR needs attention probabilities; this model must support eager attention')
    rows = []
    for attn in attentions:
        idx = torch.tensor(prompt_last[:count], device=attn.device)
        batch = torch.arange(count, device=attn.device)
        rows.append(attn[batch, :, idx, :].float())
    return rows


def attention_loss(current, reference, subject_last, selective=True):
    """KL(reference || edited), selected by the *maximum baseline head*."""
    if len(current) != len(reference):
        raise ValueError('SADR attention layer counts differ')
    total = current[0].new_zeros(())
    for edited, original in zip(current, reference):
        original = original.to(edited.device)
        subjects = torch.tensor(subject_last, device=edited.device)[:, None, None]
        index = subjects.expand(-1, edited.shape[1], 1)
        threshold = original.gather(-1, index).squeeze(-1).amax(dim=1, keepdim=True)
        selected = edited.gather(-1, index).squeeze(-1) > threshold
        if not selective:
            selected = torch.ones_like(selected)
        # Both distributions are exactly zero at future/padding positions.
        # Clamp only the logarithm, so zero-probability keys contribute zero.
        kl = (original * (original.clamp_min(1e-8).log()
                          - edited.clamp_min(1e-8).log())).sum(dim=-1)
        total = total + (kl * selected).sum(dim=1).mean().to(total.device)
    return total


def compute_v_sadr(model, tok, request, hparams, layer, left_vector, context_templates):
    from easyeditor.models.rome.compute_v import (
        find_fact_lookup_idx, get_module_input_output_at_word,
    )
    from easyeditor.util import nethook
    from easyeditor.util.device import get_module_device, normalize_device
    import loss_log

    device = normalize_device(hparams.device)
    module_name = hparams.mlp_module_tmp.format(layer)
    rewrite_device = get_module_device(nethook.get_module(model, module_name), device)
    target_ids = tok.encode(request['target_new'], add_special_tokens=False)
    if not target_ids:
        raise ValueError('SADR cannot edit an empty tokenized target')
    stems = [context.format(request['prompt']) for context in context_templates]
    prompts = [stem + tok.decode(target_ids[:-1]) for stem in stems] + ['{} is a']
    rendered = [prompt.format(request['subject']) for prompt in prompts]
    inputs = tok(rendered, return_tensors='pt', padding=True).to(device)
    lengths = inputs['attention_mask'].sum(dim=1).tolist()
    count = len(stems)
    prompt_last = [len(tok.encode(stem.format(request['subject']))) - 1 for stem in stems]
    lookups = [find_fact_lookup_idx(prompt, request['subject'], tok, hparams.fact_token,
                                   verbose=False, input_prompt=stem.format(request['subject']))
               for prompt, stem in zip(prompts, stems + ['{} is a'])]
    # SADR always selects heads by attention to the *subject*, even when
    # the underlying ROME edit writes at the last prompt position.
    subjects = [find_fact_lookup_idx(stem, request['subject'], tok, 'subject_last', verbose=False)
                for stem in stems]
    hidden_size = getattr(model.config, 'hidden_size', None) or model.config.n_embd
    delta = torch.zeros(hidden_size, device=rewrite_device, requires_grad=True)
    target_init = None

    def intervene(output, name):
        nonlocal target_init
        if name != module_name:
            return output
        hidden = nethook.get_hidden_state(output)
        if target_init is None:
            target_init = hidden[0, lookups[0]].detach().clone()
        # Clone avoids mutating tensors retained by other model hooks.
        hidden = hidden.clone()
        for row, position in enumerate(lookups):
            hidden[row, position] += delta.to(hidden.device, hidden.dtype)
        return nethook.replace_hidden_state(output, hidden)

    optimizer = torch.optim.Adam([delta], lr=hparams.v_lr)
    reference = None
    baseline_kl = None
    fact_index = loss_log.new_fact()
    for step in range(1, hparams.v_num_grad_steps + 1):
        optimizer.zero_grad()
        with nethook.TraceDict(model, [module_name], retain_input=False,
                               retain_output=False, edit_output=intervene):
            output = model(**inputs, output_attentions=True, use_cache=False)
        logits = output.logits.float()
        current = attention_rows(output.attentions, prompt_last, count)
        if reference is None:
            reference = [row.detach().clone() for row in current]
        kl_probs = logits[-1, lookups[-1]].log_softmax(dim=-1)
        if baseline_kl is None:
            baseline_kl = kl_probs.detach().clone()
        nll = torch.stack([
            F.cross_entropy(logits[row, lengths[row] - len(target_ids):lengths[row]],
                            torch.tensor(target_ids, device=logits.device))
            for row in range(count)
        ]).mean()
        kl = hparams.kl_factor * F.kl_div(baseline_kl, kl_probs, log_target=True, reduction='sum')
        decay = hparams.v_weight_decay * delta.norm() / target_init.float().norm().square().clamp_min(1e-12)
        sadr = attention_loss(current, reference, subjects, hparams.sadr_selective).to(nll.device)
        loss = nll + kl + decay.to(nll.device) + hparams.sadr_weight * sadr
        if not torch.isfinite(loss):
            raise FloatingPointError('SADR value-vector objective became non-finite')
        loss_log.record('value_vector', step, loss, fact=fact_index, nll=nll.item(),
                        kl=kl.item(), weight_decay=decay.item(), sadr=sadr.item(),
                        sadr_weight=hparams.sadr_weight)
        print(f'[SADR] step {step}/{hparams.v_num_grad_steps} loss={loss.item():.4f} sadr={sadr.item():.4f}')
        if hparams.early_stop_loss is not None and loss.item() < hparams.early_stop_loss:
            break
        loss.backward()
        optimizer.step()
        with torch.no_grad():
            limit = hparams.clamp_norm_factor * target_init.norm()
            if delta.norm() > limit:
                delta.mul_(limit / delta.norm())
        del output, logits, current, loss

    target = target_init + delta.detach().to(target_init.device, target_init.dtype)
    key, value = get_module_input_output_at_word(
        model, tok, layer, context_template=request['prompt'], word=request['subject'],
        module_template=hparams.rewrite_module_tmp, fact_token_strategy=hparams.fact_token)
    denominator = torch.dot(key, left_vector.to(key.device, key.dtype))
    if not torch.isfinite(denominator) or denominator.abs() < 1e-12:
        raise FloatingPointError('SADR rank-one solve has a zero or non-finite denominator')
    return (target.to(value.device, value.dtype) - value) / denominator.to(value.device)


def apply_sadr_to_model(model, tok, requests, hparams, copy=False, return_orig_weights=False, **kwargs):
    """The runner's standard (edited model, original weights) interface."""
    hparams.validate()  # Sweeps may have overridden values after loading.
    if len(requests) != 1:
        raise ValueError('SADR (ROME) takes exactly one edit per call')
    if copy:
        model = deepcopy(model)
    rome = importlib.import_module('easyeditor.models.rome.rome_main')
    from easyeditor.util import nethook

    original_compute = rome.compute_v
    # Also restore weights if ROME fails between two layer updates.
    originals = {f'{hparams.rewrite_module_tmp.format(layer)}.weight':
                 nethook.get_parameter(model, f'{hparams.rewrite_module_tmp.format(layer)}.weight').detach().clone()
                 for layer in hparams.layers}
    try:
        rome.compute_v = compute_v_sadr
        with editing_state(model, tok):
            edited, _ = rome.apply_rome_to_model(model, tok, requests, hparams,
                                                copy=False, return_orig_weights=False)
    except BaseException:
        with torch.no_grad():
            for name, value in originals.items():
                nethook.get_parameter(model, name).copy_(value)
        raise
    finally:
        rome.compute_v = original_compute
    return edited, originals if return_orig_weights else {}
