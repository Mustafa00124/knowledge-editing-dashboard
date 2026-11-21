// A small remark step for the Blueprint documents: it colours recurring
// keywords as badges and turns lists under "Rules", "Cautions" or
// "Exemptions" into callouts. No dependency beyond the markdown tree.

export const KEYWORDS = [
  [/[Bb]elief base revisions?/, 'bbr'],
  [/[Bb]elief set revisions?/, 'bsr'],
  [/\bABox\b/, 'abox'],
  [/\bTBox\b/, 'tbox'],
  [/\bRBox\b/, 'rbox'],
  [/\bCA\b/, 'ca'],
  [/\b[Ss]tored\b/, 'stored'],
  [/\b[Dd]erived\b/, 'derived'],
  [/\b1:1\b/, 'p11'],
  [/\bN:1\b/, 'pn1'],
  [/\bN:M\b/, 'pnm'],
]
const ONE = new RegExp(KEYWORDS.map(([re]) => `(?:${re.source})`).join('|'), 'g')

function badge(text, kind) {
  return { type: 'badgeSpan', data: { hName: 'span', hProperties: { className: ['kw', `kw-${kind}`] } }, children: [{ type: 'text', value: text }] }
}

function kindOf(text) {
  for (const [re, kind] of KEYWORDS) if (new RegExp(`^(?:${re.source})$`).test(text)) return kind
  return null
}

function splitText(value) {
  const out = []
  let last = 0
  ONE.lastIndex = 0
  let m
  while ((m = ONE.exec(value))) {
    const kind = kindOf(m[0])
    if (!kind) continue
    if (m.index > last) out.push({ type: 'text', value: value.slice(last, m.index) })
    out.push(badge(m[0], kind))
    last = m.index + m[0].length
  }
  if (!out.length) return null
  if (last < value.length) out.push({ type: 'text', value: value.slice(last) })
  return out
}

const SKIP = new Set(['code', 'inlineCode', 'link', 'heading', 'html', 'badgeSpan'])

function walk(node, inHead) {
  if (!node.children || SKIP.has(node.type)) return
  const next = []
  for (const child of node.children) {
    if (child.type === 'text') {
      const parts = splitText(child.value)
      if (parts) next.push(...parts)
      else next.push(child)
    } else {
      walk(child, inHead)
      next.push(child)
    }
  }
  node.children = next
}

const CALLOUT = [
  [/^rules?\b/i, 'rules'],
  [/^cautions?\b/i, 'cautions'],
  [/^exemptions?\b|^structural exemptions?\b|\bexemptions\b/i, "exemptions"],
]

function textOf(node) {
  if (node.value) return node.value
  return (node.children || []).map(textOf).join('')
}

function calloutKind(text) {
  const t = text.trim().replace(/^\d+[a-z]?\.\s*/, '')
  for (const [re, kind] of CALLOUT) if (re.test(t)) return kind
  return null
}

function callouts(root) {
  let kind = null
  const kids = root.children
  for (let i = 0; i < kids.length; i++) {
    const n = kids[i]
    if (n.type === 'heading') { kind = calloutKind(textOf(n)); continue }
    // "Cautions:" or "Rules for writing ...:" paragraph introducing a list
    if (n.type === 'paragraph') {
      const t = textOf(n).trim()
      const k = t.length < 90 && /:$/.test(t) ? calloutKind(t) : null
      if (k && kids[i + 1]?.type === 'list') { kids[i + 1].data = { hProperties: { className: ['callout', `callout-${k}`] } }; i++ }
      continue
    }
    if (n.type === 'list' && kind) n.data = { hProperties: { className: ['callout', `callout-${kind}`] } }
  }
}

export default function remarkBlueprint() {
  return (tree) => {
    callouts(tree)
    walk(tree)
  }
}
