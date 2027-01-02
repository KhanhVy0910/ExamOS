import { useCallback, useEffect, useRef, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router'
import { useLiveQuery } from 'dexie-react-hooks'
import { ArrowLeft, ArrowRight, Eye, Flag, X } from 'lucide-react'
import { db, type Answer, type Session } from '@/lib/db'
import { grade, isAuto, isChoice, isCounted, isEmpty, picksMany } from '@/lib/grade'
import { useQuestionsOf } from '@/lib/kb'
import { useStudyTimer } from '@/lib/hooks'
import { submitExam } from '@/lib/session'
import { clock, cn } from '@/lib/util'
import { Button, btn, Card, Dialog, PageSkeleton, Toggle } from '@/ui/ui'
import { Explain, QuestionBody, QuestionMeta } from '@/components/QuestionView'
import { SelfScore } from './PracticeRun'
export default function ExamRun() {
  const { id = '' } = useParams(), nav = useNavigate(), s = useLiveQuery(async () => (await db.sessions.get(id)) ?? null, [id])
  useEffect(() => { if (s?.finishedAt) nav(`/thi/ket-qua/${id}`, { replace: true }) }, [s?.finishedAt, id, nav])
  if (s === undefined || s?.finishedAt) return <PageSkeleton />
  if (!s) throw new Response('', { status: 404 })
  return <Run key={id} s={s} />
}
function Run({ s }: { s: Session }) {
  const all = useQuestionsOf(s.sids), [qs] = useState(() => { const m = new Map(all.map(q => [q.id, q])); return s.qids.map(i => m.get(i)).filter(q => !!q) })
  const strict = qs.some(q => q.examOnly)
  const [i, setI] = useState(Math.min(s.index, Math.max(0, qs.length - 1))), [ans, setAns] = useState(s.answers), [flags, setFlags] = useState(s.flags), [ask, setAsk] = useState(false), [now, setNow] = useState(Date.now()), [grid, setGrid] = useState(false), [shown, setShown] = useState(s.shown || []), [scores, setScores] = useState(s.scores), [instant, setInstant] = useState(!!s.instant && !strict)
  // Trạng thái mới nhất nằm trong ref: hết giờ hoặc đóng tab vẫn lưu đúng câu vừa chọn
  const st = useRef({ ans, flags, shown, scores, instant, i, spent: { ...s.spent }, t: Date.now() }), sending = useRef(false), q = qs[i]
  useStudyTimer(s.sids[0], 'exam')
  const persist = useCallback(() => { const x = st.current, id = qs[x.i]?.id; if (id) { x.spent[id] = (x.spent[id] || 0) + Date.now() - x.t; x.t = Date.now() } return db.sessions.where('id').equals(s.id).filter(z => !z.finishedAt).modify({ answers: x.ans, flags: x.flags, shown: x.shown, scores: x.scores, instant: x.instant, index: x.i, spent: { ...x.spent } }) }, [qs, s.id])
  const submit = useCallback(async () => { if (sending.current) return; sending.current = true; try { await persist(); await submitExam(s.id, qs) } catch (e) { sending.current = false; throw e } }, [persist, qs, s.id])
  const end = s.minutes ? s.startedAt + s.minutes * 60_000 : null, left = end ? (end - now) / 1000 : null
  useEffect(() => { const t = setInterval(() => { const n = Date.now(); setNow(n); if (end && n >= end) void submit() }, 500); return () => clearInterval(t) }, [end, submit])
  useEffect(() => { const f = () => void persist(); addEventListener('pagehide', f); document.addEventListener('visibilitychange', f); return () => { removeEventListener('pagehide', f); document.removeEventListener('visibilitychange', f) } }, [persist])
  const reveal = () => { const x = st.current; if (x.shown.includes(q.id)) return; x.shown = [...x.shown, q.id]; setShown(x.shown); if (isAuto(q)) { x.scores = { ...x.scores, [q.id]: grade(q, x.ans[q.id]) }; setScores(x.scores) } void persist() }
  const answer = (a: Answer) => { const x = st.current; if (x.shown.includes(q.id)) return; x.ans = { ...x.ans, [q.id]: a }; setAns(x.ans); if (x.instant && isChoice(q) && !picksMany(q)) reveal(); else void persist() }
  const selfScore = (v: number) => { const x = st.current; x.scores = { ...x.scores, [q.id]: v }; setScores(x.scores); void persist() }
  const toggle = (b: boolean) => { st.current.instant = b; setInstant(b); void persist() }
  const go = useCallback((n: number) => { if (n < 0 || n >= qs.length) return; void persist(); st.current.i = n; st.current.t = Date.now(); setI(n); setGrid(false); void persist(); scrollTo(0, 0) }, [persist, qs.length])
  const flag = () => { const f = flags.includes(q.id) ? flags.filter(x => x !== q.id) : [...flags, q.id]; st.current.flags = f; setFlags(f); void persist() }
  useEffect(() => {
    const f = (e: KeyboardEvent) => {
      if (!q || e.ctrlKey || e.metaKey || e.altKey || document.querySelector('[role=dialog]') || /TEXTAREA|INPUT/.test((e.target as HTMLElement).tagName)) return
      const n = +e.key
      if (n >= 1 && n <= q.options.length) { const k = q.options[n - 1].key, v = Array.isArray(ans[q.id]) ? ans[q.id] as string[] : []; answer(picksMany(q) ? v.includes(k) ? v.filter(x => x !== k) : [...v, k].sort() : [k]) }
      else if (e.key === 'Enter' && instant && !/^(A|SUMMARY)$/.test((e.target as HTMLElement).tagName) && !((e.target as HTMLElement).tagName === 'BUTTON' && !(e.target as HTMLElement).closest('[role=radiogroup],[role=group]'))) { e.preventDefault(); if (shown.includes(q.id)) go(i + 1); else if (!isEmpty(ans[q.id])) reveal() }
      else if (e.key === 'ArrowRight') go(i + 1); else if (e.key === 'ArrowLeft') go(i - 1)
    }
    addEventListener('keydown', f); return () => removeEventListener('keydown', f)
  })
  if (!q) return <div className="p-16 text-center"><p className="mb-4">Đề này không còn câu nào.</p><Link className={btn('main')} to="/thi">Chọn đề khác</Link></div>
  const done = qs.filter(x => !isEmpty(ans[x.id])).length, blank = qs.length - done, low = left != null && left <= 300, open = shown.includes(q.id), sc = scores[q.id] ?? null, right = shown.reduce((n, id) => n + (scores[id] ?? 0), 0), marked = shown.filter(id => scores[id] != null).length
  const map = <><div className="grid grid-cols-8 gap-1.5 sm:grid-cols-10 lg:grid-cols-6">{qs.map((x, n) => { const f = flags.includes(x.id), a = !isEmpty(ans[x.id]), v = shown.includes(x.id) ? scores[x.id] ?? null : null; return <button key={x.id} onClick={() => go(n)} aria-current={n === i} aria-label={`Câu ${n + 1}, ${v != null ? v === 1 ? 'đúng' : v ? 'đúng một phần' : 'sai' : a ? 'đã làm' : 'chưa làm'}${f ? ', xem lại sau' : ''}`} className={cn('relative h-9 rounded-md border text-sm font-medium tabular-nums transition-colors', v === 1 ? 'border-ok bg-ok-soft text-ok' : v === 0 ? 'border-red bg-red-soft text-red' : v != null ? 'border-warn bg-warn-soft text-warn' : a ? 'border-main bg-main text-main-ink' : 'bg-panel hover:bg-sunk', n === i && 'ring-2 ring-ink ring-offset-2 ring-offset-panel')}>{n + 1}{f && <span className="absolute -top-1 -right-1 size-3 rounded-full border-2 border-panel bg-warn" />}</button> })}</div><div className="mt-4 border-t pt-3" hidden={strict}><Toggle on={instant} onChange={toggle}>Xem đáp án ngay từng câu</Toggle></div></>
  return <div className="min-h-screen lg:pr-80">
    <header className="sticky top-0 z-20 border-b bg-panel"><div className="mx-auto flex max-w-4xl items-center gap-3 px-4 py-2.5"><Link to="/thi" onClick={() => void persist()} className={btn('ghost', 'icon')} aria-label="Tạm rời bài thi, đồng hồ vẫn chạy"><X className="size-5" /></Link><div className="min-w-0 flex-1"><p className="truncate font-medium">{s.title}</p><p className="text-sm text-soft">Đã làm {done}/{qs.length}{marked > 0 && `, đúng ${right.toLocaleString('vi-VN')}/${marked}`}</p></div><p role="timer" className={cn('font-num text-4xl leading-none font-bold tabular-nums', low ? 'text-red' : '')} aria-label={left == null ? 'Thời gian đã làm' : 'Thời gian còn lại'}>{clock(left ?? (now - s.startedAt) / 1000)}</p><Button className="lg:hidden" onClick={() => setGrid(true)}>{i + 1}/{qs.length}</Button><Button v="main" onClick={() => setAsk(true)}>Nộp bài</Button></div></header>
    <main className="mx-auto max-w-4xl px-4 pt-6 pb-28"><div className="flex items-start justify-between gap-3"><div><p className="mb-1.5 text-lg font-semibold">Câu {i + 1}</p><QuestionMeta q={{ ...q, past: 0 }} /></div><Button v={flags.includes(q.id) ? 'soft' : 'ghost'} size="sm" aria-pressed={flags.includes(q.id)} onClick={flag}><Flag className="size-4" />Xem lại sau</Button></div><div className="mt-4" key={q.id}><QuestionBody q={q} value={ans[q.id]} onChange={answer} reveal={open} /></div>
      {open ? <div className="mt-5 grid gap-4">{isAuto(q) && <p role="status" className={cn('text-lg font-semibold', sc === 1 ? 'text-ok' : 'text-red')}>{sc === 1 ? 'Đúng' : `${isEmpty(ans[q.id]) ? 'Bạn chưa chọn' : 'Chưa đúng'}. Đáp án ${q.any ? 'được chấp nhận' : 'đúng'}: ${q.answer.join(', ')}`}</p>}<Card className="p-5"><Explain q={q} value={ans[q.id]} /></Card>{!isChoice(q) && isCounted(q) && <SelfScore value={sc} onPick={selfScore} code={!!q.practice} />}</div>
        : instant && <Button className="mt-5" v="soft" onClick={reveal}><Eye className="size-4" />Xem đáp án</Button>}
      <div className="mt-7 flex justify-between"><Button onClick={() => go(i - 1)} disabled={!i}><ArrowLeft className="size-4" />Câu trước</Button>{i + 1 < qs.length ? <Button v="main" onClick={() => go(i + 1)}>Câu tiếp<ArrowRight className="size-4" /></Button> : <Button v="main" onClick={() => setAsk(true)}>Nộp bài</Button>}</div></main>
    <aside className="fixed inset-y-0 right-0 hidden w-80 overflow-y-auto border-l bg-panel p-5 lg:block"><h2 className="mb-3 font-semibold">Danh sách câu</h2>{map}<ul className="mt-5 grid gap-1.5 text-sm text-soft"><li className="flex items-center gap-2"><span className="size-3 rounded-sm bg-main" />Đã làm</li><li className="flex items-center gap-2"><span className="size-3 rounded-sm border" />Chưa làm</li>{instant && <><li className="flex items-center gap-2"><span className="size-3 rounded-sm border border-ok bg-ok-soft" />Đúng</li><li className="flex items-center gap-2"><span className="size-3 rounded-sm border border-red bg-red-soft" />Chưa đúng</li></>}<li className="flex items-center gap-2"><span className="size-3 rounded-full bg-warn" />Xem lại sau</li></ul></aside>
    <Dialog open={grid} onOpenChange={setGrid} title="Danh sách câu">{map}</Dialog>
    <Dialog open={ask} onOpenChange={setAsk} title="Nộp bài?" desc={blank ? `Còn ${blank} câu chưa làm${flags.length ? ` và ${flags.length} câu đánh dấu xem lại` : ''}. Câu bỏ trống tính 0 điểm.` : 'Bạn đã làm hết các câu.'}><div className="flex justify-end gap-2"><Button onClick={() => setAsk(false)}>Làm tiếp</Button><Button v="main" onClick={() => void submit()}>Nộp bài</Button></div></Dialog>
  </div>
}
