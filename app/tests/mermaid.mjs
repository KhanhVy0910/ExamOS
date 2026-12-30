// Vẽ thử mọi khối mermaid trong content/ bằng trình duyệt thật: node tests/mermaid.mjs
import { chromium } from 'playwright-core'
import { readFileSync, readdirSync } from 'node:fs'
const D = readdirSync('content', { recursive: true }).filter(f => f.endsWith('.md')), B = []
for (const f of D) { let id = f; for (const p of readFileSync('content/' + f, 'utf8').replace(/\r/g, '').split(/^(?=## )/m)) { id = /^## (\S+)/.exec(p)?.[1] || id; for (const m of p.matchAll(/```mermaid\n([\s\S]*?)```/g)) B.push([f + ' ' + id, m[1]]) } }
const b = await chromium.launch({ channel: 'msedge' }), p = await b.newPage()
await p.setContent('<body></body>'); await p.addScriptTag({ path: 'node_modules/mermaid/dist/mermaid.min.js' })
const bad = await p.evaluate(async B => { mermaid.initialize({ startOnLoad: false, securityLevel: 'strict' }); const r = []; let i = 0; for (const [n, c] of B) try { await mermaid.render('x' + i++, c) } catch (e) { r.push(n + ': ' + String(e.message).slice(0, 160)) } return r }, B)
await b.close(); console.log(`${B.length} sơ đồ mermaid, hỏng ${bad.length}`); bad.forEach(x => console.log('  ' + x)); process.exit(bad.length ? 1 : 0)
