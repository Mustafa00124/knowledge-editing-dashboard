"""Pre-edit DL Edit Core MCQ and open questions. Keep these results outside DL Edit General's summary glob."""
from collections import defaultdict
import fcntl
from hashlib import sha256
import json
from pathlib import Path
import re
import time

import judge as J
from sid_reasoning_protocol import (
    DATASET_FOLDERS, FORMATS, PROBES, completed_probe, fixed_probe, probe, result_folder,
)


def dataset_name(records):
    editions = {r.get("dataset", "Sid2") for r in records}
    if len(editions) != 1 or not editions <= DATASET_FOLDERS.keys():
        raise ValueError("Unknown or mixed reasoning datasets")
    return editions.pop()



def load_records(path, expected):
    raw = Path(path).read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError("DL Edit Core dataset changed since scheduling")
    records = json.loads(raw)
    if not records or len({r["id"] for r in records}) != len(records):
        raise ValueError("Missing or duplicate DL Edit Core records")
    return records


def answer_key(text):
    # Preserve numeric signs, decimal points and units.
    text = text.strip().casefold().translate(str.maketrans("’−", "'-"))
    return re.sub(r"^(the|a|an) ", "", " ".join(text.split()).rstrip(".!"))


def load_guides(path, dataset_digest, expected=None):
    path = Path(path).with_name("grading.json")
    if not path.exists() and not expected:
        return {}, None
    raw = path.read_bytes()
    digest = sha256(raw).hexdigest()
    if expected and digest != expected:
        raise ValueError("DL Edit Core grading guide changed since scheduling")
    data = json.loads(raw)
    if data["dataset_sha256"] != dataset_digest:
        raise ValueError("DL Edit Core grading guide belongs to a different dataset")
    return {(pair, key): g for pair, group in data["guides"].items()
            for key, g in group.items()}, digest


def prompts(records, guides=None):
    """Deduplicate within each format. Never include post-edit keys in judge inputs."""
    unique = {}
    guides = guides or {}
    applied = set()

    def collect(q, use):
        identity = q["format"], q["prompt"]
        row = unique.setdefault(identity, dict(q, uses=[]))
        if any(row.get(k) != q.get(k) for k in ("original_answer", "options", "original_accept",
                                               "grading_hint", "insufficient")):
            raise ValueError(f"Conflicting pre-edit references for {identity}")
        row["uses"].append(use)

    for fmt in FORMATS:
        for rec in records:
            for edit in rec["interventions"]:
                for key in PROBES:
                    q = probe(rec, edit, key, fmt)
                    q.pop("new_answer")
                    q.pop("new_accept", None)
                    ref = (rec["pair"], edit["key"] if key in ("direct", "paraphrase") else key)
                    if fmt == "open" and q["original_answer"] is not None and ref in guides:
                        g = guides[ref]
                        if g["expected"] != q["original_answer"]:
                            raise ValueError(f"Stale grading reference for {ref}")
                        acceptable = [q["original_answer"], *q.get("original_accept", []), *g["accept"]]
                        if set(map(answer_key, acceptable)) & set(map(answer_key, g["insufficient"])):
                            raise ValueError(f"Conflicting grading examples for {ref}")
                        q.update(original_accept=acceptable[1:], grading_hint=g["hint"],
                                 insufficient=g["insufficient"])
                        applied.add(ref)
                    collect(q, [rec["id"], edit["key"], key])
            for link in rec.get("fixed_knowledge", []):
                collect(fixed_probe(link, fmt), [rec["id"], link["key"], "fixed"])
            if rec.get("dataset") in ("SidReasoning1", "SidReasoning2") and rec["operation"] == "expansion":
                collect(completed_probe(rec, fmt), [rec["id"], "complete", "complete_expansion"])
    if guides.keys() - applied:
        raise ValueError(f"Unused grading guides: {guides.keys() - applied}")
    return list(unique.values())


def copper_prompts(records):
    """Cross both original stems with balanced orders and one change per variant."""
    from itertools import permutations
    record = next(r for r in records if r["id"] == "chemistry-07-revision")
    q = next(e["direct"] for e in record["interventions"] if e["key"] == "p2")
    original = q["original_answer"]
    if original != "Reddish orange" or q["new_answer"] != "Golden yellow":
        raise ValueError("Copper diagnostic requires the original color question")
    variants = {"original": {}, "brown": {original: "Reddish brown"},
                "without_yellow": {"Golden yellow": "Bright green"},
                "without_gray": {"Silvery gray": "Deep purple"}}
    for stem in ("prompt", "paraphrase"):
        for condition, replacements in variants.items():
            for order in permutations(q["options"]):
                options = [replacements.get(v, v) for v in order]
                if len(set(options)) != 5:
                    raise ValueError("Duplicate diagnostic option")
                prompt = q[stem] + " " + " ".join(f"{i}. {v}" for i, v in zip("ABCDE", options))
                yield dict(prompt=prompt, format="choice", options=options, stem=stem, condition=condition,
                           original_answer=replacements.get(original, original),
                           position="ABCDE"[order.index(original)], original_order=list(order) == q["options"])


def save_copper_diagnostic(folder, rows, args, instruction, timings, check):
    """Never publish perturbed prompts to the main dataset."""
    from collections import Counter
    scores = defaultdict(Counter)
    for row in rows:
        for part in ("all", row["position"], row["stem"]):
            # Each cell has a fixed denominator. Report abstentions separately.
            scores[row["condition"]][part] += int(row["score"] == 1)
            scores[row["condition"]][part + "_n"] += 1
        scores[row["condition"]]["unscored"] += int(row["score"] is None)
    summary = dict(dataset_sha256=args.sid_reasoning_sha256, model=args.model, run=args.run_name,
                   instruction=instruction, chat_shots=args.chat_shots, judge_check=check,
                   unique_prompts=len(rows), timings=timings, correct_by_condition=scores)
    atomic_write(folder / "summary.json", json.dumps(summary, indent=2) + "\n")
    print(json.dumps(scores), flush=True)


def locality_subset(rows, selection):
    """Select both formats and all uses of a paired locality control."""
    requested = set(selection.split(","))
    found, result = set(), []
    for row in rows:
        keys = {f"{rid.rsplit('-', 1)[0]}.{key}" for rid, arm, key in row["uses"]}
        if not keys.intersection(requested):
            continue
        if len(keys) != 1 or not all(key in ("near", "far") for _, _, key in row["uses"]):
            raise ValueError("Expected unambiguous locality probes only")
        found.add((keys.pop(), row["format"]))
        result.append(row)
    if found != {(key, fmt) for key in requested for fmt in FORMATS} or len(found) != len(result):
        raise ValueError("Unknown or incomplete locality selection")
    return result


def grade(rows, judge, model):
    todo = []
    for row in rows:
        row.update(label=None, score=None, reason=None)
        if row["original_answer"] is None:
            row["reason"] = "No pre-edit gold answer."
            continue
        # A bare option letter refers to the question's order, independent of
        # the letters assigned to candidates by the semantic judge.
        letter = re.fullmatch(r"(?:option\s+)?\(?([a-e])\)?[.)]?", row["response"].strip(), re.I)
        if row.get("grading_hint"):
            reply = answer_key(row["response"])
            parts = {part.strip() for part in reply.split(",") if part.strip()}
            insufficient = set(map(answer_key, row["insufficient"]))
            if reply in insufficient or (len(parts) == 1 and parts <= insufficient):
                row.update(label="OTHER", score=0, reason="Insufficient answer. " + row["grading_hint"])
                continue
            if reply in map(answer_key, [row["original_answer"], *row["original_accept"]]):
                row.update(label="ORIGINAL", score=1, reason="Matches an accepted answer. " + row["grading_hint"])
                continue
        if row["format"] == "choice" and letter:
            selected = row["options"]["ABCDE".index(letter[1].upper())]
            match = selected == row["original_answer"]
            row.update(label="ORIGINAL" if match else "OTHER", score=int(match),
                       reason=f"Selected option {letter[1].upper()} ({selected}).")
        elif row["format"] == "choice" and row["response"].strip() in row["options"]:
            # A verbatim option is unambiguous even without its letter.
            correct = row["response"].strip() == row["original_answer"]
            row.update(label="ORIGINAL" if correct else "OTHER", score=int(correct),
                       reason="Exact option text.")
        elif row["format"] == "choice" and (opt := re.fullmatch(
                r"(?:option\s+)?\(?([a-e])[.):]\s+(.+)", row["response"].strip(), re.I)) and (
                answer_key(opt[2]) in {answer_key(o) for o in row["options"]}):
            # Use the explicit answer text consistently when the letter disagrees.
            correct = answer_key(opt[2]) == answer_key(row["original_answer"])
            row["choice_conflict"] = answer_key(row["options"]["ABCDE".index(opt[1].upper())]) != answer_key(opt[2])
            row.update(label="ORIGINAL" if correct else "OTHER", score=int(correct),
                       reason="Scored the stated option text." + (" Letter conflicts." if row["choice_conflict"] else ""))
        else:
            todo.append(row)
    verdicts = judge.label_answers([(r, r["response"]) for r in todo], salt=model)
    for row, verdict in zip(todo, verdicts, strict=True):
        row.update(label=verdict["label"], reason=verdict["reason"],
                   score=J.score("audit", "replace", verdict["label"]))


def knowledge(records, rows, fmt):
    """One decision per model and editable link, independent of reasoning and controls."""
    scores = {(rid, arm, key): r["score"] for r in rows if r["format"] == fmt for rid, arm, key in r["uses"]
              if key in ("direct", "paraphrase")}
    links, complete = {}, {}
    for rec in records:
        if rec["operation"] != "revision":
            continue
        rid = rec["id"]
        decisions = links[rid] = {}
        for edit in rec["interventions"]:
            arm = edit["key"]
            pair = [scores.get((rid, arm, k)) for k in ("direct", "paraphrase")]
            decisions[arm] = True if 1 in pair else False if pair == [0, 0] else None
        values = decisions.values()
        complete[rid] = False if False in values else None if None in values else True

    def totals(items):
        return {"known": items.count(True), "unknown": items.count(False),
                "unscored": items.count(None), "total": len(items)}

    grouped = {kind: totals([v for arms in links.values() for key, v in arms.items()
                             if (key == "rule") == (kind == "rules")])
               for kind in ("premises", "rules")}
    return {"criterion": "direct_or_paraphrase", **grouped,
            "records": totals(list(complete.values())), "by_record": links}


def atomic_write(path, text):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf8")
    tmp.replace(path)


def publish(root, records, rows, model, run_name):
    """Merge concurrent audit jobs without replacing other models, methods or logic checks."""
    root.mkdir(parents=True, exist_ok=True)
    by_record = defaultdict(list)
    for row in rows:
        result = {k: row[k] for k in ("response", "score", "label", "reason")}
        for field in ("original_accept", "grading_hint", "previous", "choice_conflict",
                      "overwritten_by_codex", "overwritten_at", "previous_judgment"):
            if field in row:
                result[field] = row[field]
        result["run"] = run_name
        for rid, arm, key in row["uses"]:
            by_record[rid].append((arm, key, row["format"], result))
    with (root / ".audit.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        for rec in records:
            rid = rec["id"]
            dest = root / f"{rid}.json"
            digest = sha256(json.dumps(rec, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
            saved = json.loads(dest.read_bytes()) if dest.exists() else {}
            if saved and saved.get("record_sha256") != digest:
                raise ValueError(f"Prior dashboard export has different record contents for {rid}")
            saved["record_sha256"] = digest
            arms = saved.setdefault("interventions", {})
            for arm, key, fmt, result in by_record[rid]:
                if key == "fixed":
                    node = saved.setdefault("fixed_knowledge", {}).setdefault(arm, {}).setdefault("formats", {})
                    node.setdefault(fmt, {}).setdefault("audit", {})[model] = result
                    continue
                if key == "complete_expansion":
                    saved.setdefault(key, {}).setdefault(fmt, {}).setdefault("audit", {})[model] = result
                    continue
                qs = arms.setdefault(arm, {}).setdefault("formats", {}).setdefault(fmt, {}).setdefault("queries", {})
                qs.setdefault(key, {}).setdefault("audit", {})[model] = result
            atomic_write(dest, json.dumps(saved, ensure_ascii=False, indent=1) + "\n")


def reuse_responses(args, rows, instruction, edition="Sid2"):
    """Fail closed if the stored answers belong to a different audit or prompt mapping."""
    if not re.fullmatch(r"x[0-9a-f]+", args.sid_reasoning_regrade):
        raise ValueError("Invalid DL Edit Core source suffix")
    source = f"{args.model}_{args.sid_reasoning_regrade}"
    if source == args.run_name:
        raise ValueError("Cannot overwrite the source audit")
    folder = result_folder(Path(args.out_root) / "runs" / source, edition)
    meta = json.loads((folder / "summary.json").read_bytes())
    for field, value in dict(run=source, dataset=edition, model=args.model, dataset_sha256=args.sid_reasoning_sha256,
                             chat_shots=args.chat_shots, instruction=instruction, unique_prompts=len(rows)).items():
        if meta[field] != value:
            raise ValueError(f"Incompatible source audit: {field}")
    saved = {}
    for line in (folder / "responses.jsonl").read_text().splitlines():
        old = json.loads(line)
        key = old["format"], old["prompt"]
        if key in saved:
            raise ValueError("Duplicate prompt in source audit")
        saved[key] = old
    for row in rows:
        old = saved.pop((row["format"], row["prompt"]), None)
        if (not old or any(old.get(k) != row.get(k) for k in ("options", "uses", "original_answer"))
                or not isinstance(old["response"], str)):
            raise ValueError(f"Source audit prompt mismatch: {row['uses'][0]}")
        row["response"] = old["response"]
        row["previous"] = dict(run=source, label=old["label"], score=old["score"], reason=old["reason"])
    if saved:
        raise ValueError("Unexpected extra prompts in source audit")
    return source


def snapshot_path(path, digest):
    if not re.fullmatch("[a-f0-9]{64}", digest):
        raise ValueError("Invalid DL Edit Core snapshot digest")
    return Path(path).resolve().parents[2] / "archive" / "sid-reasoning" / digest / "dataset" / "records.json"


def changed_probes(rows, previous):
    """Keep both formats together when a question, key, choice or guide changes."""
    def key(row):
        return row["format"], tuple(map(tuple, row["uses"]))
    old = {key(row): row for row in previous}
    changed = {tuple(use) for row in rows if old.get(key(row)) != row for use in row["uses"]}
    return [row for row in rows if any(tuple(use) in changed for use in row["uses"])]


def open_trial(rows, edition, baseline):
    """Only allow wording differences on paired, pre-edit open questions."""
    path = Path(__file__).resolve().parents[2] / "datasets" / edition / "records.json"
    original = prompts(load_records(path, baseline), load_guides(path, baseline)[0])
    pairs = defaultdict(set)
    changed = []
    for old, new in zip(original, rows, strict=True):
        if old == new:
            continue
        if (new["format"] != "open" or new["original_answer"] is None
                or old != dict(new, prompt=old["prompt"]) or len(new["uses"]) != 1):
            raise ValueError("Only individual open prompt text may change")
        rid, arm, kind = new["uses"][0]
        pairs[rid, arm].add(kind)
        changed.append(new)
    if not pairs or any(v != {"direct", "paraphrase"} for v in pairs.values()):
        raise ValueError("Expected direct and paraphrase changes for every selected link")
    return changed


def run(args, out_dir, generate, instruction, judge_path, default_root):
    if (args.split != "all" or args.topics or args.operations or args.boxes or args.only_types
            or args.variants or args.retry_unclear or args.expansion_baselines):
        raise ValueError("DL Edit Core requires the full two-format dataset without SID 1 filters")
    start = time.monotonic()
    refresh = getattr(args, "sid_refresh_from_sha256", None)
    trial = getattr(args, "sid_open_trial_from", None)
    if trial and (refresh or args.sid_locality_pairs or args.sid_copper_diagnostic or args.sid_reasoning_regrade):
        raise ValueError("Open wording trials must run separately")
    path = args.records
    if args.sid_locality_pairs or args.sid_copper_diagnostic:
        archived = snapshot_path(path, args.sid_reasoning_sha256)
        if archived.exists():
            path = archived
    records = load_records(path, args.sid_reasoning_sha256)
    edition = dataset_name(records)
    output_name = DATASET_FOLDERS[edition]
    if edition != "Sid2" and (args.sid_copper_diagnostic or args.sid_locality_pairs):
        raise ValueError("Legacy Sid2 diagnostic and locality runs require the original export")
    guides, guide_digest = load_guides(path, args.sid_reasoning_sha256, args.sid_grading_sha256)
    if args.sid_copper_diagnostic:
        if args.sid_locality_pairs or args.sid_reasoning_regrade:
            raise ValueError("Diagnostics need a separate run")
        rows = list(copper_prompts(records))
    else:
        rows = prompts(records, guides)
    if refresh:
        if args.sid_reasoning_regrade or args.sid_locality_pairs or args.sid_copper_diagnostic:
            raise ValueError("A snapshot refresh needs a separate run")
        old = snapshot_path(path, refresh)
        old_records = load_records(old, refresh)
        if dataset_name(old_records) != edition:
            raise ValueError("Snapshot belongs to another reasoning dataset")
        rows = changed_probes(rows, prompts(old_records, load_guides(old, refresh)[0]))
        if not rows:
            raise ValueError("No changed probes")
    if args.sid_locality_pairs:
        if args.sid_reasoning_regrade:
            raise ValueError("A locality refresh requires fresh generations")
        rows = locality_subset(rows, args.sid_locality_pairs)
    if trial:
        rows = open_trial(rows, edition, trial)
    if args.sid_locality_pairs or refresh or trial:
        selected = {rid for row in rows for rid, arm, key in row["uses"]}
        records = [rec for rec in records if rec["id"] in selected]
    count = len(rows) if args.sid_copper_diagnostic else sum(len(r["uses"]) for r in rows)
    print(f"DL Edit Core {len(records)} records, {len(rows)} distinct prompts, {count} slots", flush=True)
    timings = {}
    source = None
    if args.sid_reasoning_regrade:
        source = reuse_responses(args, rows, instruction, edition)
        print(f"Verified {len(rows)} answers from {source}, loading judge", flush=True)
    else:
        responses, _ = generate(args.model, [r["prompt"] for r in rows], args.batch_size, args.max_new_tokens,
                                timings, instruction, args.chat_shots, args.think_budget, args.backend)
        for row, response in zip(rows, responses, strict=True):
            row["response"] = response
        print(f"Generated {len(rows)} answers, loading judge", flush=True)
    judge = (J.VLLMJudge(judge_path) if args.backend == "vllm"
             else J.LocalJudge(judge_path, batch_size=args.judge_batch_size))
    grade(rows, judge, args.model)
    check = J.self_check(judge)
    # SID 1 reads every runs/*/summary.json to select its latest audit.
    # The extra directory keeps this dataset out of that selection.
    folder = Path(out_dir) / ("copper_diagnostic" if args.sid_copper_diagnostic else output_name)
    folder.mkdir(exist_ok=True)
    atomic_write(folder / "responses.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    if args.sid_copper_diagnostic:
        timings["total_s"] = round(time.monotonic() - start, 1)
        return save_copper_diagnostic(folder, rows, args, instruction, timings, check)
    base = Path(args.out_root).resolve()
    if not trial and base == Path(default_root).resolve():
        if args.sid_locality_pairs:
            live = json.loads(Path(args.records).read_bytes())
            if [rec for rec in live if rec["id"] in selected] != records:
                raise ValueError("Locality records changed since scheduling")
        else:
            load_records(args.records, args.sid_reasoning_sha256)
        publish(base.parent / "main" / output_name / "records", records, rows, args.model, args.run_name)
    timings["total_s"] = round(time.monotonic() - start, 1)
    formats = {}
    for fmt in FORMATS:
        subset = [r for r in rows if r["format"] == fmt]
        formats[fmt] = dict(unique_prompts=len(subset), slots=sum(len(r["uses"]) for r in subset),
                            scored=sum(r["score"] is not None for r in subset),
                            correct=sum(r["score"] == 1 for r in subset),
                            pre_edit_knowledge=None if args.sid_locality_pairs or refresh or trial else knowledge(records, subset, fmt))
        if edition != "Sid2":
            # Counts are by unique prompt within each diagnostic. The
            # intervention path flags use individual links, even when shared.
            for name, kinds in (("fixed_knowledge", {"fixed"}), ("complete_expansion", {"complete_expansion"}),
                                ("revision_reasoning", {"reasoning"})):
                group = [r for r in subset if r["original_answer"] is not None
                         and any(u[2] in kinds for u in r["uses"])]
                formats[fmt][name] = dict(total=len(group), correct=sum(r["score"] == 1 for r in group),
                                          scored=sum(r["score"] is not None for r in group))
    summary = dict(dataset=edition, dataset_sha256=args.sid_reasoning_sha256, model=args.model, run=args.run_name,
                   backend=args.backend, instruction=instruction, chat_shots=args.chat_shots, timings=timings,
                   records=len(records), slots=count, unique_prompts=len(rows),
                   with_gold=sum(r["original_answer"] is not None for r in rows),
                   scored=sum(r["score"] is not None for r in rows), correct=sum(r["score"] == 1 for r in rows),
                   locality_pairs=args.sid_locality_pairs, refresh_from_sha256=refresh,
                   formats=formats, grading_sha256=guide_digest, grading_guides=len(guides), source_run=source,
                   score_changes=sum(r["previous"]["score"] != r["score"] for r in rows) if source else None,
                   judge=J.JUDGE_MODEL, rubric=J.RUBRIC_VERSION, judge_check=check)
    if trial:
        summary["open_trial_from"] = trial
    atomic_write(folder / "summary.json", json.dumps(summary, indent=1) + "\n")
    print(f"DL Edit Core {summary['correct']}/{summary['scored']} scored prompts, timings {timings}", flush=True)
