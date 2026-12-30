// Sao lưu và khôi phục toàn bộ dữ liệu cá nhân bằng một tệp JSON.
import { db as main, type ExamOSDB } from './db'
export const VERSION = 1
const TABLES = ['attempts', 'sessions', 'lessons', 'cards', 'notes', 'marks', 'events', 'time', 'examDates', 'settings'] as const
type T = typeof TABLES[number]
export const TABLE_LABEL: Record<T, string> = { attempts: 'lượt làm bài', sessions: 'phiên luyện và thi', lessons: 'bài đã đọc', cards: 'thẻ đã ôn', notes: 'ghi chú', marks: 'câu đánh dấu', events: 'buổi học trên lịch', time: 'dòng thời gian học', examDates: 'ngày thi đã sửa', settings: 'cài đặt' }
export type Backup = { app: 'examos'; version: number; createdAt: string; data: Record<T, Record<string, unknown>[]> }
const KEY: Record<T, string> = { attempts: 'id', sessions: 'id', lessons: 'lessonId', cards: 'id', notes: 'id', marks: 'qid', events: 'id', time: 'id', examDates: 'id', settings: 'key' }
export async function exportAll(d: ExamOSDB = main): Promise<Backup> {
  const data = {} as Backup['data']
  await d.transaction('r', d.tables, async () => { for (const t of TABLES) data[t] = await d.table(t).toArray() })
  return { app: 'examos', version: VERSION, createdAt: new Date().toISOString(), data }
}
/** Kiểm tệp trước khi đụng tới dữ liệu đang có. */
export function parseBackup(text: string): Backup {
  let b: Backup; try { b = JSON.parse(text) } catch { throw new Error('Tệp không phải JSON hợp lệ.') }
  if (b?.app !== 'examos' || !b.data || typeof b.data !== 'object') throw new Error('Đây không phải tệp sao lưu của ExamOS.')
  if (!(b.version >= 1 && b.version <= VERSION)) throw new Error('Tệp được tạo từ phiên bản ExamOS mới hơn. Hãy cập nhật ứng dụng trước.')
  const data = {} as Backup['data']
  for (const t of TABLES) {
    const L = b.data[t] ?? []
    if (!Array.isArray(L) || L.some(x => !x || typeof x !== 'object' || typeof x[KEY[t]] !== 'string')) throw new Error(`Tệp hỏng ở phần "${TABLE_LABEL[t]}".`)
    data[t] = L
  }
  return { ...b, data }
}
export const countBackup = (b: Backup) => TABLES.map(t => ({ t, label: TABLE_LABEL[t], n: b.data[t].length })).filter(x => x.n)
/** replace: thay toàn bộ. merge: giữ dữ liệu đang có, bản ghi trùng khóa thì lấy bản mới hơn. */
export async function restore(b: Backup, mode: 'replace' | 'merge', d: ExamOSDB = main) {
  await d.transaction('rw', d.tables, async () => {
    for (const t of TABLES) {
      const tb = d.table(t)
      if (mode === 'replace') { await tb.clear(); await tb.bulkPut(b.data[t]); continue }
      const cur = new Map((await tb.toArray()).map((x: Record<string, unknown>) => [x[KEY[t]] as string, x]))
      const when = (x: Record<string, unknown>) => Number(t === 'time' ? x.seconds : x.at ?? x.finishedAt ?? x.startedAt ?? 0)
      await tb.bulkPut(b.data[t].filter(x => { const c = cur.get(x[KEY[t]] as string); return !c || when(x) > when(c) }))
    }
  })
}
export async function wipe(d: ExamOSDB = main) { await d.transaction('rw', d.tables, async () => { for (const t of d.tables) await t.clear() }) }
