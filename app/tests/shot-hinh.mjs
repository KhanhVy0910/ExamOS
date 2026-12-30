// Ghép mọi khối hình dothi/mang/song của các tệp Markdown thành một tờ để soát: node tests/shot-hinh.mjs <tệp ra.png> <tệp.md[#mã câu]> …
import { chromium } from 'playwright-core'
import { readFileSync } from 'node:fs'
import { figure } from '../src/lib/figures.ts'
const [out, ...files] = process.argv.slice(2), css = readFileSync('src/index.css', 'utf8').replace(/@import[^;]+;/g, '')
let h = ''
for (const f of files) for (const s of readFileSync(f.split('#')[0], 'utf8').split(/^(?=## )/m)) for (const m of s.matchAll(/^```(dothi|mang|song)\n([\s\S]*?)^```/gm)) if (!f.includes('#') || s.startsWith('## ' + f.split('#')[1])) h += `<div style="break-inside:avoid;border-bottom:1px solid #ccc;padding:6px"><b>${s.split('\n')[0].slice(3)}</b><div class="fig figure">${figure(m[1], m[2])}</div></div>`
const b = await chromium.launch({ channel: 'msedge' }), p = await b.newPage({ viewport: { width: 2700, height: 1000 } })
await p.setContent(`<style>${css}</style><body style="columns:4;background:#fff;font:14px sans-serif">${h}</body>`); await p.screenshot({ path: out, fullPage: true }); await b.close()
