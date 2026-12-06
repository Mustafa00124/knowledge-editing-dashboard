"""The Results page's Model audit headlines: what each audited model already
knew about Sid's Dataset before any editing, from each model's live audit run
(model_audit_reader: the run folder named after the model). The main split's
real facts only (revision and contraction records; expansion facts are made
up), so every model is compared on the same 400 facts.

These are the runs the main models were chosen from; the per-answer view is
the Datasets page, Sid's Dataset, Models: All."""
import itertools
import json
import statistics
from collections import Counter, defaultdict

import config
import model_audit_reader as M
import sigcache
from headline_cards import _D, bars_chart, card, cap, fmt, grid_chart, join, pct

MAIN_RECORDS = config.DATASETS_DIR / "SidsDataset" / "records"
GAPS = {"retrieval_gap": "Missing bridge fact", "rule_gap": "Missing rule", "combination_gap": "Needs both",
        "reasoning_gap": "Fails even with hints"}
BOX = {"abox": "Facts (ABox)", "tbox": "Class rules (TBox)", "rbox": "Relation rules (RBox)"}
VARIANT = {"base": "Base", "instruct": "Instruct", "thinking": "Thinking"}


def inputs_sig():
    return (sigcache.glob_sig(M._runs_dir() or config.RESULTS_DIR, "*/summary.json"),
            sigcache.glob_sig(MAIN_RECORDS, "*/*/*.json"), sigcache.file_sig(M.REGISTRY_FILE))


def _load():
    """[(registry entry, summary, {record: known 0/1})] for every model with a live run."""
    main = set()
    for path in MAIN_RECORDS.glob("*/*/*.json"):
        try:
            main.add(json.loads(path.read_text())["id"])
        except (OSError, ValueError, KeyError):
            continue
    reg = {m["key"]: m for m in M.registry()}
    out = []
    for model, (_, folder) in M._newest_runs().items():
        try:
            summary = json.loads((folder / "summary.json").read_text())
        except (OSError, ValueError):
            continue
        known = {f["record_id"]: f["known"] for f in summary.get("facts", [])
                 if f["record_id"] in main and not f.get("fictional") and f.get("known") in (0, 1)}
        boxes = {f["record_id"]: f.get("box") for f in summary.get("facts", [])}
        topics = {f["record_id"]: f.get("topic") for f in summary.get("facts", [])}
        if known:
            out.append((reg.get(model, {"key": model}), summary, known, boxes, topics))
    order = {k: i for i, k in enumerate(reg)}
    return sorted(out, key=lambda t: order.get(t[0]["key"], 99))


def name(entry):
    fam, tab = entry.get("family_label"), entry.get("tab")
    return f"{fam} · {tab}" if fam and tab else entry["key"]


def share(known):
    return 100 * sum(known.values()) / len(known)


def audit_tab():
    return sigcache.cached("headlines", "model_audit", lambda: (inputs_sig(), sigcache.code_sig("headline_audit")),
                           _audit_tab)


def _audit_tab():
    runs = _load()
    scope = ("Every audited model's live audit run, before any editing; the main split's real facts (revision and "
             "contraction records, 400 facts). Not affected by the answer filter.")
    if not runs:
        return {"key": "audit", "label": "Model audit", "scope": scope,
                "cards": [card("missing", "What did the audited models know?",
                               "No model audit runs in this checkout.", "Needs results/model_audit/runs.")]}
    cards = [_known(runs), _variants(runs), _size(runs), _agreement(runs), _where(runs), _gaps(runs), _judge(runs)]
    return {"key": "audit", "label": "Model audit", "scope": scope, "cards": [c for c in cards if c]}


def _known(runs):
    rows = sorted(((name(e), share(k), e["key"]) for e, _, k, _, _ in runs), key=lambda t: -t[1])
    vals = [v for _, v, _ in rows]
    med = statistics.median(vals)
    edited = [(lab, v, i + 1) for i, (lab, v, key) in enumerate(rows) if key in M.EDITED_MODELS]
    text = (f"Before any editing, the {len(rows)} audited models give the original answer to {fmt(min(vals), 0)}–"
            f"{fmt(max(vals), 0)}% of the real facts (median {fmt(med, 0)}%; up to 400 per model, unclear answers left out). Most: {rows[0][0]} "
            f"({pct(rows[0][1])}); least: {rows[-1][0]} ({pct(rows[-1][1])}).")
    if edited:
        text += " The edited models: " + "; ".join(f"{lab} {pct(v)} ({_nth(r)} of {len(rows)})" for lab, v, r in edited) + "."
    chart = bars_chart([(lab + (" (edited)" if key in M.EDITED_MODELS else ""), [_D(v, v, v)]) for lab, v, key in rows],
                       ["Facts known"])
    return card("known", "How much of Sid's Dataset does each model know before editing?", text,
                "A fact counts as known when the model gives the record's original answer to its direct question "
                "(judged; unclear answers left out). Main split, revision and contraction records; expansion facts "
                "are made up. Each model's live audit run, with its default prompt.", chart,
                verdict="Most of it" if med >= 75 else "More than half" if med >= 50 else "Less than half")


def _nth(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def _variants(runs):
    fam = defaultdict(lambda: defaultdict(list))
    labels = {}
    for e, _, k, _, _ in runs:
        if e.get("variant") in VARIANT:
            fam[e.get("family", e["key"])][e["variant"]].append(share(k))
            labels[e.get("family", e["key"])] = e.get("family_label", e.get("family", e["key"]))
    fams = [f for f in fam if len(fam[f]) > 1]
    if not fams:
        return None
    cols = [v for v in VARIANT if any(v in fam[f] for f in fams)]
    vals = [[statistics.mean(fam[f][v]) if v in fam[f] else None for v in cols] for f in fams]
    diffs = {}
    for v in ("instruct", "thinking"):
        d = [statistics.mean(fam[f][v]) - statistics.mean(fam[f]["base"]) for f in fams if v in fam[f] and "base" in fam[f]]
        if d:
            diffs[v] = (statistics.mean(d), len(d), sum(x > 0 for x in d))
    parts = [f"{VARIANT[v].lower()} vs base {'+' if m >= 0 else ''}{fmt(m)} points on average ({up} of {n} families higher)"
             for v, (m, n, up) in diffs.items()]
    big = max((abs(m) for m, _, _ in diffs.values()), default=0)
    word = lambda v: ("more" if diffs[v][0] > 0 else "less")
    verdict = ("Barely" if big < 3 else
               "; ".join(f"{VARIANT[v]} knows {word(v)}" for v in diffs if abs(diffs[v][0]) >= 3))
    return card("variants", "Does instruction tuning or thinking change what a model knows?",
                cap(join(parts)) + ". Families with only one variant are left out.",
                "Facts known per family and variant (several runs of one variant, such as Qwen3's two instruct "
                "models, are averaged). The difference is per family, then averaged over families. Base models are "
                "asked with a few-shot completion prompt, instruct and thinking models through their chat template, "
                "so part of a difference can be the prompt.",
                grid_chart("Family", "Variant", [labels[f] for f in fams], [VARIANT[v] for v in cols], vals,
                           best="row", key="Facts known (%)"), verdict=verdict)


def _ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2
        i = j + 1
    return r


def _spearman(a, b):
    ra, rb = _ranks(a), _ranks(b)
    ma, mb = statistics.mean(ra), statistics.mean(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return num / den if den else None


def _size(runs):
    pts = sorted(((e.get("params_b"), share(k), name(e)) for e, _, k, _, _ in runs if e.get("params_b")),
                 key=lambda t: t[0])
    if len(pts) < 5:
        return None
    rho = _spearman([p for p, _, _ in pts], [v for _, v, _ in pts])
    big = max(pts, key=lambda t: t[0])
    best = max(pts, key=lambda t: t[1])
    text = (f"Rank correlation between size and facts known: {fmt(rho, 2)} over {len(pts)} models. The largest, "
            f"{big[2]} ({fmt(big[0])}B), knows {pct(big[1])}; the most knowledgeable, {best[2]}, has {fmt(best[0])}B "
            "parameters. Training data and recipe matter more than size in this range.") if rho is not None and rho < 0.5 \
        else f"Rank correlation between size and facts known: {fmt(rho, 2)} over {len(pts)} models."
    return card("size", "Do bigger models know more?", text,
                "Spearman correlation of parameter count with facts known, one point per audited model. Models of "
                "one family share data, so they are not independent points.",
                bars_chart([(f"{lab} ({fmt(p)}B)", [_D(v, v, v)]) for p, v, lab in pts], ["Facts known (by size)"]),
                verdict=None if rho is None else "Yes, mostly" if rho >= 0.5 else "Weakly" if rho >= 0.2 else "Not clearly")


def _agreement(runs):
    facts = set.intersection(*(set(k) for _, _, k, _, _ in runs))
    if not facts:
        return None
    n = len(runs)
    count = Counter(sum(k[f] for _, _, k, _, _ in runs) for f in facts)
    buckets = [("Known by none", lambda c: c == 0), (f"By a few (1–{n // 4})", lambda c: 0 < c <= n // 4),
               ("By some", lambda c: n // 4 < c < n - n // 4), (f"By most ({n - n // 4}–{n - 1})", lambda c: n - n // 4 <= c < n),
               (f"Known by all {n}", lambda c: c == n)]
    rows = [(lab, 100 * sum(v for c, v in count.items() if test(c)) / len(facts)) for lab, test in buckets]
    kappas = []
    for (_, _, a, _, _), (_, _, b, _, _) in itertools.combinations(runs, 2):
        xs = [(a[f], b[f]) for f in facts]
        po = sum(x == y for x, y in xs) / len(xs)
        pa, pb = sum(x for x, _ in xs) / len(xs), sum(y for _, y in xs) / len(xs)
        pe = pa * pb + (1 - pa) * (1 - pb)
        if pe < 1:
            kappas.append((po - pe) / (1 - pe))
    kappa = statistics.mean(kappas)
    allk, none = rows[-1][1], rows[0][1]
    return card("agreement", "Do the models agree on which facts they know?",
                f"{pct(allk)} of the facts are known by all {n} models and {pct(none)} by none; the rest split them. "
                f"Average agreement between two models beyond chance (Cohen's kappa): {fmt(kappa, 2)}. Facts every "
                "model knows make clean revisions for any model; facts none knows are candidates to replace.",
                f"The {len(facts)} real main-split facts every model was asked. Kappa per pair of models, averaged.",
                bars_chart([(lab, [_D(v, v, v)]) for lab, v in rows], ["Share of facts"]),
                verdict="Barely" if kappa < 0.2 else "Fairly" if kappa < 0.4 else "Moderately" if kappa < 0.6 else "Strongly")


def _where(runs):
    by = defaultdict(list)
    for _, _, k, boxes, topics in runs:
        cell = defaultdict(list)
        for f, v in k.items():
            cell[(topics.get(f), boxes.get(f))].append(v)
        for key, vs in cell.items():
            by[key].append(100 * statistics.mean(vs))
    topics = sorted({t for t, _ in by if t})
    boxes = [b for b in BOX if any((t, b) in by for t in topics)]
    vals = [[statistics.mean(by[(t, b)]) if (t, b) in by else None for b in boxes] for t in topics]
    topic_mean = {t: statistics.mean(v for v in row if v is not None) for t, row in zip(topics, vals)}
    box_mean = {b: statistics.mean(vals[i][j] for i in range(len(topics)) if vals[i][j] is not None)
                for j, b in enumerate(boxes)}
    lt, ht = min(topic_mean, key=topic_mean.get), max(topic_mean, key=topic_mean.get)
    lb, hb = min(box_mean, key=box_mean.get), max(box_mean, key=box_mean.get)
    return card("where", "Which topics and knowledge forms are least known?",
                f"Least known topic: {cap(lt)} ({pct(topic_mean[lt])} on average over models); most: {cap(ht)} "
                f"({pct(topic_mean[ht])}). By form: {BOX[lb].lower()} {pct(box_mean[lb])}, {BOX[hb].lower()} "
                f"{pct(box_mean[hb])}.",
                "Facts known per topic and knowledge form, averaged over every audited model.",
                grid_chart("Topic", "Form", [cap(t) for t in topics], [BOX[b] for b in boxes], vals, best=None,
                           key="Facts known (%)"),
                verdict=f"{cap(lt)}; {BOX[lb].split(' (')[0].lower()}")


def _gaps(runs):
    rows, totals = [], Counter()
    for e, s, _, _, _ in runs:
        tally = (s.get("in_context") or {}).get("tally") or {}
        fails = {k: tally.get(k, 0) for k in GAPS}
        n = sum(fails.values())
        if n:
            rows.append({"label": name(e), "values": {GAPS[k]: round(100 * v / n, 1) for k, v in fails.items()}, "n": n})
            totals.update(fails)
    if not rows:
        return None
    total = sum(totals.values())
    top = max(totals, key=totals.get)
    return card("gaps", "When a model fails a derived question, what is missing: a fact, a rule, or the reasoning?",
                "Over every audited model, of the derived questions failed plainly: "
                + ", ".join(f"{GAPS[k].lower()} {pct(100 * totals[k] / total)}" for k in sorted(totals, key=lambda k: -totals[k]))
                + ". A missing bridge fact means the model passes once the fact is given; fails even with hints means "
                "the reasoning itself is missing.",
                "The audit asks a failed derived question again with hints: the bridge facts, the rule, or both. "
                "Missing bridge fact: passes with the facts given; missing rule: passes with the rule; needs both: "
                "only with both; fails even with hints: never. Main and dev records together (the run's tally).",
                {"type": "stacked", "unit": "% of failed derived questions", "keys": list(GAPS.values()), "rows": rows},
                verdict=GAPS[top])


def _judge(runs):
    checks = {}
    for _, s, _, _, _ in runs:
        jc = s.get("judge_check") or {}
        if jc.get("total"):
            checks[(s.get("judge"), jc.get("rubric"))] = jc
    if not checks:
        return None
    lines = [f"{judge} ({rubric}): {jc['agree']} of {jc['total']} ({pct(100 * jc['agree'] / jc['total'])})"
             for (judge, rubric), jc in checks.items()]
    worst = min(100 * jc["agree"] / jc["total"] for jc in checks.values())
    misses = [m for jc in checks.values() for m in jc.get("misses", [])]
    kinds = Counter(f"{m.get('expect')} judged {m.get('got')}" for m in misses)
    return card("judge", "Can the audit's judge be trusted?",
                "Agreement with hand-labelled answers: " + "; ".join(lines) + ". Disagreements: "
                + join(f"{k} ({v})" for k, v in kinds.most_common()) + "."
                + (" Most are a right answer in other words judged a different answer, so the audit slightly "
                   "undercounts what models know." if kinds.get("ORIGINAL judged OTHER", 0) > len(misses) / 2 else ""),
                "Each audit run scores the judge on a fixed set of hand-labelled responses before judging.",
                {"type": "table", "columns": ["Expected", "Judged", "Prompt", "Response"],
                 "rows": [[m.get("expect"), m.get("got"), m.get("prompt"), m.get("response")] for m in misses[:12]]},
                verdict="Yes" if worst >= 95 else "Mostly" if worst >= 85 else "Partly")
