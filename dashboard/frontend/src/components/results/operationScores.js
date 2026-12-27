import { extraMethods } from './extraScores.js'

export const labels={overall:'Overall',direct:'Direct recall',general:'Generalization',invariance:'Invariance',paraphrase:'Paraphrase',contextual:'Contextual',cross_lingual:'Cross-lingual',reasoning:'Reasoning',derived:'DL reasoning',conceptual:'Conceptual DL',relational:'Relational DL',propositional:'Propositional',locality:'Locality',unrelated_near:'Near locality',unrelated_far:'Far locality'}
export const types=['direct','paraphrase','contextual','cross_lingual','derived','propositional','unrelated_near','unrelated_far']
export const axes={model:'Models',topic:'Topics',box:'Boxes',method:'Methods'}
const mean=xs=>xs.reduce((s,x)=>s+x,0)/xs.length
const sd=xs=>{
  const m=mean(xs)
  return Math.sqrt(mean(xs.map(x=>(x-m)**2)))
}
const expand=x=>x==='average'?['choice','open','yes_no']:[x]
const range=xs=>[...new Set([Math.min(...xs),Math.max(...xs)])].join('–')

export function operationScores(section,cube,edit,evaluation) {
  const cells=expand(edit).flatMap(e=>expand(evaluation).map(f=>section.cells[e+'-'+f]))
  const intervals=section.intervals[edit+'-'+evaluation]
  const groups={...cube.axes,method:extraMethods}
  function score(k,g='All',gold=false) {
    const i=extraMethods.indexOf(g)
    const pairs=cells.map(c=>c.map(side=>side[k]?.[i<0?g:'All'])).filter(p=>p.every(Boolean))
    if(!pairs.length) return null
    const value=j=>mean(pairs.map(p=>gold?p[j][5]:i<0?mean(p[j].slice(0,5)):p[j][i]))
    const a=value(0), b=value(1)
    const n=[0,1].map(j=>range(pairs.map(p=>p[j][7]))).join(' vs ')
    return {k,name:g==='All'?labels[k]:g,a,b,gap:a-b,n,ci:g==='All'&&!gold?intervals[k]:null}
  }
  const by=(k,axis,gold=false)=>groups[axis].map(g=>score(k,g,gold)).filter(Boolean)
  function spread(keys=types,factors=Object.keys(axes)) {
    const rows=keys.flatMap(k=>factors.map(axis=>by(k,axis))).filter(r=>r.length>1)
    const calc=side=>mean(rows.map(r=>sd(r.map(v=>v[side]))))
    const a=calc('a'), b=calc('b')
    return {a,b,gap:a-b}
  }
  const ranked=types.map(k=>score(k)).sort((a,b)=>Math.abs(b.gap)-Math.abs(a.gap))
  return {score,by,spread,ranked}
}
