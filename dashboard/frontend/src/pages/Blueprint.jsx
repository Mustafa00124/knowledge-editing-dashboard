import { useEffect, useMemo, useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { api } from '../api.js'

const INTRO =
  "The blueprint is the set of instructions and vetted lists that an agent follows to build the records of Sid's Dataset. " +
  'It holds the templates that say how each record is laid out, the inventories of approved subjects by topic, the catalogues of class and relation axioms the records rely on, ' +
  'and the common errors found in earlier pilots and reviews. Keeping them in one place means the dataset can be built again from the same inputs and give the same kind of records.'

// Tables scroll sideways inside their own wrapper instead of stretching the page.
const components = {
  table: ({ node, ...props }) => (
    <div className="table-wrap blueprint-table"><table {...props} /></div>
  ),
  a: ({ node, href, ...props }) => {
    const external = /^https?:/.test(href || '')
    return <a href={href} {...props} {...(external ? { target: '_blank', rel: 'noreferrer' } : {})} />
  },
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

  const plugins = useMemo(() => [remarkGfm], [])

  return (
    <div className="blueprint">
      <div className="page-header"><h2>Blueprint</h2></div>
      <p className="blueprint-intro">{INTRO}</p>
      {error && <p className="empty">{error}</p>}
      {!listing && !error && <p className="empty">Loading…</p>}
      {listing && (
        <>
          <div className="subnav" aria-label="Blueprint sections">
            {sections.map((s) => (
              <button key={s.key} className={`subnav-tab${s.key === section?.key ? ' active' : ''}`}
                onClick={() => choose({ tab: s.key })}>{s.label}</button>
            ))}
          </div>
          {docs.length > 1 && (
            <div className="subnav blueprint-docs" aria-label="Documents">
              {docs.map((d) => (
                <button key={d.id} className={`subnav-tab${d.id === current?.id ? ' active' : ''}`}
                  onClick={() => choose({ tab: section.key, doc: d.id })}>{d.title}</button>
              ))}
            </div>
          )}
          {current && <p className="blueprint-file">{current.file}</p>}
          {docError && <p className="empty">{docError}</p>}
          {doc && (
            <article className="markdown-body">
              <ReactMarkdown remarkPlugins={plugins} components={components}>{doc.markdown}</ReactMarkdown>
            </article>
          )}
          {!doc && !docError && current && <p className="empty">Loading…</p>}
        </>
      )}
    </div>
  )
}
