import { seed } from '../seed.mjs'
const R = ['/', '/hoc', '/hoc/is', '/hoc/is/lesson-is-ch03', '/luyen?mon=ktpm', '/luyen?mon=ktpm&kieu=loc', '/thi?mon=is', '/thi/ket-qua/s1', '/on?mon=ce', '/on?mon=is&tab=cong-thuc', '/lich', '/tien-do', '/cai-dat']
const run = (w, h) => async ({ p, U, assert }) => {
  await p.setViewportSize({ width: w, height: h }); await p.goto(U + '/cai-dat'); await p.getByText('Mục tiêu').first().waitFor(); await seed(p); const bad = []
  for (const r of R) { await p.goto(U + r); await p.locator('h1').first().waitFor(); await p.waitForTimeout(250); const o = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth); if (o > 1) bad.push(`${r} tràn ${o}px`) }
  assert.deepEqual(bad, [])
}
export default { 'rong-1920': run(1920, 1080), 'rong-1280': run(1280, 720), 'rong-1024': run(1024, 768), 'rong-768': run(768, 900), 'rong-390': run(390, 800),
  // Tương phản chữ thường WCAG AA trên mọi trang, sáng và tối
  async 'tuong-phan'({ p, U, assert }) {
    await p.goto(U + '/cai-dat'); await p.getByText('Mục tiêu').first().waitFor(); await seed(p); const bad = new Set()
    await p.emulateMedia({ reducedMotion: 'reduce' })
    for (const t of ['light', 'dark']) { await p.evaluate(t => localStorage.setItem('examos-theme', t), t); for (const r of R) { await p.goto(U + r); await p.locator('h1').first().waitFor(); await p.waitForTimeout(450)
      for (const x of await p.evaluate(() => { const c = document.createElement('canvas').getContext('2d', { willReadFrequently: true }), px = L => { c.clearRect(0, 0, 1, 1); for (const s of L) { c.fillStyle = s; c.fillRect(0, 0, 1, 1) } return [...c.getImageData(0, 0, 1, 1).data] }, lum = a => a.slice(0, 3).map(v => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4).reduce((s, v, i) => s + v * [.2126, .7152, .0722][i], 0), out = []
        const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); for (let n; (n = w.nextNode());) { const e = n.parentElement; if (!n.data.trim() || e.closest('.sr-only,.katex,[disabled],:disabled,script,style,pre,.ghost,svg') || !e.checkVisibility({ opacityProperty: true })) continue; const B = []; for (let q = e; q; q = q.parentElement) B.unshift(getComputedStyle(q).backgroundColor); const b = px(B), f = px([...B, getComputedStyle(e).color]), [x, y] = [lum(b), lum(f)].sort((a, b) => b - a), k = (x + .05) / (y + .05), s = parseFloat(getComputedStyle(e).fontSize); if (k < (s >= 24 ? 3 : 4.5)) out.push(`${k.toFixed(2)} ${n.data.trim().slice(0, 24)} .${String(e.className).slice(0, 40)}`) } return out })) bad.add(`${t} ${r}: ${x}`) } }
    assert.equal([...bad].slice(0, 12).join('\n'), '')
  } }
