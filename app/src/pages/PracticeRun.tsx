import { useCallback, useEffect, useRef, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router'
import { useLiveQuery } from 'dexie-react-hooks'
import { AnimatePresence, motion } from 'motion/react'
import { ArrowLeft, ArrowRight, X } from 'lucide-react'
import { db, type Answer, type Session } from '@/lib/db'
import { difficultyOf, grade, isAuto, isChoice, isCounted, isEmpty, picksMany } from '@/lib/grade'
import { useQuestionsOf } from '@/lib/kb'
import { useHistory, useMarks, useSetting, useStudyTimer } from '@/lib/hooks'
import { createSession, saveAttempt } from '@/lib/session'
import type { Question } from '@/lib/types'
import { cn, pct } from '@/lib/util'
import { Button, btn, Card, PageSkeleton } from '@/ui/ui'
import { Explain, MarkButton, QuestionBody, QuestionMeta, QuestionPreview, SCORES } from '@/components/QuestionView'
import { NoteBox } from '@/components/Note'

export default function PracticeRun() {
  const { id = '' } = useParams(), s = useLiveQuery(async () => (await db.sessions.get(id)) ?? null, [id])
  if (s === undefined) return <PageSkeleton />
  if (!s) throw new Response('', { status: 404 })
  return <Run key={id} s={s} />
}
function Run({ s }: { s: Session }) {
  const all = useQuestionsOf(s.sids), nav = useNavigate(), marks = useMarks(), hist = useHistory(s.sids), by = new Map(all.map(q => [q.id, q])), qs = s.qids.map(i => by.get(i)).filter(q => !!q)
  const [i, setI] = useState(Math.min(s.index, qs.length - 1)), [draft, setDraft] = useState<Record<string, Answer>>({}), [end, setEnd] = useState(!!s.finishedAt), t0 = useRef(Date.now()), busy = useRef(false), [instant] = useSetting('instant', true)
  const q = qs[i], value = q && (draft[q.id] ?? s.answers[q.id]), reveal = !!q && q.id in s.scores
  useStudyTimer(q?.sid, 'practice', !end)
  useEffect(() => { t0.current = Date.now(); scrollTo(0, 0) }, [i])
  const go = useCallback((n: number) => { if (n < 0) return; if (n >= qs.length) { setEnd(true); void db.sessions.update(s.id, { finishedAt: Date.now() }) } else { setI(n); void db.sessions.update(s.id, { index: n }) } }, [qs.length, s.id])
  const check = useCallback(async (now?: Answer) => {
    if (!q || reveal || busy.current) return; busy.current = true
    try {
      const a = now ?? value ?? (isChoice(q) ? [] : ''), ms = Date.now() - t0.current, sc = grade(q, a)
      const cur = await db.sessions.get(s.id); if (!cur) return
      await db.sessions.update(s.id, { answers: { ...cur.answers, [q.id]: a }, scores: { ...cur.scores, [q.id]: isAuto(q) ? sc : null }, spent: { ...cur.spent, [q.id]: ms } })
      if (sc != null) await saveAttempt(q, a, sc, 'practice', s.id, ms)
    } finally { busy.current = false }
  }, [q, reveal, value, s.id])
  const choose = useCallback((a: Answer) => { if (!q || reveal) return; setDraft(d => ({ ...d, [q.id]: a })); if (instant && isChoice(q) && !picksMany(q)) void check(a) }, [q, reveal, instant, check])
  const self = async (v: number) => { const cur = await db.sessions.get(s.id); if (!cur) return; await db.sessions.update(s.id, { scores: { ...cur.scores, [q.id]: v } }); await saveAttempt(q, cur.answers[q.id] ?? '', v, 'practice', s.id, cur.spent[q.id] || 0) }
  useEffect(() => {
    const f = (e: KeyboardEvent) => {
      if (end || !q || e.ctrlKey || e.metaKey || e.altKey || document.querySelector('[role=dialog]')) return
      const el = e.target as HTMLElement, typing = /TEXTAREA|INPUT|SELECT/.test(el.tagName)
      if (typing) return
      const n = +e.key
      if (n >= 1 && n <= q.options.length && !reveal) { const k = q.options[n - 1].key, v = Array.isArray(value) ? value : []; choose(picksMany(q) ? v.includes(k) ? v.filter(x => x !== k) : [...v, k].sort() : [k]) }
      else if (e.key === 'Enter' && !/^(A|SUMMARY)$/.test(el.tagName) && !(el.tagName === 'BUTTON' && !el.closest('[role=radiogroup],[role=group]'))) { e.preventDefault(); if (reveal) go(i + 1); else if (!isChoice(q) || !isEmpty(value)) void check() }
      else if (e.key === 'ArrowRight') go(Math.min(i + 1, qs.length - 1)); else if (e.key === 'ArrowLeft') go(i - 1)
    }
    addEventListener('keydown', f); return () => removeEventListener('keydown', f)
  }, [q, reveal, value, i, end, go, check, choose, qs.length])
  if (!q) return <div className="mx-auto max-w-lg px-6 py-24"><h1 className="text-2xl font-bold">Phiên này không còn câu nào</h1><p className="my-3 text-soft">Các câu có thể đã bị gỡ khỏi dữ liệu.</p><Link className={btn('main')} to="/luyen">Chọn câu khác</Link></div>
  if (end) return <Summary s={s} qs={qs} back={() => setEnd(false)} again={async ids => nav('/luyen/s/' + await createSession({ kind: 'practice', title: s.title + ' (làm lại)', sids: s.sids, qids: ids, minutes: null }))} />
  const doneN = qs.filter(x => x.id in s.scores).length, sc = s.scores[q.id]
  return <div className="min-h-screen pb-28">
    <header className="sticky top-0 z-20 border-b bg-panel"><div className="mx-auto flex max-w-4xl items-center gap-3 px-4 py-2.5"><Link to="/luyen" className={btn('ghost', 'icon')} aria-label="Thoát, tiến độ đã được lưu"><X className="size-5" /></Link><div className="min-w-0 flex-1"><div className="flex justify-between gap-3 text-sm"><span className="truncate font-medium">{s.title}</span><span className="text-soft tabular-nums">Câu {i + 1}/{qs.length}</span></div><div className="mt-1.5 flex gap-[3px]" aria-hidden>{qs.length <= 60 ? qs.map((x, n) => <button key={x.id} tabIndex={-1} onClick={() => go(n)} className={cn('h-2 min-w-0 flex-1 rounded-sm transition-colors', x.id in s.scores ? s.scores[x.id] === 1 ? 'bg-ok' : s.scores[x.id] == null ? 'bg-faint' : s.scores[x.id]! > 0 ? 'bg-warn' : 'bg-red' : 'bg-line', n === i && 'ring-2 ring-ink ring-offset-1 ring-offset-panel')} />) : <span className="h-2 flex-1 overflow-hidden rounded-sm bg-line"><span className="block h-full bg-main" style={{ width: pct(doneN, qs.length) + '%' }} /></span>}</div></div><MarkButton q={q} on={!!marks?.has(q.id)} /></div></header>
    <AnimatePresence mode="wait" initial={false}><motion.main key={q.id} initial={{ opacity: 0, x: 14 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: -10 }} transition={{ duration: .16 }} className="mx-auto max-w-4xl px-4 pt-6">
      <QuestionMeta q={q} diff={difficultyOf(q, hist?.get(q.id))} reveal={reveal} /><div className="mt-4"><QuestionBody q={q} value={value} reveal={reveal} onChange={choose} /></div>
      {reveal && <motion.div initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} className="mt-5 grid gap-4">{isAuto(q) && <p role="status" className={cn('text-lg font-semibold', sc === 1 ? 'text-ok' : 'text-red')}>{sc === 1 ? 'Đúng' : isEmpty(s.answers[q.id]) ? 'Bạn chưa chọn đáp án' : `Chưa đúng. Đáp án ${q.any ? 'được chấp nhận' : 'đúng'}: ${q.answer.join(', ')}`}</p>}
        <Card className="p-5"><Explain q={q} value={s.answers[q.id]} /></Card>
        {!isChoice(q) && isCounted(q) && <SelfScore value={sc ?? null} onPick={v => void self(v)} code={!!q.practice} />}<NoteBox key={q.id} refId={q.id} kind="question" sid={q.sid} title={q.text.slice(0, 120)} /></motion.div>}
    </motion.main></AnimatePresence>
    <footer className="fixed inset-x-0 bottom-0 z-20 border-t bg-panel"><div className="mx-auto flex max-w-4xl items-center gap-2 px-4 py-3"><Button v="ghost" onClick={() => go(i - 1)} disabled={!i}><ArrowLeft className="size-4" />Trước</Button><span className="mx-auto hidden text-sm text-faint sm:block">{isChoice(q) ? reveal ? 'Enter để sang câu tiếp' : instant && !picksMany(q) ? 'Phím 1–9 để chọn và xem đáp án' : 'Phím 1–9 để chọn, Enter để kiểm tra' : ''}</span>{reveal ? <Button v="main" onClick={() => go(i + 1)}>{i + 1 === qs.length ? 'Xem kết quả' : 'Câu tiếp'}<ArrowRight className="size-4" /></Button> : <><Button v="ghost" onClick={() => go(i + 1)}>Bỏ qua</Button><Button v="main" onClick={() => void check()} disabled={isAuto(q) && isEmpty(value)}>{isAuto(q) ? 'Kiểm tra' : q.practice ? 'Tự chấm' : 'Xem đáp án'}</Button></>}</div></footer>
  </div>
}
export function SelfScore({ value, onPick, code }: { value: number | null; onPick: (v: number) => void; code?: boolean }) {
  return <div className="rounded-xl border border-main bg-main-soft p-4"><p className="mb-2 font-medium">{code ? 'Code của bạn qua được bao nhiêu test?' : 'So với đáp án, bài của bạn thế nào?'}</p><div className="flex flex-wrap gap-2">{SCORES.map(o => <Button key={o.v} size="sm" v={value === o.v ? 'main' : 'line'} aria-pressed={value === o.v} onClick={() => onPick(o.v)}>{code ? ['Chưa qua', 'Qua một phần', 'Qua cả 5 test'][o.v * 2] : o.t}</Button>)}</div></div>
}
function Summary({ s, qs, again, back }: { s: Session; qs: Question[]; again: (ids: string[]) => void; back: () => void }) {
  const v = Object.values(s.scores).filter((x): x is number => x != null), p = v.reduce((a, b) => a + b, 0), wrong = qs.filter(q => s.scores[q.id] != null && s.scores[q.id]! < 1), left = qs.filter(q => !(q.id in s.scores)).length
  return <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="mx-auto max-w-2xl px-4 py-14"><h1 className="text-2xl font-bold">Xong phiên luyện</h1><p className="text-soft">{s.title}</p>
    <p className="my-7 flex items-baseline gap-4"><span className="font-num text-8xl leading-none font-extrabold text-main tabular-nums">{pct(p, v.length)}%</span><span className="text-lg text-soft">đúng {p.toLocaleString('vi-VN')} trên {v.length} câu đã chấm{left > 0 && `, bỏ qua ${left} câu`}</span></p>
    <div className="flex flex-wrap gap-2">{wrong.length > 0 && <Button v="main" onClick={() => again(wrong.map(q => q.id))}>Làm lại {wrong.length} câu chưa đúng</Button>}<Button onClick={back}>Xem lại từng câu</Button><Link className={btn()} to="/luyen">Chọn phần khác</Link></div>
    {wrong.length > 0 && <Card className="mt-8 divide-y">{wrong.map(q => <div key={q.id} className="px-5 py-3"><QuestionPreview q={q} /></div>)}</Card>}</motion.div>
}
