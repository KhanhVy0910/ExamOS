// Lặp lại ngắt quãng theo SM-2 rút gọn. Khoảng cách không vượt quá ngày trước ngày thi để kịp ôn lại.
import { daysBetween, isoDate, type CardState } from './db'
import type { Card } from './types'
export type Rate = 'again' | 'hard' | 'good' | 'easy'
export const RATES: { k: Rate; t: string; key: string }[] = [{ k: 'again', t: 'Quên', key: '1' }, { k: 'hard', t: 'Khó nhớ', key: '2' }, { k: 'good', t: 'Nhớ', key: '3' }, { k: 'easy', t: 'Rất dễ', key: '4' }]
export function nextState(c: Card, old: CardState | undefined, r: Rate, now = Date.now(), examDate?: string): CardState {
  const s = old || { id: c.id, sid: c.sid, cid: c.cid, due: 0, interval: 0, ease: 2.5, reps: 0, lapses: 0, at: 0 }
  if (r === 'again') return { ...s, reps: 0, interval: 0, ease: Math.max(1.3, s.ease - .2), lapses: s.lapses + 1, at: now, due: now + 10 * 60_000 }
  const ease = Math.max(1.3, s.ease + (r === 'hard' ? -.15 : r === 'easy' ? .15 : 0)), iv = s.interval
  let n = r === 'hard' ? Math.max(1, iv * 1.2) : r === 'good' ? (s.reps === 0 ? 1 : s.reps === 1 ? Math.max(3, iv * 1.5) : iv * ease) : s.reps === 0 ? 3 : Math.max(4, iv * ease * 1.3)
  if (examDate) { const left = daysBetween(isoDate(now), examDate); if (left > 0) n = Math.min(n, Math.max(1, left - 1)) }
  const interval = Math.round(n), d = new Date(now); d.setHours(0, 0, 0, 0); d.setDate(d.getDate() + interval)
  return { ...s, reps: s.reps + 1, interval, ease, at: now, due: d.getTime() }
}
/** Thẻ đến hạn trước, sau đó thêm thẻ mới theo giới hạn. */
export function buildDeck(cards: Card[], st: Map<string, CardState>, limitNew: number, now = Date.now()) {
  const due = cards.filter(c => (st.get(c.id)?.due ?? Infinity) <= now).sort((a, b) => st.get(a.id)!.due - st.get(b.id)!.due), fresh = cards.filter(c => !st.has(c.id))
  return { due, fresh, deck: [...due, ...fresh.slice(0, limitNew)] }
}
export const intervalText = (c: Card, o: CardState | undefined, r: Rate, exam?: string) => { const n = nextState(c, o, r, Date.now(), exam); return n.interval ? `${n.interval} ngày` : '10 phút' }
