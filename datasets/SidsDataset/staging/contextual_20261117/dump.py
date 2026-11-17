"""Dump compact view of main-split records for authoring contextual sentences."""
import json, sys, glob
topic = sys.argv[1] if len(sys.argv) > 1 else None
for p in sorted(glob.glob('records/*/*/*.json')):
    r = json.load(open(p))
    if topic and r['topic'] != topic: continue
    d = r['queries']['direct']
    print(f"{r['id']}|{r['box']}|{r['edit_operation']}|{r['edit'].get('subject')}|{d['prompt']}|{d['original_answer']}|{d['new_answer']}")
