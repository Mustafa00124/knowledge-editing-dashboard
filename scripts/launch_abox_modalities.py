"""Independent edit modalities on main ABox revisions. Preview before submitting."""
import json
import os
import shlex
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'results/investigations/question_modality/revision/abox'
RUNS = ROOT / 'results/main/run_experiment/runs'
DATA = ROOT / 'datasets/SidsDataset/records'
PROFILE = ROOT / 'docs/main_configs/shared.json'
FORMATS = {'open':'Open', 'choice':'MCQ', 'yes_no':'Yes-No'}


def preflight():
    sys.path.insert(0, str(ROOT / 'experiments/run_experiment'))
    import sids_requests as sr
    import splits
    rows = splits.select(sr.load_sids_requests(str(DATA)), str(DATA), 'test_abox_revision')
    assert len(rows) == 80 and sum(r['sids']['revision']=='set' for r in rows)==20
    for row in rows:
        for fmt in FORMATS:
            v, = sr.select_edit_versions(row, (fmt,))
            assert not v['sids']['edit_format_fallback'] and v['sids']['edit_format']==fmt
            if fmt == 'yes_no':
                assert v['target_new'].lower() == 'yes' and v['ground_truth'].lower()=='no'
            for method in ('ft','loco','lora','rome','alphaedit'):
                sr.check_request(v,method)


def request(pair, dry, cue=False):
    label = 'Answer association v1 | Revision A/T/R' if cue else 'Question Modality v2 | Revision ABox'
    note = ('Nine independent revisions, balanced binary probes and matched text controls.' if cue else
            'Independent Open, MCQ and positive Yes/No edits on 80 revisions. Evaluate all variants including reverse Yes/No.')
    split = 'test --cue_bias_v1' if cue else 'test_abox_revision'
    method,model = pair.split('|')
    args = [sys.executable,'scripts/dash.py','--json','launch','run_experiment','--main-config',
            '--label',f'{label} | {method} {model}',
            '--note',note,
            f'--extra=--split {split} --final_only --sids_prompt_format auto']
    if dry:
        args.append('--dry-run')
    args += ['--','--method',method,'--model',model,'--evaluation_modes','sid','--edit_mode','single',
             '--data_path',str(DATA),'--sids_eval_formats','all']
    for fmt in FORMATS:
        args.extend(['--sids_edit_formats',fmt])
    return json.loads(subprocess.check_output(args,cwd=ROOT))


def main(live, cue=False):
    if cue:
        sys.path.insert(0,str(ROOT/'docs/investigations/yes_bias'))
        from prepare import preflight as validate_cues
        validate_cues()
    else:
        preflight()
    out = ROOT/'results/investigations/yes_bias' if cue else OUT
    profile = json.loads(PROFILE.read_text())['configs']
    pairs = sorted(profile, key=lambda p: (p.split('|')[1]!='qwen3-4b',p.split('|')[1],p.split('|')[0]!='ft',p))
    assert len(pairs)==15
    log = out/'launches.jsonl'
    done = {j['pair']:j for j in map(json.loads,log.read_text().splitlines())} if log.exists() else {}
    runs = {}
    with ThreadPoolExecutor(3) as pool:
        for pair, response in zip(pairs,pool.map(lambda p:request(p,True,cue),pairs)):
            rows = response['runs']
            assert len(rows)==3 and not response['skipped_combinations'],response
            assert {r['params']['sids_edit_formats'] for r in rows}==set(FORMATS)
            for row in rows:
                p = row['params']
                args = shlex.split(row['command'])
                assert not row['blockers'] and p['edit_mode']=='single' and p['sids_eval_formats']=='all',row
                assert p['ds_size']=='full' and p['seed']==0 and args[args.index('--split')+1]==('test' if cue else 'test_abox_revision')
                assert ('--cue_bias_v1' in args)==cue
                assert args[args.index('--sids_edit_formats')+1]==p['sids_edit_formats']
                assert args[args.index('--sids_eval_formats')+1]=='all'
                overrides = dict(args[i+1].split('=',1) for i,v in enumerate(args) if v=='--hparam')
                assert {k:json.loads(v) for k,v in overrides.items()}==profile[pair]['config']
                name = row['run_name']
                assert name not in runs and (pair in done or not (RUNS/name).exists()),name
                runs[name] = dict(pair=pair,format=p['sids_edit_formats'],config=profile[pair]['config'])
            print('Verified', pair, flush=True)
    assert len(runs)==45
    if not live:
        return
    out.mkdir(parents=True,exist_ok=True)
    plan = out/'plan.json'
    if plan.exists():
        assert json.loads(plan.read_text())==runs
    else:
        plan.write_text(json.dumps(runs,indent=2)+'\n')
    for pair in pairs:
        if pair not in done:
            res = request(pair,False,cue)
            done[pair] = dict(pair=pair,launch_id=res['launch_id'],jobs=[dict(name=j['run_name'],id=j['job_id']) for j in res['jobs']])
            with log.open('a') as f:
                print(json.dumps(done[pair]),file=f)
        entry=done[pair]
        print(entry,flush=True)
        assert {j['name'] for j in entry['jobs']}=={k for k,v in runs.items() if v['pair']==pair}
        for j in entry['jobs']:
            name=j['name']
            dest=out/FORMATS[runs[name]['format']]
            dest.mkdir(exist_ok=True)
            link=dest/name
            if not link.is_symlink():
                link.symlink_to(os.path.relpath(RUNS/name,dest),target_is_directory=True)


if __name__=='__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--cue-bias',action='store_true')
    parser.add_argument('--launch',action='store_true')
    opts=parser.parse_args()
    main(opts.launch,opts.cue_bias)
