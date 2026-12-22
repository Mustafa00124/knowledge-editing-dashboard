import { useState } from 'react'
import baseline from '../../../../docs/main_configs/specific.json'
import main from '../../../../docs/main_configs/shared.json'
import comparison from '../../../../docs/hparam_tuning_llama/step6/three_way/comparison.json'

const devStages = [
  'Screen ten methods on each model.',
  'Narrow the ranges and select five methods.',
  'Refine one setting at a time.',
  'Check interactions between settings.',
  'Test remaining parameters and freeze one configuration per pair.',
]
const arms = ['specific', 'mild', 'aggressive']
const metrics = {
  objective: 'Non-target objective', rw: 'Rewrite', para: 'Paraphrase',
  gen: 'Derived', xl: 'Cross-lingual', prop: 'Propositional',
  spec: 'Specificity', div: 'Diversity', gram: 'Grammar',
}
const percent = value => value == null ? '—' : (100 * value).toFixed(2) + '%'
const pairs = Object.keys(main.configs).sort()

export default function HpStages({ ablation }) {
  const [metric, setMetric] = useState('objective')
  if (!ablation) return <>
    <h2>Stages 1–5 · Dev split HP tuning</h2>
    <p className="dl-dim">40 ABox revisions per model. The last two stages exclude questions already answered with the edited target.</p>
    <ol>{devStages.map(stage => <li key={stage}>{stage}</li>)}</ol>
    <h3>Stage 5 winners</h3>
    <div className="table-wrap"><table className="hp-table">
      <thead><tr><th>Method</th><th>Model</th><th>Dev objective</th><th>Layers</th><th>LR or value LR</th><th>Settings</th></tr></thead>
      <tbody>{pairs.map(key => {
        const { config, tuning_objective } = baseline.configs[key]
        const [method, model] = key.split('|')
        return <tr key={key}>
          <td>{method}</td><td>{model}</td><td>{tuning_objective.toFixed(2)}%</td>
          <td>{config.layers.length === 1 ? config.layers[0] : config.layers[0] + '–' + config.layers.at(-1)}</td>
          <td>{config.lr ?? config.v_lr}</td>
          <td><details><summary>All settings</summary><pre>{JSON.stringify(config, null, 2)}</pre></details></td>
        </tr>
      })}</tbody>
    </table></div>
  </>

  return <>
    <h2>Stage 6 · HP ablation</h2>
    <p className="dl-dim">60 main ABox base revisions, excluding premise revisions. The three arms share identical runs where their settings coincide. The main column shows the provisional choice.</p>
    <label>Metric <select value={metric} onChange={e => setMetric(e.target.value)}>
      {Object.entries(metrics).map(([key, name]) => <option key={key} value={key}>{name}</option>)}
    </select></label>
    <div className="table-wrap"><table className="hp-table">
      <thead><tr><th>Method</th><th>Model</th><th>Specific</th><th>Mild</th><th>Aggressive</th><th>Main</th></tr></thead>
      <tbody>{pairs.map(key => {
        const [method, model] = key.split('|')
        const results = comparison.pairs[method + '/' + model]
        const chosen = main.configs[key]
        return <tr key={key}>
          <td>{method}</td><td>{model}</td>
          {arms.map(arm => {
            const row = results[arm]
            return <td key={arm}>
              {percent(metric === 'objective' ? row.objective : row.metrics[metric])}
              {row.fails.map(k => <span key={k} className="form-error"> · {metrics[k]} below gate</span>)}
            </td>
          })}
          <td><details><summary>{chosen.arm}</summary><pre>{JSON.stringify(chosen.config, null, 2)}</pre></details></td>
        </tr>
      })}</tbody>
    </table></div>
  </>
}
