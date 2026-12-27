export const extraMethods = ['FT','LoRA','LoCo','AlphaEdit','ROME']
const mean = xs => xs.reduce((a,b)=>a+b,0)/xs.length
const range = xs => [...new Set([Math.min(...xs),Math.max(...xs)])].join('–')

export function extraScores(section,id,edits,evals,metric='overall',group='All',method=-1) {
  const records = id==='extra-records'
  const pairs = edits.flatMap(e=>evals.map(f=>{
    const cell=section.cells[e+'-'+f]
    return records ? cell.records.map(s=>s[metric]?.[group==='Revision'?'All':group])
      : cell.questions.map(s=>s[group])
  })).filter(p=>p.every(Boolean))
  if(!pairs.length) return null
  const score = side=>mean(pairs.map(p=>method<0?mean(p[side].slice(0,5)):p[side][method]))
  const tag=score(0), clean=score(1)
  const count=side=>range(pairs.map(p=>p[side][7]))
  return {tag,clean,gap:tag-clean,n:records?count(0)+' vs '+count(1):count(0)}
}
