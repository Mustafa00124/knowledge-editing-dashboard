"""Raw completions, conditional scoring and case-level traces for the SID comparisons."""
from collections import defaultdict
from pathlib import Path
import json
import re
import unicodedata

from benchmark_data import AXES


def generate(model, tok, device, prompts, limit):
    """Greedy continuations only. Do not decode the input or feed gold labels to generation."""
    import torch
    old = tok.padding_side
    try:
        tok.padding_side = "left"
        with torch.inference_mode():
            inputs = tok(prompts, padding=True, return_tensors="pt").to(device)
            ids = model.generate(**inputs, do_sample=False, num_beams=1, max_new_tokens=limit,
                                 pad_token_id=tok.pad_token_id, use_cache=True)
            return tok.batch_decode(ids[:, inputs["input_ids"].shape[1]:], skip_special_tokens=True)
    finally:
        tok.padding_side = old


def normalized(value):
    return " ".join(unicodedata.normalize("NFKC", str(value)).casefold().split())


def score(answer, labels, mode):
    """Return None for a missing reference. Never count an empty answer as a match."""
    text = normalized(answer)
    for label in labels:
        key = normalized(label)
        if not key:
            continue
        if mode == "ripple":
            if len(key) == 1 and not key.isdigit():
                continue
            # Do not match a short name inside another word.
            if re.search(r"(?<!\w)" + re.escape(key) + r"(?!\w)", text):
                return True
        elif mode == "cloze":
            if text.startswith(key) and (len(text) == len(key) or text[len(key)] in " .,;:!?()"):
                return True
        elif text.rstrip(".!?") == key.rstrip(".!?") and text.rstrip(".!?"):
            return True
    return False if any(normalized(x) and (mode != "ripple" or len(normalized(x)) > 1
                                          or normalized(x).isdigit()) for x in labels) else None


def final_answer(text, mode):
    if mode == "cot":
        # Ignore later demonstrations and mentions in the intermediate steps.
        block = re.split(r"\n\s*Question:", text, maxsplit=1)[0]
        m = re.search(r"(?:^|\n)\s*Answer:[ \t]*([^\n]*)", block, re.I)
        return m[1].strip() if m else ""
    if mode == "ripple":
        return text.strip()
    return text.strip().partition("\n")[0].strip()


class Queries:
    """Cache repeated probes only within one model state and one example."""
    def __init__(self, ask, context):
        self.ask, self.context = ask, context
        self.items = {}

    def add(self, prompt, mode, labels):
        limit = {"ripple": 20, "qa": 32, "cot": 128, "cloze": 32}[mode]
        key = (self.context + prompt, limit)
        self.items.setdefault(key, [])
        result = {"mode": mode, "labels": list(dict.fromkeys(labels))}
        self.items[key].append(result)
        return result

    def run(self):
        groups = defaultdict(list)
        trace = []
        for prompt, limit in self.items:
            groups[limit].append(prompt)
        for limit, prompts in groups.items():
            for start in range(0, len(prompts), 4):
                batch = prompts[start:start + 4]
                outputs = self.ask(batch, limit)
                if len(outputs) != len(batch):
                    raise ValueError("Generation count mismatch")
                for prompt, text in zip(batch, outputs):
                    for result in self.items[prompt, limit]:
                        answer = final_answer(text, result["mode"])
                        result.update(query=len(trace), answer=answer,
                                      correct=score(answer, result["labels"], result["mode"]))
                    trace.append(dict(prompt=prompt, continuation=text, max_new_tokens=limit))
        return trace


def labels(query):
    return [s for a in query["answers"] for s in [a["value"], *a["aliases"]] if s]


def combine(values, rule):
    if rule not in ("AND", "OR"):
        raise ValueError(f"Unknown test condition {rule}")
    if not values or None in values:
        return None
    return all(values) if rule == "AND" else any(values)


def ripple(row, queries, before):
    r = row["record"]
    edit, = row["edits"]
    direct = queries.add(edit["prompt"], "ripple", [edit["target_new"], *row["aliases"]["new"]])
    axes = {}
    for axis in AXES:
        tests = []
        for j, test in enumerate(r[axis]):
            if before is None:
                conditions = [queries.add(q["prompt"], "ripple", labels(q)) for q in test["condition_queries"]]
            else:
                conditions = before["axes"][axis][j]["conditions"]
            checks = [queries.add(q["prompt"], "ripple", labels(q)) for q in test["test_queries"]]
            tests.append(dict(conditions=conditions, checks=checks, rule=test["test_condition"]))
        axes[axis] = tests
    trace = queries.run()
    for tests in axes.values():
        for test in tests:
            if before is not None:
                # The condition responses live in the step-zero trace.
                test["conditions"] = [dict(x, step=0) for x in test["conditions"]]
            passed = combine([x["correct"] for x in test["checks"]], test["rule"])
            test["eligible"] = (passed is not None and
                                all(q["correct"] is True for q in test["conditions"]))
            test["passed"] = passed
    old = edit["ground_truth"]
    old_hit = score(direct["answer"], [old, *row["aliases"]["old"]], "ripple") if old else None
    return dict(split=r["example_type"], direct=direct, old_hit=old_hit, axes=axes, trace=trace)


def mquake(row, queries, before, examples):
    r = row["record"]
    post = before is not None
    chain = r["new_single_hops" if post else "single_hops"]
    triples = r["orig"]["new_triples" if post else "triples"]
    edits = {}
    for change in row["edits"]:
        j = change["hop"]
        target = r["new_single_hops"][j]
        edits[j] = queries.add(change["prompt"], "cloze", [target["answer"], *target["answer_alias"]])
    hops = []
    for j, hop in enumerate(chain):
        if post and j in edits:
            hops.append(edits[j])
        else:
            prefix = examples["relations"][triples[j][1]].strip()
            prompt = f"{prefix}\nQ: {hop['question']} A:"
            hops.append(queries.add(prompt, "qa", [hop["answer"], *hop["answer_alias"]]))
    gold = "new_answer" if post else "answer"
    refs = [r[gold], *r[gold + "_alias"]]
    standard, cot = [], []
    for question in r["questions"]:
        standard.append(queries.add(f"{examples['standard']}\nQ: {question} A:", "qa", refs))
        cot.append(queries.add(f"{examples['cot']}\n\nQuestion: {question}\nThoughts:", "cot", refs))
    trace = queries.run()
    alternate = "answer" if post else "new_answer"
    for item in standard + cot:
        item["other_answer_hit"] = score(item["answer"], [r[alternate], *r[alternate + "_alias"]], "qa")
    return dict(edits=list(edits.values()), hops=hops, standard=standard, cot=cot, trace=trace)


def metric(values):
    values = [v for v in values if v is not None]
    return {"n": len(values), "sum": sum(values),
            "accuracy": sum(values) / len(values) if values else None}


def aggregate(name, cases, successful=None):
    if name == "MQuAKE":
        result = {"edit_wise": metric(e["correct"] for c in cases for e in c["edits"]),
                  "instance_wise": metric(all(h["correct"] for h in c["hops"]) for c in cases)}
        for mode in ("standard", "cot"):
            result[mode] = metric(any(x["correct"] for x in c[mode]) for c in cases)
        return result
    result = {"edit_success": metric(c["direct"]["correct"] for c in cases),
              "old_fact": metric(c["old_hit"] for c in cases)}
    for axis in AXES:
        per_record, eligible, used = [], 0, 0
        for c in cases:
            values = [t["passed"] for t in c["axes"][axis] if t["eligible"]]
            eligible += len(values)
            use = c["direct"]["correct"] if successful is None else c["id"] in successful
            if use and values:
                per_record.append(sum(values) / len(values))
                used += len(values)
        result[axis] = dict(metric(per_record), eligible_tests=eligible, scored_tests=used,
                            total_tests=sum(len(c["axes"][axis]) for c in cases))
    return result


def headline(name, scores):
    # The dashboard's common rate fields are percentages. RippleEdits has six
    # separate axes. Do not invent a pooled portability score.
    key = "edit_wise" if name == "MQuAKE" else "edit_success"
    def pct(metric):
        value = scores.get(metric, {}).get("accuracy")
        return None if value is None else 100 * value
    return dict(edit_succ=pct(key), portability=pct("standard"),
                locality=None, fluency=None)


class Evaluator:
    def __init__(self, sample, context, samples_dir):
        self.name = sample["benchmark"]
        self.examples = sample.get("examples")
        self.context = context
        self.path = Path(samples_dir)
        self.before, self.after = {}, {}

    def evaluate(self, rows, step, ask):
        cases = []
        for row in rows:
            rid = row["id"]
            previous = self.before[rid] if step else None
            prefix = ""
            if self.context and step:
                prefix = "".join(f"Imagine that {e['prompt']} {e['target_new']}.\n" for e in row["edits"])
            q = Queries(ask, prefix)
            if self.name == "MQuAKE":
                case = mquake(row, q, previous, self.examples)
            else:
                case = ripple(row, q, previous)
            case.update(id=rid, index=row["index"], source=row["source"])
            cases.append(case)
            destination = self.after if step else self.before
            if rid in destination:
                raise ValueError(f"Duplicate evaluation: {rid} at {step}")
            destination[rid] = case
        scores = aggregate(self.name, cases)
        path = self.path / f"benchmark_step_{step:06d}.json"
        path.write_text(json.dumps(dict(step=step, benchmark=self.name, scores=scores, cases=cases),
                                   ensure_ascii=False, indent=1) + "\n", encoding="utf8")
        return headline(self.name, scores)

    def summary(self):
        if not self.before or self.before.keys() != self.after.keys():
            raise ValueError("Incomplete before/after benchmark evaluation")
        groups = defaultdict(list)
        for rid, case in self.after.items():
            if self.name == "MQuAKE":
                groups[f"hops_{len(case['hops'])}"].append(rid)
                groups[f"edits_{len(case['edits'])}"].append(rid)
                if all(e["correct"] for e in case["edits"]):
                    groups["all_edits_succeeded"].append(rid)
                if all(h["correct"] for h in self.before[rid]["hops"]):
                    groups["known_chain_before"].append(rid)
            else:
                groups[case["split"]].append(rid)
                if self.before[rid]["old_hit"]:
                    groups["known_original_before"].append(rid)

        # Use the same post-edit gate for the paired pre-edit target-hit diagnostic.
        successful = {rid for rid, c in self.after.items() if c.get("direct", {}).get("correct")}

        def paired(ids):
            return dict(records=len(ids), before=aggregate(self.name, [self.before[i] for i in ids], successful),
                        after=aggregate(self.name, [self.after[i] for i in ids]))
        return dict(paired(self.before), groups={k: paired(ids) for k, ids in groups.items()})


def paired_gaps(name, edited, context):
    """Method vs in-context control on the same cases and eligible tests."""
    if set(edited) != set(context):
        raise ValueError("Comparison requires the same case IDs")
    pairs = defaultdict(list)
    for rid, e in edited.items():
        c = context[rid]
        if name == "MQuAKE":
            if len(e["edits"]) != len(c["edits"]):
                raise ValueError(f"Different edit counts in {rid}")
            pairs["edit_wise"].extend((x["correct"], y["correct"]) for x, y in zip(e["edits"], c["edits"]))
            pairs["instance_wise"].append(tuple(all(h["correct"] for h in case["hops"]) for case in (e, c)))
            for mode in ("standard", "cot"):
                pairs[mode].append(tuple(any(p["correct"] for p in case[mode]) for case in (e, c)))
        else:
            succeeded = (e["direct"]["correct"], c["direct"]["correct"])
            pairs["edit_success"].append(succeeded)
            if not all(succeeded):
                continue
            for axis in AXES:
                a, b = e["axes"][axis], c["axes"][axis]
                if len(a) != len(b):
                    raise ValueError(f"Different test counts in {rid}/{axis}")
                shared = [(x["passed"], y["passed"]) for x, y in zip(a, b) if x["eligible"] and y["eligible"]]
                if shared:
                    pairs[axis].append(tuple(sum(v)/len(v) for v in zip(*shared)))
    names = ("edit_wise", "instance_wise", "standard", "cot") if name == "MQuAKE" else ("edit_success", *AXES)
    for key in names:
        p = pairs[key]
        if not p:
            yield key, 0, None, None, None
            continue
        method, control = (100 * sum(v) / len(v) for v in zip(*p))
        yield key, len(p), method, control, control - method
