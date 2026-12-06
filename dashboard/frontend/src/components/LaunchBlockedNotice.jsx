import DownloadAction from './DownloadAction.jsx'
import useDownloads from '../lib/useDownloads.js'

// Explains why Launch is greyed out on this machine. Browsing results and
// datasets still works; only starting experiments needs these.
// Missing setup pieces (the experiment environment, EasyEdit, ...) can be
// installed right here; models and datasets on their own pages.
export default function LaunchBlockedNotice({ blockers }) {
  // Only a blocked machine polls the download list.
  return blockers?.length ? <Blocked blockers={blockers} /> : null
}

function Blocked({ blockers }) {
  const { overview, start } = useDownloads()
  const missing = (overview?.items || []).filter((item) => item.kind === 'component' && !item.installed)
  return (
    <div className="launch-blocked" role="status">
      <strong>Experiments can't launch on this machine.</strong> Results and datasets are still browsable.
      <ul>
        {blockers.map((reason) => <li key={reason}>{reason}</li>)}
      </ul>
      {missing.length > 0 && (
        <div className="launch-blocked-action">
          {missing.map((item) => <DownloadAction key={item.name} item={item} onStart={start} />)}
        </div>
      )}
      <p className="launch-blocked-action">Missing models download on the Models page, datasets on the Datasets page.</p>
    </div>
  )
}
