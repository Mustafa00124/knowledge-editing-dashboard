"""Read-only audit of the live main RBox revision quartets and their saved proofs."""
import json
import sys
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "datasets/SidsDataset"
sys.path.insert(0, str(DATA / "owl"))
import dlsyntax as dl


def check_record(record, formal, proofs, counts):
    qs = record["queries"]["derived"]
    assert len(qs) == len(formal["queries"]) == 4
    assert len({dl.norm(q["prompt"]) for q in qs}) == 4, "repeated question"
    assert len(proofs) == 4, "missing justifications"
    for i, q in enumerate(qs):
        fq = formal["queries"][i]
        assert fq["q"] == i and "find" in fq and q["format"] == "open", i
        assert q["axiom"] == record["edit"]["axiom"] and not q["bridge_in_prompt"], i
        proof = proofs[i]
        assert proof["q"] == i and proof["verdict"] == "match", (i, "check proof")
        assert not proof.get("no_edit") and not proof.get("chain_gap"), (i, "check chain")
        old = q["original_answer"]
        revised = [v["answer"] for v in (q.get("world_answers") or {}).values()] or [q["new_answer"]]
        post = proof["post"]
        assert post and {v["expected"] for v in post.values()} == set(revised), (i, "proof answers")
        for world, result in post.items():
            justifications = result.get("justifications")
            assert justifications and all(j["uses_edit"] for j in justifications), (i, world)
        choice, *binary = q["variants"]
        assert choice["format"] == "choice" and {old, *revised} <= set(choice["options"]), i
        assert choice["original_answer"] == old and choice["new_answer"] == q["new_answer"], i
        assert len(binary) == 2 and all(v["format"] == "yes_no" for v in binary), i
        assert {(v["original_answer"], v["new_answer"]) for v in binary} == {
            ("yes", "no"), ("no", "yes")}, i
        sets = []
        for answer in [old, *revised]:
            assert answer, (i, "missing answer")
            members = dl.answer_members(fq, answer)
            assert len(members) == len(set(members)) <= 3, (i, answer)
            sets.append(set(members))
        assert sets[0] not in sets[1:], (i, "unchanged answer")
        if i % 2:
            previous = qs[i-1]
            assert q["new_answer"] != previous["new_answer"] or q["new_answer"] is None, (
                i, "repeated endpoint")
            direct, extended = set(qs[i-1]["bridge"]), set(q["bridge"])
            assert direct & extended and extended - direct, (i, "check extension premises")
        counts["questions"] += 1
        counts["empty before"] += int(not sets[0])
        counts["multiple after"] += int(any(len(s) > 1 for s in sets[1:]))
        counts["alternative revisions"] += int(len(revised) > 1)


def main():
    counts = Counter()
    proofs = json.loads((DATA / "owl/justifications.json").read_text())["records"]
    checks = json.loads((DATA / "owl/reason_report.json").read_text())["records"]
    failures = []
    for path in sorted((DATA / "records").glob("*/replace/*.json")):
        record = json.loads(path.read_text())
        if record["box"] != "rbox":
            continue
        rid = record["id"]
        try:
            check_record(record, dl.load_formal(rid), proofs[rid]["queries"], counts)
            assert checks[rid]["status"] == "pass", "failed formal checks"
            assert checks[rid]["input_sha256"] == dl.input_fingerprint(rid), "stale formal checks"
        except (KeyError, AssertionError, ValueError) as error:
            failures.append((rid, str(error)))
        counts["records"] += 1
    for rid, issue in failures:
        print(rid, issue)
    if failures:
        raise SystemExit(f"{len(failures)} records need attention")
    assert counts["records"] == 60 and counts["questions"] == 240
    print(dict(counts))


if __name__ == "__main__":
    main()
