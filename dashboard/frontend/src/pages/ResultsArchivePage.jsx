import ResultsSubnav from '../components/ResultsSubnav.jsx'
import ResultsArchive from './ResultsArchive.jsx'

// Runs retired out of results/main/run_experiment/runs/, and runs there that
// cannot be shown. Its own page beside the main results and tuning.
export default function ResultsArchivePage() {
  return (
    <div>
      <ResultsSubnav />
      <div className="page-header">
        <h1>Archive</h1>
      </div>
      <ResultsArchive />
    </div>
  )
}
