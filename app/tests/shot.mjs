// Chụp màn hình nhanh: node tests/shot.mjs tên đường-dẫn [light|dark] [rộng] [cao]
import { chromium } from 'playwright-core'
import { seed } from './seed.mjs'
const b = await chromium.launch({ channel: 'msedge' }), jobs = process.argv.slice(2).map(a => a.split(','))
await Promise.all(jobs.map(async ([n, u, th = 'light', w = 1440, h = 900]) => {
  const c = await b.newContext({ viewport: { width: +w, height: +h }, colorScheme: th }), p = await c.newPage(); p.on('pageerror', e => console.log(n, 'LỖI', e.message)); p.on('console', m => m.type() === 'error' && console.log(n, m.text()))
  const U = 'http://localhost:' + (process.env.EXAMOS_PORT || 5190); if (process.env.SEED) { await p.goto(U + '/cai-dat'); await p.getByText('Mục tiêu').first().waitFor(); await seed(p) }
  await p.goto(U + u, { waitUntil: 'networkidle' }); await p.waitForTimeout(700); await p.screenshot({ path: `tests/shots/${n}.png`, fullPage: !!process.env.FULL })
})); await b.close()
