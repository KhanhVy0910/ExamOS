// Quét toàn bộ nội dung: công thức KaTeX lỗi, ảnh thiếu tệp, HTML lạ. Dùng đúng cấu hình của src/components/Md.tsx.
import { readFileSync, readdirSync, existsSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { unified } from 'unified'
import parse from 'remark-parse'
import gfm from 'remark-gfm'
import math from 'remark-math'
import katex from 'katex'
import { figure } from '../src/lib/figures.ts'
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..'), KB = join(ROOT, '.generated/kb'), P = unified().use(parse).use(gfm).use(math), bad = []
let n = 0, m = 0
const tex = (id, t, d) => { m++; try { katex.renderToString(t, { displayMode: d, strict: false, throwOnError: true }) } catch (e) { bad.push([id, 'công thức', t.slice(0, 90), e.message.slice(0, 80)]) } }
const image = (id, s) => { if (!s.startsWith('/kb-assets/') || !existsSync(join(ROOT, '../knowledge-base/assets', decodeURIComponent(s.slice(11))))) bad.push([id, 'ảnh', s]) }
function md(id, t) {
  if (!t) return; n++
  const walk = x => { if (x.type === 'math' || x.type === 'inlineMath') tex(id, x.value, x.type === 'math'); else if (x.type === 'image') image(id, x.url); else if (x.type === 'code' && figure.langs.includes(x.lang)) { try { const s = figure(x.lang, x.value); if (/NaN|undefined/.test(s) || !/^<svg[\s\S]*<\/svg>\s*$/.test(s)) bad.push([id, 'hình', x.lang]) } catch (e) { bad.push([id, 'hình', e.message]) } } else if (x.type === 'html') bad.push([id, 'html', x.value.slice(0, 80)]); x.children?.forEach(walk) }
  walk(P.parse(t))
}
for (const f of readdirSync(KB)) {
  const d = JSON.parse(readFileSync(join(KB, f), 'utf8'))
  if (f.startsWith('q-')) for (const q of d) { md(q.id, q.text); q.options.forEach(o => { md(q.id + '/' + o.key, o.text); if (o.img) image(q.id, o.img.src) }); for (const k of q.know || []) md(q.id + '/know', k.md); for (const x of [q.sol, q.why, q.answerText, q.srcWhy, q.note, ...q.alt, ...Object.values(q.whyNot)]) md(q.id + '/gt', x); q.imgs.forEach(i => image(q.id, i.src)); if (q.practice) for (const k of ['input_format', 'output_format', 'constraints']) md(q.id + '/' + k, q.practice[k]) }
  if (f.startsWith('s-')) { for (const l of d.lessons) { md(l.id, l.md); l.keyPoints.forEach(k => md(l.id + '/kp', k)) } for (const c of d.cards) { md(c.id, c.front); md(c.id, c.back) } for (const c of d.concepts) md(c.id, c.def); for (const c of d.formulas) { tex(c.id, c.latex, true); c.vars.forEach(v => md(c.id, v)); md(c.id, c.cond); md(c.id, c.ex) } }
}
console.log(`Đã quét ${n} đoạn, ${m} công thức. Vấn đề: ${bad.length}`)
const by = {}; for (const b of bad) (by[b[1]] ||= []).push(b)
for (const [k, L] of Object.entries(by)) { console.log(`\n## ${k}: ${L.length}`); for (const b of L.slice(0, process.argv.includes('--all') ? 1e9 : 25)) console.log(' ', b.join(' | ')) }
