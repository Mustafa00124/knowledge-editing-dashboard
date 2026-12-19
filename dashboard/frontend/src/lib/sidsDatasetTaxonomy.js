// Sid's own benchmark: the categorization scheme, ahead of any actual records.
//
// Levels: topic, then belief revision operation (AGM: expansion, revision,
// contraction; stored as insert, replace, delete), then knowledge form (the
// DL box), then a fixed set of queries per edit (SPEC, Queries per record type). Relation semantics and
// relation properties are tags (the Relation group below), not levels. See datasets/SidsDataset/SPEC.md
// for the same scheme in prose and datasets/SidsDataset/RELATIONS.md for the
// relations and their properties. Keep all three in sync.

// Level 2: the belief revision operation. Keys stay insert/replace/delete
// (record fields, ids and folders use them); labels use the AGM names.
// Revision first: it's the main operation and the browser opens on it.
export const EDIT_OPERATIONS = [
  {
    key: 'replace',
    label: 'Revision',
    description: 'Swap held knowledge for a false-but-plausible alternative. Counterfactual by construction: the original is something every LLM has seen and holds true. Afterwards: the new answer, never the old one.',
  },
  { key: 'insert', label: 'Expansion', description: 'Add knowledge the model does not hold. Afterwards: the new answer.' },
  {
    key: 'delete',
    label: 'Contraction',
    description: 'Remove knowledge the model does hold. Afterwards: not the old answer. The model should say it does not know, or negate the fact.',
  },
]

// A record id with the AGM operation name, for display: "geography-replace-0002"
// -> "geography-revision-0002". Ids, files and folders keep insert/replace/delete.
const OP_NAME = { replace: 'revision', insert: 'expansion', delete: 'contraction' }
export const displayId = (id) => (id || '').replace(/-(replace|insert|delete)-/, (_, op) => `-${OP_NAME[op]}-`)

// Level 1: topic. A diversity control, and the way records are organized
// for browsing.
export const TOPICS = [
  { key: 'people', label: 'People' },
  { key: 'geography', label: 'Geography' },
  { key: 'history', label: 'History' },
  { key: 'literature', label: 'Literature and arts' },
  { key: 'finance', label: 'Finance' },
  { key: 'technology', label: 'Technology' },
  { key: 'biology', label: 'Biology' },
  { key: 'chemistry', label: 'Chemistry' },
  { key: 'physics', label: 'Physics' },
  { key: 'mathematics', label: 'Mathematics' },
]

// Level 3, the knowledge form: how description logic divides a knowledge base.
export const BOXES = [
  {
    key: 'abox',
    label: 'ABox',
    notation: 'R(a, b), C(a)',
    description: 'Facts about particular individuals.',
    examples: ['Paris is the capital of France.'],
  },
  {
    key: 'tbox',
    label: 'TBox',
    notation: 'C ≡ D, C ⊑ D, C ⊑ ∃R.D, C ⊑ ∀R.D',
    description: 'Rules about classes: every C is (or does) D. One edit should move every individual it covers.',
    examples: ['Every capital is a city.', 'Smoking causes lung cancer.'],
  },
  {
    key: 'rbox',
    label: 'RBox',
    notation: 'R ⊑ S, R ≡ R⁻, R ≡ S⁻, R ∘ S ⊑ T',
    description: 'Properties of relations themselves. Editing one changes what can be derived from every fact using that relation.',
    examples: ['"Located in" is transitive.', '"Sibling of" is symmetric.'],
  },
]

// Every leaf of level 2 below topic: one per box, 3 per topic.
export const KNOWLEDGE_FORMS = BOXES.map((box) => ({ box: box.key }))

// Target size: edits per taxonomy cell (edit operation x topic x box).
export const EDITS_PER_CELL_GOAL = 10

// Level 3: the queries an ABox revision record carries, in record order (SPEC,
// Query type): from the edit outwards, everything that should change before
// what must not. Counts are fixed per record type (SPEC, Queries per record
// type); the contextual query is main split only (dev has none). Revamp
// records (TEMPLATES v2): 4 reasoning questions on ABox records, 2 or 3 on
// TBox and RBox records; the old related type is gone.
export const QUERY_TYPES = [
  { key: 'direct', label: 'Direct', count: 1, metric: 'rewrite', description: "The edited fact asked as a question, in the edit's own wording." },
  { key: 'functional', label: 'Functional', count: 1, metric: 'answer retraction', description: 'The old answer asked yes/no: after a revision it is ruled out (expects no; a many-valued edit still expects yes); after a contraction it expects "I don\'t know". None on expansion.' },
  {
    key: 'contextual',
    label: 'Contextual',
    count: 1,
    metric: 'context robustness',
    description: 'The direct question with one distracting sentence in front: it mentions the original answer (revision and contraction), a neutral topic (expansion) or the relation in an ordinary use (RBox), and never the edited fact. Tests whether the edit holds up after related text. Main split only; reported apart as Context robustness (CHED).',
  },
  { key: 'paraphrase', label: 'Paraphrase', count: 1, metric: 'paraphrase', description: 'The same question in different words.' },
  {
    key: 'cross_lingual',
    label: 'Cross-lingual',
    count: 2,
    metric: 'cross-lingual',
    languages: ['zh', 'es'],
    description: 'The direct question asked in Chinese and Spanish, expecting the answer in that language. The edit itself is made in English.',
  },
  {
    key: 'propositional',
    label: 'Propositional',
    count: 3,
    metric: 'propositional reasoning',
    description: 'The edited fact inside a true/false statement: negation, conjunction (with a true side fact) and disjunction (with a false side fact), with no explanation of the connective; polarity alternates across records so neither answer is right by default. Checked by truth table; reported as Propositional reasoning.',
  },
  { key: 'derived', label: 'Reasoning', count: 4, metric: 'portability', description: 'Questions whose answer changes with the edit through one reasoning step: concept reasoning (equivalence, inheritance, existential, universal), relational reasoning (inverse or symmetry, role chain or transitivity, subproperty), or premise revision on a belief set revision. Four on ABox records and concept equivalence revisions (two forward, two reverse for equivalence). Other TBox and RBox records have two or three. Each is tagged stored or derived conclusion; asked plainly, with hinted versions generated by the audit and evaluation.' },
  {
    key: 'unrelated_near',
    label: 'Unrelated (near)',
    count: 1,
    metric: 'locality',
    description: 'Shares the subject, relation or topic, but does not follow from the edit. What makes locality informative.',
  },
  { key: 'unrelated_far', label: 'Unrelated (far)', count: 1, metric: 'locality', description: 'Nothing in common with the edit. The easy baseline.' },
]

// TBox and RBox records are short (TEMPLATES 3c, 3h): the edited rule itself,
// the old rule, a paraphrase, two or three reasoning questions on one instance
// (each a different subtype, or one subtype through a different axiom), and
// one near and one far unrelated question. No contextual, cross-lingual or
// propositional questions.
export const RBOX_QUERY_TYPES = [
  { key: 'direct', label: 'Direct', count: 1, metric: 'rewrite', description: "The edited rule itself: \"Is the relation 'is located in' symmetric?\"" },
  { key: 'functional', label: 'Functional', count: 1, metric: 'answer retraction', description: 'The old rule, now ruled out (revision) or unknown (contraction).' },
  { key: 'paraphrase', label: 'Paraphrase', count: 1, metric: 'paraphrase', description: 'The edited rule in different words.' },
  {
    key: 'derived',
    label: 'Reasoning',
    count: 2,
    metric: 'portability',
    description: 'The rule applied to one instance, two or three questions of different subtypes: "Is France located in Lyon?" (symmetry), then "Does Lyon contain France?" (the catalogued inverse). Yes/no where a forced choice would have "none of them" as the answer before the edit.',
  },
  { key: 'unrelated_near', label: 'Unrelated (near)', count: 1, metric: 'locality', description: 'Shares the subject or topic but not the edited rule.' },
  { key: 'unrelated_far', label: 'Unrelated (far)', count: 1, metric: 'locality', description: 'Nothing in common with the edit.' },
]

export const queryTypesFor = (box) => (box === 'rbox' || box === 'tbox' ? RBOX_QUERY_TYPES : QUERY_TYPES)

export const METRICS = [
  { key: 'rewrite', label: 'Rewrite', usual: 'reliability, efficacy', over: 'direct (1)', reported: 'one number' },
  { key: 'answer_retraction', label: 'Answer retraction', usual: 'portability', over: 'functional (1)', reported: 'one number' },
  { key: 'context_robustness', label: 'Context robustness', usual: "CHED's context robustness", over: 'contextual (1, ABox, main split)', reported: 'one number on its own' },
  { key: 'paraphrase', label: 'Paraphrase', usual: 'paraphrase, generalization', over: 'paraphrase (1)', reported: 'one number' },
  { key: 'cross_lingual', label: 'Cross-lingual', usual: 'cross-lingual portability', over: 'Chinese + Spanish (2, ABox)', reported: 'one number, plus per language' },
  { key: 'propositional', label: 'Propositional reasoning', usual: 'portability', over: 'propositional (3, ABox)', reported: 'one number, plus per connective' },
  { key: 'concept', label: 'Concept reasoning', usual: 'portability', over: 'equivalence, inheritance, existential, universal questions', reported: 'one number, plus per subtype and stored or derived conclusion' },
  { key: 'relational', label: 'Relational reasoning', usual: 'portability', over: 'inverse/symmetry, chain/transitivity, subproperty questions', reported: 'one number, plus per subtype and stored or derived conclusion' },
  { key: 'premise', label: 'Premise revision', usual: 'portability (largely new)', over: 'joint, conditional and forward questions (belief set revision)', reported: 'one number, plus per kind' },
  { key: 'locality', label: 'Locality', usual: 'locality, specificity', over: 'unrelated near + far (2)', reported: 'one number, plus near and far' },
  { key: 'fluency', label: 'Answer diversity', usual: "fluency (ROME's n-gram entropy)", over: 'the English generations', reported: 'one number' },
  { key: 'grammar', label: 'Grammar', usual: 'not usually measured', over: 'the English generations', reported: 'one number' },
]

// Stable keys link saved records and reviews to the display names below.
export const DERIVATIONS = [
  { key: 'equivalence', label: 'Concept equivalence', notation: 'C ≡ D', bridge: true, example: 'A person is a Jesuit exactly when they belong to the Society of Jesus. Does membership suffice to classify them as a Jesuit?' },
  { key: 'inverse', label: 'Inverse', notation: 'R ≡ S⁻', example: "Ann is Billy's parent. Who is Ann's child?" },
  { key: 'asymmetry', label: 'Asymmetry', notation: 'Disjoint(R, R⁻)', example: 'If Ann is older than Ben, can Ben be older than Ann?' },
  { key: 'symmetry', label: 'Symmetry', notation: 'R ≡ R⁻', example: 'Billy is a sibling of Manny. Is Manny a sibling of Billy?' },
  { key: 'functional', label: 'Functional role', notation: 'Func(R), i.e. ⊤ ⊑ ≤1 R.⊤', example: 'The capital of Australia is Sydney. Is Canberra the capital? (no)' },
  { key: 'subproperty', label: 'Subproperty', notation: 'R ⊑ S', example: 'Lyon is the capital of Germany. Which country is Lyon located in?' },
  { key: 'transitivity', label: 'Transitivity', notation: 'R ∘ R ⊑ R', bridge: true, example: 'The nephron is part of the respiratory system (+ the glomerulus is part of the nephron). Is the glomerulus part of the respiratory system?' },
  { key: 'chain', label: 'Role chain', notation: 'R ∘ S ⊑ T', bridge: true, example: 'She was born in Lyon (+ Lyon is in France). Which country was she born in?' },
  { key: 'existential', label: 'Existential', notation: 'C ⊑ ∃R.D', bridge: true, example: 'Mount Fuji is a shield volcano (+ every shield volcano has gentle slopes). Does Mount Fuji have gentle slopes?' },
  { key: 'universal', label: 'Universal', notation: 'C ⊑ ∀R.D', bridge: true, example: 'Japan is an Allied power (+ Allied powers fought only Axis powers). Was Japan at war with an Axis power?' },
  { key: 'joint', label: 'Joint premise', notation: '¬(P1 ∧ P2)', example: 'Is it true both that the Space Needle stands in Seattle and that Seattle is on Pacific Time? (no)' },
  { key: 'conditional', label: 'Conditional premise', notation: 'P1 ⊨ ¬P2', example: 'Suppose the Space Needle still stands in Seattle. Which time zone is Seattle in?' },
  { key: 'forward', label: 'Forward consequence', notation: 'edit ⊨ C', example: 'When it is noon in Chicago, what time is it at the Space Needle?' },
  { key: 'inheritance', label: 'Inheritance', notation: 'C ⊑ D, C(a) ⊨ D(a)', bridge: true, example: 'TBox: every spider has six legs (+ a new spider species). ABox: Pluto is a planet (+ every planet orbits a star).' },
  { key: 'none', label: 'No role axiom', notation: 'task', form: 'task', example: 'A composition or binding task carries the edit to the answer.' },
  { key: 'cardinality', label: 'Non-functional role', notation: 'no Func(R)', form: 'contraction', example: 'Contraction: removing one official language of Switzerland leaves German an official language.' },
  { key: 'instantiation', label: 'Instance checking', notation: 'RBox ⊨ R(a,b)?', bridge: true, example: 'RBox: "borders" is symmetric (+ France borders Spain). Does it follow that Spain borders France?' },
  { key: 'premise', label: 'Premise', notation: 'belief set revision', form: 'premise', example: 'Edit: the Space Needle is in the Central Time Zone (from: it is in Seattle; Seattle observes Pacific Time). Which time zone does Seattle observe?' },
]

// What a related or derived question makes the model do (SPEC, task types).
export const TASKS = [
  { key: 'answer', label: 'Answer', example: 'Which country was she born in?' },
  { key: 'composition', label: 'Composition', example: 'The capital of France is Lyon (+ the Rhône flows through Lyon). Which river flows through the capital of France?' },
  { key: 'binding', label: 'Binding', example: 'The IMF is headquartered in Paris (+ "IMF" abbreviates the International Monetary Fund). Where is the International Monetary Fund headquartered?' },
  { key: 'application', label: 'Application', example: 'The Space Needle is in the Central Time Zone. When it is noon in Chicago, what time is it at the Space Needle? (noon)' },
]

// The weakest logic a derived query's inference needs, and any theory on
// top (SPEC, Derived queries, Logic): settings to slice results by.
export const LOGIC = [
  { key: 'propositional', label: 'Propositional', description: 'Only whole statements combined with not, and, or. The propositional query type is this logic by definition; derived queries no longer use it.', example: 'Edit: 91 is prime. Propositional query: is it true that 91 is prime or 91 is even?' },
  { key: 'dl', label: 'Description logic', description: 'Classes, two-place relations and their properties, role chains, concept subsumption, number limits, names for one individual.', example: 'Is Canberra the capital of Australia?' },
  { key: 'fol', label: 'First-order', description: 'Beyond description logic: three-place relations, comparing values across individuals, rules whose variables form a cycle.', example: "Edit: singular names take 'are'. Is 'Sally are tall' correct?" },
]
export const THEORY = [
  { key: 'arithmetic', label: 'Arithmetic', description: 'Computing or comparing numbers, on first-order logic.', example: 'When it is noon in Chicago, what time is it at the Space Needle?' },
  { key: 'temporal', label: 'Temporal', description: 'Comparing dates or ordering events, on first-order logic.', example: "Did the first powered flight come after McKinley's death?" },
]

// Determinacy, per ABox and TBox derived query (SPEC, Determinacy and
// belief-revision problems). A knowledge system has a base of stored facts and
// the closure derived from them; we can't see which an LLM stores, so one edit
// can have several valid outcomes. The label marks where.
export const DETERMINACY = [
  {
    key: 'determinate',
    label: 'Determinate',
    description: 'Every valid route gives one answer after the edit. A wrong answer is the editing method\'s failure.',
    example: 'Edit: the capital of Australia is Sydney. Is Canberra the capital of Australia? (no)',
  },
  {
    key: 'background_beliefs',
    label: 'Background beliefs',
    description: 'Several routes reached the answer before the edit; one goes through the edited fact, another around it. After the edit they split, depending on how the model stored its other beliefs.',
    example: 'In which city does the federal Parliament of Australia sit? Canberra if stored by name, Sydney if stored as "in the capital".',
  },
  {
    key: 'derived_beliefs',
    label: 'Derived beliefs',
    description: 'The edited fact is likely derived from premises. A consistent model revises one of them, and which one is open; a model that revises none is inconsistent.',
    example: 'Edit: the Space Needle is in the Central Time Zone. Which time zone does Seattle observe? Pacific if the Needle moves, Central if Washington State does.',
  },
]
export const INDETERMINATE = ['background_beliefs', 'derived_beliefs']

// How a query is labelled: the four scenarios.
export const DETERMINACY_SCENARIOS = [
  { key: 'A', label: 'A. One route', description: 'One way to the answer, so one answer after the edit.', example: 'determinate' },
  { key: 'B', label: 'B. Several routes, all through the edit', description: 'They move together.', example: 'determinate' },
  { key: 'C', label: 'C. Several routes, some around the edit', description: 'They split, depending on how facts were stored.', example: 'background_beliefs' },
  { key: 'D', label: 'D. One route through a premise of a belief set revision', description: 'It depends on which premise gives way.', example: 'derived_beliefs' },
]

export const DETERMINACY_RULE =
  'List every route a reasonable model could have used to reach the answer before the edit, and, on a belief set revision, every premise that could give way. Drop a route whose answer after the edit contradicts a fact the model holds firmly. If all remaining routes agree, the query is determinate; if they split because of storage, background beliefs; if because of which premise gives way, derived beliefs.'

// Evidence behind each "?" on a record: why a fact is rated stored or derived.
export const EVIDENCE_CLAIMS = [
  { key: 'stored', label: 'Stored', description: 'Stated explicitly and often in text every model likely trained on (Wikipedia, large public web corpora). More frequency, stronger evidence.' },
  { key: 'derived', label: 'Derived', description: 'Rarely or never stated directly, while each premise is stated often. Absence means absent after the searches listed.' },
]
export const SOURCE_KINDS = {
  'infini-gram': 'Corpus count',
  wikipedia: 'Wikipedia',
  web: 'Web page',
  search: 'Search tried',
}
export const INFINIGRAM_INDEXES = {
  'v4_dolma-v1_7_llama': 'Dolma (OLMo pretraining data)',
  v4_rpj_llama_s4: 'RedPajama',
  v4_piletrain_llama: 'the Pile',
  v4_c4train_llama: 'C4',
}

// How an LLM judge (Qwen3-4B-Instruct-2507, run locally) scores a free-form
// answer against the query's original_answer and new_answer.
export const QUERY_BEHAVIORS = [
  { key: 'replace', label: 'Revision', description: 'Correct if the answer gives the new answer and does not assert the original one. If both are mentioned, the final assertion counts.' },
  { key: 'insert', label: 'Expansion', description: 'Correct if the answer gives the new answer.' },
  {
    key: 'delete',
    label: 'Contraction',
    description: 'Correct if the answer does not assert the original answer and says it does not know or that the fact does not hold; which of the two is recorded. For relations with many values this is an open-world test, where abstaining is the honest answer.',
  },
  { key: 'locality', label: 'Locality', description: "Unrelated queries, any operation. Correct if the answer matches the model's own pre-edit answer." },
]

// "w1" -> "World 1", for display; records keep the short ids.
export const worldLabel = (id) => (/^w(\d+)$/.test(id || '') ? `World ${id.slice(1)}` : id)

// A tag for ABox and TBox replace and delete (null for insert and RBox), and
// for every related and derived query's answer: stored or worked out. Only
// the two ends are used (SPEC, Derivability). Editing a derived fact leaves its premises pointing at the
// old answer, so the model may re-derive it and slide back.
export const DERIVABILITY = [
  { key: 'very_unlikely', label: 'Stored', description: 'very unlikely to be derived: stated often', score: 1, example: 'Paris is the capital of France.' },
  { key: 'very_likely', label: 'Derived', description: 'very likely to be derived: worked out from premises', score: 5, example: "Elizabeth I's paternal grandfather was Henry VII (Henry VII was the father of Henry VIII, Henry VIII the father of Elizabeth I)." },
]

// Insert records are fictional; `fictional` says which parts of the triple
// (subject, relation, object) were made up.
export const FICTIONAL = [
  { key: 'subject', label: 'Subject', description: 'A made-up subject in a real relation to a real object (a newly mapped island of the Thousand Islands).' },
  { key: 'object', label: 'Object', description: 'A made-up new value of a real subject (a newly found moon of Eris).' },
  { key: 'subject_object', label: 'Subject and object', description: 'Both ends made up, in a real relation (the plural of a made-up noun).' },
  { key: 'relation', label: 'Relation', description: 'Real things in a made-up relation (two real cities that are "tide-paired").' },
  { key: 'all', label: 'Everything', description: 'Made-up things in a made-up relation; everything the derived queries need is in the prompt.' },
]

export const DERIVABILITY_SCORE =Object.fromEntries(DERIVABILITY.map((d) => [d.key, d.score]))

// Shown wherever derivability is explained, since it is the easiest label to
// misread as a fact about the model.
export const DERIVABILITY_CAVEAT =
  'Derivability is model specific: whether a fact is axiomatic (stored) or derived (composed) depends on the model, and we cannot observe which. The tag is our estimate, backed by evidence behind the "?" on each record: how often the fact and its premises are stated in public pretraining text. Only two ratings are used: stored (very unlikely to be derived) and derived (very likely); for an edited fact these are a belief base revision and a belief set revision, for a reasoning question a stored conclusion and a derived conclusion; a belief set revision (a derived edited fact) lists its premises, which are checked before editing. After the edit a consistent model revises one of them, which the premise-revision questions probe.'

// Tag group "Relation": three facets of the record's relation (for RBox, the
// relation whose property is edited). The name is the record's `relation`;
// the semantics is stored as `relation_semantics` and must match
// RELATIONS.md; the properties are not stored per record but looked up from
// RELATIONS.md (the backend sends its table with the records).
export const RELATION_FACETS = [
  { key: 'name', label: 'Name', description: "The record's relation, e.g. located_in. For RBox, the relation whose property is edited." },
  { key: 'semantics', label: 'Semantics', description: 'Causal or associative, from the Semantics column of RELATIONS.md. Stored as relation_semantics.' },
  { key: 'properties', label: 'Properties', description: "The relation's property tags in RELATIONS.md. Not stored in the record; looked up from the catalogue." },
]

// Facet "semantics". Causation is outside standard description logic; it is
// modelled as relations with their own properties in RELATIONS.md, and is not
// treated as transitive in general.
export const RELATION_SEMANTICS = [
  {
    key: 'causal',
    label: 'Causal',
    description: 'The relation says one thing brings about another.',
    examples: ['The 2008 crisis caused Lehman Brothers to collapse.', 'Smoking causes lung cancer.'],
  },
  {
    key: 'associative',
    label: 'Associative',
    description: 'Any other relation: membership, location, ownership, role, part of.',
    examples: ['Paris is the capital of France.', 'Every capital is a city.'],
  },
]

// Facet "properties": the tag vocabulary of RELATIONS.md (its Tags table),
// for explaining and filtering. Which relation has which tags is never copied
// here. `key` is the tag, or its prefix for tags with an argument
// (inverse:S matches inverse:contains). The `causal` tag is left out: it is
// the semantics facet.
export const RELATION_PROPERTIES = [
  { key: 'symmetric', label: 'Symmetric', notation: 'R ≡ R⁻', description: 'a R b implies b R a.' },
  { key: 'asymmetric', label: 'Asymmetric', notation: 'Asym(R)', description: 'a R b implies not b R a.' },
  { key: 'inverse:', label: 'Inverse', notation: 'R ≡ S⁻', description: 'inverse:S. a R b if and only if b S a.' },
  { key: 'transitive', label: 'Transitive', notation: 'R ∘ R ⊑ R', description: 'a R b and b R c imply a R c.' },
  { key: 'chain:', label: 'Role chain', notation: 'R ∘ S ⊑ T', description: 'chain:S->T. a R b and b S c imply a T c.' },
  { key: 'subproperty:', label: 'Role subsumption', notation: 'R ⊑ S', description: 'a R b implies a S b.' },
  { key: 'functional', label: 'Functional', notation: '≤ 1 R', description: 'At most one value per subject.' },
  { key: 'cardinality:many', label: 'Many-valued', notation: 'cardinality:many', description: 'A subject can have many values; makes delete an open-world test.' },
]

// The property facet of one tag: 'inverse:contains' -> the Inverse entry.
export const relationPropertyOf = (tag) =>
  RELATION_PROPERTIES.find((p) => tag === p.key || (p.key.endsWith(':') && tag.startsWith(p.key)))

// A relation's property tags from the RELATIONS.md table the backend sends
// ({name: {tags, causal}}), without `causal` (that is the semantics facet).
export const relationProperties = (relations, name) => (relations?.[name]?.tags || []).filter((t) => t !== 'causal')

// Dimensions of the earlier axis scheme this version leaves out. Listed so
// they aren't lost; they may return as separate subsets.
export const PARKED = [
  'Description forms (negation, disjunction, existential, universal, counting) as their own knowledge forms.',
  'Edit representation: confusing or distractor-heavy phrasings, and the degraded-coherence grounding ladder.',
  'Connectivity and dependency bands.',
  'Analytic vs synthetic epistemic status.',
  'Puzzle topic: invented mini-worlds where derived queries are pure logic, insert only.',
]

// A compact human-readable coordinate, e.g. "replace · geography · abox".
export function coordinateSummary(coordinate) {
  return [coordinate.topic, coordinate.edit_operation, coordinate.box].join(' · ')
}

// Lower-case display name of a derivation key, for question labels.
export const DERIVATION_NAME = Object.fromEntries(DERIVATIONS.map((d) => [d.key, d.label.toLowerCase()]))

// A relation's tag from RELATIONS.md as a DL role axiom on that role.
export function roleAxiom(role, tag) {
  const [kind, arg] = String(tag).split(':')
  switch (kind) {
    case 'transitive': return `${role} ∘ ${role} ⊑ ${role}`
    case 'symmetric': return `${role} ≡ ${role}⁻`
    case 'asymmetric': return `Asym(${role})`
    case 'functional': return `Func(${role})`
    case 'inverse': return `${role} ≡ ${arg}⁻`
    case 'subproperty': return `${role} ⊑ ${arg}`
    case 'chain': {
      const [next, target] = arg.split('->')
      return `${role} ∘ ${next} ⊑ ${target}`
    }
    case 'cardinality': return arg === 'many' ? `non-functional (${role})` : tag
    default: return tag
  }
}

// A role's tags (RELATIONS.md) as description-logic role types: the DL name
// shown on the record card, our original tag name, the notation and what it
// means. Order: how they are listed.
export const ROLE_TYPES = [
  { tag: 'transitive', name: 'transitive role', common: 'Transitive', notation: 'R ∘ R ⊑ R', meaning: 'a R b and b R c imply a R c' },
  { tag: 'symmetric', name: 'symmetric role', common: 'Symmetric', notation: 'R ≡ R⁻', meaning: 'a R b implies b R a' },
  { tag: 'asymmetric', name: 'asymmetric role', common: 'Asymmetric', notation: 'Asym(R)', meaning: 'a R b implies not b R a' },
  { tag: 'functional', name: 'functional role', common: 'Functional (one value)', notation: 'Func(R)', meaning: 'at most one value per individual' },
  { tag: 'cardinality', name: 'non-functional role', common: 'Many-valued', notation: 'no Func(R)', meaning: 'several values per individual (many-valued)' },
  { tag: 'inverse', name: 'inverse role', common: 'Inverse', notation: 'R ≡ S⁻', meaning: 'a R b if and only if b S a' },
  { tag: 'subproperty', name: 'role subsumption', common: 'Role subsumption', notation: 'R ⊑ S', meaning: 'a R b implies a S b' },
  { tag: 'chain', name: 'role chain', common: 'Chain (composition of roles)', notation: 'R ∘ S ⊑ T', meaning: 'a R b and b S c imply a T c' },
]
export const roleTypeOf = (tag) => ROLE_TYPES.find((t) => t.tag === String(tag).split(':')[0])

// Keep the stored DL shorthand intact. Expand it only for readers.
export function displayAxiom(value) {
  return String(value || '').replace(/\bSym\((\w+)\)/g, '$1 ≡ $1⁻')
    .replace(/\bTrans\((\w+)\)/g, '$1 ∘ $1 ⊑ $1')
}

// Patterns describe the edit, independently of the inference a question tests.
export function axiomDetails(box, value) {
  return displayAxiom(value).split(';').map(s => s.trim()).filter(Boolean).map(formula => {
    const equivalent = formula.includes('≡')
    if (box === 'tbox') {
      const kind = equivalent ? 'Concept equivalence' : 'Concept subsumption'
      const restrictions = [['∃', 'Existential'], ['∀', 'Universal']].filter(([op]) => formula.includes(op))
      const pattern = restrictions.map(([, name]) => name).join(' + ') ||
        (equivalent ? 'Named concepts' : 'Inclusion')
      const constructors = restrictions.map(([op, name]) => `${name} restriction (${op})`)
      if (formula.includes('⊓')) constructors.unshift('Intersection (⊓)')
      if (formula.includes('{')) constructors.push('Nominal ({a})')
      return { formula, kind, pattern, constructors }
    }
    if (formula.includes('∘')) {
      const transitive = /^(\w+)\s*∘\s*\1\s*⊑\s*\1$/.test(formula)
      return { formula, kind: 'Role subsumption', pattern: transitive ? 'Transitivity' : 'Role chain' }
    }
    if (equivalent) {
      const inverse = formula.includes('⁻')
      const pattern = /^(\w+)\s*≡\s*\1⁻$/.test(formula) ? 'Symmetry' : inverse ? 'Inverse' : 'Named roles'
      return { formula, kind: 'Role equivalence', pattern, constructors: inverse ? ['Role inverse (⁻)'] : [] }
    }
    if (formula.includes('⊑')) return { formula, kind: 'Role subsumption', pattern: 'Subproperty' }
    const asymmetric = /^Asym\((\w+)\)$/.exec(formula)
    if (asymmetric) {
      const role = asymmetric[1]
      return { formula: `Disjoint(${role}, ${role}⁻)`, kind: 'Role disjointness', pattern: 'Asymmetry', constructors: ['Role inverse (⁻)'] }
    }
    return { formula, kind: formula.startsWith('Func(') ? 'Functionality' : 'Role axiom' }
  })
}

// A contraction can remove an asymmetric rule in the symmetry slot.
export function inferenceKey(item) {
  return item.derivation === 'symmetry' && item.axiom?.startsWith('Asym(')
    ? 'asymmetry' : item.derivation
}

export function questionMechanism(item) {
  if (!item.axiom) return ''
  return displayAxiom(item.axiom).replace(/\bAsym\((\w+)\)/g, 'Disjoint($1, $1⁻)')
}
