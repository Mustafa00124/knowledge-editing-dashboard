import { useEffect } from 'react'
import {
  BOXES,
  DERIVATIONS,
  TASKS,
  EDITS_PER_CELL_GOAL,
  EDIT_OPERATIONS,
  KNOWLEDGE_FORMS,
  METRICS,
  PARKED,
  QUERY_BEHAVIORS,
  QUERY_TYPES,
  RBOX_QUERY_TYPES,
  RELATION_FACETS,
  RELATION_PROPERTIES,
  RELATION_SEMANTICS,
  DERIVABILITY,
  DERIVABILITY_CAVEAT,
  DETERMINACY,
  DETERMINACY_RULE,
  DETERMINACY_SCENARIOS,
  EVIDENCE_CLAIMS,
  LOGIC,
  THEORY,
  TOPICS,
} from '../../lib/sidsDatasetTaxonomy.js'

// Reference panel for the categorization scheme, opened from the "?" beside
// the dataset's name. Everything here is sourced from
// sidsDatasetTaxonomy.js, so the panel cannot drift from what the browser
// renders.
function ValueList({ values }) {
  return (
    <dl className="sids-axis-values">
      {values.map((value) => (
        <div key={value.key}>
          <dt>{value.label}</dt>
          <dd>
            {value.bridge && <span className="sids-degrades">bridge</span>}
            {value.notation && <><code>{value.notation}</code> </>}
            {value.description}
            {value.examples && <em> {value.examples.join(' · ')}</em>}
            {value.example && <em> {value.example}</em>}
          </dd>
        </div>
      ))}
    </dl>
  )
}

const CELLS = TOPICS.length * EDIT_OPERATIONS.length * KNOWLEDGE_FORMS.length
const EDITS = CELLS * EDITS_PER_CELL_GOAL
const QUERIES_PER_EDIT = QUERY_TYPES.reduce((n, q) => n + q.count, 0)
const RBOX_QUERIES_PER_EDIT = RBOX_QUERY_TYPES.reduce((n, q) => n + q.count, 0)
// RBox is one knowledge form per topic and operation; its edits carry fewer queries.
const RBOX_EDITS = TOPICS.length * EDIT_OPERATIONS.length * EDITS_PER_CELL_GOAL
const QUERY_GOAL = (EDITS - RBOX_EDITS) * QUERIES_PER_EDIT + RBOX_EDITS * RBOX_QUERIES_PER_EDIT

export default function SidsDatasetInfoModal({ onClose }) {
  useEffect(() => {
    const onKey = (e) => { if (e.key === 'Escape') onClose() }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [onClose])

  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div
        className="modal sids-info-modal"
        onClick={(e) => e.stopPropagation()}
        role="dialog"
        aria-modal="true"
        aria-label="About Sid's Dataset"
      >
        <div className="modal-header">
          <div className="modal-title-group">
            <h2>Sid's Dataset</h2>
            <span className="sids-info-tag">categorization reference</span>
          </div>
          <button type="button" className="btn-plain" onClick={onClose} aria-label="Close">✕</button>
        </div>

        <div className="modal-body sids-info-body">
          <section>
            <h3>Overview</h3>
            <p>
              Published editing benchmarks test a narrow notion of knowledge, mostly simple factual triples, and measure
              generalization with paraphrases. This one spans facts, rules and properties of relations, causal and
              associative, and measures generalization with questions that <strong>logically follow</strong> from the
              edit.
            </p>
            <p className="dataset-note">
              Levels: topic, then belief revision operation, then knowledge form, then a fixed set of questions per record
              type (15 on an ABox record, 7 or 8 on a TBox or RBox record; TEMPLATES.md). Two splits: the main split (test,
              20 records per topic and operation) and a dev split for tuning (6 per topic and operation, no fact shared
              with main). Classes and relations are catalogued in <code>CONCEPTS.md</code> and <code>RELATIONS.md</code>.
            </p>
          </section>

          <section>
            <h3>1. Topic</h3>
            <p className="dataset-note">
              A diversity control, and how records are organized: {TOPICS.map((t) => t.label).join(' · ')}
            </p>
          </section>

          <section>
            <h3>2. Belief revision operation</h3>
            <p className="dataset-note">
              The three AGM operations: expansion adds a belief, revision replaces one while staying consistent, contraction
              removes one. Records store them as insert, replace and delete.
            </p>
            <ValueList values={EDIT_OPERATIONS} />
          </section>

          <section>
            <h3>3. Knowledge form</h3>
            <div className="sids-axis">
              <h4>DL box <span className="sids-rubric-q">how description logic divides a knowledge base</span></h4>
              <ValueList values={BOXES} />
            </div>
            <p className="dataset-note">
              {TOPICS.length} topics × {EDIT_OPERATIONS.length} operations × {KNOWLEDGE_FORMS.length} forms ={' '}
              {EDIT_OPERATIONS.length * TOPICS.length * KNOWLEDGE_FORMS.length} cells.
            </p>
          </section>

          <section>
            <h3>4. Queries</h3>
            <dl className="sids-axis-values">
              {QUERY_TYPES.map((q) => (
                <div key={q.key}>
                  <dt>{q.count} × {q.label}</dt>
                  <dd><span className="sids-degrades">{q.metric}</span>{q.description}</dd>
                </div>
              ))}
            </dl>
            <div className="sids-axis">
              <h4>TBox and RBox records <span className="sids-rubric-q">7 or 8 questions: the edit changes a rule, asked of one instance</span></h4>
              <dl className="sids-axis-values">
                {RBOX_QUERY_TYPES.map((q) => (
                  <div key={q.key}>
                    <dt>{q.count} × {q.label}</dt>
                    <dd><span className="sids-degrades">{q.metric}</span>{q.description}</dd>
                  </div>
                ))}
              </dl>
            </div>
            <div className="sids-axis">
              <h4>Reasoning types <span className="sids-rubric-q">what a reasoning question's answer rests on</span></h4>
              <p>
                Concept reasoning (TBox axioms): concept equivalence C ≡ D, concept subsumption C ⊑ D, existential C ⊑ ∃R.D, universal C ⊑ ∀R.D. Relational
                reasoning (RBox axioms): inverse (symmetry a special case), role chain (transitivity a special case),
                role subsumption. Premise revision: the premises of a derived fact, on a belief set revision only. Every
                question goes through the edit; ABox records ask four, TBox and RBox records two or three of different
                subtypes on one instance (TEMPLATES.md section 2 says which edit can carry which).
              </p>
              <p className="dataset-note">
                Each reasoning question is written without its bridge fact; the bridge is checked on its own, and the
                audit and evaluation add hinted versions (bridge, rule, both). A justification check (justify.py) confirms
                each label from the axioms the reasoner actually used, shown in the logic-check window.
              </p>
            </div>
            <div className="sids-axis">
              <h4>Logic <span className="sids-rubric-q">the weakest logic a derived query's inference needs</span></h4>
              <ValueList values={LOGIC} />
              <p>And any theory on top of first-order logic:</p>
              <ValueList values={THEORY} />
              <p className="dataset-note">
                A setting to slice results by, so we can see where parameter editing works and where it stops working.
              </p>
            </div>
          </section>

          <section>
            <h3>Belief revision</h3>
            <p>
              A knowledge system holds a <strong>base</strong> of stored facts and the <strong>closure</strong> derived from
              them. A <strong>belief base revision</strong> edits a stored fact; a <strong>belief set revision</strong> edits a
              derived fact, so at least one of its premises must give way, and the premise-revision questions probe which.
              Every other edit must leave no real choice: applied with the record's facts held fixed it is consistent, or
              exactly one other belief has to go (named in the record's notes). Universal conflicts and rule conflicts are
              avoided, not asked.
            </p>
            <div className="sids-axis">
              <h4>Shape per topic</h4>
              <p>
                Main split, revision: ABox 8 (3 concept assertions, 3 role assertions, 2 belief set revisions), TBox 6,
                RBox 6, so 56 reasoning questions per topic. Contraction removes each revision's original fact (questions
                expect "I don't know"); expansion adds its new value with made-up parts. Dev split: 6 records per
                operation, one of each edit kind.
              </p>
            </div>
            <div className="sids-axis">
              <h4>Evidence <span className="sids-rubric-q">the "?" beside a fact on each record</span></h4>
              <ValueList values={EVIDENCE_CLAIMS} />
              <p className="dataset-note">
                Sources are corpus counts (infini-gram over public pretraining data such as Dolma, OLMo's training set),
                Wikipedia and other pages with the sentence quoted, and the searches tried. Seeing a fact in training text
                shows a model saw it, not how it stores it, so the rating stays an estimate.
              </p>
            </div>
          </section>

          <section>
            <h3>Evaluation</h3>
            <p>
              Free-form answers to a fixed question template, each judged by a local LLM judge against the query's
              original and new answers (no alias or forbidden lists). The judge only labels which answer a response
              gives (original, new, other, none or unclear); a fixed table turns that label into pass or fail:
            </p>
            <dl className="sids-axis-values">
              {METRICS.map((m) => (
                <div key={m.key}>
                  <dt>{m.label}{m.usual ? <span className="sids-rubric-q"> usually: {m.usual}</span> : null}</dt>
                  <dd>over {m.over}; {m.reported}.</dd>
                </div>
              ))}
            </dl>
            <ValueList values={QUERY_BEHAVIORS} />
          </section>

          <section>
            <h3>Tags</h3>
            <p>
              Not layers of the taxonomy: tags that describe each record further, so results can be sliced by them
              within any cell.
            </p>
            <h4>Change <span className="sids-rubric-q">every record but expansion</span></h4>
            <p>What the edit does: revision shows the old value and the new one, contraction the old fact → unknown, and TBox or RBox records the old rule → the new rule.</p>
            <h4>Relation <span className="sids-rubric-q">every record; for RBox, the relation whose property is edited</span></h4>
            <p>Three facets of the record's relation:</p>
            <ValueList values={RELATION_FACETS} />
            <p>Semantics takes one of two values:</p>
            <ValueList values={RELATION_SEMANTICS} />
            <p>Properties are any of these tags:</p>
            <ValueList values={RELATION_PROPERTIES} />
            <p className="dataset-note">
              RELATIONS.md is the one place a relation's properties are defined, so records do not copy them.
            </p>
            <h4>Derivability <span className="sids-rubric-q">edited facts, and every reasoning question's conclusion</span></h4>
            <p>
              Whether a model holds a fact as a <strong>stored</strong> claim or <strong>works it out</strong> from other
              knowledge. Only the two ends are used. For an edited fact this is the kind of revision: a belief base
              revision edits a stored fact, a belief set revision edits a derived one (main-split ABox revision, 2 per
              topic). For a reasoning question it tags the conclusion, shown as stored conclusion or derived conclusion:
            </p>
            <ValueList values={DERIVABILITY} />
            <p className="dataset-note">{DERIVABILITY_CAVEAT}</p>
          </section>

          <section>
            <h3>Parked from the previous version</h3>
            <ul className="sids-questions">
              {PARKED.map((p) => <li key={p}>{p}</li>)}
            </ul>
          </section>

          <section>
            <h3>Size goal</h3>
            <p>
              {TOPICS.length} topics, each with 60 main-split records (20 per operation) and 18 dev records, so{' '}
              <strong>{(TOPICS.length * 60).toLocaleString()} main and {(TOPICS.length * 18).toLocaleString()} dev records</strong>.
              Built topic by topic from vetted inventories (Geography and People so far).
            </p>
          </section>
        </div>
      </div>
    </div>
  )
}
