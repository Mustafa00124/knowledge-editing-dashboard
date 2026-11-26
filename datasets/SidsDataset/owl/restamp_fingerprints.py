#!/usr/bin/env python3
"""One-off migration (2026-11-26): input_fingerprint now hashes only the
catalogue rows a record can reach instead of all of relations.json. A stored
result that was current under the old fingerprint (input_fingerprint_v1) is
restamped with the new one; a result that was already stale keeps its old
stamp and stays stale. Safe to rerun."""
import json
import sys
from pathlib import Path

OWL = Path(__file__).resolve().parent
sys.path.insert(0, str(OWL))
import dlsyntax as D  # noqa: E402

for name, checker in (('reason_report.json', 'hermit'), ('fol_report.json', 'z3')):
    p = OWL / name
    if not p.exists():
        continue
    rep = json.loads(p.read_text())
    done = kept = already = 0
    for rid, res in (rep.get('records') or {}).items():
        old = (res or {}).get('input_sha256')
        if not old:
            continue
        try:
            if old == D.input_fingerprint(rid, checker):
                already += 1
            elif old == D.input_fingerprint_v1(rid, checker):
                res['input_sha256'] = D.input_fingerprint(rid, checker)
                done += 1
            else:
                kept += 1
        except FileNotFoundError:
            kept += 1
    p.write_text(json.dumps(rep, ensure_ascii=False, indent=1) + '\n')
    print(f'{name}: {done} restamped, {already} already on the new fingerprint, {kept} stale (left as they were)')

# dlsyntax keeps its own copy of relations.closure(); check they agree.
import relations as RL  # noqa: E402
table = RL.load_table()
for f in sorted((OWL / 'formal').glob('*.json')):
    words = set(D.re.findall(r'[a-z_][a-z0-9_]*', f.read_text())) & set(table)
    assert D._relation_closure(table, words) == RL.closure(table, words), f.name
print('closure copy agrees with relations.closure on every formal file')
