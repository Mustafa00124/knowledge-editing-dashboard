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
- propositional questions expect original_answer, including explicit unknown
  on the two main revision conditionals; under insert they have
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


def query_hash(prompt, expected, accepted=()):
    """Keep the legacy hash for queries without alternative answers."""
    parts = [str(prompt), str(expected), *sorted(accepted)]
    return hashlib.sha256("\x1f".join(parts).encode("utf-8")).hexdigest()[:12]


def accept_field(rule):
    return "new_accept" if rule == "not_new" else "original_accept"


def audit_hash(item, expected, rule, prompt=None):
    """Only changes to the answers on the side under test invalidate the audit."""
    return query_hash(item.get("prompt", "") if prompt is None else prompt, expected,
                      item.get(accept_field(rule)) or ())


# ------------------------------------------------------- question formats
#
# Every question has a format (its answer type), tagged on the item as
# "format" (datasets/SidsDataset/question_formats.py writes the tags):
#   open        a free answer ("Who created Git?")
#   choice      options in the question ("... silver, iron, or gold?"),
#               listed in the item's "options" when written out
#   yes_no      "Is Honda incorporated in the United States?"
#   true_false  the propositional questions ("Consider the statement ...")
# A question may also have "variants": the same question in other formats,
# each {"format", "prompt", "original_answer", "new_answer"} plus "options"
# (choice) or "polarity" (yes_no: "new" asks about the new value, "old"
# about the old one; an unrelated question's variants carry "reference" in
# place of the answers, and polarity "true" asks about the reference,
# "false" about a wrong value). Everything else (derivation, chain, ...) is shared
# with the question itself, which is the default and keeps its plain key; a
# variant's key adds "@<format>" ("derived[2]@choice"), with a number from
# the second of one format on ("derived[2]@yes_no2"). The model audit and
# the Datasets page ask defaults only; a run asks variants when its
# --sids_eval_formats says so, and an edit can be built from the direct
# question's variants (--sids_edit_formats, sids_requests.edit_versions).
FORMATS = ("open", "choice", "yes_no", "true_false")
VARIANT_SEP = "@"
_YES_NO = {"yes", "no", "sí", "si", "是", "不是", "否", "是的", "不", "对", "不对"}
_ABSTAIN = {"", "none", "i don't know"}
_OR_WORDS = (" or ", "还是", "或", " o ", " ou ")
# "or" that does not offer options: these stay open
_OPEN_OR = ("who or what", "quién o qué", "谁或什么", "physical or digital")
# "...: silver, iron, or gold?" / "...：KOSPI 还是 DAX？" (options after a colon)
_OPTION_LIST = re.compile(r"[:：][^:：?？]*(?:\bor\b|还是|或|\bo\b)[^?？]*[?？]\s*$")
# "Is lithium a metal or a nonmetal?" (a two-way question; yes/no ones have yes/no answers)
_BINARY = re.compile(r"^(is|are|was|were|does|do|did|has|have|can|will|¿es|¿son|¿era|¿fue|¿está|¿la|¿el)\b",
                     re.IGNORECASE)


def format_answer_key(s):
    s = " ".join(str(s or "").lower().split()).strip(" .?!'\"")
    for art in ("the ", "a ", "an "):
        if s.startswith(art):
            s = s[len(art):]
    return s


def infer_format(qtype, item):
    """The format a question's wording and answers imply, for items without
    a "format" tag (the dev split, frozen) and to check the tags."""
    if qtype == "propositional":
        return "true_false"
    if qtype == "functional":
        return "choice" if item.get("options") else "yes_no"
    answers = [item.get("original_answer"), item.get("new_answer")] if "reference" not in item \
        else [item.get("reference")]
    plain = [format_answer_key(a) for a in answers if a is not None]
    real = [a for a in plain if a not in _ABSTAIN]
    if real and all(a in _YES_NO for a in real):
        return "yes_no"
    prompt = " ".join(str(item.get("prompt") or "").split())
    context = " ".join(str(item.get("context") or "").split())
    if context and prompt.startswith(context):
        prompt = prompt[len(context):].strip()  # contextual: the question after the distracting sentence
    low = prompt.lower()
    if not any(w in low for w in _OR_WORDS) or any(w in low for w in _OPEN_OR):
        return "open"
    return "choice"


def question_format(qtype, item):
    """A question's format: its tag, else what infer_format reads."""
    return item.get("format") or infer_format(qtype, item)


def variant_items(qtype, item):
    """[(key suffix, format, item)] for a question's variants: each variant
    over the question's shared fields. Accepted answers belong to one format."""
    local = ("variants", "options", "format", "polarity", "original_accept", "new_accept")
    base = {k: v for k, v in item.items() if k not in local}
    seen, out = {}, []
    for v in item.get("variants") or []:
        fmt = v.get("format")
        seen[fmt] = seen.get(fmt, 0) + 1
        suffix = f"{VARIANT_SEP}{fmt}" + (str(seen[fmt]) if seen[fmt] > 1 else "")
        variant = {**base, **v}
        # A polarity probe can have a single answer shared by all repairs,
        # even when the open question has a different list in each world.
        if base.get("world_answers") and v.get("new_answer") is not None:
            variant.pop("world_answers")
            variant.pop("determinacy_why", None)
            variant["determinacy"] = "determinate"
        out.append((suffix, fmt, variant))
    return out


def split_key(key):
    """(default key, variant suffix or ""): "derived[2]@choice" -> ("derived[2]", "@choice")."""
    base, sep, rest = key.partition(VARIANT_SEP)
    return base, (sep + rest if sep else "")


def wanted(formats, fmt, variant):
    """Whether a question is asked under a run's evaluation formats: a set
    of FORMATS plus "default" (each question as written) and "all"."""
    if formats is None or "all" in formats:
        return True
    return ("default" in formats and not variant) or fmt in formats


def parse_formats(spec, allowed=FORMATS):
    """--sids_eval_formats / --sids_edit_formats: "default", "all" or a
    comma list of those and FORMATS. Returns a sorted tuple."""
    parts = [p.strip() for p in str(spec or "default").split(",") if p.strip()]
    bad = [p for p in parts if p not in set(allowed) | {"default", "all"}]
    if bad or not parts:
        raise ValueError(f"unknown question format(s) {bad or spec!r}: use default, all or "
                         f"a comma list of default, {', '.join(allowed)}")
    return tuple(sorted(set(parts)))


def all_queries(rec, variants=False):
    """Yield (key, query_type, language, query) for every query in a record,
    in record order (README, Query type). Keys: direct, functional, contextual, paraphrase,
    cross_lingual[zh], propositional[0], related[0],
    derived[2], unrelated_near[0], unrelated_far[0]. variants=True also
    yields each question's format variants right after it ("derived[2]@choice")."""
    for key, qtype, lang, item in _default_queries(rec):
        yield key, qtype, lang, item
        if variants:
            for suffix, _, v in variant_items(qtype, item):
                yield key + suffix, qtype, lang, v


def _default_queries(rec):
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


def audited_queries(rec, variants=False):
    """Every query the audit asks for a record: dicts with key, query_type,
    language, query, expected, rule and hash. variants=True also asks each
    question's modality variants ("derived[2]@choice", "direct@yes_no")."""
    for key, qtype, lang, item in all_queries(rec, variants=variants):
        answer, rule = expected(rec, qtype, item)
        if answer is None:
            continue
        yield {"key": key, "query_type": qtype, "language": lang, "query": item, "expected": answer,
               "rule": rule, "hash": audit_hash(item, answer, rule)}


# Hinted versions of a reasoning question (TEMPLATES.md section 3f). Level 0 is
# the plain question; the others give facts first, never the conclusion:
#   bridge  "Given that <bridge facts>, <question>"
#   rule    "Given that <the rule in words>, <question>"   (the question's axiom)
#   both    "Given that <bridge facts> and <rule>, <question>"
# A question without bridge facts has no bridge level (it equals the plain
# one) and so no "both" level; one without a separate rule has no rule level.
HINT_LEVELS = ("bridge", "rule", "both")
HINT_SUFFIX = {level: "+" + level for level in HINT_LEVELS}
CONTEXT_SUFFIX = HINT_SUFFIX["bridge"]  # the old single in-context key's successor

_LOWER_FIRST = {"The", "A", "An", "Every", "Each", "Any", "All", "If", "Whenever", "Being", "No", "In", "On", "At",
                "Of", "From", "Is", "Are", "Does", "Do", "Did", "Can", "Could", "Would", "Will", "Which", "What",
                "Who", "Where", "When", "How", "Has", "Have", "Was", "Were", "Within", "For"}


def _plain(text):
    return re.sub(r"[\W_]+", " ", str(text or "")).strip().casefold()


def _lower_first(text):
    """Lower-case the first letter unless the first word is a proper noun
    (only common function words are lowered)."""
    text = str(text).strip()
    first = text.split(" ", 1)[0]
    return text[:1].lower() + text[1:] if first in _LOWER_FIRST else text


def _clause(fact):
    return _lower_first(str(fact).strip().rstrip(".").strip())


def hint_prompt(facts, prompt):
    """The question with the facts it rests on given first: "Given that F1
    and F2, <question>". A question that is itself a conditional ("Given that
    S, <question>") gets the facts merged in front of its supposition. No
    facts: the prompt unchanged."""
    clauses = [_clause(f) for f in facts if f and str(f).strip()]
    if not clauses:
        return prompt
    body = clauses[0] if len(clauses) == 1 else ", ".join(clauses[:-1]) + " and " + clauses[-1]
    p = str(prompt).strip()
    m = re.match(r"Given that (.+?), (.+)$", p, re.S)
    if m:
        return f"Given that {body} and {m.group(1)}, {m.group(2)}"
    return f"Given that {body}, {_lower_first(p)}"


def context_prompt(facts, prompt):
    """Kept under its old name: the hinted prompt (see hint_prompt)."""
    return hint_prompt(facts, prompt)


# Relation names as they read inside a sentence, for rendering a role axiom in
# words. Anything not listed falls back to the name with spaces.
RELATION_PHRASES = {
    "bridge_listing_city": "is in a country whose capital is",
    "via_listing_city": "has its primary exchange in a country whose capital is",
    "stands_in": "stands in", "located_in": "is located in", "contains": "contains", "in_time_zone": "is in the time zone",
    "on_river": "lies on", "drains_into": "drains into", "in_drainage_basin_of": "lies in the drainage basin of",
    "capital_of": "is the capital of", "has_capital": "has the capital", "largest_city_of": "is the largest city of",
    "has_largest_city": "has the largest city", "has_currency": "uses the currency", "drives_on": "drives on the side",
    "enclave_within": "is an enclave within", "completely_surrounds": "completely surrounds", "borders": "borders",
    "primary_listing": "has its primary listing on", "primary_listing_of": "is the primary listing venue of",
    "primary_listing_in": "has its primary listing in",
    "primary_shares_traded_in": "has shares trading on its primary exchange in",
    "index_constituent_of": "is a constituent of", "home_exchange": "has its home exchange at",
    "index_exchange": "belongs to an index with home exchange at",
    "index_exchange_in": "belongs to an index whose home exchange is in",
    "index_exchange_currency": "belongs to an index whose home exchange trades in",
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
    """Revamp records (TEMPLATES.md) carry `revision` (base or set) or tag
    their derived items with `inference`; the old dev records do neither."""
    return rec.get("revision") in ("base", "set") or any(
        isinstance(d, dict) and "inference" in d for d in (rec.get("queries") or {}).get("derived") or [])


is_revamp = _is_revamp


# How a question fares across its hint levels (plain, bridge, rule, both):
# the first level that passes decides, in this order. A question that fails
# plainly and at every level asked is a reasoning gap.
GAP_ORDER = ("retrieval_gap", "rule_gap", "combination_gap")
GAP_LEVEL = {"retrieval_gap": "bridge", "rule_gap": "rule", "combination_gap": "both"}
GAP_READING = {
    "retrieval_gap": "fails plainly, passes with the bridge facts given (does not bring them to the question unprompted)",
    "rule_gap": "fails plainly, passes with the rule given (does not apply the rule unprompted)",
    "combination_gap": "passes only with the bridge and the rule both given",
    "reasoning_gap": "fails even with every hint given",
}


def gap_reading(levels):
    """The gap reading of a question that fails plainly, from {level: score}
    (1 pass, 0 fail, None unclear) of the hint levels asked: retrieval_gap,
    rule_gap, combination_gap, reasoning_gap, or None when a level is unclear
    and nothing decided it."""
    for gap in GAP_ORDER:
        if levels.get(GAP_LEVEL[gap]) == 1:
            return gap
    return None if None in levels.values() else "reasoning_gap"


def _strip_tag(sentence):
    return re.sub(r"\s*\((?:stored|edit(?::[^)]*)?)\)\s*$", "", str(sentence or "")).strip()


def _chain_rules(item, *, tbox=False, edit_supplied=False):
    """Extract the background rules, regardless of order. Never use the conclusion."""
    steps = (item.get("chain") or [])[:-1]
    rules = []
    edits = []
    for step in steps:
        match = re.fullmatch(r"(.+?)\s*\((catalogue|rule|edit)\)\s*", step, re.I)
        if match:
            text, tag = match.groups()
            if tag.lower() == "edit":
                edits.append(text)
            else:
                rules.append(text)
    if rules:
        return rules
    if tbox:
        # A direct TBox question uses the edited rule itself. Expansion
        # also marks the member facts as edits, so exclude its bridges.
        if edit_supplied:
            return []
        members = {_plain(b) for b in item.get("bridge") or []}
        candidates = [e for e in edits if _plain(e) not in members]
        return candidates if len(candidates) == 1 else []
    # Legacy chains sometimes leave a universal rule or implication untagged.
    return [s for s in steps if not s.endswith(")") and
            re.search(r"^every |^if .+ then |\bimplies\b", s, re.I)]


def _without(facts, prompt):
    """The facts the prompt does not already state."""
    p = _plain(prompt)
    return [f for f in facts if f and _plain(_strip_tag(f)) not in p]


def hint_facts(rec, item, key, qtype, world="original", *, edit_supplied=False):
    """(bridge facts, rule facts) a question rests on, never its conclusion,
    for the hint levels. world "original": the unedited model (the audit), the
    original fact and the original rule are held; world "edited": the main
    evaluation, where the edit itself is never given (an expansion's made-up
    facts, which only the edit states, are restated) and a contraction's
    removed rule is left out. Either list may be empty."""
    e = rec.get("edit") or {}
    op, box = rec.get("edit_operation"), rec.get("box")
    original = e.get("original") or e.get("statement")
    premises = list(e.get("premises") or [])
    # The question already includes its case facts in all formats. Only
    # missing bridges belong in a hint, including for mixed chains.
    bridges = [b for b in item.get("bridge") or [] if b not in (item.get("premises") or [])]
    edited = world == "edited"
    if qtype != "derived":
        if not edited and premises and split_key(key)[0] in ("direct", "functional", "paraphrase"):
            return premises, []
        return [], []
    infer, deriv = item.get("inference"), item.get("derivation")
    prompt = item.get("prompt", "")
    if infer == "premise":
        if edited:
            return _without(bridges, prompt), []
        if premises:
            if deriv == "forward":
                return _without(premises + bridges, prompt), []
            return _without([original] if original else [], prompt), []
        return _without(bridges, prompt), []     # an rbox or tbox rule conflict: its instance
    if infer == "conceptual":
        if box == "tbox" and not edited:
            return bridges, [original] if original else []
        rule = [] if edited and op == "delete" else _chain_rules(
            item, tbox=box == "tbox", edit_supplied=edit_supplied)
        if box == "tbox":
            return bridges, rule
        if edited:
            first = _strip_tag((item.get("chain") or [""])[0]) if op == "insert" else ""
            return ([first] if first and not bridges else bridges), rule
        return ([original] if original else []) + bridges, rule
    if infer == "relational":
        if box == "rbox":
            if edited:
                if op == "delete":
                    return bridges, []
                statement = e.get("statement") or ""
                for st in e.get("states") or []:
                    statement = statement.replace(st.get("sentence", ""), "")
                statement = " ".join(statement.split())
                return bridges, [statement] if statement else []
            rule = role_axiom_sentence(original) or original
            return bridges, [rule] if rule else []
        rule = role_axiom_sentence(item.get("axiom"))
        rules = [rule] if rule else []
        if edited:
            return bridges, rules
        return ([original] if original else []) + bridges, rules
    return [], []


def hint_variants(rec, item, key, qtype, expected, world="original", supplied=""):
    """The hinted versions of one reasoning question, shared by the model
    audit and the main evaluation: dicts with level (bridge, rule or both),
    suffix, facts (all given), rules (the rule sentences among them) and
    prompt. Only the levels that differ from the plain question and from each
    other; a level whose facts state the conclusion or the answer is dropped.
    Old-format records (no `revision`) keep one level, bridge."""
    bridge, rule = hint_facts(rec, item, key, qtype, world, edit_supplied=bool(supplied))
    if not _is_revamp(rec):
        rule = []
    said = {_plain(expected), _plain(item.get("fact"))}
    if world == "original" and split_key(key)[0] == "direct":
        said.add(_plain((rec.get("edit") or {}).get("original") or (rec.get("edit") or {}).get("statement")))
    bridge = list(dict.fromkeys(bridge))
    rule = list(dict.fromkeys(rule))
    if supplied:
        # A rule edit can itself be the whole rule hint. Do not count the
        # identical prompt a second time as a different condition.
        # Expansion statements often introduce a name with an appositive,
        # e.g. "Pip, a newly described animal, is a mammal."
        compact = re.sub(r", (?:a|an) [^,.]+, ", " ", supplied)
        given = " " + _plain(supplied) + " | " + _plain(compact) + " "
        def extra(f):
            return " " + _plain(_strip_tag(f)) + " " not in given
        bridge = [f for f in bridge if extra(f)]
        rule = [f for f in rule if extra(f) and f not in bridge]
    levels = []
    if bridge:
        levels.append(("bridge", bridge, []))
    if rule:
        levels.append(("rule", rule, rule))
    if bridge and rule:
        levels.append(("both", bridge + rule, rule))
    out = []
    for level, facts, rules in levels:
        if any(_plain(f) in said for f in facts):
            continue
        out.append({"level": level, "suffix": HINT_SUFFIX[level], "facts": facts, "rules": rules,
                    "prompt": hint_prompt(facts, item.get("prompt", ""))})
    return out


def in_context_queries(rec, variants=False):
    """The in-context check (REFINEMENTS.md section 8, TEMPLATES.md section
    3f): every reasoning question asked again with the facts it rests on
    given first, at up to three levels ("<key>+bridge", "<key>+rule",
    "<key>+both", see hint_variants), scored like the plain question against
    its original answer. Dicts like audited_queries, with key, base_key, level,
    facts, rules and the hinted prompt.

    Revamp records (all boxes, replace and delete): bridge = the member's
    class, the instance and the stored bridges (the premises of a premise
    question; a belief set revision fact's direct, functional and paraphrase
    questions with its premises); rule = the question's axiom in words (the
    class axiom, the role axiom, the original rule of a TBox or RBox edit).
    Old dev records keep the earlier rule: a derived edit's direct question
    with its premises, and each related or derived question whose unstated
    bridges are given with the original fact (not for RBox), at level bridge
    only. Not for inserts."""
    if rec.get("edit_operation") == "insert":
        return
    revamp = _is_revamp(rec)
    if rec.get("box") == "rbox" and not revamp:
        return
    e = rec.get("edit") or {}
    original = e.get("original") or e.get("statement")
    # variants=True: every modality variant gets the same hint levels as its question.
    for a in audited_queries(rec, variants=variants):
        item, qtype = a["query"], a["query_type"]
        if revamp:
            variants = hint_variants(rec, item, a["key"], qtype, a["expected"])
        else:
            if a["key"] == "direct" and e.get("premises"):
                facts = list(e["premises"])
            elif qtype in RELATED or qtype == "derived":
                bridges = [] if item.get("bridge_in_prompt") else list(item.get("bridge") or [])
                if not bridges:
                    continue
                facts = ([original] if original else []) + bridges
            else:
                continue
            said = {_plain(f) for f in facts}
            if _plain(a["expected"]) in said or _plain(item.get("fact")) in said or \
                    (a["key"] == "direct" and _plain(original) in said):
                continue
            variants = [{"level": "bridge", "suffix": "+bridge", "facts": facts, "rules": [],
                         "prompt": hint_prompt(facts, item.get("prompt", ""))}]
        for v in variants:
            yield {"key": a["key"] + v["suffix"], "base_key": a["key"], "level": v["level"],
                   "query_type": "in_context", "language": "en", "query": item, "facts": v["facts"],
                   "rules": v["rules"], "prompt": v["prompt"], "expected": a["expected"],
                   "rule": "original", "hash": audit_hash(item, a["expected"], "original", v["prompt"])}


def fact_keys(rec):
    """The queries a fact's "known" rests on: direct and paraphrase; for an
    RBox property (no paraphrase), direct and every derived instance question."""
    q = rec.get("queries") or {}
    if rec.get("box") == "rbox" and "paraphrase" not in q:
        return ["direct"] + [f"derived[{i}]" for i in range(len(q.get("derived") or []))]
    return ["direct", "paraphrase"]
