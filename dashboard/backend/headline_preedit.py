"""Pre-edit comparisons for the five settings of the December revamp audit."""
import json
import unicodedata
from collections import defaultdict
from itertools import chain

import model_audit_reader as reader
import sigcache

MODELS = {
    "llama-3.1-8b-instruct": "Llama 8B",
    "qwen3-4b": "Qwen 4B",
    "qwen3-4b-think": "Qwen thinking",
    "smollm3-3b": "Smol 3B",
    "smollm3-3b-think": "Smol thinking",
}
OPS = {"replace": "Revision", "insert": "Expansion"}
BOX = {"abox": "ABox", "tbox": "TBox", "rbox": "RBox"}
FILES = ("responses.jsonl", "expansion_baselines.jsonl")
CORE = ("direct", "paraphrase", "functional", "contextual", "cross_lingual", "derived", "propositional")


def folders():
    root = reader._runs_dir()
    return [root / (name + "_op-replace-insert_variants1_xe5203a") for name in MODELS] if root else []


def inputs_sig():
    return (sigcache.file_sig(*(p / f for p in folders() for f in FILES),
                              reader.AUDIT_QUERIES, reader.SIDS_DIR / "validate.py", reader.SIDS_DIR / "RELATIONS.md"),
            sigcache.records_sig(), sigcache.code_sig("headline_preedit", "model_audit_reader"))


def norm(value):
    text = unicodedata.normalize("NFKC", str(value)).casefold()
    return " ".join(text.split()).strip(' ."。!！“”')


def matches(response, q):
    targets = [q.get("new_answer"), *(q.get("new_accept") or [])]
    targets.extend(w.get("answer") for w in (q.get("world_answers") or {}).values())
    valid = {norm(s) for s in targets if s}
    # An ambiguous target also accepted before the edit cannot show a change.
    original = {norm(s) for s in [q.get("original_answer"), *(q.get("original_accept") or [])] if s}
    if not valid or valid & original:
        return None
    return norm(response) in valid


def read(path):
    with path.open() as stream:
        for line in stream:
            yield json.loads(line)


def metadata():
    aq = reader._audit_queries()
    sid, relations, _ = reader._sid()
    items, checks, linked = {}, {}, set()
    for rid, rec in reader._records().items():
        if rec.get("edit_operation") not in OPS:
            continue
        for key, kind, lang, q in aq.all_queries(rec, variants=True):
            items[rid, key] = q, aq.question_format(kind, q)
            if kind == "derived":
                checks[rid, key] = (sid.unstated_facts(q, rec), sid.relation_property(rec, q, relations))
                linked.update((OPS[rec["edit_operation"]], rid, fact) for fact in checks[rid, key][0])
    return items, checks, linked


def measure(folder, items, checks, linked):
    counts = defaultdict(lambda: [0, 0])

    def add(name, score):
        if score in (0, 1):
            counts[name][0] += int(score)
            counts[name][1] += 1

    def pair(prefix, a, b):
        if a is None or b is None:
            return
        add(prefix + " plain", a)
        add(prefix + " tested", b)
        add(prefix + " lost", a > b)
        add(prefix + " gained", b > a)

    facts, rules, plain, direct = {}, {}, {}, {}
    rows = list(read(folder / FILES[0]))
    for x in rows:
        rid, t, score = x["record_id"], x["query_type"], x["score"]
        if t == "check_relation":
            rules[x["relation"], x["tag"]] = score
            add("rules", score)
            continue
        op, box = OPS[x["edit_operation"]], BOX[x["box"]]
        if t == "check_fact":
            facts[rid, x["fact"]] = score
            add(op, score)
            add(op + " " + box, score)
        elif t.startswith("unrelated"):
            add(op + " unrelated", score)
        elif t in CORE:
            k = x["query_key"]
            q, fmt = items[rid, k]
            plain[rid, k] = score
            if t == "direct":
                direct[rid, fmt, q.get("polarity")] = score
            add("core", score)
            add(t, score)
            add(box, score)
            if t in ("derived", "direct"):
                add(t + box, score)

    # Count a shared premise just once per record, independently of variant count.
    for op, rid, fact in linked:
        add(op + " linked", facts.get((rid, fact)))

    hints = defaultdict(dict)
    for x in chain(rows, read(folder / FILES[1])):
        rid, t, score = x["record_id"], x["query_type"], x["score"]
        if t == "in_context":
            key = x["base_key"]
            if key.startswith("derived["):
                hints[rid, key][x["level"]] = score
                if x["level"] == "both":
                    pair(BOX[x["box"]] + " hints", plain.get((rid, key)), score)
            continue
        if t not in CORE or x.get("level") not in (None, "plain"):
            continue
        key, op = x["query_key"], OPS[x["edit_operation"]]
        q, fmt = items[rid, key]
        if x["prompt"] != q["prompt"] or (op == "Revision" and x["original_answer"] != q["original_answer"]) or (op == "Expansion" and x.get("target") != q.get("new_answer")):
            raise ValueError(f"Audit question changed at {rid} {key}")
        hit = matches(x["response"], q)
        for suffix in ("all", t, fmt):
            add(op + " target " + suffix, hit)
        if op == "Expansion":
            continue
        if fmt == "open" and t == "derived" and x["box"] == "rbox" and x["original_answer"] == "None":
            add("open rbox none", hit)
        if t in ("contextual", "cross_lingual"):
            label = "context" if t == "contextual" else x["language"]
            pair(label, direct.get((rid, fmt, q.get("polarity"))), score)
        elif t == "propositional":
            add("prop " + q["form"], score)
        elif t == "derived":
            add("dl " + q["derivation"], score)
            add("dl " + str(q.get("inference_direction")), score)
            if fmt == "yes_no":
                add("gold " + norm(x["original_answer"]), score)
            fs, prop = checks[rid, key]
            prereqs = [facts.get((rid, f)) for f in fs]
            if prop:
                prereqs.append(rules.get(prop))
            base = [plain.get((rid, "direct"))]
            if (rid, "paraphrase") in items:
                base.append(plain.get((rid, "paraphrase")))
            if 0 in prereqs:
                group = "side miss"
            elif None in prereqs + base:
                group = "untested"
            elif 0 in base:
                group = "base miss"
            else:
                group = "pass" if prereqs else "base only"
            add(group, score)
            if group == "pass":
                add("pass " + BOX[x["box"]], score)
    for key, levels in hints.items():
        scores = [plain.get(key), *(levels.get(k) for k in ("bridge", "rule", "both"))]
        if None not in scores:
            for level, value in zip(("plain", "bridge", "rule", "both"), scores):
                add(level, value)
            pair("combined", scores[0], scores[-1])
    return dict(counts)


def cards(data):
    from headline_cards import card, grid_chart

    def total(k):
        return tuple(map(sum, zip(*(d.get(k, (0, 0)) for d in data))))

    def rate(k):
        n, d = total(k)
        return f"{100*n/d:.1f}%" if d else "unavailable"

    def count(k, misses=False):
        n, d = total(k)
        return f"{d-n if misses else n:,}"

    out = []

    def table(key, title, answer, how, rows, metric="Correct"):
        cells = [[*(d.get(k, (0, 0)) for d in data), total(k)] for k, _ in rows]
        chart = grid_chart("Measure", "Setting", [name for _, name in rows], [*MODELS.values(), "Pooled"],
                           [[100*n/d if d else None for n, d in row] for row in cells], best=None, key=metric)
        chart["counts"] = [[f"{n:,} / {d:,}" if d else "" for n, d in row] for row in cells]
        out.append(card(key, title, answer, how, chart))

    table("accuracy", "How much do the models get right before editing?",
          f"Models answered {count('core')} revision prompts correctly ({rate('core')}). Direct recall reached "
          f"{rate('direct')}, compared with {rate('derived')} for DL reasoning and {rate('propositional')} for propositional reasoning.",
          "All plain revision variants, excluding unrelated prompts, preliminary checks and hints. Each response counts once. "
          "Thinking columns are separate runs of the same model. Unclear judgments are omitted from accuracy throughout.",
          list(zip(("core", *CORE), ("Overall", "Direct", "Paraphrase", "Functional", "Contextual", "Cross-lingual",
                                     "DL reasoning", "Propositional"))))
    table("targets", "How often is the future edit answer already present?",
          f"Before editing, {count('Revision target all')} revision responses ({rate('Revision target all')}) and "
          f"{count('Expansion target all')} expansion responses ({rate('Expansion target all')}) matched a target. "
          "Limited choices allow guessing. Even in open revision questions, "
          f"{count('open rbox none')} of {count('Revision target open')} matches came from RBox reasoning prompts "
          "where the correct answer was “None”. Models may recall a familiar association while overlooking "
          "who did what to whom, even when they state the rule correctly.",
          "Exact whole-response matches after normalizing case, Unicode, spacing and outer punctuation. Includes listed aliases "
          "and alternative worlds. Omits missing targets and overlaps with original answers. Free paraphrases can be missed. "
          "All plain target-bearing prompts, including functional questions only in revision. No hints or unrelated items.",
          [(op+" target "+k, op+" · "+label) for op in OPS.values() for k, label in
           (("all", "all"), ("direct", "direct"), ("derived", "DL"), ("open", "open"), ("choice", "MCQ"),
            ("yes_no", "yes/no"), ("true_false", "propositional"))], "Target match")
    table("knowledge", "Which operation has more gaps in background knowledge?",
          f"Models missed {count('Revision', True)} checks in revision ({rate('Revision')} correct) and "
          f"{count('Expansion', True)} in expansion ({rate('Expansion')} correct). Revision RBox reached "
          f"{rate('Revision RBox')}, versus {rate('Expansion RBox')} in expansion.",
          "Real-world fact checks include premises and side facts. The two operations use different facts. "
          "Unrelated questions provide an additional baseline. Fictional expansion targets have no pre-edit accuracy score.",
          [(op+s, op+s) for op in OPS.values() for s in ("", " ABox", " TBox", " RBox", " unrelated")])
    table("boxes", "Where does recall fall short of reasoning?",
          "DL accuracy by box was " + ", ".join(f"{b} {rate('derived'+b)}" for b in BOX.values()) + ".",
          "All revision questions in each category. Direct and derived sets differ in size and format mix.",
          [(k+b, b+" · "+label) for b in BOX.values() for k, label in
           (("", "overall"), ("direct", "direct"), ("derived", "DL"))])
    table("facts", "How many reasoning side facts do models know?",
          f"On linked facts, models passed {count('Revision linked')} and missed {count('Revision linked', True)} in revision. "
          f"In expansion they passed {count('Expansion linked')} and missed {count('Expansion linked', True)}.",
          "Each independently scored unstated bridge or revision fact counts once per record and setting, even if several "
          "DL questions reuse it. Shared relation checks count once per setting, across operations.",
          [("Revision linked", "Revision facts"), ("Expansion linked", "Expansion facts"), ("rules", "Shared relation rules")])
    table("residual", "Do models still miss DL questions after passing the checks?",
          f"Yes. They missed {count('pass', True)} despite passing the base and linked checks ({rate('pass')} correct). "
          f"With a failed side check they missed {count('side miss', True)} ({rate('side miss')} correct).",
          "Revision DL variants grouped first by any failed linked fact or relation, then missing or unclear checks, "
          "then failed default direct or paraphrase questions where present. The pass group requires at least one linked check. "
          "Checks are evidence of recall. They cannot isolate the cause of a wrong answer or cover every implicit premise.",
          [("pass", "All passed")] + [("pass "+b, "All passed · "+b) for b in BOX.values()] +
          [("side miss", "Side check failed"), ("base miss", "Base failed"), ("base only", "Base passed, no side test"),
           ("untested", "Incomplete checks")])
    table("reasoning", "Which reasoning patterns are difficult?",
          f"Symmetry scored {rate('dl symmetry')} and transitivity {rate('dl transitivity')}. "
          f"Quantified modus tollens reached {rate('dl modus_tollens')} against {rate('dl modus_ponens')} for modus ponens. "
          f"Propositional modus tollens reached {rate('prop modus_tollens')}.",
          "Plain revision accuracy. DL derivation types and annotated directions overlap. Different questions, answer options "
          "and frequencies of unknown answers make these descriptive comparisons.",
          [("dl "+k, "DL · "+k.replace("_", " ")) for k in
           ("modus_ponens", "modus_tollens", "symmetry", "transitivity", "inverse", "subproperty", "chain",
            "inheritance", "existential", "universal", "equivalence", "conditional", "forward", "joint")] +
          [("prop "+k, "Prop · "+k.replace("_", " ")) for k in ("not", "and", "or", "modus_ponens", "modus_tollens")])
    paired = ("Paired within setting, record, format and polarity. Only pairs with two clear judgments count. "
              "Losses and gains are shares of all pairs. A switch between two wrong answers is invisible here.")
    table("distraction", "Does distracting context change correctness?",
          f"Accuracy moved from {rate('context plain')} to {rate('context tested')}. The small net shift hides "
          f"{count('context lost')} correct answers lost and {count('context gained')} recovered.",
          paired + " Contextual prompts may also rephrase the question.",
          [("context "+k, label) for k, label in (("plain", "Direct"), ("tested", "With context"),
                                                ("lost", "Right → wrong"), ("gained", "Wrong → right"))], "Share")
    table("languages", "Does English knowledge carry over to Spanish and Chinese?",
          f"Spanish scored {rate('es tested')} versus {rate('es plain')} in English. Chinese scored {rate('zh tested')} "
          f"versus {rate('zh plain')} in English.", paired + " English direct questions are matched separately for each language.",
          [(k+s, name+label) for k, name in (("es", "Spanish"), ("zh", "Chinese")) for s, label in
           ((" plain", " · English baseline"), (" tested", ""), (" lost", " · loss"), (" gained", " · gain"))], "Share")
    table("hints", "Do in-context hints help reasoning?",
          f"On the same DL prompts, accuracy was {rate('plain')} unaided, {rate('bridge')} with facts, {rate('rule')} "
          f"with rules and {rate('both')} with both. Combined hints recovered {count('combined gained')} answers "
          f"and spoiled {count('combined lost')}.",
          "Only revision DL questions with four clear scores. Each hint is compared with the same plain variant. "
          "The bridge condition can include the original fact.",
          [("plain", "Plain"), ("bridge", "Facts"), ("rule", "Rules"), ("both", "Both")])
    table("hint-box", "Which box benefits most from combined hints?",
          "RBox moved from " + rate("RBox hints plain") + " to " + rate("RBox hints tested") +
          ". ABox moved from " + rate("ABox hints plain") + " to " + rate("ABox hints tested") + ".",
          "All revision DL pairs with clear plain and combined scores, even if another hint level was unclear.",
          [(b+" hints "+k, b+" · "+label) for b in BOX.values() for k, label in (("plain", "plain"), ("tested", "both"))])
    return out


def audit_tab():
    from headline_cards import card
    paths = folders()
    if not paths or not all((p / f).is_file() for p in paths for f in FILES):
        return None

    def compute():
        meta = metadata()
        return cards([measure(p, *meta) for p in paths])

    try:
        content = sigcache.cached("headlines", "preedit", inputs_sig, compute)
    except (OSError, ValueError, KeyError) as exc:
        content = [card("unavailable", "Audit data could not be matched", str(exc), "")]
    return {"key": "preedit", "label": "Pre-edit audit", "group": "secondary", "cards": content,
            "scope": "December revamp · 260 revision and 260 expansion records across main and dev · five model settings. "
                     "Uses reviewed judgments independently of the main results filter. Counts below percentages show the numerator and denominator."}
