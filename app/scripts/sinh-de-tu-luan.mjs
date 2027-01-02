// Sinh "Đề thi tự luận FE – WAN & Parity": content/tieng-nhat/de-tu-luan.json + hình SVG.
// Chỉ dùng kiến thức ở mục 7-1 (WAN の形態) và 7-9 (水平垂直パリティ) của tài liệu. Chạy: node scripts/sinh-de-tu-luan.mjs
import { writeFileSync, mkdirSync, rmSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..'), DIR = 'tieng-nhat/de', IMG = join(ROOT, '../knowledge-base/assets', DIR)
const G = '#7ab317', GL = '#e4f2c4', INK = '#222', RED = '#d33'
const svg = (w, h, body) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" font-family="sans-serif" font-size="15" fill="${INK}"><defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="${G}"/></marker></defs><rect width="${w}" height="${h}" fill="#fff"/>${body}</svg>\n`
const text = (x, y, t, more = '') => `<text x="${x}" y="${y}" text-anchor="middle" ${more}>${t}</text>`
const rect = (x, y, w, h, fill = '#fff', stroke = INK, more = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="3" fill="${fill}" stroke="${stroke}" stroke-width="1.5" ${more}/>`
const line = (a, b, more = `stroke="${INK}" stroke-width="2"`) => `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" ${more}/>`
const pc = (x, y) => rect(x - 22, y - 18, 44, 32) + rect(x - 17, y - 13, 34, 22, GL, G) + line([x, y + 14], [x, y + 20]) + line([x - 13, y + 21], [x + 13, y + 21])
const site = ([x, y, name]) => rect(x - 52, y - 36, 104, 88, '#fff', '#999', 'stroke-dasharray="4 3"') + pc(x, y - 6) + text(x, y + 43, name, 'font-size="13"')
const along = (a, b, t, off = 0) => { const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy); return [a[0] + dx * t - dy / l * off, a[1] + dy * t + dx / l * off, dx / l, dy / l] }
const chunk = (a, b, t, label) => { const [x, y, ux, uy] = along(a, b, t, -15), [lx, ly] = along(a, b, t); return line([lx - ux * 20 - uy * -2, ly - uy * 20 + ux * -2], [lx + ux * 20 - uy * -2, ly + uy * 20 + ux * -2], `stroke="${G}" stroke-width="2.5" marker-end="url(#a)"`) + rect(x - 17, y - 10, 34, 20, GL, G) + text(x, y + 5, label, 'font-size="12"') }

// ---------- Hình WAN ----------
// 専用線: mỗi đường nối đúng hai địa điểm; dữ liệu là một khối liền đi trên đường riêng đó
function dedicatedSvg({ sites, links, flows }) {
  let s = links.map(([i, j]) => line(sites[i], sites[j])).join('')
  for (const [i, j] of flows) s += [.38, .62].map(t => chunk(sites[i], sites[j], t, 'データ')).join('')
  return svg(760, 440, s + sites.map(site).join(''))
}
// パケット交換: các địa điểm nối vào thiết bị trung gian, đường trục dùng chung, dữ liệu là các khối nhỏ ghi đích
function packetSvg({ sites, nodes, attach, trunks, flows }) {
  const P = i => typeof i === 'number' ? sites[i] : nodes[+i.slice(1)]
  const edges = [...attach.map((n, i) => [i, 'n' + n]), ...trunks.map(([a, b]) => ['n' + a, 'n' + b])]
  const route = (from, to) => { const q = [[from]], seen = new Set([from]); while (q.length) { const p = q.shift(), last = p.at(-1); if (last === to) return p; for (const [a, b] of edges) for (const [x, y] of [[a, b], [b, a]]) if (x === last && !seen.has(y)) { seen.add(y); q.push([...p, y]) } } throw new Error(`không có đường từ ${from} tới ${to}`) }
  const load = new Map()
  flows.forEach(([from, to], f) => {
    const p = route(from, to), dst = sites[to][3]
    p.slice(1).forEach((b, k) => { const key = p[k] + '>' + b, x = load.get(key) || { a: p[k], b, labels: [] }; x.labels.push(dst + (f + 1)); load.set(key, x) })
  })
  let s = edges.map(([a, b]) => line(P(a), P(b))).join('')
  for (const { a, b, labels } of load.values()) labels.forEach((l, k) => { s += chunk(P(a), P(b), .5 + (k - (labels.length - 1) / 2) * Math.min(.2, 40 / Math.hypot(P(b)[0] - P(a)[0], P(b)[1] - P(a)[1])), l) })
  s += nodes.map(([x, y]) => rect(x - 34, y - 20, 68, 40, '#eee') + [-18, -6, 6, 18].map(d => `<circle cx="${x + d}" cy="${y + 8}" r="2.5"/>`).join('') + [-22, -6, 10].map(d => rect(x + d, y - 13, 12, 12, GL, G)).join('')).join('')
  return svg(760, 440, s + sites.map(site).join(''))
}

// ---------- Kịch bản WAN: [x, y, tên trên hình, chữ cái đích] ----------
const L = 80, R = 680, M = 380
const D = (story, sites, links, flows) => ({ kind: 'd', story, sites, links, flows })
const P = (story, sites, nodes, attach, trunks, flows) => ({ kind: 'p', story, sites, nodes, attach, trunks, flows })
const WAN = [
  D('Trụ sở Tokyo gửi dữ liệu kế toán cuối ngày cho chi nhánh Osaka.', [[110, 210, '東京本社'], [650, 210, '大阪支店']], [[0, 1]], [[0, 1]]),
  P('Ba chi nhánh của một công ty gửi báo cáo bán hàng. Chi nhánh A và B cùng gửi về chi nhánh C.', [[L, 80, '支店A', 'A'], [L, 340, '支店B', 'B'], [R, 210, '支店C', 'C']], [[M, 210]], [0, 0, 0], [], [[0, 2], [1, 2]]),
  D('Trụ sở nối với hai chi nhánh. Chi nhánh Nagoya gửi số liệu tồn kho về trụ sở.', [[130, 220, '本社'], [640, 90, '名古屋支店'], [640, 340, '福岡支店']], [[0, 1], [0, 2]], [[1, 0]]),
  P('Bốn cửa hàng cùng hoạt động. Cửa hàng A gửi đơn hàng tới cửa hàng D, cùng lúc cửa hàng B gửi tới cửa hàng C.', [[L, 80, '店舗A', 'A'], [L, 340, '店舗B', 'B'], [R, 80, '店舗C', 'C'], [R, 340, '店舗D', 'D']], [[M, 210]], [0, 0, 0, 0], [], [[0, 3], [1, 2]]),
  D('Ba địa điểm trao đổi trực tiếp với nhau. Nhà máy gửi bản vẽ cho trung tâm nghiên cứu.', [[380, 70, '本社'], [120, 330, '工場'], [640, 330, '研究所']], [[0, 1], [0, 2], [1, 2]], [[1, 2]]),
  P('Hai khu vực được nối qua hai thiết bị trung gian. Máy ở A và B cùng gửi sang khu vực bên kia.', [[L, 80, '拠点A', 'A'], [L, 340, '拠点B', 'B'], [R, 80, '拠点C', 'C'], [R, 340, '拠点D', 'D']], [[260, 210], [500, 210]], [0, 0, 1, 1], [[0, 1]], [[0, 2], [1, 3]]),
  D('Trụ sở gửi bảng giá mới đồng thời cho hai trong ba chi nhánh.', [[110, 220, '本社'], [650, 70, '札幌支店'], [650, 220, '仙台支店'], [650, 370, '広島支店']], [[0, 1], [0, 2], [0, 3]], [[0, 1], [0, 3]]),
  P('Năm chi nhánh dùng chung mạng. Chi nhánh A, B, C cùng gửi dữ liệu tới chi nhánh E.', [[L, 70, '支店A', 'A'], [L, 220, '支店B', 'B'], [L, 370, '支店C', 'C'], [R, 100, '支店D', 'D'], [R, 320, '支店E', 'E']], [[M, 220]], [0, 0, 0, 0, 0], [], [[0, 4], [1, 4], [2, 4]]),
  D('Trung tâm dữ liệu sao lưu hằng đêm một lượng lớn dữ liệu sang trung tâm dự phòng.', [[110, 110, 'データ基地'], [650, 330, '予備基地']], [[0, 1]], [[0, 1]]),
  P('Dữ liệu đi qua ba thiết bị trung gian. Trụ sở gửi tới kho, cửa hàng cũng gửi tới kho.', [[L, 90, '本社', 'H'], [L, 350, '店舗', 'S'], [R, 220, '倉庫', 'W']], [[200, 220], [340, 220], [480, 220]], [0, 0, 2], [[0, 1], [1, 2]], [[0, 2], [1, 2]]),
  D('Các địa điểm được nối lần lượt thành một dãy. Kho gửi phiếu xuất hàng cho cửa hàng bên cạnh.', [[110, 220, '本社'], [380, 220, '倉庫'], [650, 220, '店舗']], [[0, 1], [1, 2]], [[1, 2]]),
  P('Ba thiết bị trung gian nối thành vòng. A gửi dữ liệu tới B, C cũng gửi tới B.', [[L, 80, '拠点A', 'A'], [R, 80, '拠点B', 'B'], [380, 380, '拠点C', 'C']], [[240, 160], [500, 160], [370, 270]], [0, 1, 2], [[0, 1], [1, 2], [0, 2]], [[0, 1], [2, 1]]),
  D('Hai cặp địa điểm làm việc độc lập: trụ sở với nhà máy, và chi nhánh với kho.', [[110, 100, '本社'], [650, 100, '工場'], [110, 330, '支店'], [650, 330, '倉庫']], [[0, 1], [2, 3]], [[0, 1], [2, 3]]),
  P('Văn phòng A gửi một tệp lớn tới văn phòng B trong lúc văn phòng C gửi thư tới văn phòng D.', [[L, 90, '事務所A', 'A'], [R, 90, '事務所B', 'B'], [L, 350, '事務所C', 'C'], [R, 350, '事務所D', 'D']], [[250, 220], [510, 220]], [0, 1, 0, 1], [[0, 1]], [[0, 1], [2, 3]]),
  D('Ngân hàng nối hội sở với chi nhánh để chuyển dữ liệu giao dịch hai chiều.', [[110, 220, '銀行本店'], [650, 220, '銀行支店']], [[0, 1]], [[0, 1], [1, 0]]),
  P('Sáu địa điểm dùng hai thiết bị trung gian. Ba địa điểm bên trái cùng gửi sang bên phải.', [[L, 60, '拠点A', 'A'], [L, 220, '拠点B', 'B'], [L, 380, '拠点C', 'C'], [R, 60, '拠点D', 'D'], [R, 220, '拠点E', 'E'], [R, 380, '拠点F', 'F']], [[250, 220], [510, 220]], [0, 0, 0, 1, 1, 1], [[0, 1]], [[0, 3], [1, 4], [2, 5]]),
  D('Trụ sở nằm giữa bốn chi nhánh. Chi nhánh phía đông gửi dữ liệu nhân sự về trụ sở.', [[380, 220, '本社'], [110, 70, '北支店'], [650, 70, '東支店'], [110, 370, '西支店'], [650, 370, '南支店']], [[0, 1], [0, 2], [0, 3], [0, 4]], [[2, 0]]),
  P('Trụ sở gửi cùng lúc dữ liệu tới hai chi nhánh khác nhau.', [[L, 220, '本社', 'H'], [R, 90, '支店A', 'A'], [R, 350, '支店B', 'B']], [[M, 220]], [0, 0, 0], [], [[0, 1], [0, 2]]),
  D('Bệnh viện chính gửi ảnh chụp dung lượng lớn cho phòng khám liên kết.', [[120, 340, '中央病院'], [640, 100, '診療所']], [[0, 1]], [[0, 1]]),
  P('Bốn trường học dùng chung mạng. Trường A gửi tới trường C, trường D gửi tới trường B.', [[L, 80, '学校A', 'A'], [R, 80, '学校B', 'B'], [R, 340, '学校C', 'C'], [L, 340, '学校D', 'D']], [[280, 210], [480, 210]], [0, 1, 1, 0], [[0, 1]], [[0, 2], [3, 1]]),
  D('Trụ sở, nhà máy và kho được nối từng đôi. Trụ sở gửi kế hoạch sản xuất cho nhà máy.', [[120, 90, '本社'], [640, 90, '工場'], [380, 350, '倉庫']], [[0, 1], [1, 2], [0, 2]], [[0, 1]]),
  P('Chi nhánh A và chi nhánh B ở cùng một phía, cùng gửi dữ liệu kế toán về trụ sở ở xa.', [[L, 80, '支店A', 'A'], [L, 340, '支店B', 'B'], [R, 220, '本社', 'H']], [[220, 220], [500, 220]], [0, 0, 1], [[0, 1]], [[0, 2], [1, 2]]),
  D('Hai trường đại học trao đổi dữ liệu thí nghiệm với một viện nghiên cứu.', [[110, 80, '大学A'], [110, 350, '大学B'], [640, 220, '研究所']], [[0, 2], [1, 2]], [[0, 2], [1, 2]]),
  P('Bốn thiết bị trung gian tạo thành mạng lưới. Địa điểm A gửi tới C, địa điểm B gửi tới D.', [[L, 60, '拠点A', 'A'], [L, 380, '拠点B', 'B'], [R, 380, '拠点C', 'C'], [R, 60, '拠点D', 'D']], [[230, 130], [230, 310], [530, 310], [530, 130]], [0, 1, 2, 3], [[0, 1], [1, 2], [2, 3], [3, 0]], [[0, 2], [1, 3]]),
  D('Công ty con gửi báo cáo tài chính cho công ty mẹ ở tỉnh khác.', [[650, 80, '親会社'], [120, 340, '子会社']], [[0, 1]], [[1, 0]]),
  P('Điểm bán hàng ở ba tỉnh gửi dữ liệu. A gửi tới trung tâm, trung tâm đồng thời gửi phản hồi cho B.', [[L, 90, '営業所A', 'A'], [L, 350, '営業所B', 'B'], [R, 220, 'センター', 'S']], [[M, 220]], [0, 0, 0], [], [[0, 2], [2, 1]]),
]

// ---------- Parity ----------
let seed = 20270102
const rnd = n => (seed = (seed * 48271) % 2147483647) % n
const sum = a => a.reduce((x, y) => x + y, 0)
/** Ma trận kèm hàng và cột parity. odd = parity lẻ; lúc đó số hàng và cột dữ liệu phải cùng chẵn/lẻ để ô góc nhất quán. */
export function withParity(data, odd) {
  const bit = a => (sum(a) + (odd ? 1 : 0)) % 2, rows = data.map(r => [...r, bit(r)])
  return [...rows, rows[0].map((_, j) => bit(rows.map(r => r[j])))]
}
/** Hàng và cột có số bit 1 sai quy ước. */
export const badLines = (g, odd) => { const bad = a => sum(a) % 2 !== (odd ? 1 : 0); return { rows: g.flatMap((r, i) => bad(r) ? [i] : []), cols: g[0].flatMap((_, j) => bad(g.map(r => r[j])) ? [j] : []) } }

const C = 30
function grid(g, x, y, head, mark = {}) {
  const m = g.length, n = g[0].length
  let s = head ? [...head].map((h, j) => rect(x + j * C, y - C, C, C, '#f4f4f4') + text(x + j * C + C / 2, y - 9, h)).join('') : ''
  g.forEach((row, i) => row.forEach((v, j) => { s += rect(x + j * C, y + i * C, C, C, i === m - 1 || j === n - 1 ? GL : '#fff') + text(x + j * C + C / 2, y + i * C + 20, v) }))
  if (mark.find) {
    const [r, c] = mark.find, dash = `fill="none" stroke="${RED}" stroke-width="2.5" stroke-dasharray="5 3"`
    s += `<rect x="${x - 2}" y="${y + r * C + 2}" width="${n * C + 4}" height="${C - 4}" ${dash}/><rect x="${x + c * C + 2}" y="${y - 2}" width="${C - 4}" height="${m * C + 4}" ${dash}/>`
    s += `<circle cx="${x + c * C + C / 2}" cy="${y + r * C + C / 2}" r="17" fill="none" stroke="${INK}" stroke-width="2.5"/>` + line([x + c * C + 27, y + r * C + 27], [x + c * C + 42, y + r * C + 42], `stroke="${INK}" stroke-width="4"`)
    s += text(x + n * C + 16, y + r * C + 21, '?', `fill="${RED}" font-size="20" font-weight="700"`) + text(x + c * C + C / 2, y + m * C + 22, '?', `fill="${RED}" font-size="20" font-weight="700"`)
  }
  if (mark.fix) {
    const [r, c, from, to] = mark.fix
    s += `<circle cx="${x + c * C + C / 2}" cy="${y + r * C + C / 2}" r="16" fill="none" stroke="${RED}" stroke-width="3"/>` + text(x + c * C + C / 2, y + m * C + 22, `${from} → ${to}`, `fill="${RED}" font-weight="700"`)
  }
  return s
}
function paritySvg({ ok, bad, err: [r, c], head }) {
  const w = ok[0].length * C, h = ok.length * C, W = w * 2 + 190, H = h * 2 + 210
  const x1 = 40, x2 = 40 + w + 110, y1 = 70, y2 = y1 + h + 100
  const label = (x, y, n) => text(x + w / 2, y - (head ? C : 0) - 12, n, 'font-size="18" font-weight="700"')
  const arrow = (a, b) => line(a, b, `stroke="${INK}" stroke-width="3" marker-end="url(#a)"`)
  let s = label(x1, y1, '(1)') + grid(ok, x1, y1, head) + label(x2, y1, '(2)') + grid(bad, x2, y1, head) + label(x1, y2, '(3)') + grid(bad, x1, y2, head, { find: [r, c] }) + label(x2, y2, '(4)') + grid(ok, x2, y2, head, { fix: [r, c, bad[r][c], ok[r][c]] })
  s += arrow([x1 + w + 25, y1 + h / 2], [x2 - 20, y1 + h / 2]) + `<path d="M${x1 + w + 55} ${y1 + h / 2 - 20}l5 12 13-5-5 13 12 5-13 4 3 12-11-7-9 9 1-13-12-2 11-7z" fill="${G}"/>`
  s += arrow([x1 + w + 45, y2 + h / 2], [x2 - 20, y2 + h / 2])
  s += `<path d="M${x2 + w / 2} ${y1 + h + 10}v18H${x1 + w / 2}v${y2 - y1 - h - 58 - (head ? C : 0)}" fill="none" stroke="${INK}" stroke-width="3" marker-end="url(#a)"/>`
  return svg(W, H, s)
}
// [số hàng dữ liệu, số cột dữ liệu, parity lẻ?, chữ cái đầu cột]
const SIZES = [[2, 2, 0], [3, 3, 0], [2, 4, 1], [3, 4, 0], [3, 3, 1], [4, 4, 0], [7, 5, 0, 'STUDY'], [2, 3, 0], [4, 2, 1], [3, 5, 1], [4, 5, 0], [5, 4, 0], [2, 2, 1], [4, 4, 1], [7, 4, 0, 'EXAM'], [3, 2, 0], [5, 5, 1], [2, 5, 0], [4, 3, 0], [5, 3, 1], [7, 4, 1, 'WXYZ'], [3, 6, 0], [6, 4, 0], [5, 5, 0], [4, 6, 1], [7, 3, 0, 'NET']]
  .map(([m, n, odd, head]) => (head && odd && m % 2 !== n % 2 ? [m, n + 1, odd, head + 'S'] : [m, n, odd, head]))
function parityCase([m, n, odd, head], no) {
  // Cột có chữ cái: bit là mã ASCII 7 bit của chữ đó, đọc từ trên xuống là bit cao trước
  const data = Array.from({ length: m }, (_, i) => Array.from({ length: n }, (_, j) => head ? (head.charCodeAt(j) >> (m - 1 - i)) & 1 : rnd(2)))
  const ok = withParity(data, odd), r = no === 0 ? 0 : rnd(m), c = no === 0 ? 0 : rnd(n), bad = ok.map(x => [...x])
  bad[r][c] ^= 1
  return { m, n, odd: !!odd, head, data, ok, bad, err: [r, c] }
}

// ---------- Đề và lời giải ----------
const table = rows => ['| Từ | Cách đọc | Nghĩa |', '|---|---|---|', ...rows.map(r => `| ${r.join(' | ')} |`)].join('\n')
const answer = (ja, vi, vocab, points) => [`### Đáp án mẫu (日本語)\n\n${ja}`, `### Bản dịch\n\n${vi}`, `### Từ vựng\n\n${table(vocab)}`, `### Ý chính cần có\n\n${points.map(p => '- ' + p).join('\n')}`].join('\n\n')

function wanQuestion(x, no) {
  const name = i => x.sites[i][2], flowsJa = x.flows.map(([a, b]) => `${name(a)}から${name(b)}へ`).join('、'), flowsVi = x.flows.map(([a, b]) => `${name(a)} → ${name(b)}`).join(', ')
  const d = x.kind === 'd', hint = d ? '' : ' Ký hiệu trên mỗi khối dữ liệu (chữ cái và số) cho biết nơi nhận và luồng gửi.'
  const text = `**WAN**\n\n${x.story}${hint}\n\n![Hình minh họa mô hình WAN](assets/${DIR}/wan-${no}.svg)\n\nDựa vào hình minh họa, hãy trình bày **bằng tiếng Nhật** các nội dung sau:\n\n- Tên của mô hình mạng WAN được minh họa.\n- Cách thức truyền dữ liệu trong mô hình mạng WAN này.\n- Ưu điểm của mô hình mạng WAN này.`
  const sol = d ? answer(
    `**① {名称:めいしょう}**：{専用線方式:せんようせんほうしき}\n\n**② データの{送:おく}り{方:かた}**：{接続:せつぞく}したい{拠点同士:きょてんどうし}を、{専用:せんよう}の{通信回線:つうしんかいせん}で１{対:たい}１で{接続:せつぞく}する。この{図:ず}では、${flowsJa}、その{回線:かいせん}を{使:つか}ってデータを{直接:ちょくせつ}{送:おく}る。\n\n**③ {利点:りてん}**：{回線:かいせん}を{独:ひと}り{占:じ}めできるので、セキュリティが{高:たか}く、{通信速度:つうしんそくど}が{安定:あんてい}する。{決:き}まった{相手先:あいてさき}と{大量:たいりょう}のデータを{交換:こうかん}する{場合:ばあい}に{適:てき}している。`,
    `① Tên: phương thức đường truyền riêng.\n\n② Cách truyền: các địa điểm cần kết nối được nối một-một bằng đường truyền riêng. Trong hình, dữ liệu đi trực tiếp ${flowsVi} trên đường đó.\n\n③ Ưu điểm: chiếm trọn đường truyền nên bảo mật cao, tốc độ ổn định; hợp với việc trao đổi lượng lớn dữ liệu với đối tác cố định.`,
    [['専用線方式', 'せんようせんほうしき', 'phương thức đường truyền riêng'], ['通信回線', 'つうしんかいせん', 'đường truyền thông tin'], ['接続', 'せつぞく', 'kết nối'], ['独り占め', 'ひとりじめ', 'chiếm riêng'], ['安定', 'あんてい', 'ổn định'], ['相手先', 'あいてさき', 'bên đối tác']],
    ['Gọi đúng tên 専用線方式', 'Nối 1 đối 1 bằng đường truyền riêng (専用の通信回線)', `Nêu đúng luồng dữ liệu: ${flowsVi}`, 'Chiếm riêng đường nên bảo mật cao', 'Tốc độ truyền ổn định (hoặc hợp truyền lượng lớn với đối tác cố định)'],
  ) : answer(
    `**① {名称:めいしょう}**：パケット{交換方式:こうかんほうしき}\n\n**② データの{送:おく}り{方:かた}**：データをパケットと{呼:よ}ばれる{小:ちい}さな{単位:たんい}に{分割:ぶんかつ}する。{交換機:こうかんき}はパケットを{蓄積:ちくせき}し、{宛先:あてさき}を{見:み}て{交換:こうかん}する。パケットは{共有回線:きょうゆうかいせん}を{経由:けいゆ}して{相手:あいて}に{送:おく}られる。この{図:ず}では、${flowsJa}{送:おく}っている。\n\n**③ {利点:りてん}**：{複数:ふくすう}の{端末:たんまつ}が{回線:かいせん}を{共有:きょうゆう}できるので、{効率的:こうりつてき}である。`,
    `① Tên: phương thức chuyển mạch gói.\n\n② Cách truyền: dữ liệu được chia thành các đơn vị nhỏ gọi là gói tin. Thiết bị chuyển mạch lưu tạm gói, xem địa chỉ đích rồi chuyển tiếp; gói đi tới bên nhận qua đường truyền dùng chung. Trong hình: ${flowsVi}.\n\n③ Ưu điểm: nhiều thiết bị cùng dùng chung đường truyền nên hiệu quả.`,
    [['パケット交換方式', 'パケットこうかんほうしき', 'phương thức chuyển mạch gói'], ['分割', 'ぶんかつ', 'chia nhỏ'], ['蓄積', 'ちくせき', 'lưu tạm, tích trữ'], ['宛先', 'あてさき', 'địa chỉ đích'], ['共有回線', 'きょうゆうかいせん', 'đường truyền dùng chung'], ['効率的', 'こうりつてき', 'hiệu quả']],
    ['Gọi đúng tên パケット交換方式', 'Chia dữ liệu thành gói (パケットに分割)', 'Lưu tạm, xem đích rồi chuyển tiếp qua đường dùng chung', `Nêu đúng luồng dữ liệu: ${flowsVi}`, 'Nhiều thiết bị dùng chung đường truyền', 'Vì vậy hiệu quả (効率的)'],
  )
  return { text, sol, svg: d ? dedicatedSvg(x) : packetSvg(x), file: `wan-${no}.svg` }
}

function parityQuestion(p, no) {
  const [r, c] = p.err, kindJa = p.odd ? '{奇数:きすう}' : '{偶数:ぐうすう}', wrongJa = p.odd ? '{偶数:ぐうすう}' : '{奇数:きすう}', kind = p.odd ? 'lẻ' : 'chẵn', wrong = p.odd ? 'chẵn' : 'lẻ'
  const ones = [sum(p.bad[r]), sum(p.bad.map(x => x[c]))], from = p.bad[r][c], to = p.ok[r][c]
  const note = p.head ? ` Mỗi cột là mã ${p.m} bit của một ký tự.` : ''
  const text = `**Parity**\n\nHình dưới đây minh họa cơ chế phát hiện và sửa lỗi bằng cách kết hợp kiểm tra tính chẵn lẻ theo chiều ngang và chiều dọc, dùng **parity ${kind}**.${note} Hình (1) là trạng thái dữ liệu ban đầu, hình (2) là dữ liệu sau khi xảy ra lỗi. Hàng và cột tô màu là các bit kiểm tra.\n\n![Bốn trạng thái (1)–(4)](assets/${DIR}/par-${no}.svg)\n\nHãy lần lượt giải thích hình (3) và hình (4) **bằng tiếng Nhật**, đề cập:\n\n- Vai trò của từng cơ chế.\n- Nguyên lý hoạt động và logic xử lý của từng cơ chế.`
  const sol = answer(
    `**{図:ず}(3)：{誤:あやま}りの{検出:けんしゅつ}**\n\n{水平:すいへい}パリティで{各行:かくぎょう}を、{垂直:すいちょく}パリティで{各列:かくれつ}を{調:しら}べる。${kindJa}パリティなので、「1」の{数:かず}は${kindJa}{個:こ}でなければならない。{上:うえ}から${r + 1}{行目:ぎょうめ}は「1」が${ones[0]}{個:こ}、{左:ひだり}から${c + 1}{列目:れつめ}は「1」が${ones[1]}{個:こ}で、${wrongJa}になっている。そのため、この{行:ぎょう}と{列:れつ}の{交点:こうてん}のビットが{誤:あやま}りだと{特定:とくてい}できる。\n\n**{図:ず}(4)：{誤:あやま}りの{訂正:ていせい}**\n\n{特定:とくてい}したビットを{反転:はんてん}して、「${from}」を「${to}」に{訂正:ていせい}する。{訂正後:ていせいご}は、すべての{行:ぎょう}と{列:れつ}で「1」の{数:かず}が${kindJa}{個:こ}になり、{元:もと}のデータに{戻:もど}る。`,
    `Hình (3), phát hiện lỗi: dùng parity ngang kiểm tra từng hàng, parity dọc kiểm tra từng cột. Vì là parity ${kind}, số bit 1 phải ${kind}. Hàng ${r + 1} (tính từ trên) có ${ones[0]} bit 1, cột ${c + 1} (tính từ trái) có ${ones[1]} bit 1, đều thành số ${wrong}. Vậy bit ở giao điểm hàng và cột này bị lỗi.\n\nHình (4), sửa lỗi: đảo bit đã xác định, đổi ${from} thành ${to}. Sau khi sửa, mọi hàng và cột đều có số bit 1 ${kind}, dữ liệu trở lại như ban đầu.`,
    [['水平パリティ', 'すいへいパリティ', 'parity ngang'], ['垂直パリティ', 'すいちょくパリティ', 'parity dọc'], [`${p.odd ? '奇数' : '偶数'}パリティ`, `${p.odd ? 'きすう' : 'ぐうすう'}パリティ`, `parity ${kind}`], ['検出', 'けんしゅつ', 'phát hiện'], ['交点', 'こうてん', 'giao điểm'], ['特定', 'とくてい', 'xác định'], ['反転', 'はんてん', 'đảo (bit)'], ['訂正', 'ていせい', 'sửa lỗi']],
    ['Vai trò: parity ngang kiểm tra hàng, parity dọc kiểm tra cột', `Nguyên lý: số bit 1 phải là số ${kind}`, `Chỉ ra hàng ${r + 1} và cột ${c + 1} sai quy ước`, 'Bit lỗi nằm ở giao điểm của hàng và cột đó', `Đảo bit ${from} → ${to} để khôi phục dữ liệu`],
  )
  return { text, sol, svg: paritySvg(p), file: `par-${no}.svg` }
}

export function generate() {
  return WAN.map((w, i) => { const no = String(i + 1).padStart(2, '0'), p = parityCase(SIZES[i], i); return { no, wan: w, parity: p, q: [wanQuestion(w, no), parityQuestion(p, no)] } })
}
if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const sets = generate()
  rmSync(IMG, { recursive: true, force: true }); mkdirSync(IMG, { recursive: true })
  for (const s of sets) for (const q of s.q) writeFileSync(join(IMG, q.file), q.svg)
  writeFileSync(join(ROOT, 'content/tieng-nhat/de-tu-luan.json'), JSON.stringify(sets.map(s => ({ no: s.no, questions: s.q.map(({ text, sol }) => ({ text, sol })) })), null, 1))
  console.log(`${sets.length} bộ đề, ${sets.length * 2} câu, ${sets.length * 2} hình`)
}
