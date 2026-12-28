import { useEffect, useState } from 'react'
import { api } from '../api.js'
import { datasetCategory } from '../lib/normalizeDatasetRecord.js'
import { BENCHMARKS, BENCHMARK_LABELS, PAGE_SIZES } from '../lib/datasetCatalog.js'
import { useDatasetPage } from '../lib/useDatasetPage.js'
import TriviaQueries from '../components/dataset/TriviaQueries.jsx'
import RecordCard from '../components/dataset/RecordCard.jsx'
import DatasetSummary from '../components/dataset/DatasetSummary.jsx'
import SidsDatasetBrowser from '../components/dataset/SidsDatasetBrowser.jsx'
import Sid2Browser from '../components/dataset/Sid2Browser.jsx'
import SidsDatasetInfoModal from '../components/dataset/SidsDatasetInfoModal.jsx'
import BenchmarkInfoModal from '../components/dataset/BenchmarkInfoModal.jsx'
import QueryFormatsModal from '../components/dataset/QueryFormatsModal.jsx'
import DownloadAction from '../components/DownloadAction.jsx'
import SurveyDatasetView, { AuditLine } from '../components/dataset/SurveyDatasetView.jsx'
import useDownloads from '../lib/useDownloads.js'

// Only kinds of edit belong here. Locality checks aren't one (they're a
// view within a subset - see the Locality toggle below), and there's no
// "Unclassified" bucket: datasetCategory() always returns a real type.
const EDIT_TYPES = [
  ['All types', 'All types'],
  ['Insertion', 'Insert'],
  ['Replacement', 'Replace'],
  ['Forgetting', 'Forget'],
  ['Text/Behavior Modification', 'Text / Behavior'],
]

// The page shows a DL Edit dataset or another benchmark
// (ours under datasets/ and the literature survey's, docs/benchmark_survey),
// picked by type bucket first. The choice is remembered across visits.
const MODE_KEY = 'datasets.mode'
const REASONING = {
  SidReasoning1: ['DL Edit Core 1', 'The direct conclusion from one rule and one or two premises'],
  SidReasoning2: ['DL Edit Core 2', 'Extended reasoning with explicit fixed facts and rules'],
}

function bucketCount(benchmarks, id) {
  return benchmarks.filter(b => (id === 'all' || b.bucket === id) && b.status !== 'no_data').length
}

export default function Datasets() {
  const [mode, setModeState] = useState(() => {
    const saved = localStorage.getItem(MODE_KEY)
    // The former Sid2 tab showed the extended questions.
    if (saved === 'sid2') return 'SidReasoning2'
    return saved === 'sid' || saved === 'other' || Object.hasOwn(REASONING, saved) ? saved : 'SidReasoning1'
  })
  const reasoning = REASONING[mode]
  const counterpart = mode === 'SidReasoning1' ? 'SidReasoning2' : 'SidReasoning1'
  // /api/dataset-buckets: buckets plus every benchmark with its bucket, or null until loaded.
  const [catalog, setCatalog] = useState(null)
  const [catalogError, setCatalogError] = useState(null)
  const [bucket, setBucket] = useState(null)
  const [pickedKey, setPickedKey] = useState(null)
  // For a benchmark we curate that the survey also downloaded: our view, or its release files.
  const [curatedTab, setCuratedTab] = useState('curated')
  const [benchmark, setBenchmark] = useState('SidsDataset')
  const [category, setCategory] = useState('All types')
  const [subsetKey, setSubsetKey] = useState(BENCHMARKS[benchmark][0]?.key)
  const [split, setSplit] = useState('test')
  const [viewMode, setViewMode] = useState('edit_queries')
  const [showLocality, setShowLocality] = useState(false)
  const [pageSize, setPageSize] = useState(5)
  // Which benchmark's reference panel is open, by key, or null.
  const [infoFor, setInfoFor] = useState(null)
  // The cross-benchmark format table, which belongs to the whole published
  // group rather than to any one benchmark in it.
  const [showFormats, setShowFormats] = useState(false)
  // Benchmark folders actually on disk, or null until known. The catalog
  // below is static, but a fresh clone has not downloaded UniEdit or DUnE
  // (scripts/setup.py --datasets), so those are marked instead of erroring.
  const [installed, setInstalled] = useState(null)
  const missing = installed !== null && !installed.has(benchmark)
  const hasSubsets = BENCHMARKS[benchmark].length > 0
  const availableTypes = new Set(BENCHMARKS[benchmark].map(datasetCategory))
  const subsets = BENCHMARKS[benchmark].filter(s =>
    (category === 'All types' || datasetCategory(s) === category) &&
    (benchmark !== 'UniEdit' || s.key.startsWith(`${split}/`)))
  const subset = subsets.find(s => s.key === subsetKey) || subsets[0]

  function chooseBenchmark(value) {
    setBenchmark(value)
    setCategory('All types')
    setSubsetKey(BENCHMARKS[value][0]?.key)
    setSplit('test')
    setShowLocality(false)
  }

  function chooseSplit(value) {
    setSplit(value)
    setSubsetKey(`${value}/${subset.key.split('/')[1]}`)
  }

  // Derived, not stored: switching to a subset with no companion locality
  // file silently drops back to its edits rather than showing an empty list.
  const localityActive = showLocality && Boolean(subset?.localityFile)
  const { data, loading, error, page, setPage, totalPages } = useDatasetPage(benchmark, missing || reasoning ? null : subset, viewMode, pageSize, localityActive)

  // A download started here makes its benchmark
  // browsable as soon as it finishes, without a reload.
  const [installedVersion, setInstalledVersion] = useState(0)
  const { start: startDownload, find: findDownload } = useDownloads({
    onFinished: () => setInstalledVersion((v) => v + 1),
  })

  useEffect(() => {
    let live = true
    api.datasets().then((list) => {
      if (live) setInstalled(new Set(list.map((d) => d.name)))
    }).catch(() => {})
    return () => { live = false }
  }, [installedVersion])
  const effectiveViewMode = subset?.hasQueries ? viewMode : 'edit'

  // Loaded the first time "Other datasets" is shown.
  useEffect(() => {
    if (mode !== 'other' || catalog) return
    let live = true
    api.datasetBuckets().then((data) => { if (live) setCatalog(data) })
      .catch(() => { if (live) setCatalogError('Could not load the dataset list.') })
    return () => { live = false }
  }, [mode, catalog])

  function setMode(value) {
    setModeState(value)
    localStorage.setItem(MODE_KEY, value)
    if (value === 'sid') chooseBenchmark('SidsDataset')
    else if (value === 'other' && picked?.curated && BENCHMARKS[picked.curated]) chooseBenchmark(picked.curated)
  }

  function pick(item) {
    setPickedKey(item.key)
    setCuratedTab('curated')
    if (item.curated && BENCHMARKS[item.curated]) chooseBenchmark(item.curated)
  }

  const picked = catalog?.benchmarks.find(b => b.key === pickedKey) || null
  const members = catalog && bucket
    ? catalog.benchmarks
      .filter(b => bucket === 'all' || b.bucket === bucket)
      .sort((a, b) => (a.status === 'no_data') - (b.status === 'no_data') || a.label.localeCompare(b.label))
    : []
  const bucketInfo = catalog?.buckets.find(b => b.id === bucket)
  // Our curated view where we have one; the release files otherwise.
  const curated = mode === 'other' && picked?.curated && BENCHMARKS[picked.curated] ? picked.curated : null
  const showSurvey = mode === 'other' && picked && (!curated || curatedTab === 'release')
  const showBenchmark = mode === 'sid' || (curated && curatedTab === 'curated')

  return (
    <div>
      <div className="page-header">
        <h1>Datasets</h1>
      </div>

      <div className="datasets-mode-row">
        <span className="sids-rv-seg" role="radiogroup" aria-label="Which datasets to show">
          {[...Object.entries(REASONING).map(([id, labels]) => [id, ...labels]),
            ['sid', 'DL Edit General', 'Our original dataset for generalization after editing'],
            ['other', `Other datasets${catalog ? ` · ${bucketCount(catalog.benchmarks, 'all')}` : ''}`,
              'Every other benchmark: ours under datasets/ and the ones from the literature survey, by type']]
            .map(([key, label, title]) => (
              <button key={key} type="button" role="radio" aria-checked={mode === key} title={title}
                className={`sids-rv-seg-btn${mode === key ? ' active' : ''}`} onClick={() => setMode(key)}>{label}</button>
            ))}
        </span>
        {mode === 'sid' && (
          <button type="button" className="dataset-help-btn" onClick={() => setInfoFor('SidsDataset')}
            aria-label="About DL Edit General" title="Overview, rubrics and categorization">?</button>
        )}
      </div>

      {mode === 'other' && (
        <div className="benchmark-group">
          {catalogError && <p role="alert">{catalogError}</p>}
          {!catalog && !catalogError && <p className="empty">Loading…</p>}
          {catalog && (
            <>
              <h2 className="section-heading">
                Type
                <button type="button" className="dataset-help-btn section-help-btn" onClick={() => setShowFormats(true)}
                  aria-label="About query and answer formats across these datasets"
                  title="Query form, multiple choice and answer length, compared">?</button>
              </h2>
              <div className="pill-row dataset-bucket-row" aria-label="Dataset types">
                {[{ id: 'all', label: 'All' }, ...catalog.buckets].map(b => (
                  <button key={b.id} type="button" aria-pressed={bucket === b.id} title={b.description}
                    className={`pill${bucket === b.id ? ' selected' : ''}`}
                    onClick={() => setBucket(bucket === b.id ? null : b.id)}>
                    {b.label} <span className="pill-count">{bucketCount(catalog.benchmarks, b.id)}</span>
                  </button>
                ))}
              </div>
              {!bucket && <p className="dataset-note">Pick a type to see its datasets.</p>}
              {bucketInfo && <p className="dataset-note">{bucketInfo.description}</p>}
              {bucket && (
                <div className="pill-row benchmark-row" aria-label="Datasets of this type">
                  {members.map(b => {
                    const noData = b.status === 'no_data'
                    const absent = !noData && (b.curated && BENCHMARKS[b.curated]
                      ? installed && !installed.has(b.curated) && b.n_files_on_disk === 0
                      : b.n_files_on_disk === 0)
                    return (
                      <span className="benchmark-with-help" key={b.key}>
                        <button type="button" aria-pressed={b.key === pickedKey}
                          className={`pill${b.key === pickedKey ? ' selected' : ''}${noData || absent ? ' not-downloaded' : ''}`}
                          title={noData ? 'No data released' : absent ? 'Not downloaded yet' : b.name}
                          onClick={() => pick(b)}>
                          {b.label}
                        </button>
                        {b.curated && BENCHMARKS[b.curated] && (
                          <button type="button" className="dataset-help-btn" onClick={() => setInfoFor(b.curated)}
                            aria-label={`About ${b.label}`} title="Paper, venue and citations">?</button>
                        )}
                      </span>
                    )
                  })}
                </div>
              )}
              {curated && (
                <>
                  <AuditLine audit={picked.audit} />
                  {picked.n_files > 0 && (
                    <div className="subnav" aria-label="Which view">
                      {[['curated', 'Our view'], ['release', 'Release files']].map(([key, label]) => (
                        <button key={key} type="button" aria-pressed={curatedTab === key}
                          className={`subnav-tab${curatedTab === key ? ' active' : ''}`}
                          onClick={() => setCuratedTab(key)}>{label}</button>
                      ))}
                    </div>
                  )}
                </>
              )}
            </>
          )}
        </div>
      )}

      {showSurvey && <SurveyDatasetView item={picked} />}

      {showFormats && <QueryFormatsModal onClose={() => setShowFormats(false)} />}

      {infoFor === 'SidsDataset' && <SidsDatasetInfoModal onClose={() => setInfoFor(null)} />}
      {infoFor && infoFor !== 'SidsDataset' && (
        <BenchmarkInfoModal
          benchmarkKey={infoFor}
          label={BENCHMARK_LABELS[infoFor] || infoFor}
          onClose={() => setInfoFor(null)}
        />
      )}

      {showBenchmark && missing && (
        <div className="empty">
          <p>{BENCHMARK_LABELS[benchmark] || benchmark} is not downloaded yet.</p>
          <DownloadAction item={findDownload('dataset', benchmark)} onStart={startDownload} />
        </div>
      )}

      {reasoning && <Sid2Browser dataset={mode} label={reasoning[0]} description={reasoning[1]}
        counterpart={REASONING[counterpart][0]} onCompare={() => setMode(counterpart)} />}
      {mode === 'sid' && !missing && <SidsDatasetBrowser />}

      {showBenchmark && !missing && !hasSubsets && benchmark !== 'SidsDataset' && (
        <p className="empty">
          {BENCHMARK_LABELS[benchmark] || benchmark} doesn't have any records yet. Add files under{' '}
          <code>datasets/{benchmark}/</code> and register its subsets in <code>datasetCatalog.js</code> to browse
          them here.
        </p>
      )}

      {showBenchmark && !missing && hasSubsets && subset && (
        <>
          <DatasetSummary benchmark={benchmark} subsets={BENCHMARKS[benchmark]} />

          {/* Only the types this benchmark actually contains: a greyed-out
              tab for a type that can never apply here is just noise. A lone
              "All types" tab would be, too, so the row hides entirely when
              the benchmark has only one kind of edit. */}
          {availableTypes.size > 1 && (
            <div className="subnav dataset-type-tabs" aria-label="Edit types">
              {EDIT_TYPES.filter(([type]) => type === 'All types' || availableTypes.has(type)).map(([type, label]) => (
                <button key={type} type="button" aria-pressed={category === type}
                  title={`Show ${label.toLowerCase()}`}
                  className={`subnav-tab${category === type ? ' active' : ''}`}
                  onClick={() => setCategory(type)}>{label}</button>
              ))}
            </div>
          )}

          <p className="dataset-note">
            {benchmark === 'UniEdit'
              ? 'UniEdit does not label edit types per record, but every record is a counterfactual replacement by construction: its pipeline always substitutes a different real value for an existing claim, with no insertion or deletion path. KnowEdit is the one benchmark here carrying all three labeled types.'
              : availableTypes.size > 1
                ? 'Choose an edit type to filter the subsets below.'
                : `Every ${benchmark} subset is the same edit type: ${[...availableTypes][0]}.`}
          </p>

          <div className="subnav dataset-domain-tabs" aria-label="Dataset domains">
            {subsets.map(s => (
              <button key={s.key} type="button" aria-pressed={s.key === subset.key}
                className={`subnav-tab${s.key === subset.key ? ' active' : ''}`}
                onClick={() => setSubsetKey(s.key)}>
                {benchmark === 'UniEdit' ? s.key.split('/')[1] : s.label}
              </button>
            ))}
          </div>

          {benchmark === 'UniEdit' && <div className="subnav" aria-label="Dataset split">
            {['test', 'train'].map(value => (
              <button key={value} type="button" aria-pressed={split === value}
                className={`subnav-tab${split === value ? ' active' : ''}`}
                onClick={() => chooseSplit(value)}>{value === 'test' ? 'Test' : 'Train'}</button>
            ))}
          </div>}

          {subset.description && <p className="dataset-note">{subset.description}</p>}

          <div className="dataset-controls">
            {/* Part of the subset, not a sibling of it: these records are the
                "should not change" half of this same benchmark subset. */}
            {subset.localityFile && (
              <div className="pill-row">
                <button
                  type="button"
                  className={`pill${localityActive ? '' : ' selected'}`}
                  onClick={() => setShowLocality(false)}
                >
                  Edits ({subset.recordCount})
                </button>
                <button
                  type="button"
                  className={`pill${localityActive ? ' selected' : ''}`}
                  onClick={() => setShowLocality(true)}
                  title="Companion records whose answers should stay unchanged after editing"
                >
                  Locality checks ({subset.localityCount})
                </button>
              </div>
            )}

            {subset.hasQueries && (
              <div className="pill-row">
                <button
                  type="button"
                  className={`pill${viewMode === 'edit' ? ' selected' : ''}`}
                  onClick={() => setViewMode('edit')}
                >
                  Edit
                </button>
                <button
                  type="button"
                  className={`pill${viewMode === 'edit_queries' ? ' selected' : ''}`}
                  onClick={() => setViewMode('edit_queries')}
                >
                  Edit + Queries
                </button>
              </div>
            )}

            <div className="pill-row">
              {PAGE_SIZES.map((n) => (
                <button
                  key={n}
                  type="button"
                  className={`pill${n === pageSize ? ' selected' : ''}`}
                  onClick={() => setPageSize(n)}
                >
                  {n} / page
                </button>
              ))}
            </div>
          </div>


          {loading && !data && <p className="empty">Loading…</p>}
          {error && <p role="alert">{error}</p>}

          {data && (
            <>
              <div className="record-list">
                {data.records.map((record, i) => (
                  <RecordCard key={`${benchmark}/${subset.key}/${localityActive ? 'loc' : 'edit'}/${data.offset + i}`} benchmark={benchmark} recordIndex={data.offset + i} record={record} shape={subset.shape} subset={subset} viewMode={effectiveViewMode} isLocality={localityActive} />
                ))}
              </div>

              <div className="pager">
                <button type="button" disabled={page === 0} onClick={() => setPage((p) => p - 1)}>
                  ‹ Prev
                </button>
                <span>
                  Page {page + 1} of {totalPages} ({data.total} total)
                </span>
                <button type="button" disabled={page + 1 >= totalPages} onClick={() => setPage((p) => p + 1)}>
                  Next ›
                </button>
              </div>
            </>
          )}
          {subset.shape === 'flat_qa' && viewMode === 'edit_queries' && (
            <TriviaQueries benchmark={benchmark} subset={subset} pageSize={pageSize} />
          )}
        </>
      )}
    </div>
  )
}
