"""Tuning v3 step 1 again, for Qwen3-4B and SmolLM3-3B, on the split Llama is tuned on (dev_abox_revision,
40 ABox revision records), so the three models' step-1 rankings compare on the same records (user,
2026-12-17). The grids are v3 step 1's exactly (docs/hparam_tuning_v3/step1); only the split and label change.
Also one reference run per method and model at the tuned v3 config (step4_final.json), to see whether the
settings picked on the old dev records still hold on these.

    python scripts/make_step1_rerun_specs.py   -> docs/hparam_tuning_v3_rerun/{step1,reference}/
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / 'docs/hparam_tuning_v3', ROOT / 'docs/hparam_tuning_v3_rerun'
SPLIT, RECS = 'dev_abox_revision', '40 ABox revision records'
NAMES = {'ft': 'FT-M', 'lora': 'LoRA', 'loco': 'LoCo', 'fine': 'FiNE', 'rome': 'ROME', 'sadr': 'SADR',
         'alphaedit': 'AlphaEdit', 'fidal': 'FiDAL', 'ifmet': 'IFMET', 'lti': 'LTI'}


def main():
    (OUT / 'step1').mkdir(parents=True, exist_ok=True)
    (OUT / 'reference').mkdir(parents=True, exist_ok=True)
    investigation = {}
    for f in sorted((SRC / 'step1').glob('*.json')):
        s = json.loads(f.read_text())
        m, model = f.stem.split('__')
        investigation[m] = s['investigation']
        s['split'] = SPLIT
        s['label'] = f'Step 1 rerun: {NAMES[m]}, {model}, {RECS} ({SPLIT})'
        s['note'] = s['note'].replace('(docs/hparam_tuning_v3.md)', 'v3 step 1 grid on the Llama split '
                                      '(scripts/make_step1_rerun_specs.py)')
        (OUT / 'step1' / f.name).write_text(json.dumps(s, indent=1) + '\n')
    for key, v in json.loads((SRC / 'step4_final.json').read_text()).items():
        m, model = key.split('|')
        cfg = dict(v['config'])
        factor = 'layers' if 'layers' in cfg else next(iter(cfg))
        s = {'investigation': investigation[m], 'design': 'grid', 'step': 1,
             'methods': {m: {factor: [cfg.pop(factor)]}}, 'fixed': {m: {model: cfg}}, 'models': [model],
             'data_paths': ['datasets/SidsDataset/dev'], 'split': SPLIT, 'ds_size': 'full',
             'edit_mode': 'single', 'seed': 0,
             'label': f'Step 1 rerun reference: {NAMES[m]}, {model}, tuned v3 config, {RECS} ({SPLIT})',
             'note': f'the tuned v3 config (step4_final.json, from {v["source"]}), one run'}
        (OUT / 'reference' / f'{m}__{model}.json').write_text(json.dumps(s, indent=1) + '\n')
    print(f'wrote {len(list((OUT / "step1").glob("*.json")))} step-1 and '
          f'{len(list((OUT / "reference").glob("*.json")))} reference specs to {OUT}')


if __name__ == '__main__':
    main()
