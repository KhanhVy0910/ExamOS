import { beforeEach, describe, expect, it } from 'vitest'
import { db, daysBetween, isoDate, type Attempt } from '../src/lib/db'
import { buildDeck, nextState } from '../src/lib/srs'
import { chapterStats, suggest, weekly } from '../src/lib/plan'
import { countBackup, exportAll, parseBackup, restore } from '../src/lib/backup'
import type { Card, Chapter, Lesson } from '../src/lib/types'
const C = { id: 'c', sid: 'is', cid: 'c1' } as Card, T = new Date(2027, 0, 5, 21).getTime()
beforeEach(async () => { await Promise.all(db.tables.map(t => t.clear())) })
describe('lặp lại ngắt quãng', () => {
  it('nhớ: 1, 3 rồi dãn dần; quên thì về 10 phút', () => { const a = nextState(C, undefined, 'good', T), b = nextState(C, a, 'good', T), c = nextState(C, b, 'good', T); expect([a.interval, b.interval, c.interval]).toEqual([1, 3, 8]); expect(isoDate(a.due)).toBe('2027-01-06'); const d = nextState(C, c, 'again', T); expect(d).toMatchObject({ interval: 0, reps: 0, lapses: 1, due: T + 600000 }) })
  it('không hẹn quá ngày thi', () => { const s = { ...nextState(C, undefined, 'good', T), interval: 30, reps: 5 }; expect(nextState(C, s, 'easy', T, '2027-01-10').interval).toBe(4); expect(nextState(C, undefined, 'good', T, '2027-01-06').interval).toBe(1) })
  it('độ dễ không xuống dưới 1,3', () => { let s = nextState(C, undefined, 'again', T); for (let i = 0; i < 20; i++) s = nextState(C, s, 'again', T); expect(s.ease).toBeCloseTo(1.3) })
  it('bộ thẻ: đến hạn trước, thẻ mới theo giới hạn', () => { const L = ['a', 'b', 'd', 'e'].map(id => ({ ...C, id })), s = nextState(L[1], undefined, 'again', T - 1e7); const r = buildDeck(L, new Map([['b', s]]), 2, T); expect(r.deck.map(c => c.id)).toEqual(['b', 'a', 'd']) })
})
describe('gợi ý và lịch', () => {
  const ch = (id: string, sid: string, past: number) => ({ id, sid, title: id, order: 1, questions: 30, past, lessonId: 'l-' + id }) as unknown as Chapter
  const core = { chapters: [ch('a1', 'a', 10), ch('a2', 'a', 1), ch('b1', 'b', 10)], lessons: ['a1', 'a2', 'b1'].map(x => ({ id: 'l-' + x })) as unknown as Lesson[] } as never
  const ex = (sid: string, date: string) => ({ id: sid, name: sid, sid, type: '', date, time: null }), at = (cid: string, score: number, i: number) => [cid + i, [{ qid: cid + i, sid: 'a', cid, score, at: i } as Attempt]] as [string, Attempt[]]
  it('ưu tiên môn thi gần và chương hay ra đề; bỏ môn đã thi', () => { const r = suggest(core, [ex('a', '2027-01-06'), ex('b', '2027-01-20')], [], new Map(), '2027-01-01'); expect(r[0].cid).toBe('a1'); expect(suggest(core, [ex('a', '2026-12-01'), ex('b', '2027-01-20')], [], new Map(), '2027-01-01').every(x => x.sid === 'b')).toBe(true) })
  it('chương đã vững thì thôi gợi ý', () => { const h = new Map(Array.from({ length: 20 }, (_, i) => at('a1', 1, i))); expect(suggest(core, [ex('a', '2027-01-06')], [{ lessonId: 'l-a1', status: 'done' } as never], h, '2027-01-01').some(x => x.cid === 'a1')).toBe(false); expect(chapterStats([ch('a1', 'a', 1)], h).get('a1')).toMatchObject({ n: 20, acc: 1, mastery: 1 }) })
  it('lặp tuần giữ đúng giờ', () => { const r = weekly(T, T + 5400000, 3); expect(r.map(x => isoDate(x.start))).toEqual(['2027-01-05', '2027-01-12', '2027-01-19']); expect(new Date(r[2].start).getHours()).toBe(21); expect(r[2].end - r[2].start).toBe(5400000); expect(daysBetween('2027-01-05', '2027-01-19')).toBe(14) })
})
describe('sao lưu', () => {
  const at = (id: string, t: number) => ({ id, qid: 'q', sid: 'is', cid: null, at: t, score: 1, auto: true, ms: 1, mode: 'practice', session: null, answer: ['A'] }) as Attempt
  it('xuất, xóa, khôi phục y nguyên', async () => { await db.attempts.bulkPut([at('1', 1), at('2', 2)]); await db.settings.put({ key: 'x', value: 5 }); const a = await exportAll(), t = JSON.stringify(a); await db.attempts.clear(); await db.attempts.put(at('9', 9)); await restore(parseBackup(t), 'replace'); expect((await exportAll()).data).toEqual(a.data); expect(countBackup(a).map(x => x.n)).toEqual([2, 1]) })
  it('gộp: giữ bản mới hơn', async () => { await db.attempts.put(at('1', 1)); const b = await exportAll(); await db.attempts.put({ ...at('1', 5), score: 0 }); await db.attempts.put(at('3', 3)); await restore(b, 'merge'); expect((await db.attempts.get('1'))!.score).toBe(0); expect(await db.attempts.count()).toBe(2) })
  it('từ chối tệp lạ, hỏng, mới hơn', () => { expect(() => parseBackup('x')).toThrow(/JSON/); expect(() => parseBackup('{"a":1}')).toThrow(/không phải/); expect(() => parseBackup('{"app":"examos","version":99,"data":{}}')).toThrow(/mới hơn/); expect(() => parseBackup('{"app":"examos","version":1,"data":{"attempts":[{"no":1}]}}')).toThrow(/hỏng/) })
})
import { daily, sessionScore, streak } from '../src/lib/stats'
describe('thống kê', () => {
  const t = (date: string, seconds: number) => ({ id: date, date, sid: 'is', kind: 'lesson' as const, seconds })
  it('gom theo ngày địa phương, qua năm mới', () => { const r = daily([t('2026-12-31', 600), t('2026-12-01', 60)], [{ at: new Date(2027, 0, 1, 0, 5).getTime(), score: 1 }, { at: new Date(2027, 0, 1, 23, 55).getTime(), score: 0 }] as Attempt[], '2027-01-01', 3); expect(r.map(x => [x.date, x.minutes, x.n, x.acc])).toEqual([['2026-12-30', 0, 0, null], ['2026-12-31', 10, 0, null], ['2027-01-01', 0, 2, 50]]) })
  it('chuỗi ngày không mất khi hôm nay chưa học', () => { const L = [t('2026-12-30', 90), t('2026-12-31', 90)]; expect(streak(L, [], '2027-01-01')).toBe(2); expect(streak(L, [], '2027-01-02')).toBe(0); expect(streak([...L, t('2027-01-01', 90)], [], '2027-01-01')).toBe(3) })
  it('điểm bỏ qua câu chờ chấm', () => { expect(sessionScore({ scores: { a: 1, b: 0, c: null, d: 1 } } as never)).toBe(6.7); expect(sessionScore({ scores: {} } as never)).toBeNull() })
})
