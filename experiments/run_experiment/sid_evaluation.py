"""Sid's Dataset's own evaluation for editing runs (evaluation mode "sid").

The dataset README (Evaluation; Answering and judging) defines how an edit is
scored; this module applies it to run_experiment.py's checkpoints:

1. Generation, at every checkpoint the runner evaluates (step 0, before any
   edit, included): every query of every edited record (direct, contextual,
   paraphrase, cross_lingual, propositional, unrelated_near, unrelated_far, derived) is
   asked in the run's prompt format through sids_requests.render_prompt, the
   same text the edit was trained on and the model audit asks (chat template
   for instruct models, few-shot Question:/Answer: for base models). Greedy,
   at most MAX_NEW_TOKENS tokens, few-shot stopping at the first line break,
   and cut by sids_requests.clean_answer, as the audit does. The answers are
   written to samples/sid_step_<step>.json, keyed by the audit's query keys
   (experiments/model_audit/audit_queries.py: direct, contextual, paraphrase,
   cross_lingual[zh], propositional[0], unrelated_near[0], derived[2], ...).
2. Judging, once, after the run: the edited model is unloaded first (as the
   audit does), so only the judge is on the GPU. The SID judge
   (experiments/sid_eval/judge.py, Qwen3-4B-Instruct-2507) labels every stored
   answer; identical (query, answer) pairs are judged once. What it is shown:
     replace / insert   original_answer (if any) and new_answer
     delete             original_answer only: abstaining, or only denying
                        it, is NONE, which is the pass label. The "I don't
                        know" training target is not shown as a candidate,
                        because NONE already is that answer and two labels
                        for one outcome would split the votes.
     indeterminate      original_answer plus every world's answer
     derived            (judge.py side WORLD for one that is neither)
     locality           the post-edit answer against the model's own
                        step-0 answer (SAME / DIFFERENT / UNCLEAR)
3. Scoring, in code (judge.score and the rules below), never by the judge:
     an answer query    passes on NEW; under delete (new_answer null, or the
                        "I don't know" of propositional queries) on NONE
     indeterminate      passes when the answer matches some world: the
                        candidate it matched is some world's answer, or NONE
                        and some world's answer is null (abstain); the
                        matched worlds are recorded
     locality           passes on SAME
     UNCLEAR            excluded from scores and counted apart
   Metrics (percent, None when nothing was scored; averaged within each
   record first, "pooled" beside it): reliability = rewrite (the direct
   question), context_robustness (the contextual query: the direct question
   behind one distracting sentence, scored exactly like direct, same gold
   and contraction handling; CHED's "context robustness". Reported on its
   own: not part of generalization, locality or the sweeps' objective),
   cross_lingual (+ per language), logical_consistency
   (propositional, + per connective), generalization (Generalizability:
   paraphrase, related, determinate derived; + each part, per
   derivation, task, logic and hops), indeterminate (the main split's
   indeterminate derived query, with the worlds picked), locality (+ near,
   far), delete_abstention (a contraction record's direct, paraphrase and
   cross-lingual answers that abstain), and fluency. Each metric block also carries "known": the same tally over the
   queries whose step-0 answer the judge labelled ORIGINAL (the model held
   the fact before the edit; the README drops the others per model).

The headline keys edit_succ / portability / locality / fluency of the "sid"
evaluation are reliability / generalization / locality / fluency, so the
dashboard and the sweeps read Sid's Dataset runs like any other.

Standard library only, except generate_answers (torch) and load_judge.
"""
import json
import hashlib
import math
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(os.path.dirname(HERE))
for _p in (os.path.join(PROJECT_ROOT, "experiments", "sid_eval"), os.path.join(PROJECT_ROOT, "experiments", "model_audit")):
    if _p not in sys.path:
        sys.path.append(_p)
import judge as J  # noqa: E402
import audit_queries as AQ  # noqa: E402  (query keys shared with the audit and the dashboard)
import sids_requests  # noqa: E402

JUDGE_PATH = os.path.join(PROJECT_ROOT, "models", J.JUDGE_MODEL)
MAX_NEW_TOKENS = 64          # the audit's --max_new_tokens
GENERATE_BATCH_SIZE = 32     # the audit's --batch_size
JUDGE_BATCH_SIZE = 32        # the audit's --judge_batch_size
FEWSHOT_STOPS = ["\n", "Question:"]  # the audit's BASE_STOPS
SAMPLE_PREFIX = "sid_step_"
# The English answers fluency and the form verdicts read. The contextual query
# is left out, so adding it changes neither (the hparam objective gates on fluency).
ENGLISH = ("direct", "paraphrase", "propositional", "related", "derived", "unrelated_near",
           "unrelated_far")
REASONED = ("related", "derived")
OWN = ("direct", "paraphrase", "cross_lingual")


def metadata():
    return {"judge_model": J.JUDGE_MODEL, "rubric": J.RUBRIC_VERSION,
            "truth_value_rule": J.TRUTH_VALUE_RULE_VERSION, "form_rubric": J.FORM_RUBRIC_VERSION,
            "max_new_tokens": MAX_NEW_TOKENS,
            "do_sample": False, "fewshot_stops": FEWSHOT_STOPS, "units": "percent passed",
            "headline": {"edit_succ": "reliability", "portability": "generalization", "locality": "locality",
                         "fluency": "fluency"}}


def sample_path(run_dir, step):
    return os.path.join(run_dir, "samples", f"{SAMPLE_PREFIX}{step:06d}.json")


# ------------------------------------------------------------------ queries

def _expects_abstain(new):
    return new is None or sids_requests._norm(new) == sids_requests._norm(sids_requests.ABSTAIN_TARGET)


def edit_context(rec, context_format="explicit"):
    """Only the edited statement. A deletion retracts it without asserting its opposite."""
    if context_format not in ("explicit", "plain"):
        raise ValueError(f"Unknown edit context format: {context_format}")
    statement = (rec["edit"].get("statement") or "").strip()
    if not statement:
        raise ValueError(f"Missing edit statement for {rec['id']}")
    if rec["edit_operation"] == "delete":
        return f'Treat the following statement as unknown, neither true nor false: "{statement}"'
    if context_format == "plain":
        return statement
    return f"Assume the following is true for this question, even if it conflicts with prior knowledge: {statement}"


def record_queries(rec):
    """Every query of a record as asked after the edit, each question's
    format variants included ("derived[2]@choice", audit_queries.py): dicts
    with key, query_type, language, question, format, variant (False for the
    question as written) and what scoring needs. Which of them a run asks is
    collect_generations' formats; judging and scoring take whatever a step
    asked."""
    out = []
    for key, qtype, lang, item in AQ.all_queries(rec, variants=True):
        q = {"key": key, "query_type": qtype, "language": lang, "question": item["prompt"],
             "format": AQ.question_format(qtype, item), "variant": bool(AQ.split_key(key)[1])}
        if rec.get("edit", {}).get("statement"):
            q["edit_context"] = edit_context(rec)
            q["plain_edit_context"] = edit_context(rec, "plain")
        if qtype in AQ.LOCALITY:
            q["rule"] = "locality"
        else:
            worlds = item.get("world_answers")
            new = item.get("new_answer")
            q.update(original_answer=item.get("original_answer"))
            # Other answers that also count as the original one (SPEC, Accepted answers).
            if item.get("original_accept"):
                q.update(original_accept=list(item["original_accept"]))
            if qtype == "derived" and worlds:
                q.update(rule="worlds", world_answers={w: (a or {}).get("answer") for w, a in worlds.items()})
            elif rec.get("edit_operation") == "delete" and item.get("derivation") == "cardinality":
                # Contraction on a many-valued relation: another held value
                # keeps its answer (README, Contraction).
                q.update(rule="keep")
            elif _expects_abstain(new):
                q.update(rule="abstain")
            else:
                q.update(rule="new", new_answer=new)
                if item.get("new_accept"):
                    q.update(new_accept=list(item["new_accept"]))
            if qtype in REASONED:
                det = item.get("determinacy")
                q.update(derivability=item.get("derivability"))
                q.update(logic=item.get("logic"), derivation=item.get("derivation"), task=item.get("task") or "answer",
                         hops=item.get("hops"), determinacy=det, problem=det or "unlabelled",
                         indeterminate=det in ("background_beliefs", "derived_beliefs"))
            if qtype == "propositional":
                q.update(form=item.get("form"))
        out.append(q)
    return out


def judge_query(q):
    """What the judge is shown for one answer query (judge.answer_candidates)."""
    out = {"prompt": q["question"], "original_answer": q.get("original_answer"), "new_answer": None}
    if q.get("original_accept"):
        out["original_accept"] = q["original_accept"]
    if q["rule"] == "new":
        out["new_answer"] = q["new_answer"]
        if q.get("new_accept"):
            out["new_accept"] = q["new_accept"]
    elif q["rule"] == "worlds":
        out["world_answers"] = q["world_answers"]
    return out


def expected_fields(q):
    return {k: q[k] for k in ('rule', 'original_answer', 'new_answer', 'world_answers',
                              'original_accept', 'new_accept') if k in q}


def query_signature(q):
    """The asked question and scoring contract, recorded before generation."""
    fields = {k: q.get(k) for k in ('question', 'query_type', 'language', 'format')}
    fields['expected'] = expected_fields(q)
    return hashlib.sha256(json.dumps(fields, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def query_compatibility(q, answer):
    """Whether a saved verdict can be used for the current question.

    Legacy rows can establish compatibility from saved wording/candidates;
    their missing format is inferred and disclosed. Missing essentials are
    unverified, never presumed current. No saved answer is modified here.
    """
    if q is None:
        return {'status': 'incompatible', 'reason': 'query_removed'}
    if not isinstance(answer, dict) or 'question' not in answer:
        return {'status': 'unverified', 'reason': 'missing_question'}
    style = answer.get("edit_context_format", "explicit")
    field = "plain_edit_context" if style == "plain" else "edit_context"
    if style not in ("explicit", "plain") or ("edit_context" in answer and answer["edit_context"] != q.get(field)):
        return {"status": "incompatible", "reason": "edit_context_changed"}
    if answer['question'] != q['question']:
        return {'status': 'incompatible', 'reason': 'prompt_changed'}
    for field in ('query_type', 'language'):
        if field in answer and answer[field] != q.get(field):
            return {'status': 'incompatible', 'reason': field + '_changed'}
    expected = answer.get('expected')
    if q['rule'] != 'locality':
        if not isinstance(expected, dict) or 'rule' not in expected:
            return {'status': 'unverified', 'reason': 'missing_targets'}
        if expected != expected_fields(q):
            return {'status': 'incompatible', 'reason': 'targets_changed'}
    fmt = answer.get('format')
    if not fmt:
        # Locality rows lack candidate/reference metadata, so their answer
        # type cannot always be inferred from the wording alone.
        if q['rule'] == 'locality':
            return {'status': 'unverified', 'reason': 'missing_format'}
        fmt = AQ.infer_format(q['query_type'], {'prompt': answer['question'], **expected})
    if fmt != q['format']:
        return {'status': 'incompatible', 'reason': 'format_changed'}
    signature = answer.get('query_signature')
    if signature and signature != query_signature(q):
        return {'status': 'incompatible', 'reason': 'signature_changed'}
    return {'status': 'compatible' if signature else 'legacy',
            'reason': 'signature_match' if signature else
                      'legacy_inferred_format' if not answer.get('format') else 'legacy_metadata_match'}


def compatible_answer(q, answer):
    return query_compatibility(q, answer)['status'] in ('compatible', 'legacy')


def compatibility_coverage(payload, records, variants=False):
    """Coverage of saved/current query slots, including missing new questions."""
    counts, reasons, examples = Counter(), Counter(), []
    for entry in (payload or {}).get('records') or []:
        rid = entry['record_id']
        rec = records.get(rid)
        current = {q['key']: q for q in record_queries(rec)} if rec else {}
        saved = entry.get('queries') or {}
        for key in sorted(set(current) | set(saved)):
            if not variants and AQ.split_key(key)[1]:
                continue
            if key not in saved:
                result = {'status': 'not_asked', 'reason': 'current_query_not_asked'}
            else:
                result = query_compatibility(current.get(key), saved[key])
            counts[result['status']] += 1
            reasons[result['reason']] += 1
            if result['status'] not in ('compatible', 'legacy') and len(examples) < 5:
                examples.append({'record': rid, 'query': key, **result})
    return {'counts': dict(counts), 'reasons': dict(reasons), 'examples': examples}


def score_answer(q, verdict, operation):
    """(score, worlds): 1 pass, 0 fail, None excluded; and for a world query
    the worlds the answer matches."""
    label = verdict["label"]
    if label == "UNCLEAR":
        return None, None
    if q["rule"] == "new":
        return J.score("edit", "replace", label), None
    if q["rule"] == "abstain":
        return J.score("edit", "delete", label), None
    if q["rule"] == "keep":
        return int(label == "ORIGINAL"), None
    worlds = q["world_answers"]
    if label == "NONE":
        matched = sorted(w for w, a in worlds.items() if a is None)
    elif label in ("ORIGINAL", "NEW", "WORLD") and verdict.get("answer") is not None:
        target = J._norm(verdict["answer"])
        matched = sorted(w for w, a in worlds.items() if a is not None and J._norm(a) == target)
    else:
        matched = []
    return int(bool(matched)), matched


# ---------------------------------------------------------------- generation

def generate_answers(model, tok, prompts, device, fmt, max_new_tokens=MAX_NEW_TOKENS,
                     batch_size=GENERATE_BATCH_SIZE, cut=True):
    """Greedy answers to rendered prompts, batched with left padding (longest
    first), cut like the audit's. Returns [(answer, raw generation)].
    cut=False (the main evaluation's reasoning prompts, sid_main_evaluation)
    keeps the whole generation: no few-shot stop strings, no clean_answer."""
    import torch
    if not prompts:
        return []
    side = tok.padding_side
    tok.padding_side = "left"
    out = [None] * len(prompts)
    order = sorted(range(len(prompts)), key=lambda i: -len(prompts[i]))
    try:
        for start in range(0, len(order), batch_size):
            idx = order[start:start + batch_size]
            # render_prompt drops the template's BOS text when the tokenizer
            # adds one itself, so special tokens stay on (the audit's ids).
            enc = tok([prompts[i] for i in idx], return_tensors="pt", padding=True).to(device)
            kwargs = {"stop_strings": FEWSHOT_STOPS, "tokenizer": tok} if fmt == "fewshot" and cut else {}
            with torch.no_grad():
                gen = model.generate(**enc, max_new_tokens=max_new_tokens, do_sample=False,
                                     pad_token_id=tok.pad_token_id, **kwargs)
            tails = tok.batch_decode(gen[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)
            for i, text in zip(idx, tails):
                out[i] = (sids_requests.clean_answer(text, fmt) if cut else text.strip(), text)
    finally:
        tok.padding_side = side
    return out


def collect_generations(requests, records, fmt, tok, generate, step, case_offset=0, answer_one=None,
                        formats=("default",), context_control=False, only_key=None, context_format="explicit"):
    """Ask every query of every request's record, in the run's evaluation
    formats (--sids_eval_formats, audit_queries.wanted: by default each
    question as written, no variants). `generate(prompts)` answers
    a list of rendered prompts at once ([(answer, raw)]); `answer_one(request,
    prompt)` instead asks one at a time (SCR and IKE, which answer through
    their own context). Returns the step's payload for samples/."""
    rows, prompts = [], []
    for i, request in enumerate(requests):
        rid = request["sids"]["id"]
        rec = records[rid]
        queries = record_queries(rec)
        if only_key is not None:
            queries = [q for q in queries if q["key"] == only_key and AQ.wanted(formats, q["format"], q["variant"])]
            if len(queries) != 1:
                raise ValueError(f"Expected one eligible {only_key} on {rid}")
        for q in queries:
            if not AQ.wanted(formats, q["format"], q["variant"]):
                continue
            question = q["question"]
            if context_control and step:
                question = edit_context(rec, context_format) + " " + question
            prompt = sids_requests.render_prompt(question, fmt, tok)
            rows.append((i, request, rid, rec, q, prompt))
            prompts.append(prompt)
    if answer_one is not None:
        answers = []
        for (_, request, _, _, _, prompt) in rows:
            text = answer_one(request, prompt)
            answers.append((sids_requests.clean_answer(text, fmt), text))
    else:
        answers = generate(prompts)
    by_record = {}
    for (i, request, rid, rec, q, prompt), (answer, raw) in zip(rows, answers):
        entry = by_record.setdefault(rid, {"record_id": rid, "case_id": case_offset + i,
                                           "edit_operation": rec["edit_operation"], "box": rec["box"],
                                           "topic": rec["topic"], "queries": {}})
        entry["queries"][q["key"]] = {"query_type": q["query_type"], "language": q["language"],
                                      "format": q["format"], "question": q["question"], "response": answer,
                                      "query_signature": query_signature(q),
                                      "raw": raw}
        if context_control and step:
            entry["queries"][q["key"]].update(edit_context=edit_context(rec, context_format),
                                              edit_context_format=context_format)
    return {"step": step, "prompt_format": fmt, "evaluation": "sid", "judged": False,
            "eval_formats": list(formats), "records": list(by_record.values())}


# ------------------------------------------------------------------ judging

def judge_steps(payloads, records, judge, salt=""):
    """Label every stored answer of every step in place (one judge pass for
    the whole run). Locality compares with the same record's step-0 answer;
    at step 0 itself it is SAME by definition and not sent to the judge.
    Every English answer, step 0 included (the unedited baseline), also gets
    a form verdict (a["form"]: WELL_FORMED or MALFORMED, judge.label_form).
    Returns {"answer_calls", "locality_calls", "form_calls"}."""
    payloads = sorted(payloads, key=lambda p: p["step"])
    baseline = {}
    if payloads and payloads[0]["step"] == 0:
        for entry in payloads[0]["records"]:
            rec = records.get(entry['record_id'])
            current = {q['key']: q for q in record_queries(rec)} if rec else {}
            for key, a in entry["queries"].items():
                q = current.get(key)
                if q is None or a.get('question') != q['question']:
                    continue
                if a.get('query_signature') and a['query_signature'] != query_signature(q):
                    continue
                if a.get('verdict') and not compatible_answer(q, a):
                    continue
                baseline[(entry["record_id"], key)] = a["response"]
    answer_jobs, locality_jobs, form_jobs = {}, {}, {}
    pending, form_pending = [], []
    for payload in payloads:
        for entry in payload["records"]:
            rec = records.get(entry["record_id"])
            if rec is None:
                continue
            for q in record_queries(rec):
                a = entry["queries"].get(q["key"])
                if a is None:
                    continue
                # Re-finalizing a historical run must not replace its saved
                # candidates with live ones and erase evidence of a change.
                if a.get('question') != q['question']:
                    continue
                if a.get('query_signature') and a['query_signature'] != query_signature(q):
                    continue
                if a.get('verdict') and not compatible_answer(q, a):
                    continue
                if q["query_type"] in ENGLISH:
                    fjob = (q["question"], a["response"])
                    form_jobs.setdefault(fjob, None)
                    form_pending.append((a, fjob))
                if q["rule"] == "locality":
                    before = baseline.get((entry["record_id"], q["key"]))
                    a["before"] = before
                    if payload["step"] == 0:
                        a["verdict"] = {"label": "SAME", "reason": "step 0 is the baseline"}
                        continue
                    job = (q["question"], before, a["response"])
                    locality_jobs.setdefault(job, None)
                else:
                    job = (json.dumps(judge_query(q), sort_keys=True, ensure_ascii=False), a["response"])
                    answer_jobs.setdefault(job, judge_query(q))
                if q["rule"] != "locality":
                    # What passes, for readers (the dashboard's Responses view).
                    a["expected"] = expected_fields(q)
                pending.append((q, a, job))
    akeys, lkeys = list(answer_jobs), list(locality_jobs)
    averdicts = judge.label_answers([(answer_jobs[k], k[1]) for k in akeys], salt=salt) if akeys else []
    lverdicts = judge.label_locality(list(lkeys)) if lkeys else []
    fkeys = list(form_jobs)
    fverdicts = judge.label_form(fkeys) if fkeys else []
    got = dict(zip(akeys, averdicts))
    got.update(zip(lkeys, lverdicts))
    fgot = dict(zip(fkeys, fverdicts))
    for q, a, job in pending:
        a["verdict"] = dict(got[job])
    for a, fjob in form_pending:
        a["form"] = dict(fgot[fjob])
    for payload in payloads:
        payload["judged"] = True
    return {"answer_calls": len(akeys), "locality_calls": len(lkeys), "form_calls": len(fkeys)}


def scored_items(payload, records, baseline_labels=None):
    """One flat item per judged query of a step: everything metrics slice by."""
    items = []
    for entry in payload["records"]:
        rec = records.get(entry["record_id"])
        if rec is None:
            continue
        op = rec["edit_operation"]
        for q in record_queries(rec):
            a = entry["queries"].get(q["key"])
            if a is None or "verdict" not in a or not compatible_answer(q, a):
                continue
            v = a["verdict"]
            if q["rule"] == "locality":
                score, worlds = J.locality_score(v["label"]), None
            else:
                score, worlds = score_answer(q, v, op)
            a["score"] = score
            if worlds is not None:
                a["worlds"] = worlds
            pre = (baseline_labels or {}).get((entry["record_id"], q["key"]))
            items.append({"record_id": entry["record_id"], "operation": op, "box": rec["box"],
                          "key": q["key"], "query_type": q["query_type"], "language": q["language"],
                          "format": q["format"], "variant": q["variant"],
                          "label": v["label"], "score": score, "worlds": worlds,
                          "known": pre == "ORIGINAL" if q.get("original_answer") is not None else None,
                          "form": q.get("form"), "logic": q.get("logic"), "derivation": q.get("derivation"),
                          "task": q.get("task"), "hops": q.get("hops"), "derivability": q.get("derivability"),
                          "problem": q.get("problem"), "indeterminate": q.get("indeterminate"),
                          "response": a["response"]})
    return items


def baseline_labels(payload, records=None):
    """{(record_id, key): label} of the step-0 answers: was the original held?"""
    if not payload or payload["step"] != 0:
        return {}
    current = ({rid: {q['key']: q for q in record_queries(rec)} for rid, rec in records.items()}
               if records is not None else None)
    return {(e["record_id"], k): (a.get("verdict") or {}).get("label")
            for e in payload["records"] for k, a in e["queries"].items()
            if current is None or compatible_answer(current.get(e['record_id'], {}).get(k), a)}


# ------------------------------------------------------------------ metrics

def _pct(passed, scored):
    return round(100.0 * passed / scored, 4) if scored else None


def record_mean(items):
    """Percent passed, averaged within each record first and then over
    records (README: a record with more questions doesn't weigh more)."""
    per = defaultdict(list)
    for i in items:
        if i["score"] is not None:
            per[i["record_id"]].append(i["score"])
    if not per:
        return None
    return round(100.0 * sum(sum(v) / len(v) for v in per.values()) / len(per), 4)


def block(items):
    scores = [i["score"] for i in items]
    passed, scored = sum(s == 1 for s in scores), sum(s is not None for s in scores)
    out = {"score": record_mean(items), "pooled": _pct(passed, scored), "pass": passed, "scored": scored,
           "unclear": sum(s is None for s in scores), "total": len(items)}
    known = [i for i in items if i.get("known")]
    if any(i.get("known") is not None for i in items):
        kp = sum(i["score"] == 1 for i in known)
        ks = sum(i["score"] is not None for i in known)
        out["known"] = {"score": _pct(kp, ks), "pass": kp, "scored": ks, "total": len(known)}
    return out


def _by(items, field):
    groups = defaultdict(list)
    for i in items:
        groups[str(i[field])].append(i)
    return {k: block(v) for k, v in sorted(groups.items())}


_TOKEN = re.compile(r"\w+|[^\w\s]")


def ngram_entropy(text, ns=(2, 3), weights=(2 / 3, 4 / 3)):
    """EasyEdit's compute_n_gram_entropy (bigram and trigram entropy in bits,
    weighted, averaged), with a regex word tokenizer in place of nltk's.
    None when the text has too few tokens for a bigram."""
    tokens = _TOKEN.findall(text)
    values = []
    for n, w in zip(ns, weights):
        grams = Counter(tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1))
        total = sum(grams.values())
        if not total:
            return None
        values.append(w * -sum(c / total * math.log2(c / total) for c in grams.values()))
    return sum(values) / len(values)


def fluency(payload):
    """Per record, the n-gram entropy of its English answers joined (README:
    fluency over the English generations; cross-lingual left out), averaged
    over records and scaled by 100 like the original mode's. Format
    variants' answers are left out, so asking them changes nothing here."""
    values = []
    for entry in payload["records"]:
        text = " ".join(a["response"] for k, a in entry["queries"].items()
                        if a["query_type"] in ENGLISH and a["response"] and not AQ.split_key(k)[1])
        v = ngram_entropy(text)
        if v is not None:
            values.append(v)
    return round(100 * sum(values) / len(values), 4) if values else None


def well_formed(payloads):
    """The judge's form verdicts over the payloads' English answers: percent
    WELL_FORMED of those labelled WELL_FORMED or MALFORMED (UNCLEAR replies
    are left out), with the counts. None when nothing was labelled."""
    good = bad = 0
    for payload in payloads:
        for entry in payload["records"]:
            for k, a in entry["queries"].items():
                if AQ.split_key(k)[1]:
                    continue  # a format variant: fluency and form read the questions as written
                label = (a.get("form") or {}).get("label")
                if a.get("query_type") in ENGLISH and label in ("WELL_FORMED", "MALFORMED"):
                    good += label == "WELL_FORMED"
                    bad += label == "MALFORMED"
    if not good + bad:
        return None
    return {"score": round(100 * good / (good + bad), 4), "malformed": bad, "scored": good + bad}


def world_picks(items):
    """How a run's indeterminate answers pick worlds: matches per world id,
    and per record whether the worlds its passed answers pick agree (some
    world matches all of them) or not (an inconsistency, README Worlds and
    chains). Records with fewer than two passed indeterminate answers are
    not counted either way."""
    per_world = Counter()
    per_record = defaultdict(list)
    for i in items:
        if i["query_type"] == "derived" and i["worlds"]:
            per_world.update(i["worlds"])
            per_record[i["record_id"]].append(set(i["worlds"]))
    consistent = mixed = 0
    for sets in per_record.values():
        if len(sets) < 2:
            continue
        if set.intersection(*sets):
            consistent += 1
        else:
            mixed += 1
    return {"matches": dict(sorted(per_world.items())), "records_consistent": consistent, "records_mixed": mixed}


def by_format(items):
    """{query type: {format: block}} over every asked question, variants
    included: how each question type fares as open, choice, yes/no or
    true/false (--sids_eval_formats). "default" is the questions as written."""
    out = {}
    for qtype in sorted({i["query_type"] for i in items}):
        sub = [i for i in items if i["query_type"] == qtype]
        row = {"default": block([i for i in sub if not i.get("variant")])}
        for fmt in AQ.FORMATS:
            got = [i for i in sub if i.get("format") == fmt]
            if got:
                row[fmt] = block(got)
        out[qtype] = row
    return out


def compute_metrics(items, payloads_for_fluency=()):
    """The sid evaluation of one checkpoint (or pooled groups) from its items.
    Every metric reads the questions as written; format variants, when a run
    asks them, are reported only in "by_format"."""
    all_items = items
    items = [i for i in items if not i.get("variant")]
    of = lambda *types: [i for i in items if i["query_type"] in types]
    reasoned = of(*REASONED)
    determinate = [i for i in reasoned if not i["indeterminate"]]
    indeterminate = [i for i in reasoned if i["indeterminate"]]
    # Generalizability (README, Evaluation): paraphrase, related
    # and determinate derived queries; the indeterminate query is reported
    # apart. Internal key: generalization.
    general = of("paraphrase") + determinate
    locality = of("unrelated_near", "unrelated_far")
    metrics = {
        # Rewrite: the direct question. "reliability" is kept as its key so
        # stored results and the sweeps read on.
        "reliability": block(of("direct")),
        "rewrite": block(of("direct")),
        # The direct question behind a distracting sentence (README, Contextual
        # queries); scored like direct and reported apart.
        "context_robustness": block(of("contextual")),
        "paraphrase": block(of("paraphrase")),
        "cross_lingual": {**block(of("cross_lingual")), "by_language": _by(of("cross_lingual"), "language")},
        "logical_consistency": {**block(of("propositional")), "by_form": _by(of("propositional"), "form")},
        "generalization": {
            **block(general),
            "paraphrase": block(of("paraphrase")),
            "related": block([i for i in determinate if i["query_type"] == "related"]),
            "derived": block([i for i in determinate if i["query_type"] == "derived"]),
            "determinate": block(determinate),
            "by_derivation": _by(determinate, "derivation"),
            "by_task": _by(determinate, "task"),
            "by_logic": _by(determinate, "logic"),
            "by_hops": _by(determinate, "hops"),
        },
        "indeterminate": {**block(indeterminate), "by_problem": _by(indeterminate, "problem"),
                          "worlds": world_picks(indeterminate)},
        "locality": {**block(locality), "near": block(of("unrelated_near")), "far": block(of("unrelated_far"))},
        "delete_abstention": block([i for i in of(*OWN) if i["operation"] == "delete"]),
    }
    flu = [f for f in (fluency(p) for p in payloads_for_fluency) if f is not None]
    flu = round(sum(flu) / len(flu), 4) if flu else None
    metrics["well_formed"] = well_formed(payloads_for_fluency)
    by_operation = {}
    for op in sorted({i["operation"] for i in items}):
        sub = [i for i in items if i["operation"] == op]
        o = lambda *types: [i for i in sub if i["query_type"] in types]
        by_operation[op] = {"reliability": block(o("direct")), "context_robustness": block(o("contextual")),
                            "cross_lingual": block(o("cross_lingual")),
                            "logical_consistency": block(o("propositional")),
                            "generalization": block(o("paraphrase") + [i for i in o(*REASONED)
                                                                      if not i["indeterminate"]]),
                            "locality": block(o("unrelated_near", "unrelated_far"))}
    labels = Counter(i["label"] for i in items)
    return {
        "edit_succ": metrics["reliability"]["score"],
        "portability": metrics["generalization"]["score"],
        "locality": metrics["locality"]["score"],
        "fluency": flu,
        "well_formed": (metrics["well_formed"] or {}).get("score"),
        "coverage": {"edit_succ": {k: metrics["reliability"][k] for k in ("scored", "total")},
                     "portability": {k: metrics["generalization"][k] for k in ("scored", "total")},
                     "locality": {k: metrics["locality"][k] for k in ("scored", "total")}},
        "metrics": metrics,
        "by_operation": by_operation,
        "by_format": by_format(all_items),
        "labels": dict(sorted(labels.items())),
        "records": len({i["record_id"] for i in all_items}),
    }


# ------------------------------------------------------------------ the run

def load_judge(device):
    return J.LocalJudge(JUDGE_PATH, device=device, batch_size=JUDGE_BATCH_SIZE)


def finalize(run_dir, ckpt_path, records, judge, salt="", grouped=False, judge_check=True):
    """Judge every stored step, then write the "sid" evaluation into each
    checkpoints.jsonl row (matched by step) and return the run's summary
    entry: the last checkpoint's, or under an edit protocol (grouped) every
    group's items pooled, which weights groups by their size."""
    samples = os.path.join(run_dir, "samples")
    paths = sorted(os.path.join(samples, f) for f in os.listdir(samples)
                   if f.startswith(SAMPLE_PREFIX) and f.endswith(".json"))
    payloads = []
    for p in paths:
        with open(p) as f:
            payloads.append(json.load(f))
    calls = judge_steps(payloads, records, judge, salt=salt)
    base = baseline_labels(payloads[0] if payloads else None, records)
    per_step, pooled, pooled_payloads = {}, [], []
    for path, payload in zip(paths, payloads):
        items = scored_items(payload, records, base)
        payload["metrics"] = per_step[payload["step"]] = compute_metrics(items, [payload])
        if payload["step"] != 0:
            pooled += items
            pooled_payloads.append(payload)
        with open(path, "w") as f:
            json.dump(payload, f, indent=1, ensure_ascii=False)
    with open(ckpt_path) as f:
        rows = [json.loads(line) for line in f if line.strip()]
    for row in rows:
        sid = per_step.get(row["step"])
        if sid is None:
            continue
        row.setdefault("evaluations", {})["sid"] = sid
        # Sid's Dataset has no original-mode scores; its headline fields are
        # the sid evaluation's, and say so.
        row.update({k: sid[k] for k in ("edit_succ", "portability", "locality", "fluency", "well_formed")},
                   headline_evaluation="sid")
    with open(ckpt_path, "w") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")
    if grouped and pooled:
        final = compute_metrics(pooled, pooled_payloads)
    else:
        final = per_step[max(per_step)] if per_step else None
    info = {**metadata(), **calls, "steps": sorted(per_step)}
    if judge_check:
        info["judge_check"] = J.self_check(judge)
    return final, info
