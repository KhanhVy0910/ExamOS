import { beforeEach, describe, expect, it } from 'vitest'
import { db, addTime, daysBetween, type Attempt } from '../src/lib/db'
import { applyFilter, difficultyOf, emptyFilter, grade, looksSame, mixExam, summarize } from '../src/lib/grade'
import { createSession, submitExam } from '../src/lib/session'
import type { Question } from '../src/lib/types'
const Q = (p: Partial<Question>): Question => ({ id: 'q', sid: 'is', cid: 'c1', topic: 't', type: 'mcq', no: 1, text: 'Câu hỏi về mã hóa', options: ['A', 'B', 'C'].map(k => ({ key: k, text: k })), answer: ['A'], answerText: null, status: 'verified_from_source', why: null, whyBy: null, whyNot: {}, refs: [], refNote: null, srcWhy: null, note: null, imgs: [], alt: [], diff: null, practice: null, past: 0, seen: [], ...p })
const A = (p: Partial<Attempt>): Attempt => ({ id: Math.random() + '', qid: 'q', sid: 'is', cid: 'c1', at: 1, score: 1, auto: true, ms: 1, mode: 'practice', session: null, answer: [], ...p })
beforeEach(async () => { await Promise.all(db.tables.map(t => t.clear())) })
describe('chấm điểm', () => {
  it('nhiều đáp án phải đúng và đủ', () => { const q = Q({ type: 'multi_select', answer: ['A', 'B'] }); expect(grade(q, ['B', 'A'])).toBe(1); expect(grade(q, ['A'])).toBe(0); expect(grade(q, ['A', 'B', 'C'])).toBe(0); expect(grade(q, undefined)).toBe(0) })
  it('accept_any chỉ cần một', () => { const q = Q({ any: true, answer: ['A', 'B'] }); expect(grade(q, ['B'])).toBe(1); expect(grade(q, ['C'])).toBe(0) })
  it('không có đáp án thì không tính', () => { expect(grade(Q({ answer: [], status: 'not_provided' }), ['A'])).toBeNull() })
  it('tổng điểm: câu bỏ trống 0, câu chờ chấm và câu không đáp án không vào mẫu số', () => {
    const qs = [Q({ id: '1' }), Q({ id: '2' }), Q({ id: '3', options: [], type: 'essay', answer: [] }), Q({ id: '4', answer: [], status: 'not_provided' })]
    expect(summarize(qs, { 1: ['A'], 3: 'bài' }, { 1: 1 })).toMatchObject({ counted: 2, points: 1, score10: 5, right: 1, blank: 1, pending: 1, skipped: 1 })
    expect(summarize(qs, { 1: ['A'], 3: 'bài' }, { 1: 1, 3: .5 }).score10).toBe(5)
  })
  it('gợi ý trùng đáp án ngắn', () => { const q = Q({ options: [], answer: [], answerText: 'x = 721' }); expect(looksSame(q, '721')).toBe(true); expect(looksSame(q, '72')).toBe(false) })
})
describe('lọc và trộn đề', () => {
  it('độ khó ước lượng chỉ khi đủ 2 lượt và không đè dữ liệu gốc', () => { expect(difficultyOf(Q({}), [A({})]).level).toBeNull(); expect(difficultyOf(Q({}), [A({ score: 0 }), A({ score: 0 })])).toEqual({ level: 'Khó', estimated: true }); expect(difficultyOf(Q({ diff: 'Dễ' }), [A({ score: 0 }), A({ score: 0 })])).toEqual({ level: 'Dễ', estimated: false }) })
  it('câu sai tính theo lần gần nhất, tìm không dấu', () => { const h = new Map([['a', [A({ score: 0 }), A({ score: 1 })]], ['b', [A({ score: 1 }), A({ score: 0 })]]]), qs = [Q({ id: 'a' }), Q({ id: 'b' }), Q({ id: 'c', text: 'Định tuyến' })]; expect(applyFilter(qs, { ...emptyFilter, state: 'wrong' }, h, new Set()).map(q => q.id)).toEqual(['b']); expect(applyFilter(qs, { ...emptyFilter, text: 'dinh tuyen' }, h, new Set()).map(q => q.id)).toEqual(['c']) })
  it('trộn đủ số câu, không trùng, đúng tỉ lệ', () => { const qs = Array.from({ length: 100 }, (_, i) => Q({ id: 'q' + i, cid: i < 80 ? 'c1' : 'c2', past: i % 2 })); for (const n of [1, 7, 20, 100, 150]) { const r = mixExam(qs, n); expect(r.length).toBe(Math.min(n, 100)); expect(new Set(r.map(q => q.id)).size).toBe(r.length) } expect(mixExam(qs, 20).filter(q => q.cid === 'c2').length).toBe(4) })
})
describe('phiên thi', () => {
  it('nộp hai lần không ghi trùng, giờ nộp không vượt hạn', async () => { const id = await createSession({ kind: 'exam', title: 't', sids: ['is'], qids: ['1', '2'], minutes: 10 }), qs = [Q({ id: '1' }), Q({ id: '2' })]; await db.sessions.update(id, { answers: { 1: ['A'] } }); const s = (await db.sessions.get(id))!; await submitExam(id, qs, s.startedAt + 99e5); await submitExam(id, qs); const r = (await db.sessions.get(id))!; expect(r.finishedAt).toBe(s.startedAt + 6e5); expect(r.scores).toEqual({ 1: 1, 2: 0 }); expect(await db.attempts.count()).toBe(1) })
  it('thời gian học cộng dồn theo ngày', async () => { const d = new Date(2027, 0, 5, 23, 50); await addTime('is', 'lesson', 30, d); await addTime('is', 'lesson', 15, d); expect((await db.time.toArray())).toMatchObject([{ date: '2027-01-05', seconds: 45 }]); expect(daysBetween('2026-12-30', '2027-01-06')).toBe(7) })
})
