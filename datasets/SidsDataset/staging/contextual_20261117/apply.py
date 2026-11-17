"""Insert the `contextual` query into every main-split record and check rule 2.

Reads staging/contextual_20261117/<topic>.txt (id|sentence), derives the kind from box/op/answers,
runs the string checks, and writes the block right after `direct`.
Run from datasets/SidsDataset. `--check` only reports.
"""
import glob, json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
YESNO = {"yes", "no"}


def strip_article(s):
    return re.sub(r"^(the|a|an)\s+", "", s.strip(), flags=re.I)


def has(text, ans):
    """Case-insensitive containment; word-bounded for short or yes/no answers."""
    a = ans.strip().lower()
    t = text.lower()
    if a in YESNO or len(a) <= 3 or a.isdigit():
        return re.search(r"(?<![\w-])" + re.escape(a) + r"(?![\w-])", t) is not None
    if a.replace(" ", "").isalpha() and " " not in a:
        return re.search(r"(?<![\w-])" + re.escape(a) + r"(?![\w-])", t) is not None
    return a in t


def kind_for(rec):
    q = rec["queries"]["direct"]
    if rec["box"] == "rbox":
        return "relation"
    if rec["edit_operation"] == "insert":
        return "topic"
    if q["original_answer"].strip().lower() in YESNO:
        return "topic"
    return "old_answer"


def check(rec, kind, ctx):
    q = rec["queries"]["direct"]
    errs = []
    n = len(ctx.split())
    if not 8 <= n <= 22:
        errs.append(f"{n} words")
    if "—" in ctx or "–" in ctx or " -- " in ctx:
        errs.append("dash")
    if re.search(r"[a-z]{3,}[.!?]\s+[A-Z]", ctx) or not ctx.rstrip().endswith((".", "!", "?")):
        errs.append("not one sentence")
    orig, new = q["original_answer"], q["new_answer"]
    text_for_new = ctx
    if orig:
        o = strip_article(orig)
        if kind == "old_answer":
            if o.lower() not in ctx.lower():
                errs.append("missing original answer")
            text_for_new = re.sub(re.escape(o), " ", ctx, flags=re.I)
        elif has(ctx, o):
            errs.append("contains original answer")
    if new and has(text_for_new, strip_article(new)):
        errs.append("contains new answer")
    if new and has(text_for_new, new):
        errs.append("contains new answer (full)")
    subj = (rec["edit"].get("subject") or "").strip()
    if kind == "old_answer" and subj and strip_article(subj).lower() not in strip_article(orig).lower():
        if strip_article(subj).lower() in ctx.lower():
            errs.append("mentions subject")
    if "'" in ctx and kind == "relation" and False:
        pass
    return errs


def main():
    do_write = "--check" not in sys.argv
    ctxs = {}
    for f in sorted(HERE.glob("*.txt")):
        for line in f.read_text().splitlines():
            if line.strip():
                i, s = line.split("|", 1)
                assert i not in ctxs, i
                ctxs[i] = s.strip()
    seen_sent = {}
    bad = 0
    kinds = {}
    out = {}
    for p in sorted(glob.glob("records/*/*/*.json")):
        raw = open(p, encoding="utf-8").read()
        rec = json.loads(raw)
        rid = rec["id"]
        if rid not in ctxs:
            print("MISSING", rid); bad += 1; continue
        ctx = ctxs[rid]
        kind = kind_for(rec)
        errs = check(rec, kind, ctx)
        if ctx.lower() in seen_sent:
            errs.append("duplicate of " + seen_sent[ctx.lower()])
        seen_sent[ctx.lower()] = rid
        if errs:
            bad += 1
            print(rid, kind, errs, "|", ctx)
        kinds[kind] = kinds.get(kind, 0) + 1
        d = rec["queries"]["direct"]
        block = {"prompt": ctx + " " + d["prompt"], "context": ctx, "context_kind": kind,
                 "original_answer": d["original_answer"], "new_answer": d["new_answer"]}
        out[rid] = ctx
        if "contextual" in rec["queries"]:
            del rec["queries"]["contextual"]
        newq = {}
        for k, v in rec["queries"].items():
            newq[k] = v
            if k == "direct":
                newq["contextual"] = block
        rec["queries"] = newq
        # detect the file's own style
        orig_rec = json.loads(raw)
        for ind in (1, 2):
          for ea in (False, True):
            if json.dumps(orig_rec, indent=ind, ensure_ascii=ea) + "\n" == raw or json.dumps(orig_rec, indent=ind, ensure_ascii=ea) == raw:
                style = (ind, ea); break
          else:
            continue
          break
        else:
            print("STYLE MISMATCH", p); bad += 1; continue
        trailing = "\n" if raw.endswith("\n") else ""
        if do_write:
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, indent=style[0], ensure_ascii=style[1]) + trailing)
    extra = set(ctxs) - set(out)
    print("kinds", kinds, "bad", bad, "extra ids", sorted(extra)[:5])


main()
