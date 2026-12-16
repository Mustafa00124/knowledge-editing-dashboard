import { useEffect, useState } from 'react'
import { api } from '../../api.js'
import { PAGE_SIZES } from '../../lib/datasetCatalog.js'
import DownloadAction from '../DownloadAction.jsx'
import useDownloads from '../../lib/useDownloads.js'

// A benchmark from the literature survey (docs/benchmark_survey), shown as
// released: its files differ too much to normalise one by one, so each
// record is listed field by field. The inventory's notes on which keys hold
// the edit, the questions and the gold answers sit above the records.

function FieldValue({ value }) {
  if (value == null || value === '' || (Array.isArray(value) && !value.length)) {
    return <span className="dataset-missing">empty</span>
  }
  if (typeof value === 'object') return <pre className="survey-json">{JSON.stringify(value, null, 2)}</pre>
  return <span className="survey-text">{String(value)}</span>
}

function recordId(record, index) {
  if (record && typeof record === 'object') {
    for (const key of ['id', 'case_id', 'sample_id', 'idx', 'index']) {
      if (record[key] != null && typeof record[key] !== 'object') return `${key} ${record[key]}`
    }
  }
  return `Record ${index + 1}`
}

function SurveyRecord({ record, index, label }) {
  const entries = record && typeof record === 'object' && !Array.isArray(record)
    ? Object.entries(record)
    : [['value', record]]
  return (
    <article className="record-card">
      <header className="dataset-record-header">
        <span>{label}</span>
        <span>{recordId(record, index)}</span>
      </header>
      <dl className="dataset-fields">
        {entries.map(([key, value]) => (
          <div key={key}><dt>{key}</dt><dd><FieldValue value={value} /></dd></div>
        ))}
      </dl>
    </article>
  )
}

function fileLabel(file) {
  const name = file.path.split('/').slice(-2).join('/')
  const parts = [file.split, name].filter(Boolean)
  const count = file.n_records != null ? ` (${file.n_records.toLocaleString()})` : ''
  const why = !file.exists ? ' · not downloaded' : !file.readable ? ' · not readable' : ''
  return `${parts.join(' · ')}${count}${why}`
}

export function AuditLine({ audit }) {
  if (!audit) return null
  // summary.csv writes "one_to_many_single_gold 7; name_implies_answer 6".
  const patterns = (audit.top_patterns || '').split(';')
    .map(s => s.trim().replace(/\s+\d+$/, '').replace(/_/g, ' ')).filter(Boolean).slice(0, 3)
  return (
    <p className="dataset-note survey-audit">
      <strong>Record audit:</strong> {audit.records_invalid} of {audit.records_audited} sampled records
      ({Math.round(audit.pct_records_invalid)}%, 95% CI {Math.round(audit.ci95[0])}–{Math.round(audit.ci95[1])})
      have a question that could score a correct model wrong.
      {patterns.length > 0 && <> Most common: {patterns.join(', ')}.</>}
      {' '}Details in <code>docs/benchmark_survey/record_audit/</code>.
    </p>
  )
}

export default function SurveyDatasetView({ item }) {
  const [files, setFiles] = useState(null)
  const [filesError, setFilesError] = useState(null)
  const [file, setFile] = useState(null)
  const [page, setPage] = useState(0)
  const [pageSize, setPageSize] = useState(5)
  const [data, setData] = useState(null)
  const [error, setError] = useState(null)
  // Bumped when this benchmark's download finishes, to list its files again.
  const [filesVersion, setFilesVersion] = useState(0)
  const { start: startDownload, find: findDownload } = useDownloads({
    onFinished: () => setFilesVersion(v => v + 1),
  })
  const download = item.dataset ? findDownload('dataset', item.dataset) : null

  useEffect(() => {
    let live = true
    setFiles(null); setFilesError(null); setFile(null); setPage(0); setData(null)
    if (item.status === 'no_data' || item.n_files === 0) return
    api.surveyDatasetFiles(item.key).then(list => {
      if (!live) return
      setFiles(list)
      const first = list.find(f => f.exists && f.readable)
      setFile(first ? first.path : null)
    }).catch(() => { if (live) setFilesError('Could not list this benchmark\'s files.') })
    return () => { live = false }
  }, [item.key, item.status, item.n_files, filesVersion])

  useEffect(() => {
    if (!file) return
    let live = true
    setError(null)
    api.surveyDatasetPreview(item.key, file, page * pageSize, pageSize).then(result => {
      if (!live) return
      setData({ file, page, pageSize, ...result })
    }).catch(() => { if (live) setError('Could not read this file.') })
    return () => { live = false }
  }, [item.key, file, page, pageSize])

  const current = data && data.file === file && data.page === page && data.pageSize === pageSize ? data : null
  const totalPages = current ? Math.max(1, Math.ceil(current.total / pageSize)) : 0
  const schema = Object.entries(item.schema || {})

  return (
    <div className="survey-dataset">
      <p className="dataset-note"><strong>{item.name}</strong>{item.folder ? <> · <code>{item.folder}</code></> : null}</p>
      <AuditLine audit={item.audit} />
      {item.notes && <p className="dataset-note">{item.notes}</p>}

      {item.status === 'no_data' && (
        <p className="empty">No data was released in this benchmark's repository, so there is nothing to browse.</p>
      )}

      {item.status !== 'no_data' && download && !download.installed && (
        <div className="empty">
          <p>
            {files && files.some(f => f.exists) ? 'Partly downloaded' : 'Not downloaded yet'}
            {item.dataset && <> (<code>datasets/{item.dataset}/</code>)</>}.
          </p>
          <DownloadAction item={download} onStart={startDownload} />
        </div>
      )}

      {(schema.length > 0 || item.question_types?.length > 0) && (
        <details className="survey-schema">
          <summary>Where the edit, questions and answers are</summary>
          {schema.length > 0 && (
            <dl className="dataset-fields">
              {schema.map(([key, value]) => <div key={key}><dt>{key}</dt><dd>{String(value)}</dd></div>)}
            </dl>
          )}
          {item.question_types?.length > 0 && (
            <table className="survey-qtypes">
              <thead><tr><th>Question type</th><th>Question</th><th>Gold</th></tr></thead>
              <tbody>
                {item.question_types.map((q, i) => (
                  <tr key={i}><td>{q.type}</td><td>{q.question}</td><td>{q.gold}</td></tr>
                ))}
              </tbody>
            </table>
          )}
        </details>
      )}

      {filesError && <p role="alert">{filesError}</p>}

      {files && files.length > 0 && (
        <div className="dataset-controls">
          <label className="survey-file-pick">
            <span>File</span>
            <select value={file || ''} onChange={e => { setFile(e.target.value); setPage(0) }}>
              {!file && <option value="">Pick a file</option>}
              {files.map(f => (
                <option key={f.path} value={f.path} disabled={!f.exists || !f.readable} title={f.reason || f.path}>
                  {fileLabel(f)}
                </option>
              ))}
            </select>
          </label>
          <div className="pill-row">
            {PAGE_SIZES.map(n => (
              <button key={n} type="button" className={`pill${n === pageSize ? ' selected' : ''}`}
                onClick={() => { setPageSize(n); setPage(0) }}>{n} / page</button>
            ))}
          </div>
        </div>
      )}

      {files && files.some(f => f.exists && !f.readable) && (
        <p className="dataset-note">
          Some files cannot be shown: {[...new Set(files.filter(f => f.exists && !f.readable).map(f => f.reason))].join('; ')}.
        </p>
      )}

      {file && !current && !error && <p className="empty">Loading…</p>}
      {error && <p role="alert">{error}</p>}
      {current?.error && <p className="empty">{current.error}</p>}

      {current && !current.error && (
        <>
          <div className="record-list">
            {current.records.map((record, i) => (
              <SurveyRecord key={`${file}/${current.offset + i}`} record={record}
                index={current.offset + i} label={`${item.label} · ${file.split('/').pop()}`} />
            ))}
          </div>
          <div className="pager">
            <button type="button" disabled={page === 0} onClick={() => setPage(p => p - 1)}>‹ Prev</button>
            <span>Page {page + 1} of {totalPages} ({current.total.toLocaleString()} total)</span>
            <button type="button" disabled={page + 1 >= totalPages} onClick={() => setPage(p => p + 1)}>Next ›</button>
          </div>
        </>
      )}
    </div>
  )
}
