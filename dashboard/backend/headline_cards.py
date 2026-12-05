"""The Results page's Headlines: questions about the main runs, answered from
their judged answers (results_headlines.rows), grouped into tabs.

Every number is percent passed, computed as the run summaries compute it
(results_headlines.metric_value): averaged within each record, then over
records; portability is pooled. Claims of a difference rest on a bootstrap
over records: the same 400 resamples of the test records for every estimate,
so two estimates on the same records are compared pairwise. A difference whose
95% interval includes zero is reported as "about the same". Method comparisons
also quote the seed noise (results_headlines._seed_noise).

The "Before the edit" filter keeps answers by what the unedited model answered
(locality questions always count), as on the Table.
"""
import itertools
import statistics
import time
from collections import Counter, defaultdict

import numpy as np

import results_headlines as RH
import sigcache
import sid_responses as SR

B = 400
NA = RH.NA

BEFORE = {
    "not_edit": ("Didn't give the edit's answer", {"knew", "didnt"}),
    "knew": ("Knew the fact", {"knew"}),
    "didnt": ("Didn't know it", {"didnt"}),
    "already": ("Already gave the edit's answer", {"already"}),
    "all": ("All answers", None),
}
DEFAULT_BEFORE = "not_edit"

# Skills a reader asks about, in the order of the dataset's question types.
SKILLS = [("rewrite", "Rewrite"), ("paraphrase", "Paraphrase"), ("context", "Context robustness"),
          ("cross_lingual", "Cross-lingual"), ("consistency", "Propositional"),
          ("portability", "Reasoning (portability)"), ("locality", "Locality")]
SKILL_LABEL = dict(SKILLS)
EDIT_SKILLS = [k for k, _ in SKILLS if k != "locality"]
OPS = ["insert", "replace", "delete"]
KINDS = ["concept", "role", "tbox", "rbox"]
FAMILIES = [("concept", "Concept"), ("relational", "Relational"), ("premise", "Premise revision")]
QTYPE_ORDER = ["direct", "contextual", "paraphrase", "cross_lingual", "functional", "propositional", "derived",
               "unrelated_near", "unrelated_far"]
LANG = {"es": "Spanish", "zh": "Chinese", "en": "English"}
DERIVATION_LABEL = {"chain": "Role chain", "conditional": "Conditional", "existential": "Existential",
                    "forward": "Forward", "inheritance": "Inheritance", "inverse": "Inverse", "joint": "Joint",
                    "subproperty": "Subproperty", "symmetry": "Symmetry", "transitivity": "Transitivity",
                    "universal": "Universal"}


# ------------------------------------------------------------------ words

def fmt(x, d=1):
    return "n/a" if x is None else f"{x:.{d}f}"


def pct(x, d=0):
    return "n/a" if x is None else f"{x:.{d}f}%"


def join(words):
    words = [w for w in words if w]
    if not words:
        return ""
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]


def verdict(v):
    if v is None:
        return "has no answers here"
    if v >= 90:
        return "is solved"
    if v >= 75:
        return "mostly works"
    if v >= 50:
        return "partly works"
    return "mostly fails"


def lab(key, value):
    if key == "derivation":
        return DERIVATION_LABEL.get(value, value)
    if key == "family":
        return dict(FAMILIES).get(value, value)
    if key == "language":
        return LANG.get(value, value)
    if key == "hops":
        return f"{value} hop{'s' if str(value) != '1' else ''}"
    if key == "form":
        return {"and": "And", "or": "Or", "not": "Not"}.get(value, value)
    return RH._label(key, value)


def cap(text):
    return text[:1].upper() + text[1:] if text else text


# ------------------------------------------------------------------ statistics

class Stat:
    __slots__ = ("v", "lo", "hi", "boot", "n")

    def __init__(self, v, boot, n):
        self.v, self.boot, self.n = v, boot, n
        self.lo, self.hi = (float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5)))


class Data:
    """The filtered rows as arrays, and every estimate with its bootstrap."""

    def __init__(self, rows, seed=0):
        self.rows = rows
        records = sorted({r["record"] for r in rows})
        self.R = len(records)
        index = {rid: i for i, rid in enumerate(records)}
        self.rec = np.array([index[r["record"]] for r in rows], dtype=np.int64)
        self.score = np.array([np.nan if r["score"] is None else r["score"] for r in rows], dtype=float)
        self.bits = np.array([r["bits"] for r in rows], dtype=np.int64)
        self._cols = {}
        rng = np.random.default_rng(seed)
        self.W = rng.multinomial(self.R, np.full(self.R, 1.0 / self.R), size=B).astype(float)
        self._memo = {}
        self.scored = ~np.isnan(self.score)

    def col(self, key):
        if key not in self._cols:
            self._cols[key] = np.array([r[key] for r in self.rows], dtype=object)
        return self._cols[key]

    def where(self, **eq):
        m = np.ones(len(self.rows), dtype=bool)
        for k, v in eq.items():
            c = self.col(k)
            m &= np.isin(c, list(v)) if isinstance(v, (list, tuple, set)) else (c == v)
        return m

    def metric_mask(self, part):
        if part in RH.BIT:
            return (self.bits & RH.BIT[part]) != 0
        if part == "reasoning":  # every determinate reasoning question, known or not
            return np.isin(self.col("qtype"), list(RH.REASONED)) & (self.col("determinacy") == "determinate")
        if part == "pool":  # the objective's question types, reasoning known or not
            return (((self.bits & RH.POOL_BITS) != 0) | self.metric_mask("reasoning"))
        if part == "retraction":
            return self.col("qtype") == "functional"
        if part.startswith("qtype:"):
            return self.col("qtype") == part[6:]
        raise KeyError(part)

    def _part(self, mask, part):
        mm = mask & self.metric_mask(part) & self.scored
        if not mm.any():
            return None
        S = np.bincount(self.rec[mm], weights=self.score[mm], minlength=self.R)
        N = np.bincount(self.rec[mm], minlength=self.R).astype(float)
        if part in ("portability", "pool"):
            point = 100 * S.sum() / N.sum()
            denom = self.W @ N
            boot = 100 * (self.W @ S) / np.where(denom > 0, denom, np.nan)
        else:
            has = N > 0
            ratio = np.where(has, S / np.maximum(N, 1), 0.0)
            point = 100 * ratio[has].mean()
            denom = self.W @ has.astype(float)
            boot = 100 * (self.W @ ratio) / np.where(denom > 0, denom, np.nan)
        return point, np.nan_to_num(boot, nan=point), int(N.sum())

    def stat(self, metric="objective", **eq):
        key = (metric, tuple(sorted((k, tuple(sorted(v)) if isinstance(v, (list, set, tuple)) else v)
                                    for k, v in eq.items())))
        if key in self._memo:
            return self._memo[key]
        mask = self.where(**eq)
        parts = RH.OBJECTIVE_PARTS if metric == "objective" else (metric,)
        got = [self._part(mask, p) for p in parts]
        out = None
        if all(g is not None for g in got):
            out = Stat(sum(g[0] for g in got) / len(got), sum(g[1] for g in got) / len(got), sum(g[2] for g in got))
        self._memo[key] = out
        return out

    def levels(self, key, metric="pool", **eq):
        """Levels of a factor that have answers for the metric, in display order."""
        mask = self.where(**eq) & self.metric_mask(metric if metric != "objective" else "paraphrase") & self.scored
        seen = set(self.col(key)[mask]) - {NA, "unclear"}
        order = {"method": RH.METHOD_ORDER, "operation": OPS, "kind": KINDS, "qtype": QTYPE_ORDER,
                 "family": [f for f, _ in FAMILIES]}.get(key)
        if order:
            return [v for v in order if v in seen] + sorted(v for v in seen if v not in order)
        if key == "topic":
            spec = next(levels for k, _, levels in RH.FACTORS if k == "topic")
            return [v for v, _ in spec if v in seen]
        try:
            return sorted(seen, key=lambda v: (int(v), v))
        except (TypeError, ValueError):
            return sorted(seen)


def diff(a, b):
    """(difference, low, high, clear) of two paired estimates."""
    if a is None or b is None:
        return None
    d = a.boot - b.boot
    lo, hi = float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))
    return a.v - b.v, lo, hi, lo > 0 or hi < 0


def spread_is_real(stats):
    """Is the best level clearly above the worst (paired bootstrap)?"""
    best = max(stats, key=lambda s: s.v)
    worst = min(stats, key=lambda s: s.v)
    return diff(best, worst)[3]


# ------------------------------------------------------------------ charts

def bars_chart(rows, groups, unit="%", domain=(0, 100)):
    """rows: [(label, [Stat or None per group])] -> grouped bars with 95% whiskers."""
    return {"type": "bars", "unit": unit, "domain": list(domain), "groups": groups,
            "rows": [{"label": label, "values": [None if s is None else round(s.v, 1) for s in stats],
                      "lo": [None if s is None else round(s.lo, 1) for s in stats],
                      "hi": [None if s is None else round(s.hi, 1) for s in stats]} for label, stats in rows]}


def grid_chart(row_label, col_label, rows, cols, values, best="col", unit="%", scale=(0, 100)):
    """values[i][j] (numbers or None); best marks the highest per column or row."""
    marks = []
    if best == "col":
        for j in range(len(cols)):
            col = [(values[i][j], i) for i in range(len(rows)) if values[i][j] is not None]
            if len(col) > 1:
                marks.append([max(col)[1], j])
    elif best == "row":
        for i in range(len(rows)):
            row = [(values[i][j], j) for j in range(len(cols)) if values[i][j] is not None]
            if len(row) > 1:
                marks.append([i, max(row)[1]])
    return {"type": "grid", "unit": unit, "rows_label": row_label, "cols_label": col_label, "rows": rows,
            "cols": cols, "values": [[None if v is None else round(v, 2 if unit == "r" else 1) for v in r]
                                     for r in values], "best": marks, "best_of": "row" if best == "row" else "column",
            "scale": list(scale)}


def card(cid, question, answer, how, chart=None):
    return {"id": cid, "question": question, "answer": answer, "how": how, "chart": chart}


POOL_HOW = ("Pass rate over the objective's question types (paraphrase, cross-lingual, propositional and every "
            "determinate reasoning question, known before the edit or not), so expansion records count too.")
CI_HOW = ("Intervals and \"clearly\" come from a bootstrap over the test records (400 resamples, the same for "
          "every estimate, so two estimates are compared on the same resamples); a difference whose 95% interval "
          "includes zero is called about the same.")


# ------------------------------------------------------------------ helpers over factors

def compare(D, key, metric="pool", **eq):
    """[(level, Stat)] for a factor's levels with answers."""
    out = []
    for v in D.levels(key, metric, **eq):
        s = D.stat(metric, **{**eq, key: v})
        if s is not None:
            out.append((v, s))
    return out


def order_text(key, pairs, metric_word="pass"):
    pairs = sorted(pairs, key=lambda t: -t[1].v)
    best, worst = pairs[0], pairs[-1]
    real = spread_is_real([s for _, s in pairs])
    text = (f"{lab(key, best[0])} is highest ({pct(best[1].v)}) and {lab(key, worst[0])} lowest "
            f"({pct(worst[1].v)}), a gap of {fmt(best[1].v - worst[1].v)} points")
    text += ", well beyond chance." if real else ", within what record-to-record chance allows."
    return text


def consistency_text(D, key, across, metric="pool"):
    """Is the order of `key`'s levels the same within every level of `across`?"""
    tops, bottoms, orders = {}, {}, {}
    for a in D.levels(across, metric):
        pairs = compare(D, key, metric, **{across: a})
        if len(pairs) < 2:
            continue
        ranked = [v for v, _ in sorted(pairs, key=lambda t: -t[1].v)]
        orders[a] = ranked
        tops[a] = ranked[0]
        bottoms[a] = ranked[-1]
    if not orders:
        return ""
    if len({tuple(o) for o in orders.values()}) == 1:
        return f"The order is the same for every {RH._label('method', '') and ''}{_factor_word(across)}."
    top, bottom = Counter(tops.values()), Counter(bottoms.values())
    word = _factor_word(across)
    if len(top) == 1:
        text = f"{lab(key, next(iter(top)))} is highest for every {word}"
    else:
        text = "Highest per " + word + ": " + "; ".join(f"{lab(across, a)} {lab(key, t)}" for a, t in tops.items())
    if len(bottom) == 1:
        text += f", and {lab(key, next(iter(bottom)))} lowest for every {word}."
    else:
        text += (". Lowest per " + word + ": " + "; ".join(f"{lab(across, a)} {lab(key, t)}"
                                                           for a, t in bottoms.items()) + ".")
    return text


def _factor_word(key):
    return {"method": "method", "model": "model", "operation": "edit operation", "kind": "knowledge form",
            "topic": "topic", "qtype": "question type"}.get(key, key)


def grid_of(D, rkey, ckey, metric="pool", best="col", **eq):
    rows = D.levels(rkey, metric, **eq)
    cols = D.levels(ckey, metric, **eq)
    vals = [[(lambda s: None if s is None else s.v)(D.stat(metric, **{**eq, rkey: r, ckey: c})) for c in cols]
            for r in rows]
    return grid_chart(next(l for k, l, _ in RH.FACTORS if k == rkey) if rkey in RH.FACTOR_KEYS else rkey,
                      next(l for k, l, _ in RH.FACTORS if k == ckey) if ckey in RH.FACTOR_KEYS else ckey,
                      [lab(rkey, r) for r in rows], [lab(ckey, c) for c in cols], vals, best=best)


def failure_chart(D, key, metric="pool", **eq):
    words = RH.FAIL_WORDS
    rows = []
    for v in D.levels(key, metric, **eq):
        m = D.where(**{**eq, key: v}) & D.metric_mask(metric) & D.scored & (D.score == 0)
        c = Counter(D.col("outcome")[m])
        total = sum(c[k] for k in words)
        if total:
            rows.append({"label": lab(key, v), "values": {words[k]: round(100 * c[k] / total, 1) for k in words},
                         "n": total})
    return {"type": "stacked", "unit": "% of failures", "keys": list(words.values()), "rows": rows}


def failure_text(chart, who):
    if not chart["rows"]:
        return "No failures."
    keys = chart["keys"]
    groups = defaultdict(list)
    for r in chart["rows"]:
        k = max(r["values"], key=r["values"].get)
        groups[k].append(f"{r['label']} {fmt(r['values'][k], 0)}%")
    parts = [f"{join(v)} mostly {k[0].lower() + k[1:]}" for k, v in sorted(groups.items(), key=lambda t: -len(t[1]))]
    orig = keys[0]
    most = max(chart["rows"], key=lambda r: r["values"][orig])
    least = min(chart["rows"], key=lambda r: r["values"][orig])
    lead = (f"Every {who} mostly {next(iter(groups))[0].lower() + next(iter(groups))[1:]}"
            f" ({join(next(iter(groups.values())))} of failures)." if len(groups) == 1 else
            "By " + who + ": " + "; ".join(parts) + " (share of failures).")
    return (lead + f" Keeping the original answer ranges from {fmt(least['values'][orig], 0)}% of failures "
            f"({least['label']}) to {fmt(most['values'][orig], 0)}% ({most['label']}).")


def runs(D):
    return [(me, mo) for me in D.levels("method", "pool") for mo in D.levels("model", "pool")]


def run_label(me, mo):
    return f"{lab('method', me)} on {lab('model', mo)}"


# ------------------------------------------------------------------ Overview

def tab_overview(D, ctx):
    SKILLS = [(k, l) for k, l in globals()['SKILLS'] if D.stat(k) is not None]  # skills with answers under this filter
    cards = []
    rr = runs(D)
    # 1. Peak performance.
    obj = {r: D.stat("objective", method=r[0], model=r[1]) for r in rr}
    rows = []
    best_per = {}
    for skill, label in SKILLS:
        vals = sorted(((D.stat(skill, method=me, model=mo), (me, mo)) for me, mo in rr if D.stat(skill, method=me, model=mo)),
                      key=lambda t: -t[0].v)
        if not vals:
            continue
        (b, br), (s, sr) = vals[0], vals[1] if len(vals) > 1 else (vals[0])
        best_per[skill] = (b, br)
        d = diff(b, s)
        rows.append([label, run_label(*br), fmt(b.v), run_label(*sr), "+" + fmt(b.v - s.v) + ("" if d and d[3] else " (tie)")])
    have_obj = [r for r in rr if obj[r] is not None]
    if have_obj:
        top = max(have_obj, key=lambda r: obj[r].v)
        lead = (f"The best run overall is {run_label(*top)}, with an objective of {fmt(obj[top].v)}. ")
    else:
        lead = "The objective is not defined under this filter (its portability part needs questions the model knew). "
    owners = Counter(lab("method", br[0]) for _, br in best_per.values())
    cards.append(card(
        "peak", "What is the best performance we got, and from which method and model?",
        lead + "Per skill the best run is: " + "; ".join(
            f"{SKILL_LABEL[k]} {fmt(b.v)} ({run_label(*br)})" for k, (b, br) in best_per.items()) +
        f". Peaks come from {join(f'{m} ({n})' for m, n in owners.most_common())}: no single method holds them all."
        if len(owners) > 1 else lead,
        "Each skill's metric per run (method × model), as in the run summaries. The margin is over the second-best "
        "run; \"tie\" when the bootstrap interval of the difference includes zero. " + CI_HOW,
        {"type": "table", "columns": ["Skill", "Best run", "Score", "Runner-up", "Margin"], "rows": rows}))
    # 2. Verdict paragraph.
    parts = []
    for skill in ("rewrite", "paraphrase", "context", "cross_lingual", "portability", "consistency"):
        if skill in best_per:
            b, br = best_per[skill]
            parts.append((skill, b.v))
    groups = defaultdict(list)
    for skill, v in parts:
        groups[verdict(v)].append(f"{SKILL_LABEL[skill].lower()} ({fmt(v, 0)})")
    order = ["is solved", "mostly works", "partly works", "mostly fails"]
    sentence = "; ".join(f"{join(groups[w])} {'are' if len(groups[w]) > 1 else w.split()[0]} {w.split(' ', 1)[1]}"
                         if len(groups[w]) > 1 else f"{groups[w][0]} {w}" for w in order if groups[w])
    loc_best = best_per.get("locality")
    strong = [r for r in have_obj if obj[r].v >= 75] if have_obj else []
    loc_strong = max((D.stat("locality", method=me, model=mo).v for me, mo in strong), default=None)
    para = (f"At its best, parameter editing does this: {sentence}. ")
    if loc_best:
        para += (f"Leaving unrelated knowledge alone is where it breaks down: the best locality is "
                 f"{fmt(loc_best[0].v, 0)} ({run_label(*loc_best[1])})")
        para += (f", but the runs that edit well (objective 75 or more) keep at most {fmt(loc_strong, 0)}. "
                 if loc_strong is not None else ". ")
    weakest = min(parts, key=lambda t: t[1]) if parts else None
    if weakest:
        para += (f"The hardest part is {SKILL_LABEL[weakest[0]].lower()}: even the best run reaches only "
                 f"{fmt(weakest[1], 0)}. Editing changes the stated fact far more reliably than what follows from it.")
    cards.append(card(
        "verdict", "In general, how well can parameter editing do?", para,
        "Each skill's best run, worded by fixed bands: 90 or more is solved, 75-90 mostly works, 50-75 partly "
        "works, below 50 mostly fails. This marks the ceiling of what these methods reach on Sid's Dataset.",
        bars_chart([(SKILL_LABEL[k], [best_per[k][0]]) for k, _ in SKILLS if k in best_per], ["Best run"])))
    # 3. Skill owners.
    methods = D.levels("method", "pool")
    vals = [[(lambda s: None if s is None else s.v)(D.stat(k, method=m)) for k, _ in SKILLS] for m in methods]
    owner = {}
    for j, (k, _) in enumerate(SKILLS):
        col = [(vals[i][j], methods[i]) for i in range(len(methods)) if vals[i][j] is not None]
        if col:
            owner[k] = max(col)[1]
    by_owner = defaultdict(list)
    for k, m in owner.items():
        by_owner[m].append(SKILL_LABEL[k].lower())
    cards.append(card(
        "owners", "Does one method win everything, or do different methods own different skills?",
        ("One method leads every skill: " + lab("method", next(iter(by_owner))) + "." if len(by_owner) == 1 else
         "Different methods lead different skills: " + "; ".join(
             f"{lab('method', m)} leads {join(ks)}" for m, ks in by_owner.items()) + "."),
        "Each skill's metric per method, averaged over the two models (records first, as in the summaries). "
        "The leader of each column is marked.",
        grid_chart("Method", "Skill", [lab("method", m) for m in methods], [l for _, l in SKILLS], vals, best="col")))
    # 4. Margins.
    rows_m = []
    fams = {"training": ["ft", "lora", "loco"], "locate": ["alphaedit", "lti"]}
    text_bits = []
    for k, label in SKILLS:
        st = sorted(((D.stat(k, method=m), m) for m in methods if D.stat(k, method=m)), key=lambda t: -t[0].v)
        if len(st) < 2:
            continue
        d = diff(st[0][0], st[1][0])
        best_t = max((D.stat(k, method=m) for m in fams["training"] if D.stat(k, method=m)), key=lambda s: s.v)
        best_l = max((D.stat(k, method=m) for m in fams["locate"] if D.stat(k, method=m)), key=lambda s: s.v)
        rows_m.append([label, lab("method", st[0][1]), fmt(st[0][0].v), lab("method", st[1][1]),
                       ("+" if d[0] >= 0 else "") + fmt(d[0]) + ("" if d[3] else " (tie)"),
                       ("+" if best_t.v >= best_l.v else "") + fmt(best_t.v - best_l.v)])
        if d[3]:
            text_bits.append(f"{lab('method', st[0][1])} on {label.lower()} (+{fmt(d[0])})")
    cards.append(card(
        "margins", "How far ahead of the competition are the leaders?",
        (("Clear leads (beyond chance): " + join(text_bits) + ". ") if text_bits else
         "No method leads any skill clearly: the top two are within chance everywhere. ") +
        "Between the families, the best training method is ahead of the best locate-and-edit method on every "
        "editing skill, and behind on locality (last column).",
        "Per skill: the leader and runner-up method (averaged over models), the leader's margin with \"tie\" when "
        "its bootstrap interval includes zero, and the best training method (FT-M, LoRA, LoCo) minus the best "
        "locate-and-edit method (AlphaEdit, LTI). " + CI_HOW,
        {"type": "table", "columns": ["Skill", "Leader", "Score", "Runner-up", "Lead", "Training - locate-and-edit"],
         "rows": rows_m}))
    # 5. Where the edit stops spreading.
    keys = [k for k, _ in SKILLS if k not in ("rewrite", "locality")]
    drops = []
    for m in methods:
        rw = D.stat("rewrite", method=m)
        drops.append((lab("method", m), [None if not D.stat(k, method=m) or not rw else
                                         _drop_stat(D.stat(k, method=m), rw) for k in keys]))
    avg = {k: statistics.mean(r[1][i].v for r in drops if r[1][i]) for i, k in enumerate(keys)
           if any(r[1][i] for r in drops)}
    worst = max(avg, key=avg.get)
    least = min(avg, key=avg.get)
    cards.append(card(
        "spreading", "Where does the edit stop spreading?",
        f"Models take the edit almost perfectly when asked directly, then lose it step by step. The smallest drop "
        f"from rewrite is {SKILL_LABEL[least].lower()} ({fmt(avg[least], 0)} points on average); the largest is "
        f"{SKILL_LABEL[worst].lower()} ({fmt(avg[worst], 0)} points). The model has the new fact but cannot reason "
        f"with it.",
        "Rewrite minus each skill, per method (averaged over models). Bigger bars mean more of the edit is lost.",
        bars_chart(drops, [SKILL_LABEL[k] for k in keys], unit=" pts")))
    return cards


class _D:
    __slots__ = ("v", "lo", "hi")

    def __init__(self, v, lo, hi):
        self.v, self.lo, self.hi = v, lo, hi


def _drop_stat(s, rw):
    d = rw.boot - s.boot
    return _D(rw.v - s.v, float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5)))


# ------------------------------------------------------------------ Methods

def tab_methods(D, ctx):
    SKILLS = [(k, l) for k, l in globals()['SKILLS'] if D.stat(k) is not None]  # skills with answers under this filter
    cards = []
    methods = D.levels("method", "pool")
    models = D.levels("model", "pool")
    noise = ctx["noise"]
    metric = "objective" if all(D.stat("objective", method=m) for m in methods) else "pool"
    mword = "objective" if metric == "objective" else "pass rate"
    st = {m: D.stat(metric, method=m) for m in methods}
    order = sorted(methods, key=lambda m: -st[m].v)
    top = order[0]
    ties = []
    for m in order[1:]:
        d = diff(st[top], st[m])
        band = max(noise.get((m, mo)) or 0 for mo in models) + max(noise.get((top, mo)) or 0 for mo in models)
        if not d[3] or d[0] <= band / 2:
            ties.append(m)
    rest = [m for m in order[1:] if m not in ties]
    text = f"{lab('method', top)} has the highest {mword} ({fmt(st[top].v)})"
    if ties:
        text += (f", but {join(lab('method', m) for m in ties)} {'is' if len(ties) == 1 else 'are'} within chance or "
                 f"seed noise of it: no clear winner among {join(lab('method', m) for m in [top] + ties)}")
    if rest:
        text += ". Behind: " + ", ".join(f"{lab('method', m)} by {fmt(st[top].v - st[m].v)}" for m in rest) + " points"
    cards.append(card(
        "ranking", "Which method is best overall, and by how much?", text + ".",
        f"The {mword} per method, averaged over the two models; whiskers are 95% bootstrap intervals. A method "
        "counts as tied with the leader when the difference's interval includes zero or the gap is within the "
        "seed noise (half the summed objective ranges over five seeds per configuration, seed sensitivity study). "
        + CI_HOW,
        bars_chart([(lab("method", m), [st[m]]) for m in order], [mword.capitalize()])))
    # 2. Order on both models.
    per = {mo: sorted(methods, key=lambda m: -(D.stat(metric, method=m, model=mo) or Stat(0, np.zeros(B), 0)).v)
           for mo in models}
    same = len({tuple(v) for v in per.values()}) == 1
    swaps = []
    if not same:
        a, b = models[0], models[1]
        for x, y in itertools.combinations(methods, 2):
            if (per[a].index(x) < per[a].index(y)) != (per[b].index(x) < per[b].index(y)):
                dd = [diff(D.stat(metric, method=x, model=mo), D.stat(metric, method=y, model=mo)) for mo in models]
                swaps.append(f"{lab('method', x)} and {lab('method', y)}" +
                             ("" if any(d and d[3] for d in dd) else " (within chance)"))
    cards.append(card(
        "by_model", "Does the order of methods hold on both models?",
        "Yes: the same order on both models." if same else
        "Mostly. " + "; ".join(f"{lab('model', mo)}: {' > '.join(lab('method', m) for m in per[mo])}" for mo in models)
        + ". Swapped pairs: " + join(swaps) + ".",
        f"The {mword} per method and model.",
        grid_of(D, "method", "model", metric, best="col")))
    # 3. Profiles.
    vals = [[(lambda s: None if s is None else s.v)(D.stat(k, method=m)) for k, _ in SKILLS] for m in methods]
    lines = []
    col_mean = [statistics.mean(v[j] for v in vals if v[j] is not None) for j in range(len(SKILLS))]
    for i, m in enumerate(methods):
        rel = [(vals[i][j] - col_mean[j], SKILLS[j][1]) for j in range(len(SKILLS)) if vals[i][j] is not None]
        hi, lo = max(rel), min(rel)
        lines.append(f"{lab('method', m)} stands out at {hi[1].lower()} ({'+' if hi[0] >= 0 else ''}{fmt(hi[0], 0)} "
                     f"vs the average method) and falls furthest behind at {lo[1].lower()} ({fmt(lo[0], 0)})")
    cards.append(card(
        "profiles", "What is each method good and bad at, compared with the others?", "; ".join(lines) + ".",
        "Each skill per method, averaged over the two models. Strengths and weaknesses are relative: the method's "
        "score minus the average of the five methods on that skill.",
        grid_chart("Method", "Skill", [lab("method", m) for m in methods], [l for _, l in SKILLS], vals, best="col")))
    # 4. Trade-off.
    pts = []
    for me in methods:
        for mo in models:
            o, l = D.stat(metric, method=me, model=mo), D.stat("locality", method=me, model=mo)
            if o and l:
                pts.append({"label": run_label(me, mo), "method": lab("method", me), "x": round(l.v, 1), "y": round(o.v, 1)})
    above = [p for p in pts if p["x"] >= 70]
    best_above = max(above, key=lambda p: p["y"]) if above else None
    hi_edit = [p for p in pts if p["x"] < 70]
    cards.append(card(
        "tradeoff", "What does each method trade: editing reach against leaving other knowledge alone?",
        (f"Training methods edit further ({mword} {fmt(min(p['y'] for p in hi_edit), 0)}-"
         f"{fmt(max(p['y'] for p in hi_edit), 0)}) but keep only {fmt(min(p['x'] for p in hi_edit), 0)}-"
         f"{fmt(max(p['x'] for p in hi_edit), 0)} locality, under the 70 gate. " if hi_edit else "") +
        (f"Above the gate the best is {best_above['label']} ({mword} {fmt(best_above['y'], 0)}). No run is good at "
         f"both." if best_above else "No run keeps locality above 70."),
        "Each point is one run. The dashed line is the locality gate (70) used in tuning.",
        {"type": "scatter", "x": "Locality (%)", "y": f"{mword.capitalize()} (%)", "gate_x": 70, "points": pts}))
    # 5. Families.
    fam = {"Training (FT-M, LoRA, LoCo)": ["ft", "lora", "loco"], "Locate-and-edit (AlphaEdit, LTI)": ["alphaedit", "lti"]}
    fam_rows, gaps = [], []
    for k, label in SKILLS:
        a = D.stat(k, method=fam["Training (FT-M, LoRA, LoCo)"])
        b = D.stat(k, method=fam["Locate-and-edit (AlphaEdit, LTI)"])
        if a and b:
            fam_rows.append((label, [a, b]))
            gaps.append((a.v - b.v, label))
    big = max(gaps)
    small = min(gaps, key=lambda t: abs(t[0]))
    cards.append(card(
        "families", "Training vs locate-and-edit: how big is the gap, and where is it largest?",
        f"The gap is largest on {big[1].lower()} ({fmt(big[0])} points for training) and smallest on "
        f"{small[1].lower()} ({fmt(small[0])}). " + ("Locate-and-edit wins locality by "
                                                    f"{fmt(-dict((l, g) for g, l in gaps).get('Locality', 0))} points."
                                                    if "Locality" in dict((l, g) for g, l in gaps) else ""),
        "Each skill over all runs of a family (both models), records first.",
        bars_chart(fam_rows, list(fam))))
    # 6. What changes the ranking.
    rows_c, changers = [], []
    for key in ("model", "operation", "kind", "qtype", "topic"):
        tops = {}
        for v in D.levels(key, "pool"):
            pairs = compare(D, "method", "pool", **{key: v})
            if len(pairs) > 1:
                tops[v] = max(pairs, key=lambda t: t[1].v)[0]
        c = Counter(tops.values())
        rows_c.append([_factor_word(key).capitalize(), str(len(tops)), str(len(c)),
                       ", ".join(f"{lab('method', m)} {n}" for m, n in c.most_common())])
        if len(c) > 1:
            changers.append(_factor_word(key))
    cards.append(card(
        "rank_changers", "Which factors change which method comes out on top?",
        ("The leading method changes across " + join(changers) + ". Among the training methods the lead is small "
         "and moves; the locate-and-edit methods never lead.") if changers else "The same method leads everywhere.",
        "Within each level of a factor, the method with the highest pass rate on the objective's question types. "
        + POOL_HOW,
        {"type": "table", "columns": ["Factor", "Levels", "Different leaders", "Leads"], "rows": rows_c}))
    # 7. Failures.
    fc = failure_chart(D, "method")
    cards.append(card("failures", "When a method fails, how does it fail?", failure_text(fc, "method"),
                      "Failed answers on the objective's question types, by what the judge saw: the original answer "
                      "(the edit did not take), another answer, or none. " + POOL_HOW, fc))
    # 8. Cost.
    cost = ctx["cost"]
    crow = []
    for m in methods:
        sec = [cost[(m, mo)]["edit_sec"] / max(cost[(m, mo)]["edits"], 1) for mo in models if (m, mo) in cost]
        mem = [cost[(m, mo)]["mem"] / 1024 for mo in models if (m, mo) in cost and cost[(m, mo)]["mem"]]
        if sec:
            crow.append((lab("method", m), statistics.mean(sec), statistics.mean(mem) if mem else None))
    fast = min(crow, key=lambda t: t[1])
    slow = max(crow, key=lambda t: t[1])
    cards.append(card(
        "cost", "What does each method cost?",
        f"{fast[0]} is the cheapest edit ({fmt(fast[1])} s per edit) and {slow[0]} the most expensive "
        f"({fmt(slow[1])} s, {fmt(slow[1] / fast[1])}× as long). Peak GPU memory ranges "
        f"{fmt(min(t[2] for t in crow if t[2]))}-{fmt(max(t[2] for t in crow if t[2]))} GB.",
        "Edit time per edit (the run's editing seconds over its 600 edits, evaluation excluded) and peak GPU "
        "memory, averaged over the two models, from the run summaries.",
        {"type": "table", "columns": ["Method", "Seconds per edit", "Peak GPU memory (GB)"],
         "rows": [[l, fmt(s), fmt(g)] for l, s, g in crow]}))
    return cards


# ------------------------------------------------------------------ Models

def tab_models(D, ctx):
    cards = []
    models = D.levels("model", "pool")
    methods = D.levels("method", "pool")
    metric = "objective" if all(D.stat("objective", model=mo) for mo in models) else "pool"
    mword = "objective" if metric == "objective" else "pass rate"
    st = {mo: D.stat(metric, model=mo) for mo in models}
    a, b = sorted(models, key=lambda mo: -st[mo].v)[:2]
    d = diff(st[a], st[b])
    per = [(m, diff(D.stat(metric, method=m, model=a), D.stat(metric, method=m, model=b))) for m in methods]
    wins = [m for m, dd in per if dd and dd[0] > 0]
    cards.append(card(
        "better", "Which model edits better on average, and by how much?",
        f"{lab('model', a)} edits better: {mword} {fmt(st[a].v)} vs {fmt(st[b].v)}, {fmt(d[0])} points "
        f"({'clear' if d[3] else 'within chance'}). It is ahead for {len(wins)} of {len(methods)} methods"
        + (f"; the exception{'s are' if len(methods) - len(wins) > 1 else ' is'} "
           f"{join(lab('method', m) for m in methods if m not in wins)}." if len(wins) < len(methods) else ".")
        + " The gap is largest for " + lab('method', max(per, key=lambda t: t[1][0] if t[1] else -99)[0]) + ".",
        f"The {mword} per model over all methods, and per method. " + CI_HOW,
        bars_chart([(lab("method", m), [D.stat(metric, method=m, model=mo) for mo in models]) for m in methods]
                   + [("All methods", [st[mo] for mo in models])], [lab("model", mo) for mo in models])))
    # 2. What each model knew (unfiltered, one run per model: every run's step 0 is the same model).
    base = ctx["all_rows"]
    first = RH.METHOD_ORDER[0]
    words = {"knew": "Knew the fact", "didnt": "Didn't know it", "already": "Already gave the edit's answer"}
    rows_k, text = [], []
    for mo in models:
        rs = [r for r in base if r["model"] == mo and r["method"] == first and r["prior"] in words]
        c = Counter(r["prior"] for r in rs)
        n = sum(c.values())
        rows_k.append({"label": lab("model", mo), "values": {words[k]: round(100 * c[k] / n, 1) for k in words}, "n": n})
        text.append(f"{lab('model', mo)} knew {pct(100 * c['knew'] / n)} and already gave the edit's answer to "
                    f"{pct(100 * c['already'] / n)}")
    by_q = []
    qts = [q for q in QTYPE_ORDER if q not in ("unrelated_near", "unrelated_far")]
    for mo in models:
        row = []
        for q in qts:
            rs = [r for r in base if r["model"] == mo and r["method"] == first and r["qtype"] == q and r["prior"] in words]
            row.append(100 * sum(r["prior"] == "knew" for r in rs) / len(rs) if rs else None)
        by_q.append(row)
    cards.append(card(
        "knew", "What did each model know before the edit?",
        "; ".join(text) + " of the questions about the edited facts. The rest it answered some other way.",
        "Every question but locality, answered by the unedited model (step 0 of its run; the same for every "
        "method). Not affected by the Before-the-edit filter. The grid gives the share it knew per question type.",
        {"type": "stacked", "unit": "% of questions", "keys": list(words.values()), "rows": rows_k,
         "extra": grid_chart("Model", "Question type", [lab("model", mo) for mo in models],
                             [lab("qtype", q) for q in qts], by_q, best=None)}))
    # 3. Does knowing help?
    full = ctx["full"]
    rows_p = []
    lines = []
    for mo in models:
        k = full.stat("pool", model=mo, prior="knew")
        n = full.stat("pool", model=mo, prior="didnt")
        rows_p.append((lab("model", mo), [k, n]))
        dd = diff(k, n)
        if dd:
            lines.append(f"{lab('model', mo)} {fmt(k.v, 0)} vs {fmt(n.v, 0)} ({'+' if dd[0] >= 0 else ''}{fmt(dd[0])}"
                         f"{'' if dd[3] else ', within chance'})")
    cards.append(card(
        "knowing_helps", "Is a fact easier to edit when the model knew the original?",
        "Pass rate when the model knew the original fact vs when it didn't: " + "; ".join(lines) + ".",
        "Pass rate on the objective's question types, all answers (this card ignores the filter, since it splits by "
        "the same thing). " + POOL_HOW,
        bars_chart(rows_p, ["Knew the fact", "Didn't know it"])))
    # 4. Model x method.
    cards.append(card(
        "model_method", "Does a method's advantage depend on the model?",
        consistency_text(D, "method", "model", metric) + " " +
        f"Every method scores higher on {lab('model', a)}" + ("." if len(wins) == len(methods) else
                                                             f" except {join(lab('method', m) for m in methods if m not in wins)}."),
        f"The {mword} per method and model; the best method per model is marked.",
        grid_of(D, "method", "model", metric, best="col")))
    # 5. Failures.
    fc = failure_chart(D, "model")
    cards.append(card("failures", "When a model fails, how does it fail?", failure_text(fc, "model"),
                      "Failed answers on the objective's question types over all methods. " + POOL_HOW, fc))
    return cards


# ------------------------------------------------------------------ Edit operations

def tab_operations(D, ctx):
    cards = []
    pairs = compare(D, "operation")
    vals = [[(lambda s: None if s is None else s.v)(D.stat(k, operation=o)) for k, _ in SKILLS] for o, _ in pairs]
    cards.append(card(
        "easiest", "Which edit operation is easiest, and which hardest?",
        order_text("operation", pairs) + " Expansion has no portability (it adds a fact the model never held).",
        POOL_HOW + " The grid breaks it down by skill; the best operation per skill is marked. " + CI_HOW,
        {"type": "bars", **bars_chart([(lab("operation", o), [s]) for o, s in pairs], ["Pass rate"]),
         "extra": grid_chart("Operation", "Skill", [lab("operation", o) for o, _ in pairs], [l for _, l in SKILLS],
                             vals, best="col")}))
    cards.append(card(
        "by_method", "Is that the same for every method?", consistency_text(D, "operation", "method"),
        "Pass rate per operation and method. " + POOL_HOW, grid_of(D, "operation", "method", best="col")))
    cards.append(card(
        "by_model", "Is that the same for both models?", consistency_text(D, "operation", "model"),
        "Pass rate per operation and model. " + POOL_HOW, grid_of(D, "operation", "model", best="col")))
    fc = failure_chart(D, "method", operation="delete")
    abst = [(m, D.stat("pool", method=m, operation="delete")) for m in D.levels("method", "pool")]
    best = max(abst, key=lambda t: t[1].v)
    cards.append(card(
        "contraction", "Contraction: do models abstain as they should, or put another answer in?",
        f"After a deletion the model should say it doesn't know. {lab('method', best[0])} abstains most "
        f"({pct(best[1].v)} of contraction questions pass). " + failure_text(fc, "method") +
        " A failure that is not the original answer means the model invented a replacement.",
        "Contraction (delete) records only: pass = abstains or only denies the fact; failures split by what the "
        "model said. " + POOL_HOW, fc))
    keep = []
    for m in D.levels("method", "pool"):
        row = []
        for o in ("replace", "delete"):
            msk = D.where(method=m, operation=o) & D.metric_mask("pool") & D.scored
            row.append(100 * np.mean(D.col("outcome")[msk] == "original") if msk.any() else None)
        keep.append(row)
    rev = statistics.mean(r[0] for r in keep if r[0] is not None)
    dele = statistics.mean(r[1] for r in keep if r[1] is not None)
    cards.append(card(
        "old_survives", "How often does the old answer survive the edit?",
        f"The original answer survives in {pct(rev)} of revision questions and {pct(dele)} of contraction "
        f"questions on average: the old fact is {'harder to remove than to replace' if dele > rev else 'harder to replace than to remove'}.",
        "Share of answers (on the objective's question types) that still give the original answer after the edit. "
        "Expansion has no original answer.",
        grid_chart("Method", "Operation", [lab("method", m) for m in D.levels("method", "pool")],
                   ["Revision (replace)", "Contraction (delete)"], keep, best=None)))
    return cards


# ------------------------------------------------------------------ Topics

def tab_topics(D, ctx):
    cards = []
    pairs = compare(D, "topic")
    overall = D.stat("pool")
    off = [lab("topic", t) for t, s in pairs if diff(s, overall)[3]]
    cards.append(card(
        "variation", "How much do results vary across topics, and is it more than chance?",
        order_text("topic", pairs) + (f" Topics clearly off the overall rate: {join(off)}." if off else
                                      " No topic is clearly off the overall rate: topic works as a control."),
        POOL_HOW + " Whiskers: 95% bootstrap intervals over records. " + CI_HOW,
        bars_chart([(lab("topic", t), [s]) for t, s in sorted(pairs, key=lambda t: -t[1].v)], ["Pass rate"])))
    # Same order across methods? Spearman of topic orders.
    methods = D.levels("method", "pool")
    ranks = {}
    for m in methods:
        p = compare(D, "topic", method=m)
        order = [t for t, _ in sorted(p, key=lambda t: -t[1].v)]
        ranks[m] = {t: i for i, t in enumerate(order)}
    rhos = []
    for x, y in itertools.combinations(methods, 2):
        common = [t for t in ranks[x] if t in ranks[y]]
        rhos.append(RH._pearson([ranks[x][t] for t in common], [ranks[y][t] for t in common]))
    rho = statistics.mean(r for r in rhos if r is not None)
    tops = Counter(min(ranks[m], key=ranks[m].get) for m in methods)
    bottoms = Counter(max(ranks[m], key=ranks[m].get) for m in methods)
    hardest = join(f"{lab('topic', t)} ({n})" for t, n in bottoms.most_common())
    easiest = join(f"{lab('topic', t)} ({n})" for t, n in tops.most_common())
    cards.append(card(
        "best_worst", "Which topics are best and worst, and is that the same for every method?",
        f"Methods {'broadly agree' if rho >= 0.6 else 'partly agree' if rho >= 0.3 else 'barely agree'} on which "
        f"topics are hard (rank correlation {fmt(rho, 2)} on average). "
        f"Hardest topic per method: {hardest}; easiest: {easiest}.",
        "Pass rate per topic and method; the best method per topic is marked. Agreement: Spearman correlation of "
        "the topic order between each pair of methods. " + POOL_HOW,
        grid_of(D, "topic", "method", best="row")))
    # Confounding: expected rate from operation x kind x question type cells.
    msk = D.metric_mask("pool") & D.scored
    cell = defaultdict(list)
    keys = list(zip(D.col("operation")[msk], D.col("kind")[msk], D.col("qtype")[msk], D.col("method")[msk]))
    sc = D.score[msk]
    for k, s in zip(keys, sc):
        cell[k].append(s)
    mean = {k: np.mean(v) for k, v in cell.items()}
    topics = D.col("topic")[msk]
    expected = np.array([mean[k] for k in keys])
    raw, adj = {}, {}
    for t in set(topics):
        sel = topics == t
        exp = expected[sel].mean()
        raw[t] = 100 * np.mean(sc[sel])
        adj[t] = raw[t] - 100 * exp + 100 * np.mean(sc)
    rs = max(raw.values()) - min(raw.values())
    as_ = max(adj.values()) - min(adj.values())
    small = not spread_is_real([s for _, s in compare(D, "topic")])
    cards.append(card(
        "mix", "Is a topic gap really about the topic, or about its mix of edits?",
        f"Adjusting for each topic's mix of operations, knowledge forms and question types changes the spread "
        f"from {fmt(rs)} to {fmt(as_)} points: "
        + ("most of the gap comes from the mix, not the topic." if as_ < rs * 0.6 else
           "the mix does not explain it" if as_ > rs * 0.9 else
           "part of the gap comes from the mix, part from the topics.")
        + (". Either way the gap is small and within chance: topics behave as a control." if small and as_ > rs * 0.9
           else " Either way the gap is small and within chance." if small else ""),
        "Raw: pass rate per topic. Adjusted: the topic's rate minus what its answers would pass at the average "
        "rate of their operation × knowledge form × question type × method cell, plus the overall rate (pooled "
        "answers). " + POOL_HOW,
        bars_chart([(lab("topic", t), [_D(raw[t], raw[t], raw[t]), _D(adj[t], adj[t], adj[t])])
                    for t in sorted(raw, key=lambda t: -adj[t])], ["Raw", "Adjusted for mix"])))
    return cards


# ------------------------------------------------------------------ Knowledge form

def tab_forms(D, ctx):
    cards = []
    kinds = D.levels("kind", "pool")
    vals = [[(lambda s: None if s is None else s.v)(D.stat(k, kind=f)) for k, _ in SKILLS] for f in kinds]
    rw = {f: D.stat("rewrite", kind=f) for f in kinds}
    rs = {f: D.stat("reasoning", kind=f) for f in kinds}
    hard_edit = min(kinds, key=lambda f: rw[f].v if rw[f] else 999)
    hard_spread = min((f for f in kinds if rs[f]), key=lambda f: rs[f].v)
    cards.append(card(
        "hardest", "Which knowledge form is hardest to edit, and which hardest to spread?",
        f"Every form takes the edit itself well (rewrite {fmt(min(s.v for s in rw.values() if s), 0)}-"
        f"{fmt(max(s.v for s in rw.values() if s), 0)}; lowest {lab('kind', hard_edit)}). Spreading is the problem: "
        f"reasoning passes least for {lab('kind', hard_spread)} ({pct(rs[hard_spread].v)}) and most for "
        f"{lab('kind', max((f for f in kinds if rs[f]), key=lambda f: rs[f].v))} "
        f"({pct(max(s.v for s in rs.values() if s))}).",
        "Each skill per knowledge form over all runs; reasoning here counts every determinate reasoning question, "
        "known before or not. The best form per skill is marked.",
        grid_chart("Knowledge form", "Skill", [lab("kind", f) for f in kinds], [l for _, l in SKILLS], vals, best="col")))
    rows = [(lab("kind", f), [rw[f], rs[f]]) for f in kinds]
    rules = [f for f in ("tbox", "rbox") if f in kinds]
    facts = [f for f in ("concept", "role") if f in kinds]
    gap = lambda fs: statistics.mean(rw[f].v - rs[f].v for f in fs if rw[f] and rs[f])
    cards.append(card(
        "rules_reach", "Do rule edits reach the individuals they cover?",
        (f"Partly. A rule edit (TBox or RBox) loses {fmt(gap(rules))} points between stating the rule and using it on "
         f"individuals; a fact edit loses {fmt(gap(facts))} between stating the fact and reasoning from it."
         if rules and facts else "Not enough rule edits to say."),
        "Rewrite vs reasoning (every determinate reasoning question) per knowledge form, all runs.",
        bars_chart(rows, ["Rewrite", "Reasoning"])))
    res = RH._interaction(RH._pool(ctx["rows"]), "method", "kind")
    gtext = ""
    if res:
        (m, f) = res["cell"]
        gtext = (f"The biggest surprise: {lab('method', m)} on {lab('kind', f)} passes "
                 f"{pct(100 * res['rate'])}, {fmt(abs(100 * res['resid']), 0)} points "
                 f"{'above' if res['resid'] > 0 else 'below'} what method and form predict separately.")
    cards.append(card(
        "form_method", "Does which form is easiest or hardest depend on the method?",
        consistency_text(D, "kind", "method") + " " + gtext,
        "Pass rate per knowledge form and method; the prediction adds the method's and the form's effects "
        "(weighted two-way fit). " + POOL_HOW,
        grid_of(D, "kind", "method", best="col")))
    pairs = compare(D, "revision")
    if len(pairs) == 2:
        (a, sa), (b, sb) = pairs
        d = diff(sa, sb)
        cards.append(card(
            "revision", "Belief base vs belief set revision: does the revision type matter?",
            f"{lab('revision', a)} {pct(sa.v)} vs {lab('revision', b)} {pct(sb.v)}: "
            f"{'a clear difference' if d[3] else 'about the same'} ({'+' if d[0] >= 0 else ''}{fmt(d[0])} points). "
            f"Belief set records are few ({sb.n if b == 'set' else sa.n} answers), so the interval is wide.",
            "Pass rate per revision type. Belief set revision asks the model to give up a premise of a derived "
            "fact. " + POOL_HOW + " " + CI_HOW,
            bars_chart([(lab("revision", v), [s]) for v, s in pairs], ["Pass rate"])))
    return cards


# ------------------------------------------------------------------ Question types

def tab_questions(D, ctx):
    cards = []
    methods = D.levels("method", "pool")
    qts = [q for q in QTYPE_ORDER if q not in ("unrelated_near", "unrelated_far")]
    metric_of = lambda q: {"direct": "rewrite", "contextual": "context", "paraphrase": "paraphrase",
                           "cross_lingual": "cross_lingual", "propositional": "consistency",
                           "derived": "reasoning", "functional": "retraction"}[q]
    vals = [[(lambda s: None if s is None else s.v)(D.stat(metric_of(q), method=m)) for q in qts] for m in methods]
    avg = {q: D.stat(metric_of(q)) for q in qts}
    order = sorted((q for q in qts if avg[q]), key=lambda q: -avg[q].v)
    cards.append(card(
        "gradient", "How does the pass rate fall from the direct question to harder ones?",
        "From easiest to hardest: " + ", ".join(f"{lab('qtype', q).lower()} {fmt(avg[q].v, 0)}" for q in order) + ".",
        "Pass rate per question type and method (reasoning: every determinate reasoning question). The best method "
        "per question type is marked.",
        grid_chart("Method", "Question type", [lab("method", m) for m in methods], [lab("qtype", q) for q in qts],
                   vals, best="col")))
    rows, worst = [], None
    for m in methods:
        a, b = D.stat("rewrite", method=m), D.stat("context", method=m)
        if a and b:
            d = _drop_stat(b, a)
            rows.append((lab("method", m), [d]))
            if worst is None or d.v > worst[1]:
                worst = (m, d.v)
    cards.append(card(
        "distractor", "Does a distracting sentence break the edit?",
        f"A distracting sentence costs {fmt(statistics.mean(r[1][0].v for r in rows), 0)} points on average; "
        f"{lab('method', worst[0])} is most fragile ({fmt(worst[1])} points).",
        "Rewrite minus context robustness (the same question behind a sentence mentioning the original answer or "
        "a neutral topic), per method, with 95% intervals.",
        bars_chart(rows, ["Drop (points)"], unit=" pts", domain=(0, 60))))
    langs = sorted(set(D.col("language")[D.metric_mask("cross_lingual")]) - {NA})
    lrows = [(lab("method", m), [D.stat("cross_lingual", method=m, language=l) for l in langs]) for m in methods]
    ls = {l: D.stat("cross_lingual", language=l) for l in langs}
    if len(langs) == 2:
        d = diff(ls[langs[0]], ls[langs[1]])
        better, worse = (langs[0], langs[1]) if d[0] >= 0 else (langs[1], langs[0])
        ltext = (f"{LANG.get(better, better)} carries the edit better: {pct(ls[better].v)} vs {LANG.get(worse, worse)} "
                 f"{pct(ls[worse].v)} ({'clear' if d[3] else 'within chance'}). ")
        ahead = sum(1 for _, ss in lrows if ss[langs.index(better)] and ss[langs.index(worse)]
                    and ss[langs.index(better)].v > ss[langs.index(worse)].v)
        ltext += f"That holds for {ahead} of {len(methods)} methods."
    else:
        ltext = "Pass rate per language: " + ", ".join(f"{LANG.get(l, l)} {pct(s.v)}" for l, s in ls.items()) + "."
    cards.append(card(
        "languages", "Which language carries the edit best?", ltext,
        "The direct question asked in each language, per method. " + CI_HOW,
        bars_chart(lrows + [("All methods", [ls[l] for l in langs])], [LANG.get(l, l) for l in langs])))
    # Locality near vs far and leaks.
    lrows2, leak = [], []
    for m in methods:
        n = D.stat("qtype:unrelated_near", method=m)
        f = D.stat("qtype:unrelated_far", method=m)
        lrows2.append((lab("method", m), [n, f]))
        msk = D.where(method=m) & D.metric_mask("locality") & D.scored & (D.score == 0)
        leak.append((m, 100 * np.mean(D.col("leak")[msk].astype(bool)) if msk.any() else 0.0))
    near, far = D.stat("qtype:unrelated_near"), D.stat("qtype:unrelated_far")
    d = diff(far, near)
    top_leak = max(leak, key=lambda t: t[1])
    cards.append(card(
        "locality", "Is the damage to unrelated knowledge concentrated near the edit?",
        f"Near questions keep their answer {pct(near.v)} of the time, far ones {pct(far.v)} "
        f"({'clearly more damage near the edit' if d[3] and d[0] > 0 else 'about the same'}). When an unrelated "
        f"answer changes, it is rarely to the edit's new answer: at most {pct(top_leak[1])} of changes "
        f"({lab('method', top_leak[0])}). The damage is general drift, not the edit leaking in.",
        "Locality per method: near questions share the subject or topic, far ones nothing. A leak is a changed "
        "answer that now names the edit's new object.",
        bars_chart(lrows2, ["Near", "Far"])))
    rrows = [(lab("method", m), [D.stat("retraction", method=m)]) for m in methods]
    rr = D.stat("retraction")
    if rr:
        best = max(rrows, key=lambda t: t[1][0].v if t[1][0] else -1)
        cards.append(card(
            "retraction", "Once the fact is revised, is the old answer ruled out?",
            f"Asked yes/no whether the old answer still holds, models answer correctly {pct(rr.v)} of the time "
            f"({verdict(rr.v).replace('is ', '')}); best {best[0]} ({pct(best[1][0].v)}).",
            "The functional question: after a revision the old answer should be ruled out (no), after a contraction "
            "unknown. Pass rate per method.",
            bars_chart(rrows, ["Pass rate"])))
    return cards


# ------------------------------------------------------------------ Reasoning

def tab_reasoning(D, ctx):
    cards = []
    methods = D.levels("method", "reasoning")
    der = compare(D, "derivation", "reasoning")
    der = sorted(der, key=lambda t: -t[1].v)
    works = [lab("derivation", v) for v, s in der if s.v >= 75]
    fails = [lab("derivation", v) for v, s in der if s.v < 50]
    cards.append(card(
        "types", "Which reasoning types work and which fail?",
        f"{order_text('derivation', der)} "
        + (f"Working (75 or more): {join(works)}. " if works else "No type reaches 75. ")
        + (f"Failing (under 50): {join(fails)}." if fails else ""),
        "Pass rate per derivation kind of the determinate reasoning questions (known before the edit or not), all "
        "runs, with 95% intervals. " + CI_HOW,
        bars_chart([(lab("derivation", v) + f" ({s.n:,})", [s]) for v, s in der], ["Pass rate"])))
    hops = compare(D, "hops", "reasoning")
    hops = sorted(hops, key=lambda t: int(t[0]))
    d = diff(hops[0][1], hops[-1][1]) if len(hops) > 1 else None
    mono = all(hops[i][1].v >= hops[i + 1][1].v for i in range(len(hops) - 1))
    cards.append(card(
        "hops", "Does reasoning get worse with more hops?",
        "Pass rate by hops: " + ", ".join(f"{lab('hops', h)} {pct(s.v)} ({s.n:,} answers)" for h, s in hops) + ". "
        + ("It falls steadily with each hop." if mono else
           "It does not fall steadily: the reasoning type matters more than the number of steps.")
        + (f" From 1 to {hops[-1][0]} hops: {'clearly lower' if d and d[3] and d[0] > 0 else 'not clearly different'}." if d else ""),
        "Pass rate per number of reasoning steps between the edit and the answer. Few questions have 3 or 4 hops, "
        "so their intervals are wide.",
        bars_chart([(lab("hops", h), [s]) for h, s in hops], ["Pass rate"])))
    fam = [(f, D.stat("reasoning", family=f)) for f, _ in FAMILIES]
    fam = [(f, s) for f, s in fam if s] + [("propositional", D.stat("consistency"))]
    flab = dict(FAMILIES, propositional="Propositional")
    fam_sorted = sorted(fam, key=lambda t: -t[1].v)
    cards.append(card(
        "families", "Which reasoning family is hardest: concept, relational, propositional or premise revision?",
        f"Hardest: {flab[fam_sorted[-1][0]].lower()} ({pct(fam_sorted[-1][1].v)}); easiest: "
        f"{flab[fam_sorted[0][0]].lower()} ({pct(fam_sorted[0][1].v)}). Order: "
        + " > ".join(f"{flab[f]} {fmt(s.v, 0)}" for f, s in fam_sorted) + ".",
        "Concept: inheritance, existential, universal. Relational: inverse, symmetry, role chain, transitivity, "
        "subproperty. Premise revision: joint, conditional, forward (belief set records). Propositional: and / or / "
        "not combinations of the edit (its own question type). All runs.",
        bars_chart([(flab[f], [s]) for f, s in fam_sorted], ["Pass rate"])))
    forms = compare(D, "form", "consistency")
    if forms:
        cards.append(card(
            "propositional", "Propositional reasoning: is negation the hardest?",
            order_text("form", forms) + (" Negation is the hardest." if min(forms, key=lambda t: t[1].v)[0] == "not"
                                         else " Negation is not the hardest."),
            "Pass rate of the propositional questions by connective, all runs.",
            bars_chart([(lab("form", f), [s]) for f, s in sorted(forms, key=lambda t: -t[1].v)], ["Pass rate"])))
    fams = [f for f, _ in FAMILIES if D.stat("reasoning", family=f)]
    vals = [[(lambda s: None if s is None else s.v)(D.stat("reasoning", method=m, family=f)) for f in fams]
            + [(lambda s: None if s is None else s.v)(D.stat("consistency", method=m))] for m in methods]
    cols = [dict(FAMILIES)[f] for f in fams] + ["Propositional"]
    leaders = Counter(max(range(len(methods)), key=lambda i: vals[i][j] if vals[i][j] is not None else -1)
                      for j in range(len(cols)))
    spread = statistics.mean(max(v[j] for v in vals if v[j] is not None) - min(v[j] for v in vals if v[j] is not None)
                             for j in range(len(cols)))
    hardest = Counter(cols[min(range(len(cols)), key=lambda j: v[j] if v[j] is not None else 999)] for v in vals)
    orders = {tuple(sorted(range(len(cols)), key=lambda j: -(v[j] or 0))) for v in vals}
    same = ("Every method has the same order of families" if len(orders) == 1 else
            f"The order of families varies between methods ({len(orders)} different orders)")
    hard = (f"{next(iter(hardest))} is the hardest for every method" if len(hardest) == 1 else
            "the hardest family is " + join(f"{c} for {n}" for c, n in hardest.most_common()))
    cards.append(card(
        "bottleneck", "Is reasoning the same bottleneck for every method?",
        f"{same}, and {hard}. Methods differ by {fmt(spread, 0)} points per family on average. "
        + join(f"{lab('method', methods[i])} leads {n} famil{'y' if n == 1 else 'ies'}" for i, n in leaders.most_common()) + ".",
        "Pass rate per reasoning family and method, all runs; the best method per family is marked.",
        grid_chart("Method", "Family", [lab("method", m) for m in methods], cols, vals, best="col")))
    # Records that pass rewrite but fail every reasoning question.
    rows, shares = [], []
    for m in methods:
        rs = [r for r in ctx["rows"] if r["method"] == m and r["score"] is not None]
        by = defaultdict(lambda: {"rw": [], "re": []})
        for r in rs:
            if r["qtype"] == "direct":
                by[(r["model"], r["record"])]["rw"].append(r["score"])
            elif r["qtype"] in RH.REASONED and r["determinacy"] == "determinate":
                by[(r["model"], r["record"])]["re"].append(r["score"])
        ok = [v for v in by.values() if v["rw"] and v["re"] and all(v["rw"])]
        stuck = sum(1 for v in ok if not any(v["re"]))
        share = 100 * stuck / len(ok) if ok else None
        shares.append((m, share))
        rows.append([lab("method", m), f"{len(ok):,}", f"{stuck:,}", pct(share)])
    hi = max(shares, key=lambda t: t[1] or 0)
    lo = min(shares, key=lambda t: t[1] if t[1] is not None else 999)
    cards.append(card(
        "shallow", "How often does a record take the edit but fail every reasoning question?",
        f"Among records whose direct question passes, {pct(lo[1])} ({lab('method', lo[0])}) to {pct(hi[1])} "
        f"({lab('method', hi[0])}) fail every reasoning question: the edit is stored but not used.",
        "Per method and model, records whose direct question passed and that have determinate reasoning "
        "questions; the share where none of those passed. Counts are record × model pairs.",
        {"type": "table", "columns": ["Method", "Records taking the edit", "Failing all reasoning", "Share"],
         "rows": rows}))
    return cards


# ------------------------------------------------------------------ assembly

TABS = [("overview", "Overview", tab_overview), ("methods", "Methods", tab_methods), ("models", "Models", tab_models),
        ("operations", "Edit operations", tab_operations), ("topics", "Topics", tab_topics),
        ("forms", "Knowledge form", tab_forms), ("questions", "Question types", tab_questions),
        ("reasoning", "Reasoning", tab_reasoning)]

def _cost(source):
    import json
    out = {}
    for me, by in SR.pick_runs(source).items():
        for mo, info in by.items():
            try:
                s = json.loads((info["_dir"] / "summary.json").read_text())
            except (OSError, ValueError):
                continue
            out[(me, mo)] = {"edit_sec": s.get("edit_sec") or 0, "edits": s.get("total_steps") or 0,
                             "mem": s.get("gpu_mem_peak_mb")}
    return out


def headlines(source=RH.DEFAULT_SOURCE, before=DEFAULT_BEFORE):
    if before not in BEFORE:
        raise KeyError(before)
    import headline_tuning
    sig = lambda: (RH.source_sig(source), headline_tuning.inputs_sig(), sigcache.file_sig(RH.SEED_REPORT),
                   sigcache.code_sig("headline_cards", "headline_tuning"))
    return sigcache.cached("headlines", (source, before), sig, lambda: _headlines(source, before))


def _headlines(source, before):
    all_rows = RH.rows(source)
    keep = BEFORE[before][1]
    rows = [r for r in all_rows if keep is None or r["prior"] == NA or r["prior"] in keep]
    if not rows:
        return {"source": source, "before": before, "n": 0, "tabs": []}
    D = Data(rows)
    ctx = {"rows": rows, "all_rows": all_rows, "full": Data(all_rows) if keep is not None else D,
           "noise": RH._seed_noise(), "cost": _cost(source)}
    tabs = []
    for key, label, fn in TABS:
        try:
            cards = fn(D, ctx)
        except Exception as err:  # one tab failing must not take the page down
            cards = [card("error", "This tab could not be computed", f"{type(err).__name__}: {err}", "")]
        tabs.append({"key": key, "label": label, "cards": cards})
    import headline_tuning
    tabs.append(headline_tuning.tuning_tab())
    value = {"source": source, "before": before, "before_label": BEFORE[before][0], "n": len(rows),
             "runs": len({(r["method"], r["model"]) for r in rows}), "records": len({r["record"] for r in rows}),
             "tabs": tabs}
    return value
