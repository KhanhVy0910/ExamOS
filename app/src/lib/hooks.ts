import { useEffect, useRef, useState } from 'react'
import { useLiveQuery } from 'dexie-react-hooks'
import { addTime, db, isoDate, type Attempt, type StudyTime } from './db'
import { useCore } from './kb'

export function useSetting<T>(key: string, init: T): [T, (v: T) => void] {
  const v = useLiveQuery(() => db.settings.get(key), [key])
  return [(v?.value as T) ?? init, x => void db.settings.put({ key, value: x })]
}
/** Mọi lượt làm bài, gom theo câu, cũ trước mới sau. undefined khi đang đọc. */
export function useHistory(sids?: string[]) {
  const k = sids?.join()
  return useLiveQuery(async () => {
    const a = k == null ? await db.attempts.toArray() : await db.attempts.where('sid').anyOf(k.split(',')).toArray()
    a.sort((x, y) => x.at - y.at)
    const m = new Map<string, Attempt[]>()
    for (const x of a) { const l = m.get(x.qid); if (l) l.push(x); else m.set(x.qid, [x]) }
    return m
  }, [k])
}
export const useMarks = () => useLiveQuery(async () => new Set((await db.marks.toArray()).map(m => m.qid)), [])
/** Lịch thi: dữ liệu gốc + phần người dùng sửa hoặc thêm. */
export function useExamDates() {
  const base = useCore().schedule.exams, own = useLiveQuery(() => db.examDates.toArray(), [])
  if (!own) return undefined
  const m = new Map(base.map(e => [e.id, { ...e, own: false, changed: false }]))
  for (const o of own) { const b = m.get(o.id); if (o.hidden) m.delete(o.id); else m.set(o.id, { priority: null, plan: null, ...b, ...o, own: !b, changed: !!b }) }
  return [...m.values()].sort((a, b) => a.date.localeCompare(b.date) || (a.time || '').localeCompare(b.time || ''))
}
/** Giờ hiện tại, cập nhật mỗi 30 giây. */
export function useNow() {
  const [n, set] = useState(Date.now)
  useEffect(() => { const t = setInterval(() => set(Date.now()), 30_000); return () => clearInterval(t) }, [])
  return n
}
export function useToday() {
  const [d, set] = useState(() => isoDate(new Date()))
  useEffect(() => { const t = setInterval(() => set(isoDate(new Date())), 30_000); return () => clearInterval(t) }, [])
  return d
}
/** Ghi thời gian học thật: chỉ đếm khi tab đang mở và có thao tác trong 2 phút gần nhất. */
export function useStudyTimer(sid: string | null | undefined, kind: StudyTime['kind'], on = true) {
  const last = useRef(0)
  useEffect(() => {
    if (!sid || !on) return
    last.current = Date.now()
    let acc = 0
    const touch = () => { last.current = Date.now() }
    const flush = () => { if (acc >= 1) { void addTime(sid, kind, acc); acc = 0 } }
    const t = setInterval(() => { if (document.visibilityState === 'visible' && Date.now() - last.current < 120_000) acc++; if (acc >= 15) flush() }, 1000)
    const ev = ['pointermove', 'pointerdown', 'keydown', 'wheel', 'touchstart'] as const
    ev.forEach(e => addEventListener(e, touch, { passive: true }))
    document.addEventListener('visibilitychange', flush)
    return () => { clearInterval(t); flush(); ev.forEach(e => removeEventListener(e, touch)); document.removeEventListener('visibilitychange', flush) }
  }, [sid, kind, on])
}
