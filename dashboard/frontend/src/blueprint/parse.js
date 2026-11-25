// Pure markdown parsers for the Blueprint page. Everything is read from the
// document text at render time, so the panels follow the files. Each parser
// returns null (or an empty list) when the shape is not found; the page then
// shows the plain document only.

export function slug(text) {
  return String(text).toLowerCase().replace(/`/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '')
}

// Headings (outside code fences) with their body lines.
export function sections(md) {
  const lines = md.split('\n')
  const out = []
  let cur = { level: 0, title: '', lines: [] }
  let fence = false
  for (const line of lines) {
    if (/^\s*```/.test(line)) fence = !fence
    const m = !fence && /^(#{1,4})\s+(.*?)\s*$/.exec(line)
    if (m) {
      out.push(cur)
      cur = { level: m[1].length, title: m[2], lines: [] }
    } else cur.lines.push(line)
  }
  out.push(cur)
  return out
}

export function headings(md) {
  return sections(md).filter((s) => s.level >= 2 && s.level <= 3).map((s) => ({ level: s.level, title: s.title, id: slug(s.title) }))
}

function cells(line) {
  const t = line.trim().replace(/^\|/, '').replace(/\|$/, '')
  const out = []
  let cur = ''
  let tick = false
  for (let i = 0; i < t.length; i++) {
    const c = t[i]
    if (c === '\\' && t[i + 1] === '|') { cur += '|'; i++; continue }
    if (c === '`') tick = !tick
    if (c === '|' && !tick) { out.push(cur.trim()); cur = ''; continue }
    cur += c
  }
  out.push(cur.trim())
  return out
}

// All pipe tables in a list of lines: { header, rows }.
export function tables(lines) {
  const out = []
  for (let i = 0; i < lines.length - 1; i++) {
    if (/^\s*\|/.test(lines[i]) && /^\s*\|[\s:|-]+\|\s*$/.test(lines[i + 1]) && lines[i + 1].includes('-')) {
      const header = cells(lines[i])
      const rows = []
      let j = i + 2
      while (j < lines.length && /^\s*\|/.test(lines[j])) {
        const r = cells(lines[j])
        while (r.length < header.length) r.push('')
        rows.push(r.slice(0, header.length))
        j++
      }
      out.push({ header, rows })
      i = j
    }
  }
  return out
}

export function colIndex(header, re) {
  return header.findIndex((h) => re.test(h))
}

// Top-level list items ("- " or "1. "), continuation lines joined.
export function listItems(lines) {
  const items = []
  let cur = null
  for (const line of lines) {
    const m = /^(?:[-*]|\d+\.)\s+(.*)$/.exec(line)
    if (m) { cur = m[1]; items.push(cur === undefined ? '' : { text: cur }); items[items.length - 1] = { text: m[1] }; cur = items[items.length - 1] }
    else if (cur && /^\s+\S/.test(line)) cur.text += ' ' + line.trim()
    else if (!line.trim() || /^\|/.test(line)) cur = null
    else cur = null
  }
  return items.map((i) => splitLead(i.text))
}

// "**Title**: body" or "**Title.** body" -> { title, body }
export function splitLead(text) {
  const m = /^\*\*(.+?)\*\*[:.]?\s*(.*)$/.exec(text)
  if (m) return { title: m[1].replace(/[:.]$/, ''), body: m[2] }
  return { title: '', body: text }
}

export function findSection(secs, re, level) {
  return secs.find((s) => s.level >= 2 && re.test(s.title) && (!level || s.level === level))
}

export function stripMd(s) {
  return String(s).replace(/\*\*(.+?)\*\*/g, '$1').replace(/`([^`]+)`/g, '$1').replace(/\[(.+?)\]\(.*?\)/g, '$1')
}

export function firstSentence(s, max = 170) {
  const t = stripMd(s)
  const m = /^(.+?[.!?])(\s|$)/.exec(t)
  const out = m && m[1].length > 20 ? m[1] : t
  return out.length > max ? out.slice(0, max - 1).trimEnd() + '…' : out
}

// ---- Templates -------------------------------------------------------

export const BOX_KINDS = [
  { key: 'concept', re: /concept assertion/i, label: 'ABox concept assertion', hue: 205 },
  { key: 'role', re: /role assertion/i, label: 'ABox role assertion', hue: 160 },
  { key: 'set', re: /belief set/i, label: 'Belief set revision', hue: 38 },
  { key: 'tbox', re: /^tbox/i, label: 'TBox edit', hue: 275 },
  { key: 'rbox', re: /^rbox/i, label: 'RBox edit', hue: 340 },
]
export function boxKind(text) {
  const t = stripMd(text)
  return BOX_KINDS.find((k) => k.re.test(t)) || null
}

export function parseLayout(md) {
  const sec = findSection(sections(md), /^\d+\.\s*Layout/i)
  const t = sec && tables(sec.lines)[0]
  if (!t) return null
  const [iI, kI, qI] = [colIndex(t.header, /^ids?$/i), colIndex(t.header, /edit kind/i), colIndex(t.header, /question/i)]
  if (iI < 0 || kI < 0 || qI < 0) return null
  const rows = t.rows.map((r) => ({ ids: r[iI], kind: r[kI], questions: r[qI], box: boxKind(r[kI]) }))
  return rows.length ? rows : null
}

const FAMILY_HUE = [
  [/propositional/i, 215],
  [/concept/i, 270],
  [/relational/i, 160],
  [/premise/i, 35],
]
export function parseReasoning(md) {
  const sec = findSection(sections(md), /Edits and reasoning types/i)
  const ts = sec ? tables(sec.lines) : []
  const t = ts.find((x) => x.header.some((h) => /subtype/i.test(h)))
  if (!t) return null
  const [rI, sI, aI, cI] = [0, colIndex(t.header, /subtype/i), colIndex(t.header, /axiom/i), colIndex(t.header, /special/i)]
  const fams = []
  for (const r of t.rows) {
    if (r[rI]) fams.push({ name: stripMd(r[rI]), hue: (FAMILY_HUE.find(([re]) => re.test(r[rI])) || [0, 210])[1], subtypes: [] })
    const f = fams[fams.length - 1]
    if (f) f.subtypes.push({ name: stripMd(r[sI]), axiom: aI >= 0 ? stripMd(r[aI]) : '', special: cI >= 0 ? stripMd(r[cI]) : '' })
  }
  return fams.length ? fams : null
}

export function parseGroups(md) {
  const sec = findSection(sections(md), /Questions on every record/i)
  const t = sec && tables(sec.lines)[0]
  if (!t) return null
  const gI = 0, kI = colIndex(t.header, /key/i), nI = colIndex(t.header, /count/i)
  if (kI < 0 || nI < 0) return null
  const groups = []
  for (const r of t.rows) {
    if (r[gI]) groups.push({ name: stripMd(r[gI]), items: [] })
    const g = groups[groups.length - 1]
    if (g) g.items.push({ key: stripMd(r[kI]), count: stripMd(r[nI]) })
  }
  return groups.length ? groups : null
}

export function parseRules(md) {
  const secs = sections(md)
  const rules = findSection(secs, /Rules for every question/i)
  const tol = findSection(secs, /tolerance|exemptions and wording/i)
  const out = []
  if (rules) for (const i of listItems(rules.lines)) out.push({ ...i, source: 'Rule' })
  if (tol) for (const i of listItems(tol.lines)) if (i.title) out.push({ ...i, source: 'Audit' })
  return out.length ? out : null
}

// ---- Inventories -----------------------------------------------------

export function badgeList(text, re) {
  return [...new Set((stripMd(text).match(re) || []))]
}

export function derivHint(text) {
  const t = text.toLowerCase()
  const s = /\bstored\b/.test(t), d = /\bderived\b/.test(t)
  if (s && d) return 'stored and derived'
  if (s) return 'stored'
  if (d) return 'derived'
  return ''
}

export function parseInventory(md) {
  const secs = sections(md)
  const out = { concepts: [], roles: [], coverage: [] }
  const conc = findSection(secs, /^Concept types/i)
  const ct = conc && tables(conc.lines)[0]
  if (ct) {
    const pI = 0, uI = colIndex(ct.header, /usage|supports/i), wI = colIndex(ct.header, /why/i), sI = colIndex(ct.header, /stored/i)
    for (const r of ct.rows) {
      const usageText = uI >= 0 ? stripMd(r[uI]) : ''
      out.concepts.push({
        pair: r[pI].split('/').map((x) => stripMd(x).trim()),
        usageText,
        usage: badgeList(usageText, /\b(CA|TBox)\b/g),
        why: wI >= 0 ? stripMd(r[wI]) : '',
        hint: sI >= 0 ? derivHint(r[sI]) : '',
        fame: sI >= 0 ? stripMd(r[sI]) : '',
      })
    }
  }
  const role = findSection(secs, /^Role types/i)
  const rt = role && tables(role.lines)[0]
  if (rt) {
    const pI = colIndex(rt.header, /profile/i), uI = colIndex(rt.header, /supports/i), wI = colIndex(rt.header, /why/i), sI = colIndex(rt.header, /stored/i)
    for (const r of rt.rows) {
      const profText = pI >= 0 ? stripMd(r[pI]) : ''
      out.roles.push({
        role: stripMd(r[0]),
        profile: badgeList(profText, /\b[1N]:[1NM]\b/g),
        profileText: profText,
        flags: badgeList(profText, /\b(transitive|symmetric|functional)\b/gi),
        supports: uI >= 0 ? stripMd(r[uI]) : '',
        why: wI >= 0 ? stripMd(r[wI]) : '',
        hint: sI >= 0 ? derivHint(r[sI]) : '',
        fame: sI >= 0 ? stripMd(r[sI]) : '',
      })
    }
  }
  const cov = findSection(secs, /^Coverage/i)
  const vt = cov && tables(cov.lines)[0]
  if (vt) {
    const nI = colIndex(vt.header, /needed/i), aI = colIndex(vt.header, /available/i)
    if (nI >= 0 && aI >= 0) {
      for (const r of vt.rows) {
        const needed = (r[nI].match(/\d+/g) || []).map(Number)
        const avail = stripMd(r[aI])
        const lead = /^(\d+)\b/.exec(avail)
        const names = (r[aI].match(/`[^`]+`/g) || []).length
        const have = lead ? Number(lead[1]) : names
        const need = needed.length ? Math.max(...needed) : 0
        out.coverage.push({ slot: stripMd(r[0]), needed: r[nI], available: avail, need, have, ok: need === 0 || have >= need })
      }
    }
  }
  const slot = findSection(secs, /^Slot plan/i)
  const st = slot && tables(slot.lines)[0]
  out.slots = st ? st.rows.map((r) => ({ id: stripMd(r[0]), edit: stripMd(r[1]), instance: stripMd(r[2] || ''), questions: stripMd(r[3] || '') })) : []
  // The paragraph after the slot table lists the dev records.
  out.dev = slot ? stripMd(slot.lines.filter((l) => l.trim() && !/^\s*\|/.test(l)).join(' ')) : ''
  const bel = findSection(secs, /^Belief set/i)
  const bt = bel && tables(bel.lines)[0]
  out.belief = bt ? { header: bt.header.map(stripMd), rows: bt.rows.map((r) => r.map(stripMd)) } : null
  return out.concepts.length || out.roles.length || out.slots.length ? out : null
}

// ---- Catalogues ------------------------------------------------------

export function tagClass(tag) {
  return tag.split(':')[0].replace(/[^a-z]/g, '')
}

export function parseRelations(md) {
  const secs = sections(md)
  const out = []
  for (const s of secs) {
    if (s.level !== 3) continue
    for (const t of tables(s.lines)) {
      const rI = colIndex(t.header, /^relation$/i), tI = colIndex(t.header, /^tags$/i)
      if (rI < 0 || tI < 0) continue
      const rdI = colIndex(t.header, /reads/i), eI = colIndex(t.header, /example/i)
      for (const r of t.rows) {
        const tags = (r[tI].match(/`([^`]+)`/g) || []).map((x) => x.slice(1, -1))
        out.push({
          topic: s.title, name: r[rI].replace(/`/g, ''), reads: rdI >= 0 ? stripMd(r[rdI]) : '',
          tags, example: eI >= 0 ? stripMd(r[eI]) : '',
        })
      }
    }
  }
  return out.length ? out : null
}

export function parseConcepts(md) {
  const secs = sections(md)
  const out = []
  for (const s of secs) {
    if (s.level !== 2) continue
    for (const t of tables(s.lines)) {
      const cI = colIndex(t.header, /^class$/i)
      if (cI < 0) continue
      const idx = (re) => colIndex(t.header, re)
      const [iI, eI, uI, dI, usI, mI] = [idx(/inclusion/i), idx(/existential/i), idx(/universal/i), idx(/disjoint/i), idx(/usage/i), idx(/member/i)]
      const get = (r, i) => (i >= 0 ? stripMd(r[i]) : '')
      for (const r of t.rows) {
        out.push({
          topic: s.title, cls: stripMd(r[cI]), inclusion: get(r, iI), existential: get(r, eI), universal: get(r, uI),
          sibling: get(r, dI), usage: usI >= 0 ? badgeList(get(r, usI), /\b(CA|TBox)\b/g) : [], member: get(r, mI),
        })
      }
    }
  }
  return out.length ? out : null
}

// ---- Findings --------------------------------------------------------

export function parseFindings(md) {
  const out = []
  for (const s of sections(md)) {
    if (s.level !== 2) continue
    const items = listItems(s.lines)
    if (!items.length) continue
    const kind = /worked|good|success/i.test(s.title) ? 'good' : /broke|wrong|fail|error/i.test(s.title) ? 'bad' : 'warn'
    out.push({ heading: s.title, kind, items })
  }
  return out.length ? out : null
}
