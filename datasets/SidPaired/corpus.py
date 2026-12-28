"""Only new, extended reasoning questions need new corpus searches."""

import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "Sid2"))
sys.path.insert(0, str(here.parent / "SidsDataset"))
import evidence  # noqa: E402
import ig_count  # noqa: E402


def main():
    log = evidence.read_log()

    out = {}
    for path in sorted(here.glob("probes_*.json")):
        for k, queries in json.loads(path.read_text()).items():
            r = {"probes": queries}
            evidence.fill_counts(r, log, ig_count)
            out[k] = [
                dict(
                    query=q,
                    count=log["counts"][q],
                    **(
                        {"redpajama": log["redpajama"][q]}
                        if q == evidence.crosscheck_query(r, log)
                        else {}
                    ),
                )
                for q in queries
            ]
            print(k, out[k], flush=True)
            (here / "corpus.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
