// Gợi ý việc nên học. Chỉ đề xuất, không tự xếp giờ: người học tự kéo vào lịch.
import { daysBetween, type Attempt, type LessonProgress } from './db'
import type { Chapter, Core } from './types'
export type UpcomingExam = { id: string; name: string; sid: string | null; type: string; date: string; time: string | null }
export type ChapterStat = { n: number; points: number; acc: number | null; mastery: number }
export type Suggestion = { id: string; sid: string; cid: string; title: string; kind: 'lesson' | 'practice' | 'review'; reason: string; minutes: number; to: string; days: number; score: number }
/** Mức nắm chương 0–1: tỉ lệ đúng lần gần nhất, nhân với độ phủ (đủ 15 câu, hoặc hết câu của chương). */
export function chapterStats(chapters: Chapter[], hist: Map<string, Attempt[]>) {
  const m = new Map<string, ChapterStat>(chapters.map(c => [c.id, { n: 0, points: 0, acc: null, mastery: 0 }]))
  hist.forEach(h => { const a = h[h.length - 1], x = a.cid && m.get(a.cid); if (x) { x.n++; x.points += a.score } })
  for (const c of chapters) { const x = m.get(c.id)!; if (x.n) { x.acc = x.points / x.n; x.mastery = x.acc * Math.min(1, x.n / Math.max(1, Math.min(15, c.questions))) } }
  return m
}
export function suggest(core: Pick<Core, 'chapters' | 'lessons'>, exams: UpcomingExam[], lessons: LessonProgress[], hist: Map<string, Attempt[]>, today: string, max = 8): Suggestion[] {
  const next = new Map<string, number>(); for (const e of exams) if (e.sid && e.date >= today) { const d = daysBetween(today, e.date); if (d < (next.get(e.sid) ?? 1e9)) next.set(e.sid, d) }
  const st = chapterStats(core.chapters, hist), done = new Set(lessons.filter(l => l.status === 'done').map(l => l.lessonId)), out: Suggestion[] = []
  for (const c of core.chapters) {
    const days = next.get(c.sid); if (days == null) continue
    const x = st.get(c.id)!, L = core.lessons.find(l => l.id === c.lessonId), peers = core.chapters.filter(p => p.sid === c.sid), top = Math.max(1, ...peers.map(p => p.past || p.questions / 4)), weight = .35 + .65 * ((c.past || c.questions / 4) / top)
    const learnt = !L || done.has(L.id), kind = !learnt && x.n < 5 ? 'lesson' : 'practice', gap = 1 - x.mastery * .85 - (learnt ? .1 : 0)
    if (gap < .3) continue
    const score = (weight * gap) / (days + 1.5), why = x.acc != null && x.acc < .7 && x.n >= 5 ? `Mới đúng ${Math.round(x.acc * 100)}% của ${x.n} câu` : kind === 'lesson' ? (c.past ? `Chưa học, ${c.past} câu từng ra đề` : 'Chưa học') : x.n ? `Mới làm ${x.n} câu` : 'Chưa luyện câu nào'
    out.push({ id: `${kind}-${c.id}`, sid: c.sid, cid: c.id, title: c.title, kind, reason: why, minutes: kind === 'lesson' ? 60 : 45, to: kind === 'lesson' ? `/hoc/${c.sid}/${c.lessonId}` : `/luyen?mon=${c.sid}&chuong=${c.id}`, days, score })
  }
  out.sort((a, b) => b.score - a.score || a.id.localeCompare(b.id))
  const cnt = new Map<string, number>()
  return out.filter(s => { const n = cnt.get(s.sid) || 0; cnt.set(s.sid, n + 1); return n < (max <= 4 ? 2 : 3) }).slice(0, max)
}
export const KIND_LABEL: Record<string, string> = { lesson: 'Học lý thuyết', practice: 'Luyện câu hỏi', exam: 'Thi thử', review: 'Ôn thẻ', other: 'Việc khác' }
export function kindLink(e: { kind: string; sid: string | null; cid: string | null }, chapters: Chapter[]) {
  if (!e.sid) return null
  const c = chapters.find(c => c.id === e.cid)
  return e.kind === 'lesson' ? (c?.lessonId ? `/hoc/${e.sid}/${c.lessonId}` : `/hoc/${e.sid}`) : e.kind === 'practice' ? `/luyen?mon=${e.sid}${c ? `&chuong=${c.id}` : ''}` : e.kind === 'exam' ? `/thi?mon=${e.sid}` : e.kind === 'review' ? `/on?mon=${e.sid}` : null
}
/** Các lần lặp theo tuần, giữ nguyên giờ địa phương. */
export function weekly(start: number, end: number, times: number) { return Array.from({ length: Math.max(1, Math.min(20, times)) }, (_, i) => { const a = new Date(start), b = new Date(end); a.setDate(a.getDate() + 7 * i); b.setDate(b.getDate() + 7 * i); return { start: a.getTime(), end: b.getTime() } }) }
