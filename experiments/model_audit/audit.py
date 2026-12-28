"""Model audit: does a model already know Sid's Dataset's facts, before editing?

For one model, every query of every record is asked as a free-form question
(base models: a few-shot "Question:/Answer:" template that stops at the first
line break; chat models: their chat template, the instruction in every user
turn, after --chat_shots worked examples as earlier turns; by default the
runner's prompt, sids_requests.render_prompt: the strict instruction and 2
examples, since 2026-11-01). The
model is then unloaded and
the SID judge (experiments/sid_eval/judge.py) labels each answer. Which
queries are asked, and what each expects, is audit_queries.py (shared with
the dashboard): every query with a pre-edit answer. Replace/delete direct,
paraphrase and cross-lingual queries pass when the model gives
original_answer; insert ones pass when it does not already give new_answer.
Every derived query with an original_answer is asked and passes on it,
determinate or not (before the edit there is one world): a wrong answer there
says the logical structure is hard for the model, not that the query goes.
Locality queries (unrelated near and far) pass on their reference. Fictional
inserts (reality: fictional) are made up, so no model can hold them: their own
questions are not asked (their locality, checks and any derived query with an
original answer are), and they are counted apart like fixtures. A fact counts
as known when its direct and paraphrase queries both pass (RBox: direct and
both instance questions). The judge is shown only the answer the pass rule
needs (original_answer or reference; new_answer for insert's own questions).
Each response row carries its query_key (e.g. derived[2], cross_lingual[zh],
unrelated_near[0]) and query_hash (prompt and expected answer), so a reader
can tell when the record changed after the audit. summary.json's answer_format
says how tersely the model answered (median words, share wrapped in a sentence).

It also asks the checks behind each derivation: every fact a derived query or
the edit's premises rely on (the record's "checks") and every relation
property a derivation uses (relation_checks.json, asked once per model). These
are scored like original answers and summarised apart from the dataset's own
queries, together with how many derived queries have their whole chain known
("derived_supported"): only those are fair to score after editing.

And the in-context check (REFINEMENTS.md section 8, TEMPLATES.md section 3f):
every reasoning question is asked again with the facts it rests on given first,
"Given that <facts>, <question>" (never the conclusion), at up to three levels
beside the plain question (level 0): bridge (the member's class, the instance
and the stored bridges, or the premises), rule (the question's axiom in words)
and both. Rows have query_type "in_context", level, and key "<key>+bridge",
"<key>+rule" or "<key>+both"; summary.json's in_context reads each question
across its levels and the checks: known (the plain question passes),
retrieval_gap (passes with the bridge), rule_gap (passes with the rule),
combination_gap (passes only with both), reasoning_gap (fails even with every
level asked), taught (a given fact is not held) or unclear. Revamp records ask it
for every reasoning question, all boxes, replace and delete, and for the direct,
functional and paraphrase questions of a belief set revision fact
(audit_queries.in_context_queries, which the main evaluation shares).

The contextual query (the direct question behind one distracting sentence,
main split) is the control for the "Context robustness" metric: the unedited
model, with the sentence in front, should still give original_answer. It is
asked, but tallied apart (summary.json's contextual: asked, pass, leaks) and
is not part of a fact's "known" or the query totals.

Writes <out_root>/runs/<run_name>/responses.jsonl and summary.json.
"""
import argparse
import gc
import glob
import json
import os
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "sid_eval"))
sys.path.insert(0, os.path.join(PROJECT_ROOT, "datasets", "SidsDataset"))
sys.path.append(os.path.join(os.path.dirname(HERE), "run_experiment"))
import launch_guard  # noqa: E402
import judge as J  # noqa: E402
import audit_queries as AQ  # noqa: E402  (which queries are asked, their keys and hashes)
import validate as SID  # noqa: E402  (facts_to_check, relation_property)
import sids_requests as SR  # noqa: E402  (render_prompt: the runner's prompts, shared)

# Every model the audit can ask, with its family, variant and size, is in
# models.json (the dashboard reads the same file to group the results).
REGISTRY = {m["key"]: m for m in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "models.json")))["models"]}
MODEL_PATHS = {k: f"{PROJECT_ROOT}/models/{m['path']}" for k, m in REGISTRY.items()}
CHAT_MODELS = {k for k, m in REGISTRY.items() if m.get("chat")}
# Thinking models reason before answering: they get THINK_BUDGET new tokens to
# reason in; a model still reasoning then has its reasoning closed for it and
# writes the short answer in ANSWER_TOKENS more (budget forcing).
THINKING_MODELS = {k: m for k, m in REGISTRY.items() if m.get("thinking")}
THINK_BUDGET = 1024
ANSWER_TOKENS = 48
JUDGE_PATH = f"{PROJECT_ROOT}/models/{J.JUDGE_MODEL}"
DEFAULT_RECORDS = f"{PROJECT_ROOT}/datasets/SidsDataset/records,{PROJECT_ROOT}/datasets/SidsDataset/dev"
DEFAULT_OUT_ROOT = f"{PROJECT_ROOT}/results/model_audit"

# Prompts are the runner's (experiments/run_experiment/sids_requests.py), so
# pre-edit audit answers and post-edit evaluation see the same text: base
# models get render_prompt's few-shot "Question:/Answer:" preamble; chat models
# its chat prompt (the short instruction, 2 worked examples as earlier
# turns), or a variant with --instruction / --chat_shots. The examples hold no record's question, answer or subject
# (test_audit checks every record).
SHOTS = SR.FEW_SHOT_EXAMPLES
FEW_SHOT = SR.FEW_SHOT
# A literal (run_experiment/test_sids_requests reads it from this source);
# test_audit checks it equals SR.CHAT_INSTRUCTION. The default since
# 2026-11-01 (the short preset, with CHAT_SHOTS examples); few_words with 0
# shots and strict were defaults before and are variants now.
CHAT_INSTRUCTION = "Give only the answer, in as few words as possible. No sentence, no explanation."
CHAT_SHOTS = SR.CHAT_SHOTS
# --instruction takes one of these names or any literal text.
INSTRUCTIONS = {
    "short": CHAT_INSTRUCTION,
    # The default for a few hours on 2026-11-01: Olmo-3-7B-Instruct read
    # "yes/no" as the answer format and answered "Yes" to 445 questions that
    # are not yes/no ones.
    "strict": "Answer with only the answer: a name, a number, or yes/no. No sentence, no explanation.",
    "few_words": "Answer the question in a few words, without explanation.",
}


def resolve_instruction(value):
    return INSTRUCTIONS.get(value, value)


def load_records(root, topics=None):
    """Records under one folder, or several comma-separated folders (main and dev splits)."""
    roots = [r.strip() for r in str(root).split(",") if r.strip()]
    records = [json.load(open(p)) for r in roots for p in sorted(glob.glob(os.path.join(r, "*", "*", "*.json")))]
    return [r for r in records if not topics or r["topic"] in topics]


def check_rows(records, relation_checks, relations):
    """Rows for the checks: each record's fact checks, then each relation
    property the loaded records' derivations use, asked once."""
    rows, props = [], set()
    for rec in records:
        for c in rec.get("checks", []):
            rows.append({"record_id": rec["id"], "topic": rec["topic"], "box": rec["box"],
                         "edit_operation": rec["edit_operation"], "fixture": bool(rec["edit"].get("fixture")),
                         "query_type": "check_fact", "language": "en", "prompt": c["prompt"],
                         "original_answer": c["answer"], "new_answer": None, "fact": c["fact"],
                         "derivation": None, "judged": True})
        for _, _, q in SID.related_and_derived(rec):
            prop = SID.relation_property(rec, q, relations)
            if prop:
                props.add(prop)
    for name, tag in sorted(props):
        entry = relation_checks.get(name, {}).get(tag)
        if not entry:
            continue
        rows.append({"record_id": None, "topic": None, "box": None, "edit_operation": None, "fixture": False,
                     "query_type": "check_relation", "language": "en", "prompt": entry["prompt"],
                     "original_answer": entry["answer"], "new_answer": None, "relation": name, "tag": tag,
                     "derivation": None, "judged": True})
    return rows


def is_check(row):
    return row["query_type"].startswith("check_")


is_fictional = AQ.is_fictional


def is_locality(row):
    return row["query_type"] in AQ.LOCALITY


def is_contextual(row):
    """The contextual control: the direct question behind a distracting
    sentence, asked on the unedited model (audit_queries.py). Tallied apart
    from the dataset's own queries and not part of a fact's "known"."""
    return row["query_type"] == AQ.CONTEXTUAL


def summarise_contextual(rows):
    """The context control: how many contextual questions the unedited model
    still passes (it should give original_answer with the sentence in front).
    A miss means the context alone moves the model, so the sentence leaks;
    listed per record so the sentence can be replaced."""
    asked = [r for r in rows if is_contextual(r) and r["judged"] and not r["fixture"]]
    scored = [r for r in asked if r["score"] is not None]
    return {"asked": len(asked), "scored": len(scored), "pass": sum(r["score"] for r in scored),
            "unclear": sum(r["label"] == "UNCLEAR" for r in asked),
            "leaks": sorted(r["record_id"] for r in scored if r["score"] == 0)}


def summarise_checks(rows, records, relations):
    """Check tallies, and per derived query whether its chain is known: every
    unstated bridge and revision fact and the relation property it relies on
    pass."""
    facts = {(r["record_id"], r["fact"]): r["score"] for r in rows if r["query_type"] == "check_fact"}
    props = {(r["relation"], r["tag"]): r["score"] for r in rows if r["query_type"] == "check_relation"}

    def tally(scores):
        scores = list(scores)
        return {"pass": sum(s == 1 for s in scores), "scored": sum(s is not None for s in scores),
                "unclear": sum(s is None for s in scores)}

    support = {"supported": 0, "unsupported": 0, "unclear": 0}
    premises = {"known": 0, "unknown": 0, "unclear": 0}
    for rec in records:
        if rec["box"] == "rbox":
            continue
        if rec["edit"].get("premises"):
            got = [facts.get((rec["id"], p)) for p in rec["edit"]["premises"]]
            premises["unclear" if None in got else "known" if all(got) else "unknown"] += 1
        for _, _, q in SID.related_and_derived(rec):
            # unstated bridge and revision facts (validate.unstated_facts)
            got = [facts.get((rec["id"], b)) for b in SID.unstated_facts(q, rec)]
            prop = SID.relation_property(rec, q, relations)
            if prop:
                got.append(props.get(prop))
            support["unclear" if None in got else "supported" if all(got) else "unsupported"] += 1
    return {"facts": tally(facts.values()), "relations": tally(props.values()),
            "derived_supported": support, "premises_known": premises}


def _accepted(query, rule):
    """The judge sees only the alternatives on the side under test."""
    key = AQ.accept_field(rule)
    return {key: query[key]} if query.get(key) else {}


def query_rows(records, variants=False):
    """One row per query the audit asks (audit_queries.audited_queries)."""
    rows = []
    for rec in records:
        for a in AQ.audited_queries(rec, variants=variants):
            q, not_new = a["query"], a["rule"] == "not_new"
            rows.append({
                "record_id": rec["id"], "topic": rec["topic"], "box": rec["box"],
                "edit_operation": rec["edit_operation"], "fixture": bool(rec["edit"].get("fixture")),
                "query_type": a["query_type"], "language": a["language"], "prompt": q["prompt"],
                "query_key": a["key"], "query_hash": a["hash"], "rule": a["rule"],
                # What the judge sees: only the answer the pass rule needs
                # (the reference, for a locality query).
                "original_answer": None if not_new else a["expected"],
                "new_answer": a["expected"] if not_new else None,
                **_accepted(q, a["rule"]),
                "derivation": q.get("derivation"), "determinacy": q.get("determinacy"),
                "judged": True,
            })
    return rows


def expansion_baselines(records, variants=False):
    """Ask skipped expansion prompts without showing the edit or inventing a gold.
    Only separately checked background facts may be supplied as extra context.
    Keep these observations outside the prior-knowledge judge and summaries.
    """
    rows = []
    for rec in records:
        if rec["edit_operation"] != "insert":
            continue
        checked = {c["fact"] for c in rec.get("checks", [])}
        for key, kind, lang, q in AQ.all_queries(rec, variants=variants):
            if AQ.expected(rec, kind, q)[0] is not None:
                continue
            row = dict(record_id=rec["id"], topic=rec["topic"], box=rec["box"],
                       edit_operation="insert", query_type=kind, language=lang,
                       query_key=key, prompt=q["prompt"], format=AQ.question_format(kind, q),
                       level="plain", judged=False, score=None, target=q.get("new_answer"))
            rows.append(row)
            if kind not in ("derived", "related"):
                continue
            facts = list(dict.fromkeys(f for f in SID.unstated_facts(q, rec)
                                       if f in checked))
            facts = AQ._without(facts, q["prompt"])
            if facts:
                rows.append(dict(row, level="bridge", base_key=key, query_key=key+"+bridge",
                                 context_facts=facts, prompt=AQ.hint_prompt(facts, q["prompt"])))
    return rows


def in_context_rows(records, variants=False):
    """The in-context premise check (audit_queries.in_context_queries): the
    same question with the facts it rests on given first. Scored like an
    original answer, kept apart from the dataset's own queries."""
    rows = []
    for rec in records:
        for a in AQ.in_context_queries(rec, variants=variants):
            q = a["query"]
            rows.append({
                "record_id": rec["id"], "topic": rec["topic"], "box": rec["box"],
                "edit_operation": rec["edit_operation"], "fixture": bool(rec["edit"].get("fixture")),
                "query_type": "in_context", "language": "en", "prompt": a["prompt"],
                "query_key": a["key"], "base_key": a["base_key"], "level": a["level"], "query_hash": a["hash"], "rule": "original",
                "context_facts": a["facts"], "context_rules": a.get("rules", []), "original_answer": a["expected"], "new_answer": None,
                **_accepted(q, "original"),
                "derivation": q.get("derivation"), "determinacy": q.get("determinacy"), "judged": True,
            })
    return rows


def is_in_context(row):
    return row["query_type"] == "in_context"


# How a question fares directly and with its facts in context
# (REFINEMENTS.md section 8). "taught": a fact in the context is one the
# model does not hold, so the context taught rather than reminded.
IN_CONTEXT_READING = {"known": "answers it plainly",
                      **AQ.GAP_READING,
                      "taught": "a fact in the context is one the model does not hold",
                      "unclear": "a needed answer was unclear"}
GAP_ORDER, GAP_LEVEL = AQ.GAP_ORDER, AQ.GAP_LEVEL


def summarise_in_context(rows, records):
    """Per question with hinted versions, the reading: known, retrieval_gap,
    rule_gap, combination_gap, reasoning_gap, taught or unclear (IN_CONTEXT_READING;
    the first level that passes decides, in the order bridge, rule, both);
    tallied, listed per question, and the pass rate of each level."""
    base = {(r["record_id"], r.get("query_key")): r.get("score") for r in rows
            if not is_check(r) and not is_in_context(r)}
    facts = {(r["record_id"], r["fact"]): r.get("score") for r in rows if r["query_type"] == "check_fact"}
    recs = {rec["id"]: rec for rec in records}
    known = {}
    for rec in records:
        keys = AQ.fact_keys(rec)
        got = [base.get((rec["id"], k)) for k in keys]
        known[rec["id"]] = None if None in got else int(all(got))
    grouped = defaultdict(dict)
    for r in rows:
        if is_in_context(r):
            grouped[(r["record_id"], r["base_key"])][r.get("level") or "bridge"] = r
    tally, items = defaultdict(int), []
    levels = {lv: {"asked": 0, "pass": 0} for lv in AQ.HINT_LEVELS}
    for (rid, key), by_level in grouped.items():
        rec = recs[rid]
        e = rec["edit"]
        original = e.get("original") or e.get("statement")
        # rules (axioms given in words) are not beliefs a check can show held
        held = []
        for r in by_level.values():
            for f in r["context_facts"]:
                if f in r.get("context_rules", []):
                    continue
                h = known[rid] if f == original else facts.get((rid, f))
                if h not in held or h is None:
                    held.append(h)
        scores = {lv: r.get("score") for lv, r in by_level.items()}
        for lv, sc in scores.items():
            if sc is not None:
                levels[lv]["asked"] += 1
                levels[lv]["pass"] += int(sc == 1)
        direct = base.get((rid, key))
        if direct == 1:
            reading = "known"
        elif direct is None or None in held:
            reading = "unclear"
        elif not all(held):
            reading = "taught"
        else:
            reading = AQ.gap_reading(scores) or "unclear"
        for r in by_level.values():
            r["reading"] = reading
        tally[reading] += 1
        items.append({"record_id": rid, "key": key, "direct": direct, "levels": scores, "held": held, "reading": reading})
    return {"tally": dict(tally), "reading": IN_CONTEXT_READING, "levels": levels, "items": items}


def row_score(row, label):
    """Pass/fail for one row. Checks, derived and locality queries pass on the
    answer they expect (scored like a replace query's original); insert's own
    questions pass when the model does not already give the new answer."""
    if is_check(row) or row.get("rule", "original") == "original":
        return J.score("audit", "replace", label)
    return J.score("audit", "insert", label)


def chat_messages(question, instruction=CHAT_INSTRUCTION, shots=CHAT_SHOTS):
    """User/assistant turns for a chat model: `shots` worked examples (SHOTS)
    as earlier turns, then the question; the runner's own
    (sids_requests.chat_messages). The instruction goes in every user turn,
    never a system turn: Mistral-Instruct-v0.1 has no system role."""
    return SR.chat_messages(question, instruction, shots)


def prompt_text(tok, question, chat, instruction=CHAT_INSTRUCTION, shots=CHAT_SHOTS):
    """The text a model is given. Base models, and chat models with the
    default instruction and shots, get exactly the runner's
    SR.render_prompt. A variant renders chat_messages the same way
    (SR.render_chat: no thinking, the template's BOS text dropped when the
    tokenizer adds one itself). Tokenize with special tokens on."""
    if not chat:
        return SR.render_prompt(question, "fewshot")
    if instruction == SR.CHAT_INSTRUCTION and shots == SR.CHAT_SHOTS:
        return SR.render_prompt(question, "chat", tok)
    return SR.render_chat(chat_messages(question, instruction, shots), tok)


# Some tokenizers (OLMo 3) decode the line break between examples away, so a
# base model's answer can run straight into the next "Question:".
BASE_STOPS = ["\n", "Question:"]


def clean(text, chat):
    text = text.strip()
    if not chat:
        for stop in BASE_STOPS:
            text = text.split(stop, 1)[0]
        return text.strip()
    return text.split("\n\n", 1)[0].strip()


# GPT-OSS ships without a chat template: its harmony format, written out.
HARMONY_SYSTEM = ("<|start|>system<|message|>You are ChatGPT, a large language model trained by OpenAI.\n"
                  "Knowledge cutoff: 2024-06\n\nReasoning: low\n\n# Valid channels: analysis, commentary, final. "
                  "Channel must be included for every message.<|end|>")
HARMONY_FINAL = "<|channel|>final<|message|>"


def thinking_prompt(tok, question, spec, instruction=CHAT_INSTRUCTION, shots=CHAT_SHOTS):
    """A thinking model's prompt: the same instruction and worked examples as
    the chat prompt, with reasoning switched on (hybrid templates) or the
    harmony format (gpt-oss). The examples' answers are final answers only."""
    messages = chat_messages(question, instruction, shots)
    if spec.get("thinking") == "harmony":
        text = HARMONY_SYSTEM
        for m in messages:
            if m["role"] == "user":
                text += f"<|start|>user<|message|>{m['content']}<|end|>"
            else:
                text += f"<|start|>assistant{HARMONY_FINAL}{m['content']}<|end|>"
        return text + "<|start|>assistant"
    kw = {"enable_thinking": True} if spec.get("enable_thinking") else {}
    text = tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True, **kw)
    bos = getattr(tok, "bos_token", None)
    if bos and text.startswith(bos) and SR._adds_bos(tok):
        text = text[len(bos):]
    # Hybrid templates (SmolLM3) may answer straight away even with reasoning
    # switched on; opening the think block makes every thinking run reason.
    if not text.rstrip().endswith("<think>"):
        text += "<think>\n"
    return text


def split_thinking(text, spec):
    """(reasoning, answer or None): None while the model is still reasoning."""
    if spec.get("thinking") == "harmony":
        if HARMONY_FINAL in text:
            head, tail = text.split(HARMONY_FINAL, 1)
            return head, tail
        return text, None
    if "</think>" in text:
        head, tail = text.split("</think>", 1)
        return head.replace("<think>", ""), tail
    return text.replace("<think>", ""), None


_BYTE_DECODER = None


def fix_bytes(text):
    """Text some tokenizers (R1-Distill's under transformers 5) return as raw
    byte-level BPE pieces (Ġ for a space, Ċ for a line break): decoded back
    to UTF-8. Characters outside the byte alphabet (special-token text) are
    kept as they are. Text without such pieces is returned unchanged."""
    global _BYTE_DECODER
    if "Ġ" not in text and "Ċ" not in text:
        return text
    if _BYTE_DECODER is None:
        bs = list(range(ord("!"), ord("~") + 1)) + list(range(ord("¡"), ord("¬") + 1)) + list(range(ord("®"), ord("ÿ") + 1))
        cs = bs[:]
        n = 0
        for b in range(256):
            if b not in bs:
                bs.append(b)
                cs.append(256 + n)
                n += 1
        _BYTE_DECODER = {chr(c): b for b, c in zip(bs, cs)}
    out = bytearray()
    for ch in text:
        b = _BYTE_DECODER.get(ch)
        out += bytes([b]) if b is not None else ch.encode("utf-8")
    return out.decode("utf-8", errors="replace")


def strip_specials(text, tok):
    for t in set(tok.all_special_tokens) | {"<|end|>", "<|return|>", "<|im_end|>", "<|endoftext|>"}:
        if t:
            text = text.replace(t, "")
    return text


def generate_thinking(lm, tok, model_key, prompts, batch_size, timings, instruction, shots, budget, engine=None, long_answer_tokens=None):
    """Answers and reasoning of a thinking model (budget forcing: a model
    still reasoning after `budget` tokens has its reasoning closed and writes
    the answer in ANSWER_TOKENS more). With a vLLM `engine` (lm None) the same
    prompts, tokenization and decoding are used; only generation differs."""
    spec = THINKING_MODELS[model_key]
    texts = [thinking_prompt(tok, p, spec, instruction, shots) for p in prompts]
    # Budget forcing: a short wrap-up line before the closing tag (Qwen3's recommended early exit) makes the model
    # answer from what it has worked out instead of being cut off mid-sentence. Harmony (GPT-OSS) closes its own way.
    close = ("<|end|><|start|>assistant" + HARMONY_FINAL if spec.get("thinking") == "harmony"
             else "\n\nConsidering the limited time, I have to give the answer based on my thinking so far.\n</think>\n\n")

    harmony = spec.get("thinking") == "harmony"

    def run(batch_texts, max_new):
        # Think-tag models: decode with special tokens skipped (</think> is an
        # ordinary token in every template we use; some tokenizers, R1-Distill's,
        # return raw byte pieces otherwise). Harmony needs its channel tokens.
        if engine is not None:
            ids = [tok(t, add_special_tokens=not harmony)["input_ids"] for t in batch_texts]
            new, n = engine.generate(ids, max_new)
            decoded = [tok.decode(x, skip_special_tokens=False) for x in new]
        else:
            import torch
            enc = tok(batch_texts, return_tensors="pt", padding=True, add_special_tokens=not harmony).to("cuda")
            with torch.no_grad():
                gen = lm.generate(**enc, max_new_tokens=max_new, do_sample=False, pad_token_id=tok.pad_token_id)
            tail = gen[:, enc["input_ids"].shape[1]:]
            decoded, n = tok.batch_decode(tail, skip_special_tokens=False), int((tail != tok.pad_token_id).sum())
        return [t if harmony else strip_specials(fix_bytes(t), tok) for t in decoded], n

    if engine is not None:
        batch_size = max(len(texts), 1)   # vLLM schedules everything itself

    order = sorted(range(len(texts)), key=lambda i: -len(texts[i]))
    raw, new_tokens = [None] * len(texts), 0
    for start in range(0, len(order), batch_size):
        idx = order[start:start + batch_size]
        outs, n = run([texts[i] for i in idx], budget)
        new_tokens += n
        for i, o in zip(idx, outs):
            raw[i] = o
    answers, reasoning, forced = [None] * len(texts), [None] * len(texts), []
    for i, o in enumerate(raw):
        head, tail = split_thinking(o, spec)
        reasoning[i] = strip_specials(head.replace("<|channel|>analysis<|message|>", "").replace("<|start|>assistant", ""), tok).strip()
        if tail is None:
            forced.append(i)
        else:
            answers[i] = tail
    for start in range(0, len(forced), batch_size):
        idx = forced[start:start + batch_size]
        outs, n = run([texts[i] + raw[i] + close for i in idx], long_answer_tokens or ANSWER_TOKENS)
        new_tokens += n
        for i, o in zip(idx, outs):
            answers[i] = o
    for i, a in enumerate(answers):
        a = strip_specials(a or "", tok)
        answers[i] = a.strip() if long_answer_tokens else a.strip().split("\n\n", 1)[0].strip()
    timings["generated_tokens"] = new_tokens
    timings["think_budget"] = budget
    timings["think_forced"] = len(forced)
    forced_ids = set(forced)
    return answers, [{"reasoning": r, "forced": i in forced_ids} for i, r in enumerate(reasoning)]


def load_tokenizer(model_key):
    """The model's tokenizer, as both backends use it."""
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(MODEL_PATHS[model_key], padding_side="left")
    if REGISTRY.get(model_key, {}).get("tokenizer_file"):
        # transformers 5 loads R1-Distill-Llama's byte-level tokenizer as a
        # SentencePiece LlamaTokenizer, which drops spaces and non-Latin text;
        # its tokenizer.json, loaded directly, round-trips correctly.
        from transformers import PreTrainedTokenizerFast
        fast = PreTrainedTokenizerFast(tokenizer_file=os.path.join(MODEL_PATHS[model_key], "tokenizer.json"),
                                       bos_token=tok.bos_token, eos_token=tok.eos_token, pad_token=tok.pad_token or tok.eos_token,
                                       padding_side="left")
        fast.chat_template = tok.chat_template
        tok = fast
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    return tok


def generate_all_vllm(model_key, prompts, max_new_tokens, timings, instruction=CHAT_INSTRUCTION,
                      shots=CHAT_SHOTS, think_budget=THINK_BUDGET):
    """generate_all with vLLM (vllm_backend.py): the same prompt text,
    tokenization, decoding and cleaning; only the decoding loop differs."""
    import vllm_backend as VB
    chat = model_key in CHAT_MODELS
    began = time.time()
    tok = load_tokenizer(model_key)
    if model_key in THINKING_MODELS:
        spec = THINKING_MODELS[model_key]
        harmony = spec.get("thinking") == "harmony"
        sample = [tok(thinking_prompt(tok, p, spec, instruction, shots), add_special_tokens=not harmony)["input_ids"]
                  for p in prompts]
        engine = VB.Engine(MODEL_PATHS[model_key], tok, max_model_len=VB.max_len_for(sample, think_budget + ANSWER_TOKENS + 64))
        timings["model_load_s"] = round(time.time() - began, 1)
        began = time.time()
        out, thoughts = generate_thinking(None, tok, model_key, prompts, 0, timings, instruction, shots, think_budget,
                                          engine=engine)
        timings["generate_s"] = round(time.time() - began, 1)
    else:
        texts = [prompt_text(tok, p, chat, instruction, shots) for p in prompts]
        ids = [tok(t)["input_ids"] for t in texts]   # special tokens on, as the transformers path tokenizes
        engine = VB.Engine(MODEL_PATHS[model_key], tok, max_model_len=VB.max_len_for(ids, max_new_tokens))
        timings["model_load_s"] = round(time.time() - began, 1)
        began = time.time()
        new, n = engine.generate(ids, max_new_tokens)
        # Base models: transformers stops at BASE_STOPS; here the answer runs on and clean() cuts it at the
        # same place, so the text is the same.
        out = [clean(tok.decode(x, skip_special_tokens=True), chat) for x in new]
        thoughts = None
        timings["generate_s"] = round(time.time() - began, 1)
        timings["generated_tokens"] = n
    began = time.time()
    engine.shutdown()
    timings["unload_s"] = round(time.time() - began, 1)
    timings["backend"] = "vllm"
    return out, thoughts


def generate_all(model_key, prompts, batch_size, max_new_tokens, timings, instruction=CHAT_INSTRUCTION,
                 shots=CHAT_SHOTS, think_budget=THINK_BUDGET, backend="hf"):
    """Answers, and for a thinking model also its reasoning per prompt (else None)."""
    if backend == "vllm" and REGISTRY.get(model_key, {}).get("audit_backend") == "hf":
        # models.json pins a model to transformers when vLLM does not reproduce it faithfully.
        print(f"{model_key}: transformers backend ({REGISTRY[model_key].get('audit_backend_why', 'models.json')})", flush=True)
        backend = "hf"
    timings["backend"] = backend
    if backend == "vllm":
        return generate_all_vllm(model_key, prompts, max_new_tokens, timings, instruction, shots, think_budget)
    import torch
    from transformers import AutoModelForCausalLM
    chat = model_key in CHAT_MODELS
    began = time.time()
    tok = load_tokenizer(model_key)
    lm = AutoModelForCausalLM.from_pretrained(MODEL_PATHS[model_key], dtype=torch.bfloat16).to("cuda").eval()
    torch.cuda.synchronize()
    timings["model_load_s"] = round(time.time() - began, 1)
    began = time.time()
    if model_key in THINKING_MODELS:
        out, thoughts = generate_thinking(lm, tok, model_key, prompts, batch_size, timings, instruction, shots, think_budget)
        torch.cuda.synchronize()
        timings["generate_s"] = round(time.time() - began, 1)
        del lm
        gc.collect()
        torch.cuda.empty_cache()
        return out, thoughts
    texts = [prompt_text(tok, p, chat, instruction, shots) for p in prompts]
    # Longest prompts first so each batch pads little.
    order = sorted(range(len(texts)), key=lambda i: -len(texts[i]))
    out, new_tokens = [None] * len(texts), 0
    for start in range(0, len(order), batch_size):
        idx = order[start:start + batch_size]
        # Special tokens on, as the runner tokenizes (prompt_text drops a
        # chat template's own BOS text when the tokenizer adds one).
        enc = tok([texts[i] for i in idx], return_tensors="pt", padding=True).to("cuda")
        with torch.no_grad():
            gen = lm.generate(**enc, max_new_tokens=max_new_tokens, do_sample=False,
                              pad_token_id=tok.pad_token_id,
                              stop_strings=None if chat else BASE_STOPS, tokenizer=tok)
        tail = gen[:, enc["input_ids"].shape[1]:]
        new_tokens += int((tail != tok.pad_token_id).sum())
        for i, text in zip(idx, tok.batch_decode(tail, skip_special_tokens=True)):
            out[i] = clean(text, chat)
    torch.cuda.synchronize()
    timings["generate_s"] = round(time.time() - began, 1)
    timings["generated_tokens"] = new_tokens
    began = time.time()
    del lm
    gc.collect()
    torch.cuda.empty_cache()
    timings["unload_s"] = round(time.time() - began, 1)
    return out, None


FORMAT_QUERIES = ("direct", "paraphrase")


def answer_format(rows):
    """How tersely the model answers: over direct and paraphrase queries, the
    median number of words in the response, and how many responses run longer
    than the expected answer + 2 words ("wrapped": the answer put in a
    sentence or explained)."""
    lengths, wrapped = [], 0
    for r in rows:
        if r["query_type"] not in FORMAT_QUERIES or r.get("response") is None:
            continue
        gold = r.get("original_answer") or r.get("new_answer") or ""
        words = len(r["response"].split())
        lengths.append(words)
        wrapped += words > len(str(gold).split()) + 2
    if not lengths:
        return {"queries": 0, "median_words": None, "wrapped": 0, "wrapped_share": None}
    lengths.sort()
    mid = len(lengths) // 2
    median = lengths[mid] if len(lengths) % 2 else (lengths[mid - 1] + lengths[mid]) / 2
    return {"queries": len(lengths), "median_words": median, "wrapped": wrapped,
            "wrapped_share": round(wrapped / len(lengths), 4)}


def summarise(rows, records):
    def tally(rs):
        scored = [r["score"] for r in rs if r["score"] is not None]
        return {"pass": sum(scored), "scored": len(scored), "unclear": sum(r["label"] == "UNCLEAR" for r in rs)}

    # The dataset's own queries; locality is tallied apart (and by query_type).
    judged = [r for r in rows if r["judged"] and not is_check(r) and not is_locality(r) and not is_in_context(r)
              and not is_contextual(r)]
    locality = [r for r in rows if r["judged"] and is_locality(r)]
    by = defaultdict(lambda: defaultdict(list))
    for r in judged + locality:
        for key in ("query_type", "topic", "box", "edit_operation", "language"):
            by[key][r[key]].append(r)
        by["fixture"][str(r["fixture"]).lower()].append(r)
    # The context control is shown beside the query types only: it is in none of
    # the other splits, so those still add up to the query tally.
    by["query_type"]["contextual"] += [r for r in rows if r["judged"] and is_contextual(r)]
    if not by["query_type"]["contextual"]:
        del by["query_type"]["contextual"]
    facts = []
    for rec in records:
        # Known: direct and paraphrase both pass. An RBox fact (a relation's
        # property, no paraphrase) is known when the direct question and both
        # instance questions (derived, English) pass.
        if rec["box"] == "rbox" and "paraphrase" not in rec["queries"]:
            keys = ("direct", "derived")
        else:
            keys = ("direct", "paraphrase")
        scores = [r["score"] for r in judged if r["record_id"] == rec["id"] and r["query_type"] in keys]
        need = 1 + len(rec["queries"].get("derived", [])) if keys[1] == "derived" else 2
        known = None if None in scores or len(scores) < need else int(all(scores))
        facts.append({"record_id": rec["id"], "topic": rec["topic"], "box": rec["box"],
                      "edit_operation": rec["edit_operation"], "fixture": bool(rec["edit"].get("fixture")),
                      "fictional": is_fictional(rec), "known": known,
                      "queries_passed": sum(r["score"] or 0 for r in judged if r["record_id"] == rec["id"]),
                      "queries_scored": sum(r["score"] is not None for r in judged if r["record_id"] == rec["id"])})
    real = [f for f in facts if not f["fixture"] and not f["fictional"]]
    return {
        "facts_known": sum(f["known"] == 1 for f in real),
        "facts_total": len(real),
        "facts_unclear": sum(f["known"] is None for f in real),
        "fixtures": sum(f["fixture"] for f in facts),
        "fictional": sum(f["fictional"] for f in facts),
        "queries": tally([r for r in judged if not r["fixture"]]),
        "locality": tally([r for r in locality if not r["fixture"]]),
        "by": {k: {v: tally(rs) for v, rs in sorted(groups.items())} for k, groups in by.items()},
        "facts": facts,
    }


def retry_unclear(args, records, out_dir):
    """Retry only unclear judgments from the matching run, preserving its answers."""
    import re
    source = re.sub(r"_x[0-9a-f]+$", "", args.run_name)
    if source == args.run_name or os.path.basename(source) != source:
        raise ValueError("Use dashboard --extra=--retry_unclear to create a separate run")
    parent = os.path.join(args.out_root, "runs", source)
    with open(os.path.join(parent, "summary.json")) as f:
        summary = json.load(f)
    with open(os.path.join(parent, "responses.jsonl")) as f:
        rows = [json.loads(line) for line in f]
    if (summary["model"], summary["judge"], summary["rubric"], summary["judge_backend"]) != (
            args.model, J.JUDGE_MODEL, J.RUBRIC_VERSION, args.backend):
        raise ValueError("Retry requires the original model, judge, rubric and backend")

    order = {f["record_id"]: idx for idx, f in enumerate(summary["facts"])}
    records = sorted(records, key=lambda r: order[r["id"]])

    def aggregates():
        return dict(**summarise(rows, records), in_context=summarise_in_context(rows, records),
                    contextual=summarise_contextual(rows))

    if any(summary[k] != v for k, v in aggregates().items()):
        raise ValueError("The original summary could not be reproduced. Supply the original records.")
    todo = [r for r in rows if r["judged"] and r["label"] == "UNCLEAR"]
    if not todo or any(is_check(r) for r in todo):
        raise ValueError("Expected unclear question judgments only")
    start = time.monotonic()
    judge = (J.VLLMJudge(JUDGE_PATH) if args.backend == "vllm"
             else J.LocalJudge(JUDGE_PATH, batch_size=args.judge_batch_size))
    loaded = time.monotonic()
    verdicts = judge.label_answers([(r, r["response"]) for r in todo], salt=args.model)
    if len(verdicts) != len(todo):
        raise ValueError("Missing retry verdicts")
    for row, verdict in zip(todo, verdicts):
        row["previous_judgment"] = {k: row[k] for k in ("label", "score", "reason")}
        if verdict.get("reason") == "unparseable judge reply":
            # Avoid invalid JSON escapes when the explanation quotes a path.
            messages, sides, values = J.answer_prompt(row, row["response"], args.model)
            messages[0]["content"] = re.sub(
                r"Reply with one line of JSON[^\n]*",
                'Reply with one line of JSON containing only the "label" field. Omit the reason.',
                messages[0]["content"])
            for m in messages:
                if m["role"] == "assistant":
                    m["content"] = json.dumps({"label": json.loads(m["content"])["label"]})
            reply, = judge._generate([messages], max_new_tokens=64)
            verdict = J.answer_label(reply, sides, values)
            row["retry_format"] = "label_only"
        row["label"] = verdict["label"]
        row["reason"] = verdict["reason"] or "Judge returned a label only on retry."
        row["score"] = row_score(row, row["label"])
    summary["retry"] = {"source": source, "attempted": len(todo),
                        "unclear": sum(r["score"] is None for r in todo),
                        "judge_load_s": loaded - start, "judge_s": time.monotonic() - loaded}
    summary.update(aggregates())
    print(summary["retry"], flush=True)
    with open(os.path.join(out_dir, "responses.jsonl"), "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(os.path.join(out_dir, "summary.json"), "w") as f:
        json.dump(summary, f, indent=1, ensure_ascii=False)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model", required=True, choices=sorted(MODEL_PATHS))
    p.add_argument("--records", default=DEFAULT_RECORDS)
    p.add_argument("--sid_copper_diagnostic", action="store_true",
                   help="Isolated option-order and wording sensitivity audit for chemistry-07")
    p.add_argument("--sid_open_trial_from", help="Only compare changed open premise/rule wording to this Core dataset SHA, without publishing")
    p.add_argument("--sid_refresh_from_sha256", help="Audit both formats of probes changed since this DL Edit Core snapshot")
    p.add_argument("--sid_locality_pairs", help="Only audit these comma-separated pair.near or pair.far controls")
    p.add_argument("--sid_reasoning_regrade", help="Reuse saved DL Edit Core responses from this run suffix")
    p.add_argument("--sid_grading_sha256", help="Pin the sibling grading.json for DL Edit Core")
    p.add_argument("--sid_reasoning_sha256", help="Audit the pinned DL Edit Core MCQ and open export in --records")
    p.add_argument("--split", default="all", choices=("all", "main", "dev"),
                   help="main or dev only: audit that split's records (overrides --records); the dashboard "
                        "names such a run <model>_<split>, so it never overwrites the model's full run")
    p.add_argument("--topics", default="", help="comma-separated topics to audit (empty: all)")
    p.add_argument("--boxes", default="", help="comma-separated boxes to audit: abox, tbox, rbox (empty: all)")
    p.add_argument("--operations", default="",
                   help="comma-separated edit operations to audit: replace (revision), delete (contraction), "
                        "insert (expansion) (empty: all)")
    p.add_argument("--variants", type=int, default=0, choices=(0, 1),
                   help="1: also ask every question's modality variants (choice, yes/no), each with the same "
                        "hint levels as its question; 0: the questions in their own modality only")
    p.add_argument("--expansion_baselines", action="store_true",
                   help="Collect unscored expansion responses in expansion_baselines.jsonl")
    p.add_argument("--retry_unclear", action="store_true",
                   help="retry unclear verdicts on saved answers using the matching unsuffixed audit")
    p.add_argument("--only_types", default="",
                   help="comma-separated query types to ask (e.g. related); their checks and in-context "
                        "questions come along. Empty: everything. A partial run is merged into a full one by hand.")
    p.add_argument("--batch_size", type=int, default=32)
    p.add_argument("--max_new_tokens", type=int, default=64)
    p.add_argument("--judge_batch_size", type=int, default=32)
    p.add_argument("--instruction", default=CHAT_INSTRUCTION,
                   help="chat models: the instruction put before each question, in the user turn; a preset name "
                        f"({', '.join(INSTRUCTIONS)}) or literal text (default: short)")
    p.add_argument("--chat_shots", type=int, default=CHAT_SHOTS, choices=range(len(SHOTS) + 1),
                   help=f"chat models: worked examples ({', '.join(a for _, a in SHOTS)}) given as earlier "
                        "user/assistant turns")
    p.add_argument("--think_budget", type=int, default=THINK_BUDGET,
                   help="thinking models: new tokens to reason in before the reasoning is closed for them")
    p.add_argument("--backend", default="hf", choices=("hf", "vllm"),
                   help="generation for the audited model and the judge: transformers' generate (hf) or vLLM "
                        "(vllm; run with venvs/vllm_venv). Same prompts, tokenization and decoding either way.")
    p.add_argument("--run_name", required=True)
    p.add_argument("--out_root", default=DEFAULT_OUT_ROOT)
    launch_guard.add_argument(p)
    args = p.parse_args()
    launch_guard.require_dashboard(args.out_root, args.untracked, "model_audit")
    out_dir = os.path.join(args.out_root, "runs", args.run_name)
    os.makedirs(out_dir, exist_ok=True)
    if (args.sid_reasoning_regrade or args.sid_grading_sha256 or args.sid_locality_pairs
            or args.sid_copper_diagnostic or args.sid_refresh_from_sha256 or args.sid_open_trial_from) and not args.sid_reasoning_sha256:
        p.error("DL Edit Core grading requires --sid_reasoning_sha256")
    if args.sid_reasoning_sha256:
        from reasoning_audit import run
        return run(args, out_dir, generate_all, resolve_instruction(args.instruction), JUDGE_PATH, DEFAULT_OUT_ROOT)

    t0 = time.time()
    timings = {}
    topics = {t.strip() for t in args.topics.split(",") if t.strip()}
    if args.split != "all":
        args.records = os.path.join(PROJECT_ROOT, "datasets", "SidsDataset", "records" if args.split == "main" else "dev")
    records = load_records(args.records, topics)
    boxes = {b.strip() for b in args.boxes.split(",") if b.strip()}
    operations = {o.strip() for o in args.operations.split(",") if o.strip()}
    records = [r for r in records if (not boxes or r.get("box") in boxes)
               and (not operations or r.get("edit_operation") in operations)]
    if args.retry_unclear:
        return retry_unclear(args, records, out_dir)
    rows = query_rows(records, bool(args.variants))
    relations, _ = SID.load_relations()
    relation_checks = SID.load_relation_checks(os.path.join(os.path.dirname(os.path.abspath(args.records.split(",")[0].strip())),
                                                            "relation_checks.json"))
    checks = check_rows(records, relation_checks, relations)
    context = in_context_rows(records, bool(args.variants))
    if args.only_types:
        keep = {t.strip() for t in args.only_types.split(",") if t.strip()}
        rows = [r for r in rows if r["query_type"] in keep]
        # The fact checks the kept questions rest on (their unstated bridges).
        needed = set()
        for rec in records:
            for k in keep:
                for q in rec["queries"].get(k) or []:
                    if isinstance(q, dict):
                        needed |= {(rec["id"], f) for f in SID.unstated_facts(q, rec)}
        checks = [c for c in checks if c["query_type"] == "check_relation" or (c["record_id"], c.get("fact")) in needed]
        context = [c for c in context if c["base_key"].split("[")[0] in keep]
    rows += checks + context
    observations = expansion_baselines(records, bool(args.variants)) if args.expansion_baselines else []
    if args.only_types:
        observations = [r for r in observations if r["query_type"] in keep]
    if observations:
        print(f"{len(observations)} additional unscored expansion prompts", flush=True)
    generation_rows = rows + observations
    print(f"{len(records)} records, {len(rows) - len(checks) - len(context)} queries (locality included), "
          f"{len(checks)} checks, {len(context)} in-context questions", flush=True)

    instruction = resolve_instruction(args.instruction)
    # A model whose authors advise against worked examples (models.json "chat_shots") gets that many.
    if REGISTRY.get(args.model, {}).get("chat_shots") is not None and args.chat_shots == CHAT_SHOTS:
        args.chat_shots = REGISTRY[args.model]["chat_shots"]
    responses, thoughts = generate_all(args.model, [r["prompt"] for r in generation_rows], args.batch_size, args.max_new_tokens,
                                       timings, instruction, args.chat_shots, args.think_budget, args.backend)
    for r, resp in zip(generation_rows, responses, strict=True):
        r["response"] = resp
    if thoughts:
        # The reasoning itself goes to reasoning.jsonl.gz (one line per row, same order); rows keep its length.
        import gzip
        with gzip.open(os.path.join(out_dir, "reasoning.jsonl.gz"), "wt") as f:
            for r, t in zip(generation_rows, thoughts, strict=True):
                r["reasoning_chars"], r["think_forced"] = len(t["reasoning"]), t["forced"]
                f.write(json.dumps({"record_id": r.get("record_id"), "query_key": r.get("query_key"),
                                    "query_type": r.get("query_type"), **t}, ensure_ascii=False) + "\n")
    if observations:
        with open(os.path.join(out_dir, "expansion_baselines.jsonl"), "w") as f:
            for r in observations:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"generated: {timings}", flush=True)

    began = time.time()
    # The judge (Qwen3-4B-Instruct) runs faithfully in vLLM whatever the audited model used.
    judge = (J.VLLMJudge(JUDGE_PATH) if args.backend == "vllm"
             else J.LocalJudge(JUDGE_PATH, batch_size=args.judge_batch_size))
    timings["judge_load_s"] = round(time.time() - began, 1)
    began = time.time()
    todo = [r for r in rows if r["judged"]]
    for r, v in zip(todo, judge.label_answers([(r, r["response"]) for r in todo], salt=args.model), strict=True):
        r["label"], r["reason"] = v["label"], v["reason"]
        r["score"] = row_score(r, v["label"])
    for r in rows:
        r.setdefault("label", None), r.setdefault("reason", None), r.setdefault("score", None)
    timings["judge_s"] = round(time.time() - began, 1)
    began = time.time()
    judge_check = J.self_check(judge)
    timings["judge_check_s"] = round(time.time() - began, 1)
    print(f"judge check: {judge_check['agree']}/{judge_check['total']} agree", flush=True)
    timings["total_s"] = round(time.time() - t0, 1)

    with open(os.path.join(out_dir, "responses.jsonl"), "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    info = REGISTRY.get(args.model, {})
    summary = {"model": args.model, "family": info.get("family"), "variant": info.get("variant"), "params_b": info.get("params_b"),
               "thinking": info.get("thinking"), "topics": sorted(topics), "chat": args.model in CHAT_MODELS,
               "instruction": instruction if args.model in CHAT_MODELS else None,
               "chat_shots": args.chat_shots if args.model in CHAT_MODELS else 0,
               # the worked examples the model saw, so a later change to them shows
               "examples": [list(x) for x in (SHOTS[:args.chat_shots] if args.model in CHAT_MODELS else SHOTS)],
               "judge": J.JUDGE_MODEL, "backend": timings.get("backend", args.backend), "judge_backend": args.backend,
               "split": args.split,
               "rubric": J.RUBRIC_VERSION, "judge_check": judge_check, "records": len(records),
               "queries_total": sum(not is_check(r) and not is_locality(r) and not is_in_context(r)
                                    and not is_contextual(r) for r in rows),
               "queries_judged": sum(not is_check(r) and not is_locality(r) and not is_in_context(r)
                                     and not is_contextual(r) for r in todo),
               "expansion_baselines": len(observations),
               "expansion_plain": sum(r["level"] == "plain" for r in observations),
               "contextual_asked": sum(map(is_contextual, rows)),
               "in_context_asked": sum(map(is_in_context, rows)),
               "locality_asked": sum(map(is_locality, rows)), "checks_asked": sum(map(is_check, rows)), "timings": timings, **summarise(rows, records),
               "answer_format": answer_format(rows), "checks": summarise_checks(rows, records, relations),
               "in_context": summarise_in_context(rows, records), "contextual": summarise_contextual(rows)}
    with open(os.path.join(out_dir, "summary.json"), "w") as f:
        json.dump(summary, f, indent=1, ensure_ascii=False)
    print(f"known {summary['facts_known']}/{summary['facts_total']} facts; "
          f"queries {summary['queries']['pass']}/{summary['queries']['scored']}; timings {timings}", flush=True)


if __name__ == "__main__":
    main()
