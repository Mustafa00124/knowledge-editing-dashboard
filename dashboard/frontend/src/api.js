const BASE = '/api'

// Embedded browsers may disable window.prompt. Share one sign-in dialog
// across simultaneous requests, including React StrictMode's second mount.
let signingIn

function getToken() {
  const token = localStorage.getItem('dashboard_token')
  if (token) return token
  if (signingIn) return signingIn
  signingIn = new Promise((resolve, reject) => {
    const dialog = document.createElement('dialog')
    dialog.className = 'dashboard-login'
    dialog.setAttribute('aria-labelledby', 'login-title')
    dialog.innerHTML = `
      <form>
        <h2 id="login-title">Connect to the dashboard</h2>
        <label for="dashboard-token">Dashboard auth token</label>
        <input id="dashboard-token" type="password" autocomplete="off" required autofocus>
        <small>Use the token from dashboard/backend/.auth_token on your computer.</small>
        <div role="alert"></div>
        <footer><button type="button">Cancel</button><button type="submit">Connect</button></footer>
      </form>`
    const input = dialog.querySelector('input')
    const submit = dialog.querySelector('[type=submit]')
    const error = dialog.querySelector('[role=alert]')
    dialog.querySelector('[type=button]').onclick = () => dialog.close()
    dialog.onclose = () => {
      dialog.remove()
      reject(new Error('Sign-in cancelled. Reload to connect.'))
    }
    dialog.querySelector('form').onsubmit = async (event) => {
      event.preventDefault()
      const value = input.value.trim()
      submit.disabled = true
      error.textContent = ''
      try {
        const result = await fetch(BASE + '/whoami', { headers: { 'X-Dashboard-Token': value } })
        if (!dialog.open) return
        if (!result.ok) {
          error.textContent = result.status === 401 ? 'Invalid token. Please try again.' : 'Could not verify the token.'
          input.select()
          return
        }
        localStorage.setItem('dashboard_token', value)
        resolve(value)
        dialog.close()
      } catch {
        error.textContent = 'Could not connect. Check the dashboard backend and try again.'
      } finally {
        submit.disabled = false
      }
    }
    document.body.append(dialog)
    dialog.showModal()
  }).finally(() => { signingIn = undefined })
  return signingIn
}

async function req(path, opts = {}, retry = true) {
  const token = await getToken()
  const res = await fetch(BASE + path, {
    ...opts,
    headers: {
      'Content-Type': 'application/json',
      'X-Dashboard-Token': token,
      ...(opts.headers || {}),
    },
  })
  if (res.status === 401) {
    if (localStorage.getItem('dashboard_token') === token) localStorage.removeItem('dashboard_token')
    if (retry) return req(path, opts, false)
    throw new Error('Dashboard session expired. Reload to connect.')
  }
  if (!res.ok) {
    const text = await res.text().catch(() => '')
    throw new Error(`${res.status} ${res.statusText}: ${text}`)
  }
  return res.status === 204 ? null : res.json()
}

// "archived" switches a read over to the retired-runs tree (see the note
// on "type" below).
function resultsQuery(type, archived) {
  const parts = []
  if (type) parts.push(`type=${encodeURIComponent(type)}`)
  if (archived) parts.push('archived=true')
  return parts.length ? `?${parts.join('&')}` : ''
}

// Queue experiments are reached through the slot that launched them, so
// there's no list-all call for those. `experiments(type)` exists for the
// experiment types that don't use the queue at all (causal tracing), which
// otherwise would have no way to find their own jobs.
export const api = {
  seedTemplate: () => req('/seed-sensitivity/template'),
  seedExperiments: () => req('/seed-sensitivity'),
  seedPlan: (spec) => req('/seed-sensitivity', { method: 'POST', body: JSON.stringify({ spec, dry_run: true }) }),
  seedLaunch: (spec, expected_plan) => req('/seed-sensitivity', { method: 'POST', body: JSON.stringify({ spec, expected_plan, dry_run: false }) }),
  seedReport: (id) => req(`/seed-sensitivity/${encodeURIComponent(id)}`),
  capabilities: () => req('/capabilities'),

  // Hyperparameter investigations (see backend/hparam_sweeps.py).
  investigations: () => req('/hparams/investigations'),
  heldSettings: (investigation, methods, models) =>
    req(`/hparams/settings?investigation=${encodeURIComponent(investigation)}&methods=${encodeURIComponent(methods.join(','))}&models=${encodeURIComponent(models.join(','))}`),
  estimateSweep: (spec) => req('/hparams/estimate', { method: 'POST', body: JSON.stringify(spec) }),
  launchSweep: (spec) => req('/hparams/sweeps', { method: 'POST', body: JSON.stringify(spec) }),
  sweeps: (investigation, includeHidden = false) => {
    const q = new URLSearchParams()
    if (investigation) q.set('investigation', investigation)
    if (includeHidden) q.set('include_hidden', 'true')
    return req(`/hparams/sweeps${q.toString() ? `?${q}` : ''}`)
  },
  hideSweep: (investigation, id, hidden = true) =>
    req(`/hparams/sweeps/${encodeURIComponent(investigation)}/${encodeURIComponent(id)}/hide?hidden=${hidden}`, { method: 'POST' }),
  cancelSweep: (investigation, id) =>
    req(`/hparams/sweeps/${encodeURIComponent(investigation)}/${encodeURIComponent(id)}/cancel`, { method: 'POST' }),
  rerunFailedSweep: (investigation, id) =>
    req(`/hparams/sweeps/${encodeURIComponent(investigation)}/${encodeURIComponent(id)}/rerun-failed`, { method: 'POST' }),
  sweepFailures: () => req('/hparams/failures'),
  // Clear buttons: take finished items off a list without deleting them.
  clearSweepFailures: () => req('/hparams/failures/clear', { method: 'POST' }),
  clearFinishedSweeps: (investigation) =>
    req(`/hparams/sweeps/${encodeURIComponent(investigation)}/clear-finished`, { method: 'POST' }),
  hiddenSweepCount: (investigation) => req(`/hparams/hidden-sweeps?investigation=${encodeURIComponent(investigation)}`),
  clearLaunches: (investigation) =>
    req(`/launches/clear${investigation ? `?investigation=${encodeURIComponent(investigation)}` : ''}`, { method: 'POST' }),
  clearExperiments: (type) =>
    req(`/experiments/clear${type ? `?experiment_type=${encodeURIComponent(type)}` : ''}`, { method: 'POST' }),
  clearTestingResults: () => req('/results/testing/clear', { method: 'POST' }),
  sweepDetail: (investigation, id) => req(`/hparams/sweeps/${encodeURIComponent(investigation)}/${encodeURIComponent(id)}`),
  sweepResults: (investigation) => req(`/hparams/results?investigation=${encodeURIComponent(investigation)}`),
  // A factorial sweep's main effects and interactions (hparam_sweeps.effects).
  sweepEffects: (investigation, id) => req(`/hparams/sweeps/${encodeURIComponent(investigation)}/${encodeURIComponent(id)}/effects`),
  promoteConfig: (investigation, sweepId, run) =>
    req('/hparams/promote', { method: 'POST', body: JSON.stringify({ investigation, sweep_id: sweepId, run }) }),

  // Downloads page: everything fetchable (components, datasets, models)
  // with on-disk status, and the background tasks fetching them.
  downloads: () => req('/downloads'),
  startDownloads: (items) => req('/downloads', { method: 'POST', body: JSON.stringify({ items }) }),
  cancelDownload: (id) => req(`/downloads/${encodeURIComponent(id)}`, { method: 'DELETE' }),
  downloadLog: (id) => req(`/downloads/${encodeURIComponent(id)}/log`),
  clearDownloads: () => req('/downloads/clear', { method: 'POST' }),
  experimentTypes: () => req('/experiment-types'),
  // Launches: every batch submitted at once (a sweep, or an experiment
  // submission), with progress; backend/launches.py.
  launches: (investigation, { active = false, limit = 50, days = 7 } = {}) => {
    const q = new URLSearchParams({ active: String(active), limit: String(limit), days: String(days) })
    if (investigation) q.set('investigation', investigation)
    return req(`/launches?${q}`)
  },
  launchSummary: () => req('/launches/summary'),
  launchDetail: (id) => req(`/launches/${encodeURIComponent(id)}`),
  cancelLaunch: (id) => req(`/launches/${encodeURIComponent(id)}/cancel`, { method: 'POST' }),

  experiments: (type) => req(`/experiments${type ? `?experiment_type=${encodeURIComponent(type)}` : ''}`),
  submitExperiment: (experiment_type, params, save_results = true) =>
    req('/experiments', { method: 'POST', body: JSON.stringify({ experiment_type, params, save_results }) }),
  getExperiment: (jobId) => req(`/experiments/${jobId}`),
  cancelExperiment: (jobId) => req(`/experiments/${jobId}`, { method: 'DELETE' }),

  // "type" is a registered experiment type's name (dashboard.json), not a
  // results/ folder. Optional everywhere since there's normally exactly
  // one registered type (see results_reader.py).
  manifest: (type) => req(`/results/manifest${resultsQuery(type)}`),
  mainAnswers: () => req('/results/main/answers'),
  reviewedHeadlines: () => req('/results/main/reviewed'),
  mainHeadlines: (before = 'not_edit') => req(`/results/main/headlines?before=${encodeURIComponent(before)}`),
  checkpoints: (run, type, archived) =>
    req(`/results/runs/${encodeURIComponent(run)}/checkpoints${resultsQuery(type, archived)}`),
  samples: (run, type, archived) =>
    req(`/results/runs/${encodeURIComponent(run)}/samples${resultsQuery(type, archived)}`),
  sample: (run, step, type, archived) =>
    req(`/results/runs/${encodeURIComponent(run)}/samples/${step}${resultsQuery(type, archived)}`),
  // mode 'sid': Sid's Dataset's own evaluation (samples/sid_step_*.json).
  evaluations: (run, mode) => req(`/results/runs/${encodeURIComponent(run)}/evaluations${mode === 'sid' ? '?mode=sid' : ''}`),
  evaluation: (run, step, mode) => req(`/results/runs/${encodeURIComponent(run)}/evaluations/${step}${mode === 'sid' ? '?mode=sid' : ''}`),
  testingResults: () => req('/results/testing'),
  // Sid's Dataset answers after the edit, one run per method x main instruct
  // model (backend/sid_responses.py). source: 'sweep_current' or 'main'.
  sidResponsesDetail: (method, model, record, key, source) =>
    req(`/sid-responses/${encodeURIComponent(method)}/detail?model=${encodeURIComponent(model)}&record=${encodeURIComponent(record)}&key=${encodeURIComponent(key)}${source ? `&source=${encodeURIComponent(source)}` : ''}`),

  // Archiving moves a run's directory out of runs/ (see backend/archive.py).
  // Both calls take dry_run: the confirmation dialog asks what *would* move,
  // then the same call with dry_run false commits it.
  archivedRuns: (type) => req(`/results/archive${resultsQuery(type)}`),
  incompleteRuns: (type) => req(`/results/incomplete${resultsQuery(type)}`),
  archiveRuns: (runs, reason = '', dryRun = false, type) =>
    req(`/results/archive${resultsQuery(type)}`, {
      method: 'POST',
      body: JSON.stringify({ runs, reason, dry_run: dryRun }),
    }),
  restoreRuns: (runs, dryRun = false, type) =>
    req(`/results/archive/restore${resultsQuery(type)}`, {
      method: 'POST',
      body: JSON.stringify({ runs, dry_run: dryRun }),
    }),

  queue: () => req('/queue'),
  gpuStatus: () => req('/queue/gpu-status'),
  // A hyperparameter sweep spec (see hparam_sweeps.plan) staged on a card.
  stageSweepOnSlot: (slot, spec) =>
    req(`/queue/${slot}/stage-sweep`, { method: 'POST', body: JSON.stringify(spec) }),
  stageQueueSlot: (slot, experiment_type, params, save_results = true) =>
    req(`/queue/${slot}/stage`, { method: 'POST', body: JSON.stringify({ experiment_type, params, save_results }) }),
  launchQueueSlot: (slot) => req(`/queue/${slot}/launch`, { method: 'POST' }),
  rerunFailedQueueSlot: (slot) => req(`/queue/${slot}/rerun-failed`, { method: 'POST' }),
  pauseQueueSlot: (slot) => req(`/queue/${slot}/pause`, { method: 'POST' }),
  resumeQueueSlot: (slot) => req(`/queue/${slot}/resume`, { method: 'POST' }),
  cancelQueueSlot: (slot) => req(`/queue/${slot}/cancel`, { method: 'POST' }),
  clearQueueSlot: (slot) => req(`/queue/${slot}/clear`, { method: 'POST' }),

  // Causal tracing: the model -> edit-layer mapping, and one run's curves.
  // Its jobs are submitted through submitExperiment like any other type.
  causalTracing: () => req('/causal-tracing'),
  formatKnowledge: () => req('/format-knowledge'),
  // In-context experiment runs (SCR among distractor facts), scored per evaluation mode.
  inContext: () => req('/in-context'),
  // Model audit (Sid's Dataset, before editing): per-model summaries, then one run's every response.
  modelAudit: () => req('/model-audit'),
  // Sid's Dataset records, for the Datasets page's SID browser.
  sidReasoningStatus: (dataset, topic, operation, family, edit_format, eval_format) =>
    req(`/sid-reasoning/status?${new URLSearchParams({ dataset, topic, operation, family, edit_format, eval_format })}`),
  sidsDatasetRecords: () => req('/sids-dataset/records'),
  sidsDatasetMethodDots: (source) =>
    req(`/sids-dataset/method-dots${source ? `?source=${encodeURIComponent(source)}` : ''}`),
  // Each model's newest audit results on the derivation checks (facts and relation properties).
  sidsDatasetAuditChecks: () => req('/sids-dataset/audit-checks'),
  // Pre-edit status per record, fact and query for each model's newest audit
  // (green, red, yellow); models: 'main' (the four main instruct) or 'all'.
  sidsDatasetAuditStatus: (models = 'main') => req(`/sids-dataset/audit-status?models=${encodeURIComponent(models)}`),
  // One audit dot explained: a model's rows for one record, with the knowledge parts behind each query.
  sidsDatasetAuditStatusRecord: (record) => req(`/sids-dataset/audit-status/record/${encodeURIComponent(record)}`),
  sidsDatasetAuditDetail: (record, model) =>
    req(`/sids-dataset/audit-detail?record=${encodeURIComponent(record)}&model=${encodeURIComponent(model)}`),
  sidsDatasetFormalStatus: () => req('/sids-dataset/formal-status'),
  sidsDatasetCriteria: () => req('/sids-dataset/criteria'),
  // Review marks (CRITERIA.md manual rules): rules with their guidance,
  // reviewers in dot order (can_mark_as: who this token may mark as) and every
  // green or red mark, per record (by rule) and per query; no mark is yellow.
  sidsDatasetReviews: () => req('/sids-dataset/reviews'),
  // One mark: item is a rule key or a query key; state green, red (comment
  // required, kind problem or angle) or null to clear. Returns the record's marks.
  sidsDatasetMark: (record, item, reviewer, state, comment = '', kind = 'problem') =>
    req('/sids-dataset/reviews/mark', { method: 'POST', body: JSON.stringify({ record, item, reviewer, state, comment, kind }) }),
  modelAuditRun: (run) => req(`/model-audit/runs/${encodeURIComponent(run)}`),
  causalTrace: (run) => req(`/causal-tracing/runs/${encodeURIComponent(run)}`),

  // Neuron attribution and circuit tracing (experiment: neuron_tracing or
  // circuit_tracing): runs per model, and one run's detail file.
  mechanistic: (experiment) => req(`/mechanistic/${experiment}`),
  mechanisticRun: (experiment, run) => req(`/mechanistic/${experiment}/runs/${encodeURIComponent(run)}`),

  // Benchmarks present under datasets/. A fresh clone lacks the ones
  // scripts/setup.py downloads (UniEdit, DUnE).
  datasets: () => req('/datasets'),
  datasetFiles: (benchmark) => req(`/datasets/${benchmark}/files`),
  // "Other datasets": type buckets and the literature survey's downloads.
  datasetBuckets: () => req('/dataset-buckets'),
  surveyDatasetFiles: (key) => req(`/survey-datasets/${encodeURIComponent(key)}/files`),
  surveyDatasetPreview: (key, file, offset = 0, limit = 20) =>
    req(`/survey-datasets/${encodeURIComponent(key)}/preview?file=${encodeURIComponent(file)}&offset=${offset}&limit=${limit}`),
  // What "full" means for one dataset file, so the drawer can cap the batch
  // size with it.
  datasetRecordCount: (path) => req(`/datasets/record-count?path=${encodeURIComponent(path)}`),
  datasetPreview: (benchmark, file, offset = 0, limit = 20, key) =>
    req(
      `/datasets/${benchmark}/preview?file=${encodeURIComponent(file)}&offset=${offset}&limit=${limit}` +
        (key ? `&key=${encodeURIComponent(key)}` : ''),
    ),
  models: () => req('/models'),
}
