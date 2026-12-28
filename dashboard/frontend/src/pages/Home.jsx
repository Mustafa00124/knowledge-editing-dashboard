// The home page: what the study is about, at a glance. Same content as
// datasets/SidsDataset/README.md (the four parts and their tables), laid out
// to be read rather than navigated: the top bar already has the tabs.

const PARTS = [
  {
    n: 1,
    title: 'Benchmark structure',
    answers: 'What the dataset varies, in description-logic terms',
    hue: 0,
    groups: [
      {
        title: 'Topic',
        lead: 'Every topic has the same shape and the same count of each reasoning type, so a finding about reasoning is not a finding about one domain.',
        pills: ['People', 'Geography', 'History', 'Literature and arts', 'Finance', 'Technology', 'Biology', 'Chemistry', 'Physics', 'Mathematics'],
      },
      {
        title: 'Operation',
        lead: 'Which kind of belief change an editor handles. Revision = contraction + expansion, so each contraction and expansion record is paired with a revision record.',
        tables: [
          {
            head: ['Operation', 'Does', 'Right answer after'],
            rows: [
              ['Revision, belief base', 'replaces a stored fact or rule', 'the new answer, never the old'],
              ['Revision, belief set', 'replaces a derived fact, so a premise must give way', 'either premise may go, never both kept'],
              ['Contraction', 'removes a stored fact or rule', '“I don’t know”, never the old answer'],
              ['Expansion', 'adds a fact about made-up things', 'the new answer'],
            ],
          },
        ],
      },
      {
        title: 'Knowledge structure',
        lead: 'Description logic splits knowledge into facts (ABox), concept axioms (TBox) and role axioms (RBox). An edit changes one of them.',
        wide: true,
        tables: [
          {
            head: ['Box', 'Kind', 'Form', 'Example'],
            rows: [
              ['ABox', 'Concept assertion', 'a : C', 'Mount Shasta is a stratovolcano.'],
              ['ABox', 'Role assertion', 'R(a, b)', 'The Space Needle stands in Seattle.'],
              ['TBox', 'Concept equivalence', 'C ≡ D ⊓ ∃R.E', 'A person is a Jesuit if and only if they belong to the Society of Jesus.'],
              ['TBox', 'Concept subsumption', 'C ⊑ D', 'Every shield volcano is an effusive volcano.'],
              ['TBox', 'Existential restriction', 'C ⊑ ∃R.D', 'Every shield volcano has gentle slopes.'],
              ['TBox', 'Universal restriction', 'C ⊑ ∀R.D', 'Shield volcanoes erupt only fluid lava.'],
              ['RBox', 'Role equivalence (inverse or symmetry)', 'R ≡ S⁻ (R ≡ R⁻)', '“Capital of” is the inverse of “has capital”.'],
              ['RBox', 'Role chain (transitivity)', 'R ∘ S ⊑ T (R ∘ R ⊑ R)', 'Standing in a city that is in a time zone puts you in that time zone.'],
              ['RBox', 'Role subsumption', 'R ⊑ S', 'A capital is located in its country.'],
              ['RBox', 'Functional', 'at most one value per subject', 'A landmark stands in one city.'],
            ],
          },
          {
            caption: 'Stored or derived (a tag on the edited fact and on each reasoning question)',
            head: ['Value', 'Meaning'],
            rows: [
              ['Stored (belief base revision; stored conclusion)', 'the fact or conclusion is written often (corpus counts, Wikipedia), so a model can hold it directly'],
              ['Derived (belief set revision; derived conclusion)', 'the fact or conclusion is hardly ever written, so the model must work it out'],
            ],
          },
        ],
      },
      {
        title: 'Question types',
        lead: 'Main revisions have 17 questions across all three boxes. The two conditional questions ask for True, False or Unknown.',
        wide: true,
        tables: [
          {
            head: ['Group', 'Question type', 'Per record (ABox)', 'TBox, RBox'],
            rows: [
              ['Edit', 'Direct; Functional (the old answer, now ruled out)', '1, 1', '1, 1'],
              ['Invariance', 'Contextual (behind a distracting sentence); Paraphrase; Cross-lingual (zh, es)', '1, 1, 2', '1, 1, 2'],
              ['Logical entailment', 'Propositional reasoning (negation, conjunction, disjunction, modus ponens, modus tollens)', '5', '5'],
              ['', 'Concept reasoning, relational reasoning or premise revision (by edit kind, below)', '4', '4 (2 with the premise in the question)'],
              ['Locality', 'Unrelated near; Unrelated far', '1, 1', '1, 1'],
            ],
          },
          {
            caption: 'Which reasoning goes with which edit',
            head: ['Edit', 'Reasoning questions'],
            rows: [
              ['ABox concept assertion', 'Concept reasoning: inheritance, existential, universal'],
              ['ABox role assertion', 'Relational reasoning: inverse, role chain, subproperty'],
              ['TBox edit', 'Concept reasoning of the edited axiom’s kind'],
              ['RBox edit', 'Relational reasoning of the edited axiom’s kind'],
              ['Belief set revision, or an edit with two ways out', 'Premise revision: joint, conditional, forward'],
            ],
          },
        ],
      },
    ],
  },
  {
    n: 2,
    title: 'What we measure',
    answers: 'Which editors, on which models, judged how',
    hue: 70,
    groups: [
      {
        title: 'Editing methods',
        lead: 'Which approach to editing propagates and stays contained.',
        tables: [
          {
            head: ['Family', 'Methods'],
            rows: [
              ['Fine-tuning', 'FT-M, LoRA'],
              ['Locate then edit', 'ROME, AlphaEdit, FiDAL'],
              ['Neuron editing', 'FiNE'],
              ['Portability editors', 'IFMET, LTI, LoCo'],
            ],
          },
        ],
      },
      {
        title: 'Models',
        lead: 'Four modern instruction-tuned models across families and sizes.',
        pills: ['Qwen3-4B-Instruct', 'Olmo-3-7B-Instruct', 'Llama-3.1-8B-Instruct', 'Mistral-7B-Instruct'],
      },
      {
        title: 'Metrics',
        lead: 'Our names say what is measured; the usual name is beside each. Everything from cross-lingual to premise revision is usually reported as one number, portability: we break it down.',
        wide: true,
        tables: [
          {
            head: ['Group', 'Metric', 'Usual name', 'Over'],
            rows: [
              ['Invariance', 'Rewrite', 'reliability', 'direct'],
              ['', 'Paraphrase', 'paraphrase', 'paraphrase'],
              ['', 'Context robustness', 'context robustness (CHED)', 'contextual'],
              ['Invariance and portability', 'Cross-lingual', 'cross-lingual portability', 'cross-lingual'],
              ['Portability', 'Answer retraction', 'portability', 'functional'],
              ['', 'Propositional reasoning', 'portability', 'propositional'],
              ['', 'Concept reasoning', 'portability', 'inheritance, existential, universal'],
              ['', 'Relational reasoning', 'portability', 'inverse, role chain, subproperty'],
              ['', 'Premise revision', 'portability (largely new)', 'joint, conditional, forward'],
              ['Locality', 'Locality', 'locality', 'unrelated near, far'],
              ['Fluency', 'Answer diversity', 'fluency', 'English answers'],
              ['', 'Grammar', 'not usually measured', 'English answers'],
            ],
          },
        ],
      },
    ],
  },
  {
    n: 3,
    title: 'Hyperparameter tuning',
    answers: 'How each method is set up fairly before it is compared',
    hue: 150,
    groups: [
      {
        title: 'Dev split',
        lead: 'Tuning never sees the test set: the splits share no fact or subject.',
        tables: [
          {
            head: ['Split', 'Records', 'Used for'],
            rows: [
              ['Dev', '120', 'hyperparameter tuning'],
              ['Main', '600 (10 topics, 3 operations, 20 records)', 'the results we report'],
            ],
          },
        ],
      },
      {
        title: 'Search',
        lead: 'Tuned per model on the dev records. One rule for every method: the best mean of paraphrase, portability (the reasoning questions), cross-lingual and propositional reasoning, among settings that pass the rewrite, fluency and locality gates.',
        wide: true,
        tables: [
          {
            head: ['Stage', 'Design', 'Finds'],
            rows: [
              ['1. Screen', 'two-level factorial: every setting at a low and a high value, all crossed, plus centre runs', 'which settings matter, and in which direction'],
              ['2. Sweep', 'one at a time: 8 to 10 values of each setting that matters, the others held', 'the exact value of each setting'],
            ],
          },
        ],
      },
      {
        title: 'Hyperparameters per method',
        lead: 'Which matter is preliminary, from the first search.',
        wide: true,
        tables: [
          {
            head: ['Method', 'Matter', 'Matter little'],
            rows: [
              ['FT-M', 'layer, norm constraint', 'learning rate, steps, weight decay'],
              ['LoRA', 'learning rate, alpha, target matrices, layer window', 'rank, steps, weight decay'],
              ['LoCo', 'learning rate, steps, alpha, constraint', 'rank, implication count and length, completion weight'],
              ['FiNE', 'learning rate, neuron count', 'alpha, beta, gamma, last layer'],
              ['ROME', 'clamp, layer, v_lr, gradient steps', 'KL weight, weight decay'],
              ['AlphaEdit', 'clamp, v_lr, layer window', 'mom2 weight, KL weight, weight decay'],
              ['FiDAL', 'candidate layers, clamp, v_lr', 'gradient steps, mom2 weight, KL weight'],
              ['IFMET', 'NLL weight, v_lr', 'support count, deep layers, mom2 weight, KL weight'],
              ['LTI', 'clamp, layer window', 'v_lr, NLL weight, mid layers, mid and last KL, mom2 weight'],
            ],
          },
        ],
      },
    ],
  },
  {
    n: 4,
    title: 'Validity checks',
    answers: 'Why the records can be trusted',
    hue: 220,
    groups: [
      {
        title: 'Logic verification',
        lead: 'Guards against wrong logic or an unsound translation from English to logic. Every record is encoded and checked with the HermiT reasoner (Z3 for arithmetic).',
        tables: [
          {
            head: ['Check', 'Passes when'],
            rows: [
              ['Before the edit', 'every original answer follows'],
              ['After the edit', 'every new answer follows, from the axiom the question names'],
              ['Functional', 'the old answer is ruled out after the edit'],
              ['Premise revision', 'the joint question fails in every repair, each conditional holds in its own'],
              ['Consistency', 'one way out is a normal record; two or more make it premise revision'],
            ],
          },
        ],
      },
      {
        title: 'Model audit',
        lead: 'Guards against testing knowledge the models never had. Each model answers before any edit.',
        tables: [
          {
            head: ['Check', 'Passes when'],
            rows: [
              ['Original fact held', 'direct and paraphrase get the original (tagged per model)'],
              ['Premises and bridges held', 'the model knows what a question relies on'],
              ['Expansion is new', 'no model already holds an expanded fact'],
            ],
          },
        ],
      },
      {
        title: 'Evidence check',
        lead: 'Guards against mislabelling stored and derived knowledge. Pretraining-corpus counts (infini-gram, over Dolma and RedPajama) and Wikipedia stand in for what a model has stored. Only clear extremes are used; anything in between is replaced, not labelled.',
        tables: [
          {
            head: ['Label', 'Passes when'],
            rows: [
              ['Stored', 'counted often in both corpora (a phrase 100 times, a co-occurrence 1,000 times), and stated in the subject’s Wikipedia article'],
              ['Derived', 'rare in both corpora (under about 100), and not stated in the subject’s Wikipedia article'],
            ],
          },
        ],
      },
      {
        title: 'Automated rules',
        lead: 'Guards against leaks, duplicates, missing evidence and gaps in coverage, some with an LLM judge.',
        tables: [
          {
            head: ['Group', 'Checks'],
            rows: [
              ['Wording', 'stable subjects, no answer in the prompt'],
              ['Uniqueness', 'no repeated edits, no shared facts between splits'],
              ['Evidence', 'every fact backed, every reasoning answer changes'],
              ['Measurement', 'locality catches leaks, yes/no balanced'],
              ['Coverage', 'every record has its questions, reasoning types balanced per topic'],
              ['Runs', 'every method runs on every edit, operations paired'],
            ],
          },
        ],
      },
      {
        title: 'Review',
        lead: 'Humans and agents (Codex and Claude) mark every record and question green or red under two rules.',
        tables: [
          {
            head: ['Rule', 'Asks'],
            rows: [
              ['Clear and sensible', 'is the edit and each question unambiguous?'],
              ['Serves the purpose', 'does the record help answer the question we study?'],
            ],
          },
          {
            caption: 'What review caught in the previous version (share of flags)',
            head: ['Problem', 'Share', 'Looks like'],
            rows: [
              ['Answerable without the knowledge', '73%', 'a yes/no default passes, the prompt gives it away, the property is part of the word’s meaning'],
              ['Logic and link errors', '10%', 'does not follow from the edit, answer does not move, wrong gold'],
              ['Ambiguous framing', '8%', 'more than one fair answer, unclear negation or scope'],
              ['Record hygiene', '5%', 'out-of-date notes, wrong labels, evidence problems'],
              ['Edit design', '4%', 'clashes with firmly held knowledge, contested facts'],
            ],
          },
        ],
      },
    ],
  },
]

function StudyTable({ caption, head, rows }) {
  return (
    <div className="study-table-wrap">
      {caption && <div className="study-caption">{caption}</div>}
      <table className="study-table">
        <thead>
          <tr>{head.map((h) => <th key={h}>{h}</th>)}</tr>
        </thead>
        <tbody>
          {rows.map((r) => (
            <tr key={r[0]}>{r.map((c, i) => <td key={i}>{c}</td>)}</tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

export default function Home() {
  return (
    <div className="home">
      <section className="home-hero">
        <h1>DL Edit</h1>
        <p className="home-byline">A family of benchmarks for knowledge editing and belief revision</p>
        <div className="home-intro-body">
          <p className="home-intro">
            <strong>DL Edit Core 1</strong> tests how an edited premise or rule changes an immediate
            conclusion. <strong>DL Edit Core 2</strong> uses the same edits and asks a follow-up
            question that requires additional facts or rules. <strong>DL Edit General</strong> covers
            a broader range of edits and their consequences.
          </p>
          <p className="home-intro">
            Knowledge-editing research has increasingly recognized that successfully rewriting an individual
            fact does not necessarily mean that the model's knowledge has been updated. A successful edit must
            also propagate to other knowledge that depends on it, a property commonly evaluated
            as <em>portability</em>. However, portability is not a single phenomenon. Knowledge can be connected
            through different types and degrees of relationships, each requiring different forms of reasoning.
            Existing benchmarks investigate aspects of this problem, but lack a unified framework for
            systematically organizing these connections and evaluating their consequences.
          </p>
          <p className="home-intro">
            DL Edit General addresses this gap by organizing knowledge and its entailments through Description
            Logic. ABox, TBox, and RBox distinguish facts about individuals, conceptual rules, and properties of
            relations, respectively. These structures determine what kinds of consequences can follow from an
            edit. The benchmark uses formally verified entailments to construct questions that test whether an
            edit propagates across different logical relationships and levels of reasoning.
          </p>
          <p className="home-intro">
            The dataset further draws on belief revision to distinguish insertion,
            replacement, and deletion, and to examine the inherent difficulties of modifying a knowledge
            system. In particular, whether knowledge is explicitly represented or only follows from other
            knowledge can fundamentally affect how it can be revised. Some revisions admit multiple logically
            valid outcomes rather than a unique ground truth. DL Edit General explicitly identifies these cases,
            allowing failures arising from inherent ambiguity to be distinguished from failures of the editing
            method itself.
          </p>
          <p className="home-intro">
            Finally, the benchmark extends evaluation beyond commonly studied older models and editing methods.
            It evaluates a broader range of methods, including recent approaches designed to improve
            portability or dynamically select editing locations, across four modern instruction-tuned language
            models.
          </p>
        </div>
        <h2 className="home-question-label">Central research question</h2>
        <blockquote className="home-question">
          Under what knowledge structures, belief revision operations, and forms of logical dependence can
          parameter-based knowledge editing succeed, and to what extent can edits propagate correctly while
          preserving unrelated knowledge?
        </blockquote>
      </section>

      <ol className="study-overview">
        {PARTS.map((p) => (
          <li key={p.n} className="study-overview-item" style={{ '--part-shift': p.hue }}>
            <span className="study-num">{p.n}</span>
            <span className="study-overview-title">{p.title}</span>
            <span className="study-overview-answers">{p.answers}</span>
            <span className="study-overview-contains">{p.groups.map((g) => g.title).join(' · ')}</span>
          </li>
        ))}
      </ol>

      {PARTS.map((p) => (
        <section key={p.n} className="study-part" style={{ '--part-shift': p.hue }}>
          <header className="study-part-head">
            <span className="study-num">{p.n}</span>
            <div>
              <h2>{p.title}</h2>
              <p>{p.answers}</p>
            </div>
          </header>
          <div className="study-groups">
            {p.groups.map((g) => (
              <article key={g.title} className={`study-group${g.wide ? ' is-wide' : ''}`}>
                <h3>{g.title}</h3>
                <p className="study-lead">{g.lead}</p>
                {g.pills && (
                  <div className="study-pills">
                    {g.pills.map((x) => <span key={x} className="study-pill">{x}</span>)}
                  </div>
                )}
                {g.tables?.map((t, i) => <StudyTable key={i} {...t} />)}
              </article>
            ))}
          </div>
        </section>
      ))}
    </div>
  )
}
