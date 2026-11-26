"""Invalidate formal results when their record, encoding or catalog changes."""
import importlib.util
from functools import lru_cache


def _syntax(owl):
    # Keyed on the file's mtime: dlsyntax.py lives outside dashboard/backend,
    # so uvicorn --reload does not see it change, and a fingerprint change
    # there must apply without restarting the backend.
    return _load_syntax(owl, (owl / 'dlsyntax.py').stat().st_mtime_ns)


@lru_cache(maxsize=2)
def _load_syntax(owl, _mtime):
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
