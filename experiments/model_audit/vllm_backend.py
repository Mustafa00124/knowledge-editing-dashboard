"""vLLM generation for the model audit (and its judge), as a drop-in for
transformers' greedy `generate` (audit.py --backend vllm).

The callers keep doing their own prompt rendering, tokenization and decoding
with the same Hugging Face tokenizer as the transformers path; vLLM only
receives token ids and returns token ids (skip_tokenizer_init). So a prompt
and the text made of the answer are built exactly as before, and only the
decoding loop changes: continuous batching and paged attention instead of
fixed batches padded to the longest prompt and run to the longest answer.

Runs in venvs/vllm_venv (vLLM pins its own torch); scripts that create an
Engine need an `if __name__ == "__main__":` guard (vLLM starts its engine
with the spawn method), and Triton needs Python.h (C_INCLUDE_PATH, set by
the venv's activate script).
"""
import gc
import os


def _eos_ids(model_path, tok):
    """The ids greedy decoding stops at, as transformers' generate takes them:
    generation_config.json's eos_token_id (one id or a list), else the
    tokenizer's."""
    ids = []
    try:
        from transformers import GenerationConfig
        eos = GenerationConfig.from_pretrained(model_path).eos_token_id
        ids = list(eos) if isinstance(eos, (list, tuple)) else ([eos] if eos is not None else [])
    except (OSError, ValueError):
        pass
    if not ids and tok is not None and tok.eos_token_id is not None:
        ids = [tok.eos_token_id]
    return [int(i) for i in ids]


class Engine:
    """One model loaded in vLLM; greedy generation over token ids."""

    def __init__(self, model_path, tok=None, max_model_len=4096, gpu_memory_utilization=0.85):
        from vllm import LLM
        self.path = model_path
        self.eos = _eos_ids(model_path, tok)
        self.llm = LLM(model=model_path, dtype="bfloat16", skip_tokenizer_init=True,
                       max_model_len=max_model_len, gpu_memory_utilization=gpu_memory_utilization,
                       seed=0, enable_prefix_caching=True)

    def generate(self, token_ids, max_new_tokens):
        """[[prompt ids]] -> ([[new ids]], new-token count). Greedy; stops at
        the model's end-of-sequence ids or after max_new_tokens."""
        from vllm import SamplingParams
        from vllm.inputs import TokensPrompt
        sp = SamplingParams(temperature=0.0, max_tokens=max_new_tokens, stop_token_ids=self.eos,
                            detokenize=False, skip_special_tokens=False)
        outs = self.llm.generate([TokensPrompt(prompt_token_ids=list(t)) for t in token_ids], sp, use_tqdm=False)
        new = [list(o.outputs[0].token_ids) for o in outs]
        # Whether a final end-of-sequence id is included does not matter: both paths decode with
        # special tokens stripped (skip_special_tokens, or strip_specials for thinking models).
        return new, sum(len(n) for n in new)

    def shutdown(self):
        """Free the GPU for the next model (the judge)."""
        llm, self.llm = self.llm, None
        try:
            llm.llm_engine.engine_core.shutdown()
        except Exception:
            pass
        del llm
        gc.collect()
        try:
            import torch
            torch.cuda.empty_cache()
        except Exception:
            pass


def max_len_for(token_lists, extra):
    """A max_model_len that fits the longest prompt plus `extra` new tokens."""
    longest = max((len(t) for t in token_lists), default=0)
    return max(2048, longest + extra + 16)


def available():
    try:
        import vllm  # noqa: F401
        return True
    except ImportError:
        return False


os.environ.setdefault("VLLM_LOGGING_LEVEL", "WARNING")
# Triton builds a small C launcher against Python.h, which the system python3.11
# lacks; vllm_venv carries a copy (set here so dashboard jobs need no extra env).
_HEADERS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "..", "venvs", "vllm_venv",
                        "include", "python3.11")
_HEADERS = os.path.normpath(_HEADERS)
if os.path.isdir(_HEADERS) and _HEADERS not in os.environ.get("C_INCLUDE_PATH", ""):
    os.environ["C_INCLUDE_PATH"] = _HEADERS + (os.pathsep + os.environ["C_INCLUDE_PATH"]
                                               if os.environ.get("C_INCLUDE_PATH") else "")
