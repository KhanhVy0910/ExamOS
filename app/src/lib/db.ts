// Dữ liệu cá nhân (IndexedDB). Chỉ tham chiếu kiến thức qua id nên cập nhật Knowledge Base không làm mất tiến độ.
import Dexie, { type EntityTable, type Table } from 'dexie'
import { profileKey } from './profiles'

export type Answer = string[] | string
export type Attempt = { id: string; qid: string; sid: string; cid: string | null; at: number; score: number; auto: boolean; ms: number; mode: 'practice' | 'exam' | 'review'; session: string | null; answer: Answer }
export type Session = {
  id: string; kind: 'practice' | 'exam'; title: string; sids: string[]; qids: string[]; startedAt: number
  /** phút, null = không giới hạn */ minutes: number | null
  answers: Record<string, Answer>; flags: string[]; scores: Record<string, number | null>; spent: Record<string, number>
  index: number; finishedAt: number | null; setId: string | null
  /** Thi thử có xem đáp án từng câu, và những câu đã xem */ instant?: boolean; shown?: string[]
}
export type LessonProgress = { lessonId: string; sid: string; cid: string | null; status: 'reading' | 'done'; at: number; scroll: number }
export type CardState = { id: string; sid: string; cid: string | null; due: number; interval: number; ease: number; reps: number; lapses: number; at: number }
export type Note = { id: string; ref: string; kind: 'lesson' | 'question'; sid: string; title: string; text: string; at: number }
export type Mark = { qid: string; sid: string; at: number }
export type StudyEvent = { id: string; title: string; start: number; end: number; sid: string | null; cid: string | null; kind: 'lesson' | 'practice' | 'exam' | 'review' | 'other'; note: string; done: boolean; series: string | null; /** null hoặc thiếu = màu của môn */ color?: string | null }
export type StudyTime = { id: string; date: string; sid: string; kind: 'lesson' | 'practice' | 'exam' | 'review'; seconds: number }
export type ExamDate = { id: string; name: string; sid: string | null; type: string; date: string; time: string | null; hidden?: boolean }
export type Setting = { key: string; value: unknown }

export class ExamOSDB extends Dexie {
  attempts!: EntityTable<Attempt, 'id'>
  sessions!: EntityTable<Session, 'id'>
  lessons!: EntityTable<LessonProgress, 'lessonId'>
  cards!: EntityTable<CardState, 'id'>
  notes!: EntityTable<Note, 'id'>
  marks!: EntityTable<Mark, 'qid'>
  events!: EntityTable<StudyEvent, 'id'>
  time!: EntityTable<StudyTime, 'id'>
  examDates!: EntityTable<ExamDate, 'id'>
  settings!: Table<Setting, string>
  constructor(name = 'examos') {
    super(name)
    this.version(1).stores({
      attempts: 'id, qid, sid, cid, at, session', sessions: 'id, kind, startedAt, finishedAt', lessons: 'lessonId, sid, cid, at',
      cards: 'id, sid, cid, due', notes: 'id, ref, sid, at', marks: 'qid, sid', events: 'id, start, end, sid, series', time: 'id, date, sid', examDates: 'id, date', settings: 'key',
    })
  }
}
export const db = new ExamOSDB(profileKey('examos'))
export const uid = () => crypto.randomUUID()

/** Cộng thời gian học vào dòng ngày + môn + loại. */
export async function addTime(sid: string, kind: StudyTime['kind'], seconds: number, now = new Date(), d = db) {
  if (!(seconds >= 1)) return
  const date = isoDate(now), id = `${date}|${sid}|${kind}`
  await d.transaction('rw', d.time, async () => { const x = await d.time.get(id); await d.time.put({ id, date, sid, kind, seconds: (x?.seconds || 0) + Math.round(seconds) }) })
}
export function isoDate(d: Date | number) { const x = new Date(d); return `${x.getFullYear()}-${String(x.getMonth() + 1).padStart(2, '0')}-${String(x.getDate()).padStart(2, '0')}` }
/** Số ngày lịch từ a tới b (chuỗi yyyy-mm-dd). */
export const daysBetween = (a: string, b: string) => Math.round((Date.parse(b + 'T00:00:00Z') - Date.parse(a + 'T00:00:00Z')) / 864e5)
