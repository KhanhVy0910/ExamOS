// Chụp màn hình nhanh: node tests/shot.mjs tên đường-dẫn [light|dark] [rộng] [cao]
import { chromium } from 'playwright-core'
const b = await chromium.launch({ channel: 'msedge' }), jobs = process.argv.slice(2).map(a => a.split(','))
await Promise.all(jobs.map(async ([n, u, th = 'light', w = 1440, h = 900]) => {
  const c = await b.newContext({ viewport: { width: +w, height: +h }, colorScheme: th }), p = await c.newPage(); p.on('pageerror', e => console.log(n, 'LỖI', e.message)); p.on('console', m => m.type() === 'error' && console.log(n, m.text()))
  await p.goto('http://localhost:' + (process.env.EXAMOS_PORT || 5190) + u, { waitUntil: 'networkidle' }); await p.waitForTimeout(700); await p.screenshot({ path: `tests/shots/${n}.png` })
})); await b.close()
