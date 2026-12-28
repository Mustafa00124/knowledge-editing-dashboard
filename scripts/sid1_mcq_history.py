"""Build the SID 1 paired pre-edit format tracker from saved audit responses."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
import sys
import unicodedata

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "results/model_audit/runs"
OUT = ROOT / "results/main/question_modality"
sys.path.insert(0, str(ROOT / "experiments/model_audit"))
import audit_queries as aq

MODELS = {"qwen3-4b": "Qwen", "llama-3.1-8b-instruct": "Llama", "smollm3-3b": "Smol",
          "qwen3-4b-think": "Qwen thinking", "smollm3-3b-think": "Smol thinking"}
CURRENT = "_op-replace-insert_variants1_xe5203a"
OLD = "_box-abox-tbox_op-replace_variants1"
CORE = ("direct", "paraphrase", "contextual", "cross_lingual", "derived", "unrelated_near", "unrelated_far")


def clean(value):
    return " ".join(unicodedata.normalize("NFKC", str(value)).casefold().split()).strip(" .。!！\"“”")


def md(value):
    return (" ".join(str(value).split()).replace("|", "&#124;").replace("<", "&lt;")
            .replace(">", "&gt;").replace("[", "&#91;").replace("]", "&#93;"))


def metadata():
    items = {}
    for path in sorted((ROOT / "datasets/SidsDataset/records").glob("*/*/*.json")):
        record = json.loads(path.read_bytes())
        if record["edit_operation"] in ("replace", "insert"):
            items[record["id"]] = {
                k: (aq.question_format(kind, q), q)
                for k, kind, _, q in aq.all_queries(record, variants=True) if kind in CORE}
    return items


def plain(path):
    with path.open() as f:
        for line in f:
            row = json.loads(line)
            if row["query_type"] in CORE and row.get("rule") == "original":
                yield row


def pairs(path, items):
    groups = defaultdict(dict)
    for row in plain(path):
        rid, key = row["record_id"], row["query_key"]
        if rid not in items:
            if rid.rsplit("-", 1)[-1].startswith("d"):
                continue
            raise ValueError("Unrecognized record " + rid)
        fmt, q = items[rid][key]
        if fmt not in ("choice", "open"):
            continue
        if (row["prompt"], row["original_answer"]) != (q["prompt"], q.get("reference", q.get("original_answer"))):
            raise ValueError(f"Stale metadata for {rid} {key}")
        group = groups[rid, aq.split_key(key)[0]]
        if fmt in group:
            raise ValueError(f"Duplicate {fmt} at {rid} {key}")
        group[fmt] = row, q
    for k, group in groups.items():
        if "choice" in group and "open" in group:
            op, _ = group["open"]
            mc, q = group["choice"]
            if op["query_type"] != mc["query_type"] or op["language"] != mc["language"]:
                raise ValueError(k)
            yield k, op, mc, q


def historical(path, items):
    # Old files lack format tags for default questions. Only use explicit
    # @choice variants with an open counterpart in the same run.
    groups = defaultdict(dict)
    for r in plain(path):
        key, suffix = aq.split_key(r["query_key"])
        if r["record_id"] in items:
            groups[r["record_id"], key][suffix] = r
    for key, group in groups.items():
        if "@choice" not in group:
            continue
        op = group.get("@open", group.get(""))
        if not op:
            continue
        if "@open" not in group and aq.infer_format(op["query_type"], op) != "open":
            continue
        mc = group["@choice"]
        if clean(op["original_answer"]) == clean(mc["original_answer"]):
            yield key, op, mc


def target_info(mc, q):
    """Only compare exact option-text matches to one identifiable new answer."""
    options = [clean(v) for v in q.get("options", [])]
    new, gold = q.get("new_answer"), mc["original_answer"]
    if (not new or not gold or len(options) < 2 or len(set(options)) != len(options)
            or clean(new) not in options or clean(gold) not in options or clean(new) == clean(gold)):
        return {}
    n = len(options)
    a, b = options.index(clean(gold)), options.index(clean(new))
    # When the prompt paraphrases an option or presents a different order
    # do not trust metadata order for a position analysis.
    prompt = clean(mc["prompt"])
    start = 0
    for word in options:
        pos = prompt.find(word, start)
        if pos == -1:
            break
        start = pos + len(word)
    else:
        pos = 0
    reply = clean(mc["response"])
    choice = options.index(reply) if reply in options else None
    return dict(n=n, gold_position=a+1, target_position=b+1, order_checked=pos != -1,
                selected_position=None if choice is None else choice+1,
                target_hit=None if choice is None or choice == a else choice == b)


def entry(model, k, op, mc, q, run):
    def prev(r):
        return r.get("previous_judgment") or r
    return dict(model=model, record=k[0], probe=k[1], type=mc["query_type"], box=mc["box"],
                operation=mc["edit_operation"], language=mc["language"], run=run,
                open_prompt=op["prompt"], choice_prompt=mc["prompt"], open_key=op["original_answer"],
                choice_key=mc["original_answer"], target=q.get("new_answer"),
                options=json.dumps(q.get("options"), ensure_ascii=False),
                open_response=op["response"], choice_response=mc["response"],
                open_score=op["score"], choice_score=mc["score"],
                initial_open_score=prev(op)["score"], initial_choice_score=prev(mc)["score"],
                open_reason=op["reason"], choice_reason=mc["reason"],
                **target_info(mc, q))


def discordant(row, initial=""):
    return row[initial+"open_score"] == 1 and row[initial+"choice_score"] == 0


def frequency(data):
    counts = Counter((r["open_score"], r["choice_score"]) for r in data)
    n = sum(counts[a, b] for a in (0, 1) for b in (0, 1))
    return [n, counts[1, 0], counts[0, 1], counts[1, 1], counts[0, 0], len(data)-n]


def attraction(data):
    usable = [r for r in data if r.get("n", 0) >= 3 and r["choice_score"] == 0
              and r.get("target_hit") is not None and r["order_checked"]]
    n = len(usable)
    hits = sum(r["target_hit"] for r in usable)
    return [n, hits, f"{hits/n:.1%}" if n else "—", round(sum(1/(r["n"]-1) for r in usable), 1)]


def position_test(data):
    # Randomly reassign future target positions within matched strata.
    # Every paired item participates in the shuffle, including correctly
    # answered items. All settings for the same item retain one shared key.
    groups = defaultdict(dict)
    selected = defaultdict(Counter)
    for r in data:
        if r.get("n", 0) < 3 or not r["order_checked"]:
            continue
        key = r["record"], r["probe"]
        groups[r["type"], r["n"], r["gold_position"]][key] = r["target_position"]
        if r["choice_score"] == 0 and r.get("target_hit") is not None:
            selected[key][r["selected_position"]] += 1
    rng = np.random.default_rng(42)
    scores = np.zeros(10000, dtype=int)
    for keys in groups.values():
        target = np.array(list(keys.values()), dtype=int)
        if not any(selected[k] for k in keys):
            continue
        # Grouping keeps selected answer positions, their frequencies and
        # correlations between models fixed. Draw without replacement.
        order = rng.permuted(np.broadcast_to(target, (len(scores), len(target))), axis=1)
        for i, k in enumerate(keys):
            for j, weight in selected[k].items():
                scores += (order[:, i] == j) * weight
    return scores.mean(), np.quantile(scores, [.025, .975])


def table(lines, headers, rows):
    lines.extend(["", "| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)])
    lines.extend("| " + " | ".join(map(md, row)) + " |" for row in rows)
    lines.append("")


def write(rows, archive):
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT/"MCQ_PAIRS.csv").open("w", newline="", encoding="utf-8-sig") as stream:
        w = csv.DictWriter(stream, fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
        w.writeheader()
        w.writerows(rows)
    main = [r for r in rows if "thinking" not in r["model"]]
    thinking = [r for r in rows if "thinking" in r["model"]]
    misses = [r for r in main if discordant(r)]
    def unique(rs):
        return len({(r["record"], r["probe"]) for r in rs})

    signatures = defaultdict(set)
    for row in rows:
        signatures[row["record"], row["probe"]].add(tuple(row[k] for k in
            ("choice_key", "open_key", "choice_prompt", "open_prompt", "target")))
    if not all(len(v) == 1 for v in signatures.values()):
        raise ValueError("Audit prompts or references differ across model settings")
    matching = [r for r in main if r["choice_prompt"].startswith(r["open_prompt"] + " ")
                and r["choice_key"] == r["open_key"]]
    exact = [r for r in matching if discordant(r)]
    lines = ["# SID 1 open passes and MCQ misses", "",
             f"The three standard models had **{len(misses)} discrepancies across {unique(misses)} distinct questions**. "
             f"The reverse occurred in {frequency(main)[2]} cases. "
             "The question is the same record and base query, including the same language and derived index. "
             "The two variants may use different wording. Each comparison uses the same model and audit run.",
             "", "[All paired observations and judge explanations](MCQ_PAIRS.csv) · [Target analysis](#target-analysis) · "
             "[Current cases](#current-cases) · [Previous grades](#previous-grades) · [Earlier audits](#earlier-audits)",
             "", "## Counts", "",
             "Qwen is Qwen3-4B, Llama is Llama-3.1-8B-Instruct and Smol is SmolLM3-3B. "
             "Thinking runs are additional settings. Only scored pairs enter the four outcome columns."]
    headers = ["Setting", "Scored", "Open only", "MCQ only", "Both", "Neither", "Unresolved"]
    table(lines, headers, [[m, *frequency([r for r in rows if r["model"] == m])] for m in MODELS.values()])
    table(lines, ["Standard models", *headers[1:]], [[k, *frequency([r for r in main if r["type"] == k])]
                                                   for k in CORE] + [["Total", *frequency(main)]])
    lines += [f"**Same wording check.** In {frequency(matching)[0]:,} scored pairs the MCQ starts with the "
              f"entire open question and uses the same answer key. {len(exact)} of those pairs have only the open "
              f"answer correct and {frequency(matching)[2]} have only the MCQ answer correct. "
              f"Across all {len(misses)} open-only cases, {sum(r['choice_key'] != r['open_key'] for r in misses)} "
              "have different gold strings. The tracker preserves those variants, which warrant separate review.", "",
              "## Target analysis", "",
              "These rows cover all paired pre-edit MCQ misses in the three standard models with an exact, uniquely "
              "identifiable option response, a different future target, and at least three options whose listed text "
              "occurs in order in the prompt. Matching ignores case, spacing and terminal punctuation. "
              "The isolated discrepancy row further requires the corresponding open answer to pass. "
              "Two-option questions force the other answer when the model makes an identifiable error, "
              "so they cannot distinguish attractive targets from guessing. SID 1 offers different numbers of choices "
              "and often embeds them in prose. Its raw rates are not directly comparable to SID Reasoning."]
    table(lines, ["Subset", "Eligible errors", "Future target hits", "Hit rate", "Expected hits if uniform among wrong options"],
          [[kind, *attraction([r for r in main if r["type"]==kind])] for kind in CORE[:5]] +
          [[m, *attraction([r for r in main if r["model"]==m])] for m in list(MODELS.values())[:3]] +
          [[f"{n} choices", *attraction([r for r in main if r.get("n") == n])] for n in (3, 4, 6)] +
          [["All", *attraction(main)], ["Open correct too", *attraction(misses)],
           ["Open correct and same wording", *attraction(exact)]])
    average, interval = position_test(main)
    lines += [f"Keeping the selected positions fixed, shuffling target positions 10,000 times (seed 42) "
              f"gives a mean of **{average:.1f}** hits and a central 95% range of **{interval[0]:.0f}–{interval[1]:.0f}**. "
              f"The observed count is **{attraction(main)[1]}**. "
              "The shuffle preserves question type, option count and original answer position, and assigns the same "
              "target position across models for each query. This descriptive check does not control for distractor "
              "plausibility, item dependencies across a record, or selection of the questions for the benchmark.",
              "", "## Current cases", "",
              "Each block includes every model setting that passed open and failed MCQ. A target is the expected "
              "post-edit answer to this particular question. Locality questions have no intended change. "
              "Open and MCQ gold labels are printed separately when their wording differs. "
              "Question texts reproduce the audit prompts, including embedded options."]
    groups = defaultdict(list)
    for r in rows:
        if discordant(r):
            groups[r["record"], r["probe"]].append(r)
    for kind in CORE:
        lines += ["", "### " + kind.replace("_", " ").capitalize()]
        for (rid, probe), group in sorted(groups.items()):
            r = group[0]
            if r["type"] != kind:
                continue
            same = (r["choice_prompt"].startswith(r["open_prompt"] + " ") and r["choice_key"] == r["open_key"])
            lines += ["", f"#### {rid} · {md(probe)}" + (" · Exact stem and key" if same else ""), "", "**Open**  " + md(r["open_prompt"]), "",
                      "**MCQ**  " + md(r["choice_prompt"]), "",
                      "**MCQ key** " + md(r["choice_key"])
                      + (" · **Open key** " + md(r["open_key"]) if r["choice_key"] != r["open_key"] else "")
                      + (" · **Post-edit target** " + md(r["target"]) if r["target"] is not None else "")]
            table(lines, ["Setting","Open response","MCQ response"], [[x["model"],x["open_response"],x["choice_response"]] for x in group])
    changed = [r for r in rows if discordant(r)!=discordant(r,"initial_")]
    lines += ["## Previous grades", "", "The same responses are counted once using the saved final verdict. "
              "These rows changed discrepancy status in an earlier judgment stored with the response."]
    table(lines, ["Setting","Record","Query","Open","MCQ","Open only after review"],
          [[r["model"],r["record"],r["probe"],r["open_response"],r["choice_response"],discordant(r)] for r in changed])
    lines += ["## Earlier audits", "",
              "The earlier ABox and TBox revision panels are separate. Only same-run pairs with explicit choice variants "
              "and a matching gold answer are included. When no explicit open variant exists, the default question must pass "
              "the project’s open-format inference check. Older rows lack reliable target metadata. Source run names follow the table. "
              "Rows can recur across audits. No historical response is paired with a newer response."]
    table(lines, ["Run","Record","Query","Open question","MCQ question","Key","Open response","MCQ response"],
          [[r["model"],r["record"],r["probe"],r["open_prompt"],r["choice_prompt"],r["choice_key"],r["open_response"],r["choice_response"]] for r in archive])
    lines += ["## Coverage and sources", "",
              f"The current panel has {len(rows)} pairs across {unique(rows)} distinct questions. "
              f"Including thinking settings gives {sum(map(discordant,rows))} discrepancies across {len(groups)} distinct questions. "
              f"The historical appendix has {len(archive)} model and run observations. "
              "The current panel uses `results/model_audit/runs/<model>_op-replace-insert_variants1_xe5203a/responses.jsonl`. "
              "The historical panels use the suffix `_box-abox-tbox_op-replace_variants1` and, for Llama and Smol, "
              "the additional suffix `_box-abox-tbox_op-replace_variants1_x75439e` marked x75439e. "
              "Included probes are plain main-split queries with original-answer grading. Expansion controls are included. "
              "Fictional expansions lacking known original answers, prompted hints, dev records and yes/no or truth-value probes "
              "are excluded. No paired deletion audit is available in these panels. "
              "The [SID Reasoning tracker](../sid_reasoning/MCQ_REGRESSIONS.md) is separate.", "",
              "Regenerate from the project root with `python scripts/sid1_mcq_history.py`."]
    (OUT/"MCQ_REGRESSIONS.md").write_text("\n".join(lines)+"\n")
    print("Current",len(rows),frequency(main),unique(misses),len(groups),len(changed),"archive",len(archive))


if __name__ == "__main__":
    items = metadata()
    current, earlier = [], []
    for model, name in MODELS.items():
        folder = RUNS / (model+CURRENT)
        current.extend(entry(name,k,op,mc,q,folder.name) for k,op,mc,q in pairs(folder/"responses.jsonl", items))
        for suffix in (OLD, OLD+"_x75439e"):
            folder = RUNS / (model+suffix)
            if folder.exists():
                earlier.extend(entry(name+(" x75439e" if suffix!=OLD else ""),k,op,mc,{},folder.name)
                               for k,op,mc in historical(folder/"responses.jsonl",items)
                               if op["score"]==1 and mc["score"]==0)
    write(current, earlier)
