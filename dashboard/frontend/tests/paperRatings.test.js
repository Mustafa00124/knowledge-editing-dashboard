import { test } from 'node:test'
import assert from 'node:assert/strict'
import { strength, variation, rateQuestion } from '../src/components/results/paperRatings.js'

const groups = (...values) => values.map((value,i)=>({name:String(i),value}))

test('population variance, reversals, exact and near ties use separate counts',()=>{
  const s=variation(3,groups(-1,0,1,4,null))
  assert.equal(s.n,4)
  assert.equal(s.expected,5)
  assert.equal(s.variance,3.5)
  assert.equal(s.reversed,1)
  assert.equal(s.same,2)
  assert.equal(s.near,3)
  assert.equal(s.clear,1)
  assert.equal(s.size,1)
})

test('a strong negative effect scores as highly as a positive one',()=>{
  for(const sign of [1,-1]){
    const effect=sign*14
    const s=variation(effect,groups(sign*12,sign*16))
    assert.equal(strength(effect,[s,s]),5)
    assert.equal(strength(effect,[s,variation(effect,groups(11))]),2)
  }
})

test('one unstable factor limits the score, even if other axes have more groups',()=>{
  const s=variation(14,groups(...Array(10).fill(14)))
  assert.equal(strength(14,[s,variation(14,groups(-5,19))]),2)
  assert.equal(strength(7,[s,s]),4)
  assert.equal(strength(3,[s,s]),3)
  assert.equal(strength(2,[s,s]),2)
})

test('a design concern keeps the measured effect visible',()=>{
  const cube={axes:{model:['a','b'],topic:['a','b'],op:['a','b']},'choice-choice':{rows:{}}}
  const data=value=>Object.fromEntries(['All','a','b'].map(g=>[g,Array(6).fill(value)]))
  cube['choice-choice'].rows['arole-chain']=data(40)
  for(const v of Object.values(cube['choice-choice'].rows['arole-chain'])) v[5]=65
  const result=rateQuestion({id:'roles-assertions'},{id:'roles'},cube,'choice','choice')
  assert.equal(result.level,1)
  assert.equal(result.evidence,5)
  assert.equal(result.results[0].effect,-25)
})

test('joint edits compare against a fixed individual winner and never enter held-out transfer',()=>{
  const cube={editors:['FT','LoRA','LoCo','AlphaEdit'],axes:{model:['M'],topic:['T'],op:['Revision']}}
  for(const [edit,score] of Object.entries({open:60,choice:55,yes_no:40,combined:66})){
    for(const fmt of ['open','choice','yes_no']){
      const v=[score,score,score,score,null,80]
      const groups={All:v,M:v,T:v,Revision:v}
      cube[edit+'-'+fmt]={grid:{general:groups,overall:groups}}
    }
  }
  const rate=metric=>rateQuestion({metric,id:'modality-'+metric},{id:'modality'},cube,'combined','average').results[0]
  assert.equal(rate('general').effect,6)
  assert.equal(rate('general').stats.find(r=>r.name==='Methods').n,4)
  assert.equal(rate('transfer').effect,5)
})
