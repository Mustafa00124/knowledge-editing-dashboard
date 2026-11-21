"""Which Sid's Dataset queries the model audit asks, each with a stable key
and a short hash of what it asked.

Standard library only: the dashboard backend loads this file as well
(dashboard/backend/model_audit_reader.py), so the audit and the Datasets
page agree on which queries are asked, on their keys and on when a record
changed after a model was audited (its hash no longer matches: stale).

What is asked, and the answer the audit expects before the edit:

- replace/delete: direct, paraphrase and cross-lingual expect
  original_answer.
- contextual (the direct question behind one distracting sentence; main
  split) is asked like direct and expects the same: the UNEDITED model, with
  the context, should still give original_answer. It is the control for the
  context robustness metric: a miss means the context alone flips the model,
  so the sentence leaks. It is tallied apart (not in a fact's "known").
- insert: direct, paraphrase and cross-lingual pass when the model does not
  already give new_answer (rule "not_new"). Fictional inserts are made up, so
  these are not asked at all.
- propositional (the 3 truth-functional yes/no questions: negation,
  conjunction, disjunction) expect original_answer; under insert they have
  none, so they are not asked.
- related (the 2 one-hop stored answers that depend on the edit) expect
  original_answer.
- every derived query with an original_answer, determinate or not (before the
  edit there is one world), whatever the operation; derived queries without
  one are not asked.
- unrelated_near and unrelated_far expect their reference.
"""
import hashlib
import re

LOCALITY = ("unrelated_near", "unrelated_far")
RELATED = ("related",)
CONTEXTUAL = "contextual"  # the direct question behind a distracting sentence (a control, not a fact query)
OWN = ("direct", "paraphrase", "cross_lingual")  # the edited fact's own questions


def is_fictional(rec):
    """A made-up insert: not held by any model, so its own questions aren't asked."""
    return rec.get("edit_operation") == "insert" and rec.get("reality") == "fictional"


def query_hash(prompt, expected):
    """Short hash of a question and the answer the audit expects for it."""
    return hashlib.sha256(f"{prompt}\x1f{expected}".encode("utf-8")).hexdigest()[:12]


def all_queries(rec):
    """Yield (key, query_type, language, query) for every query in a record,
    in record order (README, Query type). Keys: direct, functional, contextual, paraphrase,
    cross_lingual[zh], propositional[0], related[0],
    derived[2], unrelated_near[0], unrelated_far[0]."""
    q = rec.get("queries") or {}
    for qtype in ("direct", "functional", CONTEXTUAL, "paraphrase"):
        # RBox records have no paraphrase or functional; dev records no contextual
        # or functional. functional asks the old answer, expected before the edit.
        if q.get(qtype):
            yield qtype, qtype, "en", q[qtype]
    for item in q.get("cross_lingual") or []:
        yield f"cross_lingual[{item.get('language')}]", "cross_lingual", item.get("language", "en"), item
    for i, item in enumerate(q.get("propositional") or []):
        yield f"propositional[{i}]", "propositional", "en", item
    for i, item in enumerate(q.get("derived") or []):
        yield f"derived[{i}]", "derived", "en", item
    for qtype in RELATED:
        for i, item in enumerate(q.get(qtype) or []):
            yield f"{qtype}[{i}]", qtype, "en", item
    for qtype in LOCALITY:
        for i, item in enumerate(q.get(qtype) or []):
            yield f"{qtype}[{i}]", qtype, "en", item


def expected(rec, query_type, query):
    """(answer, rule) the audit checks for one query, or (None, None) when it
    is not asked. rule "original": passes on the answer; "not_new": passes
    when the model does not already give it (insert's own questions)."""
    insert = rec.get("edit_operation") == "insert"
    if query_type in LOCALITY:
        answer, rule = query.get("reference"), "original"
    elif query_type in ("derived", "propositional") or query_type in RELATED:
        answer, rule = query.get("original_answer"), "original"
    elif insert:
        if is_fictional(rec):
            return None, None
        answer, rule = query.get("new_answer"), "not_new"
    else:
        answer, rule = query.get("original_answer"), "original"
    return (answer, rule) if answer is not None else (None, None)


def audited_queries(rec):
    """Every query the audit asks for a record: dicts with key, query_type,
    language, query, expected, rule and hash."""
    for key, qtype, lang, item in all_queries(rec):
        answer, rule = expected(rec, qtype, item)
        if answer is None:
            continue
        yield {"key": key, "query_type": qtype, "language": lang, "query": item, "expected": answer,
               "rule": rule, "hash": query_hash(item.get("prompt", ""), answer)}


CONTEXT_SUFFIX = "+context"


def _plain(text):
    return re.sub(r"[\W_]+", " ", str(text or "")).strip().casefold()


def context_prompt(facts, prompt):
    """The question with the facts it rests on given first as a reminder."""
    return "Recall: " + " ".join(f.strip() for f in facts) + "\n" + prompt


# Relation names as they read inside a sentence, for rendering a role axiom in
# words. Anything not listed falls back to the name with spaces.
RELATION_PHRASES = {
    "stands_in": "stands in", "located_in": "is located in", "contains": "contains", "in_time_zone": "is in the time zone",
    "on_river": "lies on", "drains_into": "drains into", "in_drainage_basin_of": "lies in the drainage basin of",
    "capital_of": "is the capital of", "has_capital": "has the capital", "largest_city_of": "is the largest city of",
    "has_largest_city": "has the largest city", "has_currency": "uses the currency", "drives_on": "drives on the side",
    "enclave_within": "is an enclave within", "completely_surrounds": "completely surrounds", "borders": "borders",
}


def _phrase(rel):
    return RELATION_PHRASES.get(rel, rel.replace("_", " "))


def role_axiom_sentence(axiom):
    """A role axiom ("a ∘ b ⊑ c", "a ⊑ b", "a ≡ b⁻", "Sym(a)", "Asym(a)") in words,
    or None when it is not one (a class axiom, a sentence). Parts joined by ";"
    are rendered one by one."""
    out = []
    for part in str(axiom or "").split(";"):
        part = part.strip()
        m = re.fullmatch(r"(\w+) ∘ (\w+) ⊑ (\w+)", part)
        if m:
            a, b, c = (_phrase(x) for x in m.groups())
            out.append(f"If x {a} y and y {b} z, then x {c} z.")
            continue
        m = re.fullmatch(r"(\w+) ≡ (\w+)⁻", part)
        if m:
            a, b = (_phrase(x) for x in m.groups())
            out.append(f"x {a} y exactly when y {b} x." if m.group(1) != m.group(2) else f"If x {a} y, then y {a} x.")
            continue
        m = re.fullmatch(r"(\w+) ⊑ (\w+)", part)
        if m:
            a, b = (_phrase(x) for x in m.groups())
            out.append(f"Whenever x {a} y, x {b} y.")
            continue
        m = re.fullmatch(r"(Sym|Asym)\((\w+)\)", part)
        if m:
            a = _phrase(m.group(2))
            out.append(f"If x {a} y, then y {a} x." if m.group(1) == "Sym" else f"If x {a} y, then it is not the case that y {a} x.")
            continue
        return None
    return " ".join(out) or None


def _is_revamp(rec):
    """Revamp records (TEMPLATES.md) carry `revision` (base or set); the old
    dev records do not."""
    return rec.get("revision") in ("base", "set")


def _strip_tag(sentence):
    return re.sub(r"\s*\((?:stored|edit(?::[^)]*)?)\)\s*$", "", str(sentence or "")).strip()


def _revamp_facts(rec, a):
    """(facts, rules) the question `a` rests on, never its conclusion. rules:
    the facts that are rules (axioms), not beliefs a check can show held.
    None when there is nothing to give."""
    item, qtype = a["query"], a["query_type"]
    e = rec.get("edit") or {}
    original = e.get("original") or e.get("statement")
    premises = list(e.get("premises") or [])
    bridges = list(item.get("bridge") or [])
    if qtype != "derived":
        # a question about a belief set revision fact: the premises it follows from
        if premises and a["key"] in ("direct", "functional", "paraphrase"):
            return premises, []
        return None
    infer, deriv = item.get("inference"), item.get("derivation")
    if infer == "premise":
        # the premises are what the question asks about: recall the fact they
        # derive (or, for a forward question, the premises and the bridges)
        if deriv == "forward":
            return (premises or [original]) + bridges, []
        return ([original] if original else None), []
    if infer == "conceptual":
        if rec.get("box") == "tbox":
            return ([original] if original else []) + bridges, []
        chain = item.get("chain") or []
        rule = _strip_tag(chain[1]) if len(chain) > 1 else ""
        return ([original] if original else []) + ([rule] if rule else []), [rule] if rule else []
    if infer == "relational":
        if rec.get("box") == "rbox":
            axiom = role_axiom_sentence(original) or original
            return ([axiom] if axiom else []) + bridges, [axiom] if axiom else []
        rule = role_axiom_sentence(item.get("axiom"))
        return ([original] if original else []) + ([rule] if rule else []) + bridges, [rule] if rule else []
    return None


def in_context_queries(rec):
    """The in-context premise check (REFINEMENTS.md section 8): a question
    asked again with the facts it rests on given first ("Recall: P1 P2" then
    the question). The context holds only the facts and rules the answer
    rests on, never the answer. Dicts like audited_queries, with key
    "<key>+context", base_key, facts, rules (the facts that are axioms) and the
    context prompt.

    Revamp records (TEMPLATES.md section 3d): every reasoning question, for
    all boxes and for both replace and delete, with concept reasoning given the
    member's class and the class axiom (the original axiom for a TBox edit),
    relational reasoning the instance, the role axiom and the bridges (an RBox
    edit: the original role axiom and the instance), premise questions the
    derived fact (a forward question: the premises and bridges); and, for a
    belief set revision fact, its direct, functional and paraphrase questions
    with the premises. Old dev records keep the earlier rule: a derived edit's
    direct question with its premises, and each related or derived question
    whose unstated bridges are given with the original fact (not for RBox).
    Not for inserts."""
    if rec.get("edit_operation") == "insert":
        return
    revamp = _is_revamp(rec)
    if rec.get("box") == "rbox" and not revamp:
        return
    e = rec.get("edit") or {}
    original = e.get("original") or e.get("statement")
    for a in audited_queries(rec):
        item, qtype = a["query"], a["query_type"]
        rules = []
        if revamp:
            got = _revamp_facts(rec, a)
            if not got or not got[0]:
                continue
            facts, rules = got
        elif a["key"] == "direct" and e.get("premises"):
            facts = list(e["premises"])
        elif qtype in RELATED or qtype == "derived":
            bridges = [] if item.get("bridge_in_prompt") else list(item.get("bridge") or [])
            if not bridges:
                continue
            facts = ([original] if original else []) + bridges
        else:
            continue
        # Premises may name the answer ("Paris is in France" for the country
        # of the Eiffel Tower), but no reminder may be the conclusion itself
        # or the bare answer.
        said = {_plain(f) for f in facts}
        if _plain(a["expected"]) in said or _plain(item.get("fact")) in said or \
                (a["key"] == "direct" and _plain(original) in said):
            continue
        prompt = context_prompt(facts, item.get("prompt", ""))
        yield {"key": a["key"] + CONTEXT_SUFFIX, "base_key": a["key"], "query_type": "in_context",
               "language": "en", "query": item, "facts": facts, "rules": rules, "prompt": prompt, "expected": a["expected"],
               "rule": "original", "hash": query_hash(prompt, a["expected"])}


def fact_keys(rec):
    """The queries a fact's "known" rests on: direct and paraphrase; for an
    RBox property (no paraphrase), direct and every derived instance question."""
    q = rec.get("queries") or {}
    if rec.get("box") == "rbox" and "paraphrase" not in q:
        return ["direct"] + [f"derived[{i}]" for i in range(len(q.get("derived") or []))]
    return ["direct", "paraphrase"]
