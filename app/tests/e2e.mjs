// Kiểm thử trên trình duyệt thật (Edge), dùng cổng và hồ sơ riêng nên không đụng dữ liệu học. Chạy: npm run e2e [tên ca…]
import { chromium } from 'playwright-core'
import { spawn } from 'node:child_process'
import { readdirSync } from 'node:fs'
import assert from 'node:assert/strict'
const PORT = process.env.E2E_PORT || 5191, U = `http://localhost:${PORT}`, only = process.argv.slice(2)
const srv = spawn(process.execPath, ['scripts/start.mjs', '--no-open'], { env: { ...process.env, EXAMOS_PORT: PORT }, stdio: 'inherit' })
for (let i = 0; i < 100; i++) { try { if ((await fetch(U)).ok) break } catch {} await new Promise(r => setTimeout(r, 200)) }
const b = await chromium.launch({ channel: 'msedge' }), cases = {}
for (const f of readdirSync('tests/e2e')) Object.assign(cases, (await import('./e2e/' + f)).default)
let bad = 0
// 3 ca một lúc để máy không quá tải
const queue = Object.entries(cases).filter(([n]) => !only.length || only.includes(n))
const run = async ([n, f]) => {
  const c = await b.newContext({ viewport: { width: 1366, height: 850 }, acceptDownloads: true }), p = await c.newPage(), errs = []
  p.setDefaultTimeout(12000); p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && errs.push(m.text()))
  const idb = (store) => p.evaluate(s => new Promise((ok, no) => { const r = indexedDB.open('examos'); r.onerror = no; r.onsuccess = () => { const q = r.result.transaction(s).objectStore(s).getAll(); q.onsuccess = () => { r.result.close(); ok(q.result) } } }), store)
  try { await f({ p, c, U, assert, idb }); assert.deepEqual(errs, [], 'lỗi console'); console.log('ĐẠT ', n) }
  catch (e) { bad++; console.log('HỎNG', n, '\n   ', String(e.message).slice(0, 900), errs.slice(0, 3)); await p.screenshot({ path: `tests/shots/loi-${n}.png` }).catch(() => {}) }
  await c.close()
}
await Promise.all([0, 1, 2].map(async () => { for (let x; (x = queue.shift());) await run(x) }))
await b.close(); srv.kill(); process.exit(bad ? 1 : 0)
