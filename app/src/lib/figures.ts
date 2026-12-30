/** Hình vẽ từ khối mã trong Markdown: ```song (dạng sóng mã đường truyền) và ```mang (dãy ô, từng bước thuật toán). Trả về SVG dạng chuỗi, màu theo biến CSS nên tự đổi theo chế độ tối. */
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')

/** Mức tín hiệu ở nửa đầu và nửa sau của từng bit: 1 là +V, 0 là 0 V, -1 là −V. */
export function levels(name: string, bits: string): [number, number][] {
  const n = name.toLowerCase(), B = [...bits]
  if (n.includes('vi sai')) {
    let now = n.includes('trước cao') ? 1 : -1 // mức ngay trước bit đầu, mặc định là thấp
    return B.map(b => { const a = b === '0' ? -now : now; now = -a; return [a, -a] })
  }
  if (n.includes('manchester')) return B.map(b => b === '0' ? [1, -1] : [-1, 1])
  if (n.includes('ami')) { let s = -1; return B.map(b => { if (b === '0') return [0, 0]; s = -s; return [s, s] }) }
  if (n.includes('nrz-i')) { let s = -1; return B.map(b => { if (b === '1') s = -s; return [s, s] }) }
  if (n.includes('nrz')) return B.map(b => b === '1' ? [1, 1] : [-1, -1])
  throw new Error(`Không biết mã đường truyền "${name}"`)
}

export function wave(code: string): string {
  const L = code.trim().split('\n').map(x => x.trim()).filter(Boolean), bits = L[0].replace(/\D/g, ''), rows = L.slice(1)
  const x0 = 132, w = 46, h = 30, gap = 62, W = x0 + bits.length * w + 14, H = 34 + rows.length * gap
  let o = [...bits].map((b, i) => `<text class="b" x="${x0 + i * w + w / 2}" y="18" text-anchor="middle">${b}</text>`).join('')
  for (let i = 0; i <= bits.length; i++) o += `<line class="g" x1="${x0 + i * w}" x2="${x0 + i * w}" y1="26" y2="${H - 6}"/>`
  rows.forEach((name, r) => {
    const mid = 34 + r * gap + 24, y = (v: number) => mid - v * h / 2, lv = levels(name, bits).flat(); let d = ''
    lv.forEach((v, i) => { const x = x0 + i * w / 2; d += `${i ? 'V' : `M${x} `}${y(v)}H${x + w / 2}` })
    const words = name.split(' '), cut = words.length > 2 ? Math.min(2, words.length - 1) : words.length
    o += `<line class="z" x1="${x0}" x2="${x0 + bits.length * w}" y1="${mid}" y2="${mid}"/><path class="w" d="${d}"/>`
    ;[words.slice(0, cut).join(' '), words.slice(cut).join(' ')].filter(Boolean).forEach((t, i, a) => { o += `<text x="0" y="${mid + 5 + (i - (a.length - 1) / 2) * 17}">${esc(t)}</text>` })
  })
  return `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="Dạng sóng của chuỗi bit ${bits}">${o}</svg>`
}

/** Mỗi dòng "nhãn | ô ô ô" là một hàng; dòng không có | là chú thích. Tiền tố của ô: * đang xét, ! đã xong, ~ mờ, _ ô trống. */
export function cells(code: string): string {
  const L = code.replace(/\s+$/, '').split('\n').filter(x => x.trim()), rows = L.filter(x => x.includes('|')).map(x => { const i = x.indexOf('|'); return { label: x.slice(0, i).trim(), v: x.slice(i + 1).trim().split(/\s+/) } })
  const cw = Math.max(38, ...rows.flatMap(r => r.v).map(v => v.replace(/^[*!~]/, '').length * 9 + 16)), lw = Math.max(0, ...rows.map(r => r.label.length * 8.2)) + 14
  let y = 4, k = 0, o = '', W = 0
  for (const x of L) {
    if (!x.includes('|')) { o += `<text class="cap" x="0" y="${y + 17}">${esc(x.trim())}</text>`; W = Math.max(W, x.trim().length * 8); y += 27; continue }
    const { label, v } = rows[k++], idx = /^(chỉ số|i|j)$/.test(label), h = idx ? 22 : 36
    o += `<text class="${idx ? 'i' : ''}" x="0" y="${y + h / 2 + 5}">${esc(label)}</text>`
    v.forEach((c, i) => { const m = /^[*!~]/.test(c) && c.length > 1 ? c[0] : '', t = c === '_' ? '' : (m ? c.slice(1) : c).replace(/_/g, ' '), X = lw + i * cw; if (!idx) o += `<rect class="${{ '*': 'on', '!': 'ok', '~': 'dim' }[m] || 'c'}" x="${X}" y="${y}" width="${cw}" height="${h}"/>`; o += `<text class="${idx ? 'i' : m === '~' ? 'dim' : 'v'}" x="${X + cw / 2}" y="${y + h / 2 + 5}" text-anchor="middle">${esc(t)}</text>` })
    W = Math.max(W, lw + v.length * cw + 2); y += h + (idx ? 2 : 8)
  }
  return `<svg viewBox="0 0 ${W} ${y}" width="${W}" height="${y}" role="img" aria-label="${esc(L.filter(x => !x.includes('|')).join('. ') || 'Hình minh hoạ dãy ô')}">${o}</svg>`
}
export const figure = (lang: string, code: string) => lang === 'song' ? wave(code) : lang === 'mang' ? cells(code) : lang === 'svg' ? code : null
figure.langs = ['song', 'mang', 'svg']
