#!/usr/bin/env python3
"""Compile CONCEPTS.md into OWL 2: owl/concepts.owl and owl/concepts.json
(the TBox counterpart of relations.py).

    venvs/easyedit_venv/bin/python datasets/SidsDataset/owl/concepts.py

Every class row of CONCEPTS.md becomes class axioms:

    Concept subsumption   C ⊑ P1 ⊑ P2        C ⊑ P1, P1 ⊑ P2
    Existential C ⊑ ∃R.{x}         C ⊑ R value x      (nominal filler)
                C ⊑ ∃R.D           C ⊑ R some D       (class filler)
    Universal   C ⊑ ∀R.F           C ⊑ R only F       (F: class, nominal,
                                   ¬F, F ⊔ G)
    Sibling     C disjoint S       the disjoint sibling
    Parents     p disjoint q       when C and its sibling S have different
                                   direct parents p, q (the "distinguishing
                                   parent" rule of CONCEPTS.md: an
                                   concept subsumption question flips only if the two
                                   parents exclude each other)
    Fillers     F disjoint G       when C and its sibling S have universal
                                   restrictions on one role with different
                                   class fillers F, G (low-viscosity against
                                   viscous lava): a stored filler of the
                                   other kind is then a universal conflict

A nominal `{text}` is one named individual whose key is the text in lower
snake_case (`{June to September}` is `june_to_september`); the text is its
surface for answers. Axioms are written in the formal-file axiom language
(owl/dlsyntax.py), so an encoding can import them by class name:

    "concepts": {"classes": ["ShieldVolcano", ...], "except": ["<axiom string>"]}

`reason.py` adds the axioms of those classes (and their siblings and parent
disjointness) to every knowledge base of the record except the listed ones;
`except` names the axiom a TBox edit replaces, so it is absent after the edit.

Cells the compiler cannot read (a described individual such as "the state it
lies within", an uncatalogued role) are listed under `problems` in
concepts.json, not guessed.

`axioms_for(classes)` and `individuals_of(axioms)` are shared with reason.py,
encode_record.py and dlsyntax.py.
"""
import json
import re
import sys
import types
import unicodedata
from pathlib import Path

OWL_DIR = Path(__file__).resolve().parent
DATASET = OWL_DIR.parent
sys.path.insert(0, str(OWL_DIR))
sys.path.insert(0, str(DATASET))

SOURCE = DATASET / 'CONCEPTS.md'
JSON_PATH = OWL_DIR / 'concepts.json'
OWL_PATH = OWL_DIR / 'concepts.owl'
CLS_IRI = 'http://sids.dataset/cls#'
IND_IRI = 'http://sids.dataset/ind#'


def slug(text):
    """'Mount Hood' -> 'mount_hood'; accents dropped, punctuation to _."""
    t = unicodedata.normalize('NFKD', str(text))
    t = ''.join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z0-9]+', '_', t).strip('_')


# ---------------------------------------------------------------- cell parsing

def strip_comments(cell):
    """Drop parenthesised remarks ("(in the war)") but keep parenthesised
    expressions (those holding a nominal, a backticked name or ⊔)."""
    def keep(m):
        inner = m.group(1)
        return m.group(0) if re.search(r'[{`⊔]', inner) else ''
    return re.sub(r'\(([^()]*)\)', keep, cell)


def names(cell, pattern='`([^`]+)`'):
    return re.findall(pattern, cell)


class CellProblem(ValueError):
    pass


def parse_filler(text):
    """A filler expression -> (formal string, kind, individuals), kind
    'nominal' (single value), 'class' or 'expr'."""
    t = strip_comments(text).strip().rstrip('.').strip()
    inds = []

    def atom(a):
        a = a.strip()
        if a.startswith('¬'):
            return f'not ({atom(a[1:])})'
        if a.startswith('(') and a.endswith(')'):
            return '(' + ' or '.join(atom(x) for x in a[1:-1].split('⊔')) + ')'
        m = re.fullmatch(r'`([^`]+)`|([A-Z]\w*)', a)    # a catalogued class, backticked or bare
        if m:
            return m.group(1) or m.group(2)
        m = re.fullmatch(r'\{([^{}]+)\}', a)
        if m:
            v = m.group(1).strip()
            if re.match(r'the .* it ', v):
                raise CellProblem(f'described individual {{{v}}} is not a catalogued value')
            inds.append((slug(v), v))
            return '{' + slug(v) + '}'
        raise CellProblem(f'cannot read filler {a!r}')
    s = atom(t)
    if re.fullmatch(r'\{[a-z0-9_]+\}', s):
        return s, 'nominal', inds
    if re.fullmatch(r'[A-Z]\w*', s):
        return s, 'class', inds
    return s, 'expr', inds


def parse_restriction(cell_part):
    """'⊑ ∃`has_slope`.{gentle}' -> ('exist'|'univ', role, filler string,
    filler kind, individuals)."""
    m = re.match(r'\s*⊑\s*([∃∀])\s*`([^`]+)`\s*\.\s*(.+)$', cell_part.strip())
    if not m:
        raise CellProblem(f'cannot read restriction {cell_part!r}')
    q, role, filler = m.groups()
    f, kind, inds = parse_filler(filler)
    return ('exist' if q == '∃' else 'univ'), role, f, kind, inds


def restriction_axiom(cls, kind, role, filler, fkind):
    if kind == 'exist':
        if fkind == 'nominal':
            return f'{cls} ⊑ {role} value {filler[1:-1]}'
        return f'{cls} ⊑ {role} some {filler}'
    return f'{cls} ⊑ {role} only {filler}'


def split_cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def split_semis(cell):
    """Split an existential cell on ';' outside braces and parentheses."""
    parts, depth, cur = [], 0, ''
    for ch in cell:
        if ch in '({':
            depth += 1
        elif ch in ')}':
            depth -= 1
        if ch == ';' and depth == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    return parts


# ---------------------------------------------------------------- compile

def compile_markdown(rel_table=None):
    """The concepts table from CONCEPTS.md: {'classes', 'individuals',
    'problems'}."""
    classes, individuals, problems = {}, {}, []
    topic, header = None, None
    for raw in SOURCE.read_text().splitlines():
        if raw.startswith('## '):
            topic, header = raw[3:].strip(), None
            continue
        if not raw.startswith('|') or topic is None:
            continue
        cells = split_cells(raw)
        if cells[0] == 'Class':
            header = [c.lower() for c in cells]
            continue
        if header is None or set(cells[0]) <= set('- '):
            continue
        row = dict(zip(header, cells))
        m = re.match(r'`([^`]+)`', row['class'])
        if not m:
            continue
        cls = m.group(1)
        info = {'topic': topic, 'parents': [], 'axioms': [], 'sibling': None,
                'usage': [u.strip() for u in row.get('usage', '').split(',') if u.strip()],
                'example': row.get('example member', '')}
        axioms = info['axioms']
        parents = names(strip_comments(row.get('concept subsumption', row.get('inclusion', ''))))
        info['parents'] = parents
        prev = cls
        for p in parents:
            axioms.append({'kind': 'inclusion', 'axiom': f'{prev} ⊑ {p}', 'role': None})
            prev = p
        for key, kind in (('existential', 'exist'), ('universal', 'univ')):
            for part in split_semis(row.get(key, '')):
                if not part.strip():
                    continue
                try:
                    k, role, f, fk, inds = parse_restriction(part)
                except CellProblem as e:
                    problems.append(f'{cls} {key}: {e}')
                    continue
                if rel_table is not None and role not in rel_table:
                    problems.append(f'{cls} {key}: role {role!r} is not in RELATIONS.md')
                    continue
                for ik, it in inds:
                    individuals.setdefault(ik, it)
                axioms.append({'kind': 'existential' if k == 'exist' else 'universal',
                               'axiom': restriction_axiom(cls, k, role, f, fk), 'role': role, 'filler': f,
                               'filler_kind': fk})
        sib = names(row.get('disjoint sibling', ''))
        if sib:
            info['sibling'] = sib[0]
            axioms.append({'kind': 'disjoint', 'axiom': f'{cls} disjoint {sib[0]}', 'role': None})
        classes[cls] = info
    # The distinguishing-parent rule: siblings with different direct parents
    # have parents that exclude each other.
    for cls, info in classes.items():
        s = info['sibling']
        if s in classes and info['parents'] and classes[s]['parents'] and \
                info['parents'][0] != classes[s]['parents'][0] and cls < s:
            info['axioms'].append({'kind': 'parents_disjoint', 'role': None,
                                   'axiom': f'{info["parents"][0]} disjoint {classes[s]["parents"][0]}',
                                   'note': f'distinguishing parents of the disjoint siblings {cls} and {s}'})
    # Sibling universals on one role with different class fillers (lava that
    # is low-viscosity against viscous): the fillers exclude each other, which
    # is what makes a stored filler of the other kind a universal conflict.
    for cls, info in classes.items():
        s = info['sibling']
        if s not in classes or not cls < s:
            continue
        for a in info['axioms']:
            if a['kind'] != 'universal' or a['filler_kind'] != 'class':
                continue
            for b in classes[s]['axioms']:
                if b['kind'] == 'universal' and b['role'] == a['role'] and b['filler_kind'] == 'class' \
                        and b['filler'] != a['filler']:
                    info['axioms'].append({'kind': 'fillers_disjoint', 'role': a['role'],
                                           'axiom': f'{a["filler"]} disjoint {b["filler"]}',
                                           'note': f'the fillers of the siblings\' universals on {a["role"]}'})
    return {'classes': classes, 'individuals': individuals, 'problems': problems}


# ---------------------------------------------------------------- use

_cache = {}


def load(path=JSON_PATH):
    if path not in _cache:
        _cache[path] = json.loads(Path(path).read_text())
    return _cache[path]


def axioms_for(classes, table=None):
    """Axiom strings of the given classes: each class's own row plus its
    sibling's row, and (since 2026-11-23) the rows of their parents, so
    axioms moved up to a parent row still reach the class. Filler rows are
    added only when named. Unknown classes add nothing."""
    table = table or load()
    cl = table['classes']
    want = set()
    todo = [c for c in classes if c in cl]
    # a class's own row, its sibling's, and the rows of their parents (a
    # parent or filler row, TEMPLATES 3h), transitively
    while todo:
        c = todo.pop()
        if c in want:
            continue
        want.add(c)
        if cl[c]['sibling'] in cl:
            todo.append(cl[c]['sibling'])
        todo += [p for p in cl[c]['parents'] if p in cl]
    out = []
    for c in sorted(want):
        for a in cl[c]['axioms']:
            if a['axiom'] not in out:
                out.append(a['axiom'])
    return out


def row_axioms(cls, kind=None, role=None, table=None):
    """A class's axioms of one kind (and role)."""
    table = table or load()
    return [a for a in table['classes'].get(cls, {}).get('axioms', [])
            if (kind is None or a['kind'] == kind) and (role is None or a['role'] == role)]


def individuals_of(axioms):
    """Individual keys (nominals) named in axiom strings."""
    import dlsyntax as D
    out = set()
    for a in axioms:
        out |= D.names_in(D.parse_axiom(a))['ind']
    return out


# ---------------------------------------------------------------- OWL

def build_owl(table, rel_table):
    import owlready2 as o
    import dlsyntax as D
    import relations as RL
    world = o.World()
    onto = world.get_ontology('http://sids.dataset/concepts.owl')
    trees = []
    seen = set()
    for info in table['classes'].values():
        for a in info['axioms']:
            if a['axiom'] not in seen:
                seen.add(a['axiom'])
                trees.append(D.parse_axiom(a['axiom']))
    used = {'ind': set(), 'rel': set(), 'cls': set()}
    for t in trees:
        D.names_in(t, used)
    props, _ = RL.build(onto, rel_table, used['rel'])
    ind_ns, cls_ns = onto.get_namespace(IND_IRI), onto.get_namespace(CLS_IRI)
    classes, inds, helper = {}, {}, [0]

    def cls(n):
        if n not in classes:
            classes[n] = types.new_class(n, (o.Thing,), exec_body=lambda d: d.update(namespace=cls_ns))
        return classes[n]

    def ind(k):
        if k not in inds:
            inds[k] = o.Thing(k, namespace=ind_ns)
        return inds[k]

    def ce(t):
        k = t[0]
        if k == 'class':
            return cls(t[1])
        if k == 'and':
            return o.And([ce(x) for x in t[1]])
        if k == 'or':
            return o.Or([ce(x) for x in t[1]])
        if k == 'not':
            return o.Not(ce(t[1]))
        if k == 'some':
            return props[t[1][1]].some(ce(t[2]))
        if k == 'only':
            return props[t[1][1]].only(ce(t[2]))
        if k == 'value':
            return props[t[1][1]].value(ind(t[2]))
        if k == 'oneof':
            return o.OneOf([ind(x) for x in t[1]])
        raise ValueError(f'not a class expression: {t}')
    with onto:
        for k in sorted(used['ind']):
            ind(k)
        if len(inds) > 1:
            o.AllDifferent(list(inds.values()))
        for t in trees:
            if t[0] == 'sub':
                cls(t[1][1]).is_a.append(ce(t[2]))
            elif t[0] == 'disjoint':
                o.AllDisjoint([ce(t[1]), ce(t[2])])
    return world, onto


def main():
    import owlready2 as o
    import relations as RL
    rel_table = RL.load_table()
    table = compile_markdown(rel_table)
    n_ax = sum(len(c['axioms']) for c in table['classes'].values())
    world, onto = build_owl(table, rel_table)
    onto.save(str(OWL_PATH), format='rdfxml')
    try:
        with onto:
            o.sync_reasoner_hermit(world, debug=0)
        hermit = 'loads and is consistent'
        unsat = [c.name for c in onto.classes() if o.Nothing in c.equivalent_to]
        if unsat:
            hermit += f'; UNSATISFIABLE classes: {", ".join(unsat)}'
    except o.OwlReadyInconsistentOntologyError:
        hermit = 'INCONSISTENT'
    except o.OwlReadyJavaError as e:
        msg = [l for l in str(e).splitlines() if 'Exception' in l]
        hermit = 'REFUSED: ' + (msg[0] if msg else str(e)[:300])
    table['hermit'] = hermit
    JSON_PATH.write_text(json.dumps({'source': 'CONCEPTS.md', **table}, ensure_ascii=False, indent=1) + '\n')
    print(f'{len(table["classes"])} classes, {n_ax} axioms, {len(table["individuals"])} nominals, '
          f'{len(table["problems"])} problems; HermiT: {hermit}')
    for p in table['problems']:
        print('  problem:', p)
    print('wrote owl/concepts.owl, owl/concepts.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
