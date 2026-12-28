"""Compare the two frozen pre-edit audits on identical records and export review lists."""

import argparse
import csv
import json
from collections import Counter
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEST = ROOT / "results/main/dl_edit_paired"
MODELS = ("qwen3-4b", "smollm3-3b", "llama-3.1-8b-instruct")
FORMATS = ("choice", "open")


def read(path):
    return json.loads(path.read_bytes())


def save_table(name, rows):
    with (DEST / name).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def load(edition, suffix):
    folder = ROOT / f"datasets/SidReasoning{edition}"
    raw = (folder / "records.json").read_bytes()
    records = {r["id"]: r for r in json.loads(raw)}
    summary, score = {}, {}
    reviewer = DEST / "overrides.json"
    overrides = read(reviewer) if reviewer.exists() else []
    for model in MODELS:
        path = ROOT / f"results/model_audit/runs/{model}_x{suffix}/dl_edit_core_{edition}"
        if not path.exists():
            path = path.with_name(f"sid_reasoning_{edition}")
        s = summary[model] = read(path / "summary.json")
        assert s["dataset_sha256"] == sha256(raw).hexdigest()
        assert s["grading_sha256"] == sha256((folder / "grading.json").read_bytes()).hexdigest()
        assert s["model"] == model and s["dataset"] == f"SidReasoning{edition}"
        raw_rows = (path / "responses.jsonl").read_text().splitlines()
        assert len(raw_rows) == s["unique_prompts"]
        for line in raw_rows:
            row = json.loads(line)
            for rid, arm, kind in row["uses"]:
                identity = model, row["format"], rid, arm, kind
                assert identity not in score
                score[identity] = row["score"]
                if row["original_answer"] is not None and row["score"] is None:
                    for o in overrides:
                        if (o["edition"], o["run"], o["format"], o["record"], o["arm"], o["kind"]) == (
                            edition,
                            s["run"],
                            row["format"],
                            rid,
                            arm,
                            kind,
                        ):
                            assert (o["response"], o["expected"]) == (
                                row["response"],
                                row["original_answer"],
                            )
                            score[identity] = o["score"]
    return records, summary, score


def same(x, y):
    return bool(x and y and x.strip().casefold() == y.strip().casefold())


def reasoning(data, rid, model, fmt):
    records, summary, score = data
    r = records[rid]
    rev = r["operation"] == "revision"
    name = "before" if rev else "p1"

    def get(arm, kind):
        return score[model, fmt, rid, arm, kind]

    core = summary[model]["formats"][fmt]["pre_edit_knowledge"]["by_record"]
    basics = not rev or all(core[rid].values())
    fixed = [x for x in r["fixed_knowledge"] if x["scope"] == "extension" and name in x["applies_to"]]
    extras = all(get(x["key"], "fixed") == 1 for x in fixed)
    value = get("p1", "reasoning") if rev else get("complete", "complete_expansion")
    return value, basics, extras


def comparison(a, b):
    rows = []
    for rid, r in a[0].items():
        assert r["pair"] == b[0][rid]["pair"]
        rev = r["operation"] == "revision"
        answer = r["reasoning"]["original_answer"] if rev else r["interventions"][0]["reasoning_answer"]
        copy = any(
            same(e["direct"]["original_answer" if rev else "new_answer"], answer)
            for e in r["interventions"]
        )
        for fmt in FORMATS:
            for model in MODELS:
                x, core1, _ = reasoning(a, rid, model, fmt)
                y, core2, extended = reasoning(b, rid, model, fmt)
                rows.append(
                    dict(
                        record=rid,
                        operation="revision" if rev else "complete_expansion",
                        family=r["family"],
                        topic=r["topic"],
                        type=r["type"],
                        format=fmt,
                        model=model,
                        r1_likelihood=r["storage_likelihood"],
                        r1_exact_core_overlap=copy,
                        r1_correct=x,
                        r2_correct=y,
                        r1_core_known=core1 if rev else None,
                        r2_core_known=core2 if rev else None,
                        r2_added_links_known=extended,
                        all_links_available=core1 and core2 and extended,
                    )
                )
    return rows


def overlap(a, b):
    result = []
    for rid, r in a[0].items():
        for x, y in zip(r["interventions"], b[0][rid]["interventions"], strict=True):
            assert x["direct"] == y["direct"] and x["key"] == y["key"]
            target = x["direct"]["new_answer"]
            result.append(
                dict(
                    record=rid,
                    operation=r["operation"],
                    family=r["family"],
                    type=r["type"],
                    arm=x["key"],
                    direct_target=target,
                    r1_conclusion=x["reasoning_answer"],
                    r2_conclusion=y["reasoning_answer"],
                    r1_exact=same(target, x["reasoning_answer"]),
                    r2_exact=same(target, y["reasoning_answer"]),
                )
            )
    return result


def review(data, edition):
    records, summary, score = data
    result = []
    seen = set()
    for rid, r in records.items():
        for fmt in FORMATS:

            def check(key, scope, kind, question, answer, values):
                identity = (fmt, question)
                if identity in seen:
                    return
                seen.add(identity)
                failed = [m for m, v in values.items() if v is False or v == 0]
                unknown = [m for m, v in values.items() if v is None]
                if failed or unknown:
                    result.append(
                        dict(
                            edition=edition,
                            format=fmt,
                            example=rid,
                            scope=scope,
                            key=key,
                            kind=kind,
                            failures=len(failed),
                            models=" | ".join(failed),
                            unscored=" | ".join(unknown),
                            question=question,
                            answer=answer,
                        )
                    )

            if r["operation"] == "revision":
                for e in r["interventions"]:
                    key = e["key"]
                    q = e["direct"] if fmt == "choice" else e["direct"]["open"]
                    values = {
                        m: summary[m]["formats"][fmt]["pre_edit_knowledge"]["by_record"][rid][key]
                        for m in MODELS
                    }
                    check(key, "editable", e["kind"], q["prompt"], q["original_answer"], values)
                for key, q in r["locality"].items():
                    q = q if fmt == "choice" else q["open"]
                    check(
                        key,
                        "control",
                        key,
                        q["prompt"],
                        q["original_answer"],
                        {m: score[m, fmt, rid, "p1", key] for m in MODELS},
                    )
            for link in r["fixed_knowledge"]:
                key = link["key"]
                check(
                    key,
                    link["scope"],
                    link["kind"],
                    link["prompt"],
                    link["original_answer"],
                    {m: score[m, fmt, rid, key, "fixed"] for m in MODELS},
                )
    return result


def paired(rows):
    valid = [x for x in rows if x["r1_correct"] is not None and x["r2_correct"] is not None]
    n = len(valid)
    a = sum(x["r1_correct"] for x in valid)
    b = sum(x["r2_correct"] for x in valid)
    r1only = sum(x["r1_correct"] == 1 and x["r2_correct"] == 0 for x in valid)
    r2only = sum(x["r1_correct"] == 0 and x["r2_correct"] == 1 for x in valid)
    if not n:
        return "0 | — | — | — | 0 | 0"
    return f"{n} | {a / n:.1%} | {b / n:.1%} | {(a - b) * 100 / n:+.1f} | {r1only} | {r2only}"


def prerequisite_counts(data, edition):
    """Count distinct links, separating editable links from non-edited knowledge."""
    records, _, scores = data
    links = {}
    for rid, r in records.items():
        if r["operation"] == "revision":
            for edit in r["interventions"]:
                key = edit["key"]
                kind = "rule" if key == "rule" else "premise"
                links["editable", kind, rid, key] = {
                    (fmt, model): [scores[model, fmt, rid, key, k] for k in ("direct", "paraphrase")]
                    for fmt in FORMATS
                    for model in MODELS
                }
        for q in r["fixed_knowledge"]:
            value = {
                (fmt, model): [scores[model, fmt, rid, q["key"], "fixed"]]
                for fmt in FORMATS
                for model in MODELS
            }
            for scope in [q["scope"]] + (["before"] if "before" in q["applies_to"] else []):
                identity = (scope, "rule" if q["kind"] == "rule" else "premise", q["prompt"], "")
                if links.setdefault(identity, value) != value:
                    raise ValueError(f"Conflicting grades for {identity}")
    rows = []
    for fmt, formats in (("MCQ", ("choice",)), ("Open", ("open",)), ("Either", FORMATS)):
        for scope in ("editable", "before", "alternate", "extension"):
            for kind in ("premise", "rule"):
                group = [v for k, v in links.items() if k[:2] == (scope, kind)]
                if not group:
                    continue
                missed = Counter()
                counts = Counter()
                unscored = 0
                for item in group:
                    results = {m: [v for f in formats for v in item[f, m]] for m in MODELS}
                    failed = [m for m, values in results.items() if all(v == 0 for v in values)]
                    unscored += sum(None in values and 1 not in values for values in results.values())
                    missed.update(failed)
                    counts[len(failed)] += 1
                rows.append(
                    dict(
                        edition=edition,
                        format=fmt,
                        scope=scope,
                        kind=kind,
                        links=len(group),
                        **{m: missed[m] for m in MODELS},
                        any_model=len(group) - counts[0],
                        two_or_more=counts[2] + counts[3],
                        all_three=counts[3],
                        unscored=unscored,
                    )
                )
    return rows


def write_prerequisites(a, b):
    rows = prerequisite_counts(a, 1) + prerequisite_counts(b, 2)
    save_table("prerequisites.csv", rows)
    text = [
        "# DL Edit Core prerequisite misses",
        "",
        "An editable premise or rule counts as missed when both its direct question and paraphrase were answered incorrectly. A fixed link has one audit probe per format. Either counts a miss only when both formats failed. Unknown grades are excluded from misses. The counts omit reasoning questions, locality controls and fictional links without pre-edit answers.",
        "",
        "Each model column counts misses. The last three columns count distinct questions by the number of models that missed them. A question is counted once within each row.",
        "",
    ]
    for scope, title in [
        ("editable", "Editable revision links"),
        ("before", "Additional Core 2 links on original revision paths"),
        ("alternate", "Alternate links used after a revision"),
        ("extension", "Additional Core 2 links on any path"),
    ]:
        text += ["## " + title, ""]
        if scope == "extension":
            text += ["This group includes the additional links on original revision paths.", ""]
        text += [
            "| Edition | Format | Kind | Total | Qwen3-4B | SmolLM3-3B | Llama-3.1-8B Instruct | Any | At least two | All three |",
            "|---|---|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for row in rows:
            if row["scope"] != scope:
                continue
            text.append(
                "| Core {edition} | {format} | {kind} | {links} | ".format(**row)
                + " | ".join(str(row[k]) for k in (*MODELS, "any_model", "two_or_more", "all_three"))
                + " |"
            )
        text.append("")
    text += [
        "[Download counts](prerequisites.csv) · [Inspect individual misses](review.csv) · [Paired analysis](README.md)",
        "",
    ]
    (DEST / "prerequisites.md").write_text("\n".join(text))


def report(a, b):
    DEST.mkdir(parents=True, exist_ok=True)
    write_prerequisites(a, b)
    pairs = comparison(a, b)
    arms = overlap(a, b)
    failures = review(a, 1) + review(b, 2)
    failures.sort(key=lambda x: (x["format"], -x["failures"], x["scope"], x["example"]))
    save_table("paired.csv", pairs)
    save_table("edit_overlap.csv", arms)
    save_table("review.csv", failures)
    discordant = []
    for i, (records, summary, score) in enumerate((a, b), 1):
        for (model, fmt, rid, key, kind), value in score.items():
            if fmt != "choice" or value != 0 or score[model, "open", rid, key, kind] != 1:
                continue
            rec = records[rid]
            if kind in ("direct", "paraphrase"):
                question = next(e["direct"] for e in rec["interventions"] if e["key"] == key)
            elif kind == "fixed":
                question = next(x for x in rec["fixed_knowledge"] if x["key"] == key)
            elif kind in ("near", "far"):
                question = rec["locality"][kind]
            else:
                question = rec["reasoning"]
            if (kind in ("near", "far") and rec["operation"] == "expansion") or (
                kind in ("reasoning", "near", "far") and key != "p1"
            ):
                continue
            answer = question["original_answer"]
            if kind == "complete_expansion":
                answer = rec["interventions"][0]["reasoning_answer"]
            discordant.append(
                dict(
                    edition=i,
                    model=model,
                    record=rid,
                    key=key,
                    kind=kind,
                    question=question["paraphrase"] if kind == "paraphrase" else question["prompt"],
                    answer=answer,
                )
            )
    if discordant:
        save_table("open_correct_mcq_wrong.csv", discordant)
    lines = [
        "# DL Edit Core paired pre-edit audit",
        "",
        "[Premise and rule misses by model](prerequisites.md)",
        "",
        "The dashboard launches were `20261228-013426-12f6` for DL Edit Core 1 and `20261228-013427-3fce` for DL Edit Core 2."
        if a[1][MODELS[0]]["run"].endswith("_x8f1d7a") and b[1][MODELS[0]]["run"].endswith("_x6c7f81")
        else "",
        "",
        "Each model answered 100 revision questions and 100 fully specified fictional expansion questions per edition and format. Each question counts once, independent of the number of possible edits. Normal incomplete expansions have no pre-edit key and are excluded from accuracy.",
        "",
        "The unit in pooled rows is a model and question. The same questions recur across models. A positive difference favors Core 1. The last columns count paired disagreements, excluding any unscored response on either side.",
    ]
    for op, title in [("revision", "Revision"), ("complete_expansion", "Complete expansion")]:
        lines += [
            "",
            f"## {title}",
            "",
            "| Format | Sample | Pairs | Core 1 | Core 2 | Core 1 − Core 2 (pp) | Core 1 only | Core 2 only |",
            "|---|---|---:|---:|---:|---:|---:|---:|",
        ]
        for fmt, label in [("choice", "MCQ"), ("open", "Open")]:
            rows = [x for x in pairs if x["format"] == fmt and x["operation"] == op]
            groups = [(m, [x for x in rows if x["model"] == m]) for m in MODELS]
            groups += [
                ("All models", rows),
                ("All required links available", [x for x in rows if x["all_links_available"]]),
                ("No exact Core 1 overlap", [x for x in rows if not x["r1_exact_core_overlap"]]),
                ("Concept", [x for x in rows if x["family"] == "concept"]),
                ("Role", [x for x in rows if x["family"] == "role"]),
            ]
            if op == "revision":
                groups.extend(
                    (typ, [x for x in rows if x["r1_likelihood"] == typ])
                    for typ in ("stored-likely", "derived-likely")
                )
            for group, subset in groups:
                lines.append(f"| {label} | {group} | {paired(subset)} |")
    lines += [
        "",
        "In revisions, a core link counts as known if the model answers either the direct or paraphrased probe correctly in that format in both runs. Complete expansions supply the fictional core. The restricted sample also requires every applicable extra Core 2 probe to be correct. Alternate links used only after a revision are excluded. This filter selects easier cases and is descriptive.",
        "",
        "## Audit coverage",
        "",
        "| Edition | Model | Format | Premises | Rules | Control | Alternate links | Added links |",
        "|---|---|---|---:|---:|---:|---:|---:|",
    ]
    for i, (records, summaries, score) in enumerate((a, b), 1):
        for model, s in summaries.items():
            for fmt, tab in s["formats"].items():
                known = tab["pre_edit_knowledge"]
                n = [f"{known[key]['known']}/{known[key]['total']}" for key in ("premises", "rules")]
                controls = [
                    score[model, fmt, rid, "p1", key]
                    for rid, r in records.items()
                    if r["operation"] == "revision"
                    for key in r["locality"]
                ]
                n.append(f"{controls.count(1)}/{len(controls)}")
                for scope in ("alternate", "extension"):
                    qs = {
                        x["prompt"]: score[model, fmt, rid, x["key"], "fixed"]
                        for rid, r in records.items()
                        for x in r["fixed_knowledge"]
                        if x["scope"] == scope
                    }
                    n.append(f"{sum(v == 1 for v in qs.values())}/{len(qs)}" if qs else "—")
                lines.append(f"| Core {i} | {model} | {fmt} | " + " | ".join(n) + " |")
    lines += [
        "",
        "## MCQ prerequisites missed by multiple models",
        "",
        "These counts include a question if at least two models failed it. Editable links have direct and paraphrased probes. Each fixed link has one probe per format. Only the links used in a particular proof are prerequisites for that conclusion.",
        "",
        "| Scope in Core 2 | Missed by two | Missed by three | Total probes |",
        "|---|---:|---:|---:|",
    ]
    before = {
        x["prompt"] for r in b[0].values() for x in r["fixed_knowledge"] if "before" in x["applies_to"]
    }
    for scope, title, total in [
        ("editable", "Editable premise or rule", 250),
        ("control", "Locality", 200),
        ("alternate", "Alternate premise or rule", 133),
        ("extension", "Additional fact or rule on any path", 297),
        ("before", "Additional fact or rule on original revision paths", len(before)),
    ]:
        n = Counter(
            x["failures"]
            for x in failures
            if x["edition"] == 2
            and x["format"] == "choice"
            and (x["question"] in before if scope == "before" else x["scope"] == scope)
        )
        lines.append(f"| {title} | {n[2]} | {n[3]} | {total} |")
    lines += [
        "",
        "## Interpretation and files",
        "",
        f"On the 500 possible interventions the edited answer exactly matches the post-edit reasoning answer {sum(x['r1_exact'] for x in arms)} times in Core 1 and {sum(x['r2_exact'] for x in arms)} times in Core 2. This check ignores case and surrounding whitespace. It misses synonyms. The no-overlap audit subset instead compares the original revision answer or complete expansion answer to its own core answers. The audit measures no post-edit effects.",
        "",
        "The two editions share edits, controls and IDs. Their conclusions, distractors, and background knowledge differ. Neither the observed gap nor the storage label establishes memorization or isolates a causal effect of reasoning depth.",
        "",
        "The open-answer judge can miss valid alternatives. Review raw responses before interpreting small differences.",
        "",
        "- [Per-model reasoning comparisons](paired.csv)",
        "- [Edit target overlaps](edit_overlap.csv)",
        "- [Prerequisite and control failures](review.csv)",
        "- [Open correct and MCQ wrong, by model and record](open_correct_mcq_wrong.csv)",
        "- [Two reviewed verdicts](overrides.json). The original judge left two SmolLM3 answers unscored. Both were reviewed as incorrect. An explicit MCQ distractor affected complete expansions, and an incomplete open response affected a direct rule probe. Run counts below describe the untouched raw files.",
        "",
        "## Provenance",
        "",
        "| Edition | Run | Seconds | Raw scored / with key | Judge check |",
        "|---|---|---:|---:|---:|",
    ]
    for ed, data in enumerate((a, b), 1):
        for m, s in data[1].items():
            check = s["judge_check"]
            lines.append(
                f"| Core {ed} | {s['run']} | {s['timings']['total_s']} | {s['scored']}/{s['with_gold']} | {check['agree']}/{check['total']} |"
            )
    (DEST / "README.md").write_text("\n".join(lines) + "\n")
    print(DEST / "README.md")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r1_suffix")
    parser.add_argument("r2_suffix")
    args = parser.parse_args()
    report(load(1, args.r1_suffix), load(2, args.r2_suffix))
