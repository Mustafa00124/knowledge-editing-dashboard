#!/usr/bin/env python3
"""Draft the formal encoding (owl/formal/<id>.json) of a revamp record
(TEMPLATES.md v1.1) from its fields.

    venvs/easyedit_venv/bin/python datasets/SidsDataset/owl/encode_record.py geography-replace-0001 ...
    ... --force      overwrite an existing file (default: refuse, so hand work survives)
    ... --stdout     print instead of writing

What it builds (schema: owl/README.md):

  entities    from the edit, the bridge sentences, the questions' answers and
              the CONCEPTS.md values a class axiom names
  original / edit
              ABox concept assertion  a : C        ABox role assertion  R(a, b)
              belief set revision     R(a, b) (the derived fact)
              TBox  the class axiom (the replaced CONCEPTS.md axiom, then the record's)
              RBox  the property axiom (the replaced one is read off old_object)
  concepts    the classes whose CONCEPTS.md axioms owl/concepts.py imports, and
              the axiom a TBox edit replaces ("except")
  background  bridges (firm), class memberships (firm), the question's
              presuppositions (firm), the stored original-world conclusion of
              each question (`fact`, given up after the edit), the premises
  queries     one per derived item: the item's `axiom` gives the claim (ask or
              find), `given` carries a conditional's supposition, `worlds` the
              repairs that keep it
  worlds      premise revision: one per repair, the premise that gives way
  functional  the functional question's claim

Expansion (insert) records (InsertEncoder below): nothing is stored about the made-up
parts, so `original` is empty, the post state is the edit plus everything the edit
itself states (`edit.states`: one-to-one anchors, a made-up member's filler;
`edit.members`: the made-up class's members), and every query is checked before the
edit as well: the made-up entities are unknown, so no claim may be entailed (the
reasoner's pre check expects "not entailed" for a null original answer). A fact
stated in a question's prompt (a made-up relation's instance, a member given in the
prompt) is the query's `given`; real bridges are firm background. Edit fields read:

  states    [{"relation", "sentence", "placeholder"?}]  sentences the edit states
            (placeholder: the object is an unnamed individual, e.g. a dry season
            that a universal axiom then pins to its value)
  parent    TBox: the real parent of the made-up class (axiom: "MadeUpClass ⊑ ...")
  members   TBox: made-up members the edit places in the class
  alternatives  TBox, find questions: the other values the forced choice offers

Contraction (delete) records are drafted from the paired revision encoding
(draft_contraction below): the original stays, the edit is dropped, the stored
original-world conclusions the revision overrode (`gives_up`) go, a premise
world adds nothing (giving a premise up does not assert its negation), and the
`fol` edit is emptied. The bridges are copied as they are, so a contraction
record whose questions run through the OLD value's bridges (a chain through the
old country) needs those bridges added by hand; the draft says so in `todo`.
Records whose questions are the revision's own (TBox members, RBox instances)
come out complete.

Anything it cannot translate is left out and listed in the file's `todo`
(encode_check.py and reason.py report a non-empty todo as a problem); finish
those by hand following owl/README.md and delete the entry. It refuses to
overwrite an existing file unless --force.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import dlsyntax as D  # noqa: E402
import concepts as CP  # noqa: E402
import relations as RL  # noqa: E402

# Sentence templates per relation: group a is the subject, b the object. A
# sentence none of them reads is a todo, never a guess.
PHRASES = {
    'capital_of': [r'(?P<a>.+) is the capital of (?P<b>.+)'],
    'has_capital': [r'The capital of (?P<a>.+) is (?P<b>.+)', r"(?P<a>.+)'s capital is (?P<b>.+)"],
    'largest_city_of': [r'(?P<a>.+) is the largest city of (?P<b>.+)'],
    'has_largest_city': [r'The largest city of (?P<a>.+) is (?P<b>.+)'],
    'stands_in': [r'(?P<a>.+) stands in (?P<b>.+)'],
    'on_river': [r'(?P<a>.+) lies on (?P<b>.+)'],
    'drains_into': [r'(?P<a>.+) drains into (?P<b>.+)'],
    'in_drainage_basin_of': [r'(?P<a>.+) lies in the drainage basin of (?P<b>.+)',
                             r'(?P<a>.+) lies in the (?P<b>.+) drainage basin'],
    'in_time_zone': [r'(?P<a>.+) is in (?P<b>.+)'],
    'located_in': [r'(?P<a>.+) is located in (?P<b>.+)', r'(?P<a>.+) is in (?P<b>.+)'],
    'has_currency': [r"(?P<a>.+)'s currency is (?P<b>.+)", r'(?P<a>.+) uses (?P<b>.+)'],
    'drives_on': [r'In (?P<a>.+), traffic drives on the (?P<b>.+)'],
    'enclave_within': [r'(?P<a>.+) is an enclave within (?P<b>.+)'],
    'borders': [r'(?P<a>.+) borders (?P<b>.+)'],
    'erupts': [r'(?P<a>.+) erupts (?P<b>.+?)(?: lava)?'],
    'dry_season_in': [r"(?P<a>.+)'s dry season is (?P<b>.+)"],
    # made-up relations (RELATIONS.md, expansion records)
    'reed_pledged_to': [r'(?P<a>.+) is reed-pledged to (?P<b>.+)'],
    'mere_warden_of': [r'(?P<a>.+) is the mere-warden of (?P<b>.+)'],
    'mere_warded_by': [r'(?P<a>.+) is mere-warded by (?P<b>.+)'],
    'skiff_bound_to': [r'(?P<a>.+) is skiff-bound to (?P<b>.+)'],
    'fen_chartered_to': [r'(?P<a>.+) is fen-chartered to (?P<b>.+)'],
    'sluice_linked_to': [r'(?P<a>.+) is sluice-linked to (?P<b>.+)'],
    'cove_wedded_to': [r'(?P<a>.+) is cove-wedded to (?P<b>.+)'],
    'weir_sworn_to': [r'(?P<a>.+) is weir-sworn to (?P<b>.+)'],
}
NEG_VERBS = {'lie': 'lies', 'border': 'borders', 'stand': 'stands', 'have': 'has'}


def norm(s):
    return D.norm(s)


def camel_words(name):
    return [w.lower() for w in re.findall(r'[A-Z][a-z]*', name)]


def positive(sentence):
    """('X is not the capital of Y.' -> ('X is the capital of Y', True))"""
    s = sentence.strip().rstrip('.')
    m = re.search(r' does not (\w+) ', s)
    if m and m.group(1) in NEG_VERBS:
        return s.replace(m.group(0), f' {NEG_VERBS[m.group(1)]} ', 1), True
    for neg in (' is not ', ' are not '):
        if neg in s:
            return s.replace(neg, neg.replace(' not', ''), 1), True
    return s, False


def parse_sentence(sentence, rel):
    """(a surface, b surface, negated) or None."""
    s, neg = positive(sentence)
    for pat in PHRASES.get(rel, []):
        m = re.fullmatch(pat, s)
        if m:
            return m.group('a').strip(), m.group('b').strip(), neg
    return None


def parse_record_axiom(text):
    """A record's concept `axiom` ('C ⊑ ∃R.{x}', 'C ⊑ ∀R.F', 'C ⊑ D') ->
    (class, kind, role, formal axiom string, filler key or class, filler kind)."""
    m = re.fullmatch(r'\s*(\w+)\s*⊑\s*([∃∀])\s*(\w+)\s*\.\s*(.+?)\s*', text)
    if m:
        cls, q, role, filler = m.groups()
        f, fk, _ = CP.parse_filler(filler)
        kind = 'exist' if q == '∃' else 'univ'
        return cls, kind, role, CP.restriction_axiom(cls, kind, role, f, fk), (f[1:-1] if fk == 'nominal' else f), fk
    m = re.fullmatch(r'\s*(\w+)\s*⊑\s*(\w+)\s*', text)
    if m:
        return m.group(1), 'incl', None, f'{m.group(1)} ⊑ {m.group(2)}', m.group(2), 'class'
    return None


def parse_property_axiom(text):
    """A record's RBox axiom ('capital_of ≡ has_capital⁻', 'Sym(r)', 'a ∘ b ⊑ c',
    'Disjoint(a, b)', 'a ⊑ b') -> formal string, or None."""
    t = text.strip()
    m = re.fullmatch(r'(\w+) ≡ (\w+)⁻', t)
    if m:
        return f'{m.group(1)} ≡ inv({m.group(2)})'
    m = re.fullmatch(r'(Sym|Asym|Trans|Func|InvFunc)\((\w+)\)', t)
    if m:
        return t
    m = re.fullmatch(r'Disjoint\((\w+),\s*(\w+)\)', t)
    if m:
        return f'Disj({m.group(1)}, {m.group(2)})'
    m = re.fullmatch(r'(\w+) ∘ (\w+) ⊑ (\w+)', t)
    if m:
        return f'{m.group(1)} o {m.group(2)} ⊑ {m.group(3)}'
    m = re.fullmatch(r'([a-z]\w*) ⊑ ([a-z]\w*)', t)
    if m:
        return t
    return None


class Encoder:
    def __init__(self, rid):
        self.rid = rid
        self.rec = D.load_record(rid)
        self.rels = RL.load_table()
        self.ctab = CP.load()
        self.nominals = self.ctab['individuals']
        self.entities = {}          # key -> [surfaces] or None
        self.background, self.firm, self.gives_up = {}, [], []
        self.bridge_refs, self.notes, self.todo = {}, [], []
        self.queries, self.worlds, self.premises = [], {}, []
        self.original, self.edit = [], []
        self.classes, self.excepts = set(), []
        self.functional = None
        self.fol_needed = []
        self.cur = 0

    # ------------------------------------------------------------ entities

    def ent(self, surface, key=None):
        """The entity key for a surface (created on first use)."""
        n = norm(surface)
        for k, ss in self.entities.items():
            for s in ss or []:
                ns = norm(s)
                if ns == n or ns + ' zone' == n or n + ' zone' == ns:
                    if n not in {norm(x) for x in ss}:
                        ss.append(surface)
                    return k
        k = key or CP.slug(n)
        if not k or not re.match(r'[a-z]', k):
            k = 'e_' + k
        base, i = k, 2
        while k in self.entities or k in self.rels:
            k = f'{base}_{i}'
            i += 1
        self.entities[k] = [surface]
        return k

    def placeholder(self, key):
        self.entities.setdefault(key, None)
        return key

    def answer(self, text, near=None):
        """The entity key a gold answer string names: an existing entity, a
        CONCEPTS.md value (exact, or one answer a prefix of the other), else
        a new entity. `near` is the key of a bridge object the answer must be
        (Pattern A: the answer is the bridge's object): the answer then
        aliases it when one name's words contain the other's ("the Japanese
        yen" and "the yen")."""
        n = norm(text)
        for k, ss in self.entities.items():
            if any(norm(x) == n for x in ss or []):
                return k
        if near and self.entities.get(near):
            nw = set(n.split())
            for s in self.entities[near]:
                sw = set(norm(s).split())
                if sw <= nw or nw <= sw:
                    self.entities[near].append(text)
                    return near
        for k, v in self.nominals.items():
            if norm(v) == n:
                self.entities.setdefault(k, [v])
                if norm(text) != norm(v):
                    self.entities[k].append(text)
                return k
        for k, v in self.nominals.items():
            nv = norm(v)
            if nv.startswith(n + ' ') or n.startswith(nv + ' '):
                self.entities.setdefault(k, [v])
                self.entities[k].append(text)
                return k
        return self.ent(text)

    def nominal(self, key):
        """Make a CONCEPTS.md value an entity (its surface = its text)."""
        if key not in self.entities and key in self.nominals:
            self.entities[key] = [self.nominals[key]]
        return key

    # ------------------------------------------------------------ helpers

    def add_bg(self, bid, axioms, firm=False, ref=None, give_up=False):
        base, i = bid, 2
        while bid in self.background:
            bid = f'{base}_{i}'
            i += 1
        self.background[bid] = axioms
        if firm:
            self.firm.append(bid)
        if give_up:
            self.gives_up.append(bid)
        if ref:
            self.bridge_refs[bid] = ref
        return bid

    def fail(self, msg):
        if msg not in self.todo:
            self.todo.append(msg)

    def derived(self):
        return self.rec['queries']['derived']

    @staticmethod
    def yn(a):
        n = norm(a) if a is not None else ''
        for w in ('yes', 'no'):          # "North America" starts with "no" but is no answer
            if n == w or n.startswith(w + ' '):
                return w
        return None

    def rel_axiom(self, r, a, b, neg=False):
        return f'{"not " if neg else ""}{r}({a}, {b})'

    def sentence_fact(self, sentence, rel, what):
        """A bridge/premise sentence -> 'R(a, b)' (entities created), or a todo."""
        p = parse_sentence(sentence, rel)
        if p is None:
            self.fail(f'{what}: cannot read {sentence!r} as a {rel} fact (no template in PHRASES)')
            return None
        a, b, neg = p
        return self.rel_axiom(rel, self.ent(a), self.ent(b), neg)

    def class_assertion(self, sentence, cls, what):
        """'Postojna Cave is a karst cave.' -> 'postojna_cave : KarstCave'."""
        m = re.match(r'(.+?) (?:is|are|has|have) ', sentence.strip())
        if not m:
            self.fail(f'{what}: cannot find the subject of {sentence!r}')
            return None
        words = [w for w in camel_words(cls) if w not in ('place', 'country')]
        if words and words[0] not in norm(sentence):
            self.fail(f'{what}: {sentence!r} does not mention {cls} ({words[0]!r}); check the membership by hand')
        return f'{self.ent(m.group(1))} : {cls}'

    # ------------------------------------------------------------ claims

    def negate(self, claim):
        t = D.parse_axiom(claim)
        if t[0] == 'prop':
            return f'not {claim}'
        if t[0] == 'nprop':
            return claim.split('not', 1)[1].strip()
        if t[0] == 'type':
            lhs, rhs = claim.split(':', 1)
            return f'{lhs.strip()} : not ({rhs.strip()})'
        self.fail(f'cannot negate {claim!r}')
        return claim

    def fact_for(self, d, claim, find_fact=None, firm=False):
        """The stored original-world conclusion (`fact`) as a background item
        the edit overrides: the claim when the original answer is yes, its
        negation when no (a find: the role assertion of the original answer)."""
        orig = self.yn(d['original_answer'])
        if find_fact is not None:
            ax = find_fact
        elif orig == 'yes':
            ax = claim
        elif orig == 'no':
            ax = self.negate(claim)
        else:
            self.fail(f'fact of {d["prompt"]!r}: original answer {d["original_answer"]!r} is not yes/no')
            return
        self.add_bg(f'fact_q{self.cur}', ax, give_up=not firm)

    # ------------------------------------------------------------ concept items

    def concept_axiom_of(self, d, where):
        ax = parse_record_axiom(d.get('axiom') or '')
        if ax is None:
            self.fail(f'{where}: cannot read the axiom {d.get("axiom")!r}')
        return ax

    def check_in_concepts(self, formal_axiom, where, allow_edit=False):
        known = {a for c in self.ctab['classes'].values() for a in [x['axiom'] for x in c['axioms']]}
        if formal_axiom not in known and not (allow_edit and formal_axiom in self.edit):
            self.fail(f'{where}: {formal_axiom!r} is not a CONCEPTS.md axiom (nor the record\'s edit)')

    def subject_for(self, d, ca_subject, member_cls, where):
        """The individual a concept question is about; for a TBox edit its
        membership comes from the item's bridge sentence."""
        if ca_subject:
            return ca_subject
        bridge = d.get('bridge') or []
        if not bridge:
            self.fail(f'{where}: a TBox question needs a membership bridge')
            return None
        ax = self.class_assertion(bridge[0], member_cls, where)
        if ax is None:
            return None
        x = ax.split(' : ')[0]
        self.add_bg(f'{x}_member', ax, firm=True, ref=bridge[0])
        return x

    def concept_item(self, i, d, ca_subject=None, member_cls=None, old_cls=None):
        where = f'q{i}'
        self.cur = i
        ax = self.concept_axiom_of(d, where)
        if ax is None:
            return {'q': i, 'not_checked': 'axiom not readable'}
        cls, kind, role, formal, filler, fk = ax
        self.classes.add(cls)
        self.check_in_concepts(formal, where, allow_edit=True)
        x = self.subject_for(d, ca_subject, member_cls or cls, where)
        if x is None:
            return {'q': i, 'not_checked': 'subject unknown (see todo)'}
        yn = self.yn(d['original_answer'])
        q = {'q': i}
        if kind == 'incl':
            claim = f'{x} : {filler}'
            q['ask'] = claim
            self.fact_for(d, claim)
        else:
            if kind == 'univ' and fk == 'nominal':
                # the question asks which value x has, so x has some
                self.add_bg(f'{x}_has_{role}', f'{x} : {role} some Thing', firm=True)
                self.notes.append(f'q{i} presupposes {x} has some {role} (a universal restriction alone does not say a value exists): firm {x}_has_{role}.')
            if fk == 'nominal':
                self.nominal(filler)
            if yn is None:                      # a find: which value does x have?
                orig_k, new_k = self.answer(d['original_answer']), self.answer(d['new_answer'])
                q['find'] = f'{x} {role} ?'
                self.fact_for(d, None, find_fact=f'{role}({x}, {orig_k})')
                if fk == 'nominal' and new_k != filler:
                    self.fail(f'{where}: new answer {d["new_answer"]!r} is not the axiom value {filler!r}: alias or record error')
                if old_cls and kind == 'univ':
                    for a in CP.row_axioms(old_cls, 'universal', role, self.ctab):
                        if a['filler_kind'] == 'nominal' and a['filler'][1:-1] != orig_k:
                            self.fail(f'{where}: original answer {d["original_answer"]!r} is {orig_k!r}, but the old class {old_cls} '
                                      f'has {a["axiom"]!r}: alias them or the record contradicts CONCEPTS.md')
            else:
                claim = f'{x} : {role} value {filler}' if fk == 'nominal' else f'{x} : {role} some {filler}'
                q['ask'] = claim
                self.fact_for(d, claim)
        return q

    # ------------------------------------------------------------ boxes

    def build_ca(self):
        e = self.rec['edit']
        x = self.ent(e['subject'])
        new, old = e['object'], e['old_object']
        self.classes |= {new, old}
        self.original, self.edit = [f'{x} : {old}'], [f'{x} : {new}']
        for i, d in enumerate(self.derived()):
            if d.get('inference') == 'premise':
                self.queries.append(self.conflict_item(i, d, x, new, old))
            else:
                self.queries.append(self.concept_item(i, d, ca_subject=x, member_cls=new, old_cls=old))
        self.worlds_from_conflicts()
        self.functional_ca(x, old)

    def build_tbox(self):
        e = self.rec['edit']
        ax = parse_record_axiom(e.get('axiom') or '')
        if ax is None:
            self.fail(f'edit axiom {e.get("axiom")!r} unreadable')
            return
        cls, kind, role, formal, filler, fk = ax
        self.classes.add(cls)
        # the CONCEPTS.md axiom the edit replaces
        if kind == 'incl':
            old = [a for a in CP.row_axioms(cls, 'inclusion', None, self.ctab)][:1]
        else:
            old = CP.row_axioms(cls, 'existential' if kind == 'exist' else 'universal', role, self.ctab)
        if len(old) != 1:
            self.fail(f'cannot find the single CONCEPTS.md axiom of {cls} that the edit replaces ({len(old)} candidates)')
            return
        o = old[0]['axiom']
        want = norm(e.get('old_object', ''))
        if kind == 'incl':
            have = ' '.join(camel_words(o.split(' ⊑ ')[-1]))
        elif old[0]['filler_kind'] == 'nominal':
            have = norm(self.nominals.get(old[0]['filler'][1:-1], ''))
        else:
            have = ' '.join(camel_words(old[0]['filler']))
        if want and want.replace(' ', '') != have.replace(' ', ''):
            self.fail(f'old_object {e.get("old_object")!r} does not match the replaced CONCEPTS.md axiom {o!r}')
        if fk == 'nominal':
            self.nominal(filler)
            m = re.search(r'(?:value|only) ([a-z0-9_]+)$', o)
            if m:
                self.nominal(m.group(1))
        self.original, self.edit = [o], [formal]
        self.excepts.append(o)
        self.member_cls = cls
        for i, d in enumerate(self.derived()):
            if d.get('inference') == 'premise':
                self.queries.append(self.conflict_item(i, d, None, cls, None))
            else:
                self.queries.append(self.concept_item(i, d, ca_subject=None, member_cls=cls))
        self.worlds_from_conflicts()
        self.functional_tbox(cls, kind, role, o)

    def build_role(self):
        e = self.rec['edit']
        r = self.rec['relation']
        a, b2, b = self.ent(e['subject']), self.ent(e['object']), self.ent(e['old_object'])
        self.original, self.edit = [f'{r}({a}, {b})'], [f'{r}({a}, {b2})']
        for i, d in enumerate(self.derived()):
            self.queries.append(self.role_item(i, d, r, a, b2))
        self.functional_role(r, a, b)

    def question_relation(self, d, r):
        """The relation a relational question asks about, from the item's axiom."""
        ax = d.get('axiom') or ''
        m = re.fullmatch(r'(\w+) ∘ (\w+) ⊑ (\w+)', ax)
        if m:
            return 'chain', m.groups()
        m = re.fullmatch(r'(\w+) ≡ (\w+)⁻', ax)
        if m:
            return 'inverse', m.groups()
        m = re.fullmatch(r'(\w+) ⊑ (\w+)', ax)
        if m:
            return 'sub', m.groups()
        return None, None

    def role_item(self, i, d, r, a, b2):
        where = f'q{i}'
        self.cur = i
        self.last_bridge = None
        kind, parts = self.question_relation(d, r)
        yn = self.yn(d['original_answer'])
        q = {'q': i}
        bridges = d.get('bridge') or []
        if kind == 'inverse':
            s = next((x for x in parts if x != r), None)
            if yn is not None or s is None:
                self.fail(f'{where}: a yes/no inverse question on an assertion edit needs hand encoding')
                return {'q': i, 'not_checked': 'see todo'}
            q['find'] = f'{b2} {s} ?'
            orig_k = self.answer(d['original_answer'])
            self.answer(d['new_answer'])
            self.fact_for(d, None, find_fact=f'{s}({b2}, {orig_k})')
            return q
        if kind == 'sub':
            s = parts[1]
            if yn is None:
                q['find'] = f'{a} {s} ?'
                orig_k = self.answer(d['original_answer'])
                self.answer(d['new_answer'])
                self.fact_for(d, None, find_fact=f'{s}({a}, {orig_k})')
            else:
                claim = self.claim_from_fact(d, s, where)
                if claim:
                    q['ask'] = claim
                    self.fact_for(d, claim)
            return q
        if kind == 'chain':
            first, second, target = parts
            for bi, sent in enumerate(bridges):
                if parse_sentence(sent, second) is None and yn is None and len(bridges) == 1:
                    # Pattern A with an unreadable bridge sentence: S(b', answer)
                    fact = self.rel_axiom(second, b2, self.answer(d['new_answer']))
                    self.notes.append(f'q{i} bridge {sent!r} is encoded structurally as {fact} (Pattern A: the answer is its object).')
                else:
                    fact = self.sentence_fact(sent, second, f'{where} bridge {bi + 1}')
                if fact:
                    self.add_bg(f'bridge_q{self.cur}', fact, firm=True, ref=sent)
                    self.last_bridge = fact
            near = D.parse_axiom(self.last_bridge)[3] if getattr(self, 'last_bridge', None) and len(bridges) == 1 else None
            if yn is None:
                q['find'] = f'{a} {target} ?'
                orig_k = self.answer(d['original_answer'])
                self.answer(d['new_answer'], near=near)
                self.fact_for(d, None, find_fact=f'{target}({a}, {orig_k})')
            else:
                claim = self.claim_from_fact(d, target, where)
                if claim:
                    q['ask'] = claim
                    self.fact_for(d, claim)
            return q
        self.fail(f'{where}: derivation {d.get("derivation")!r} with axiom {d.get("axiom")!r} not supported')
        return {'q': i, 'not_checked': 'see todo'}

    def claim_from_fact(self, d, rel, where):
        """A yes/no claim 'R(a, b)' read off the item's fact sentence (its
        negation stripped), with R the relation the question asks."""
        # the chain's target, else the relations above the record's own
        # (a transitivity question about drains_into asks the basin relation)
        for r in [rel] + list(self.rels.get(self.rec['relation'], {}).get('sub', [])):
            p = parse_sentence(d['fact'], r)
            if p is not None:
                if self.rec['box'] == 'abox' and self.yn(d['original_answer']) == 'yes' and self.yn(d['new_answer']) == 'no' \
                        and not self.rels.get(r, {}).get('functional'):
                    self.fail(f'{where}: the answer flips yes to no on {r}, which is not functional: it needs an exclusivity '
                              f'presupposition at the grain asked (a firm axiom, by hand)')
                return self.rel_axiom(r, self.ent(p[0]), self.ent(p[1]))
        self.fail(f'{where}: cannot read the fact {d["fact"]!r} as a {rel} claim')
        return None

    # ------------------------------------------------------------ RBox

    def old_property_axiom(self, e):
        """The property axiom the edit replaces, read off old_object (and
        the relation table); None when it cannot be read."""
        r = self.rec['relation']
        old = (e.get('old_object') or '').strip()
        m = re.match(r'inverse of (\w+)', old)
        if m:
            return f'{r} ≡ inv({m.group(1)})'
        m = re.match(r'subproperty of (\w+)', old)
        if m:
            return f'{r} ⊑ {m.group(1)}'
        m = re.match(r'(not )?(symmetric|asymmetric|transitive)\b', old)
        if m and not m.group(1):
            return {'symmetric': f'Sym({r})', 'asymmetric': f'Asym({r})', 'transitive': f'Trans({r})'}[m.group(2)]
        m2 = re.search(r'inverse of (\w+)', old)
        if m and m.group(1) and m2:
            return f'{r} ≡ inv({m2.group(1)})'     # "not symmetric (inverse of X)": the inverse reading goes
        return None

    def build_rbox(self):
        e = self.rec['edit']
        r = self.rec['relation']
        new = parse_property_axiom(e.get('axiom') or '')
        if new is None:
            self.fail(f'edit axiom {e.get("axiom")!r} unreadable')
            return
        old = self.old_property_axiom(e)
        if old is None:
            self.fail(f'cannot read the replaced axiom from old_object {e.get("old_object")!r}; write it as "original"')
        # a chain record states the old axiom in `original`
        orig_text = (e.get('original') or '').strip()
        mo = re.fullmatch(r'(\w+) ∘ (\w+) ⊑ (\w+)', orig_text)
        if mo:
            old = f'{mo.group(1)} o {mo.group(2)} ⊑ {mo.group(3)}'
            self.todo = [t for t in self.todo if 'cannot read the replaced axiom' not in t]
        self.original = [old] if old else []
        self.edit = [new]
        self.notes.append(f'RBox edit: the replaced axiom {old!r} is read off old_object; the property table of RELATIONS.md is the rest of the signature.')
        for i, d in enumerate(self.derived()):
            self.queries.append(self.rbox_item(i, d, r))

    def rbox_item(self, i, d, r):
        where = f'q{i}'
        self.cur = i
        kind, parts = self.question_relation(d, r)
        bridges = d.get('bridge') or []
        if kind == 'inverse':
            rel_q, rel_b = r, (parts[1] if parts[0] == r else parts[0])
            if parts[0] == parts[1]:
                rel_b = r
        elif kind == 'chain':
            rel_q = parts[2]
        elif kind == 'sub':
            rel_q = parts[1]
        else:
            self.fail(f'{where}: axiom {d.get("axiom")!r} not supported')
            return {'q': i, 'not_checked': 'see todo'}
        if self.yn(d['original_answer']) is None:
            self.fail(f'{where}: an RBox question is asked as an instance (yes/no)')
            return {'q': i, 'not_checked': 'see todo'}
        if kind == 'inverse':
            for sent in bridges:
                f = self.sentence_fact(sent, rel_b, f'{where} bridge')
                if f:
                    self.add_bg(f'bridge_q{self.cur}', f, firm=True, ref=sent)
        elif kind == 'chain':
            for sent, rel in zip(bridges, (parts[0], parts[1])):
                f = self.sentence_fact(sent, rel, f'{where} bridge')
                if f:
                    self.add_bg(f'bridge_q{self.cur}', f, firm=True, ref=sent)
        elif kind == 'sub':
            for sent in bridges:
                f = self.sentence_fact(sent, parts[0], f'{where} bridge')
                if f:
                    self.add_bg(f'bridge_q{self.cur}', f, firm=True, ref=sent)
        claim = self.claim_from_fact(d, rel_q, where)
        q = {'q': i}
        if claim:
            q['ask'] = claim
            self.fact_for(d, claim)
        return q

    # ------------------------------------------------------------ premise revision

    def build_premise(self):
        e = self.rec['edit']
        r = self.rec['relation']
        a, b2, b = self.ent(e['subject']), self.ent(e['object']), self.ent(e['old_object'])
        self.original, self.edit = [f'{r}({a}, {b})'], [f'{r}({a}, {b2})']
        sents = e.get('premises') or []
        kind, parts = self.question_relation(self.derived()[0], r)
        if kind != 'chain' or len(sents) != 2:
            self.fail('belief set revision needs two premises and a chain axiom R ∘ S ⊑ T')
            return
        rels = (parts[0], parts[1])
        axs = []
        for n, (sent, rel) in enumerate(zip(sents, rels), 1):
            ax = self.sentence_fact(sent, rel, f'premise {n}')
            axs.append(ax)
            if ax:
                self.add_bg(f'premise_{n}', ax, ref=sent)
                self.premises.append(f'premise_{n}')
        self.prem = axs
        self.prem_sent = sents
        for i, d in enumerate(self.derived()):
            self.queries.append(self.premise_item(i, d, r, rels, axs))
        # one world per repair: the premise that gives way, and the value
        # its relation keeps (a placeholder, so rules can fire on it)
        for n, ax in enumerate(axs, 1):
            if not ax:
                continue
            t = D.parse_axiom(ax)
            ph = self.placeholder(f'{t[2]}_{t[1]}_other')
            self.worlds[f'w{n}'] = {'note': f'premise {n} gives way: {sents[n - 1]}',
                                    'gives_up': [f'premise_{n}'], 'adds': [f'{t[1]}({t[2]}, {ph})']}
        f = self.func_rec()
        if f:
            self.functional = {'ask': self.original[0]}
            if f.get('reason') in ('exclusive', 'cardinality'):
                self.reason_note(f, 'functional')
            elif f.get('reason') == 'functional' and not self.rels.get(r, {}).get('functional'):
                self.fail(f'functional reason but {r} is not tagged functional in RELATIONS.md')

    def premise_item(self, i, d, r, rels, axs):
        where = f'q{i}'
        self.cur = i
        q = {'q': i}
        deriv = d.get('derivation')
        if deriv == 'joint':
            if all(axs):
                q['ask'] = list(axs)
            return q if 'ask' in q else {'q': i, 'not_checked': 'see todo'}
        if deriv == 'conditional':
            given = (d.get('bridge') or [None])[0]
            gi = next((n for n, s in enumerate(self.prem_sent) if norm(s) == norm(given or '')), None)
            if gi is None or not all(axs):
                self.fail(f'{where}: the conditional supposition {given!r} is not one of the premises')
                return {'q': i, 'not_checked': 'see todo'}
            other = 1 - gi
            q['given'] = [axs[gi]]
            t = D.parse_axiom(axs[other])
            if self.yn(d['original_answer']) is None:
                q['find'] = f'{t[2]} {t[1]} ?'
                self.answer(d['original_answer'])
                self.answer(d['new_answer'])
            else:
                q['ask'] = axs[other]
            # the repairs that keep the supposition: the worlds not giving up premise gi + 1
            q['worlds'] = [w for w, s in self.worlds_plan() if f'premise_{gi + 1}' not in s]
            return q
        if deriv == 'forward':
            if self.yn(d['original_answer']) is not None:
                q['ask'] = self.edit_claim(old=True)
                if self.yn(d['original_answer']) == 'yes' and self.yn(d['new_answer']) == 'no' \
                        and not self.rels.get(r, {}).get('functional'):
                    self.fail(f'{where}: the answer flips yes to no on {r}, which is not functional: it needs an exclusivity '
                              f'presupposition at the grain asked (a firm axiom, by hand)')
                return q
            self.fol_needed.append(i)
            self.fail(f'{where}: forward question with time arithmetic ("{d["prompt"]}") belongs to Z3: write the fol section')
            return {'q': i, 'not_checked': 'fol (arithmetic): clock times'}
        self.fail(f'{where}: premise derivation {deriv!r} not supported')
        return {'q': i, 'not_checked': 'see todo'}

    def worlds_plan(self):
        return [(f'w{n}', [f'premise_{n}']) for n in (1, 2)]

    def edit_claim(self, old):
        return self.original[0] if old else self.edit[0]

    def conflict_item(self, i, d, x, new_cls, old_cls):
        """A universal conflict question (joint premise question): the two
        stored beliefs are the lava the volcano erupts and that lava's class."""
        where = f'q{i}'
        self.cur = i
        ax = parse_record_axiom(d.get('axiom') or '')
        bridges = d.get('bridge') or []
        if ax is None or ax[1] != 'univ' or d.get('derivation') != 'joint' or len(bridges) != 2:
            self.fail(f'{where}: conflict item shape not supported (needs a universal axiom, joint, two bridge sentences)')
            return {'q': i, 'not_checked': 'see todo'}
        cls, kind, role, formal, filler, fk = ax
        p1 = self.sentence_fact(bridges[0], role, f'{where} conflict premise 1')
        # "Dacite lava is viscous.": the other class's filler on this role, matched by name
        sib = self.ctab['classes'].get(old_cls or '', {}).get('sibling') if old_cls else None
        rival = [a['filler'] for c in (old_cls, sib) if c for a in CP.row_axioms(c, 'universal', role, self.ctab)
                 if a['filler_kind'] == 'class' and a['filler'] != filler]
        m = re.match(r'(.+?) is (.+)$', bridges[1].strip().rstrip('.'))
        p2 = None
        if m and rival:
            cand = [c for c in rival if all(w in norm(bridges[1]) for w in camel_words(c) if w not in ('lava',))]
            if cand:
                subj = re.sub(r' lava$', '', m.group(1))
                p2 = f'{self.ent(subj)} : {cand[0]}'
        if p2 is None:
            self.fail(f'{where}: cannot read {bridges[1]!r} as a class assertion clashing with {filler}')
        if p1 and p2:
            self.add_bg('conflict_1', p1, ref=bridges[0])
            self.add_bg('conflict_2', p2, ref=bridges[1])
            self.conflict_ids = ['conflict_1', 'conflict_2']
        self.classes.add(filler)
        return {'q': i, 'ask': [p1, p2]} if p1 and p2 else {'q': i, 'not_checked': 'see todo'}

    def worlds_from_conflicts(self):
        ids = getattr(self, 'conflict_ids', None)
        if not ids:
            return
        for n, bid in enumerate(ids, 1):
            self.worlds[f'w{n}'] = {'note': f'{bid} gives way: {self.bridge_refs.get(bid)}', 'gives_up': [bid]}

    # ------------------------------------------------------------ functional

    def func_rec(self):
        return self.rec['queries'].get('functional')

    def functional_ca(self, x, old):
        f = self.func_rec()
        if f:
            self.functional = {'ask': f'{x} : {old}'}
            self.reason_note(f, 'disjoint')

    def reason_note(self, f, expect):
        if f.get('reason') != expect and f.get('reason') in ('exclusive', 'cardinality'):
            self.fail(f'functional reason {f["reason"]!r}: the exclusivity at the grain asked is a presupposition to encode by hand (firm axiom)')

    def functional_role(self, r, a, b):
        f = self.func_rec()
        if not f:
            return
        self.functional = {'ask': f'{r}({a}, {b})'}
        if f.get('reason') == 'many_valued':
            # adding a value keeps the old one: it stays after the edit
            self.add_bg('old_value_stays', f'{r}({a}, {b})', firm=True)
            self.notes.append('many_valued: the original value is also a firm background fact, so it is still there after the edit.')
        elif f.get('reason') in ('exclusive', 'cardinality'):
            self.reason_note(f, 'functional')
        elif f.get('reason') == 'functional' and not self.rels.get(r, {}).get('functional'):
            self.fail(f'functional reason but {r} is not tagged functional in RELATIONS.md')

    def functional_tbox(self, cls, kind, role, old_axiom):
        f = self.func_rec()
        if not f:
            return
        if kind in ('exist', 'univ'):
            self.functional = {'ask': old_axiom}      # "Do shield volcanoes have gentle slopes?": the old axiom itself
            return
        # an inclusion: the old parent for a member the question names
        m = re.match(r'(?:Is|Are) (.+?) an? ', f['prompt'])
        subj = m.group(1) if m else None
        old_parent = old_axiom.split(' ⊑ ')[-1]
        example = self.ctab['classes'].get(cls, {}).get('example', '')
        if subj and norm(subj) == norm(example):
            x = self.ent(subj)
            self.add_bg('functional_member', f'{x} : {cls}', firm=True)
            self.functional = {'ask': f'{x} : {old_parent}'}
            self.notes.append(f'functional question: {subj} is the CONCEPTS.md example member of {cls}, so it is a firm member here.')
        else:
            x = self.ent(subj) if subj else None
            self.functional = {'ask': f'{x} : {old_parent}'} if x else None
            self.fail(f'functional question names {subj!r}, which is not a stored member of {cls} in the record or the '
                      f'CONCEPTS.md example ({example!r}): no membership to reason from')

    # ------------------------------------------------------------ assemble

    def build(self):
        rec = self.rec
        if rec['edit_operation'] != 'replace':
            self.fail(f'edit_operation {rec["edit_operation"]!r} not supported (replace only)')
        elif rec.get('revision') == 'set':
            self.build_premise()
        elif rec['box'] == 'abox' and rec.get('assertion') == 'concept':
            self.build_ca()
        elif rec['box'] == 'abox' and rec.get('assertion') == 'role':
            self.build_role()
        elif rec['box'] == 'tbox':
            self.build_tbox()
        elif rec['box'] == 'rbox':
            self.build_rbox()
        else:
            self.fail(f'box {rec["box"]!r} not supported')
        return self.assemble()

    def assemble(self):
        # entities named only in a query
        out = {'id': self.rid}
        entities = {k: (v[0] if v and len(v) == 1 else v) for k, v in self.entities.items()}
        notes = ' '.join(self.notes)
        out['notes'] = ('Drafted by owl/encode_record.py. ' + notes).strip()
        out['entities'] = entities
        out['original'] = self.original
        out['edit'] = self.edit
        if self.premises:
            out['premises'] = self.premises
        if self.classes or self.excepts:
            out['concepts'] = {'classes': sorted(c for c in self.classes if c in self.ctab['classes']),
                               'except': self.excepts}
        out['background'] = self.background
        out['firm'] = self.firm
        if self.gives_up:
            out['gives_up'] = self.gives_up
        if self.worlds:
            out['worlds'] = self.worlds
        if self.bridge_refs:
            out['bridge_refs'] = {k: v for k, v in self.bridge_refs.items()}
        out['queries'] = [q for q in self.queries if q]
        if self.functional is not None:
            out['functional'] = self.functional
        if self.todo:
            out['todo'] = self.todo
        return out


class InsertEncoder(Encoder):
    """Formal encoding of an expansion (insert) record (TEMPLATES 3b)."""

    def read_state(self, st):
        """An edit.states entry -> formal axiom (entities created)."""
        p = parse_sentence(st['sentence'], st['relation'])
        if p is None:
            self.fail(f'state {st["sentence"]!r}: no {st["relation"]} template in PHRASES')
            return None
        a, b, neg = p
        ka = self.ent(a)
        kb = self.placeholder(CP.slug(norm(b))) if st.get('placeholder') else self.ent(b)
        if st.get('placeholder'):
            self.entities[kb] = None
        self.state_objects[st['relation']] = kb
        return self.rel_axiom(st['relation'], ka, kb, neg)

    def states(self):
        out = []
        for st in self.rec['edit'].get('states') or []:
            ax = self.read_state(st)
            if ax:
                out.append(ax)
        return out

    def fact_for(self, *a, **k):          # nothing about a made-up entity is stored
        return None

    def given_from_bridge(self, i, d, sent, rel, what):
        """A bridge sentence that states an instance of a made-up relation: a fact the prompt gives."""
        ax = self.sentence_fact(sent, rel, what)
        return ax

    # ----- ABox role assertion (made-up subject, or subject and object)

    def build_ins_role(self):
        e = self.rec['edit']
        r = self.rec['relation']
        a, b2 = self.ent(e['subject']), self.ent(e['object'])
        self.state_objects = {}
        self.original, self.edit = [], [f'{r}({a}, {b2})'] + self.states()
        for i, d in enumerate(self.derived()):
            self.queries.append(self.ins_role_item(i, d, r, a, b2))

    def ins_role_item(self, i, d, r, a, b2):
        where = f'q{i}'
        self.cur = i
        kind, parts = self.question_relation(d, r)
        yn = self.yn(d['new_answer'])
        bridges = d.get('bridge') or []
        q = {'q': i}
        if kind == 'inverse':
            s = next((x for x in parts if x != r), None)
            if yn is not None or s is None:
                self.fail(f'{where}: a yes/no inverse question on an assertion edit needs hand encoding')
                return {'q': i, 'not_checked': 'see todo'}
            q['find'] = f'{b2} {s} ?'
            self.answer(d['new_answer'])
            return q
        if kind == 'sub':
            s = parts[1]
            if yn is None:
                q['find'] = f'{a} {s} ?'
                self.answer(d['new_answer'])
            else:
                claim = self.claim_from_fact(d, s, where)
                if claim:
                    q['ask'] = claim
            return q
        if kind == 'chain':
            first, second, target = parts
            for bi, sent in enumerate(bridges):
                fact = self.sentence_fact(sent, second, f'{where} bridge {bi + 1}')
                if fact:
                    self.add_bg(f'bridge_q{i}', fact, firm=True, ref=sent)
            if yn is None:
                q['find'] = f'{a} {target} ?'
                self.answer(d['new_answer'])
            else:
                claim = self.claim_from_fact(d, target, where)
                if claim:
                    q['ask'] = claim
            return q
        self.fail(f'{where}: derivation {d.get("derivation")!r} with axiom {d.get("axiom")!r} not supported')
        return {'q': i, 'not_checked': 'see todo'}

    # ----- ABox concept assertion (made-up member of a real class)

    def build_ins_ca(self):
        e = self.rec['edit']
        x = self.ent(e['subject'])
        cls = e['object']
        self.classes.add(cls)
        self.state_objects = {}
        self.original, self.edit = [], [f'{x} : {cls}'] + self.states()
        for i, d in enumerate(self.derived()):
            self.queries.append(self.ins_concept_item(i, d, x, cls))

    def ins_concept_item(self, i, d, x, cls, given=None):
        where = f'q{i}'
        self.cur = i
        ax = parse_record_axiom(d.get('axiom') or '')
        if ax is None:
            self.fail(f'{where}: cannot read the axiom {d.get("axiom")!r}')
            return {'q': i, 'not_checked': 'axiom not readable'}
        c, kind, role, formal, filler, fk = ax
        yn = self.yn(d['new_answer'])
        q = {'q': i}
        if kind == 'incl':
            q['ask'] = f'{x} : {filler}'
        else:
            if fk == 'nominal':
                self.nominal(filler)
            if kind == 'exist' and fk != 'nominal':
                q['ask'] = f'{x} : {role} some {filler}'
            elif kind == 'univ' and fk != 'nominal':
                y = self.state_objects.get(role)
                if y is None:
                    self.fail(f'{where}: a universal question about a made-up member needs the filler stated in edit.states ({role})')
                    return {'q': i, 'not_checked': 'see todo'}
                q['ask'] = f'{y} : {filler}'
            else:
                if kind == 'univ' and not self.state_objects.get(role):
                    # the question presupposes the member has some value
                    self.add_bg(f'{x}_has_{role}', f'{x} : {role} some Thing', firm=True)
                    self.notes.append(f'q{i} presupposes {x} has some {role}: firm {x}_has_{role}.')
                if yn is None:
                    q['find'] = f'{x} {role} ?'
                    self.answer(d['new_answer'])
                    alts = [self.nominal_key(a) for a in self.rec['edit'].get('alternatives') or []]
                    if alts:
                        q['candidates'] = alts
                else:
                    q['ask'] = f'{x} : {role} value {filler}'
        if given:
            q['given'] = given
        return q

    def nominal_key(self, text):
        k = self.answer(text)
        return k

    # ----- TBox (made-up class under a real parent)

    def build_ins_tbox(self):
        e = self.rec['edit']
        ax = parse_record_axiom(e.get('axiom') or '')
        if ax is None:
            self.fail(f'edit axiom {e.get("axiom")!r} unreadable')
            return
        cls, kind, role, formal, filler, fk = ax
        self.new_cls = cls
        if fk == 'nominal':
            self.nominal(filler)
        self.state_objects = {}
        self.original = []
        self.edit = [f'{cls} ⊑ {e["parent"]}', formal]
        self.members = {}
        for name in e.get('members') or []:
            k = self.ent(name)
            self.members[k] = name
            self.edit.append(f'{k} : {cls}')
        self.edit += self.states()
        for i, d in enumerate(self.derived()):
            bridges = d.get('bridge') or []
            given = None
            subj = None
            if bridges:
                m = re.match(r'(.+?) (?:is|are|has|have) ', bridges[0].strip())
                subj = self.ent(m.group(1)) if m else None
            if subj is None:
                self.fail(f'q{i}: a TBox question needs a membership bridge')
                self.queries.append({'q': i, 'not_checked': 'see todo'})
                continue
            if subj not in self.members:
                given = [f'{subj} : {cls}']
                self.bridge_refs[f'q{i}.given.0'] = bridges[0]
            self.queries.append(self.ins_concept_item(i, d, subj, cls, given=given))

    # ----- RBox (made-up relation)

    def build_ins_rbox(self):
        e = self.rec['edit']
        new = parse_property_axiom(e.get('axiom') or '')
        if new is None:
            self.fail(f'edit axiom {e.get("axiom")!r} unreadable')
            return
        self.original, self.edit = [], [new]
        self.state_objects = {}
        self.edit += self.states()
        for i, d in enumerate(self.derived()):
            self.queries.append(self.ins_rbox_item(i, d))

    def ins_rbox_item(self, i, d):
        where = f'q{i}'
        self.cur = i
        ax = (d.get('axiom') or '').strip()
        fresh = self.rec['relation']                   # the made-up relation the edit gives a property
        q = {'q': i}
        given, mode = [], None
        m = re.fullmatch(r'(\w+) ≡ (\w+)⁻', ax)
        mc = re.fullmatch(r'(\w+) ∘ (\w+) ⊑ (\w+)', ax)
        md = re.fullmatch(r'Disjoint\((\w+),\s*(\w+)\)', ax)
        ms = re.fullmatch(r'(\w+) ⊑ (\w+)', ax)
        if m:
            inst_rel, target = m.group(1), m.group(2)
            if m.group(1) == m.group(2):
                target = inst_rel
        elif mc:
            inst_rel, target = mc.group(1), mc.group(3)
        elif md:
            inst_rel, target, mode = md.group(1), md.group(1), 'consistent'
        elif ms:
            inst_rel, target = ms.group(1), ms.group(2)
        else:
            self.fail(f'{where}: axiom {ax!r} not supported')
            return {'q': i, 'not_checked': 'see todo'}
        bridges = d.get('bridge') or []
        fictional = 'fictional' in (self.rels.get(inst_rel, {}).get('reads') or '')
        other = mc.group(2) if mc else (md.group(2) if md else None)
        for bi, sent in enumerate(bridges):
            inst = parse_sentence(sent, inst_rel) if fictional else None
            if inst is not None and sent in {st['sentence'] for st in self.rec['edit'].get('states') or []}:
                continue                     # stated by the edit itself (edit.states), part of the post state
            if inst is not None:             # an instance of the made-up relation: the prompt gives it
                a, b, neg = inst
                given.append(self.rel_axiom(inst_rel, self.ent(a), self.ent(b), neg))
                self.bridge_refs[f'q{i}.given.{len(given) - 1}'] = sent
            elif other:                      # a real bridge: stored, firm background
                f = self.sentence_fact(sent, other, f'{where} bridge {bi + 1}')
                if f:
                    self.add_bg(f'bridge_q{i}', f, firm=True, ref=sent)
            else:
                self.fail(f'{where}: bridge {sent!r} is not an instance of {inst_rel}')
        p = parse_sentence(d['fact'], target)
        if p is None:
            self.fail(f'{where}: cannot read the fact {d["fact"]!r} as a {target} claim')
            return {'q': i, 'not_checked': 'see todo'}
        q['ask'] = self.rel_axiom(target, self.ent(p[0]), self.ent(p[1]))
        if mode:
            q['mode'] = mode
        if given:
            q['given'] = given
        return q

    def build(self):
        rec = self.rec
        if rec['edit_operation'] != 'insert':
            self.fail('InsertEncoder reads insert records only')
        elif rec['box'] == 'abox' and rec.get('assertion') == 'concept':
            self.build_ins_ca()
        elif rec['box'] == 'abox' and rec.get('assertion') == 'role':
            self.build_ins_role()
        elif rec['box'] == 'tbox':
            self.build_ins_tbox()
        elif rec['box'] == 'rbox':
            self.build_ins_rbox()
        else:
            self.fail(f'box {rec["box"]!r} not supported')
        return self.assemble()


def draft_contraction(rid):
    """Draft a contraction encoding from the paired revision encoding (see the
    module docstring)."""
    rec = D.load_record(rid)
    if rec['edit_operation'] != 'delete' or not rec.get('paired_with'):
        raise SystemExit(f'{rid}: not a contraction record with paired_with')
    f = json.loads((D.FORMAL_DIR / f'{rec["paired_with"]}.json').read_text())
    out = {'id': rid, 'notes': 'Drafted by owl/encode_record.py from ' + rec['paired_with'] + ' (contraction): the original goes, nothing is added, every answer is checked not entailed afterwards.'}
    gone = set(f.get('gives_up') or [])
    for k, v in f.items():
        if k in ('id', 'notes', 'gives_up'):
            continue
        out[k] = v
    out['edit'] = []
    out['background'] = {k: v for k, v in (f.get('background') or {}).items() if k not in gone}
    out['firm'] = [k for k in f.get('firm') or [] if k not in gone]
    out['premises'] = f.get('premises')
    if out['premises'] is None:
        out.pop('premises')
    if f.get('worlds'):
        out['worlds'] = {w: {k: v for k, v in spec.items() if k != 'adds'} for w, spec in f['worlds'].items()}
    if 'fol' in f:
        out['fol'] = dict(f['fol'], edit=[])
    todo = ['check that each derived item\'s bridges are the OLD value\'s (the revision encoding holds the new value\'s) and that every stored original-world conclusion follows from the original and the bridges']
    bridges = {b for d in rec['queries']['derived'] for b in d.get('bridge') or []}
    refs = set(out.get('bridge_refs', {}).values()) if not any(isinstance(v, list) for v in out.get('bridge_refs', {}).values()) else set()
    if bridges and not bridges <= refs and rec['box'] == 'abox':
        out['todo'] = todo
    return out


def main(argv):
    force = '--force' in argv
    to_stdout = '--stdout' in argv
    ids = [a for a in argv if not a.startswith('--')]
    if not ids:
        print(__doc__)
        return 2
    for rid in ids:
        if D.load_record(rid)['edit_operation'] == 'delete':
            out = draft_contraction(rid)
        else:
            enc = (InsertEncoder if D.load_record(rid)['edit_operation'] == 'insert' else Encoder)(rid)
            out = enc.build()
        path = D.FORMAL_DIR / f'{rid}.json'
        text = json.dumps(out, ensure_ascii=False, indent=1) + '\n'
        if to_stdout:
            print(text)
        elif path.exists() and not force:
            print(f'{rid}: {path.name} exists, not overwritten (--force)')
            continue
        else:
            path.write_text(text)
            print(f'{rid}: wrote {path.name}' + (f' ({len(out["todo"])} todo)' if out.get('todo') else ''))
        for t in out.get('todo') or []:
            print(f'    todo: {t}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
