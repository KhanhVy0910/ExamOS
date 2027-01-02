import { useMemo, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router'
import { useLiveQuery } from 'dexie-react-hooks'
import { db, type Session } from '@/lib/db'
import { isAuto, isChoice, isCounted, isEmpty, summarize } from '@/lib/grade'
import { chapterShort, subjectColor, useCore, useQuestionsOf } from '@/lib/kb'
import { useMarks } from '@/lib/hooks'
import { createSession, scoreExamQuestion } from '@/lib/session'
import { cn, dateVi, dur, pct } from '@/lib/util'
import { Badge, Bar, Button, btn, Card, Page, PageSkeleton, Section, Segmented } from '@/ui/ui'
import { Explain, MarkButton, QuestionBody, QuestionMeta, QuestionPreview } from '@/components/QuestionView'
import { SelfScore } from './PracticeRun'
export default function ExamResult() {
  const { id = '' } = useParams(), s = useLiveQuery(async () => (await db.sessions.get(id)) ?? null, [id])
  if (s === undefined) return <PageSkeleton />
  if (!s?.finishedAt) throw new Response('', { status: 404 })
  return <Result key={id} s={s} />
}
type F = 'all' | 'wrong' | 'pending' | 'blank'
function Result({ s }: { s: Session }) {
  const all = useQuestionsOf(s.sids), { chapters } = useCore(), nav = useNavigate(), marks = useMarks(), qs = useMemo(() => { const m = new Map(all.map(q => [q.id, q])); return s.qids.map(i => m.get(i)).filter(q => !!q) }, [all, s.qids])
  const r = summarize(qs, s.answers, s.scores), [f, setF] = useState<F>(r.pending ? 'pending' : 'all'), [open, setOpen] = useState<string | null>(null)
  const sc = (id: string) => s.scores[id] ?? null, isPend = (q: typeof qs[0]) => isCounted(q) && !isAuto(q) && sc(q.id) == null, isWrong = (q: typeof qs[0]) => isCounted(q) && sc(q.id) != null && sc(q.id)! < 1
  const list = qs.map((q, n) => ({ q, n })).filter(({ q }) => f === 'all' || (f === 'wrong' ? isWrong(q) : f === 'pending' ? isPend(q) : isEmpty(s.answers[q.id])))
  const group = (key: (q: typeof qs[0]) => string) => { const m = new Map<string, { n: number; p: number }>(); for (const q of qs) if (isCounted(q) && !isPend(q)) { const k = key(q), x = m.get(k) || { n: 0, p: 0 }; x.n++; x.p += sc(q.id) ?? 0; m.set(k, x) } return [...m].map(([k, x]) => ({ k, ...x, r: x.p / x.n })).sort((a, b) => a.r - b.r) }
  const byC = group(q => q.cid || 'none'), weak = group(q => q.topic || 'Khác').filter(x => x.r < .7).slice(0, 6), wrongIds = qs.filter(isWrong).map(q => q.id), redo = qs.filter(q => isWrong(q) && !q.examOnly).map(q => q.id), slow = [...qs].filter(q => (s.spent[q.id] || 0) > 0).sort((a, b) => (s.spent[b.id] || 0) - (s.spent[a.id] || 0)).slice(0, 3)
  return <Page title={s.title} sub={`Nộp ${dateVi(s.finishedAt!, { day: '2-digit', month: '2-digit', year: 'numeric' })}, làm trong ${dur((s.finishedAt! - s.startedAt) / 1000)}${s.minutes ? ` trên ${s.minutes} phút` : ''}${s.shown?.length ? `, xem đáp án khi đang làm ${s.shown.length} câu` : ''}`} actions={<>{redo.length > 0 && <Button v="main" onClick={async () => nav('/luyen/s/' + await createSession({ kind: 'practice', title: 'Chữa ' + s.title, sids: s.sids, qids: redo, minutes: null }))}>Luyện lại {redo.length} câu sai</Button>}<Link className={btn()} to={`/thi?mon=${s.sids[0]}`}>Chọn đề khác</Link></>}>
    <div className="grid gap-5 lg:grid-cols-[17rem_minmax(0,1fr)]">
      <Card className="bloc overflow-hidden p-6 pt-7 text-center"><p className="text-soft">{r.pending ? 'Điểm tạm tính' : 'Điểm'}</p><p data-testid="score" className={cn('font-num text-[6.5rem] leading-none font-extrabold tabular-nums', (r.score10 ?? 0) >= 4 ? 'text-main' : 'text-red')}>{r.score10 == null ? '–' : r.score10.toLocaleString('vi-VN')}</p><p className="text-soft">trên thang 10</p><dl className="mt-5 grid grid-cols-3 border-t pt-4 text-sm">{[['Đúng', r.right], ['Chưa đúng', r.wrong], ['Bỏ trống', r.blank]].map(([t, v]) => <div key={t}><dd className="text-lg font-semibold tabular-nums">{v}</dd><dt className="text-soft">{t}</dt></div>)}</dl>{r.pending > 0 && <p className="mt-4 rounded-lg bg-warn-soft p-2.5 text-sm text-warn">{r.pending} câu đang chờ bạn tự chấm</p>}{r.skipped > 0 && <p className="mt-3 text-sm text-faint">{r.skipped} câu chưa có đáp án, không tính điểm</p>}</Card>
      <Card className="p-6"><h2 className="mb-4 font-semibold">Theo chương, yếu nhất trước</h2><div className="grid gap-3.5">{byC.map(x => <div key={x.k}><div className="mb-1 flex justify-between gap-4 text-[.94rem]"><span>{x.k === 'none' ? 'Ngoài chương trình' : chapterShort(chapters.find(c => c.id === x.k)?.title || x.k)}</span><span className="whitespace-nowrap text-soft tabular-nums">{x.p.toLocaleString('vi-VN')}/{x.n}</span></div><Bar value={x.r * 100} color={x.r < .5 ? 'var(--red)' : subjectColor(s.sids[0])} label={`Đúng ${pct(x.p, x.n)}%`} /></div>)}</div>
        {(weak.length > 0 || slow.length > 0) && <div className="mt-6 grid gap-5 border-t pt-5 sm:grid-cols-2">{weak.length > 0 && <div><h3 className="mb-2 font-semibold">Chủ đề cần xem lại</h3><ul className="grid gap-1">{weak.map(w => <li key={w.k} className="flex justify-between gap-3"><span>{w.k}</span><span className="text-soft tabular-nums">{w.p.toLocaleString('vi-VN')}/{w.n}</span></li>)}</ul></div>}{slow.length > 0 && <div><h3 className="mb-2 font-semibold">Câu tốn thời gian nhất</h3><ul className="grid gap-1">{slow.map(q => <li key={q.id} className="flex justify-between gap-3"><button className="text-left text-main hover:underline" onClick={() => { setF('all'); setOpen(q.id); setTimeout(() => document.getElementById('c-' + q.id)?.scrollIntoView({ block: 'center' }), 60) }}>Câu {qs.indexOf(q) + 1}</button><span className="text-soft">{dur((s.spent[q.id] || 0) / 1000)}</span></li>)}</ul></div>}</div>}</Card>
    </div>
    <Section title="Xem lại bài" className="mt-9" more={<Segmented<F> label="Lọc câu" value={f} onChange={setF} items={[{ k: 'all', t: `Tất cả ${qs.length}` }, { k: 'wrong', t: `Chưa đúng ${wrongIds.length}` }, ...(r.pending ? [{ k: 'pending' as F, t: `Chờ chấm ${r.pending}` }] : []), ...(r.blank ? [{ k: 'blank' as F, t: `Bỏ trống ${r.blank}` }] : [])]} />}>
      <div className="grid gap-2.5">{list.map(({ q, n }) => { const v = sc(q.id), o = open === q.id; return <Card key={q.id} id={'c-' + q.id} className="overflow-hidden"><button aria-expanded={o} onClick={() => setOpen(o ? null : q.id)} className="flex w-full items-start gap-3 px-5 py-3.5 text-left hover:bg-sunk"><b className="w-7 font-semibold tabular-nums">{n + 1}</b><span className="min-w-0 flex-1"><QuestionPreview q={q} /></span><Badge tone={!isCounted(q) ? 'plain' : v == null ? 'warn' : v === 1 ? 'ok' : v ? 'warn' : 'red'}>{!isCounted(q) ? 'Không tính' : v == null ? 'Chờ chấm' : v === 1 ? 'Đúng' : v ? 'Một phần' : isEmpty(s.answers[q.id]) ? 'Bỏ trống' : 'Sai'}</Badge></button>
        {o && <div className="grid gap-5 border-t px-5 py-5"><div className="flex items-start justify-between"><QuestionMeta q={q} reveal /><MarkButton q={q} on={!!marks?.has(q.id)} /></div><QuestionBody q={q} value={s.answers[q.id]} onChange={() => {}} reveal /><Explain q={q} value={s.answers[q.id]} />{!isChoice(q) && isCounted(q) && <SelfScore value={v} code={!!q.practice} onPick={x => void scoreExamQuestion(s.id, q, x)} />}</div>}</Card> })}{!list.length && <p className="text-soft">Không có câu nào trong nhóm này.</p>}</div>
    </Section>
  </Page>
}
