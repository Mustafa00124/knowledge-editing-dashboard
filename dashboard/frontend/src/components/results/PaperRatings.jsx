import { createContext, useContext, useMemo, useRef, useState } from 'react'
import { rateQuestion } from './paperRatings.js'
import './paperRatings.css'

const Ratings=createContext(null)
const levels=[
  [5,'Standout','#ffd45e','At least 10 pp, no reversals, ≥90% clear agreement, SD at most half the gap and ≥80% coverage.'],
  [4,'Strong','#63d7a0','At least 5 pp, ≥80% clear agreement, SD at most the gap and ≥70% coverage.'],
  [3,'Promising','#c6a4ff','Over 2 pp, ≥60% clear agreement and SD at most 1.5 times the gap.'],
  [2,'Unclear','#bbc4d0','A small, mixed or highly variable result, or fewer than two factors available.'],
  [1,'Concern','#64b5ff','A flagged design or interpretation problem. Check this before citing the result.']
]
const signed=x=>x==null?'Unavailable':(x>0?'+':'')+x.toFixed(1)
const star='M0 -4.5 1.35 -1.5 4.6 -1.35 2.15 .95 2.85 4.05 0 2.45 -2.85 4.05 -2.15 .95 -4.6 -1.35 -1.35 -1.5Z'
const sparkle='M0 -5 Q.5 -.6 4 0 Q.5 .6 0 5 Q-.5 .6 -4 0 Q-.5 -.6 0 -5'

function Face({level}) {
  const color=levels.find(r=>r[0]===level)[2]
  return <svg viewBox="0 0 36 36" className="pr-face" aria-hidden="true">
    <circle cx="18" cy="18" r="13" fill={color}/>
    <path d="M9 12Q14 5 22 8" fill="none" stroke="white" opacity=".45" strokeWidth="1.8" strokeLinecap="round"/>
    {level===5 && <g fill={color}><path transform="translate(5 6)" d={sparkle}/><path transform="translate(31 5) scale(.9)" d={sparkle}/><path transform="translate(31 29) scale(.8)" d={sparkle}/></g>}
    <g fill="#252537" strokeLinecap="round">
      {[13,23].map(x=>level===5?<path key={x} transform={'translate('+x+' 15)'} d={star}/>:
        level===4?<path key={x} d={'M'+(x-2.5)+' 16q2.5 -5 5 0'} stroke="#252537" strokeWidth="2" fill="none"/>:
        <ellipse key={x} cx={x} cy={15} rx="1.6" ry="2.1"/>)}
      {level>=4?<path d="M11.5 21Q18 23 24.5 21C23 29 13 29 11.5 21"/>:
        <path stroke="#252537" strokeWidth="2" fill="none" d={level===3?'M13 21Q18 27 23 21':level===2?'M14 22H22':'M13 24Q18 18 23 24'}/>}
      {level===1 && <path fill="#dff6ff" d="M26 17Q21 24 26 24Q30 24 26 17"/>}
    </g>
  </svg>
}

export function PaperBadge({id}) {
  const ctx=useContext(Ratings)
  const rating=ctx?.ratings[id]
  if(!rating) return null
  const {level,results}=rating
  const title=level+'/5 · '+levels[5-level][1]+' · '+results[0].title+' · '+(results[0].effect==null?'Unavailable':signed(results[0].effect)+' pp')
  return <button className="pr-badge" type="button" title={title} aria-haspopup="dialog" aria-label={'Paper rating '+title} onClick={()=>ctx.open(id)}><Face level={level}/></button>
}

function Legend() {
  return <div className="pr-legend">
    <p>These are editorial priorities for the paper. A large negative effect counts just as much as a positive one. The face rates the first comparison only. Other comparisons provide context.</p>
    {levels.map(([n,name,,desc])=><div key={n}><Face level={n}/><b>{n} · {name}</b><span>{desc}</span></div>)}
    <p>Apply the thresholds to each available factor separately. The weakest factor limits the rating. At least two factors with two or more groups each are required. Coverage is the fraction of groups with data. A flagged concern takes priority over the numerical score.</p>
    <p>Clear agreement means the gap has the same sign as the overall effect and exceeds two percentage points in magnitude. A reversal has the opposite sign, even within the ±2 point near-tie band. Exact ties count in neither direction.</p>
    <p>SD and variance use equally weighted group gaps. They describe heterogeneity, not uncertainty in the estimate. Small samples, repeated records and choosing the best method on these data can affect the ranking. These thresholds are heuristics for review.</p>
  </div>
}

function Evidence({item}) {
  const {effect,stats}=item
  if(effect==null) return <p>There is no matched comparison for this selection. Try a format that supports both sides.</p>
  return <>
    <div className="pr-effect"><strong>{signed(effect)} pp</strong> overall effect</div>
    <table className="pk-table pk-box pr-stats">
      <thead><tr><th>Factor</th><th>SD (pp)</th><th>Variance (pp²)</th><th>Same sign</th><th>Reversals</th><th>Near ties</th></tr></thead>
      <tbody>{stats.map(s=><tr key={s.name}>
        <th scope="row">{s.name}</th>
        {s.sd==null?<td colSpan={5} className="pk-absent">{s.n===1?'Only '+s.rows[0].name:'Unavailable'}</td>:<>
          <td>{s.sd.toFixed(1)}</td><td>{s.variance.toFixed(1)}</td>
          <td>{s.same}/{s.n}</td><td>{s.reversed}{s.reversed>0&&<span className="pk-coverage">avg {s.size.toFixed(1)} pp</span>}</td><td>{s.near}</td>
        </>}
      </tr>)}</tbody>
    </table>
    {stats.filter(s=>s.n>1).map(s=><details className="rh-how" key={s.name}>
      <summary>{s.name} · {s.clear}/{s.n} clear agreement · {s.n}/{s.expected} groups available</summary>
      <div className="pr-values">{s.rows.map(g=><div key={g.name}><span>{g.name}</span><b>{signed(g.value)} pp</b>
        <span>{g.value===0?'Tie':effect===0?'No overall direction':g.value*effect<0?'Reversal':'Same sign'}{Math.abs(g.value)<=2?' · Near tie':''}</span></div>)}</div>
    </details>)}
  </>
}

export function PaperRatings({section,cube,edit,evaluation,children,questions}) {
  const dialog=useRef(null)
  const [id,setId]=useState(null)
  const [index,setIndex]=useState(0)
  const ratings=useMemo(()=>{
    if(!cube)return {}
    const cards=section.id==='concepts'?[...section.cards,{id:'concepts-mix'}]:section.cards
    return Object.fromEntries(cards.map(card=>[card.id,rateQuestion(card,section,cube,edit,evaluation)]))
  },[section,cube,edit,evaluation])
  function open(value) {
    setId(value)
    setIndex(0)
    dialog.current.showModal()
    dialog.current.scrollTop=0
  }
  const rating=ratings[id]
  const item=rating?.results[index]||rating?.results[0]
  return <Ratings.Provider value={{ratings,open}}>
    <div className="pr-key">
      <button type="button" aria-haspopup="dialog" onClick={()=>open(null)}>Paper ratings
        {levels.map(([n,name])=><span key={n}><Face level={n}/>{name}</span>)}
      </button>
    </div>
    {children}
    <dialog className="rh-notes-dialog pr-dialog" ref={dialog} aria-labelledby="pr-title" onClick={event=>{if(event.target===dialog.current)dialog.current.close()}}>
      <div>
        <header><h2 id="pr-title">{rating?<><Face level={rating.level}/>{rating.level}/5 · {levels[5-rating.level][1]}</>:'Paper ratings'}</h2>
          <button type="button" aria-label="Close paper ratings" onClick={()=>dialog.current.close()}>×</button>
        </header>
        {rating?<><h3>{questions[id]||'Do the boxes test the same mix of reasoning?'}</h3>
          {rating.concern && <p><b>Review before citing.</b> {rating.concern} The numerical evidence alone scores {rating.evidence}/5.</p>}
          {rating.note&&<p>{rating.note}</p>}
          <p><b>Rated comparison</b> · {rating.results[0].title}</p>
          {rating.results.length>1 && <label>Inspect <select value={index} onChange={e=>setIndex(+e.target.value)}>
            {rating.results.map((r,i)=><option value={i} key={i}>{r.title}</option>)}
          </select></label>}
          <Evidence key={id+index} item={item}/>
          <details className="rh-how"><summary>How the five ratings work</summary><Legend/></details>
        </>:<Legend/>}
      </div>
    </dialog>
  </Ratings.Provider>
}
