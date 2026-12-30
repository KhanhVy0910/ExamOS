import type { Answer, Attempt } from './db'
import type { Difficulty, Question } from './types'
import { shuffled } from './util'

export const isChoice = (q: Question) => q.options.length > 0
/** Câu máy chấm được: có phương án và có đáp án. */
export const isAuto = (q: Question) => isChoice(q) && q.answer.length > 0
/** Câu tự chấm: tự luận, trả lời ngắn, lập trình. Câu trắc nghiệm không có đáp án thì không tính điểm. */
export const isSelfGraded = (q: Question) => !isChoice(q) && (q.status !== 'not_provided')
export const isCounted = (q: Question) => isAuto(q) || isSelfGraded(q)
export const isEmpty = (a: Answer | undefined) => a == null || a.length === 0 || (typeof a === 'string' && !a.trim())
export const picksMany = (q: Question) => q.type === 'multi_select' && !q.any

/** 1 đúng, 0 sai, null là không chấm tự động được. Câu nhiều đáp án phải chọn đúng và đủ. */
export function grade(q: Question, a: Answer | undefined): number | null {
  if (!isAuto(q)) return null
  const s = Array.isArray(a) ? [...new Set(a)] : []
  if (!s.length) return 0
  if (q.any) return s.length === 1 && q.answer.includes(s[0]) ? 1 : 0
  return s.length === q.answer.length && s.every(k => q.answer.includes(k)) ? 1 : 0
}
const norm = (s: string) => s.toLowerCase().normalize('NFC').replace(/[$\\{}\s]/g, '').replace(/,(?=\d)/g, '.').replace(/[.;]+$/, '')
/** Trả lời ngắn trùng khớp đáp án: chỉ dùng để gợi ý khi tự chấm. */
export const looksSame = (q: Question, a: string) => !!q.answerText && !!a.trim() && [q.answerText, ...q.alt].some(x => norm(x) === norm(a) || norm(x.replace(/^[^=]{1,20}=/, '')) === norm(a))

export type ScoreSummary = { counted: number; points: number; score10: number | null; right: number; wrong: number; blank: number; pending: number; skipped: number }
export function summarize(qs: Question[], answers: Record<string, Answer>, scores: Record<string, number | null>): ScoreSummary {
  const r: ScoreSummary = { counted: 0, points: 0, score10: null, right: 0, wrong: 0, blank: 0, pending: 0, skipped: 0 }
  for (const q of qs) {
    if (!isCounted(q)) { r.skipped++; continue }
    const empty = isEmpty(answers[q.id])
    const s = isAuto(q) ? grade(q, answers[q.id]) : empty && scores[q.id] == null ? 0 : scores[q.id] ?? null
    if (s == null) { r.pending++; continue }
    r.counted++; r.points += s
    if (empty && s === 0) r.blank++; else if (s === 1) r.right++; else r.wrong++
  }
  if (r.counted) r.score10 = Math.round((r.points / r.counted) * 100) / 10
  return r
}

/** Độ khó: lấy từ dữ liệu nếu có, còn lại ước lượng từ ít nhất 2 lượt làm của người học. */
export function difficultyOf(q: Question, hist: Attempt[] | undefined): { level: Difficulty | null; estimated: boolean } {
  if (q.diff) return { level: q.diff, estimated: false }
  if (!hist || hist.length < 2) return { level: null, estimated: false }
  const r = hist.reduce((s, a) => s + a.score, 0) / hist.length
  return { level: r >= 0.8 ? 'Dễ' : r >= 0.45 ? 'Trung bình' : 'Khó', estimated: true }
}
export type Filter = { cids: string[]; topics: string[]; types: string[]; diffs: string[]; state: 'all' | 'new' | 'wrong' | 'marked'; pastOnly: boolean; sureOnly: boolean; text: string }
export const emptyFilter: Filter = { cids: [], topics: [], types: [], diffs: [], state: 'all', pastOnly: false, sureOnly: false, text: '' }
export const chapterKey = (q: Question) => q.cid ?? 'none'
const plain = (s: string) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd')
export function applyFilter(qs: Question[], f: Filter, hist: Map<string, Attempt[]>, marks: Set<string>) {
  const t = plain(f.text.trim())
  return qs.filter(q => {
    if (f.cids.length && !f.cids.includes(chapterKey(q))) return false
    if (f.topics.length && !f.topics.includes(q.topic || '')) return false
    if (f.types.length && !f.types.includes(q.type)) return false
    if (f.pastOnly && !q.past) return false
    if (f.sureOnly && !['verified_from_source', 'generated_key', 'test_cases_only'].includes(q.status)) return false
    const h = hist.get(q.id)
    if (f.diffs.length && !f.diffs.includes(difficultyOf(q, h).level || 'Chưa rõ')) return false
    if (f.state === 'new' && h?.length) return false
    if (f.state === 'wrong' && !(h?.length && h[h.length - 1].score < 1)) return false
    if (f.state === 'marked' && !marks.has(q.id)) return false
    return !t || plain(q.text + ' ' + q.options.map(o => o.text).join(' ') + ' ' + (q.practice?.title || '')).includes(t)
  })
}
/** Lượt luyện kế tiếp: câu chưa làm trước, rồi câu lần gần nhất chưa đúng, cuối cùng là câu đã đúng; trong mỗi nhóm câu từng ra thi đứng trước. n = 0 là lấy hết. */
export function pickNext(qs: Question[], hist: Map<string, Attempt[]>, n: number, rnd = Math.random) {
  const rank = (q: Question) => { const s = hist.get(q.id)?.at(-1)?.score; return (s == null ? 0 : s < 1 ? 2 : 4) + (q.past ? 0 : 1) }
  return shuffled(qs, rnd).sort((a, b) => rank(a) - rank(b)).slice(0, n || qs.length)
}
/** Trộn đề: chia đều theo tỉ lệ câu của từng chương, ưu tiên câu từng ra trong đề. */
export function mixExam(qs: Question[], n: number, rnd = Math.random) {
  const g = new Map<string, Question[]>()
  for (const q of qs) (g.get(chapterKey(q)) || g.set(chapterKey(q), []).get(chapterKey(q))!).push(q)
  const total = qs.length, want = Math.min(n, total), out: Question[] = [], rest: Question[] = []
  const quota = [...g.values()].map(L => ({ L: [...shuffled(L.filter(q => q.past), rnd), ...shuffled(L.filter(q => !q.past), rnd)], x: (L.length * want) / (total || 1) }))
  for (const { L, x } of quota) { const k = Math.floor(x); out.push(...L.slice(0, k)); rest.push(...L.slice(k, k + 1 + Math.ceil(want / 4))) }
  out.push(...shuffled(rest, rnd).slice(0, want - out.length))
  if (out.length < want) { const have = new Set(out.map(q => q.id)); out.push(...qs.filter(q => !have.has(q.id)).slice(0, want - out.length)) }
  return shuffled(out, rnd)
}
