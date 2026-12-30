// Thống kê tính từ dữ liệu học thật, không có số giả.
import { isoDate, type Attempt, type Session, type StudyTime } from './db'
export type Day = { date: string; minutes: number; n: number; points: number; acc: number | null }
export const shift = (date: string, d: number) => { const x = new Date(date + 'T12:00:00'); x.setDate(x.getDate() + d); return isoDate(x) }
export function daily(time: StudyTime[], attempts: Attempt[], today: string, days: number): Day[] {
  const L = Array.from({ length: days }, (_, i) => ({ date: shift(today, i - days + 1), minutes: 0, n: 0, points: 0, acc: null as number | null })), m = new Map(L.map(d => [d.date, d]))
  for (const t of time) { const d = m.get(t.date); if (d) d.minutes += t.seconds / 60 }
  for (const a of attempts) { const d = m.get(isoDate(a.at)); if (d) { d.n++; d.points += a.score } }
  for (const d of L) { d.minutes = Math.round(d.minutes); d.acc = d.n ? Math.round((d.points / d.n) * 100) : null }
  return L
}
/** Số ngày học liên tiếp tới hôm nay. Hôm nay chưa học thì chuỗi tính tới hôm qua, chưa bị mất. */
export function streak(time: StudyTime[], attempts: Attempt[], today: string) {
  const on = new Set([...time.filter(t => t.seconds >= 60).map(t => t.date), ...attempts.map(a => isoDate(a.at))])
  let d = on.has(today) ? today : shift(today, -1), n = 0
  while (on.has(d)) { n++; d = shift(d, -1) }
  return n
}
/** Điểm thang 10 trên các câu đã có điểm; null khi chưa chấm câu nào. */
export function sessionScore(s: Session) { const v = Object.values(s.scores).filter((x): x is number => x != null); return v.length ? Math.round((v.reduce((a, b) => a + b, 0) / v.length) * 100) / 10 : null }
