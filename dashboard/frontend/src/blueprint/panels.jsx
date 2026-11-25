import { Component, useMemo, useState } from 'react'
import * as P from './parse.js'

// ---- shared bits ------------------------------------------------------

// **bold** and `code` inside a table cell.
export function Inline({ text }) {
  const parts = String(text).split(/(\*\*.+?\*\*|`[^`]+`)/g).filter(Boolean)
  return parts.map((p, i) =>
    p.startsWith('**') ? <strong key={i}>{p.slice(2, -2)}</strong>
      : p.startsWith('`') ? <code key={i}>{p.slice(1, -1)}</code>
        : <span key={i}>{p}</span>)
}

const BOX_SHIFT = { concept: 0, role: 72, set: 144, tbox: 216, rbox: 288 }
const FAMILY_SHIFT = [0, 72, 144, 216]
const KW_BADGE = { CA: 'ca', TBox: 'tbox', ABox: 'abox' }

function Kw({ kind, children, title }) {
  return <span className={`kw kw-${kind}`} title={title}>{children}</span>
}

function Panel({ title, hint, children }) {
  return (
    <section className="bp-panel">
      <header className="bp-panel-head"><h3>{title}</h3>{hint && <span>{hint}</span>}</header>
      {children}
    </section>
  )
}

function TopicTabs({ topics, value, onChange, counts }) {
  return (
    <div className="subnav bp-topictabs" role="tablist" aria-label="Topic">
      {topics.map((t) => (
        <button key={t} type="button" role="tab" aria-selected={t === value} className={`subnav-tab${t === value ? ' active' : ''}`} onClick={() => onChange(t)}>
          {t}{counts && <small> {counts[t]}</small>}
        </button>
      ))}
    </div>
  )
}

function UsedBy({ ids }) {
  if (!ids || !ids.length) return <span className="bp-dim" title="No current record uses it">unused</span>
  return <span className="bp-usedby" title={ids.join('\n')}>{ids.length} record{ids.length === 1 ? '' : 's'}</span>
}

// ---- Templates --------------------------------------------------------

function TemplatesGlance({ md }) {
  const layout = P.parseLayout(md)
  const fams = P.parseReasoning(md)
  const groups = P.parseGroups(md)
  const rules = P.parseRules(md)
  if (!layout && !fams && !groups && !rules) return null
  const kindsPresent = layout ? P.BOX_KINDS.filter((k) => layout.some((r) => r.box?.key === k.key)) : []
  return (
    <div className="bp-glance">
      {layout && (
        <Panel title="Record layout per topic" hint="one colour per edit kind; ABox records carry 4 reasoning questions, TBox and RBox records 2 or 3">
          <div className="bp-legend">
            {kindsPresent.map((k) => (
              <span key={k.key} className="bp-key" style={{ '--shift': BOX_SHIFT[k.key] }}><i />{k.label}</span>
            ))}
          </div>
          <div className="bp-layout">
            {layout.map((r, i) => (
              <div key={i} className="bp-layout-row" style={{ '--shift': r.box ? BOX_SHIFT[r.box.key] : 0 }}>
                <span className="bp-ids">{r.ids}</span>
                <span className="bp-kind"><Inline text={r.kind} /></span>
                <span className="bp-qs"><Inline text={r.questions} /></span>
              </div>
            ))}
          </div>
        </Panel>
      )}
      {fams && (
        <Panel title="Reasoning families" hint="what each logical-entailment question tests">
          <div className="bp-cards">
            {fams.map((f, i) => (
              <div key={f.name} className="bp-card" style={{ '--shift': FAMILY_SHIFT[i % 4] }}>
                <h4>{f.name}</h4>
                <ul className="bp-subtypes">
                  {f.subtypes.map((s, j) => (
                    <li key={j}>
                      <span className="bp-chip">{s.name}</span>
                      {s.axiom && <code>{s.axiom}</code>}
                      {s.special && <span className="bp-dim">{s.special}</span>}
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
        </Panel>
      )}
      {groups && (
        <Panel title="Question groups on every record" hint="count per record">
          <div className="bp-strip">
            {groups.map((g, i) => (
              <div key={g.name} className="bp-strip-group" style={{ '--shift': FAMILY_SHIFT[i % 4] + 36 }}>
                <b>{g.name}</b>
                <div>
                  {g.items.map((it) => (
                    <span key={it.key} className="bp-chip" title={it.count}>
                      <code>{it.key}</code><em>{/^\d+/.exec(it.count)?.[0] || it.count}</em>
                      {/only/i.test(it.count) && <small>ABox only</small>}
                    </span>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </Panel>
      )}
      {rules && (
        <Panel title="Rules to keep in mind" hint="numbered rules for every question, and the audit rulings">
          <div className="bp-rules">
            {rules.map((r, i) => (
              <div key={i} className={`bp-rule ${r.source === 'Audit' ? 'is-audit' : ''}`}>
                <span className="bp-rule-tag">{r.source === 'Audit' ? 'Audit' : `Rule ${rules.slice(0, i + 1).filter((x) => x.source === 'Rule').length}`}</span>
                <div><strong>{r.title || 'Rule'}</strong><p>{P.firstSentence(r.body)}</p></div>
              </div>
            ))}
          </div>
        </Panel>
      )}
    </div>
  )
}

// ---- Inventories ------------------------------------------------------

function ProfileBadge({ p }) {
  const kind = p === '1:1' ? 'p11' : p === 'N:1' ? 'pn1' : 'pnm'
  return <Kw kind={kind}>{p}</Kw>
}

function Hint({ hint }) {
  if (!hint) return null
  return (
    <span className="bp-hints">
      {/stored/.test(hint) && <Kw kind="stored">stored</Kw>}
      {/derived/.test(hint) && <Kw kind="derived">derived</Kw>}
    </span>
  )
}

function InventoryGlance({ md }) {
  const inv = P.parseInventory(md)
  if (!inv) return null
  return (
    <div className="bp-glance">
      {inv.slots.length > 0 && (
        <Panel title="Slot plan" hint="the revision edit per slot; contraction and expansion repeat the slots">
          <div className="table-wrap">
            <table className="bp-rel bp-slots">
              <thead><tr><th>Id</th><th>Edit</th><th>Instance</th><th>Reasoning questions</th></tr></thead>
              <tbody>
                {inv.slots.map((r, i) => (
                  <tr key={i}><td><code>{r.id}</code></td><td>{r.edit}</td><td>{r.instance}</td><td className="bp-dim">{r.questions}</td></tr>
                ))}
              </tbody>
            </table>
          </div>
          {inv.dev && <p className="bp-dev"><b>Dev split.</b> {inv.dev.replace(/^Dev[^:]*:\s*/i, '')}</p>}
        </Panel>
      )}
      {inv.belief && (
        <Panel title="Belief set revision facts" hint="slots 0007, 0008 and dev d104">
          <div className="table-wrap">
            <table className="bp-rel">
              <thead><tr>{inv.belief.header.map((h) => <th key={h}>{h}</th>)}</tr></thead>
              <tbody>{inv.belief.rows.map((r, i) => <tr key={i}>{r.map((c, j) => <td key={j}>{c}</td>)}</tr>)}</tbody>
            </table>
          </div>
        </Panel>
      )}
      {inv.concepts.length > 0 && (
        <Panel title="Concept pairs" hint={`${inv.concepts.length} pairs`}>
          <div className="bp-cards">
            {inv.concepts.map((c, i) => (
              <div key={i} className="bp-card" style={{ '--shift': 0 }}>
                <h4 className="bp-pair"><code>{c.pair[0]}</code>{c.pair[1] && <><span>/</span><code>{c.pair[1]}</code></>}</h4>
                <div className="bp-badges">
                  {c.usage.map((u) => <Kw key={u} kind={KW_BADGE[u]} title={u === 'CA' ? 'ABox concept assertion' : 'TBox edits'}>{u}</Kw>)}
                  {!c.usage.length && c.usageText && <span className="bp-dim">{P.firstSentence(c.usageText, 60)}</span>}
                  <Hint hint={c.hint} />
                </div>
                <p>{P.firstSentence(c.why, 140)}</p>
              </div>
            ))}
          </div>
        </Panel>
      )}
      {inv.roles.length > 0 && (
        <Panel title="Roles" hint={`${inv.roles.length} roles`}>
          <div className="bp-cards">
            {inv.roles.map((r, i) => (
              <div key={i} className="bp-card" style={{ '--shift': 72 }}>
                <h4><code>{r.role}</code></h4>
                <div className="bp-badges">
                  {r.profile.map((p) => <ProfileBadge key={p} p={p} />)}
                  {r.flags.map((f) => <span key={f} className="bp-chip">{f}</span>)}
                  {!r.profile.length && r.profileText && <span className="bp-dim">{P.firstSentence(r.profileText, 40)}</span>}
                  <Hint hint={r.hint} />
                </div>
                <p>{P.firstSentence(r.why || r.supports, 140)}</p>
              </div>
            ))}
          </div>
        </Panel>
      )}
      {inv.coverage.length > 0 && (
        <Panel title="Coverage against the plan" hint="green: enough to fill the slot; amber: thin">
          <div className="bp-coverage">
            {inv.coverage.map((c, i) => (
              <div key={i} className={`bp-cov ${c.ok ? 'is-ok' : 'is-thin'}`} title={c.available}>
                <b>{c.slot}</b>
                <span className="bp-cov-nums">need {c.needed} <i>{c.ok ? 'ok' : 'thin'}</i></span>
                <small>{P.firstSentence(c.available, 90)}</small>
              </div>
            ))}
          </div>
        </Panel>
      )}
    </div>
  )
}

// ---- Catalogues -------------------------------------------------------

const TAG_SHIFT = { transitive: 0, symmetric: 72, functional: 144, inverse: 216, subproperty: 288, chain: 36, cardinality: 108, asymmetric: 180, causal: 252 }

export function TagChip({ tag, onClick, active }) {
  const c = P.tagClass(tag)
  const shift = TAG_SHIFT[c] ?? 0
  const Tag = onClick ? 'button' : 'span'
  return <Tag type={onClick ? 'button' : undefined} onClick={onClick} className={`bp-tag${active ? ' is-active' : ''}`} style={{ '--shift': shift }}>{tag}</Tag>
}

const ql0 = (q) => q.trim().length > 0

function RelationsGlance({ md, usage }) {
  const rels = useMemo(() => P.parseRelations(md), [md])
  const [q, setQ] = useState('')
  const [topic, setTopic] = useState(null)
  const [tag, setTag] = useState('')
  const [limit, setLimit] = useState(60)
  if (!rels) return null
  const topics = [...new Set(rels.map((r) => r.topic))]
  const counts = Object.fromEntries(topics.map((t) => [t, rels.filter((r) => r.topic === t).length]))
  const tp = topic ?? (ql0(q) ? '' : topics[0])
  const tagClasses = [...new Set(rels.flatMap((r) => r.tags.map(P.tagClass)))].sort()
  const ql = q.trim().toLowerCase()
  const shown = rels.filter((r) =>
    (!tp || r.topic === tp) && (!tag || r.tags.some((t) => P.tagClass(t) === tag)) &&
    (!ql || `${r.name} ${r.reads} ${r.example} ${r.tags.join(' ')}`.toLowerCase().includes(ql)))
  return (
    <div className="bp-glance">
      <Panel title="Relations" hint={`${rels.length} roles across ${topics.length} topics`}>
        <TopicTabs topics={[...topics, 'All']} value={tp || 'All'} counts={{ ...counts, All: rels.length }} onChange={(t) => { setTopic(t === 'All' ? '' : t); setLimit(60) }} />
        <div className="bp-filters">
          <input type="search" placeholder="Search roles, readings, examples (all topics)" aria-label="Search relations" value={q} onChange={(e) => { setQ(e.target.value); setTopic(e.target.value.trim() ? '' : null); setLimit(60) }} />
        </div>
        <div className="bp-tagfilter" role="group" aria-label="Filter by tag">
          {tagClasses.map((t) => <TagChip key={t} tag={t} active={tag === t} onClick={() => { setTag(tag === t ? '' : t); setLimit(60) }} />)}
        </div>
        <div className="table-wrap bp-rel-wrap">
          <table className="bp-rel">
            <thead><tr><th>Relation</th><th>Reads as</th><th>Tags</th><th>Example</th><th>Used by</th></tr></thead>
            <tbody>
              {shown.slice(0, limit).map((r, i) => (
                <tr key={i}>
                  <td><code>{r.name}</code>{!tp && <small>{r.topic}</small>}</td>
                  <td>{r.reads}</td>
                  <td><div className="bp-badges">{r.tags.map((t) => <TagChip key={t} tag={t} />)}</div></td>
                  <td>{r.example}</td>
                  <td><UsedBy ids={usage?.[r.name]} /></td>
                </tr>
              ))}
              {!shown.length && <tr><td colSpan={5} className="empty">No relation matches.</td></tr>}
            </tbody>
          </table>
        </div>
        <div className="bp-more">
          <span>Showing {Math.min(limit, shown.length)} of {shown.length}</span>
          {shown.length > limit && <button type="button" className="btn-plain" onClick={() => setLimit(limit + 100)}>Show more</button>}
        </div>
      </Panel>
    </div>
  )
}

function ConceptsGlance({ md, usage }) {
  const cls = useMemo(() => P.parseConcepts(md), [md])
  const [topic, setTopic] = useState(null)
  if (!cls) return null
  const all = [...new Set(cls.map((c) => c.topic))].filter((t) => !/^rules$/i.test(t))
  const counts = Object.fromEntries(all.map((t) => [t, cls.filter((c) => c.topic === t).length]))
  const cur = topic && all.includes(topic) ? topic : all[0]
  return (
    <div className="bp-glance">
      <TopicTabs topics={all} value={cur} counts={counts} onChange={setTopic} />
      {[cur].map((t) => (
        <Panel key={t} title={t} hint={`${counts[t]} classes`}>
          <div className="bp-cards">
            {cls.filter((c) => c.topic === t).map((c, i) => (
              <div key={i} className="bp-card" style={{ '--shift': 0 }}>
                <h4><code>{c.cls}</code></h4>
                <div className="bp-badges">
                  {c.usage.map((u) => <Kw key={u} kind={KW_BADGE[u]}>{u}</Kw>)}
                  {c.sibling && <span className="bp-chip" title="Disjoint sibling">vs <code>{c.sibling}</code></span>}
                  <UsedBy ids={usage?.[c.cls.split(' ')[0]]} />
                </div>
                <dl className="bp-axioms">
                  {c.inclusion && <><dt style={{ '--shift': 0 }}>Inclusion</dt><dd>{c.inclusion}</dd></>}
                  {c.existential && <><dt style={{ '--shift': 144 }}>Existential</dt><dd>{c.existential}</dd></>}
                  {c.universal && <><dt style={{ '--shift': 288 }}>Universal</dt><dd>{c.universal}</dd></>}
                </dl>
                {c.member && <small className="bp-dim">Example member: {c.member}</small>}
              </div>
            ))}
          </div>
        </Panel>
      ))}
    </div>
  )
}

// ---- Findings ---------------------------------------------------------

function FindingsGlance({ md }) {
  const groups = P.parseFindings(md)
  if (!groups) return null
  return (
    <div className="bp-glance">
      {groups.map((g) => (
        <Panel key={g.heading} title={g.heading} hint={`${g.items.length}`}>
          <div className="bp-cards bp-findings">
            {g.items.map((it, i) => (
              <div key={i} className={`bp-finding is-${g.kind}`}>
                <span className="bp-finding-mark">{g.kind === 'good' ? 'Worked' : g.kind === 'bad' ? 'Broke' : 'Lesson'}</span>
                {it.title && <h4>{it.title}</h4>}
                <p>{P.stripMd(it.body)}</p>
              </div>
            ))}
          </div>
        </Panel>
      ))}
    </div>
  )
}

// ---- entry ------------------------------------------------------------

class Guard extends Component {
  constructor(p) { super(p); this.state = { bad: false } }
  static getDerivedStateFromError() { return { bad: true } }
  render() { return this.state.bad ? null : this.props.children }
}

export default function Glance({ docId, md, usage }) {
  let body = null
  if (docId === 'templates') body = <TemplatesGlance md={md} />
  else if (docId.startsWith('inventory-')) body = <InventoryGlance md={md} />
  else if (docId === 'catalogue-relations') body = <RelationsGlance md={md} usage={usage} />
  else if (docId === 'catalogue-concepts') body = <ConceptsGlance md={md} usage={usage} />
  else if (docId === 'errors-pilot-findings') body = <FindingsGlance md={md} />
  return body ? <Guard key={docId}>{body}</Guard> : null
}
