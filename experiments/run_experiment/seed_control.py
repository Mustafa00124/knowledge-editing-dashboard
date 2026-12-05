"""Opt-in random streams for seed sensitivity, without changing legacy runs.

The editing seed varies model/editing randomness. Record selection, ordering,
judging and cached covariance samples remain fixed.
"""
import hashlib
import importlib
import json
import random

POLICY = 'controlled_v1'


def derived_seed(seed, stream):
    if isinstance(seed, bool) or not isinstance(seed, int) or not 0 <= seed < 2**32:
        raise ValueError('seed must be an integer in [0, 2**32)')
    payload = json.dumps([seed, stream], ensure_ascii=False, sort_keys=True).encode()
    return int.from_bytes(hashlib.sha256(payload).digest()[:4], 'big')


def seed_all(seed):
    import numpy as np
    import torch
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


def bind_seed(hparams, seed):
    if hasattr(hparams, 'seed'):
        hparams.seed = seed


def request_seed(seed, requests):
    ids = [(r.get('sids') or {}).get('id') or r.get('case_id') or r['prompt'] for r in requests]
    return derived_seed(seed, ['edit', ids])


def dataset_identity(records):
    """Hash the selected records' content and exact editing order."""
    payload = json.dumps(records, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(payload.encode()).hexdigest()


def configure_contexts(method, hparams, seed):
    """Sample editor contexts in their own stream, unaffected by cache warmup.

    These modules import generate_fast into their module namespace. Wrapping
    that reference leaves EasyEdit's sources and the legacy path unchanged.
    """
    import torch
    base = getattr(hparams, 'base_method', method)
    base = 'rome' if base == 'sadr' else base
    modules = {
        'rome': 'easyeditor.models.rome.rome_main',
        'alphaedit': 'easyeditor.models.alphaedit.AlphaEdit_main',
        'memit': 'easyeditor.models.memit.memit_main',
        'pmet': 'easyeditor.models.pmet.pmet_main',
    }
    if base not in modules:
        return None
    module = importlib.import_module(modules[base])
    original = getattr(module.generate_fast, '_seed_original', module.generate_fast)
    context_seed = derived_seed(seed, ['contexts', base])

    def generated(*args, **kwargs):
        prompts = args[2] if len(args) > 2 else kwargs.get('prompts', [])
        parameters = {k:kwargs[k] for k in ('n_gen_per_prompt', 'top_k', 'max_out_len') if k in kwargs}
        call_seed = derived_seed(context_seed, [prompts, parameters])
        with torch.random.fork_rng():
            torch.manual_seed(call_seed)
            return original(*args, **kwargs)
    generated._seed_original = original
    module.generate_fast = generated
    module.CONTEXT_TEMPLATES_CACHE = None
    return context_seed
