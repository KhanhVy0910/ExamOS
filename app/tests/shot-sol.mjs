// Chụp phần lời giải: node tests/shot-sol.mjs <môn>:<đoạn chữ trong đề>[:rộng[:dark]] …, CAO=7000 để chụp câu dài (máy chủ riêng ở cổng 5193)
import { chromium } from 'playwright-core'
import { spawn } from 'node:child_process'
const U = 'http://localhost:5193', srv = spawn(process.execPath, ['scripts/start.mjs', '--no-open'], { env: { ...process.env, EXAMOS_PORT: 5193 } })
for (let i = 0; i < 600; i++) { try { if ((await fetch(U)).ok) break } catch {} await new Promise(r => setTimeout(r, 200)) }
const b = await chromium.launch({ channel: 'msedge' })
await Promise.all(process.argv.slice(2).map(async (a, i) => {
  const [m, t, w = 1100, th = 'light'] = a.split(':'), p = await (await b.newContext({ viewport: { width: +w, height: +(process.env.CAO || 2600) }, colorScheme: th })).newPage(); p.setDefaultTimeout(15000)
  try { await p.goto(`${U}/luyen?mon=${m}&kieu=loc`); await p.getByPlaceholder(/Tìm/).first().fill(t); await p.waitForTimeout(700); await p.locator('main .divide-y > button').first().click(); await p.getByRole('dialog').getByRole('button', { name: 'Xem đáp án' }).click(); await p.waitForTimeout(500); const t0 = Date.now(); await p.waitForFunction(() => !document.querySelector('[role=dialog] .skeleton')); const cho = Date.now() - t0; const o = await p.evaluate(() => { const d = document.querySelector('[role=dialog]'); return [d.scrollWidth, d.clientWidth] }); console.log(i, 'rộng', o + '', 'chờ sơ đồ', cho, 'ms'); await p.getByRole('dialog').screenshot({ path: `tests/shots/sol-${i}.png` }) }
  catch (e) { console.log(i, 'LỖI', e.message.slice(0, 300)); await p.screenshot({ path: `tests/shots/sol-${i}.png` }) }
}))
await b.close(); srv.kill()
