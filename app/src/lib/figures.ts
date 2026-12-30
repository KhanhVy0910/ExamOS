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
/** Biểu đồ use case. "hệ thống | tên", "trái | tác nhân; …", "phải | …", mỗi dòng "cột | uc; uc" là một cột; các dòng còn lại là quan hệ: "A -- B", "A include B", "A extend B", "A kế thừa B". Ô "_" để trống một chỗ. */
export function usecase(code: string): string {
  const L = code.trim().split('\n').map(x => x.trim()).filter(Boolean), get = (k: string) => L.filter(x => x.startsWith(k + ' |')).map(x => x.slice(k.length + 2).split(';').map(y => y.trim()))
  const cols = get('cột'), left = get('trái')[0] || [], right = get('phải')[0] || [], sys = get('hệ thống')[0]?.[0] || '', rx = 72, ry = 25, cg = 206, ax = 104
  const n = Math.max(...cols.map(c => c.length), Math.ceil(left.length * 1.35), Math.ceil(right.length * 1.35)), H = 46 + n * 72, bx = left.length ? ax + 18 : 4, bw = cols.length * cg, W = bx + bw + (right.length ? ax + 18 : 4)
  const P = new Map<string, { x: number; y: number; a?: boolean }>(), put = (v: string[], x: number, a?: boolean) => v.forEach((t, i) => { if (t !== '_') P.set(t, { x, y: 38 + (H - 46) * (i + .5) / v.length, a }) })
  put(left, ax / 2, true); put(right, W - ax / 2, true); cols.forEach((c, i) => put(c, bx + cg * (i + .5)))
  const wrap = (t: string, m: number) => t.split(' ').reduce<string[]>((r, w) => { const l = r.at(-1); if (l !== undefined && (l + ' ' + w).length <= m) r[r.length - 1] = l + ' ' + w; else r.push(w); return r }, [])
  const label = (t: string, x: number, y: number, m: number, mid = true) => wrap(t, m).map((w, i, r) => `<text x="${x}" y="${y + 5 + (mid ? i - (r.length - 1) / 2 : i) * 16}" text-anchor="middle"${mid ? '' : ' class="halo"'}>${esc(w)}</text>`).join('')
  const edge = (p: { x: number; y: number; a?: boolean }, q: { x: number; y: number }) => { const dx = q.x - p.x, dy = q.y - p.y, k = p.a ? 1 / Math.max(Math.abs(dx) / 22, Math.abs(dy) / 34) : 1 / Math.hypot(dx / rx, dy / ry); return [p.x + dx * k, p.y + dy * k] }
  let e = ''
  for (const x of L) {
    if (x.includes(' |')) continue
    const m = /^(.+?) (--|include|extend|kế thừa) (.+)$/.exec(x), p = m && P.get(m[1]), q = m && P.get(m[3])
    if (!m || !p || !q) throw new Error(`Biểu đồ use case: không hiểu dòng "${x}"`)
    const [x1, y1] = edge(p, q), [x2, y2] = edge(q, p), d = Math.hypot(x2 - x1, y2 - y1), u = (x2 - x1) / d, v = (y2 - y1) / d, f = (a: number) => a.toFixed(1)
    if (m[2] === '--') e += `<path class="l" d="M${f(x1)} ${f(y1)}L${f(x2)} ${f(y2)}"/>`
    else if (m[2] === 'kế thừa') e += `<path class="l" d="M${f(x1)} ${f(y1)}L${f(x2 - u * 13)} ${f(y2 - v * 13)}"/><polygon class="c" points="${f(x2)},${f(y2)} ${f(x2 - u * 13 + v * 7)},${f(y2 - v * 13 - u * 7)} ${f(x2 - u * 13 - v * 7)},${f(y2 - v * 13 + u * 7)}"/>`
    else { const up = Math.abs(u) < .3; e += `<path class="l" stroke-dasharray="5 4" d="M${f(x1)} ${f(y1)}L${f(x2)} ${f(y2)}"/><path class="l" d="M${f(x2 - u * 10 + v * 5)} ${f(y2 - v * 10 - u * 5)}L${f(x2)} ${f(y2)}L${f(x2 - u * 10 - v * 5)} ${f(y2 - v * 10 + u * 5)}"/><text class="i" x="${f((x1 + x2) / 2 + (up ? 6 : 0))}" y="${f((y1 + y2) / 2 + (up ? 4 : -7))}" text-anchor="${up ? 'start' : 'middle'}">«${m[2]}»</text>` }
  }
  let o = `<rect class="dim" x="${bx}" y="4" width="${bw}" height="${H - 8}" rx="6"/><text class="cap" x="${bx + bw / 2}" y="24" text-anchor="middle">${esc(sys)}</text>` + e
  for (const [t, p] of P) o += p.a ? `<circle class="c" cx="${p.x}" cy="${p.y - 25}" r="7"/><path class="l" d="M${p.x} ${p.y - 18}V${p.y}M${p.x - 13} ${p.y - 11}H${p.x + 13}M${p.x - 10} ${p.y + 14}L${p.x} ${p.y}L${p.x + 10} ${p.y + 14}"/>` + label(t, p.x, p.y + 26, 13, false) : `<ellipse class="c" cx="${p.x}" cy="${p.y}" rx="${rx}" ry="${ry}"/>` + label(t, p.x, p.y, 15)
  return `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="Biểu đồ use case ${esc(sys)}">${o}</svg>`
}
export const figure = (lang: string, code: string) => lang === 'song' ? wave(code) : lang === 'mang' ? cells(code) : lang === 'uc' ? usecase(code) : lang === 'svg' ? code : null
figure.langs = ['song', 'mang', 'uc', 'svg']
