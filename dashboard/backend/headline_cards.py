"""The Results page's Headlines: questions about the main runs, answered from
their judged answers (results_headlines.rows), grouped into tabs.

Results are read in levels. The first level is four scores:
  Rewrite        the edit itself: the direct question
  Invariance     the edit under another surface: paraphrase, contextual
                 (behind a distracting sentence), cross-lingual, and answer
                 retraction (the same fact asked from the old answer's side:
                 is the old answer ruled out?)
  Reasoning      what follows from the edit: propositional (and / or / not),
                 concept and relational reasoning, and premise revision on
                 belief set records
  Preservation   what the edit must leave alone: locality, and fluency
                 (answer diversity and grammar, relative to the unedited model)
The second level is the parts named above. A level is the equal-weight mean of
the parts that have answers (fluency the mean of its two parts), so a record
set without, say, answer retraction (expansion) is scored on the rest.

Revision is the main experiment. Overview also compares factors
across operations; Methods includes a separately labelled dev configuration
diagnostic. Expansion and contraction are compared on Edit operations.

Every answer-based number is percent passed, averaged within each record, then
over records. Answer diversity and grammar come from the run's samples per
record (results_headlines.fluency_rows): the edited model's n-gram entropy and
well-formed share over the unedited model's, capped at 100. Claims of a
difference rest on a bootstrap over records: the same 400 resamples for every
estimate, so two estimates on the same records are compared pairwise. A
difference whose 95% interval includes zero is reported as "about the same".

The "Before the edit" filter keeps answers by what the unedited model answered
(locality questions and fluency always count), as on the Table.
"""
import itertools
import statistics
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

# ------------------------------------------------------------------ levels
#
# First level: four scores, each the mean of its second-level parts that have
# answers. Fluency is itself the mean of answer diversity and grammar.
LEVELS = [
    ("rewrite", "Rewrite", ("direct",)),
    ("invariance", "Invariance", ("paraphrase", "contextual", "cross_lingual", "retraction")),
    ("reasoning", "Reasoning", ("propositional", "concept", "relational", "premise")),
    ("preservation", "Preservation", ("locality", "fluency")),
]
LEVEL_KEYS = [k for k, _, _ in LEVELS]
COMPOSITE = {k: parts for k, _, parts in LEVELS}
COMPOSITE["fluency"] = ("diversity", "grammar")
COMPOSITE["editing"] = ("rewrite", "invariance", "reasoning")
COMPOSITE["overall"] = tuple(LEVEL_KEYS)
LABEL = {
    "rewrite": "Rewrite", "invariance": "Invariance", "reasoning": "Reasoning", "preservation": "Preservation",
    "direct": "Direct", "retraction": "Answer retraction", "paraphrase": "Paraphrase", "contextual": "Contextual",
    "cross_lingual": "Cross-lingual", "propositional": "Propositional", "concept": "Concept",
    "relational": "Relational", "premise": "Premise revision", "locality": "Locality", "fluency": "Fluency",
    "diversity": "Answer diversity", "grammar": "Grammar", "overall": "Average of the four levels",
    "editing": "Editing (rewrite, invariance, reasoning)",
}
# Second-level parts in reading order (fluency shown as its two parts).
LEAVES = ["direct", "paraphrase", "contextual", "cross_lingual", "retraction", "propositional", "concept",
          "relational", "premise", "locality", "diversity", "grammar"]
LEVEL_OF = {p: k for k, _, ps in LEVELS for p in ps}
LEVEL_OF.update(diversity="preservation", grammar="preservation")
FLUENCY_LEAVES = ("diversity", "grammar")
EDIT_LEAVES = [p for p in LEAVES if LEVEL_OF[p] != "preservation"]
# How each answer-based part picks its answers.
LEAF_BIT = {"direct": "rewrite", "paraphrase": "paraphrase", "contextual": "context",
            "cross_lingual": "cross_lingual", "propositional": "consistency", "locality": "locality"}
FAMILY_LEAF = {"concept": "concept", "relational": "relational", "premise": "premise"}
FLUENCY_KEYS = ("method", "model", "operation", "kind", "topic", "revision")

OPS = ["insert", "replace", "delete"]
OP_WORD = {"insert": "expansion", "replace": "revision", "delete": "contraction"}
KINDS = ["concept", "role", "tbox", "rbox"]
FAMILIES = [("propositional", "Propositional"), ("concept", "Concept"), ("relational", "Relational"),
            ("premise", "Premise revision")]
QTYPE_ORDER = ["direct", "contextual", "paraphrase", "cross_lingual", "functional", "propositional", "derived",
               "unrelated_near", "unrelated_far"]
LANG = {"es": "Spanish", "zh": "Chinese", "en": "English"}
DERIVATION_LABEL = {"equivalence": "Concept equivalence", "chain": "Role chain", "conditional": "Conditional", "existential": "Existential",
                    "forward": "Forward", "inheritance": "Inheritance", "inverse": "Inverse", "joint": "Joint",
                    "subproperty": "Subproperty", "symmetry": "Symmetry", "transitivity": "Transitivity",
                    "universal": "Universal"}
REVISION = "Revision records only."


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


def band(v):
    if v is None:
        return "n/a"
    if v >= 90:
        return "solved"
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
        return {"and": "And", "or": "Or", "not": "Not",
                "modus_ponens": "Modus ponens", "modus_tollens": "Modus tollens"}.get(value, value)
    if key == "metric":
        return LABEL.get(value, value)
    return RH._label(key, value)


def cap(text):
    return text[:1].upper() + text[1:] if text else text


def low(text):
    return text[:1].lower() + text[1:] if text else text


def mlow(metric):
    """A metric's label inside a sentence (proper nouns kept)."""
    return LABEL[metric] if metric == "cross_lingual" else low(LABEL[metric])


def val(s):
    return None if s is None else s.v


# ------------------------------------------------------------------ statistics

class Stat:
    __slots__ = ("v", "lo", "hi", "boot", "n")

    def __init__(self, v, boot, n):
        self.v, self.boot, self.n = v, boot, n
        self.lo, self.hi = (float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5)))


class Data:
    """The filtered answers (and per-record fluency) as arrays, and every
    estimate with its bootstrap over records."""

    def __init__(self, rows, flu, seed=0):
        self.rows, self.flu = rows, flu
        records = sorted({r["record"] for r in rows} | {f["record"] for f in flu})
        self.R = max(len(records), 1)
        index = {rid: i for i, rid in enumerate(records)}
        self.rec = np.array([index[r["record"]] for r in rows], dtype=np.int64)
        self.score = np.array([np.nan if r["score"] is None else r["score"] for r in rows], dtype=float)
        self.bits = np.array([r["bits"] for r in rows], dtype=np.int64)
        self.scored = ~np.isnan(self.score)
        self._cols, self._fcols, self._memo = {}, {}, {}
        rng = np.random.default_rng(seed)
        self.W = rng.multinomial(self.R, np.full(self.R, 1.0 / self.R), size=B).astype(float)
        nan = lambda x: np.nan if x is None else x
        self.frec = np.array([index[f["record"]] for f in flu], dtype=np.int64)
        self.fval = {k: np.array([nan(f[k]) for f in flu], dtype=float) for k in ("e1", "e0", "g1", "n1", "g0", "n0")}

    def col(self, key):
        if key not in self._cols:
            self._cols[key] = np.array([r[key] for r in self.rows], dtype=object)
        return self._cols[key]

    def fcol(self, key):
        if key not in self._fcols:
            self._fcols[key] = np.array([f[key] for f in self.flu], dtype=object)
        return self._fcols[key]

    def where(self, **eq):
        m = np.ones(len(self.rows), dtype=bool)
        for k, v in eq.items():
            c = self.col(k)
            m &= np.isin(c, list(v)) if isinstance(v, (list, tuple, set)) else (c == v)
        return m

    def metric_mask(self, part):
        if part in LEAF_BIT:
            return (self.bits & RH.BIT[LEAF_BIT[part]]) != 0
        if part == "retraction":
            return self.col("qtype") == "functional"
        if part == "reasoning_q":  # every determinate reasoning question
            return np.isin(self.col("qtype"), list(RH.REASONED)) & (self.col("determinacy") == "determinate")
        if part in FAMILY_LEAF:
            return self.metric_mask("reasoning_q") & (self.col("family") == FAMILY_LEAF[part])
        if part == "pool":  # every answer about the edited fact (all editing parts)
            m = np.zeros(len(self.rows), dtype=bool)
            for p in EDIT_LEAVES:
                m |= self.metric_mask(p)
            return m
        if part in COMPOSITE:  # answers of any answer-based part
            m = np.zeros(len(self.rows), dtype=bool)
            for p in COMPOSITE[part]:
                if p not in FLUENCY_LEAVES and p != "fluency":
                    m |= self.metric_mask(p)
            return m
        if part in RH.BIT:
            return (self.bits & RH.BIT[part]) != 0
        if part.startswith("qtype:"):
            return self.col("qtype") == part[6:]
        raise KeyError(part)

    def _part(self, mask, part):
        mm = mask & self.metric_mask(part) & self.scored
        if not mm.any():
            return None
        S = np.bincount(self.rec[mm], weights=self.score[mm], minlength=self.R)
        N = np.bincount(self.rec[mm], minlength=self.R).astype(float)
        if part == "pool":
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

    def _fluency(self, part, eq):
        """Answer diversity or grammar of the edited model over the unedited
        model's, on the same records, capped at 100."""
        if any(k not in FLUENCY_KEYS for k in eq) or not len(self.flu):
            return None
        m = np.ones(len(self.flu), dtype=bool)
        for k, v in eq.items():
            c = self.fcol(k)
            m &= np.isin(c, list(v)) if isinstance(v, (list, tuple, set)) else (c == v)
        f = self.fval
        names = ("e1", "e0") if part == "diversity" else ("g1", "n1", "g0", "n0")
        for n in names:
            m &= ~np.isnan(f[n])
        if not m.any():
            return None
        sums = [np.bincount(self.frec[m], weights=f[n][m], minlength=self.R) for n in names]
        if part == "diversity":
            ratio = lambda s: s[0] / s[1]
        else:
            ratio = lambda s: (s[0] / s[1]) / (s[2] / s[3])
        with np.errstate(divide="ignore", invalid="ignore"):
            point = ratio([s.sum() for s in sums])
            boot = ratio([self.W @ s for s in sums])
        if not np.isfinite(point):
            return None
        point = min(100.0, 100 * point)
        boot = np.minimum(100.0, 100 * np.nan_to_num(boot, nan=point / 100, posinf=1.0))
        return Stat(point, boot, int(m.sum()))

    def stat(self, metric="overall", only=None, **eq):
        """One estimate. only: the second-level parts a composite may use (to
        compare groups on the parts they all have)."""
        key = (metric, only, tuple(sorted((k, tuple(sorted(v)) if isinstance(v, (list, set, tuple)) else v)
                                          for k, v in eq.items())))
        if key in self._memo:
            return self._memo[key]
        if metric in COMPOSITE:
            use = [p for p in COMPOSITE[metric]
                   if only is None or p in only or (p in COMPOSITE and any(q in only for q in COMPOSITE[p]))]
            got = [s for s in (self.stat(p, only, **eq) for p in use) if s is not None]
            out = (Stat(sum(s.v for s in got) / len(got), sum(s.boot for s in got) / len(got), sum(s.n for s in got))
                   if got else None)
        elif metric in FLUENCY_LEAVES:
            out = self._fluency(metric, eq)
        else:
            p = self._part(self.where(**eq), metric)
            out = None if p is None else Stat(*p)
        self._memo[key] = out
        return out

    def levels(self, key, metric="pool", **eq):
        """Levels of a factor that have answers for the metric, in display order."""
        mask = self.where(**eq) & self.metric_mask(metric) & self.scored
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

    def leaves(self, **eq):
        """Second-level parts with answers here."""
        return [p for p in LEAVES if self.stat(p, **eq) is not None]

    def shared(self, key, values=None, **eq):
        """The second-level parts every level of a factor has answers for. A
        first level with no shared part keeps all of its parts (each form,
        say, has its own kinds of reasoning question)."""
        values = values or self.levels(key, **eq)
        have = {p for p in LEAVES if all(self.stat(p, **{**eq, key: v}) is not None for v in values)}
        for k in LEVEL_KEYS:
            mine = [p for p in LEAVES if LEVEL_OF[p] == k]
            if not have.intersection(mine):
                have.update(mine)
        return frozenset(have)


def missing_text(D, key, only, **eq):
    """Which parts a fair comparison across a factor's levels leaves out."""
    gone = [p for p in D.leaves(**eq) if p not in only]
    return (" Compared on the parts every " + _factor_word(key) + " has, so " + join(mlow(p) for p in gone)
            + (" is" if len(gone) == 1 else " are") + " left out here.") if gone else ""


def diff(a, b):
    """(difference, low, high, clear) of two paired estimates."""
    if a is None or b is None:
        return None
    d = a.boot - b.boot
    lo, hi = float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))
    return a.v - b.v, lo, hi, lo > 0 or hi < 0


def spread_is_real(stats):
    best = max(stats, key=lambda s: s.v)
    worst = min(stats, key=lambda s: s.v)
    return diff(best, worst)[3]


class _D:
    __slots__ = ("v", "lo", "hi")

    def __init__(self, v, lo, hi):
        self.v, self.lo, self.hi = v, lo, hi


def _drop_stat(s, rw):
    d = rw.boot - s.boot
    return _D(rw.v - s.v, float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5)))


# ------------------------------------------------------------------ charts

def bars_chart(rows, groups, unit="%", domain=(0, 100)):
    """rows: [(label, [Stat or None per group])] -> grouped bars with 95% whiskers."""
    return {"type": "bars", "unit": unit, "domain": list(domain), "groups": groups,
            "rows": [{"label": label, "values": [None if s is None else round(s.v, 1) for s in stats],
                      "lo": [None if s is None or s.lo is None else round(s.lo, 1) for s in stats],
                      "hi": [None if s is None or s.hi is None else round(s.hi, 1) for s in stats]} for label, stats in rows]}


def grid_chart(row_label, col_label, rows, cols, values, best="col", unit="%", scale=(0, 100), col_groups=None,
               key=None):
    """values[i][j] (numbers or None); best marks the highest per column or row.
    col_groups: [(label, span)] drawn as a header row above the columns.
    key: what the cell colour stands for, shown in the colour key beside the table."""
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
    out = {"type": "grid", "unit": unit, "rows_label": row_label, "cols_label": col_label, "rows": rows,
           "cols": cols, "values": [[None if v is None else round(v, 2 if unit == "r" else 1) for v in r]
                                    for r in values], "best": marks, "best_of": "row" if best == "row" else "column",
           "scale": list(scale), "key": key or ("Score (%)" if unit == "%" else "Value")}
    if col_groups:
        out["col_groups"] = [{"label": l, "span": s} for l, s in col_groups]
    return out


def card(cid, question, answer, how, chart=None, verdict=None):
    """verdict: the answer in a few words (yes, mostly, no clear evidence, a
    name), shown before the numbers for readers without the context."""
    return {"id": cid, "question": question, "verdict": verdict, "answer": answer, "how": how, "chart": chart}


# A level's band as a short answer to "does it work?".
WORKS = {"solved": "Yes", "mostly works": "Mostly", "partly works": "Partly", "mostly fails": "Mostly not",
         "n/a": None}


def often(v):
    """A share of answers in percent as a frequency word."""
    return "rarely" if v < 5 else "sometimes" if v < 20 else "often" if v < 40 else "very often"


def order_verdict(kind, key, top, bottom, depends=False):
    """Short answer to "is the order the same?" (or, with depends, "does it depend?")."""
    if kind == "same":
        return "No" if depends else "Yes"
    if kind == "varies":
        return "Yes" if depends else "No"
    if kind == "same_ends":
        return "Mostly not: same first and last" if depends else "Mostly: same first and last"
    if kind == "same_top":
        return f"Partly: {lab(key, top)} always first"
    return f"Partly: {lab(key, bottom)} always last"


def questions_verdict(bests, worsts):
    """bests, worsts: the best and worst part in each group."""
    b, w = set(bests), set(worsts)
    text = f"{cap(mlow(next(iter(b))))} easiest everywhere" if len(b) == 1 else "Easiest varies"
    if len(w) == 1:
        return text + f", {mlow(next(iter(w)))} hardest"
    return text + "; hardest varies"


LEVELS_HOW = ("Levels: rewrite = the direct question; invariance = paraphrase, contextual, cross-lingual and "
              "answer retraction; reasoning = propositional, concept, relational (and premise revision on belief set "
              "records); preservation = locality and fluency (answer diversity and grammar, over the unedited "
              "model's, capped at 100). A level is the equal-weight mean of its parts that have answers. Each part "
              "is percent passed, averaged within each record, then over records.")
POOL_HOW = ("Pass rate over every answer about the edited fact (all rewrite, invariance and reasoning questions), "
            "pooled.")
CI_HOW = ("Intervals and \"clearly\" come from a bootstrap over the records (400 resamples, the same for every "
          "estimate, so two estimates are compared on the same resamples); a difference whose 95% interval "
          "includes zero is called about the same.")


def factor_label(key):
    if key == "metric":
        return "Score"
    return next((l for k, l, _ in RH.FACTORS if k == key), key)


def leaf_groups(leaves):
    """Header groups (first level) over a list of second-level parts."""
    out = []
    for p in leaves:
        lv = LABEL[LEVEL_OF[p]]
        if out and out[-1][0] == lv:
            out[-1] = (lv, out[-1][1] + 1)
        else:
            out.append((lv, 1))
    return out


def metric_grid(D, key, metrics, best="col", groups=False, only=None, **eq):
    """Levels of a factor (rows) by metrics (columns)."""
    rows = D.levels(key, "pool", **eq)
    vals = [[val(D.stat(m, only, **{**eq, key: r})) for m in metrics] for r in rows]
    return grid_chart(factor_label(key), "Score", [lab(key, r) for r in rows], [LABEL[m] for m in metrics], vals,
                      best=best, col_groups=leaf_groups(metrics) if groups else None)


# ------------------------------------------------------------------ helpers over factors

def compare(D, key, metric="overall", only=None, **eq):
    out = []
    for v in D.levels(key, "pool", **eq):
        s = D.stat(metric, only, **{**eq, key: v})
        if s is not None:
            out.append((v, s))
    return out


def order_text(key, pairs):
    pairs = sorted(pairs, key=lambda t: -t[1].v)
    best, worst = pairs[0], pairs[-1]
    real = spread_is_real([s for _, s in pairs])
    text = (f"{lab(key, best[0])} is highest ({pct(best[1].v)}) and {lab(key, worst[0])} lowest "
            f"({pct(worst[1].v)}), a gap of {fmt(best[1].v - worst[1].v)} points")
    text += ", well beyond chance." if real else ", within what record-to-record chance allows."
    return text


def _factor_word(key):
    return {"method": "method", "model": "model", "operation": "edit operation", "kind": "knowledge form",
            "topic": "topic", "qtype": "question type", "metric": "score"}.get(key, key)


def consistency_text(D, key, across, metric="overall", only=None):
    return consistency(D, key, across, metric, only)[0]


def consistency_verdict(D, key, across, metric="overall", only=None, depends=False):
    _, kind, top, bottom = consistency(D, key, across, metric, only)
    return order_verdict(kind, key, top, bottom, depends) if kind else None


def consistency(D, key, across, metric="overall", only=None):
    """Is the order of `key`'s levels the same within every level of `across`?
    Returns (text, kind, top, bottom); kind is same, same_ends, same_top,
    same_bottom or varies."""
    tops, bottoms, orders = {}, {}, {}
    for a in D.levels(across, "pool"):
        pairs = compare(D, key, metric, only, **{across: a})
        if len(pairs) < 2:
            continue
        ranked = [v for v, _ in sorted(pairs, key=lambda t: -t[1].v)]
        orders[a], tops[a], bottoms[a] = ranked, ranked[0], ranked[-1]
    if not orders:
        return "", None, None, None
    word = _factor_word(across)
    top, bottom = Counter(tops.values()), Counter(bottoms.values())
    t1, b1 = next(iter(top)), next(iter(bottom))
    if len({tuple(o) for o in orders.values()}) == 1:
        return f"The order is the same for every {word}.", "same", t1, b1
    kind = ("same_ends" if len(top) == 1 and len(bottom) == 1 else "same_top" if len(top) == 1 else
            "same_bottom" if len(bottom) == 1 else "varies")
    if len(top) == 1:
        text = f"{lab(key, next(iter(top)))} is highest for every {word}"
    else:
        text = "Highest per " + word + ": " + "; ".join(f"{lab(across, a)} {lab(key, t)}" for a, t in tops.items())
    if len(bottom) == 1:
        text += f", and {lab(key, next(iter(bottom)))} lowest for every {word}."
    else:
        text += (". Lowest per " + word + ": " + "; ".join(f"{lab(across, a)} {lab(key, t)}"
                                                           for a, t in bottoms.items()) + ".")
    return text, kind, t1, b1


def failure_verdict(chart):
    if not chart["rows"]:
        return None
    orig = chart["keys"][0]
    tops = [max(r["values"], key=r["values"].get) for r in chart["rows"]]
    if all(t == orig for t in tops):
        return "Mostly by keeping the old answer"
    if not any(t == orig for t in tops):
        return "Mostly not by keeping the old answer"
    return "It depends on the " + chart.get("who", "group")


def grid_of(D, rkey, ckey, metric="overall", best="col", only=None, **eq):
    rows = D.levels(rkey, "pool", **eq)
    cols = D.levels(ckey, "pool", **eq)
    vals = [[val(D.stat(metric, only, **{**eq, rkey: r, ckey: c})) for c in cols] for r in rows]
    return grid_chart(factor_label(rkey), factor_label(ckey), [lab(rkey, r) for r in rows],
                      [lab(ckey, c) for c in cols], vals, best=best)


def failure_chart(D, key, **eq):
    words = RH.FAIL_WORDS
    rows = []
    for v in D.levels(key, "pool", **eq):
        m = D.where(**{**eq, key: v}) & D.metric_mask("pool") & D.scored & (D.score == 0)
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
    parts = [f"{join(v)} mostly {low(k)}" for k, v in sorted(groups.items(), key=lambda t: -len(t[1]))]
    orig = keys[0]
    most = max(chart["rows"], key=lambda r: r["values"][orig])
    least = min(chart["rows"], key=lambda r: r["values"][orig])
    lead = (f"Every {who} mostly {low(next(iter(groups)))} ({join(next(iter(groups.values())))} of failures)."
            if len(groups) == 1 else "By " + who + ": " + "; ".join(parts) + " (share of failures).")
    return (lead + f" Keeping the original answer ranges from {fmt(least['values'][orig], 0)}% of failures "
            f"({least['label']}) to {fmt(most['values'][orig], 0)}% ({most['label']}).")


def runs(D):
    return [(me, mo) for me in D.levels("method") for mo in D.levels("model")]


def run_label(me, mo):
    return f"{lab('method', me)} on {lab('model', mo)}"


def leader(D, key, metric, only=None, **eq):
    """(best level, Stat, runner-up level, clear lead?) of a factor on one metric."""
    pairs = sorted(compare(D, key, metric, only, **eq), key=lambda t: -t[1].v)
    if not pairs:
        return None
    if len(pairs) == 1:
        return pairs[0][0], pairs[0][1], None, False
    d = diff(pairs[0][1], pairs[1][1])
    return pairs[0][0], pairs[0][1], pairs[1][0], bool(d and d[3])


def best_worst(D, metrics, **eq):
    st = [(m, D.stat(m, **eq)) for m in metrics]
    st = [(m, s) for m, s in st if s is not None]
    if not st:
        return None, None
    return max(st, key=lambda t: t[1].v), min(st, key=lambda t: t[1].v)


# ------------------------------------------------------------------ Overview (revision)

def tab_overview(D, ctx):
    import headline_relationships
    levels = [k for k in LEVEL_KEYS if D.stat(k) is not None]
    averages = {k: D.stat(k) for k in levels}
    direct, retr = D.stat("direct"), D.stat("retraction")
    text = "Across revision runs, " + join(f"{mlow(k)} averages {fmt(averages[k].v)}%" for k in levels) + ". "
    if direct and retr:
        text += (f"The direct question (rewrite) succeeds {fmt(direct.v)}% of the time. Ruling out the old answer, "
                 f"which counts under invariance, succeeds {fmt(retr.v)}% of the time: the new answer is learned "
                 f"far more often than the old one is given up.")
    hi_l, lo_l = max(levels, key=lambda k: averages[k].v), min(levels, key=lambda k: averages[k].v)
    cards = [card("levels", "How well does editing work across rewrite, invariance, reasoning and preservation?",
                  text, REVISION + " " + LEVELS_HOW + " " + CI_HOW,
                  bars_chart([(LABEL[k], [averages[k]]) for k in levels], ["All revision runs"]),
                  verdict=f"{cap(mlow(hi_l))} {band(averages[hi_l].v)}; {mlow(lo_l)} {band(averages[lo_l].v)}")]
    return headline_relationships.overview_cards(D, ctx, cards)


# ------------------------------------------------------------------ Methods (revision)

def tab_methods(D, ctx):
    cards = []
    methods = D.levels("method")
    models = D.levels("model")
    levels = [k for k in LEVEL_KEYS if D.stat(k) is not None]
    noise = ctx["noise"]
    st = {m: D.stat("overall", method=m) for m in methods}
    order = sorted(methods, key=lambda m: -st[m].v)
    top = order[0]
    ties = []
    for m in order[1:]:
        d = diff(st[top], st[m])
        band_ = max(noise.get((m, mo)) or 0 for mo in models) + max(noise.get((top, mo)) or 0 for mo in models)
        if not d[3] or d[0] <= band_ / 2:
            ties.append(m)
    rest = [m for m in order[1:] if m not in ties]
    text = f"{lab('method', top)} has the best average of the four levels ({fmt(st[top].v)})"
    if ties:
        text += (f", but {join(lab('method', m) for m in ties)} {'is' if len(ties) == 1 else 'are'} within chance or "
                 f"seed noise of it: no clear winner among {join(lab('method', m) for m in [top] + ties)}")
    if rest:
        text += ". Behind: " + ", ".join(f"{lab('method', m)} by {fmt(st[top].v - st[m].v)}" for m in rest) + " points"
    cards.append(card(
        "ranking", "Which method is best on revision overall, and by how much?", text + ".",
        REVISION + " The mean of the four levels per method over both models; whiskers are 95% bootstrap "
        "intervals. A method counts as tied with the leader when the difference's interval includes zero or the "
        "gap is within the seed noise (half the summed objective ranges over five seeds, seed sensitivity "
        "study). " + LEVELS_HOW + " " + CI_HOW,
        bars_chart([(lab("method", m), [D.stat(k, method=m) for k in levels]) for m in order],
                   [LABEL[k] for k in levels]),
        verdict="No clear winner" if ties else
        f"{lab('method', top)}, {fmt(st[top].v - st[rest[0]].v, 0)} points ahead" if rest else lab("method", top)))
    # 2. Order on both models.
    per = {mo: sorted(methods, key=lambda m: -(val(D.stat("overall", method=m, model=mo)) or 0)) for mo in models}
    same = len({tuple(v) for v in per.values()}) == 1
    swaps, clear_swap = [], False
    if not same and len(models) >= 2:
        a, b = models[0], models[1]
        for x, y in itertools.combinations(methods, 2):
            if (per[a].index(x) < per[a].index(y)) != (per[b].index(x) < per[b].index(y)):
                dd = [diff(D.stat("overall", method=x, model=mo), D.stat("overall", method=y, model=mo))
                      for mo in models]
                clear = any(d and d[3] for d in dd)
                clear_swap |= clear
                swaps.append(f"{lab('method', x)} and {lab('method', y)}" + ("" if clear else " (within chance)"))
    cards.append(card(
        "by_model", "Does the order of methods hold on both models?",
        "The same order on both models." if same else
        "; ".join(f"{lab('model', mo)}: {' > '.join(lab('method', m) for m in per[mo])}" for mo in models)
        + ". Swapped pairs: " + join(swaps) + ".",
        REVISION + " The mean of the four levels per method and model.",
        grid_of(D, "method", "model", "overall", best="col"),
        verdict="Yes" if same else "Mostly" if clear_swap else "Yes, up to chance"))
    # 3. Profiles over the second-level parts.
    leaves = D.leaves()
    vals = [[val(D.stat(p, method=m)) for p in leaves] for m in methods]
    col_mean = [statistics.mean(v[j] for v in vals if v[j] is not None) for j in range(len(leaves))]
    lines = []
    for i, m in enumerate(methods):
        rel = [(vals[i][j] - col_mean[j], leaves[j]) for j in range(len(leaves)) if vals[i][j] is not None]
        hi, lo = max(rel), min(rel)
        lines.append(f"{lab('method', m)} stands out at {mlow(hi[1])} ({'+' if hi[0] >= 0 else ''}{fmt(hi[0], 0)} "
                     f"vs the average method) and falls furthest behind at {mlow(lo[1])} ({fmt(lo[0], 0)})")
    spread = {leaves[j]: max(v[j] for v in vals if v[j] is not None) - min(v[j] for v in vals if v[j] is not None)
              for j in range(len(leaves)) if sum(v[j] is not None for v in vals) > 1}
    widest = max(spread, key=spread.get) if spread else None
    cards.append(card(
        "profiles", "What is each method good and bad at, compared with the others?", "; ".join(lines) + ".",
        REVISION + " Each individual evaluation metric per method over both models. Strengths and weaknesses are relative: "
        "the method's score minus the average method's on that part.",
        grid_chart("Method", "Evaluation metric", [lab("method", m) for m in methods], [LABEL[p] for p in leaves], vals,
                   best="col", col_groups=leaf_groups(leaves)),
        verdict=f"They differ most on {mlow(widest)}" if widest else None))
    # 4. Families.
    fam = {"Finetuning (FT-M, LoRA, LoCo)": ["ft", "lora", "loco"], "Locate-and-edit (AlphaEdit, LTI)": ["alphaedit", "lti"]}
    names = list(fam)
    fam_rows, gaps = [], []
    for k in levels:
        a, b = D.stat(k, method=fam[names[0]]), D.stat(k, method=fam[names[1]])
        if a and b:
            fam_rows.append((LABEL[k], [a, b]))
            gaps.append((a.v - b.v, k, diff(a, b)[3]))
    ahead = [g for g in gaps if g[0] > 0 and g[2]]
    behind = [g for g in gaps if g[0] < 0 and g[2]]
    text = ""
    if ahead:
        text += "Finetuning methods are clearly ahead on " + join(f"{mlow(k)} (+{fmt(g, 0)})" for g, k, _ in ahead) + ". "
    if behind:
        text += "Locate-and-edit methods are clearly ahead on " + join(f"{mlow(k)} (+{fmt(-g, 0)})"
                                                                       for g, k, _ in behind) + ". "
    even = [k for g, k, c in gaps if not c]
    if even:
        text += "About the same on " + join(mlow(k) for k in even) + "."
    widest = max(gaps, key=lambda g: abs(g[0])) if gaps else None
    cards.append(card(
        "families", "Finetuning vs locate-and-edit: where is the gap?", text.strip(),
        REVISION + " Each level over all runs of a family (both models). " + CI_HOW,
        bars_chart(fam_rows, names),
        verdict=None if not widest else "No clear gap" if not (ahead or behind) else
        f"Biggest on {mlow(widest[1])}, {'finetuning' if widest[0] > 0 else 'locate-and-edit'} ahead"))
    # 5. What changes the ranking.
    rows_c, changers = [], []
    for key in ("model", "kind", "topic"):
        tops = {}
        for v in D.levels(key):
            ld = leader(D, "method", "overall", **{key: v})
            if ld and ld[2]:
                tops[v] = ld[0]
        c = Counter(tops.values())
        row_label = {"model": "Models", "kind": "Knowledge forms", "topic": "Topics"}[key]
        rows_c.append([row_label, str(len(tops)), str(len(c)),
                       ", ".join(f"{lab('method', m)}: {n}" for m, n in c.most_common())])
        if len(c) > 1:
            changers.append(_factor_word(key))
    tops = {}
    for p in leaves:
        ld = leader(D, "method", p)
        if ld and ld[2]:
            tops[p] = ld[0]
    c = Counter(tops.values())
    rows_c.append(["Evaluation metrics", str(len(tops)), str(len(c)),
                   ", ".join(f"{lab('method', m)}: {n}" for m, n in c.most_common())])
    if len(c) > 1:
        changers.append("evaluation metric")
    cards.append(card(
        "rank_changers", "Does the best method depend on the model, knowledge form, topic or evaluation metric?",
        ("The method ranked first varies by " + join(changers) + ".") if changers else "The same method ranks first in every comparison.",
        REVISION + " For each model, knowledge form and topic, rank methods by the average of rewrite, invariance, "
        "reasoning and preservation. For each evaluation metric (such as paraphrase or locality), rank methods by "
        "that metric alone. Counts show how many groups or metrics each method ranks first in. These rankings use "
        "the observed scores; small differences do not establish statistically clear wins.",
        {"type": "table", "columns": ["Compared across", "Number compared", "Different top methods",
                                        "How often each method ranks first"], "rows": rows_c},
        verdict=cap(join(changers)) if changers else "None"))
    # 6. Failures.
    fc = failure_chart(D, "method")
    cards.append(card("failures", "When a method fails a revision, how does it fail?", failure_text(fc, "method"),
                      REVISION + " Failed answers on every rewrite, invariance and reasoning question, by what the "
                      "judge saw: the original answer (the edit did not take), another answer, or none.", fc,
                      verdict=failure_verdict({**fc, "who": "method"})))
    # 7. Cost.
    cost = ctx["cost"]
    crow = []
    for m in methods:
        sec = [cost[(m, mo)]["edit_sec"] / max(cost[(m, mo)]["edits"], 1) for mo in models if (m, mo) in cost]
        mem = [cost[(m, mo)]["mem"] / 1024 for mo in models if (m, mo) in cost and cost[(m, mo)]["mem"]]
        if sec:
            crow.append((lab("method", m), statistics.mean(sec), statistics.mean(mem) if mem else None))
    if crow:
        fast = min(crow, key=lambda t: t[1])
        slow = max(crow, key=lambda t: t[1])
        mems = [t[2] for t in crow if t[2]]
        cards.append(card(
            "cost", "What does each method cost?",
            f"{fast[0]} is the cheapest edit ({fmt(fast[1])} s per edit) and {slow[0]} the most expensive "
            f"({fmt(slow[1])} s, {fmt(slow[1] / fast[1])}× as long)."
            + (f" Peak GPU memory ranges {fmt(min(mems))} to {fmt(max(mems))} GB." if mems else ""),
            "Edit time per edit (the run's editing seconds over its edits, evaluation excluded) and peak GPU "
            "memory, averaged over the two models, from the run summaries (every edit operation).",
            {"type": "table", "columns": ["Method", "Seconds per edit", "Peak GPU memory (GB)"],
             "rows": [[l, fmt(s), fmt(g)] for l, s, g in crow]},
            verdict=f"{fast[0]} cheapest, {slow[0]} {fmt(slow[1] / fast[1], 0)}× slower"))
    import headline_relationships
    cards.insert(4, headline_relationships.tuning_card())
    return cards


# ------------------------------------------------------------------ Models (revision)

def _wins_text(methods, wins, a, b):
    """Which methods score higher on model a than on model b, said the short way."""
    lose = [m for m in methods if m not in wins]
    if not lose:
        return f"Every method scores higher on {lab('model', a)}."
    if not wins:
        return f"Every method scores higher on {lab('model', b)}."
    few, model = (wins, a) if len(wins) <= len(lose) else (lose, b)
    return (f"Only {join(lab('method', m) for m in few)} score{'s' if len(few) == 1 else ''} higher on "
            f"{lab('model', model)}.")


def model_cost_card(cost, models, methods):
    """Compare models on matched methods, keeping missing costs out of averages."""
    timing_methods = [m for m in methods if all(
        (cost.get((m, mo), {}).get("edit_sec") or 0) > 0
        and (cost.get((m, mo), {}).get("edits") or 0) > 0 for mo in models)]
    memory_methods = [m for m in methods if all(
        (cost.get((m, mo), {}).get("mem") or 0) > 0 for mo in models)]
    if not models or not (timing_methods or memory_methods):
        return None
    rows = []
    for mo in models:
        sec = (statistics.mean(cost[(m, mo)]["edit_sec"] / cost[(m, mo)]["edits"] for m in timing_methods)
               if timing_methods else None)
        mem = (statistics.mean(cost[(m, mo)]["mem"] / 1024 for m in memory_methods)
               if memory_methods else None)
        rows.append((mo, sec, mem))
    text, verdicts = [], []
    if timing_methods:
        fast, slow = min(rows, key=lambda r: r[1]), max(rows, key=lambda r: r[1])
        if len(models) > 1 and fast[1] != slow[1]:
            text.append(f"{lab('model', fast[0])} has the lowest average editing time ({fmt(fast[1])} s per edit); "
                        f"{lab('model', slow[0])} takes {fmt(slow[1])} s ({fmt(slow[1] / fast[1], 2)}× as long).")
            verdicts.append(f"{lab('model', fast[0])} faster")
        else:
            text.append(f"Average editing time is {fmt(fast[1])} s per edit.")
    if memory_methods:
        low, high = min(rows, key=lambda r: r[2]), max(rows, key=lambda r: r[2])
        if len(models) > 1 and low[2] != high[2]:
            text.append(f"{lab('model', low[0])} has the lowest mean peak GPU memory ({fmt(low[2])} GB), "
                        f"compared with {fmt(high[2])} GB for {lab('model', high[0])}.")
            verdicts.append(f"{lab('model', low[0])} less memory")
        else:
            text.append(f"Mean peak GPU memory is {fmt(low[2])} GB.")
    return card(
        "cost", "What does editing each model cost in time and GPU memory?", " ".join(text),
        "From the main-run summaries across all edit operations, independently of the answer filter. Divide each "
        "run's editing seconds by its number of edits (evaluation excluded), then average equally over the same "
        f"{len(timing_methods)} methods with valid timing on every model. Memory is the mean of per-run GPU "
        f"memory peaks over the same {len(memory_methods)} methods with measurements on every model, not a "
        "combined peak. Missing measurements are omitted, not counted as zero.",
        {"type": "table", "columns": ["Model", "Seconds per edit", "Mean peak GPU memory (GB)"],
         "rows": [[lab("model", mo), fmt(sec), fmt(mem)] for mo, sec, mem in rows]},
        verdict="; ".join(verdicts) if verdicts else "Recorded editing costs")


def tab_models(D, ctx):
    cards = []
    models = D.levels("model")
    methods = D.levels("method")
    levels = [k for k in LEVEL_KEYS if D.stat(k) is not None]
    st = {mo: D.stat("overall", model=mo) for mo in models}
    ranked = sorted(models, key=lambda mo: -st[mo].v)
    if len(ranked) >= 2:
        a, b = ranked[:2]
        d = diff(st[a], st[b])
        per = [(m, diff(D.stat("overall", method=m, model=a), D.stat("overall", method=m, model=b))) for m in methods]
        wins = [m for m, dd in per if dd and dd[0] > 0]
        lv = [(k, diff(D.stat(k, model=a), D.stat(k, model=b))) for k in levels]
        lv_text = join(f"{mlow(k)} {'+' if dd[0] >= 0 else ''}{fmt(dd[0], 0)}" for k, dd in lv if dd)
        lead = (f"Average of the levels {fmt(st[a].v)} ({lab('model', a)}) vs {fmt(st[b].v)} ({lab('model', b)}), "
                + (f"{fmt(d[0])} points apart." if d[3] else "within chance."))
        cards.append(card(
            "better", "Which model handles revision better, and by how much?",
            f"{lead} By level ({lab('model', a)} minus {lab('model', b)}): {lv_text}. "
            + _wins_text(methods, wins, a, b),
            REVISION + " Each level per model over all methods. " + CI_HOW,
            bars_chart([(LABEL[k], [D.stat(k, model=mo) for mo in models]) for k in levels],
                       [lab("model", mo) for mo in models]),
            verdict=f"{lab('model', a)}, by {fmt(d[0], 0)} points" if d[3] else "Neither clearly"))
        # Model x method.
        cards.append(card(
            "model_method", "Does a method's advantage depend on the model?",
            consistency_text(D, "method", "model") + " " + _wins_text(methods, wins, a, b),
            REVISION + " The mean of the four levels per method and model; the best method per model is marked.",
            grid_of(D, "method", "model", "overall", best="col"),
            verdict=consistency_verdict(D, "method", "model", depends=True)))
    # What each model knew (one run per model: every run's step 0 is the same model).
    base = [r for r in ctx["all_rows"] if r["operation"] == "replace"]
    first = next((m for m in RH.METHOD_ORDER if any(r["method"] == m for r in base)), None)
    words = {"knew": "Knew the fact", "didnt": "Didn't know it", "already": "Already gave the edit's answer"}
    rows_k, text, knew = [], [], []
    for mo in models:
        rs = [r for r in base if r["model"] == mo and r["method"] == first and r["prior"] in words]
        c = Counter(r["prior"] for r in rs)
        n = sum(c.values()) or 1
        rows_k.append({"label": lab("model", mo), "values": {words[k]: round(100 * c[k] / n, 1) for k in words}, "n": n})
        text.append(f"{lab('model', mo)} knew {pct(100 * c['knew'] / n)} and already gave the edit's answer to "
                    f"{pct(100 * c['already'] / n)}")
        knew.append(100 * c["knew"] / n)
    cards.append(card(
        "knew", "What did each model know before the revision?",
        "; ".join(text) + " of the questions about the revised facts. The rest it answered some other way.",
        REVISION + " Every question but locality, answered by the unedited model (step 0 of its run; the same for "
        "every method). Not affected by the Before-the-edit filter.",
        {"type": "stacked", "unit": "% of questions", "keys": list(words.values()), "rows": rows_k},
        verdict=None if not knew else "Most of it" if min(knew) >= 75 else "More than half" if min(knew) >= 50
        else "Less than half"))
    # Does knowing help?
    full = ctx["full"]
    rows_p, lines, clear = [], [], []
    for mo in models:
        k = full.stat("editing", model=mo, prior="knew")
        n = full.stat("editing", model=mo, prior="didnt")
        rows_p.append((lab("model", mo), [k, n]))
        dd = diff(k, n)
        if dd:
            lines.append(f"{lab('model', mo)} {fmt(k.v, 0)} vs {fmt(n.v, 0)} ({'+' if dd[0] >= 0 else ''}{fmt(dd[0])}"
                         f"{'' if dd[3] else ', within chance'})")
            clear.append(dd[0] if dd[3] else None)
    if lines:
        cards.append(card(
            "knowing_helps", "Is a fact easier to revise when the model knew the original?",
            "Editing score (rewrite, invariance, reasoning) when the model knew the original fact vs when it "
            "didn't: " + "; ".join(lines) + ".",
            REVISION + " All answers (this card ignores the filter, since it splits by the same thing). " + CI_HOW,
            bars_chart(rows_p, ["Knew the fact", "Didn't know it"]),
            verdict="Yes" if all(c is not None and c > 0 for c in clear) else
            "No clear evidence" if all(c is None for c in clear) else "Sometimes"))
    fc = failure_chart(D, "model")
    cards.append(card("failures", "When a model fails, how does it fail?", failure_text(fc, "model"),
                      REVISION + " Failed answers on every rewrite, invariance and reasoning question, over all "
                      "methods.", fc, verdict=failure_verdict({**fc, "who": "model"})))
    cost_card = model_cost_card(ctx["cost"], models, methods)
    if cost_card:
        cards.append(cost_card)
    return cards


# ------------------------------------------------------------------ Edit operations (all)

def tab_operations(DA, ctx):
    cards = []
    ops = DA.levels("operation")
    levels = [k for k in LEVEL_KEYS if DA.stat(k) is not None]
    only = DA.shared("operation")
    lines = []
    for k in levels:
        pairs = [(o, DA.stat(k, only, operation=o)) for o in ops]
        pairs = [(o, s) for o, s in pairs if s is not None]
        if len(pairs) < 2:
            continue
        hi, lo = max(pairs, key=lambda t: t[1].v), min(pairs, key=lambda t: t[1].v)
        lines.append(f"{mlow(k)} is highest on {OP_WORD[hi[0]]} ({fmt(hi[1].v, 0)}) and lowest on "
                     f"{OP_WORD[lo[0]]} ({fmt(lo[1].v, 0)})")
    cards.append(card(
        "levels", "How do the three edit operations compare, level by level?", cap("; ".join(lines)) + ". "
        "The operations are different tasks, so part of the gap is by design: expansion has no answer retraction "
        "(there is no old answer), and contraction passes by abstaining or denying, which can be easier than "
        "giving a specific new answer. Levels are compared on the parts every operation has.",
        "Each level per edit operation over all runs; the best operation per level is marked. Revision is the "
        "main experiment; expansion adds a fact the model never held, contraction removes one (a pass is abstaining "
        "or denying)." + missing_text(DA, "operation", only) + " " + LEVELS_HOW,
        metric_grid(DA, "operation", levels + ["overall"], only=only),
        verdict=_ends_verdict(DA, "operation", only, OP_WORD)))
    # Best and worst question per operation.
    leaves = [p for p in LEAVES if any(DA.stat(p, operation=o) is not None for o in ops)]
    lines, bests, worsts = [], [], []
    for o in ops:
        (bp, bs), (wp, ws) = best_worst(DA, [p for p in leaves if p not in FLUENCY_LEAVES], operation=o)
        lines.append(f"{cap(OP_WORD[o])}: best {mlow(bp)} ({fmt(bs.v, 0)}), worst {mlow(wp)} ({fmt(ws.v, 0)})")
        bests.append(bp)
        worsts.append(wp)
    cards.append(card(
        "questions", "Which questions are easiest and hardest in each operation?", "; ".join(lines) + ".",
        "Each individual evaluation metric per edit operation over all runs (a dash: the operation has no such question, "
        "such as answer retraction on expansion). Best and worst are over the question-based parts. "
        + LEVELS_HOW,
        metric_grid(DA, "operation", leaves, groups=True), verdict=questions_verdict(bests, worsts)))
    cards.append(card(
        "by_method", "Is the order of operations the same for every method?",
        consistency_text(DA, "operation", "method", only=only),
        "The mean of the four levels per operation and method." + missing_text(DA, "operation", only),
        grid_of(DA, "operation", "method", best="col", only=only),
        verdict=consistency_verdict(DA, "operation", "method", only=only)))
    cards.append(card(
        "by_model", "Is it the same for both models?", consistency_text(DA, "operation", "model", only=only),
        "The mean of the four levels per operation and model." + missing_text(DA, "operation", only),
        grid_of(DA, "operation", "model", best="col", only=only),
        verdict=consistency_verdict(DA, "operation", "model", only=only)))
    # Expansion answers the model already gave.
    allr = [r for r in ctx["all_rows"] if r["operation"] == "insert" and r["prior"] in ("knew", "didnt", "already")]
    if allr:
        first = next((m for m in RH.METHOD_ORDER if any(r["method"] == m for r in allr)), None)
        models = sorted({r["model"] for r in allr})
        qts = [q for q in QTYPE_ORDER if any(r["qtype"] == q for r in allr)]
        grid, overall = [], []
        for mo in models:
            rs = [r for r in allr if r["model"] == mo and r["method"] == first]
            overall.append(100 * sum(r["prior"] == "already" for r in rs) / len(rs) if rs else None)
            row = []
            for q in qts:
                qs = [r for r in rs if r["qtype"] == q]
                row.append(100 * sum(r["prior"] == "already" for r in qs) / len(qs) if qs else None)
            grid.append(row)
        top = max(range(len(qts)), key=lambda j: statistics.mean(g[j] for g in grid if g[j] is not None))
        cards.append(card(
            "already", "How many expansion questions does the model answer before the edit?",
            "Before any edit, " + join(f"{lab('model', mo)} already gives the new answer to {pct(v)}"
                                       for mo, v in zip(models, overall) if v is not None)
            + f" of expansion questions, most often on {lab('qtype', qts[top]).lower()} questions. These are left out "
            "under the default filter, since passing them says nothing about the edit. Many are choice or yes/no "
            "questions whose options give the answer away (see datasets/SidsDataset/ISSUES.md).",
            "Expansion records: the share of each question type the unedited model (step 0) already "
            "answered with the edit's answer. Not affected by the filter.",
            grid_chart("Model", "Question type", [lab("model", mo) for mo in models], [lab("qtype", q) for q in qts],
                       grid, best=None, key="Already gave the new answer (% of questions)"),
            verdict=cap(often(max(v for v in overall if v is not None))) if any(v is not None for v in overall) else None))
    # Contraction.
    if "delete" in ops:
        fc = failure_chart(DA, "method", operation="delete")
        abst = [(m, DA.stat("pool", method=m, operation="delete")) for m in DA.levels("method")]
        abst = [(m, s) for m, s in abst if s is not None]
        best = max(abst, key=lambda t: t[1].v)
        cards.append(card(
            "contraction", "Contraction: do models abstain as they should, or put another answer in?",
            f"After a deletion the model should say it doesn't know. {lab('method', best[0])} abstains most "
            f"({pct(best[1].v)} of contraction questions pass). " + failure_text(fc, "method") +
            " A failure that is not the original answer means the model invented a replacement.",
            "Contraction records only: pass = abstains or only denies the fact; failures split by what the "
            "model said. " + POOL_HOW, fc,
            verdict="Depends on the method" if best[1].v - min(s.v for _, s in abst) >= 30 else
            {"Yes": "They abstain", "Mostly": "Mostly abstain", "Partly": "Partly abstain",
             "Mostly not": "Mostly another answer"}[WORKS[band(statistics.mean(s.v for _, s in abst))]]))
    keep = []
    methods = DA.levels("method")
    for m in methods:
        row = []
        for o in ("replace", "delete"):
            msk = DA.where(method=m, operation=o) & DA.metric_mask("pool") & DA.scored
            row.append(100 * np.mean(DA.col("outcome")[msk] == "original") if msk.any() else None)
        keep.append(row)
    rv = [r[0] for r in keep if r[0] is not None]
    dl = [r[1] for r in keep if r[1] is not None]
    if rv and dl:
        rev, dele = statistics.mean(rv), statistics.mean(dl)
        cards.append(card(
            "old_survives", "How often does the old answer survive the edit?",
            f"The original answer survives in {pct(rev)} of revision questions and {pct(dele)} of contraction "
            f"questions on average: the old fact is {'harder to remove than to replace' if dele > rev else 'harder to replace than to remove'}.",
            "Share of answers (every rewrite, invariance and reasoning question) that still give the original answer "
            "after the edit. Expansion has no original answer.",
            grid_chart("Method", "Operation", [lab("method", m) for m in methods],
                       ["Revision", "Contraction"], keep, best=None,
                       key="Old answer still given (% of answers)"),
            verdict=f"{cap(often(rev))} after revision, {often(dele)} after contraction"))
    return cards


# ------------------------------------------------------------------ Topics (revision)

def tab_topics(D, ctx):
    cards = []
    pairs = compare(D, "topic", "overall")
    overall = D.stat("overall")
    off = [lab("topic", t) for t, s in pairs if diff(s, overall)[3]]
    cards.append(card(
        "variation", "How much do revision results vary across topics, and is it more than chance?",
        order_text("topic", pairs) + (f" Topics clearly off the overall average: {join(off)}." if off else
                                      " No topic is clearly off the overall average: topic works as a control."),
        REVISION + " The mean of the four levels per topic over all runs; whiskers are 95% bootstrap intervals. "
        + CI_HOW,
        bars_chart([(lab("topic", t), [s]) for t, s in sorted(pairs, key=lambda t: -t[1].v)], ["Average of levels"]),
        verdict="Somewhat, beyond chance" if off or spread_is_real([s for _, s in pairs]) else "Little, within chance"))
    methods = D.levels("method")
    ranks = {}
    for m in methods:
        p = compare(D, "topic", "overall", method=m)
        ranks[m] = {t: i for i, (t, _) in enumerate(sorted(p, key=lambda t: -t[1].v))}
    rhos = [RH._pearson([ranks[x][t] for t in ranks[x] if t in ranks[y]], [ranks[y][t] for t in ranks[x] if t in ranks[y]])
            for x, y in itertools.combinations(methods, 2)]
    rhos = [r for r in rhos if r is not None]
    if rhos:
        rho = statistics.mean(rhos)
        tops = Counter(min(ranks[m], key=ranks[m].get) for m in methods)
        bottoms = Counter(max(ranks[m], key=ranks[m].get) for m in methods)
        hardest = join(f"{lab('topic', t)} ({n})" for t, n in bottoms.most_common())
        easiest = join(f"{lab('topic', t)} ({n})" for t, n in tops.most_common())
        cards.append(card(
            "best_worst", "Which topics are best and worst, and is that the same for every method?",
            f"Methods {'broadly agree' if rho >= 0.6 else 'partly agree' if rho >= 0.3 else 'barely agree'} on which "
            f"topics are hard (rank correlation {fmt(rho, 2)} on average). Hardest topic per method: {hardest}; "
            f"easiest: {easiest}.",
            REVISION + " The mean of the four levels per topic and method; the best method per topic is marked. "
            "Agreement: Spearman correlation of the topic order between each pair of methods.",
            grid_of(D, "topic", "method", "overall", best="row"),
            verdict="Broadly the same" if rho >= 0.6 else "Partly" if rho >= 0.3 else "No, it varies by method"))
    # Confounding: expected rate from knowledge form x question type x method cells.
    msk = D.metric_mask("pool") & D.scored
    if msk.any():
        cell = defaultdict(list)
        keys = list(zip(D.col("kind")[msk], D.col("qtype")[msk], D.col("method")[msk]))
        sc = D.score[msk]
        for k, s in zip(keys, sc):
            cell[k].append(s)
        mean = {k: np.mean(v) for k, v in cell.items()}
        topics = D.col("topic")[msk]
        expected = np.array([mean[k] for k in keys])
        raw, adj = {}, {}
        for t in set(topics):
            sel = topics == t
            raw[t] = 100 * np.mean(sc[sel])
            adj[t] = raw[t] - 100 * expected[sel].mean() + 100 * np.mean(sc)
        rs, as_ = max(raw.values()) - min(raw.values()), max(adj.values()) - min(adj.values())
        cards.append(card(
            "mix", "Is a topic gap really about the topic, or about its mix of edits?",
            f"Adjusting for each topic's mix of knowledge forms and question types changes the spread from "
            f"{fmt(rs)} to {fmt(as_)} points: "
            + ("most of the gap comes from the mix, not the topic." if as_ < rs * 0.6 else
               "the mix does not explain it." if as_ > rs * 0.9 else
               "part of the gap comes from the mix, part from the topics."),
            REVISION + " Raw: pooled pass rate per topic over every rewrite, invariance and reasoning answer. "
            "Adjusted: the topic's rate minus what its answers would pass at the average rate of their knowledge "
            "form × question type × method cell, plus the overall rate.",
            bars_chart([(lab("topic", t), [_D(raw[t], raw[t], raw[t]), _D(adj[t], adj[t], adj[t])])
                        for t in sorted(raw, key=lambda t: -adj[t])], ["Raw", "Adjusted for mix"]),
            verdict="Mostly the mix" if as_ < rs * 0.6 else "The topic, not the mix" if as_ > rs * 0.9 else "Both"))
    return cards


# ------------------------------------------------------------------ Knowledge form (revision)

def tab_forms(D, ctx):
    cards = []
    kinds = D.levels("kind")
    levels = [k for k in LEVEL_KEYS if D.stat(k) is not None]
    only = D.shared("kind")
    # Rule edits have no propositional questions, the hardest reasoning part:
    # comparing forms with it in would favour rules for what they are not asked.
    if any(D.stat("propositional", kind=f) is None for f in kinds):
        only = only - {"propositional"}
    lines = []
    for k in levels:
        pairs = [(f, D.stat(k, only, kind=f)) for f in kinds]
        pairs = [(f, s) for f, s in pairs if s is not None]
        if len(pairs) < 2:
            continue
        hi, lo = max(pairs, key=lambda t: t[1].v), min(pairs, key=lambda t: t[1].v)
        real = diff(hi[1], lo[1])[3]
        lines.append(f"{mlow(k)} is highest for {lab('kind', hi[0])} ({fmt(hi[1].v, 0)}) and lowest for "
                     f"{lab('kind', lo[0])} ({fmt(lo[1].v, 0)}{'' if real else ', within chance'})")
    cards.append(card(
        "levels", "Which knowledge form is hardest to revise, level by level?", cap("; ".join(lines)) + ". "
        "Reasoning scores are not comparable across forms as they stand: see the next question.",
        REVISION + " Each level per knowledge form over all runs; the best form per level is marked."
        + missing_text(D, "kind", only) + " Reasoning leaves out propositional questions, which rule edits do not "
        "have. " + LEVELS_HOW + " " + CI_HOW,
        metric_grid(D, "kind", levels + ["overall"], only=only),
        verdict=_ends_verdict(D, "kind", only, hardest_only=True)))
    fair, biased = _fair_reasoning_card(D, kinds)
    if fair:
        cards.append(fair)
    cards.extend(_confound_cards(D, ctx, kinds))
    leaves = [p for p in D.leaves()]
    lines, bests, worsts = [], [], []
    for f in kinds:
        (bp, bs), (wp, ws) = best_worst(D, [p for p in leaves if p not in FLUENCY_LEAVES], kind=f)
        lines.append(f"{lab('kind', f)}: best {mlow(bp)} ({fmt(bs.v, 0)}), worst {mlow(wp)} ({fmt(ws.v, 0)})")
        bests.append(bp)
        worsts.append(wp)
    cards.append(card(
        "questions", "Which questions are easiest and hardest for each knowledge form?", "; ".join(lines) + ".",
        REVISION + " Each individual evaluation metric per knowledge form over all runs. Best and worst are over the "
        "question-based parts.",
        metric_grid(D, "kind", leaves, groups=True), verdict=questions_verdict(bests, worsts)))
    rw = {f: D.stat("direct", kind=f) for f in kinds}
    rs = {f: D.stat("reasoning", kind=f) for f in kinds}
    rules = [f for f in ("tbox", "rbox") if f in kinds and rw[f] and rs[f]]
    facts = [f for f in ("concept", "role") if f in kinds and rw[f] and rs[f]]
    if rules and facts:
        gap = lambda fs: statistics.mean(rw[f].v - rs[f].v for f in fs)
        inflated = [f for f in rules if f in biased]
        reach = WORKS[band(statistics.mean(rs[f].v for f in rules))]
        cards.append(card(
            "rules_reach", "Do rule edits reach the individuals they cover?",
            f"Rule edits pass {pct(statistics.mean(rs[f].v for f in rules))} of their reasoning questions. A rule "
            f"edit (TBox or RBox) loses {fmt(gap(rules))} points between its direct question and reasoning with it; "
            f"a fact edit (concept or role) loses {fmt(gap(facts))}."
            + (f" Caveat: {join(lab('kind', f) for f in inflated)} reasoning is inflated by yes/no questions that all "
               f"expect yes (previous question), so rules reach less than these numbers say." if inflated else ""),
            REVISION + " Direct question vs the reasoning level per knowledge form, all runs.",
            bars_chart([(lab("kind", f), [rw[f], rs[f]]) for f in kinds], ["Direct", "Reasoning"]),
            verdict=reach + (", with a caveat" if inflated and reach else "")))
    res = RH._interaction(RH._pool(ctx["rows_rev"]), "method", "kind")
    gtext = ""
    if res:
        (m, f) = res["cell"]
        gtext = (f" The biggest surprise: {lab('method', m)} on {lab('kind', f)} passes {pct(100 * res['rate'])}, "
                 f"{fmt(abs(100 * res['resid']), 0)} points {'above' if res['resid'] > 0 else 'below'} what method "
                 f"and form predict separately.")
    cards.append(card(
        "form_method", "Does which form is easiest or hardest depend on the method?",
        consistency_text(D, "kind", "method", only=only) + gtext,
        REVISION + " The mean of the four levels per knowledge form and method; the surprise comes from a weighted "
        "two-way fit of pooled pass rates." + missing_text(D, "kind", only),
        grid_of(D, "kind", "method", "overall", best="col", only=only),
        verdict=consistency_verdict(D, "kind", "method", only=only, depends=True)))
    r_only = D.shared("revision")
    pairs = compare(D, "revision", "overall", r_only)
    if len(pairs) == 2:
        (a, sa), (b, sb) = pairs
        d = diff(sa, sb)
        cards.append(card(
            "revision", "Belief base vs belief set revision: does the revision type matter?",
            f"{lab('revision', a)} {pct(sa.v)} vs {lab('revision', b)} {pct(sb.v)}: "
            f"{'a clear difference' if d[3] else 'about the same'} ({'+' if d[0] >= 0 else ''}{fmt(d[0])} points).",
            REVISION + " The mean of the four levels per revision type. Belief set revision asks the model to give "
            "up a premise of a derived fact (premise revision questions)." + missing_text(D, "revision", r_only)
            + " " + CI_HOW,
            metric_grid(D, "revision", levels + ["overall"], only=r_only),
            verdict="Yes" if d[3] else "No clear difference"))
    DA = ctx["all_ops"]
    if len(DA.levels("operation")) > 1:
        o_only = DA.shared("operation") & DA.shared("kind")
        cards.append(card(
            "by_operation", "Does the order of knowledge forms hold in expansion and contraction?",
            consistency_text(DA, "kind", "operation", only=o_only),
            "The mean of the four levels per knowledge form and edit operation, all runs, on the parts every "
            "operation and form has.",
            grid_of(DA, "kind", "operation", "overall", best="col", only=o_only),
            verdict=consistency_verdict(DA, "kind", "operation", only=o_only)))
    return cards


# Smallest number of answers a held-fixed cell needs to be shown.
MIN_CELL = 30
CONFOUND_GAP = 20  # points between forms that make a factor worth holding fixed


def _confound_cards(D, ctx, kinds):
    """The knowledge forms differ in more than their form: how many facts the
    model knew before the edit, how familiar the edited fact is in the
    pretraining corpus, how the questions are asked (yes/no is easier than
    open) and whether a reasoning conclusion is stored or derived. All four
    are tagged on every answer, so the first card measures how much the forms
    differ in each and the second compares the forms with each held fixed."""
    F = ctx["full"]  # every answer, whatever the model gave before the edit
    edit = F.metric_mask("pool") & F.scored
    reason = (F.metric_mask("reasoning_q") | F.metric_mask("propositional")) & F.scored

    def share(mask, col, values, within=None):
        c = F.col(col)[mask]
        if within is not None:
            c = c[np.isin(c, list(within))]
        return 100 * float(np.isin(c, list(values)).sum()) / len(c) if len(c) else None

    def record_share(f, values):
        fam = {}
        for r in F.rows:
            if r["kind"] == f and r["familiarity"] != RH.NA:
                fam[r["record"]] = r["familiarity"]
        return 100 * sum(v in values for v in fam.values()) / len(fam) if fam else None

    cols = [("Knew the old answer before the edit", lambda f: share(
                edit & F.where(kind=f), "prior", {"knew"}, within={"knew", "didnt", "already"})),
            ("Already gave the new answer", lambda f: share(
                edit & F.where(kind=f), "prior", {"already"}, within={"knew", "didnt", "already"})),
            ("Edited fact very common in the corpus (records)", lambda f: record_share(f, {"very_common"})),
            ("Reasoning questions asked yes/no or true/false", lambda f: share(
                reason & F.where(kind=f), "format", {"yes_no", "true_false"})),
            ("Reasoning conclusions likely derived, not stored", lambda f: share(
                reason & F.where(kind=f), "q_derivability", {"very_likely"}))]
    table = {f: [fn(f) for _, fn in cols] for f in kinds}
    gaps = []
    for j, (name, _) in enumerate(cols):
        got = [(table[f][j], f) for f in kinds if table[f][j] is not None]
        if len(got) > 1 and max(got)[0] - min(got)[0] >= CONFOUND_GAP:
            gaps.append(f"{low(name)} ({lab('kind', max(got)[1])} {pct(max(got)[0])}, "
                        f"{lab('kind', min(got)[1])} {pct(min(got)[0])})")
    no_count = [f for f in kinds if table[f][2] is None]
    text = (f"The forms differ by {CONFOUND_GAP} points or more in {join(gaps)}. A gap between forms can come from "
            f"these as much as from the form itself: the next question holds each one fixed."
            if gaps else f"The forms differ by less than {CONFOUND_GAP} points in each of these, so they explain "
            "little of the gaps between forms.")
    if no_count:
        text += (f" {join(lab('kind', f) for f in no_count)} {'has' if len(no_count) == 1 else 'have'} no corpus "
                 "count: a rule axiom is not a sentence in the corpus.")
    first = card(
        "confounds", "Do the knowledge forms differ in prior knowledge, familiarity or question modality?", text,
        REVISION + " Per knowledge form, over all runs and whatever the answer filter: the share of answers about "
        "the edit where the unedited model gave the old answer, or already the new one (of those it answered "
        "clearly); the share of records whose original fact co-occurs 10,000 times or more in Dolma (subject AND "
        "object, from the record's infini-gram evidence); the share of reasoning answers (propositional and "
        "determinate derived) whose question is yes/no or true/false; and the share whose conclusion is tagged "
        "very likely derived. Modality tags: datasets/SidsDataset/question_formats.py.",
        {"type": "table", "columns": ["Knowledge form"] + [n for n, _ in cols],
         "rows": [[lab("kind", f)] + [pct(v) for v in table[f]] for f in kinds]},
        verdict="Yes" if gaps else "Not much")

    strata = [("Before the edit", "prior", ["knew", "didnt"], F),
              ("Familiarity", "familiarity", ["rare", "common", "very_common"], D),
              ("Question modality", "format", ["open", "choice", "yes_no", "true_false"], D),
              ("Stored or derived", "q_derivability", ["very_unlikely", "very_likely"], D)]
    head, values, groups, held, order = [], [[] for _ in kinds], [], [], []
    for title, key, levels, data in strata:
        groups.append((title, len(levels)))
        for v in levels:
            head.append(lab(key, v))
            cell = []
            for i, f in enumerate(kinds):
                s = data.stat("pool", kind=f, **{key: v})
                s = s if s is not None and s.n >= MIN_CELL else None
                values[i].append(val(s))
                if s is not None:
                    cell.append((s.v, f))
            if len(cell) > 1:
                held.append((title, lab(key, v), min(cell)[1], len(cell)))
    overall = [(val(D.stat("pool", kind=f)), f) for f in kinds if D.stat("pool", kind=f) is not None]
    if len(overall) < 2 or not held:
        return [first]
    hardest = min(overall)[1]
    same = [h for h in held if h[2] == hardest]
    other = [h for h in held if h[2] != hardest]
    text = (f"{lab('kind', hardest)}, the hardest form over all answers, is still the lowest in {len(same)} of "
            f"{len(held)} groups with each factor held fixed")
    text += ("." if not other else ": not with " + join(f"{low(t)} {low(l)} (lowest: {lab('kind', w)})"
                                                         for t, l, w, _ in other) + ".")
    missing = [f for i, f in enumerate(kinds) if any(v is None for v in values[i])]
    if missing:
        text += (f" Empty cells have fewer than {MIN_CELL} answers or none: {join(lab('kind', f) for f in missing)} "
                 "cannot be compared on every factor yet (RBox reasoning questions are all yes/no until its open and "
                 "multiple-choice questions are written; rule axioms have no corpus count).")
    share_same = len(same) / len(held)
    second = card(
        "held_fixed", "Does the knowledge form order hold with prior knowledge, familiarity and format held fixed?",
        text,
        REVISION + " The pass rate on every answer about the edit (all editing parts pooled) per knowledge form, "
        "within one level of a factor at a time; the lowest form per column is compared with the lowest over all "
        f"answers. Before the edit uses every answer whatever the answer filter; the rest follow it. Cells with "
        f"fewer than {MIN_CELL} answers are left empty. Pooled answers mix question types, so a modality column also "
        "compares different mixes of questions.",
        grid_chart("Knowledge form", "Held fixed", [lab("kind", f) for f in kinds], head, values, best="col",
                   col_groups=groups),
        verdict="Yes" if share_same == 1 else "Mostly" if share_same >= 0.5 else "No")
    return [first, second]


def _fair_reasoning_card(D, kinds):
    """Can reasoning be compared across knowledge forms? Rules have no
    propositional questions, and their yes/no reasoning questions may all
    expect yes: a model that says yes more often after the edit then passes
    them without reasoning. Answer retraction, which expects no after a
    revision, shows whether that happened."""
    reason = D.metric_mask("reasoning_q") | D.metric_mask("propositional")
    rows, lines, biased = [], [], []
    for f in kinds:
        sel = D.where(kind=f) & reason & D.scored
        pol = D.col("polarity")[sel]
        n_bin = int(np.isin(pol, ["yes", "no"]).sum())
        yes_share = 100 * float((pol == "yes").sum()) / n_bin if n_bin else None
        bin_share = 100 * n_bin / int(sel.sum()) if sel.any() else None
        yes_pass = D.stat("pool", kind=f, polarity="yes") if n_bin else None
        no_pass = D.stat("pool", kind=f, polarity="no") if n_bin else None
        reasoning_q = D.stat("reasoning_q", kind=f)
        retr = D.stat("retraction", kind=f)
        rows.append([lab("kind", f), pct(bin_share), pct(yes_share), pct(val(yes_pass)), pct(val(no_pass)),
                     pct(val(reasoning_q)), pct(val(retr))])
        if yes_share is not None and yes_share >= 90 and retr and reasoning_q and reasoning_q.v - retr.v >= 25:
            biased.append((f, bin_share, yes_share, reasoning_q, retr))
    text = ""
    for f, bin_share, yes_share, rq, retr in biased:
        text += (f"{lab('kind', f)}: {pct(bin_share)} of its reasoning questions are yes/no, and {pct(yes_share)} "
                 f"of those expect yes. Its reasoning passes {pct(rq.v)}; answer retraction, which expects no, "
                 f"passes {pct(retr.v)}. This gap is a diagnostic of possible response bias; balanced probes "
                 f"are needed to distinguish that from propagation. ")
    prop_less = [f for f in kinds if D.stat("propositional", kind=f) is None]
    if prop_less:
        text += (f"{join(lab('kind', f) for f in prop_less)} also {'has' if len(prop_less) == 1 else 'have'} no "
                 f"propositional questions, the hardest reasoning part for facts. ")
    if not text:
        return None, []
    text += ("Until the dataset balances these questions, compare forms on the same kind of question, not on the "
             "reasoning level.")
    return card(
        "fair_reasoning", "Can the knowledge forms' reasoning scores be compared?", text,
        REVISION + " Per knowledge form, over all runs: the share of reasoning questions (propositional and "
        "determinate derived) that are yes/no, the share of those expecting yes, the pass rate on every yes/no "
        "question about the edit (any type, so direct and retraction count) when it expects yes and when it "
        "expects no, reasoning on derived questions, and answer retraction (expects no "
        "after a revision). A high share expecting yes with high reasoning and low retraction flags possible "
        "response bias; these aggregate rates do not establish its cause. Recorded in datasets/SidsDataset/ISSUES.md.",
        {"type": "table", "columns": ["Knowledge form", "Reasoning: yes/no", "Reasoning yes/no: expecting yes",
                                      "Any yes/no edit question: pass when it expects yes", "... when it expects no",
                                      "Derived reasoning", "Answer retraction"], "rows": rows},
        verdict="Not yet"), [f for f, *_ in biased]


# ------------------------------------------------------------------ Question types (revision)

def tab_questions(D, ctx):
    cards = []
    methods = D.levels("method")
    leaves = D.leaves()
    qleaves = [p for p in leaves if p not in FLUENCY_LEAVES]
    vals = [[val(D.stat(p, method=m)) for p in leaves] for m in methods]
    avg = {p: D.stat(p) for p in qleaves}
    order = sorted(qleaves, key=lambda p: -avg[p].v)
    by_level = []
    for k in LEVEL_KEYS:
        here = [p for p in qleaves if LEVEL_OF[p] == k]
        if here:
            by_level.append(f"{mlow(k)}: " + ", ".join(f"{mlow(p)} {fmt(avg[p].v, 0)}" for p in here))
    cards.append(card(
        "ranking", "Which question types pass best and worst after a revision?",
        f"Best: {mlow(order[0])} ({fmt(avg[order[0]].v, 0)}); worst: {mlow(order[-1])} ({fmt(avg[order[-1]].v, 0)}). "
        "By level, " + "; ".join(by_level) + ".",
        REVISION + " Each individual evaluation metric per method over both models; the best method per metric is marked. "
        "Answer diversity and grammar are fluency measures, not questions. " + LEVELS_HOW,
        grid_chart("Method", "Part", [lab("method", m) for m in methods], [LABEL[p] for p in leaves], vals,
                   best="col", col_groups=leaf_groups(leaves)),
        verdict=f"{cap(mlow(order[0]))} best, {mlow(order[-1])} worst"))
    rows, worst = [], None
    for m in methods:
        a, b = D.stat("direct", method=m), D.stat("contextual", method=m)
        if a and b:
            d = _drop_stat(b, a)
            rows.append((lab("method", m), [d]))
            if worst is None or d.v > worst[1]:
                worst = (m, d.v)
    if rows:
        cards.append(card(
            "distractor", "Does a distracting sentence break the edit?",
            f"A distracting sentence costs {fmt(statistics.mean(r[1][0].v for r in rows), 0)} points on average; "
            f"{lab('method', worst[0])} is most fragile ({fmt(worst[1])} points).",
            REVISION + " Direct minus contextual (the same question behind a sentence mentioning the original answer "
            "or a neutral topic), per method, with 95% intervals.",
            bars_chart(rows, ["Drop (points)"], unit=" pts", domain=(0, 60)),
            verdict=_size_verdict(statistics.mean(r[1][0].v for r in rows))))
    langs = sorted(set(D.col("language")[D.metric_mask("cross_lingual")]) - {NA})
    if langs:
        lrows = [(lab("method", m), [D.stat("cross_lingual", method=m, language=l) for l in langs]) for m in methods]
        ls = {l: D.stat("cross_lingual", language=l) for l in langs}
        if len(langs) == 2:
            d = diff(ls[langs[0]], ls[langs[1]])
            better, worse = (langs[0], langs[1]) if d[0] >= 0 else (langs[1], langs[0])
            ahead = sum(1 for _, ss in lrows if ss[langs.index(better)] and ss[langs.index(worse)]
                        and ss[langs.index(better)].v > ss[langs.index(worse)].v)
            lverdict = f"{LANG.get(better, better)}, clearly" if d[3] else "About the same"
            ltext = (f"{LANG.get(better, better)} carries the edit better: {pct(ls[better].v)} vs "
                     f"{LANG.get(worse, worse)} {pct(ls[worse].v)} ({'clear' if d[3] else 'within chance'}). "
                     f"That holds for {ahead} of {len(methods)} methods.")
        else:
            lverdict = max(ls, key=lambda l: ls[l].v)
            lverdict = LANG.get(lverdict, lverdict)
            ltext = "Pass rate per language: " + ", ".join(f"{LANG.get(l, l)} {pct(s.v)}" for l, s in ls.items()) + "."
        cards.append(card(
            "languages", "Which language carries the edit best?", ltext,
            REVISION + " The direct question asked in each language, per method. " + CI_HOW,
            bars_chart(lrows + [("All methods", [ls[l] for l in langs])], [LANG.get(l, l) for l in langs]),
            verdict=lverdict))
    rr = D.stat("retraction")
    if rr:
        rrows = [(lab("method", m), [D.stat("retraction", method=m)]) for m in methods]
        best = max(rrows, key=lambda t: t[1][0].v if t[1][0] else -1)
        cards.append(card(
            "retraction", "Once the fact is revised, is the old answer ruled out?",
            f"Asked yes/no whether the old answer still holds, models answer correctly {pct(rr.v)} of the time "
            f"({band(rr.v)}); best {best[0]} ({pct(best[1][0].v)}). Against the direct question "
            f"({pct(D.stat('direct').v)}), the new answer is learned "
            + ("better than the old one is dropped." if D.stat("direct").v > rr.v else "no better than the old one is dropped."),
            REVISION + " Answer retraction, part of invariance: after a revision the old answer should be "
            "ruled out (no). Pass rate per method.",
            bars_chart(rrows, ["Pass rate"]), verdict=WORKS[band(rr.v)]))
    lrows2, leak = [], []
    for m in methods:
        lrows2.append((lab("method", m), [D.stat("qtype:unrelated_near", method=m), D.stat("qtype:unrelated_far", method=m)]))
        msk = D.where(method=m) & D.metric_mask("locality") & D.scored & (D.score == 0)
        leak.append((m, 100 * np.mean(D.col("leak")[msk].astype(bool)) if msk.any() else 0.0))
    near, far = D.stat("qtype:unrelated_near"), D.stat("qtype:unrelated_far")
    if near and far:
        d = diff(far, near)
        top_leak = max(leak, key=lambda t: t[1])
        cards.append(card(
            "locality", "Is the damage to unrelated knowledge concentrated near the edit?",
            f"Near questions keep their answer {pct(near.v)} of the time, far ones {pct(far.v)} "
            f"({'clearly more damage near the edit' if d[3] and d[0] > 0 else 'about the same'}). When an unrelated "
            f"answer changes, it is rarely to the edit's new answer: at most {pct(top_leak[1])} of changes "
            f"({lab('method', top_leak[0])}). The damage is general drift, not the edit leaking in.",
            REVISION + " Locality per method: near questions share the subject or topic, far ones nothing. A leak "
            "is a changed answer that now names the edit's new object.",
            bars_chart(lrows2, ["Near", "Far"]),
            verdict="Yes" if d[3] and d[0] > 0 else "No clear difference"))
    frows = [(lab("method", m), [D.stat("diversity", method=m), D.stat("grammar", method=m)]) for m in methods]
    if any(s for _, ss in frows for s in ss):
        dv, gr = D.stat("diversity"), D.stat("grammar")
        lowest = min(((l, j, s) for l, ss in frows for j, s in enumerate(ss) if s), key=lambda t: t[2].v)
        cards.append(card(
            "fluency", "Does editing make answers repetitive or ungrammatical?",
            f"On average the edited models keep {pct(val(dv))} of the unedited model's answer diversity and "
            f"{pct(val(gr))} of its well-formed answers; the lowest is {lowest[0]}'s "
            f"{['answer diversity', 'grammar'][lowest[1]]} at {pct(lowest[2].v)}.",
            REVISION + " Answer diversity: n-gram entropy of each record's English answers after the edit over the "
            "same record's before it. Grammar: the judge's share of well-formed English answers after over before. "
            "Both capped at 100. " + CI_HOW,
            bars_chart(frows, ["Answer diversity", "Grammar"]),
            verdict=_fluency_verdict(min(v for v in (val(dv), val(gr)) if v is not None), lowest)))
    # Reasoning questions are question types too: they go after the rewrite and
    # invariance questions, before the preservation ones (locality, fluency).
    at = next((n for n, c in enumerate(cards) if c["id"] in ("locality", "fluency")), len(cards))
    cards[at:at] = tab_reasoning(D, ctx)
    return cards


# ------------------------------------------------------------------ Reasoning (revision)

def tab_reasoning(D, ctx):
    cards = []
    methods = D.levels("method")
    fams = [(f, D.stat(f)) for f, _ in FAMILIES]
    fams = sorted([(f, s) for f, s in fams if s], key=lambda t: -t[1].v)
    if fams:
        cards.append(card(
            "families", "Which kind of reasoning is hardest after a revision?",
            f"Hardest: {mlow(fams[-1][0])} ({pct(fams[-1][1].v)}); easiest: {mlow(fams[0][0])} "
            f"({pct(fams[0][1].v)}). Order: " + " > ".join(f"{LABEL[f]} {fmt(s.v, 0)}" for f, s in fams) + ".",
            REVISION + " The parts of the reasoning level. Propositional: and / or / not combinations of the edit. "
            "Concept: equivalence, inheritance, existential, universal. Relational: inverse, symmetry, role chain, "
            "transitivity, subproperty. Premise revision: joint, conditional, forward (belief set records). All "
            "runs. " + CI_HOW,
            bars_chart([(LABEL[f], [s]) for f, s in fams], ["Pass rate"]), verdict=LABEL[fams[-1][0]]))
    premise = _premise_card(D, ctx)
    if premise:
        cards.append(premise)
    der = sorted(compare(D, "derivation", "reasoning_q"), key=lambda t: -t[1].v)
    if der:
        works = [lab("derivation", v) for v, s in der if s.v >= 75]
        fails = [lab("derivation", v) for v, s in der if s.v < 50]
        cards.append(card(
            "types", "Which reasoning types work and which fail?",
            f"{order_text('derivation', der)} "
            + (f"Working (75 or more): {join(works)}. " if works else "No type reaches 75. ")
            + (f"Failing (under 50): {join(fails)}." if fails else ""),
            REVISION + " Pass rate per derivation kind of the determinate reasoning questions, all runs, with 95% "
            "intervals. " + CI_HOW,
            bars_chart([(lab("derivation", v) + f" ({s.n:,})", [s]) for v, s in der], ["Pass rate"]),
            verdict=(f"{join(works)} work{'s' if len(works) == 1 else ''}" if works else "None reliably")
            + (f"; {join(fails)} fail{'s' if len(fails) == 1 else ''}" if fails else "")))
    hops = sorted(compare(D, "hops", "reasoning_q"), key=lambda t: int(t[0]))
    if len(hops) > 1:
        d = diff(hops[0][1], hops[-1][1])
        mono = all(hops[i][1].v >= hops[i + 1][1].v for i in range(len(hops) - 1))
        cards.append(card(
            "hops", "Does reasoning get worse with more hops?",
            "Pass rate by hops: " + ", ".join(f"{lab('hops', h)} {pct(s.v)} ({s.n:,} answers)" for h, s in hops) + ". "
            + ("It falls steadily with each hop." if mono else
               "It does not fall steadily: the reasoning type matters more than the number of steps.")
            + f" From 1 to {hops[-1][0]} hops: {'clearly lower' if d and d[3] and d[0] > 0 else 'not clearly different'}.",
            REVISION + " Pass rate per number of reasoning steps between the edit and the answer. Few questions have "
            "3 or 4 hops, so their intervals are wide.",
            bars_chart([(lab("hops", h), [s]) for h, s in hops], ["Pass rate"]),
            verdict=("Yes" if mono else "Somewhat") if d and d[3] and d[0] > 0 else "Not clearly"))
    forms = compare(D, "form", "propositional")
    if forms:
        cards.append(card(
            "propositional", "Propositional reasoning: is negation the hardest?",
            order_text("form", forms) + (" Negation is the hardest." if min(forms, key=lambda t: t[1].v)[0] == "not"
                                         else " Negation is not the hardest."),
            REVISION + " Pass rate of the propositional questions by connective, all runs.",
            bars_chart([(lab("form", f), [s]) for f, s in sorted(forms, key=lambda t: -t[1].v)], ["Pass rate"]),
            verdict="Yes" if min(forms, key=lambda t: t[1].v)[0] == "not" else
            f"No, {lab('form', min(forms, key=lambda t: t[1].v)[0])} is"))
    fam_keys = [f for f, _ in FAMILIES if D.stat(f)]
    if fam_keys:
        vals = [[val(D.stat(f, method=m)) for f in fam_keys] for m in methods]
        cols = [LABEL[f] for f in fam_keys]
        leaders = Counter(max(range(len(methods)), key=lambda i: vals[i][j] if vals[i][j] is not None else -1)
                          for j in range(len(cols)))
        hardest = Counter(cols[min(range(len(cols)), key=lambda j: v[j] if v[j] is not None else 999)] for v in vals)
        orders = {tuple(sorted(range(len(cols)), key=lambda j: -(v[j] or 0))) for v in vals}
        same = ("Every method has the same order of reasoning parts" if len(orders) == 1 else
                f"The order of reasoning parts varies between methods ({len(orders)} different orders)")
        hard = (f"{low(next(iter(hardest)))} is the hardest for every method" if len(hardest) == 1 else
                "the hardest part is " + join(f"{low(c)} for {n}" for c, n in hardest.most_common()))
        cards.append(card(
            "bottleneck", "Is reasoning the same bottleneck for every method?",
            f"{same}, and {hard}. " + join(f"{lab('method', methods[i])} leads {n}" for i, n in leaders.most_common())
            + ".",
            REVISION + " Each reasoning part per method, all runs; the best method per part is marked.",
            grid_chart("Method", "Reasoning part", [lab("method", m) for m in methods], cols, vals, best="col"),
            verdict="Yes" if len(hardest) == 1 else
            f"Mostly: {low(hardest.most_common(1)[0][0])} for {hardest.most_common(1)[0][1]} of {len(methods)}"
            if hardest.most_common(1)[0][1] > len(methods) / 2 else "No"))
    rows, shares = [], []
    for m in methods:
        rs = [r for r in ctx["rows_rev"] if r["method"] == m and r["score"] is not None]
        by = defaultdict(lambda: {"rw": [], "re": []})
        for r in rs:
            if r["qtype"] == "direct":
                by[(r["model"], r["record"])]["rw"].append(r["score"])
            elif r["qtype"] == "propositional" or (r["qtype"] in RH.REASONED and r["determinacy"] == "determinate"):
                by[(r["model"], r["record"])]["re"].append(r["score"])
        ok = [v for v in by.values() if v["rw"] and v["re"] and all(v["rw"])]
        stuck = sum(1 for v in ok if not any(v["re"]))
        share = 100 * stuck / len(ok) if ok else None
        shares.append((m, share))
        rows.append([lab("method", m), f"{len(ok):,}", f"{stuck:,}", pct(share)])
    shares = [s for s in shares if s[1] is not None]
    if shares:
        hi, lo = max(shares, key=lambda t: t[1]), min(shares, key=lambda t: t[1])
        cards.append(card(
            "shallow", "How often does a record take the edit but fail every reasoning question?",
            f"Among records whose direct question passes, {pct(lo[1])} ({lab('method', lo[0])}) to {pct(hi[1])} "
            f"({lab('method', hi[0])}) fail every reasoning question: the edit is stored but not used.",
            REVISION + " Per method and model, records whose direct question passed and that have reasoning "
            "questions (propositional or determinate derived); the share where none of those passed. Counts are "
            "record × model pairs.",
            {"type": "table", "columns": ["Method", "Records taking the edit", "Failing all reasoning", "Share"],
             "rows": rows},
            verdict="Depends on the method" if hi[1] - lo[1] >= 15 else cap(often(statistics.mean(s for _, s in shares)))))
    return cards


def _premise_card(D, ctx):
    """Does a belief set revision make the model give up a premise? Only the
    joint question asks it directly ("are both premises true?"). The first
    conditional ("given premise 1, what is premise 2's object?") has the edit's
    new object as its answer, so echoing the edit passes it; the second
    conditional and the forward question follow from the edit alone."""
    groups = defaultdict(dict)
    for r in ctx["rows_rev"]:
        if r["revision"] == "set" and r["family"] == "premise" and r["score"] is not None:
            groups[(r["method"], r["model"], r["record"])][r["query"]] = r
    runs = []
    for g in groups.values():
        conds = sorted(q for q, r in g.items() if r["derivation"] == "conditional")
        joint = next((r for r in g.values() if r["derivation"] == "joint"), None)
        if joint and len(conds) == 2:
            runs.append((joint, g[conds[0]], g[conds[1]]))
    if len(runs) < 20:
        return None
    first, second = sorted({c1["query"] for _, c1, _ in runs}), sorted({c2["query"] for _, _, c2 in runs})
    kept = [j for j, _, _ in runs if j["outcome"] == "original"]
    dropped = [(c1, c2) for j, c1, c2 in runs if j["score"] == 1]
    coherent = sum(1 for c1, c2 in dropped if c1["score"] == 1 or c2["score"] == 1)
    echo = [c1["score"] for j, c1, _ in runs if j["outcome"] == "original"]
    parts = [("Joint: gives up a premise", dict(derivation="joint")),
             ("Conditional on premise 1 (answer = the edit)", dict(query=first, derivation="conditional")),
             ("Conditional on premise 2", dict(query=second, derivation="conditional")),
             ("Forward (follows from the edit)", dict(derivation="forward"))]
    st = lambda **eq: D.stat("reasoning_q", revision="set", **eq)
    methods = D.levels("method")
    rows = [(lab("method", m), [st(method=m, **eq) for _, eq in parts]) for m in methods]
    rows.append(("All methods", [st(**eq) for _, eq in parts]))
    joint = st(derivation="joint")
    whole = D.stat("premise")
    if joint is None:
        return None
    best = max(methods, key=lambda m: val(st(method=m, derivation="joint")) or -1)
    best_v = st(method=best, derivation="joint")
    rest = [val(st(method=m, derivation="joint")) for m in methods if m != best]
    stands_out = best_v and rest and best_v.lo is not None and best_v.lo > max(v for v in rest if v is not None)
    text = (f"Asked directly whether both premises still hold, the edited model says no {pct(joint.v)} of the time. "
            f"In {pct(100 * len(kept) / len(runs))} of answers it still affirms both premises while giving the edited "
            f"answer, a set of beliefs that cannot all be true. When it does give one up, it is consistent: in "
            f"{coherent} of {len(dropped)} cases it also drops a premise in a conditional question. ")
    if whole:
        text += (f"The premise revision score ({pct(whole.v)}) looks better than this because three of its four "
                 f"questions can be passed without revising a premise: the answer to the first conditional (\"given "
                 f"premise 1, what is premise 2's object?\") is always the edit's new object, so repeating the edit "
                 f"passes it ({pct(100 * np.mean(echo))} even when the model affirms both premises), and the second "
                 f"conditional and the forward question follow from the edit alone. ")
    if stands_out:
        text += f"{lab('method', best)} is the exception: it gives up a premise {pct(best_v.v)} of the time."
    return card(
        "premises", "After a belief set revision, does the model actually give up a premise?", text.strip(),
        REVISION + " Belief set records only: the edit contradicts a fact the model derives from two stored premises "
        "(\"The Gateway Arch stands in St. Louis\", \"St. Louis is in the Central Time Zone\"), so one premise has to "
        "go. Joint: \"Is it true both that P1 and that P2?\" (expects no). Conditional on premise 1: \"Given P1, what "
        "is P2's object?\" (expects the edit's new object). Conditional on premise 2: \"Given P2, where is the "
        "subject: as in P1, elsewhere, or outside?\" (expects outside). Forward: a consequence of the edit. Affirms "
        "both premises: the joint answer was judged the original (yes). Consistency is counted per record, method "
        "and model. Recorded in datasets/SidsDataset/ISSUES.md. " + CI_HOW,
        bars_chart(rows, [label for label, _ in parts]),
        verdict=(WORKS[band(joint.v)] or "") + (", and the score overstates it" if whole and whole.v - joint.v >= 10 else ""))


def _ends_verdict(D, key, only, words=None, hardest_only=False):
    """The easiest and hardest level of key on the mean of the four levels."""
    pairs = [(v, D.stat("overall", only, **{key: v})) for v in D.levels(key)]
    pairs = [(v, s) for v, s in pairs if s is not None]
    if len(pairs) < 2:
        return None
    name = (lambda v: words[v]) if words else (lambda v: lab(key, v))
    hi, lo = max(pairs, key=lambda t: t[1].v), min(pairs, key=lambda t: t[1].v)
    if not diff(hi[1], lo[1])[3]:
        return "No clear difference"
    if hardest_only:
        return f"{name(lo[0])} overall, with a caveat"
    return f"{cap(name(hi[0]))} easiest, {name(lo[0])} hardest"


def _size_verdict(points):
    """A cost in points as a short answer to "does it break?"."""
    return "Barely" if points < 5 else "Somewhat" if points < 15 else "Yes"


def _fluency_verdict(avg, lowest):
    word = "Barely" if avg >= 90 else "Somewhat" if avg >= 75 else "Yes"
    return word + (f"; {lowest[0]} most" if lowest[2].v < 90 else "")


# ------------------------------------------------------------------ assembly

# (key, label, function, scope): "revision" tabs read revision records only.
TABS = [("overview", "Overview", tab_overview, "revision"), ("methods", "Methods", tab_methods, "revision"),
        ("models", "Models", tab_models, "revision"), ("operations", "Edit operations", tab_operations, "all"),
        ("forms", "Knowledge form", tab_forms, "revision"), ("questions", "Question types", tab_questions, "revision"),
        ("topics", "Topics", tab_topics, "revision")]
SCOPE = {"revision": "Revision records: the main experiment.",
         "all": "All three edit operations: revision, expansion and contraction."}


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
    import headline_relationships
    import headline_audit
    import headline_preedit
    sig = lambda: (RH.source_sig(source), headline_preedit.inputs_sig(), headline_tuning.inputs_sig(), sigcache.file_sig(RH.SEED_REPORT),
                   headline_relationships.tuning_sig(), headline_audit.inputs_sig(),
                   sigcache.code_sig("headline_cards", "headline_tuning", "headline_relationships", "headline_audit"))
    return sigcache.cached("headlines", (source, before), sig, lambda: _headlines(source, before))


def _headlines(source, before):
    all_rows = RH.rows(source)
    compatibility = RH.compatibility(source)
    flu = RH.fluency_rows(source)
    keep = BEFORE[before][1]
    rows = [r for r in all_rows if keep is None or r["prior"] == NA or r["prior"] in keep]
    import headline_preedit
    preedit = headline_preedit.audit_tab()
    if not rows:
        return {"source": source, "before": before, "n": 0, "tabs": [preedit] if preedit else [], 'compatibility': compatibility}
    rev = lambda xs: [x for x in xs if x["operation"] == "replace"]
    D = Data(rev(rows), rev(flu))
    DA = Data(rows, flu)
    ctx = {"rows": rows, "rows_rev": rev(rows), "all_rows": all_rows, "all_ops": DA,
           "full": Data(rev(all_rows), rev(flu)) if keep is not None else D,
           "noise": RH._seed_noise(), "cost": _cost(source)}
    tabs = []
    for key, label, fn, scope in TABS:
        try:
            cards = fn(DA if scope == "all" else D, ctx)
        except Exception as err:  # one tab failing must not take the page down
            cards = [card("error", "This tab could not be computed", f"{type(err).__name__}: {err}", "")]
        scope_text = SCOPE[scope]
        if key == "overview":
            scope_text = ("Revision is the main experiment. Factor importance and interaction diagrams use common "
                          "probes across all operations; pre-edit prevalence always includes all baseline answers.")
        elif key == "methods":
            scope_text += " The configuration diagram uses the saved validation grid, independently of the answer filter."
        elif key == "models":
            scope_text = "Performance uses revision records; editing costs cover all operations in the main runs."
        tabs.append({"key": key, "label": label, "scope": scope_text, "cards": cards})
    import headline_tuning
    import headline_audit
    # Secondary: how the setup was chosen (tuning, model audit), not the
    # experiment's own factors; the page shows them on a row of their own.
    tabs.append({**headline_tuning.tuning_tab(), "group": "secondary"})
    if preedit:
        tabs.append(preedit)
    tabs.append({**headline_audit.audit_tab(), "label": "Historical audit", "group": "secondary"})
    value = {"source": source, "before": before, "before_label": BEFORE[before][0], "n": len(rows),
             'compatibility': compatibility,
             **RH.answer_counts(rows),
             "revision_records": len({r["record"] for r in rows if r["operation"] == "replace"}),
             "tabs": tabs}
    return value
