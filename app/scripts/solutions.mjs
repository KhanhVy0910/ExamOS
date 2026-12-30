// Lời giải viết lại của ExamOS (content/loi-giai/*.md) và kiến thức liên quan của từng câu.
import { readFileSync, readdirSync, existsSync, statSync } from 'node:fs'
import { join } from 'node:path'
/** Tệp gồm các mục "## <id câu>", dòng tùy chọn "@trang 1,2" (trang trong tài liệu gốc của câu) hoặc "@như <id câu>", còn lại là Markdown. */
export function readSolutions(dir) {
  const out = new Map(), err = []
  if (!existsSync(dir)) return { out, err, mtime: 0 }
  const files = readdirSync(dir).filter(f => f.endsWith('.md')).sort()
  for (const f of files) for (const part of readFileSync(join(dir, f), 'utf8').replace(/\r\n/g, '\n').split(/^(?=## q-)/m).filter(x => x.startsWith('## q-'))) {
    const nl = part.indexOf('\n'), id = part.slice(3, nl).trim(); let md = part.slice(nl + 1).trim(), pages = null
    const m = /^@trang ([\d, ]+)\n/.exec(md); if (m) { pages = m[1].split(',').map(Number); md = md.slice(m[0].length).trim() }
    if (out.has(id)) err.push(`${f}: lời giải trùng ${id}`); if (!md) err.push(`${f}: lời giải trống ${id}`)
    out.set(id, { md, pages })
  }
  // "@như <id>": bài giống hệt một bài đã giải thì dùng lại lời giải đó, phần viết sau dòng này được nối thêm ở cuối
  for (const [id, s] of out) { const m = /^@như (\S+)\n?/.exec(s.md); if (!m) continue; const src = out.get(m[1]); if (!src || src.md.startsWith('@như')) { err.push(`${id}: không có lời giải ${m[1]} để dùng lại`); continue } s.md = [src.md, s.md.slice(m[0].length).trim()].filter(Boolean).join('\n\n') }
  return { out, err, mtime: Math.max(statSync(dir).mtimeMs, ...files.map(f => statSync(join(dir, f)).mtimeMs)) }
}
/** Tách "1) … 2) …" hoặc "a) … b) …" viết liền thành từng đoạn. Chỉ tách khi đủ từ 2 ý đúng thứ tự, không đụng công thức, mã và bảng. */
export function splitSteps(t) {
  if (!t || /```|^\s*\|/m.test(t)) return t
  const keep = [], s = t.replace(/\$\$[\s\S]+?\$\$|\$[^$\n]+\$|`[^`\n]+`/g, m => `\u0001${keep.push(m) - 1}\u0002`)
  for (const seq of ['123456789', 'abcdefgh']) {
    let from = 0; const at = []
    for (const k of seq) { const m = new RegExp(`(^|[.;:,]\\s+|\\n\\s*)(${k}\\)\\s)`).exec(s.slice(from)); if (!m) continue; const i = from + m.index + m[1].length; at.push(i); from = i + 2 }
    if (at.length < 2) continue
    let o = s.slice(0, at[0]).trimEnd(); at.forEach((i, n) => { const x = s.slice(i, at[n + 1]).trim().replace(/;$/, ''); o += `${o ? '\n\n' : ''}**${x.slice(0, 2)}** ${x.slice(2).trim()}` })
    return o.replace(/\u0001(\d+)\u0002/g, (_, i) => keep[i])
  }
  return t
}
const norm = s => ' ' + (s || '').toLowerCase().normalize('NFC').replace(/[^\p{L}\p{N}+#]+/gu, ' ').trim() + ' '
/** Khái niệm có tên xuất hiện trong câu, công thức cùng trang bài giảng. Không suy đoán: không khớp thì bỏ qua. */
export function makeRelated(concepts, formulas) {
  const C = concepts.map(c => { const t = c.term, inside = [...t.matchAll(/\(([^)]+)\)/g)].map(m => m[1]), names = [t.replace(/\([^)]*\)/g, ''), ...inside].flatMap(x => x.split(/\s*[\/,;]\s*/)).map(norm).filter(x => x.trim().length >= 3); return { c, names } })
  const over = (a, b) => (a || []).some(x => (b || []).some(y => x.source_id === y.source_id && (x.pages || []).some(p => (y.pages || []).includes(p))))
  const near = (name, t) => { const w = norm(name).trim().split(' '); return w.some((x, i) => i + 1 < w.length && x.length + w[i + 1].length >= 5 && t.includes(` ${x} ${w[i + 1]} `)) }
  return q => {
    const ask = norm(q.question_text + ' ' + (q.practice?.title || '')), right = norm([].concat(q.correct_answer_text || '').join(' ') + ' ' + (q.explanation || '')), pages = (q.lecture_refs || []).reduce((n, r) => n + (r.pages || []).length, 0)
    const cs = C.map(({ c, names }) => { const len = n => n.trim().length, a = Math.max(0, ...names.filter(n => ask.includes(n)).map(len)), b = Math.max(0, ...names.filter(n => right.includes(n)).map(len)), s = Math.max(a * 1.2, b); return { c, s: s ? s + (c.chapter_id === q.chapter_id ? 8 : 0) + (over(c.source_refs, q.lecture_refs) ? 10 : 0) : 0 } }).filter(x => x.s >= 12).sort((a, b) => b.s - a.s).slice(0, 3).map(x => x.c.id)
    const fs = pages && pages <= 4 ? formulas.filter(f => f.chapter_id === q.chapter_id && over(f.source_refs, q.lecture_refs) && near(f.name, ask + right)).slice(0, 2).map(f => f.id) : []
    return { cs, fs }
  }
}

/** Sửa cách hiện đề mà không đụng dữ liệu nguồn: mỗi mục "## <id câu>", dòng tùy chọn "@ẩn tệp1, tệp2" bỏ hình lộ đáp án khỏi đề, phần còn lại (nếu có) thay cho chữ của đề. */
export function readFixes(file) {
  const out = new Map(), err = []
  for (const part of readFileSync(file, 'utf8').replace(/\r/g, '').split(/^(?=## q-)/m)) {
    const id = /^## (q-\S+)\n/.exec(part)?.[1]; if (!id) continue
    if (out.has(id)) err.push(`sửa đề trùng ${id}`)
    let t = part.slice(part.indexOf('\n') + 1).trim(); const m = /^@ẩn (.+)\n?/.exec(t); if (m) t = t.slice(m[0].length).trim()
    out.set(id, { hide: m ? m[1].split(',').map(x => x.trim()) : [], text: t || null })
  }
  return { out, err, mtime: statSync(file).mtimeMs }
}

/** Dòng "@mã 3.2" chèn mọi khối C++ của mục 3.2 trong bài gốc; "@mã 3.2: hàmA hàmB" chỉ lấy các hàm đó. Bỏ chú thích dẫn slide. */
export function insertCode(md, base) {
  return md.replace(/^@mã ([\d.]+?)(?:: (.+))?$/gm, (_, no, names) => {
    const sec = base.split(/^(?=#{2,3} )/m).find(x => x.startsWith(`### ${no} `) || x.startsWith(`### ${no}. `))
    const code = [...(sec || '').matchAll(/```cpp\n([\s\S]*?)```/g)].map(m => m[1].trim()).join('\n\n')
    if (!code) throw new Error(`Không thấy mã ở mục ${no}`)
    const part = names ? names.trim().split(/\s+/).map(n => {
      const L = code.split('\n'), i = L.findIndex(x => /^\S/.test(x) && !x.startsWith('//') && new RegExp(`\\b${n}\\b`).test(x) && /[({]/.test(x))
      if (i < 0) throw new Error(`Không thấy hàm ${n} ở mục ${no}`)
      let e = i; while (!/^\};?/.test(L[e]) && !(e === i && /\}\s*$/.test(L[e]))) e++
      return L.slice(i, e + 1).join('\n')
    }).join('\n\n') : code
    return '```cpp\n' + part.replace(/ *\/\/[^\n]*(?:[Ss]lide|\bW\d+\b)[^\n]*/g, '').replace(/\n{3,}/g, '\n\n') + '\n```'
  })
}

/** Phần bổ sung cho bài học: content/bai-hoc/<id bài>.md được nối vào cuối bài; dòng đầu "@thay" thì thay hẳn bài gốc. */
export function readLessons(dir) {
  const out = new Map(); let mtime = 0
  if (existsSync(dir)) for (const f of readdirSync(dir).filter(f => f.endsWith('.md'))) { mtime = Math.max(mtime, statSync(join(dir, f)).mtimeMs, statSync(dir).mtimeMs); out.set(f.slice(0, -3), readFileSync(join(dir, f), 'utf8').replace(/\r/g, '').trim()) }
  return { out, mtime }
}
const PAGES = / ?\((?:[\w-]+ )?(?:tr\.|trang) ?[\d][\d–\-, ]*\)/g
/** Bỏ dòng siêu dữ liệu và chú thích nội bộ của kho kiến thức, không giúp gì cho người học. */
export const tidy = md => md
  .replace(/^- \*\*(?:ID bài học|Nguồn|Phương pháp trích xuất|Câu hỏi tự luận liên quan)\*\*:[^\n]*\n/gm, '')
  .replace(/ ?\(Claude (?:tính|bổ sung)\)/g, '').replace(/, (?:tr\.|trang) ?\d[\d–-]*(?=\))/g, '').replace(/ — xem câu \d+ `[^`]+`!?/g, '')
/** Bỏ số trang chen giữa câu cho dễ đọc, gom số trang theo mục về bảng tra ở cuối bài. */
export function composeLesson(base, extra) {
  if (extra?.startsWith('@thay')) return insertCode(extra.slice(5).trim(), base) + '\n'
  const idx = [...base.matchAll(/^## (.+?) \(tr\. ([\d–\-, ]+)\)\s*$/gm)].map(m => `| ${m[1].replace(/^\d+\. /, '')} | ${m[2]} |`)
  const body = tidy(base).replace(PAGES, '').replace(/^## Lưu ý khi làm bài \([^)]*\)/m, '## Lưu ý khi làm bài\n\n*Ghi chú bổ sung, không lấy từ bài giảng.*\n').trim()
  return body + (extra ? '\n\n' + extra : '') + (idx.length ? '\n\n## Tra trong bài giảng\n\n| Mục | Trang |\n|---|---|\n' + idx.join('\n') : '') + '\n'
}
