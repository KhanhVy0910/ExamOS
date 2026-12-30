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
  if (n.includes('giả tam phân')) { let s = -1; return B.map(b => { if (b === '1') return [0, 0]; s = -s; return [s, s] }) }
  if (n.includes('mlt-3')) { let k = 0; return B.map(b => { if (b === '1') k = (k + 1) % 4; const v = [0, 1, 0, -1][k]; return [v, v] }) }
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
/** Tính biểu thức một biến, chỉ nhận số, x, pi, e, + - * / ^ ( ) và vài hàm; không dùng eval. */
const FN: Record<string, (v: number) => number> = { sin: Math.sin, cos: Math.cos, exp: Math.exp, sqrt: Math.sqrt, abs: Math.abs, log: Math.log10, ln: Math.log, sign: Math.sign, sinc: v => v ? Math.sin(Math.PI * v) / (Math.PI * v) : 1, erfc: v => { const z = Math.abs(v), t = 1 / (1 + z / 2), r = t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (.37409196 + t * (.09678418 + t * (-.18628806 + t * (.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-.82215223 + t * .17087277))))))))); return v < 0 ? 2 - r : r } }
export function expr(src: string): (x: number) => number {
  const T = src.match(/\d+\.?\d*|[a-z]+|[-+*/^()]/g) || []; let i = 0
  if (T.join('') !== src.replace(/\s/g, '')) throw new Error(`Biểu thức có ký tự lạ: ${src}`)
  type F = (x: number) => number
  const sum = (): F => { let a = mul(); while (T[i] === '+' || T[i] === '-') { const o = T[i++], l = a, r = mul(); a = o === '+' ? x => l(x) + r(x) : x => l(x) - r(x) } return a }
  const mul = (): F => { let a = neg(); while (T[i] === '*' || T[i] === '/') { const o = T[i++], l = a, r = neg(); a = o === '*' ? x => l(x) * r(x) : x => l(x) / r(x) } return a }
  const neg = (): F => { if (T[i] === '-') { i++; const a = neg(); return x => -a(x) } return pow() }
  const pow = (): F => { const a = atom(); if (T[i] === '^') { i++; const b = neg(); return x => a(x) ** b(x) } return a }
  const atom = (): F => {
    const t = T[i++]
    if (t === '(') { const a = sum(); if (T[i++] !== ')') throw new Error(`Thiếu ngoặc đóng: ${src}`); return a }
    if (t === 'x') return x => x
    if (t === 'pi') return () => Math.PI
    if (t === 'e') return () => Math.E
    if (t && FN[t]) { const f = FN[t], a = atom(); return x => f(a(x)) }
    if (t && /^\d/.test(t)) return () => +t
    throw new Error(`Không hiểu "${t}" trong ${src}`)
  }
  const f = sum(); if (i < T.length) throw new Error(`Thừa "${T[i]}" trong ${src}`)
  return f
}
/** Đồ thị trên hệ trục. Mỗi dòng "lệnh | tham số"; dòng --- mở hệ trục mới ở bên dưới.
 *  x | từ đến | tên trục · y | từ đến | tên trục · cỡ | rộng cao · vạch x | 1=T 2=2T · vạch y | 1=A · lưới · tên | chú thích
 *  đường, đứt, đỏ | x,y x,y … · hàm, hàm đứt, hàm đỏ | từ đến | biểu thức theo x · vùng | x,y … · điểm, điểm đỏ | x,y nhãn; … · chữ | x,y nội dung; … · xung | x,cao … · tròn | x,y,r */
export function plot(code: string): string {
  const N = (s: string) => s.trim().split(/\s+/).map(Number), P = (s: string) => s.trim().split(/\s+/).map(q => q.split(',').map(Number)), parts = code.trim().split(/^---$/m); let top = 0, o = '', W = 0
  for (const part of parts) {
    const L = part.split('\n').map(l => l.trim()).filter(Boolean).map(l => l.split('|').map(q => q.trim())), one = (k: string) => L.find(l => l[0] === k), [w, h] = N(one('cỡ')?.[1] || '600 170')
    const X = N(one('x')?.[1] || '0 1'), Y = N(one('y')?.[1] || '0 1'), yT = one('vạch y')?.[1], l0 = 52, r0 = 34, t0 = 26 + (one('tên') ? 22 : 0), b0 = 26, px = (v: number) => +(l0 + (v - X[0]) / (X[1] - X[0]) * (w - l0 - r0)).toFixed(1), py = (v: number) => +(top + t0 + (Y[1] - v) / (Y[1] - Y[0]) * (h - 26 - b0)).toFixed(1)
    const H = h + t0 - 26, ax = Math.min(Math.max(0, X[0]), X[1]), ay = Math.min(Math.max(0, Y[0]), Y[1]), pts = (q: number[][]) => q.map(([a, b]) => { if (!isFinite(a) || !isFinite(b)) throw new Error('Đồ thị có tọa độ không phải số'); return `${px(a)},${py(b)}` }).join(' ')
    const ticks = (s?: string) => (s || '').split(/\s+/).filter(Boolean).map(q => { const [v, t = v] = q.split('='); return { v: +v, t: t.replace(/_/g, ' ') } }), xs = ticks(one('vạch x')?.[1]), ys = ticks(yT)
    let g = '', d = '', z = ''
    if (one('tên')) g += `<text class="cap" x="0" y="${top + 16}">${esc(one('tên')![1])}</text>`
    if (one('lưới')) { for (const q of xs) g += `<line class="g" x1="${px(q.v)}" x2="${px(q.v)}" y1="${py(Y[0])}" y2="${py(Y[1])}"/>`; for (const q of ys) g += `<line class="g" y1="${py(q.v)}" y2="${py(q.v)}" x1="${px(X[0])}" x2="${px(X[1])}"/>` }
    for (const [k, a = '', b = ''] of L) {
      const cls = k.endsWith('đứt') ? '"l" stroke-dasharray="5 4"' : k.endsWith('đỏ') ? '"lr"' : '"lm"'
      if (['đường', 'đứt', 'đỏ'].includes(k)) d += `<polyline class=${cls} points="${pts(P(a))}"/>`
      else if (['hàm', 'hàm đứt', 'hàm đỏ'].includes(k)) { const [u, v] = N(a), f = expr(b), n = Math.max(40, Math.round((v - u) / (X[1] - X[0]) * 320)); d += `<polyline class=${cls} points="${pts(Array.from({ length: n + 1 }, (_, i) => { const x = u + (v - u) * i / n; return [x, Math.min(Y[1], Math.max(Y[0], f(x)))] }))}"/>` }
      else if (k === 'vùng') g += `<polygon class="area" points="${pts(P(a))}"/>`
      else if (k === 'tròn') { const [cx, cy, r] = a.split(',').map(Number); d += `<ellipse class="l" stroke-dasharray="3 4" cx="${px(cx)}" cy="${py(cy)}" rx="${px(cx + r) - px(cx)}" ry="${py(cy) - py(cy + r)}"/>` }
      else if (k === 'xung') for (const [u, v] of P(a)) { const s = v < 0 ? -1 : 1; d += `<path class="lm" d="M${px(u)} ${py(0)}V${py(v)}M${px(u) - 5} ${py(v) + 8 * s}L${px(u)} ${py(v)}L${px(u) + 5} ${py(v) + 8 * s}"/>` }
      else if (k === 'điểm' || k === 'điểm đỏ' || k === 'chữ') for (const q of a.split(';').map(q => q.trim()).filter(Boolean)) { const m = /^(-?[\d.]+),(-?[\d.]+)\s*(.*)$/.exec(q); if (!m) throw new Error(`Đồ thị: không hiểu "${q}"`); const u = px(+m[1]), v = py(+m[2]); if (k !== 'chữ') z += `<circle class="${k === 'điểm' ? 'pt' : 'ptr'}" cx="${u}" cy="${v}" r="5"/>`; if (m[3]) z += `<text class="halo" x="${k === 'chữ' ? u : u + 9}" y="${k === 'chữ' ? v + 5 : v - 9}"${k === 'chữ' ? ' text-anchor="middle"' : ''}>${esc(m[3])}</text>` }
      else if (!['x', 'y', 'cỡ', 'vạch x', 'vạch y', 'lưới', 'tên'].includes(k)) throw new Error(`Đồ thị: không có lệnh "${k}"`)
    }
    const x2 = px(X[1]) + 14, y2 = py(Y[1]) - 12
    g += `<path class="l" d="M${px(X[0])} ${py(ay)}H${x2}M${x2 - 7} ${py(ay) - 4}L${x2} ${py(ay)}L${x2 - 7} ${py(ay) + 4}M${px(ax)} ${py(Y[0])}V${y2}M${px(ax) - 4} ${y2 + 7}L${px(ax)} ${y2}L${px(ax) + 4} ${y2 + 7}"/><text x="${x2 + 2}" y="${py(ay) + 18}" text-anchor="end">${esc(one('x')?.[2] || '')}</text><text x="${px(ax) + 9}" y="${y2 + 6}">${esc(one('y')?.[2] || '')}</text>`
    const nx = one('x')?.[2] || '' // tên trục dài thì nhường chỗ: bỏ nhãn vạch nằm dưới nó
    for (const q of xs) z += `<path class="l" d="M${px(q.v)} ${py(ay) - 3}V${py(ay) + 3}"/>` + (nx.length > 2 && px(q.v) + 8 > x2 - nx.length * 7.6 ? '' : `<text class="i halo" x="${px(q.v)}" y="${py(ay) + 17}" text-anchor="middle">${esc(q.t)}</text>`)
    for (const q of ys) z += `<path class="l" d="M${px(ax) - 3} ${py(q.v)}H${px(ax) + 3}"/><text class="i halo" x="${px(ax) - 7}" y="${py(q.v) + 4}" text-anchor="end">${esc(q.t)}</text>`
    o += g + d + z; top += H + 6; W = Math.max(W, w)
  }
  return `<svg viewBox="0 0 ${W} ${top}" width="${W}" height="${top}" role="img" aria-label="Đồ thị">${o}</svg>`
}
export const figure = (lang: string, code: string) => lang === 'song' ? wave(code) : lang === 'mang' ? cells(code) : lang === 'uc' ? usecase(code) : lang === 'dothi' ? plot(code) : lang === 'svg' ? code : null
figure.langs = ['song', 'mang', 'uc', 'dothi', 'svg']
