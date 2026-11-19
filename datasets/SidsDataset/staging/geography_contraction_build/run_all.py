"""Rebuild the 20 Geography contraction records and their encodings (2026-11-19).

    cd datasets/SidsDataset/staging/geography_contraction_build && python3 run_all.py

Reads the revision records and their encodings, writes records/geography/delete/*.json
and owl/formal/geography-delete-*.json. Counts come from ig_count.py (shared cache).
"""
import partA, partB, partC, partD
for mod in (partA, partB, partC, partD):
    for name in sorted(n for n in dir(mod) if n.startswith('r00')):
        getattr(mod, name)()
