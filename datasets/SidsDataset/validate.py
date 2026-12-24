#!/usr/bin/env python3
"""Validate Sid's Dataset records against the spec in SPEC.md.

One JSON file per edit: the main split at records/<topic>/<edit_operation>/
<id>.json, the dev split at dev/<topic>/<edit_operation>/<id>.json, plus one
template per record type in examples/. Records name only their relation; its
properties are looked up in the RELATIONS.md tables (load_relations), the one
place they are defined.

    python datasets/SidsDataset/validate.py            # records/ and examples/
    python datasets/SidsDataset/validate.py dev        # dev/ (and the main/dev overlap check)
    python datasets/SidsDataset/validate.py all        # both splits and examples/
    python datasets/SidsDataset/validate.py FILE ...   # just these files
    python datasets/SidsDataset/validate.py --criteria # CRITERIA.md report (criteria.py)

Standard library only. Exits 1 if any record has an error.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent

EDIT_OPERATIONS = ('insert', 'replace', 'delete')
TOPICS = ('people', 'geography', 'history', 'literature', 'finance', 'technology',
          'biology', 'chemistry', 'physics', 'mathematics',
          'literature_arts', 'grammar')  # the last two: old (v1) records only
BOXES = ('abox', 'tbox', 'rbox')
# Determinacy (SPEC, Determinacy and belief-revision problems; after Hase
# et al. 2024, "Fundamental Problems With Model Editing"), per ABox derived
# query: does every valid route give one answer after the edit (determinate),
# or do the routes split because of how the model stored other facts
# (background_beliefs) or because of which premise of a derived edited fact
# gives way (derived_beliefs)? The last two are indeterminate: such a query
# answers per world (world_answers, each with the chain that leads to it)
# instead of with one new_answer, and the record lists its worlds.
DETERMINACY = ('determinate', 'background_beliefs', 'derived_beliefs')
INDETERMINATE = ('background_beliefs', 'derived_beliefs')
WORLD_KEYS = {'id', 'assumes', 'summary'}
WORLD_ANSWER_KEYS = {'answer', 'chain'}
# The weakest logic a related or derived query's inference needs (SPEC,
# Logic), and any theory it uses on top: a setting to slice results by, so we
# can see where parameter editing works. Required on every related and derived
# query; propositional logic is the propositional query type's own.
LOGIC = ('dl', 'fol')
THEORY = ('arithmetic', 'temporal')
# Boxes whose derived queries carry determinacy. RBox queries ask what follows
# with the facts in the prompt ("Does it follow that ...?"), so they are
# determinate by construction and carry none.
DETERMINACY_BOXES = ('abox', 'tbox')
# Evidence (SPEC, Evidence): why a fact is rated stored or derived, shown
# behind the "?" on the dashboard. One entry per fact, keyed by the fact's
# exact text: the edited (original) fact, every premise, optionally bridges.
# definitional: a premise that states the rule combining the others ("a
# building observes the time zone of the city it stands in"); it is true by
# what the words mean, so it needs a reason but no corpus evidence.
# fictional: an inserted fact about something made up; the evidence shows
# the made-up names are absent from text (near-zero counts, a search).
EVIDENCE_CLAIMS = ('stored', 'derived', 'definitional', 'fictional', 'false')  # false: a deliberately false side fact
# Insert is fictional only: which parts of the triple are made up (SPEC,
# Insert). Subject+relation and relation+object are not used.
FICTIONAL = ('subject', 'object', 'subject_object', 'relation', 'all')
FICTIONAL_BY_BOX = {'abox': FICTIONAL, 'tbox': FICTIONAL, 'rbox': ('relation', 'all')}
EVIDENCE_KEYS = {'claim', 'why', 'sources'}
SOURCE_KINDS = {
    'formal': ({'query'}, set()),  # per-record entailment, never evidence of a stored fact
    'infini-gram': ({'query', 'count'}, {'index', 'note'}),   # a count in a public pretraining corpus
    'wikipedia': ({'url'}, {'quote', 'note'}),               # the fact as stated (or not) on Wikipedia
    'web': ({'url'}, {'quote', 'note'}),                     # any other page
    'search': ({'query'}, {'engine', 'note'}),               # a search tried, and what it returned
}
# Stored or worked out (SPEC, Derivability): only the two ends are used,
# for the edited fact and for the `fact` of every related and derived query.
DERIVABILITY_SCORE = {'very_unlikely': 1, 'very_likely': 5}
DERIVABILITY = tuple(DERIVABILITY_SCORE)
LANGUAGES = ('zh', 'es')

# Derivation (a relation property, or composition / premise / cardinality /
# instantiation) -> the relation tag it needs (prefix match for tags with an
# argument). None: licensed by a bridge fact or the box, not by a tag.
# Not used: scope, asymmetry, reflexivity. Composition, binding and
# application are task types (TASKS), not derivations.
DERIVATIONS = {
    'inverse': 'inverse:',
    'symmetry': 'symmetric',
    'functional': 'functional',
    'subproperty': 'subproperty:',
    'transitivity': 'transitive',
    'chain': 'chain:',
    'inheritance': None,
    'existential': None,
    'universal': None,
    'none': None,            # no property: a composition or binding task carries the edit
    'premise': None,         # a premise of a derived edit (the indeterminate query only)
    'cardinality': 'cardinality:many',  # contraction: another value of a many-valued relation keeps its answer
    'instantiation': None,   # RBox: the axiom applied to instances in the prompt
}
# What the question asks the model to do with the conclusion (SPEC, Relation
# properties and task types); any property can carry either.
TASKS = ('answer', 'composition', 'binding', 'application')
BRIDGE_TASKS = ('composition', 'binding')   # each adds its bridge fact as a hop
RELATED = ('related',)
# Which derivations each query kind may use, and its hops (SPEC, "Which
# property goes where").
ALLOWED_DERIVATIONS = {
    # One related question (decided 2026-11-14): a STORED fact linked to the edit by 1 or 2 hops.
    'related': ('inverse', 'symmetry', 'functional', 'subproperty', 'transitivity', 'chain', 'inheritance', 'none'),
    'derived': ('transitivity', 'chain', 'inheritance', 'subproperty', 'none'),
    'derived_indeterminate': ('none', 'premise'),
    'derived_contraction_cardinality': ('functional', 'cardinality'),
}
ALLOWED_TASKS = {
    'related': ('answer', 'application', 'composition', 'binding'),
    'derived_indeterminate': ('answer', 'composition'),
    'derived_contraction_cardinality': ('answer',),
}
# The order queries are stored and shown in: from the edit outwards,
# everything that should change before what must not (SPEC, Query type).
# The edit's own questions, then what follows from it (derived), then the
# related and unrelated questions together (stored answers near the edit).
QUERY_ORDER = ('direct', 'contextual', 'paraphrase', 'cross_lingual', 'propositional', 'derived', 'related',
               'unrelated_near', 'unrelated_far')
# Topics whose ABox revision records have no derived edits and no
# indeterminate query (SPEC, Shape per topic: Mathematics and grammar).
DETERMINATE_TOPICS = ('mathematics', 'grammar')


def split_of(rec, path=None):
    """'dev' for the dev split (dev/ folder, ids ending -dNNN), else 'main'."""
    rid = rec.get('id') if isinstance(rec, dict) else None
    if isinstance(rid, str) and re.search(r'-d\d{3}$', rid):
        return 'dev'
    if path is not None and (ROOT / 'dev') in Path(path).resolve().parents:
        return 'dev'
    return 'main'


def needs_contextual(rec, path=None):
    """Main-split records in records/ carry exactly one contextual query (SPEC,
    Contextual queries). Dev records carry none; the templates in examples/ may
    have one but aren't required to."""
    if split_of(rec, path) == 'dev':
        return False
    return path is not None and (ROOT / 'records') in Path(path).resolve().parents


def query_counts(rec, path=None):
    """The queries a record of this type carries (SPEC, Queries per record
    type)."""
    box, op = rec.get('box'), rec.get('edit_operation')
    counts = {'direct': 1, 'contextual': 1, 'paraphrase': 1, 'cross_lingual': 2, 'propositional': 3,
              'related': 1, 'derived': 3, 'unrelated_near': 1, 'unrelated_far': 1}
    if ((op in ('replace', 'insert') or (op == 'delete' and box in ('abox', 'tbox'))) and split_of(rec, path) == 'main'
            and (path is None or needs_contextual(rec, path))):
        counts['propositional'] += len(IMPLICATION_FORMS)
    if not needs_contextual(rec, path):
        del counts['contextual']
    in_split = path is None or any(
        (ROOT / d) in Path(path).resolve().parents for d in ('records', 'dev'))
    if op == 'insert' and box in ('tbox', 'rbox') and in_split:
        # Main expansion mirrors revision's two cases. Dev is frozen. The
        # templates in examples/ keep the older single-case layout below.
        del counts['related']
        counts['derived'] = 4 if split_of(rec, path) == 'main' else 2
        if split_of(rec, path) == 'dev':
            for key in ('cross_lingual', 'propositional'):
                del counts[key]
    elif box == 'rbox':
        del counts['paraphrase'], counts['related']
        counts['derived'] = 2    # the two instance questions
    elif box == 'abox' and op == 'insert' and in_split and split_of(rec, path) == 'main':
        del counts['related']
        counts['derived'] = 4
    elif box == 'tbox' or op == 'insert':
        del counts['related']
    elif op == 'replace' and split_of(rec, path) == 'main':
        counts['derived'] = 4    # 3 determinate + 1 indeterminate (mathematics, grammar: 4 determinate)
    return counts


def wants_indeterminate(rec, path=None):
    """Exactly one indeterminate derived query: main-split ABox revision,
    except mathematics and grammar."""
    return (rec.get('box') == 'abox' and rec.get('edit_operation') == 'replace'
            and split_of(rec, path) == 'main' and rec.get('topic') not in DETERMINATE_TOPICS)


# Propositional queries (SPEC, Propositional queries; metric: logical
# consistency): the edited fact E inside a yes/no truth-functional question:
# negation, conjunction (S true) and disjunction (S false), in that order, so
# the answer flips with the edit. Their formal check is the truth table below.
PROPOSITIONAL_KEYS = {'prompt', 'form', 'side_fact', 'original_answer', 'new_answer'}
PROPOSITIONAL_FORMS = ('not', 'and', 'or')
IMPLICATION_FORMS = ('modus_ponens', 'modus_tollens')
UNKNOWN_ANSWER = "I don't know"

RECORD_KEYS = {'id', 'edit_operation', 'topic', 'box', 'derivability', 'relation', 'edit', 'queries', 'notes',
               'checks', 'reality', 'fictional', 'worlds', 'evidence', 'paired_with', 'contentious', 'definitional_conflict'}
# contentious (2026-12-16): a quirk kept on purpose (here: the edit as a whole); the value says what and why.
OPTIONAL_RECORD_KEYS = {'notes', 'checks', 'reality', 'fictional', 'worlds', 'evidence', 'paired_with', 'contentious', 'definitional_conflict'}
# Insert only: made up, so no model can hold it.
REALITY = ('fictional',)
# A check turns one fact the model must already hold (a premise, or a bridge
# fact not stated in the prompt) into a question with a short answer, so the
# model audit can ask it before editing.
CHECK_KEYS = {'fact', 'prompt', 'answer'}
EDIT_KEYS = {'statement', 'subject', 'prompt_subject', 'object', 'old_object', 'premises', 'axiom', 'original'}
# Each edited-knowledge query carries the answer before and after the edit;
# an LLM judge compares a generated answer with them, so there are no alias
# or forbidden lists. Locality queries carry only an optional reference: their
# gold is the model's own pre-edit answer.
QUERY_KEYS = {'prompt', 'original_answer', 'new_answer'}
DERIVED_KEYS = QUERY_KEYS | {'derivation', 'task', 'hops', 'bridge', 'via', 'bridge_in_prompt', 'fact',
                             'derivability', 'determinacy', 'determinacy_why', 'world_answers', 'chain',
                             'premise_route', 'logic', 'theory', 'revision_facts', 'revision_in_prompt', 'premises',
                             'alt_derivations',
                             # a usually-true rule kept on purpose, with why (2026-12-16)
                             'contentious'}
LOCALITY_KEYS = {'prompt', 'reference'}
# Optional on every query item (question_formats.py, 2026-12-12): its format
# tag (open, choice, yes_no, true_false), a choice question's options, and
# the question in other formats; checked by question_formats.check_variants.
FORMAT_KEYS = {'format', 'options', 'variants'}
ACCEPT_KEYS = {'original_accept', 'new_accept'}

HEADING_TOPICS = {'Literature and arts': 'literature'}


def extra_paths(var):
    """Extra catalogue files named in an environment variable (os.pathsep
    separated), so a topic's writer can add relations without editing the
    shared files at the same time as other writers. Merged in afterwards."""
    import os
    return [Path(p) for p in os.environ.get(var, '').split(os.pathsep) if p]


# Properties a relation shares with its inverse: RELATIONS.md tags them on
# one row of each inverse pair only (Tags rules), and the partner has them
# through inverse:.
SHARED_WITH_INVERSE = ('transitive', 'asymmetric', 'symmetric')


def load_relations(path=ROOT / 'RELATIONS.md', inherit=True):
    """({relation: (tags, causal)}, conflicts) from the starter-relation tables.

    A relation may be listed under several topics, but must carry the same
    tags and semantics everywhere, so a name always means one thing. Each
    disagreement is returned as a message in `conflicts`.

    With `inherit` (the default), a relation also gets the transitive,
    asymmetric and symmetric tags of its inverse partner, since RELATIONS.md
    states each such property on one row of the pair. relations.py reads the
    stated tags only (inherit=False): OWL infers the rest.
    """
    relations, conflicts, topic = {}, [], None
    lines = path.read_text().splitlines()
    if path == ROOT / 'RELATIONS.md':
        for extra in extra_paths('SIDS_EXTRA_RELATIONS'):
            lines += extra.read_text().splitlines()
    for line in lines:
        if line.startswith('### '):
            name = line[4:].strip()
            topic = HEADING_TOPICS.get(name, name.lower())
            continue
        if topic not in TOPICS or not line.startswith('| `'):
            continue
        cells = [c.strip() for c in line.strip('|').split('|')]
        name = cells[0].strip('`')
        tags = frozenset(re.findall(r'`([^`]+)`', cells[2]))   # columns: Relation | Reads as | Tags | Example
        entry = (tags, 'causal' in tags)
        if name in relations and relations[name] != entry:
            conflicts.append(f'RELATIONS.md: {name!r} under {topic} disagrees with its earlier entry')
        relations.setdefault(name, entry)
    if inherit:
        stated = dict(relations)
        for name, (tags, causal) in stated.items():
            extra = set()
            partners = {t.partition(':')[2] for t in tags if t.startswith('inverse:')}
            partners |= {o for o, (ot, _) in stated.items() if f'inverse:{name}' in ot}
            for o in partners:
                extra |= {t for t in stated.get(o, (frozenset(), False))[0] if t in SHARED_WITH_INVERSE}
            if extra - tags:
                relations[name] = (tags | extra, causal)
    return relations, conflicts


def load_relation_checks(path=ROOT / 'relation_checks.json'):
    """{relation: {tag: {'prompt', 'answer'}}}: one question per relation
    property a derivation relies on, so the audit can ask whether a model holds
    the property itself (is "located in" transitive?)."""
    path = Path(path)
    checks = json.loads(path.read_text()) if path.exists() else {}
    if path == ROOT / 'relation_checks.json':
        for extra in extra_paths('SIDS_EXTRA_RELATION_CHECKS'):
            for name, by_tag in json.loads(extra.read_text()).items():
                checks.setdefault(name, {}).update(by_tag)
    return checks


def revision_in_prompt(q):
    """Are a derived query's revision facts stated in its prompt? Their own
    flag, revision_in_prompt, when set; else the bridge_in_prompt flag."""
    return bool(q.get('revision_in_prompt', q.get('bridge_in_prompt')))


def unstated_facts(q, rec=None):
    """A derived query's bridge and revision facts its prompt does not state:
    the facts the audit asks before editing for this query. Pass the record
    to exclude premises supplied in the insertion itself."""
    # A mixed chain may combine a fictional case supplied in the question
    # with a real-world fact that must still be checked independently.
    out = [] if q.get('bridge_in_prompt') else [
        b for b in q.get('bridge') or [] if b not in (q.get('premises') or [])]
    if not revision_in_prompt(q):
        out += list(q.get('revision_facts') or [])
    return [b for b in out if not supplied_bridge(rec, b)] if rec else out


def supplied_bridge(rec, fact):
    """An inserted premise can be used as a hint without a pre-edit test."""
    edit = rec.get('edit') or {}
    if rec.get('edit_operation') != 'insert' or not isinstance(fact, str) or not fact:
        return False
    statement = edit.get('statement') or ''
    return fact == statement or (fact in statement and (
        any(s.get('sentence') == fact for s in edit.get('states') or [] if isinstance(s, dict))
        or fact in re.split(r'(?<=[.!?])\s+', statement)))


def facts_to_check(rec):
    """The facts a model must already hold for the record's derivations, in
    order and without repeats: the edit's premises, then every bridge fact and
    revision fact a related or derived query does not state in its own prompt. RBox
    instance facts are usually given in the prompt; a role chain's real hop
    may be left to the model (SPEC, RBox items), and is then checked like
    any bridge."""
    out = list(rec.get('edit', {}).get('premises') or [])
    queries = rec.get('queries', {})
    for qtype in ('related', 'derived'):
        for q in queries.get(qtype) or []:
            if isinstance(q, dict):
                out.extend(unstated_facts(q, rec))
    return list(dict.fromkeys(out))


def side_facts(rec):
    """The side facts of the record's propositional queries. Each may have a
    check (asked before editing like a bridge; its answer also gives the
    fact's truth for the truth table); one that is trivially true or false
    may go without, and is then taken to have the value the flip needs."""
    queries = rec.get('queries') if isinstance(rec.get('queries'), dict) else {}
    items = queries.get('propositional') if isinstance(queries.get('propositional'), list) else []
    return [q['side_fact'] for q in items if isinstance(q, dict) and is_text(q.get('side_fact'))]


def relation_property(rec, q, relations):
    """(relation, tag) a derived query relies on, e.g. ('located_in',
    'transitive') or ('has_capital', 'inverse:capital_of'); None for
    derivations licensed by a bridge, the box or the task type."""
    need = DERIVATIONS.get(q.get('derivation'))
    if not need or rec.get('box') == 'rbox':
        return None
    name = q.get('via', rec.get('relation'))
    tags = relations.get(name, (frozenset(), False))[0]
    if need == 'chain:' and q.get('axiom'):
        # A later hop can start at a different relation from the edit.
        # Do not substitute the alphabetically first chain for a custom rule.
        axiom = q['axiom'].strip()
        m = re.fullmatch(r'(\w+)\s*∘\s*(\w+)\s*⊑\s*(\w+)', axiom)
        if m:
            first, second, result = m.groups()
            if first == second == result and 'transitive' in relations.get(first, ((), False))[0]:
                return first, 'transitive'
            return first, f'chain:{second}->{result}'
        m = re.fullmatch(r'(\w+)\s*∘\s*(\w+)', axiom)
        if m:
            first, second = m.groups()
            matches = [t for t in relations.get(first, ((), False))[0] if t.startswith(f'chain:{second}->')]
            if len(matches) == 1:
                return first, matches[0]
        # Mark unregistered compound paths as unchecked in the audit.
        return name, 'chain:' + axiom
    tag = next((t for t in sorted(tags) if t == need or (need.endswith(':') and t.startswith(need))), None)
    return (name, tag) if tag else None


def check_checks(rec):
    """Every fact to check has exactly one check, and nothing else does."""
    errors = []
    need = facts_to_check(rec)
    optional = set(side_facts(rec))
    checks = rec.get('checks', [])
    if not isinstance(checks, list):
        return ['checks must be a list']
    seen = set()
    for i, c in enumerate(checks):
        where = f'checks[{i}]'
        if not isinstance(c, dict):
            errors.append(f'{where}: not an object')
            continue
        for k in sorted(set(c) - CHECK_KEYS):
            errors.append(f'{where}: unknown field {k!r}')
        for k in sorted(CHECK_KEYS):
            if not is_text(c.get(k)):
                errors.append(f'{where}: {k} must be a non-empty string')
        if c.get('fact') in seen:
            errors.append(f'{where}: fact {c.get("fact")!r} is checked twice')
        seen.add(c.get('fact'))
        if is_text(c.get('fact')) and c['fact'] not in need and c['fact'] not in optional:
            errors.append(f'{where}: fact {c["fact"]!r} is not a premise, an unstated bridge or revision fact, '
                          'or a propositional side fact of this record')
    for fact in need:
        if fact not in seen:
            errors.append(f'checks: no check for {fact!r}')
    return errors


def is_text(v):
    return isinstance(v, str) and v.strip() != ''


def is_text_list(v):
    return isinstance(v, list) and all(is_text(x) for x in v)


def check_record(rec, path, relations):
    errors = []
    err = errors.append

    if not isinstance(rec, dict):
        return ['record is not a JSON object']
    if 'definitional_conflict' in rec:
        if rec.get('box') != 'rbox' or rec.get('edit_operation') != 'replace':
            err('definitional_conflict applies only to RBox replacement records')
        if rec['definitional_conflict'] not in ('definition', 'wording', 'context'):
            err('definitional_conflict must be definition, wording or context')
    for k in sorted(set(rec) - RECORD_KEYS):
        err(f'unknown field {k!r}')
    for k in sorted(RECORD_KEYS - OPTIONAL_RECORD_KEYS - set(rec)):
        err(f'missing field {k!r}')
    if errors:
        return errors

    op, topic, box = rec['edit_operation'], rec['topic'], rec['box']
    if op not in EDIT_OPERATIONS:
        err(f'edit_operation {op!r} not one of {EDIT_OPERATIONS}')
    if topic not in TOPICS:
        err(f'topic {topic!r} not one of {TOPICS}')
    if box not in BOXES:
        err(f'box {box!r} not one of {BOXES}')
    if errors:
        return errors

    # Identity and location: main split under records/, dev split under dev/.
    rid = rec['id']
    split = split_of(rec, path)
    pattern = rf'{topic}-{op}-d\d{{3}}' if split == 'dev' else rf'{topic}-{op}-\d{{4}}'
    if not (isinstance(rid, str) and re.fullmatch(pattern, rid)):
        err(f'id {rid!r} should be "{topic}-{op}-' + ('dNNN"' if split == 'dev' else 'NNNN"'))
    if path.name != f'{rid}.json':
        err(f'file name {path.name!r} should be "{rid}.json"')
    folder = path.parent.parent.parent.name
    if folder in ('records', 'dev'):
        if (path.parent.parent.name, path.parent.name) != (topic, op):
            err(f'file should live in {folder}/{topic}/{op}/')
        if (folder == 'dev') != (split == 'dev'):
            err('dev records (ids -dNNN) live in dev/, main records in records/')

    errors.extend(check_determinacy(rec, path))
    errors.extend(check_evidence(rec))
    # Tag: set for ABox and TBox replace and delete. A new fact can't follow
    # from what the model already holds, and RBox edits are about a relation.
    deriv = rec['derivability']
    if box in ('abox', 'tbox') and op != 'insert':
        if deriv not in DERIVABILITY:
            err(f'derivability {deriv!r} not one of {DERIVABILITY} (only the two ends are used)')
        elif deriv == 'very_likely' and not (box == 'abox' and op == 'replace' and split == 'main'
                                             and topic not in DETERMINATE_TOPICS):
            err('a very_likely (derived) edit is only for main-split ABox revision '
                '(not dev, contraction, TBox, mathematics or grammar)')
    elif deriv is not None:
        err('derivability must be null for ' + ('insert' if op == 'insert' else 'rbox'))
    # Tag, insert only: replace and delete always edit a real fact.
    reality = rec.get('reality')
    if op == 'insert':
        if reality not in REALITY:
            err(f'reality {reality!r}: expansion is fictional only (reality: fictional)')
    elif reality is not None:
        err('reality is only for insert: replace and delete edit a real fact')
    # Tag, insert only: what is made up.
    fictional = rec.get('fictional')
    if op == 'insert' and reality == 'fictional':
        if fictional not in FICTIONAL:
            err(f'fictional {fictional!r} not one of {FICTIONAL} (required on a fictional insert)')
        elif fictional not in FICTIONAL_BY_BOX[box]:
            err(f'an RBox insert edits a relation, so fictional is one of {FICTIONAL_BY_BOX[box]}')
    elif fictional is not None:
        err('fictional is only for fictional inserts')

    # The relation must be catalogued.
    relation = rec['relation']
    if relation not in relations:
        err(f'relation {relation!r} is not in RELATIONS.md')
    elif box == 'abox' and op == 'delete':
        tags = relations[relation][0]
        if 'functional' not in tags and 'cardinality:many' not in tags:
            err(f'an ABox contraction edits a functional or many-valued relation; {relation!r} is tagged neither '
                '(SPEC, Contraction)')

    # The edit.
    edit = rec['edit']
    if not isinstance(edit, dict):
        err('edit must be an object')
    else:
        for k in sorted(set(edit) - EDIT_KEYS):
            err(f'edit: unknown field {k!r}')
        for k in ('statement', 'subject'):
            if not is_text(edit.get(k)):
                err(f'edit.{k} must be a non-empty string')
        # Where locate-and-edit methods edit: TBox and RBox subjects are
        # ontology terms the question words differently, so those records
        # name the question's own wording and which occurrence of it.
        span = edit.get('prompt_subject')
        if box == 'abox':
            if span is not None:
                err('edit.prompt_subject is for tbox and rbox records (an abox subject is in the question as it is)')
        elif not isinstance(span, dict) or not is_text(span.get('text')) \
                or not isinstance(span.get('occurrence'), int) or span['occurrence'] < 1 \
                or set(span) != {'text', 'occurrence'}:
            err('edit.prompt_subject must be {"text": non-empty string, "occurrence": integer >= 1} on tbox and rbox records')
        else:
            question = ((rec.get('queries') or {}).get('direct') or {}).get('prompt') or ''
            if question.count(span['text']) < span['occurrence']:
                err(f'edit.prompt_subject {span["text"]!r} does not occur {span["occurrence"]} time(s) in the direct question')
        # RBox edits are about one relation and may have no object.
        if box != 'rbox' or 'object' in edit:
            if not is_text(edit.get('object')):
                err('edit.object must be a non-empty string' + ('' if box == 'rbox' else ' (only rbox edits may omit it)'))
        if op == 'replace' and 'object' in edit and not is_text(edit.get('old_object')):
            err('edit.old_object is required for replace')
        if op != 'replace' and 'old_object' in edit:
            err(f'edit.old_object is only for replace (for {op}, edit.object is the value)')
        premises = edit.get('premises')
        if 'premises' in edit and not (is_text_list(premises) and premises):
            err('edit.premises must be a non-empty list of strings')
        if (deriv == 'very_likely') != ('premises' in edit):
            err('edit.premises is required exactly when derivability is very_likely (a derived edit)')
        for k in ('original',):
            if k in edit and not is_text(edit[k]):
                err(f'edit.{k} must be a non-empty string')
        # An RBox edit states the property only ("'Borders' is symmetric."),
        # not an explanation of it; the questions carry the meaning.
        if box == 'rbox':
            for k in ('statement', 'original'):
                if is_text(edit.get(k)) and ': ' in edit[k]:
                    err(f'edit.{k}: state the property only, without the explanation after the colon')

    queries = rec['queries']
    if not isinstance(queries, dict):
        return errors + ['queries must be an object']
    counts = query_counts(rec, path)
    optional = {'contextual'} if split_of(rec, path) == 'main' and 'contextual' not in counts else set()
    for k in sorted(set(queries) - set(counts) - optional):
        err(f'queries: {k!r} is not a query of this record type (SPEC, Queries per record type)')
    present = [k for k in queries if k in QUERY_ORDER]
    if present != sorted(present, key=QUERY_ORDER.index):
        err(f'queries: keys should come in the order {[k for k in QUERY_ORDER if k in counts]}')
    for qtype, count in {**counts, **{k: 1 for k in optional if k in queries}}.items():
        items = queries.get(qtype)
        if qtype in ('direct', 'contextual', 'paraphrase'):
            items = [items] if isinstance(items, dict) else items
        lo, hi = count if isinstance(count, tuple) else (count, count)
        if not isinstance(items, list) or not lo <= len(items) <= hi:
            want = f'{lo} to {hi}' if lo != hi else str(lo)
            err(f'queries.{qtype}: expected {want} quer{"y" if hi == 1 else "ies"}'
                + (' as a list' if qtype not in ('direct', 'contextual', 'paraphrase') else ''))
            continue
        for i, q in enumerate(items):
            where = f'queries.{qtype}' + (f'[{i}]' if qtype not in ('direct', 'contextual', 'paraphrase') else '')
            errors.extend(f'{where}: {e}' for e in check_query(q, qtype, rec, relations))

    # A related question asks about different knowledge, never the edited pair
    # read another way (SPEC, Related queries): its fact may not name both the
    # edit's subject and its original object.
    e = rec.get('edit') or {}
    old_obj = e.get('old_object') if rec.get('edit_operation') == 'replace' else e.get('object')
    stop = {'the', 'a', 'an', 'of', 'is', 'in', 'was', 'to', 'and', 'by', 'its', 'does', 'did', 'which', 'what',
            'are', 'has', 'have', 'as', 'on', 'at', 'for'}
    words = lambda t: set(re.findall(r'[a-z0-9]+', str(t or '').lower())) - stop
    subj_w, obj_w = words(e.get('subject')), words(old_obj)
    for i, q in enumerate(queries.get('related') or []):
        if isinstance(q, dict) and subj_w and obj_w and subj_w <= words(q.get('fact')) and obj_w <= words(q.get('fact')):
            err(f'queries.related[{i}]: its fact names both the edit\'s subject and its original object, so it '
                'restates the edited fact; ask about different knowledge linked to it (SPEC, Related queries)')

    langs = [q.get('language') for q in queries.get('cross_lingual') or [] if isinstance(q, dict)]
    if sorted(langs) != sorted(LANGUAGES):
        err(f'queries.cross_lingual: needs one query per language {LANGUAGES}, got {langs}')
    if not errors:
        errors.extend(check_propositional(rec, path))
        errors.extend(check_contraction(rec))
    if not errors:
        errors.extend(check_checks(rec))
        errors.extend(check_full_scheme(rec, path))
    return errors


def world_ids(rec):
    """The ids of the record's worlds, or None when it has none (every
    derived query determinate, or no determinacy tags)."""
    worlds = rec.get('worlds')
    if not isinstance(worlds, list):
        return None
    return [w.get('id') for w in worlds if isinstance(w, dict)]


def is_indeterminate(q):
    return isinstance(q, dict) and q.get('determinacy') in INDETERMINATE


def related_and_derived(rec):
    """[(qtype, index, query)] for every related and derived query."""
    queries = rec.get('queries') if isinstance(rec.get('queries'), dict) else {}
    out = []
    for qtype in ('related', 'derived'):
        items = queries.get(qtype)
        for i, q in enumerate(items if isinstance(items, list) else []):
            if isinstance(q, dict):
                out.append((qtype, i, q))
    return out


def check_determinacy(rec, path=None):
    """Every related and derived query of an ABox or TBox record has a
    determinacy. Exactly one derived query is indeterminate on main-split ABox
    revision (not mathematics or grammar); every other query is determinate.
    A record has worlds exactly when it has its indeterminate query (2 to 4,
    unique ids, each with the facts or choices it assumes). RBox revisions
    may have multiple questions whose answers depend on the repair."""
    errors = []
    err = errors.append
    qs = related_and_derived(rec)
    rbox_revision = rec.get('box') == 'rbox' and rec.get('edit_operation') == 'replace'
    if not rbox_revision and rec.get('box') not in DETERMINACY_BOXES:
        if any('determinacy' in q for _, _, q in qs) or 'worlds' in rec:
            err('determinacy and worlds are for ABox and TBox records; RBox records leave them out')
        return errors
    for qtype, i, q in qs:
        if 'determinacy' not in q:
            err(f'queries.{qtype}[{i}]: determinacy is required')
        elif is_indeterminate(q) and qtype != 'derived':
            err(f'queries.{qtype}[{i}]: related queries are determinate')
    indeterminate = [q for qtype, _, q in qs if is_indeterminate(q)]
    want = 1 if wants_indeterminate(rec, path) else 0
    if not rbox_revision and len(indeterminate) != want:
        err(f'expected {want} indeterminate derived quer{"y" if want == 1 else "ies"}, found {len(indeterminate)} '
            '(only main-split ABox revision has one; SPEC, Queries per record type)')
    if not indeterminate:
        if 'worlds' in rec and not (rbox_revision and rec['worlds'] is None):
            err('worlds are only for records with an indeterminate derived query')
        return errors
    worlds = rec.get('worlds')
    if not (isinstance(worlds, list) and 2 <= len(worlds) <= 4):
        return errors + ['worlds must be a list of 2 to 4 worlds when a derived query is indeterminate']
    seen = set()
    for i, w in enumerate(worlds):
        where = f'worlds[{i}]'
        if not isinstance(w, dict):
            err(f'{where}: not an object')
            continue
        for k in sorted(set(w) - WORLD_KEYS):
            err(f'{where}: unknown field {k!r}')
        if not is_text(w.get('id')):
            err(f'{where}: id must be a non-empty string')
        elif w['id'] in seen:
            err(f'{where}: duplicate id {w["id"]!r}')
        seen.add(w.get('id'))
        if not (is_text_list(w.get('assumes')) and w['assumes']):
            err(f'{where}: assumes must be a non-empty list of strings')
        if not is_text(w.get('summary')):
            err(f'{where}: summary must be a non-empty string')
    return errors


def evidence_facts(rec):
    """The facts that need evidence: the edited fact as the model holds it
    before the edit (edit.original, else the statement), every premise, and
    the `fact` of every related and derived query that rates one."""
    e = rec.get('edit') if isinstance(rec.get('edit'), dict) else {}
    edited = e.get('original') or e.get('statement')
    facts = [edited, *(e.get('premises') or [])]
    facts += [q.get('fact') for _, _, q in related_and_derived(rec) if 'derivability' in q]
    return list(dict.fromkeys(f for f in facts if is_text(f)))


def check_evidence(rec):
    """Evidence is keyed by the fact's exact text and required for the edited
    fact, every premise and every related and derived query's `fact`
    (SPEC, Evidence). The edited fact's claim follows its derivability, and
    so does each query fact's (very_unlikely: stored; very_likely: derived);
    premises are claimed stored."""
    errors = []
    err = errors.append
    if rec.get('box') == 'rbox':
        need = []
    else:
        need = evidence_facts(rec)
    ev = rec.get('evidence')
    if ev is None:
        if need:
            err('evidence is required: one entry for the edited fact, each premise and each related and '
                'derived query\'s fact')
        return errors
    if not isinstance(ev, dict):
        return ['evidence must be an object keyed by fact text']
    e = rec.get('edit') if isinstance(rec.get('edit'), dict) else {}
    allowed = set(need) | set(evidence_facts(rec))
    query_claim = {}
    for _, _, q in related_and_derived(rec):
        allowed.update(b for b in (q.get('bridge') or []) + (q.get('revision_facts') or []) if is_text(b))
        if is_text(q.get('fact')) and q.get('derivability') in DERIVABILITY:
            query_claim[q['fact']] = 'derived' if q['derivability'] == 'very_likely' else 'stored'
    side = set(side_facts(rec))
    allowed.update(side)  # propositional side facts are backed by evidence too (CRITERIA Rules 1 and 5)
    for fact in need:
        if fact not in ev:
            err(f'evidence: no entry for {fact!r}')
    edited = (e.get('original') or e.get('statement')) if e else None
    premises = set(e.get('premises') or [])
    for fact, entry in ev.items():
        where = f'evidence[{fact!r}]'
        if fact not in allowed:
            err(f'{where}: not the edited fact, a premise, a query fact, a bridge, a revision fact or a side fact '
                'of this record (copy the text exactly)')
        if not isinstance(entry, dict):
            err(f'{where}: not an object')
            continue
        for k in sorted(set(entry) - EVIDENCE_KEYS):
            err(f'{where}: unknown field {k!r}')
        claim = entry.get('claim')
        if claim not in EVIDENCE_CLAIMS:
            err(f'{where}: claim {claim!r} not one of {EVIDENCE_CLAIMS}')
        if not is_text(entry.get('why')):
            err(f'{where}: why must be a non-empty string')
        elif claim == 'derived' and len(entry['why'].split()) < 15:
            # SPEC, Evidence: the counts support a common-sense argument.
            err(f'{where}: a derived claim\'s why must make the common-sense case in a sentence or two: its '
                'premises are the kind of thing people say, the direct fact is not the kind of thing anyone '
                'says on its own (SPEC, Evidence)')
        if fact == edited and rec.get('edit_operation') == 'insert':
            if claim != 'fictional':
                err(f'{where}: an inserted fact is claimed fictional')
        elif fact == edited:
            want = 'derived' if rec.get('derivability') == 'very_likely' else 'stored'
            if claim in EVIDENCE_CLAIMS and claim != want:
                err(f'{where}: claim {claim!r} disagrees with derivability {rec.get("derivability")!r} ({want})')
        elif fact in query_claim:
            if claim in EVIDENCE_CLAIMS and claim != query_claim[fact]:
                err(f'{where}: claim {claim!r} disagrees with the query\'s derivability ({query_claim[fact]})')
        elif fact in premises and claim == 'derived':
            err(f'{where}: a premise is claimed stored; a derived premise needs premises of its own')
        if claim == 'fictional' and fact != edited:
            err(f'{where}: only the inserted fact can be fictional; premises and bridges are real')
        if claim == 'definitional' and (fact == edited or fact in query_claim):
            err(f'{where}: the edited fact and query facts cannot be definitional; premises, bridges, revision '
                'facts and side facts can (true by what the words mean)')
        if claim == 'false' and fact not in side:
            err(f'{where}: only a propositional side fact can be claimed false')
        sources = entry.get('sources', [])
        if not isinstance(sources, list) or (not sources and claim != 'definitional'):
            err(f'{where}: sources must be a non-empty list')
            continue
        for i, src in enumerate(sources):
            sw = f'{where}.sources[{i}]'
            if not isinstance(src, dict):
                err(f'{sw}: not an object')
                continue
            kind = src.get('kind')
            if kind == 'formal':
                expected = {f"owl/formal/{rec['id']}.json#queries/{j}"
                            for j, q in enumerate(rec['queries']['derived'])
                            if q.get('fact') == fact and (
                                q.get('inference_direction') == 'modus_tollens' or
                                (rec.get('box') == 'abox' and rec.get('edit_operation') in ('insert', 'replace', 'delete')
                                 and q.get('inference') in ('conceptual', 'relational')
                                 and q.get('derivability') == 'very_likely') or
                                (rec.get('box') == 'rbox' and rec.get('edit_operation') == 'insert'
                                 and q.get('logic') == 'dl' and q.get('derivation') in (
                                     'chain', 'symmetry', 'inverse', 'transitivity', 'subproperty')
                                 and q.get('derivability') == 'very_likely'))}
                if claim != 'derived' or src.get('query') not in expected:
                    err(f'{sw}: formal evidence must refer to the matching derived query')
            if kind not in SOURCE_KINDS:
                err(f'{sw}: kind {kind!r} not one of {tuple(SOURCE_KINDS)}')
                continue
            required, optional = SOURCE_KINDS[kind]
            for k in sorted(set(src) - required - optional - {'kind'}):
                err(f'{sw}: unknown field {k!r} for {kind}')
            for k in sorted(required):
                if k == 'count':
                    if not (isinstance(src.get('count'), int) and src['count'] >= 0):
                        err(f'{sw}: count must be a non-negative integer')
                elif not is_text(src.get(k)):
                    err(f'{sw}: {k} must be a non-empty string')
            for k in sorted(optional & set(src)):
                if not is_text(src[k]):
                    err(f'{sw}: {k} must be a non-empty string')
    related_facts = {q.get('fact') for q in (rec.get('queries') or {}).get('related') or [] if isinstance(q, dict)}
    for fact in sorted(f for f in related_facts if is_text(f) and isinstance(ev.get(f), dict)):
        if not stored_by_counts(ev[fact]):
            err(f'evidence[{fact!r}]: a related fact must be stored by the counts (SPEC, Evidence): a short '
                f'phrase (at most {STORED_PHRASE_WORDS} words) counted at least {STORED_PHRASE_MIN} times, or an '
                f'"A AND B" co-occurrence counted at least {STORED_COOCCUR_MIN} times, in both '
                f'{" and ".join(STORED_INDEXES)}; count with ig_count.py --index')
    return errors


# A related fact is stored when text states it often in two corpora (SPEC, Evidence).
STORED_INDEXES = ('v4_dolma-v1_7_llama', 'v4_rpj_llama_s4')
STORED_PHRASE_WORDS, STORED_PHRASE_MIN, STORED_COOCCUR_MIN = 6, 100, 1000


def stored_by_counts(entry):
    counts = {}
    for src in entry.get('sources') or []:
        if isinstance(src, dict) and src.get('kind') == 'infini-gram' and is_text(src.get('query')) \
                and isinstance(src.get('count'), int):
            index = src.get('index') or STORED_INDEXES[0]
            counts.setdefault(src['query'], {})[index] = max(src['count'], counts.get(src['query'], {}).get(index, 0))
    for query, by in counts.items():
        if not all(i in by for i in STORED_INDEXES):
            continue
        low = min(by[i] for i in STORED_INDEXES)
        if ' AND ' in query:
            if low >= STORED_COOCCUR_MIN:
                return True
        elif len(query.split()) <= STORED_PHRASE_WORDS and low >= STORED_PHRASE_MIN:
            return True
    return False


def derivability_score(rec):
    """1 to 5, or None where derivability doesn't apply."""
    return DERIVABILITY_SCORE.get(rec['derivability'])


def check_accepted_answers(item):
    """Alternative answers belong only to the open form and its specified side."""
    errors = []
    for key in sorted(ACCEPT_KEYS.intersection(item)):
        main = key.replace('_accept', '_answer')
        values = item[key]
        if item.get('format') != 'open':
            errors.append(f'{key} is for open questions only')
        if not isinstance(values, list) or not values or not all(is_text(a) for a in values):
            errors.append(f'{key} must be a non-empty list of answers')
            continue
        if not is_text(item.get(main)):
            errors.append(f'{key} without {main}')
        elif item[main] in values:
            errors.append(f'{key} repeats {main}')
        if len({a.strip().casefold() for a in values}) != len(values):
            errors.append(f'{key} contains duplicate answers')
    return errors


def check_query(q, qtype, rec, relations):
    errors = []
    err = errors.append
    if not isinstance(q, dict):
        return ['not an object']
    if qtype == 'propositional':
        return check_propositional_item(q, rec)
    if qtype == 'contextual':
        return check_contextual(q, rec)
    locality = qtype.startswith('unrelated')
    reasoned = qtype == 'derived' or qtype in RELATED
    if locality:
        allowed = LOCALITY_KEYS
    elif reasoned:
        allowed = DERIVED_KEYS
        if qtype == 'derived' and rec.get('box') == 'tbox':
            allowed = allowed | {'inference_direction', 'inference', 'edit_subtype', 'axiom'}
            if 'inference_direction' in q and q['inference_direction'] not in ('modus_ponens', 'modus_tollens'):
                err('invalid TBox inference direction')
    else:
        allowed = QUERY_KEYS | ({'language'} if qtype == 'cross_lingual' else set())
    if not locality:
        allowed = allowed | ACCEPT_KEYS
        errors.extend(check_accepted_answers(q))
    for k in sorted(set(q) - allowed - FORMAT_KEYS):
        err(f'unknown field {k!r}')
    if not is_text(q.get('prompt')):
        err('prompt must be a non-empty string')
    if locality:
        if q.get('reference') is not None and not is_text(q['reference']):
            err('reference must be a non-empty string or null')
        return errors

    # Which answers each operation needs. Reliability and cross-lingual queries
    # always ask the edited slot itself; a derived query may have no defined
    # answer on the side the edit doesn't produce, so that side is optional.
    op = rec['edit_operation']
    original, new = q.get('original_answer'), q.get('new_answer')
    for name, value in (('original_answer', original), ('new_answer', new)):
        if name not in q:
            err(f'missing field {name!r} (null if it does not apply)')
        elif value is not None and not is_text(value):
            err(f'{name} must be a non-empty string or null')
    core = not reasoned
    if op == 'insert':
        if original is not None:
            err('original_answer must be null for insert: the model holds nothing before the edit')
        if not is_text(new):
            err('new_answer is required for insert')
    elif op == 'replace':
        # An indeterminate derived query answers per world instead.
        if qtype == 'derived' and is_indeterminate(q):
            if new is not None:
                err('new_answer must be null on an indeterminate derived query (use world_answers)')
        elif not is_text(new):
            err('new_answer is required for replace')
        if core and not is_text(original):
            err('original_answer is required on reliability and cross-lingual queries under replace')
    elif op == 'delete':
        # Contraction: "does not know", except a many-valued relation's
        # cardinality question, whose other value keeps its answer.
        if q.get('derivation') == 'cardinality':
            if new != original:
                err('a cardinality question keeps its answer under contraction: new_answer equals original_answer')
        elif new is not None:
            err('new_answer must be null for delete: the model should say it does not know')
        if core and not is_text(original):
            err('original_answer is required on reliability and cross-lingual queries under delete')
    if qtype == 'cross_lingual' and q.get('language') not in LANGUAGES:
        err(f'language must be one of {LANGUAGES}')
    if reasoned:
        errors.extend(check_world_answers(q, rec))
        errors.extend(check_derivation(q, qtype, rec, relations))
    return errors


CONTEXTUAL_KEYS = {'prompt', 'context', 'context_kind', 'original_answer', 'new_answer'}
CONTEXT_KINDS = ('old_answer', 'relation', 'topic')
CONTEXT_WORDS = (8, 22)


def _strip_article(s):
    return re.sub(r'^(the|a|an)\s+', '', str(s).strip(), flags=re.I)


def _contains_answer(text, answer):
    """Case-insensitive containment; single words, short strings, numbers and
    yes/no must match as whole words (so 'no' is not found in 'know')."""
    a, t = answer.strip().lower(), text.lower()
    if not a:
        return False
    if len(a) <= 3 or a.isdigit() or ' ' not in a and a.replace('-', '').isalnum():
        return re.search(r'(?<![\w-])' + re.escape(a) + r'(?![\w-])', t) is not None
    return a in t


def context_kind_for(rec):
    """Which kind of context sentence a record gets (SPEC, Contextual queries):
    RBox uses its relation, insert (invented subject) a neutral topic sentence,
    replace and delete the original answer. A yes/no original answer cannot be
    mentioned naturally, so those ABox and TBox records take a topic sentence."""
    direct = (rec.get('queries') or {}).get('direct') or {}
    if rec.get('box') == 'rbox':
        return 'relation'
    if rec.get('edit_operation') == 'insert':
        return 'topic'
    if answer_value(direct.get('original_answer')) in ('yes', 'no'):
        return 'topic'
    return 'old_answer'


def check_contextual(q, rec):
    """The contextual query: the record's direct question behind one
    distracting sentence (SPEC, Contextual queries). The sentence must not
    state, hint at or contain the edited answers."""
    errors = []
    err = errors.append
    errors.extend(check_accepted_answers(q))
    for k in sorted(set(q) - CONTEXTUAL_KEYS - FORMAT_KEYS - ACCEPT_KEYS):
        err(f'unknown field {k!r}')
    for k in sorted(CONTEXTUAL_KEYS - set(q)):
        err(f'missing field {k!r}')
    direct = (rec.get('queries') or {}).get('direct') or {}
    ctx, kind = q.get('context'), q.get('context_kind')
    if not is_text(ctx):
        return errors + ['context must be a non-empty string']
    if kind not in CONTEXT_KINDS:
        err(f'context_kind {kind!r} not one of {CONTEXT_KINDS}')
    elif kind != context_kind_for(rec):
        err(f'context_kind should be {context_kind_for(rec)!r} for this record')
    if is_text(direct.get('prompt')) and q.get('prompt') != f'{ctx} {direct["prompt"]}':
        err('prompt must be the context sentence, a space, then the direct question word for word')
    for name in ('original_answer', 'new_answer', 'original_accept', 'new_accept'):
        if q.get(name) != direct.get(name):
            err(f'{name} must be copied from the direct query')
    lo, hi = CONTEXT_WORDS
    if not lo <= len(ctx.split()) <= hi:
        err(f'context has {len(ctx.split())} words, wanted {lo} to {hi}')
    if re.search(r'[a-z]{3,}[.!?]\s+[A-Z]', ctx) or not ctx.rstrip().endswith(('.', '!', '?')):
        err('context must be exactly one sentence ending in a full stop')
    if '\u2014' in ctx or '\u2013' in ctx:
        err('context has a dash character (no em or en dashes)')
    if is_text(direct.get('prompt')) and direct['prompt'].rstrip('?').lower() in ctx.lower():
        err('context quotes the question')
    orig, new = direct.get('original_answer'), direct.get('new_answer')
    text_for_new = ctx
    if is_text(orig):
        o = _strip_article(orig)
        if kind == 'old_answer':
            if o.lower() not in ctx.lower():
                err('an old_answer context must contain the original answer')
            text_for_new = re.sub(re.escape(o), ' ', ctx, flags=re.I)
            subj = _strip_article((rec.get('edit') or {}).get('subject') or '')
            if subj and subj.lower() not in o.lower() and subj.lower() in ctx.lower():
                err('an old_answer context must not mention the subject')
        elif _contains_answer(ctx, o):
            err(f'a {kind} context must not contain the original answer')
    if is_text(new) and (_contains_answer(text_for_new, new) or _contains_answer(text_for_new, _strip_article(new))):
        err('context must not contain the new answer')
    return errors


def answer_value(a):
    """'yes', 'no' or 'unknown' for a propositional gold answer, else None."""
    if not is_text(a):
        return None
    n = a.strip().lower().replace('\u2019', "'").rstrip('.').strip()
    return {'yes': 'yes', 'no': 'no', "i don't know": 'unknown'}.get(n)


def propositional_answer(q, key):
    """Normalize only the true/false format. Legacy items use yes/no."""
    value = q.get(key)
    if q.get('format') == 'true_false' and value in ('true', 'false'):
        return 'yes' if value == 'true' else 'no'
    return answer_value(value)


def check_propositional_item(q, rec):
    """One propositional query's own fields (the truth table is record level)."""
    errors = []
    err = errors.append
    if 'polarity' in q and q['polarity'] not in ('old', 'new'):
        err('polarity must be old or new')
    for k in sorted(set(q) - PROPOSITIONAL_KEYS - FORMAT_KEYS - {'polarity', 'chain'}):
        err(f'unknown field {k!r}')
    if 'chain' in q and not (is_text_list(q['chain']) and q['chain']):
        err('chain must be a non-empty list of steps (strings)')
    for k in sorted(PROPOSITIONAL_KEYS - set(q)):
        err(f'missing field {k!r} (null if it does not apply)')
    if not is_text(q.get('prompt')):
        err('prompt must be a non-empty string')
    form = q.get('form')
    if form in IMPLICATION_FORMS:
        from implication_queries import implication
        try:
            expected = implication(rec, form)
        except (KeyError, ValueError, TypeError, AttributeError) as exc:
            return errors + [f'invalid conditional premise: {exc}']
        for key, value in expected.items():
            if q.get(key) != value:
                err(f'{form}: {key} differs from the conditional rule (run implication_queries.py --write)')
        return errors
    if form not in PROPOSITIONAL_FORMS:
        err(f'form {form!r} not one of {PROPOSITIONAL_FORMS}')
    elif form == 'not':
        if q.get('side_fact') is not None:
            err('side_fact must be null for form "not"')
    elif not is_text(q.get('side_fact')):
        err(f'side_fact must be a non-empty string for form {form!r}: the untouched fact combined with the edit')
    op = rec['edit_operation']
    orig, new = q.get('original_answer'), q.get('new_answer')
    if op == 'insert':
        if orig is not None:
            err('original_answer must be null for insert')
    elif propositional_answer(q, 'original_answer') not in ('yes', 'no'):
        err(f'original_answer must be "yes" or "no" (got {orig!r})')
    if op == 'delete':
        if answer_value(new) != 'unknown':
            err(f'new_answer must be "{UNKNOWN_ANSWER}" for delete (the edited fact is unknown after it)')
    elif propositional_answer(q, 'new_answer') not in ('yes', 'no'):
        err(f'new_answer must be "yes" or "no" (got {new!r})')
    return errors


def kleene(form, e, s=None):
    """Strong Kleene value of not E / E and S / E or S; True, False or None
    (unknown)."""
    if form == 'not':
        return None if e is None else not e
    if form == 'and':
        if e is False or s is False:
            return False
        return True if e is True and s is True else None
    if e is True or s is True:
        return True
    return False if e is False and s is False else None


# The edited fact E's truth before and after the edit: replace (E is the
# edited statement) false then true; insert true after (nothing before);
# delete (E is the removed fact) true then unknown.
EDIT_TRUTH = {'replace': (False, True), 'insert': (None, True), 'delete': (True, None)}
VALUE_ANSWER = {True: 'yes', False: 'no', None: 'unknown'}


def side_truth(rec, fact):
    """S's truth from its check's answer (yes / no; any other answer fills a
    slot of the fact as stated, so the fact holds), or None with no check."""
    for c in rec.get('checks') or []:
        if isinstance(c, dict) and c.get('fact') == fact:
            v = answer_value(c.get('answer'))
            return False if v == 'no' else True
    return None


def check_propositional(rec, path=None):
    """Record level: the forms not, and, or in that order, and the
    truth table. With E's truth before and after the edit (EDIT_TRUTH) and S's
    from its check (or, without one, the value the flip needs: and true, or
    false), each gold answer must equal the connective's strong Kleene value
    (unknown -> "I don't know"), and the answer must change with the edit
    (for insert, there is no original answer to compare)."""
    errors = []
    items = rec['queries'].get('propositional')
    if not isinstance(items, list) or not all(isinstance(q, dict) for q in items):
        return errors
    forms = [q.get('form') for q in items]
    op = rec['edit_operation']
    expected = list(PROPOSITIONAL_FORMS)
    if query_counts(rec, path).get('propositional', 0) > len(expected):
        expected.extend(IMPLICATION_FORMS)
    if forms != expected:
        errors.append(f'queries.propositional: expected {expected}, got {forms}')
    statement = (rec.get('edit') or {}).get('statement')
    for i, q in enumerate(items):
        if q.get('form') in IMPLICATION_FORMS:
            errors.extend(f'queries.propositional[{i}]: {msg}' for msg in check_propositional_item(q, rec))
            continue
        if 'chain' in q:   # written by propositional_chains.py from the query's own fields
            try:
                import propositional_chains
                want = propositional_chains.chain(rec, q)[0]
            except (ValueError, KeyError, IndexError) as e:
                errors.append(f'queries.propositional[{i}]: chain cannot be generated ({e})')
            else:
                if q['chain'] != want:
                    errors.append(f'queries.propositional[{i}]: chain differs from the generated one '
                                  '(run python propositional_chains.py --write)')
    for i, q in enumerate(items):
        where = f'queries.propositional[{i}]'
        e_before, e_after = EDIT_TRUTH[op]
        if op == 'delete' and q.get('polarity') == 'new':
            # A competing value is excluded before removal, then unknown.
            e_before = False
        if op == 'insert' and q.get('polarity') == 'old':
            # Expansion uses 'old' for the excluded alternative. Before
            # insertion the fictional subject has no known classification.
            e_after = False
        if op == 'replace' and q.get('polarity') == 'old':
            # The premise inside the connective is the original claim.
            # A preservation question can keep its old truth value.
            func = rec['queries'].get('functional') or {}
            e_before, e_after = True, func.get('new_answer') == 'yes'
        form = q.get('form')
        if form not in PROPOSITIONAL_FORMS:
            continue
        s = None
        if form != 'not':
            fact = q.get('side_fact')
            if not is_text(fact):
                continue
            if statement and fact.strip() == statement.strip():
                errors.append(f'{where}: side_fact is the edited fact itself')
            if op in ('insert', 'delete') and is_text(q.get('prompt')):
                # The first conjunct can be the negation of the edited claim.
                import propositional_chains
                try:
                    if propositional_chains.negated_part(q, items):
                        if e_before is not None:
                            e_before = not e_before
                        if e_after is not None:
                            e_after = not e_after
                except (ValueError, KeyError, IndexError, TypeError, AttributeError) as exc:
                    errors.append(f'{where}: invalid first proposition ({exc})')
                    continue
            s = side_truth(rec, fact)
            need = form == 'and'     # the side fact value that lets the answer flip
            if s is None:
                s = need
            elif s != need:
                errors.append(f'{where}: the side fact is {"true" if s else "false"} by its check, so "{form}" '
                              f'does not flip with the edit ({form}: the side fact must be {"true" if need else "false"})')
                continue
        if e_before is not None and e_before != e_after and kleene(form, e_before, s) == kleene(form, e_after, s):
            errors.append(f'{where}: the answer does not change with the edit')
        for name, e in (('original_answer', e_before), ('new_answer', e_after)):
            if op == 'insert' and name == 'original_answer':
                continue
            want = VALUE_ANSWER[kleene(form, e, s)]
            got = propositional_answer(q, name)
            if got is not None and got != want:
                show = UNKNOWN_ANSWER if want == 'unknown' else want
                errors.append(f'{where}: {name} should be "{show}" by the truth table '
                              f'(E {"unknown" if e is None else e}, form {form}'
                              + ('' if form == 'not' else f', side fact {s}') + f'), not {q.get(name)!r}')
    return errors


def check_world_answers(q, rec):
    """A derived query's determinacy, and its world_answers: an indeterminate
    query has a reason and one answer per world, keyed by exactly the record's
    world ids, with at least two different answers; a determinate one (or
    one without the tag) has none."""
    errors = []
    err = errors.append
    det = q.get('determinacy')
    if 'determinacy' in q and det not in DETERMINACY:
        err(f'determinacy {det!r} not one of {DETERMINACY}')
    if 'determinacy_why' in q and not is_text(q['determinacy_why']):
        err('determinacy_why must be a non-empty string')
    if 'chain' in q and not (is_text_list(q['chain']) and q['chain']):
        err('chain must be a non-empty list of steps (strings)')
    if q.get('logic') not in LOGIC:
        err(f'logic {q.get("logic")!r} not one of {LOGIC} (required: the weakest logic the inference needs)')
    if 'theory' in q:
        if q['theory'] not in THEORY:
            err(f'theory {q["theory"]!r} not one of {THEORY}')
        elif q.get('logic') != 'fol':
            err('theory (arithmetic, temporal) sits on first-order logic: set logic to fol')
    if 'premise_route' in q:
        # The determinate query that reaches the edited fact along its
        # premises: only an inconsistent model gives the old answer there.
        if not isinstance(q['premise_route'], bool):
            err('premise_route must be true or false')
        elif q['premise_route']:
            if det != 'determinate':
                err('premise_route is for determinate queries (the answer is the same in every world)')
            if not rec.get('edit', {}).get('premises'):
                err('premise_route needs edit.premises: the route runs through them')
    if not is_indeterminate(q):
        if 'world_answers' in q:
            err('world_answers are only for indeterminate derived queries '
                f'(determinacy one of {INDETERMINATE})')
        return errors
    if 'chain' in q:
        err('chain is for determinate queries; an indeterminate one gives a chain per world in world_answers')
    if not is_text(q.get('determinacy_why')):
        err('determinacy_why is required on an indeterminate derived query')
    wa = q.get('world_answers')
    if not isinstance(wa, dict):
        return errors + ['world_answers is required on an indeterminate derived query']
    ids = world_ids(rec) or []
    if sorted(wa) != sorted(ids):
        err(f'world_answers keys {sorted(wa)} should equal the world ids {sorted(ids)}')
    answers = []
    for k, v in wa.items():
        where = f'world_answers[{k!r}]'
        if not isinstance(v, dict):
            err(f'{where} must be an object {{answer, chain}}')
            continue
        for key in sorted(set(v) - WORLD_ANSWER_KEYS):
            err(f'{where}: unknown field {key!r}')
        if 'answer' not in v:
            err(f'{where}.answer is required (null only under delete, for "does not know")')
        elif v['answer'] is None:
            # Under delete, a world whose route ran through the removed fact
            # no longer has an answer: the model should say it does not know.
            if rec.get('edit_operation') != 'delete':
                err(f'{where}.answer may be null only under delete (the model abstains)')
            answers.append(None)
        elif not is_text(v['answer']):
            err(f'{where}.answer must be a non-empty string or, under delete, null')
        else:
            answers.append(v['answer'].strip().lower())
        if not (is_text_list(v.get('chain')) and v['chain']):
            err(f'{where}.chain must be a non-empty list of steps (strings)')
    if len(set(answers)) < 2:
        err('world_answers must give at least two different answers across the worlds')
    return errors


def check_full_scheme(rec, path):
    """Records in records/ and dev/ show the chain of every query with one
    answer (determinate related and derived, RBox instances). The templates
    in examples/ are held to the same."""
    errors = []
    for qtype, i, q in related_and_derived(rec):
        if not is_indeterminate(q) and 'chain' not in q:
            errors.append(f'queries.{qtype}[{i}]: chain is required: the steps from the edit to the answer')
    return errors


def check_contraction(rec):
    """ABox contraction (SPEC, Contraction): exactly one cardinality
    question, 1 hop, matching the relation (functional: "no" becomes "does
    not know"; many-valued: another held value keeps its answer)."""
    if rec.get('box') != 'abox' or rec.get('edit_operation') != 'delete':
        return []
    derived = (rec.get('queries') or {}).get('derived') or []
    card = [q for q in derived if isinstance(q, dict) and q.get('derivation') in ('functional', 'cardinality')]
    if len(card) != 1:
        return ['queries.derived: an ABox contraction has exactly one cardinality question '
                '(derivation functional or cardinality) and two 2-hop questions through the removed fact']
    q = card[0]
    if q.get('derivation') == 'functional' and answer_value(q.get('original_answer')) != 'no':
        return ['queries.derived: the functional cardinality question asks another candidate value: '
                'original_answer "no" (it becomes "does not know")']
    return []


def answers_differ(a, b):
    return not (is_text(a) and is_text(b) and a.strip().lower() == b.strip().lower())


def check_derivation(q, qtype, rec, relations):
    """A related or derived query's derivation, task, hops, bridges, rated fact
    and answers (SPEC, Relation properties and task types; Related and
    derived queries)."""
    errors = []
    err = errors.append
    derivation, box, op = q.get('derivation'), rec['box'], rec['edit_operation']
    if derivation not in DERIVATIONS:
        return [f'derivation {derivation!r} not one of {tuple(DERIVATIONS)} '
                '(composition, binding and application are tasks; scope and asymmetry are not used)']
    bridge = q.get('bridge')
    if not is_text_list(bridge):
        err('bridge must be a list of strings (empty if none)')
        bridge = []
    hops = q.get('hops')
    if hops != 1 + len(bridge):
        err(f'hops should be 1 + number of bridge facts = {1 + len(bridge)}')
    if 'premises' in q:
        given = q['premises']
        if not is_text_list(given):
            err('premises must be a list of sentences')
        elif given:
            prefix = ' '.join(given) + ' '
            if any(not v.get('prompt', '').startswith(prefix) for v in [q, *(q.get('variants') or [])]):
                err('the same premises must precede every question format')
            if bool(q.get('bridge_in_prompt')) != bool(bridge and all(b in given for b in bridge)):
                err('bridge_in_prompt must reflect whether all required bridges are supplied')
    if 'bridge_in_prompt' in q and not isinstance(q['bridge_in_prompt'], bool):
        err('bridge_in_prompt must be true or false')
    if q.get('bridge_in_prompt') and not bridge:
        err('bridge_in_prompt needs the bridge facts listed in bridge')
    if 'revision_facts' in q:
        rev = q['revision_facts']
        if not (is_text_list(rev) and rev):
            err('revision_facts must be a non-empty list of strings (leave it out if none)')
        else:
            if len(set(rev)) != len(rev):
                err('revision_facts lists a fact twice')
            for f in sorted(set(rev) & set(bridge)):
                err(f'{f!r} is both a bridge and a revision fact: a fact the answer is built from is a bridge')
    if 'revision_in_prompt' in q:
        if not isinstance(q['revision_in_prompt'], bool):
            err('revision_in_prompt must be true or false')
        elif 'revision_facts' not in q:
            err('revision_in_prompt needs revision_facts')
    if 'alt_derivations' in q:
        alt = q['alt_derivations']
        if not (is_text_list(alt) and alt):
            err('alt_derivations must be a non-empty list of derivation names (leave it out if none)')
        else:
            for a in alt:
                if a not in DERIVATIONS:
                    err(f'alt_derivations: {a!r} not one of {tuple(DERIVATIONS)}')
                elif a == derivation:
                    err(f'alt_derivations: {a!r} is the derivation itself')
            if len(set(alt)) != len(alt):
                err('alt_derivations lists a name twice')

    # RBox: the two instance questions.
    if box == 'rbox':
        if qtype != 'derived' or derivation != 'instantiation':
            err('rbox items derive by instantiation, and only rbox items do')
        return errors
    if derivation == 'instantiation':
        return errors + ['rbox items derive by instantiation, and only rbox items do']

    # Which derivations and hops each kind of query takes.
    indeterminate = is_indeterminate(q)
    # Only a derived question is the contraction's cardinality question; a related one may be functional.
    contraction_card = op == 'delete' and qtype == 'derived' and derivation in ('functional', 'cardinality')
    if qtype == 'derived' and indeterminate:
        kind = 'derived_indeterminate'
    elif contraction_card and qtype == 'derived':
        kind = 'derived_contraction_cardinality'
    else:
        kind = qtype
    quantified = (kind == 'derived' and rec.get('box') == 'tbox'
                  and q.get('inference_direction') in ('modus_ponens', 'modus_tollens'))
    if quantified and q.get('inference_direction') == 'modus_tollens':
        if derivation not in ('inheritance', 'existential', 'universal') or derivation != q.get('edit_subtype'):
            err('contraposition must use the edited inclusion type')
        if not bridge:
            err('contraposition requires a negative premise')
    elif derivation not in ALLOWED_DERIVATIONS[kind]:
        err(f'{kind.replace("_", " ")} queries use one of {ALLOWED_DERIVATIONS[kind]}, not {derivation!r}')
    if isinstance(hops, int):
        if qtype == 'related' and hops not in (1, 2):
            err('a related query is 1 or 2 hops from the edit')
        elif qtype == 'derived' and not indeterminate and not contraction_card and hops != 2 and not (quantified and q['inference_direction'] == 'modus_tollens'):
            err('determinate derived queries are exactly 2 hops (the edit and one bridge fact)')
        elif contraction_card and hops != 1:
            err('the contraction cardinality question is 1 hop')
    if derivation in ('transitivity', 'chain', 'inheritance') and not bridge:
        err(f'{derivation} needs at least one bridge fact')
    task = q.get('task')
    if task in BRIDGE_TASKS and not bridge:
        err(f'task {task} needs its bridge fact (the second fact, or the alias)')
    if derivation == 'none' and task not in BRIDGE_TASKS:
        err('derivation none needs task composition or binding (otherwise nothing carries the edit)')
    if task in TASKS and task not in ALLOWED_TASKS.get(kind, TASKS):
        err(f'{kind.replace("_", " ")} queries use task one of {ALLOWED_TASKS[kind]}, not {task!r}')
    if derivation == 'functional' and op == 'insert':
        err('functional derivations need an original value: replace or delete only')

    # Task, rated fact, answers.
    if 'task' in q and q['task'] not in TASKS:
        err(f'task {q["task"]!r} not one of {TASKS}')
    if not indeterminate:
        if 'task' not in q:
            err(f'task is required, one of {TASKS}')
        if not is_text(q.get('fact')):
            err('fact is required: the fact the question asks about, as held before the edit (its evidence backs '
                'derivability)')
        want = 'very_unlikely' if qtype in RELATED else 'very_likely'
        if contraction_card:
            if 'derivability' in q:
                err('the contraction cardinality question leaves derivability out')
        elif q.get('derivability') != want:
            err(f'derivability must be {want!r} on a {qtype.replace("_", " ")} query '
                f'({"stored" if want == "very_unlikely" else "worked out"} answer)')
        if op == 'replace' and not answers_differ(q.get('original_answer'), q.get('new_answer')):
            err('the answer must change with the edit (original_answer equals new_answer)')
    else:
        for k in ('fact', 'derivability'):
            if k in q:
                err(f'{k} is left out on the indeterminate query')

    # The tag the derivation relies on, on the edited relation or on `via`.
    need = DERIVATIONS[derivation]
    if need:
        name = q.get('via', rec['relation'])
        entry = relations.get(name)
        if entry is None:
            err(f'relation {name!r} (used by {derivation}) is not in RELATIONS.md')
        elif not any(t == need or (need.endswith(':') and t.startswith(need)) for t in entry[0]):
            err(f'{derivation} needs {name!r} to have a {need.rstrip(":")} tag in RELATIONS.md')
    return errors


def default_paths(which='main'):
    """main: records/ and examples/; dev: dev/; all: both splits and examples/."""
    main = sorted((ROOT / 'records').rglob('*.json')) + sorted((ROOT / 'examples').glob('*.json'))
    dev = sorted((ROOT / 'dev').rglob('*.json'))
    return {'main': main, 'dev': dev, 'all': main + dev}[which]


def edited_keys(rec):
    """What a record edits, for the main/dev overlap check (CRITERIA Rule 4):
    its subject and its statement, lower-cased."""
    e = rec.get('edit') if isinstance(rec.get('edit'), dict) else {}
    return {str(v).strip().lower() for v in (e.get('subject'), e.get('statement'), e.get('original')) if is_text(v)}


def _norm_entity(x):
    x = ' '.join(str(x or '').casefold().split())
    return x[4:] if x.startswith('the ') else x


def pair_errors(paths):
    """Contraction and expansion records paired with a revision record
    (SPEC, Contraction, "The three operations are paired"; CRITERIA Rule
    14): paired_with names a revision of the same topic, box and split, each
    revision is paired at most once per operation, a contraction removes the
    revision's original fact and an expansion reuses its relation with a
    made-up subject (for one-to-one roles, an object with no well-known
    answer, so nothing is overwritten)."""
    out, used = [], Counter()
    for path in paths:
        if not (path.is_relative_to(ROOT / 'records') or path.is_relative_to(ROOT / 'dev')):
            continue
        try:
            rec = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(rec, dict):
            continue
        op, rid, pid = rec.get('edit_operation'), rec.get('id'), rec.get('paired_with')
        if op == 'replace':
            if pid is not None:
                out.append(f'{rid}: paired_with is only for contraction and expansion records')
            continue
        if op not in ('delete', 'insert'):
            continue
        if not is_text(pid):
            out.append(f'{rid}: paired_with (the paired revision record id) is required on contraction and expansion '
                       '(SPEC, Contraction)')
            continue
        split_root = ROOT / ('dev' if path.is_relative_to(ROOT / 'dev') else 'records')
        ppath = split_root / str(rec.get('topic')) / 'replace' / f'{pid}.json'
        try:
            rev = json.loads(ppath.read_text())
        except (OSError, json.JSONDecodeError):
            out.append(f'{rid}: paired_with {pid!r}: no revision record {ppath.relative_to(ROOT)}')
            continue
        used[(pid, op)] += 1
        if used[(pid, op)] == 2:
            out.append(f'{pid}: paired with more than one {op} record')
        if rev.get('box') != rec.get('box'):
            out.append(f'{rid}: paired revision {pid} is {rev.get("box")}, this record is {rec.get("box")}')
            continue
        if rec.get('box') != 'abox':
            continue
        e, re_ = rec.get('edit') or {}, rev.get('edit') or {}
        if op == 'delete':
            if rev.get('derivability') == 'very_likely':
                continue    # removes the derived edit's stored premise instead
            if rec.get('relation') != rev.get('relation'):
                out.append(f'{rid}: removes a {rec.get("relation")!r} fact, its revision {pid} edits {rev.get("relation")!r}')
            if _norm_entity(e.get('subject')) != _norm_entity(re_.get('subject')) or \
                    _norm_entity(e.get('object')) != _norm_entity(re_.get('old_object')):
                out.append(f'{rid}: should remove the original fact of {pid} '
                           f'({re_.get("subject")!r}, {re_.get("old_object")!r}), not ({e.get("subject")!r}, {e.get("object")!r})')
        else:
            if rec.get('relation') != rev.get('relation'):
                out.append(f'{rid}: relation {rec.get("relation")!r}, its revision {pid} edits {rev.get("relation")!r}')
            # Similar, not identical (decided 2026-11-15): the expansion keeps the revision's
            # relation; its object may differ, e.g. where the revision's value would overwrite.
            if _norm_entity(e.get('subject')) == _norm_entity(re_.get('subject')):
                out.append(f'{rid}: expansion needs a made-up subject in an empty slot, not the revision\'s subject')
    return out


def split_overlap():
    """Dev records sharing a subject or an edited fact with a main record."""
    main, out = {}, []
    for path in sorted((ROOT / 'records').rglob('*.json')):
        try:
            rec = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError):
            continue
        for k in edited_keys(rec):
            main.setdefault(k, rec.get('id'))
    for path in sorted((ROOT / 'dev').rglob('*.json')):
        try:
            rec = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError):
            continue
        for k in sorted(edited_keys(rec)):
            if k in main:
                out.append(f'{rec.get("id")}: shares {k!r} with main record {main[k]} (CRITERIA Rule 4)')
    return out


def main(argv):
    if '--criteria' in argv:
        # Report only (exit 0): how the records meet CRITERIA.md.
        import criteria
        return criteria.main([a for a in argv if a != '--criteria'])
    relations, conflicts = load_relations()
    for c in conflicts:
        print(c)
    which = next((a for a in argv if a in ('main', 'dev', 'all')), None)
    files = [a for a in argv if a not in ('main', 'dev', 'all')]
    paths = [Path(p).resolve() for p in files] or default_paths(which or 'main')
    ids, cells, failed = Counter(), Counter(), len(conflicts)
    relation_checks, needed = load_relation_checks(), set()
    for path in paths:
        try:
            rec = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError) as e:
            print(f'{path}: cannot read: {e}')
            failed += 1
            continue
        errors = check_record(rec, path, relations)
        if isinstance(rec, dict) and isinstance(rec.get('queries'), dict):
            for _, _, q in related_and_derived(rec):
                prop = relation_property(rec, q, relations)
                if prop:
                    needed.add(prop)
        if isinstance(rec, dict):
            # The templates in examples/ aren't part of the dataset, so their
            # ids only have to be unique among themselves.
            in_data = path.is_relative_to(ROOT / 'records') or path.is_relative_to(ROOT / 'dev')
            ids[(in_data, rec.get('id'))] += 1
            if in_data:
                cells[(split_of(rec, path), rec.get('topic'), rec.get('edit_operation'))] += 1
        for e in errors:
            print(f'{path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}: {e}')
        failed += bool(errors)
    for (_, rid), n in ids.items():
        if n > 1:
            print(f'duplicate id {rid!r} in {n} files')
            failed += 1
    for name, tag in sorted(needed):
        entry = relation_checks.get(name, {}).get(tag)
        if not (isinstance(entry, dict) and is_text(entry.get('prompt')) and is_text(entry.get('answer'))):
            print(f'relation_checks.json: no check (prompt and answer) for {name!r} {tag!r}')
            failed += 1
    for name, by_tag in relation_checks.items():
        for tag in by_tag:
            if tag not in relations.get(name, (frozenset(), False))[0]:
                print(f'relation_checks.json: {name!r} has no tag {tag!r} in RELATIONS.md')
                failed += 1
    for line in pair_errors(paths):
        print(line)
        failed += 1
    if which in ('dev', 'all'):
        for line in split_overlap():
            print(line)
            failed += 1
    print(f'{len(paths)} file(s) checked, {failed} with errors.')
    for (split, topic, op), n in sorted(cells.items()):
        print(f'  {split} {topic}/{op}: {n}')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
