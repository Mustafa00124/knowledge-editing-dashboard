import { Children, useEffect, useMemo, useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { api } from '../api.js'
import Glance from '../blueprint/panels.jsx'
import remarkBlueprint from '../blueprint/remarkBlueprint.js'
import { headings, slug } from '../blueprint/parse.js'

const INTRO =
  "The instructions and vetted lists an agent follows to build Sid's Dataset: the templates (how a record is laid out), " +
  'one inventory per topic (what fills each slot), the catalogues of class and relation axioms the reasoner checks, and the common errors from earlier reviews.'

// Tables scroll sideways inside their own wrapper instead of stretching the page.
function textOf(children) {
  return Children.toArray(children).map((c) => (typeof c === 'string' ? c : c?.props?.children ? textOf(c.props.children) : '')).join('')
}
const heading = (Tag) => ({ node, children, ...props }) => (
  <Tag id={slug(textOf(children))} className="bp-h" {...props}><span className="bp-h-mark" aria-hidden="true" />{children}</Tag>
)

const components = {
  h2: heading('h2'),
  h3: heading('h3'),
  table: ({ node, ...props }) => (
    <div className="table-wrap blueprint-table"><table {...props} /></div>
  ),
  a: ({ node, href, ...props }) => {
    const external = /^https?:/.test(href || '')
    return <a href={href} {...props} {...(external ? { target: '_blank', rel: 'noreferrer' } : {})} />
  },
}

function Toc({ toc }) {
  return (
    <nav>
      <ul>
        {toc.map((h, i) => (
          <li key={i} className={`bp-toc-l${h.level}`}>
            <a href={`#${h.id}`} onClick={(e) => { e.preventDefault(); document.getElementById(h.id)?.scrollIntoView({ behavior: 'smooth', block: 'start' }) }}>{h.title.replace(/`/g, '')}</a>
          </li>
        ))}
      </ul>
    </nav>
  )
}

function arrowKeys(e) {
  if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return
  const tabs = [...e.currentTarget.querySelectorAll('[role="tab"]')]
  const i = tabs.indexOf(document.activeElement)
  if (i < 0) return
  e.preventDefault()
  const next = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length]
  next.focus()
  next.click()
}

export default function Blueprint() {
  const [params, setParams] = useSearchParams()
  const [listing, setListing] = useState(null)
  const [error, setError] = useState('')
  const [doc, setDoc] = useState(null)
  const [docError, setDocError] = useState('')

  useEffect(() => {
    api.blueprint().then(setListing).catch((e) => setError(e.message))
  }, [])

  const sections = listing?.sections || []
  const section = sections.find((s) => s.key === params.get('tab')) || sections[0]
  const docs = section?.documents || []
  const current = docs.find((d) => d.id === params.get('doc')) || docs[0]

  const choose = (next) => setParams(next, { replace: false })

  useEffect(() => {
    if (!current) return
    let live = true
    setDoc(null)
    setDocError('')
    api.blueprintDoc(current.id)
      .then((d) => live && setDoc(d))
      .catch((e) => live && setDocError(e.message))
    return () => { live = false }
  }, [current?.id])

  const plugins = useMemo(() => [remarkGfm, remarkBlueprint], [])
  const toc = useMemo(() => (doc ? headings(doc.markdown) : []), [doc])

  return (
    <div className="blueprint">
      <div className="page-header"><h2>Blueprint</h2></div>
      <p className="blueprint-intro">{INTRO}</p>
      {error && <p className="empty">{error}</p>}
      {!listing && !error && <p className="empty">Loading…</p>}
      {listing && (
        <>
          <div className="subnav" role="tablist" aria-label="Blueprint sections" onKeyDown={arrowKeys}>
            {sections.map((s) => (
              <button key={s.key} role="tab" aria-selected={s.key === section?.key} tabIndex={s.key === section?.key ? 0 : -1} className={`subnav-tab${s.key === section?.key ? ' active' : ''}`}
                onClick={() => choose({ tab: s.key })}>{s.label}</button>
            ))}
          </div>
          {docs.length > 1 && (
            <div className="subnav blueprint-docs" role="tablist" aria-label="Documents" onKeyDown={arrowKeys}>
              {docs.map((d) => (
                <button key={d.id} role="tab" aria-selected={d.id === current?.id} tabIndex={d.id === current?.id ? 0 : -1} className={`subnav-tab${d.id === current?.id ? ' active' : ''}`}
                  onClick={() => choose({ tab: section.key, doc: d.id })}>{d.title}</button>
              ))}
            </div>
          )}
          {current && <p className="blueprint-file">{current.file}</p>}
          {docError && <p className="empty">{docError}</p>}
          {doc && <Glance docId={doc.id} md={doc.markdown} usage={doc.usage} />}
          {doc && (() => {
            const body = (
            <div className={`bp-doc${toc.length >= 5 ? ' has-toc' : ''}`}>
              {toc.length >= 5 && (
                <>
                  <details className="bp-toc-narrow">
                    <summary>Contents</summary>
                    <Toc toc={toc} />
                  </details>
                  <aside className="bp-toc-wide" aria-label="Table of contents"><b>Contents</b><Toc toc={toc} /></aside>
                </>
              )}
              <article className="markdown-body bp-body">
                <ReactMarkdown remarkPlugins={plugins} components={components}>{doc.markdown}</ReactMarkdown>
              </article>
            </div>
            )
            // Inventories and catalogues: the panels above are the summary; the full file stays one click away.
            return ['inventories', 'catalogues'].includes(doc.section)
              ? <details className="bp-fulldoc"><summary>Full document ({doc.file})</summary>{body}</details>
              : body
          })()}
          {!doc && !docError && current && <p className="empty">Loading…</p>}
        </>
      )}
    </div>
  )
}
