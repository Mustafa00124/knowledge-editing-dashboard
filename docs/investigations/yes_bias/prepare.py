"""Validate all combinations and save the exact probe bank without launching."""
from pathlib import Path
import sys
import json

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT/'experiments/run_experiment'))
import cue_bias
import sids_requests as sr
import splits


def preflight():
    path = str(ROOT/'datasets/SidsDataset/records')
    rows, bank = cue_bias.prepare(splits.select(sr.load_sids_requests(path), path, 'test'))
    arms = []
    for row in rows:
        for fmt in ('yes_no','choice','open'):
            v, = sr.select_edit_versions(row, (fmt,))
            for method in ('ft','loco','lora','rome','alphaedit'):
                sr.check_request(v,method)
            arms.append(dict(id=v['sids']['id'],box=v['sids']['box'],format=fmt,
                             edit_prompt=v['prompt'],target=v['target_new']))
    out = ROOT/'results/investigations/yes_bias'
    out.mkdir(parents=True,exist_ok=True)
    (out/'pilot_plan.json').write_text(json.dumps(dict(arms=arms,bank=bank),indent=2)+'\n')


if __name__=='__main__':
    preflight()
