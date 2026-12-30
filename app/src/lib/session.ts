import { addTime, db, uid, type Answer, type Attempt, type Session } from './db'
import { grade, isAuto, isCounted, isEmpty } from './grade'
import type { Question } from './types'
export async function createSession(p: Pick<Session, 'kind' | 'title' | 'sids' | 'qids' | 'minutes'> & { setId?: string | null; instant?: boolean }) {
  const s: Session = { setId: null, ...p, id: uid(), startedAt: Date.now(), answers: {}, flags: [], scores: {}, spent: {}, index: 0, finishedAt: null }
  await db.sessions.add(s); return s.id
}
/** Ghi một lượt làm; làm lại cùng câu trong cùng phiên thì ghi đè lượt cũ. */
export async function saveAttempt(q: Question, answer: Answer, score: number, mode: Attempt['mode'], session: string | null, ms: number, at = Date.now()) {
  await db.attempts.put({ id: session ? `${session}|${q.id}` : uid(), qid: q.id, sid: q.sid, cid: q.cid, at, score, auto: isAuto(q), ms, mode, session, answer })
}
/** Nộp bài thi: máy chấm trắc nghiệm, câu tự luận để người học tự chấm sau. Gọi lại nhiều lần không ghi trùng. */
export async function submitExam(id: string, qs: Question[], now = Date.now()) {
  await db.transaction('rw', db.sessions, db.attempts, db.time, async () => {
    const s = await db.sessions.get(id); if (!s || s.finishedAt) return
    const end = s.minutes ? Math.min(now, s.startedAt + s.minutes * 60_000) : now, scores = { ...s.scores }
    for (const q of qs) {
      if (!isAuto(q)) { const v = scores[q.id]; if (v != null) await saveAttempt(q, s.answers[q.id] ?? '', v, 'exam', id, s.spent[q.id] || 0, end); else if (isCounted(q) && isEmpty(s.answers[q.id])) scores[q.id] = 0; continue }
      scores[q.id] = grade(q, s.answers[q.id])
      if (!isEmpty(s.answers[q.id])) await saveAttempt(q, s.answers[q.id], scores[q.id]!, 'exam', id, s.spent[q.id] || 0, end)
    }
    await db.sessions.update(id, { finishedAt: end, scores })
  })
}
export async function scoreExamQuestion(id: string, q: Question, v: number) {
  const s = await db.sessions.get(id); if (!s?.finishedAt) return
  await db.sessions.update(id, { scores: { ...s.scores, [q.id]: v } }); await saveAttempt(q, s.answers[q.id] ?? '', v, 'exam', id, s.spent[q.id] || 0, s.finishedAt)
}
export { addTime }
