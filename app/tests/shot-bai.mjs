// Chụp trọn bài học: node tests/shot-bai.mjs <môn>/<id bài>[:rộng[:dark]] …  → tests/shots/bai-N.png (máy chủ riêng ở cổng 5195)
import { chromium } from 'playwright-core'
import { spawn } from 'node:child_process'
const U = 'http://localhost:5195', srv = spawn(process.execPath, ['scripts/start.mjs', '--no-open'], { env: { ...process.env, EXAMOS_PORT: 5195 } })
for (let i = 0; i < 600; i++) { try { if ((await fetch(U)).ok) break } catch {} await new Promise(r => setTimeout(r, 200)) }
const b = await chromium.launch({ channel: 'msedge' })
await Promise.all(process.argv.slice(2).map(async (a, i) => {
  const [m, w = 900, th = 'light'] = a.split(':'), p = await (await b.newContext({ viewport: { width: +w, height: 1000 }, colorScheme: th })).newPage()
  try {
    await p.goto(`${U}/hoc/${m}`); await p.waitForSelector('.lesson h2'); await p.waitForTimeout(500); await p.waitForFunction(() => !document.querySelector('.lesson .skeleton'))
    const o = await p.evaluate(() => ({ tran: document.documentElement.scrollWidth - innerWidth, loiCongThuc: document.querySelectorAll('.lesson .katex-error').length, hinhCuon: [...document.querySelectorAll('.lesson .fig')].filter(e => e.scrollWidth > e.clientWidth + 1).length }))
    console.log(i, m, JSON.stringify(o)); await p.locator('.lesson').screenshot({ path: `tests/shots/bai-${i}.png` })
  } catch (e) { console.log(i, 'LỖI', e.message.slice(0, 300)) }
}))
await b.close(); srv.kill()
