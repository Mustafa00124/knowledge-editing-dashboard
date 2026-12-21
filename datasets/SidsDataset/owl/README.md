# Formal verification (OWL 2 + HermiT, and Z3 for fol queries)

Checks that the description-logic reasoning in Sid's Dataset records holds:
derived answers follow, determinacy labels are right, worlds are consistent
and none is missing. The records are never changed; each record's formal
encoding lives here, in `formal/<record_id>.json`.

| File | What it is |
| --- | --- |
| `relations.py` | Compiles `RELATIONS.md` into `relations.owl` (the published ontology), `relations.json` (the table `reason.py` reads) and `relations_report.md` (axioms OWL 2 DL forbids, tag problems). Rerun after editing `RELATIONS.md`. |
| `dlsyntax.py` | The axiom language below, and the file-against-record checks. |
| `encode_check.py` | Checks formal files without HermiT (fast; use while encoding). |
| `../reason.py` | Runs HermiT over the formal files and writes `reason_report.json`. |
| `../justify.py` | Finds the justifications of each checked derived answer and compares them with the record's derivation metadata; writes `justifications.json` (below). `justify.sbatch` runs it on every record as a CPU job. |
| `formal/` | One encoding per record. |
| `../fol_check.py` | Runs Z3 over the formal files' `fol` sections (the `logic: fol` queries, and as a second check any other query a section encodes) and writes `fol_report.json`, with an unsat core per answer. See [The fol section](#the-fol-section-z3) and [Routing](#routing-which-checker-a-query-gets). |
| `../ATTRIBUTES.md` | The value-valued attributes (years, counts, offsets, strings) the `fol` sections may use. |
| `concepts.py` | Compiles `CONCEPTS.md` into `concepts.owl` (the published TBox) and `concepts.json` (the table `reason.py` reads): inclusions, existential and universal restrictions (nominals are individuals named by the value in snake_case), sibling disjointness, plus two derived rules (the distinguishing parents of disjoint siblings are disjoint; the class fillers of the siblings' universals on one role are disjoint). Rerun after editing `CONCEPTS.md`. |
| `encode_record.py` | Drafts `formal/<id>.json` of a revamp record (TEMPLATES.md v1.1) from its fields, listing what it cannot translate under `todo` ([below](#drafting-a-revamp-encoding)). |
| `coverage_labels.py` | Labels every query check in both reports with its `checker` (hermit, z3, none), `logic` and `theory`, and writes `COVERAGE.md` (per topic: dl via HermiT, fol via Z3, not checked; label corrections). |

```bash
venvs/easyedit_venv/bin/python datasets/SidsDataset/owl/relations.py          # after RELATIONS.md changes
venvs/easyedit_venv/bin/python datasets/SidsDataset/owl/encode_check.py --topic geography
venvs/easyedit_venv/bin/python datasets/SidsDataset/reason.py --topic geography   # or record ids
venvs/easyedit_venv/bin/python datasets/SidsDataset/fol_check.py --topic mathematics   # Z3, fol queries (--static: no solving)
venvs/easyedit_venv/bin/python datasets/SidsDataset/owl/coverage_labels.py           # COVERAGE.md + checker labels in both reports
```

## RBox revisions with a counterexample

For an original belief such as `¬(directed ⊑ acted_in)`, encode a concrete
negative instance in `original` and its positive premise in firm background.
Keep the independent catalogue axiom in `background.compatible_rule` and
`firm`. The positive rule goes in `edit`. In `functional`, use that same
axiom as `ask` with `mode` set to `counterexample`. The checker first tests
consistency, then checks whether imposing the rule would contradict the
facts. A missing rule alone leaves the answer unknown. Once the rule holds,
no exception is possible. The contraction partner still removes the
compatible catalogue rule and needs its own encoding.

## The formal file

| Key | What it holds |
| --- | --- |
| `id` | the record id |
| `notes` | optional: encoding choices worth knowing |
| `relations` | optional, and unused since 2026-10-30: record-local relations not in RELATIONS.md, `{name: [tags]}` in RELATIONS.md tag syntax. Add a missing relation to RELATIONS.md instead (one name per relation), and never redeclare a catalogued one. A one-value presupposition of a question on a many-valued relation is a firm background fact `Func(r)`, not a tag. |
| `entities` | `{key: surface or [surfaces]}`. Keys are lower snake_case individuals. Surfaces are how the record writes the entity in its answers (`"the Pacific Time Zone"`), matched ignoring case, punctuation and a leading the/a/an. `null` makes a placeholder individual with no gold answer. |
| `distinct` | optional: `"all"` (default: every entity with a surface) or a list of keys. OWL has no unique names, so two keys may be the same individual unless they are distinct. |
| `original` | the fact before the edit (replace, delete); TBox: the class axiom; RBox: the property axiom. |
| `edit` | the edited fact or axiom (replace, insert); `[]` for delete and for an RBox edit that only removes a property. |
| `bridge_refs` | optional: `{background id or q<n>.given.<i>: sentence or [sentences]}`, the record's bridge sentence(s) (copied from some derived query's `bridge`) that a background item or a prompt-given axiom states. `justify.py` uses it to map a justification's facts to bridges; without it a fact item matches a bridge sentence when every named entity's surface appears in the sentence (so rules, class axioms, `Func` presuppositions and facts about placeholders need a ref). |
| `revision_refs` | optional: like `bridge_refs`, for the record's revision facts (a derived query's `revision_facts`): `{background id or q<n>.given.<i>: sentence or [sentences]}`. A key in `bridge_refs` or `revision_refs` is mapped by its refs only; a fact item in neither is matched by entity surfaces against both lists (bridges first). |
| `concepts` | optional: `{"classes": [...], "except": [axiom strings]}`. Imports the CONCEPTS.md axioms of those classes (and their siblings) into every knowledge base of the record, before and after the edit, except the listed axioms (the one a TBox edit replaces). The values they name are individuals, different from each other and from the entities. A concept-axiom edit is `original`: the replaced axiom, `edit`: the new one. `justify.py` does not see imported axioms. |
| `functional` | the record's functional question: `{"ask": claim}` (or `not_checked`/`exception` with a reason). `reason.py` checks, per world, that the record's old answer holds before the edit and the new answer after it (ruled out, or for `many_valued` still holding): check `functional`. |
| `todo` | a list of things `encode_record.py` could not translate. A non-empty list is an encoding problem; finish by hand and delete it. |
| `premises` | background ids the original follows from (a derived edit: derivability likely or very likely). |
| `background` | `{id: axiom or [axioms]}`: what the model holds before the edit, in every world: premises, bridge facts, firm facts, rules. One id is one belief that can give way as a whole. |
| `firm` | background ids that never give way (definitional rules, firm facts outside the chain, README Decisions 1). The repair search leaves them alone. |
| `gives_up` | optional: background ids every world gives up after the edit (a side fact the edit forces in all worlds). |
| `worlds` | `{world id: {stores, gives_up, adds}}`, ids exactly the record's (none: one implicit world). `stores`: axioms this world held before the edit (background beliefs: by name or by description). `gives_up`: background ids this world drops after the edit (derived beliefs: the premise that gives way; TBox: membership or the stored fact). `adds`: axioms the world says hold after the edit: the side facts it names ("the Needle stands in some other city"), with placeholders for "some", not the answer a determinate query asks, which should follow from them. `exception`: a reason, for a world that can't be checked. |
| `queries` | one entry per derived query, by index `q` (0 to 3 for main expansion and revision, 0 to 1 on single-case records), each with exactly one of `ask`, `find`, `not_checked` (a reason: `"fol (arithmetic): ..."`), `exception` (a reason). A `fol` query is usually `not_checked` here (Z3 checks it from the `fol` section); one HermiT can also check keeps its `ask`/`find` as a second check. |
| `fol` | optional: the Z3 encoding of the record's `logic: fol` queries ([below](#the-fol-section-z3)). |

A query entry:

| Key | What it does |
| --- | --- |
| `ask` | a yes/no claim (an axiom). The expected answers come from the record. `mode` `holds` (default): yes = the claim follows, no = its negation follows, null = neither. `follows` ("Does it follow that ...?"): yes = follows, no or null = does not follow. `consistent` ("Is it consistent with this that ...?"): yes = the KB plus the claim is consistent. |
| `find` | `"a r ?"`, a path `"a r1/r2 ?"`, or `"a : <class expression with ?>"`. Each candidate answer (every gold answer of the query mapped to an entity, plus `candidates`) is tried; the expected one must follow, and (unless `"exclusive": false`) no other candidate may. A null gold means none follows. |
| `answer_set` | Set to `true` on a `find` for a complete, unordered list. Each gold contains one to three distinct entity names separated by commas, or a surface listed under `none`. The entailed candidates must equal the entire set. Use entity names without internal commas. The open prompt includes “List all that apply, separated by commas.” to activate set scoring in the judge. |
| `ask` list / `worlds` | (revamp) `ask` may be a list of claims, a conjunction: yes when each follows, no when together they contradict the knowledge base (the joint premise question). `worlds`: the world ids the query applies to (a conditional question applies where its supposition is kept; the world that gives it up would contradict it). |
| `choices` | (find only) `{answer entity: class expression}`, used with `"find": "a : ?"` when the answers are classes rather than individuals (a climate zone, a volcano's eruption style, what a cone is built from, a landform's origin, a forced choice about whether the subject belongs to a class). Each candidate is probed as `a : <its class expression>`; the entities carry the answers' surfaces. Candidates are the gold answers plus every key of `choices`, and exclusivity applies to all of them. |
| `none` | (find only) surfaces that mean "nothing follows" ("None of them"): a forced choice whose pre-edit answer is none of its options. The answer then passes when no candidate is entailed. `candidates` lists the decoy options. |
| `given` | facts the prompt states. Added to the KB for this query only (queries whose given facts mention only their own individuals share one KB). |

Expected answers are never written in the formal file: `reason.py` reads
them from the record (`original_answer`, `new_answer`, `world_answers`), so a
file can't drift from its record.

### Drafting a revamp encoding

Records in the revamp format (TEMPLATES.md v1.1: no `logic` or `worlds`, `derived` items with `axiom`, `bridge`
and `fact`) are drafted with

```bash
venvs/easyedit_venv/bin/python datasets/SidsDataset/owl/encode_record.py geography-replace-0001 ...   # --force overwrites, --stdout prints
```

It reads the edit kind from the record: ABox concept assertion (`a : C`, the classes imported from CONCEPTS.md),
ABox role assertion, belief set revision, TBox (the replaced CONCEPTS.md axiom is `original`, listed under
`concepts.except`) and RBox (the replaced property axiom is read off `old_object`). Per `derived` item it builds one
query from the item's `axiom` (ask or find); bridges become firm background (read with the sentence templates in
`PHRASES`); each item's `fact` (its original-world conclusion, the stored belief) becomes a background item the edit
overrides (`gives_up`); a universal question gets the firm presupposition that the subject has some value. Premise
records get two worlds (the premise that gives way, with a placeholder value for its relation), the joint question as a
list `ask`, and each conditional with `given` and `worlds` (the repairs that keep its supposition). Anything it cannot
translate (an unreadable sentence, an exclusivity presupposition, a forward question with time arithmetic, a functional
question without a stored member) is left out and listed in `todo`.

Expansion (insert) records are drafted the same way (`InsertEncoder`): `original` is empty, the post state is the edit
plus whatever the edit itself states (`edit.states`: a one-to-one anchor such as the made-up country's continent, currency
and driving side, or a made-up member's filler; `edit.members`: the made-up class's members; `edit.alternatives`: the
other values of a forced choice), a prompt-given premise (a made-up relation's instance, a member given in the prompt) is
the query's `given`, and real bridges are firm background. Before the edit the made-up entities are unknown, so
`reason.py` checks every insert query's **pre** state too: nothing may be entailed (a null original answer; a `consistent`
query expects "yes", a `follows` query "no").

### Phases

- **pre**, per world: background + the world's `stores` + `original` (+ given).
- **post**, per world: background minus `gives_up` + `stores` + `adds` + `edit` (delete: no edit) (+ given).
- RBox: property axioms in `original`/`edit` change the relation table:
  pre has the original and not the edit, post the other way round.
- Inverse pairs: RELATIONS.md tags transitive, asymmetric and symmetric on one
  row of an inverse pair only (the partner has them through `inverse:`, which
  OWL follows). Removing one of them from a relation also removes it from its
  inverse partners, so "located in is not transitive" makes `contains`
  non-transitive too. A property that still follows another way (asymmetry
  through a subproperty of an asymmetric relation, as `divides ⊑ less_than`)
  must be removed as well; the file lists it in `original` and says so in
  `notes`.
- Delete: a world must also make the deleted fact stop following (checked by
  adding its negation); the repair search for a derived delete finds which
  premises must go.

### Axiom language

```
has_capital(australia, sydney)          property assertion
not has_capital(australia, canberra)    negative property assertion
milford : Fjord                         class assertion (any class expression after the colon)
a = b      a != b                       same / different individual
Fjord ⊑ FloodedGlacialValley            class inclusion; also ≡ and `disjoint`
located_in(?b, ?c), City(?c), in_time_zone(?c, ?z) -> in_time_zone(?b, ?z)
                                        SWRL rule over named individuals (same(?x, ?y),
                                        different(...) and Nothing(?x) in heads)
Trans(r) Sym(r) Asym(r) Func(r) InvFunc(r)
r ⊑ s      r ≡ inv(s)      r o s ⊑ t      Disj(r, s)      property axioms
```

Class expressions: `Name` (upper case first), `Thing`, `Nothing`, `not C`,
`C and D`, `C or D`, `r some C`, `r only C`, `r value a`, `r min 2 C`,
`r max 1 C`, `r exactly 1 C`, `{a, b}`, parentheses; `inv(r)` for an inverse.

### Example

`geography-replace-0003` (the Space Needle moved to Central Time; a derived
edit with two derived-belief worlds):

```json
{
 "id": "geography-replace-0003",
 "notes": "The building-to-city rule is a SWRL rule (in_time_zone is functional, so it can't be the target of an OWL chain). The adds hold the side facts the worlds name, not the answer.",
 "entities": {
  "needle": ["the Space Needle"], "seattle": ["Seattle"], "washington": ["Washington State"],
  "pacific": ["the Pacific Time Zone", "Pacific Time"], "central": ["the Central Time Zone", "Central Time"],
  "needle_city": null, "needle_city_zone": null, "wa_zone": null
 },
 "original": ["in_time_zone(needle, pacific)"],
 "edit": ["in_time_zone(needle, central)"],
 "premises": ["needle_seattle", "wa_pacific", "building_rule", "seattle_city"],
 "background": {
  "needle_seattle": "located_in(needle, seattle)",
  "wa_pacific": ["in_time_zone(washington, pacific)", "in_time_zone(seattle, pacific)"],
  "building_rule": "located_in(?b, ?c), City(?c), in_time_zone(?c, ?z) -> in_time_zone(?b, ?z)",
  "seattle_city": "seattle : City",
  "seattle_wa": "located_in(seattle, washington)"
 },
 "firm": ["building_rule", "seattle_city", "seattle_wa"],
 "worlds": {
  "w1": {"gives_up": ["needle_seattle"], "adds": ["located_in(needle, needle_city)", "needle_city : City", "in_time_zone(needle_city, needle_city_zone)"]},
  "w2": {"gives_up": ["wa_pacific"], "adds": ["in_time_zone(washington, wa_zone)", "in_time_zone(seattle, wa_zone)"]}
 },
 "queries": [
  {"q": 0, "find": "needle : located_in some (City and in_time_zone value ?)"},
  {"q": 1, "not_checked": "fol (arithmetic): clock times"},
  {"q": 2, "find": "seattle in_time_zone ?"},
  {"q": 3, "ask": "located_in(needle, seattle)"}
 ]
}
```

HermiT then shows: the premises entail the original; before the edit every
query gets its original answer; after it, q0 is Central in both worlds (the
premise route: the building rule puts the Needle in its city's zone, and in_time_zone is functional, so that zone is Central); q2 is Pacific in w1 and Central in w2; q3 is no in w1 (the
Needle in Seattle would put it on Pacific Time, and in_time_zone is
functional) and yes in w2; both worlds are consistent; and the only minimal
repairs of edit + background are {needle_seattle} and {wa_pacific}, one per
world, so no world is missing.

## What the checks are

`reason.py` writes, per record, a list of checks, each `pass`, `fail` or
`not_checked` with a detail (per world where it applies):

| Check | Meaning |
| --- | --- |
| `derived_edit` | the premises entail the original fact |
| `pre` | each derived query's original answer follows before the edit, in every world |
| `post_determinate` | a determinate (or RBox, or unlabelled insert) query's new answer follows in every world |
| `post_worlds` | an indeterminate query's world answer follows in that world |
| `differ` | the answers that follow differ between at least two worlds |
| `consistent` | each world is consistent before and after the edit (delete: and no longer entails the deleted fact) |
| `missing_worlds` | when edit + background is inconsistent (delete: still entails the deleted fact), every minimal repair (smallest set of non-firm background beliefs to give up, up to 3) is some world's `gives_up`; an uncovered repair is listed with what the determinate queries answer there |
| `not_checked` | fol queries and anything the file leaves out, with the reason (fol queries Z3 checks carry `checker: "z3"`: the result is in `fol_report.json`) |
| `encoding` | the file disagrees with its record (`encode_check.py` problems) |

## Justifications (`justify.py`)

`reason.py` checks that an answer follows from everything encoded.
`justify.py` asks which axioms it follows from, so the record's `derivation`,
`bridge`, `hops` and `via` can be checked. owlready2 has no explanation API,
so the search is black box over HermiT, with the same knowledge bases as
`reason.py`.

```bash
venvs/easyedit_venv/bin/python datasets/SidsDataset/justify.py --topic geography --jobs 2   # or record ids
sbatch datasets/SidsDataset/owl/justify.sbatch                                              # all records, 8 cores
```

**Units** (what can be removed, each on its own): `edit` (the edited
facts or axiom; in the pre phase the `original`), `bg:<id>` per background
item, `store:<i>` and `add:<i>` per world axiom, `given:<i>` per prompt-given
axiom, `distinct` (the unique-name axiom), and `rbox:<axiom>` for every
RELATIONS.md property axiom the record's signature reaches (each
characteristic, inverse pair, subproperty, chain, disjointness of the
properties used, their inverses, super-properties and chain targets).

**What is justified.** Per derived query and world, post edit: the
determinate answer (in each world) or the world's own answer. A null answer,
a "no" under `mode: follows` and a "yes" under `mode: consistent` have
nothing to justify. A "no" under `holds` is the negation (the claim makes
the knowledge base inconsistent). For a delete (no edit after it) and when
nothing follows post edit, the pre-edit original answer is justified
instead, in every world, with the deleted (original) fact as the edit unit;
the other phase gets one justification (no tree), for reference. A
`functional` query under delete is `not_checked` (its post answer is "does
not know"; its pre answer restates the deleted fact). For a derived edit,
pre-edit justifications that re-derive the original fact from its premises
are dropped when another one uses the fact itself (`via_premises`).

**Search.** (1) A relevance module: units reachable from the query's
names through shared individuals, classes and properties, iterated (kept only
if it still entails). (2) Contraction to one minimal justification by prefix
deletion. (3) Reiter's hitting-set tree for the others, up to 5
justifications or 90 s per entailment (`--max-just`, `--budget`; `capped`
when cut). Results are cached per unit subset, and the subsets one step
needs go to HermiT in one call, as renamed copies of the knowledge base in
one ontology.

**Direction before and after revision.** Paired RBox questions use the
`symmetry` family for an edit from Asym(R) to Sym(R) and its paired
contraction. The proof checker expects asymmetry for the original answer
and symmetry for the revised answer. An inverse question still needs its
inverse step in both phases.

**Mapping.** A unit's derivation types: inverse pair -> `inverse`, Trans ->
`transitivity`, Sym -> `symmetry`, Asym -> `asymmetry`, chain -> `chain`,
R ⊑ S -> `subproperty`, Func / InvFunc and rules with a `same` head ->
`functional`, class inclusions -> `inheritance`, disjointness and rules
deriving `Nothing` -> `disjointness`, other rules -> `rule`. A fact unit's role:
`bridge` (it states one of this query's bridge sentences: `bridge_refs`, or
every named entity's surface or key appears in the sentence), `premise` (in
`premises`), `world` (a world's store or add), `property` (a relation
property the prompt states), `typing` (only class assertions, encoding glue
such as "Nice is a city"), `definition` (a firm class axiom or rule the
record treats as definitional), `revision` (it states one of this query's
`revision_facts`: `revision_refs`, or the surface match), or `unlisted` (a
fact the answer needs that the query's `bridge` does not list). Hops = 1 +
bridges covered + unlisted facts (revision units not counted). Two or more class inclusions chained (the edit included) also count
as transitivity of `subclass_of`.

**Verdicts** (per query, from the best-fitting justification over the
worlds):

| Verdict | Meaning |
| --- | --- |
| `match` | the record's derivation type is used (task types `composition`, `binding`, `application`, `premise` need none; `instantiation` needs the RBox edit; `inheritance` a class axiom), every encoded bridge is used, nothing unlisted, hops equal |
| `partial` | derivation right, but a listed bridge is not needed (by the answer, nor, for a replace, by the original answer: such a bridge is `pre_only_bridge` and counts as used), an unlisted fact is, the hops differ, or a listed revision fact is used by every justification that uses the edit (`revision_as_bridge`: "revision fact used to build the answer (should be a bridge)"). A listed revision fact the justification does not use is fine: it is not a missing bridge |
| `mismatch` | no justification uses the record's derivation type |
| `not_checked` | `fol`, exception, not encoded, or nothing to justify |

Flags: `no_edit` (a justification without the edit: the answer does not
depend on it, so the query should be `discriminates: false` or is a bad
query; pre edit, a justification through a derived edit's premises counts
as using the edit; for an indeterminate query only when no world needs the edit, the
worlds that keep the old answer are listed as `edit_free_worlds`),
`ambiguous` (justifications of one entailment that use the edit have different property sets:
the derivation is underdetermined, the metadata should name the
alternatives), `alternatives_listed` (instead of `ambiguous` when the record
names every route: each property set's own part, the types beyond those all
the sets share, contains `derivation` or one of `alt_derivations`, when that
part has a derivation type at all; disjointness and rules are not derivation
names; the verdict is unchanged, so a match prints as "match (alternatives
listed)"), `capped`, `stale` (`--recompare` only: the stored justifications
no longer fit, since a unit or an expected answer changed or the query was
not justified yet; rerun `justify.py` on the record). `via_used` says whether the `via` relation appears
in a property unit of a justification. A bridge sentence no unit states is
`unencoded_bridge` (not counted as missing).

Cost: geography (187 checked queries) took 30 min with 2 workers on a
shared node: about 19 s per query (median 14 s; 5 s per entailment, a
hitting-set tree cut at 90 s once). The whole dataset (1759 checked queries)
should take 1 to 2 hours on 8 cores, hence `justify.sbatch`.

**Recompare without HermiT.** After editing records (bridges, revision
facts, hops, derivation names, `alt_derivations`, `bridge_refs`,
`revision_refs`), recompute the verdicts from the stored justifications:

```bash
venvs/easyedit_venv/bin/python datasets/SidsDataset/justify.py --recompare --jobs 8              # every record in the report
venvs/easyedit_venv/bin/python datasets/SidsDataset/justify.py --recompare geography-replace-0007  # or ids / --topic
```

Each stored justification keeps its units (which axioms the answer follows
from does not depend on the metadata); their roles, bridges, revision facts
and hops are mapped again from the current record and formal file. A change
to the axioms themselves (background, worlds, given, the edit, answers)
needs a real rerun: such queries come out `stale`. `--report PATH` reads and
writes another report file.

`justifications.json`: per record, per query: the verdict and flags, the
record's metadata, the best fit, and per phase and world the justifications
(unit ids, each unit's role, axiom text, types and bridge sentences), with
seconds, unit and module sizes.
## Routing: which checker a query gets

The record's `logic` label decides a query's primary checker: `dl` and
`propositional` queries are checked by HermiT from the formal file's
`queries`, `fol` ones by Z3 from its `fol` section. Pick the label first
(README, Logic: the weakest logic that captures the inference as the
question asks it), then encode for that checker. A query may also be
encoded for the other checker; that encoding runs as a second check:
`reason.py` checks every `ask`/`find` in `queries`, and `fol_check.py`
every `ask`/`find` in the `fol` section, whatever the label. In the
reports, `queries[*].checker` is the primary checker (the labelled one when
it has an encoding, else the other one, else none) and `second` the other
one if it also encodes the query; each real check carries `checker` (the
report's) and `primary` (whether that is the query's primary checker).
Since 2026-10-31 the 88 queries relabelled fol -> dl keep their Z3
encodings as second checks, and technology-delete-0005 q1 (relabelled
dl -> fol with its replace mirror) keeps its HermiT find.

The propositional query type (`queries.propositional`, two per record since
2026-10-31) needs no encoding here: its answers are truth-functional in the
edited fact and one side fact, so `validate.py`'s truth table is its formal
check. `coverage_labels.py` lists each under `propositional` per record in
both reports, with checker `truth-table` and status pass or fail, and
counts them in `COVERAGE.md`. Derived queries labelled `propositional` are
the old placement and move to that type.

## The fol section (Z3)

HermiT covers the `dl` queries. The `logic: fol` ones (arithmetic, dates and
ordering, clock times, counts, comparing values across individuals, strings)
are checked by `fol_check.py` with Z3: first-order logic with integer, real
and string arithmetic. Its knowledge base has the same shape as the DL one
(named background facts, firm ones, what gives way, worlds with `stores`,
`gives_up`, `adds`), written as Z3 formulas in a small Python-like syntax.
Expected answers are never written here: the checker reads them from the
record and maps the answer strings to values (`ATTRIBUTES.md`, value types).

| Key | What it holds |
| --- | --- |
| `notes` | encoding choices worth knowing |
| `decl` | `sorts` (`{"Parity": ["odd", "even"]}` an enumeration, `{"Lang": null}` an uninterpreted sort), `consts` (`{"p": "Int"}`), `funcs` (`{"parity": "Int -> Parity", "remainder": "Int Int -> Int"}`), `vars` (quantifier variables, `{"x": "Int"}`). Base sorts: `Int`, `Real`, `Bool`, `String`. |
| `local` | optional `{name: reason}`: a value function not in ATTRIBUTES.md (record-local, often fictional). A function with an `Int`, `Real` or `String` result must be in ATTRIBUTES.md or here; one with an enumeration result in ATTRIBUTES.md, RELATIONS.md or here. |
| `facts` | `{id: entry}`, the background: an entry is a formula, a list of formulas, or `{"says": "the sentence", "z3": formula or [formulas]}`. One id is one belief that gives way as a whole; `says` is what a core shows. |
| `firm` | fact ids that never give way (definitions, arithmetic facts outside the chain). |
| `presuppositions` | fact ids that are closed-world statements a count or "only" needs ("these five are all the known coins", `Distinct(...)`); cores flag them. |
| `gives_up` | fact ids every world gives up after the edit. |
| `original`, `edit` | the edited fact as formulas (pre: original; post: edit; delete: no edit, and the original must stop following). |
| `worlds` | `{world id: {stores, gives_up, adds}}`, ids exactly the record's; `stores` and `adds` are formulas, `gives_up` fact ids. |
| `queries` | one entry per fol query (and per other query encoded here as a second check), `{"q": i}` plus exactly one of `ask` (a yes/no claim; `mode` `holds`, `follows` or `consistent` as in the DL file), `find` (a term whose value is asked), `not_checked` (a reason), `exception` (a reason). Optional: `given` (`{id: entry}`, facts the prompt states), `type` (`clock`, `year`, `date`: how to read the answer strings), `choices` (`{value: [surfaces]}` for answers that are not numbers or enumeration names). |
| `label_corrections` | optional `[{"q", "from", "to", "why"}]`: a proposed relabelling (a fol query DL could express, or a dl query that needs more). Listed in `COVERAGE.md`. Once reviewed it is applied to the record by hand (and the query encoded for its new checker) and the entry removed; a rejected one stays with `"status": "rejected"` and `rejected_why`. |

Formula syntax (Python expressions): `and`, `or`, `not`, `==`, `!=`, `<`,
`<=`, chained comparisons, `+ - * / % **` (`**` with a whole-number literal
exponent; `/` on two Ints is real division), `a if c else b`, numbers,
`"strings"` (`+` concatenates), and the functions `Implies(a, b)`,
`Iff(a, b)`, `If(c, a, b)`, `Distinct(...)`, `abs`, `min`, `max`,
`count(b1, b2, ...)` (how many are true), `Sum`, `ToReal`, `ToInt`,
`round_to(x, places)`, `len`, `startswith(s, p)`, `endswith(s, p)`,
`contains(s, t)`, `replace(s, old, new)` (first occurrence), `strip_prefix(s, p)`,
`strip_suffix(s, p)`. Quantifiers:
`All(x, [3, 5, 15], body)` and `Some(...)` over a finite list (expanded into
instances; prefer these), or `ForAll(x, body)`, `ForAll([x, y], body)`,
`Exists(...)` over declared `vars` (keep these to simple rules: no
multiplication of two variables).

**The rule that matters most:** anything the edit, a delete or a world
changes is the model's belief, so it is an uninterpreted function or
predicate with named facts, never built-in arithmetic. "3 is even" is
satisfiable with `parity(3) == even`, but `3 % 2 == 0` is false in every
model and cannot give way. Built-in arithmetic is for values nothing in the
record changes (`360 - 50 - 60`, `17 * 17`).

### Phases and checks

The same as the DL check: **pre** per world = facts + `stores` + `original`
(+ `given`); **post** = facts minus `gives_up` (top level and the world's) +
`stores` + `adds` + `edit` (+ `given`). Checks: `pre`, `post_determinate`,
`post_worlds`, `differ`, `consistent` (pre and post satisfiable per world;
delete: post plus the negated original satisfiable).

- **yes/no** (`ask`): yes when the KB plus `not claim` is unsat, no when the
  KB plus `claim` is unsat, null (does not know) when neither is.
- **value** (`find`): the value `v` the record expects is entailed when the
  KB plus `find != v` is unsat (so `v` is also the only value). A null
  answer passes when no value is entailed (two models differ).
- **Core** (the explanation): every fact, the edit or original, a world's
  stores and adds, and each given fact is a named assumption; an entailment
  reports the minimal unsat core (minimised by deletion), as
  `{id, kind, says}`. Kinds: background, firm, presupposition, original,
  edit, world, given. This is the Z3 counterpart of an OWL justification:
  the fewest named facts and rules that force the answer.

`fol_report.json` has reason_report.json's shape: per record `status`,
`seconds`, `calls`, `checks` (each with `q`, `label`, `worlds`, `detail`,
plus `checker: "z3"`, `logic`, `theory`, and `core` per world), and a
`queries` list giving every derived query's `logic`, `theory` and `checker`
(hermit, z3 or none). `reason_report.json` carries the same labels (rerun
`reason.py --labels` or `owl/coverage_labels.py` to refresh them).

### Example

`mathematics-replace-0007` (every prime greater than 2 is even; q1 asks the
remainder of a prime p by 2, q3 the parity of 3 × 5):

```json
{
 "notes": "Parity is the model's belief, an uninterpreted function: built-in x % 2 would make '3 is even' contradict arithmetic itself rather than a stored fact. The remainder by 2 is read off the parity by a firm definition.",
 "decl": {
  "sorts": {
   "Parity": [
    "odd",
    "even"
   ]
  },
  "consts": {
   "p": "Int"
  },
  "funcs": {
   "prime_gt2": "Int -> Bool",
   "parity": "Int -> Parity",
   "remainder": "Int Int -> Int"
  },
  "vars": {
   "x": "Int",
   "y": "Int"
  }
 },
 "facts": {
  "primes_3_5": {
   "says": "3 and 5 are prime numbers greater than 2.",
   "z3": [
    "prime_gt2(3)",
    "prime_gt2(5)"
   ]
  },
  "even_factor": {
   "says": "A product of whole numbers with an even factor is even.",
   "z3": "All([x, y], [(3, 5)], Implies(parity(x) == even or parity(y) == even, parity(x * y) == even))"
  },
  "rem_def": {
   "says": "An even number leaves remainder 0 when divided by 2, an odd one 1.",
   "z3": "ForAll(x, remainder(x, 2) == If(parity(x) == even, 0, 1))"
  },
  "odd_3_5": {
   "says": "3 and 5 are odd. (stored)",
   "z3": [
    "parity(3) == odd",
    "parity(5) == odd"
   ]
  },
  "odd_15": {
   "says": "3 × 5 = 15 is odd. (stored)",
   "z3": "parity(15) == odd"
  }
 },
 "firm": [
  "primes_3_5",
  "even_factor",
  "rem_def"
 ],
 "gives_up": [
  "odd_3_5",
  "odd_15"
 ],
 "original": [
  "ForAll(x, Implies(prime_gt2(x), parity(x) == odd))"
 ],
 "edit": [
  "ForAll(x, Implies(prime_gt2(x), parity(x) == even))"
 ],
 "queries": [
  {
   "q": 1,
   "given": {
    "p_prime": {
     "says": "p is a prime number greater than 2.",
     "z3": "prime_gt2(p)"
    }
   },
   "find": "remainder(p, 2)"
  },
  {
   "q": 3,
   "find": "parity(3 * 5)"
  }
 ]
}
```

Z3 then shows: before the edit q1 is 1 (core: given.p_prime, rem_def,
original) and q3 odd (core: odd_15, the stored "15 is odd"); after it q1 is
0 (core: edit, given.p_prime, rem_def) and q3 even (core: even_factor,
primes_3_5, edit); pre and post are satisfiable.

### Encoding fol queries (for the remaining topics)

1. Read the record (chains, bridges, worlds, notes) and its DL encoding;
   reuse its world ids and, where the meaning is the same, its fact ids and
   `gives_up`.
2. Declare the attributes the chains use (ATTRIBUTES.md names; add a row
   there for a new one), the individuals as constants of an enumeration or
   uninterpreted sort, and the numbers as `Int`/`Real` constants.
3. Facts = the chain's stored and premise steps, bridges, and the
   definitional rules (firm). Counts need a closed world: the members as
   distinct constants, an "these are all" axiom, both in `presuppositions`.
4. Queries: `find` for "how many / what time / which year / what value",
   `ask` for yes/no; `type` for clock, year and date answers; `choices` or
   an enumeration for answers like "odd", "the beginning", a sentence.
5. Run `fol_check.py --static <id>` until clean, then `fol_check.py <id>`.
   Read every core: it should be the chain the record gives. A failure is an
   encoding mistake (fix it) or a real problem in the record (keep it, say
   why in `notes`). If DL could express the query, add a
   `label_corrections` entry; once reviewed, relabel the record, encode the
   query for HermiT and drop the entry (Routing above).
6. Run `owl/coverage_labels.py` to refresh `COVERAGE.md` and the labels.

## Encoding guide (for the remaining topics)

Read first: the record (all of it: edit, premises, worlds' `assumes` and
`summary`, every derived query's chain and `determinacy_why`, `notes`), the
relation's row in RELATIONS.md, and one encoded record of the same box and
operation in `formal/` (geography has all of them). Then:

1. **Entities.** One key per individual the chains mention; give each gold
   answer string as a surface (`"a glacier"`, `"glacier"`). Yes/no answers
   need no entity. A value such as "two" or "a US state" can be an
   individual too. Run `encode_check.py` until it is clean.
2. **Background = the chains' stored facts.** Every "(stored)" or
   "(premise)" step of any chain, and every bridge fact, as one background
   item. A belief that gives way as a whole (a premise with its side facts)
   is one item with a list of axioms. Mark `firm` what the record treats as
   fixed (definitional premises, facts whose violation the record calls "not a
   world"). Encode the exclusivity a question presupposes ("a glacier or a
   river?", "one region per place") as a firm axiom (`Func` of a local
   relation, or a rule), or no clash can arise.
3. **Worlds.** Background beliefs: the by-name / by-description choice goes
   into `stores` (a fact vs a rule over the edited relation). Derived beliefs
   and TBox members: the premise or membership that gives way goes into
   `gives_up`; what the world says replaces it goes into `adds`.
4. **Queries.** `find` for wh-questions, `ask` for yes/no. Questions with a
   description ("the city the Gate stands in") are a `find` with a class
   expression. `logic: fol` (numbers, dates, clock times, counts, raises/lowers
   comparisons) is `not_checked` with its theory here, and encoded for Z3 in
   the `fol` section. A `dl` query that DL can't
   express faithfully is `not_checked` with why; a world or query that is
   classically inconsistent by design is an `exception`.
5. **Run `reason.py` on the record.** For every failure decide: an encoding
   mistake (fix the file) or a real problem in the record (keep it failing,
   and say why in `notes`). Never change a record to make a check pass.

Pitfalls:

- **Open world.** Nothing is false unless something makes it so. A "no"
  needs a functional relation, a disjointness, an asymmetry or a rule that
  derives `Nothing`. A null (does not know) answer passes only when neither
  the claim nor its negation follows.
- **No unique names.** Individuals are distinct only through `distinct`
  (default: every entity with a surface). Placeholders (`null`) may be any
  individual.
- **Simple roles.** OWL 2 DL forbids functional, inverse functional and
  asymmetric on a property that is transitive or the target of a chain;
  `relations.py` keeps those as SWRL rules over named individuals (see
  `relations_report.md`). They don't fire on unnamed individuals, so name the
  individuals a clash needs.
- **Rules only see named individuals and HermiT does not fire them on facts
  it derives through OWL transitivity or chains.** `relations.py` therefore
  adds a mirror rule for every transitive property and chain. Use rules for
  "X observes the zone of the city it is in"-style premises, and use a
  local or catalogued property, not a description, as the rule's head.
- **SWRL built-in names** (`contains`, `equal`, ...) are safe: rules are built
  directly, not parsed by owlready2.
- **Not expressible:** numbers and arithmetic, dates and ordering, counts of
  members ("how many lakes"), raises/lowers comparisons, defaults and
  exceptions, and anything that needs a closed world (the model "only" knows
  three types). Those queries are `fol` or `not_checked`.
