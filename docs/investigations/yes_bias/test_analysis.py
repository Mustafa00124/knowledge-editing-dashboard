"""A uniform No to Yes shift should produce no excess on the edited cue."""
import csv
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import prepare
import analyze


def test_uniform():
    with tempfile.TemporaryDirectory() as d, patch.object(analyze, 'OUT', Path(d)):
        requests, bank = prepare.cue_bias.prepare(prepare.sr.load_sids_requests(
            str(prepare.ROOT/'datasets/SidsDataset/records')))
        folder = Path(d)/'Yes-No'/'demo'
        folder.mkdir(parents=True)
        for i, group in enumerate([requests]+[[x] for x in requests]):
            prepare.cue_bias.collect(bank, group, 'raw', None,
                lambda prompts: [('Yes' if i else 'No','') for p in prompts], folder, i)
        (folder/'summary.json').write_text('{}')
        (Path(d)/'plan.json').write_text(json.dumps({'demo':dict(format='yes_no',pair='mock')}))
        analyze.main()
        with (Path(d)/'by_edit.csv').open() as stream:
            hits=[x for x in csv.DictReader(stream) if x['probe']=='yes_no' and x['group']=='same_cue']
        assert len(hits)==9 and all(x['no_to_yes']=='5' and float(x['excess_vs_same_topic_pp'])==0 for x in hits)


if __name__=='__main__':
    test_uniform()
