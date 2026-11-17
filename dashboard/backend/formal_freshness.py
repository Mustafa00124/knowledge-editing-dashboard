"""Invalidate formal results when their record, encoding or catalog changes."""
import importlib.util
from functools import lru_cache


@lru_cache(maxsize=1)
def _syntax(owl):
    spec = importlib.util.spec_from_file_location('_formal_status_syntax', owl / 'dlsyntax.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def is_current(owl, rid, result, checker):
    fingerprint = (result or {}).get('input_sha256')
    if not fingerprint:
        return False
    try:
        return fingerprint == _syntax(owl).input_fingerprint(rid, checker)
    except (OSError, ValueError, KeyError):
        return False
