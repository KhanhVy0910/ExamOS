// Luyện theo dạng: câu tính toán gom theo dạng, xếp theo số đề thi thật có dạng đó; câu lý thuyết gom theo chương.
import { useMemo, useState, type ReactNode } from 'react'
import { Link, useNavigate } from 'react-router'
import { BookOpen, ChevronDown, Play } from 'lucide-react'
import { chapterShort, useCore, useForms, useQuestions } from '@/lib/kb'
import { useHistory, useSetting } from '@/lib/hooks'
import { pickNext } from '@/lib/grade'
import { createSession } from '@/lib/session'
import { cn } from '@/lib/util'
import { Badge, Bar, Button, Card, Dialog, Section, Segmented, Select, Toggle } from '@/ui/ui'
import { QuestionPreview } from './QuestionView'
import { Peek } from './Peek'
import type { Attempt } from '@/lib/db'
import type { Form, Question } from '@/lib/types'

type Hist = Map<string, Attempt[]> | undefined
const last = (h: Hist, q: Question) => h?.get(q.id)?.at(-1)?.score

export function Forms({ sid }: { sid: string }) {
  const { exams, forms } = useForms(sid), qs = useQuestions(sid), { chapters } = useCore(), hist = useHistory([sid]), nav = useNavigate()
  const [n, setN] = useState(10), [from, setFrom] = useState<'all' | 'past'>('all'), [open, setOpen] = useState<string | null>(null), [view, setView] = useState<Question | null>(null), [busy, setBusy] = useState(false), [instant, setInstant] = useSetting('instant', true)
  const { rows, theory } = useMemo(() => {
    const by = new Map(qs.map(q => [q.id, q])), used = new Set(forms.flatMap(f => f.qids)), rest = qs.filter(q => !used.has(q.id))
    return {
      rows: forms.map(f => ({ f, L: f.qids.map(i => by.get(i)!).sort((a, b) => b.past - a.past) })),
      theory: [...chapters.filter(c => c.sid === sid).map(c => ({ id: c.id, t: chapterShort(c.title), lid: c.lessonId, L: rest.filter(q => q.cid === c.id) })), { id: 'none', t: 'Ngoài chương trình', lid: null, L: rest.filter(q => !q.cid) }].filter(x => x.L.length),
    }
  }, [qs, forms, chapters, sid])
  const only = (L: Question[]) => from === 'past' ? L.filter(q => q.past) : L
  const start = async (title: string, all: Question[]) => {
    const L = pickNext(only(all), hist || new Map(), n); if (busy || !L.length) return
    setBusy(true); nav('/luyen/s/' + await createSession({ kind: 'practice', title, sids: [sid], qids: L.map(q => q.id), minutes: null }))
  }
  const row = (x: (typeof rows)[number], i: number) => <FormRow key={x.f.name} {...x} L={only(x.L)} rank={x.f.exams ? i + 1 : null} exams={exams} sid={sid} hist={hist} busy={busy} open={open === x.f.name} toggle={() => setOpen(open === x.f.name ? null : x.f.name)} start={() => void start(x.f.name, x.L)} view={setView} />
  const asked = rows.filter(x => x.f.exams), other = rows.filter(x => !x.f.exams)
  return <div className="grid gap-9">
    <div className="-mb-3 flex flex-wrap items-center gap-x-5 gap-y-3">
      {exams > 0 && <Segmented label="Nguồn câu" value={from} onChange={setFrom} items={[{ k: 'all', t: 'Đề thi và ngân hàng' }, { k: 'past', t: 'Chỉ câu từng ra thi' }]} />}
      <Select className="w-36" value={n} onChange={e => setN(+e.target.value)} aria-label="Số câu mỗi lượt">{[5, 10, 20, 40].map(x => <option key={x} value={x}>{x} câu/lượt</option>)}<option value={0}>Tất cả</option></Select>
      <Toggle on={instant} onChange={setInstant}>Chọn là hiện đáp án ngay</Toggle>
    </div>
    {asked.length > 0 && <Section title="Dạng tính toán, xếp theo mức hay ra thi"><p className="-mt-2 mb-3 max-w-[75ch] text-soft">Hạng tính từ số đề có dạng đó trong {exams} bộ đề đã thu thập. Mỗi lượt lấy câu bạn chưa làm trước, rồi đến câu từng sai.</p><Card className="divide-y overflow-hidden">{asked.map(row)}</Card></Section>}
    {other.length > 0 && <Section title={exams ? 'Dạng có trong ngân hàng, chưa gặp trong đề' : 'Bài tập theo dạng'}>{!exams && <p className="-mt-2 mb-3 max-w-[75ch] text-soft">Môn này chưa có đề thi cũ nên không xếp hạng được theo đề. Các dạng xếp theo số bài đang có.</p>}<Card className="divide-y overflow-hidden">{other.map(row)}</Card></Section>}
    {theory.length > 0 && <Section title="Lý thuyết theo chương"><Card className="divide-y overflow-hidden">{theory.map(c => { const L = only(c.L), p = c.L.filter(q => q.past).length; return <div key={c.id} className="flex flex-wrap items-center gap-x-5 gap-y-2 px-5 py-3.5">
      <div className="min-w-0 flex-[1_1_16rem]"><p className="font-medium">{c.t}</p><p className="text-sm text-soft">{c.L.length} câu{p > 0 && `, ${p} câu từng ra thi`}</p></div><Done L={L} hist={hist} />
      <div className="flex gap-2">{c.lid && <Link to={`/hoc/${sid}/${c.lid}`} className="inline-flex h-8 items-center gap-1.5 px-2 text-sm font-medium text-main hover:underline"><BookOpen className="size-4" />Bài học</Link>}<Button size="sm" disabled={busy || !L.length} aria-label={`Luyện lý thuyết ${c.t}`} onClick={() => void start('Lý thuyết ' + c.t, c.L)}><Play className="size-3.5" />Luyện</Button></div></div> })}</Card></Section>}
    <Dialog open={!!view} onOpenChange={o => !o && setView(null)} title="Xem câu hỏi" wide>{view && <Peek key={view.id} q={view} />}</Dialog>
  </div>
}
function Done({ L, hist }: { L: Question[]; hist: Hist }) {
  const s = L.map(q => last(hist, q)).filter(x => x != null), ok = s.filter(x => x === 1).length
  return <div className="w-32 text-sm text-soft"><Bar value={L.length ? ok / L.length * 100 : 0} color="var(--ok)" label={`Đã làm đúng ${ok} trên ${L.length} câu`} /><p className="mt-1 tabular-nums">{s.length ? `Đúng ${ok}, đã làm ${s.length}` : 'Chưa làm'}</p></div>
}
function FormRow({ f, L, rank, exams, sid, hist, busy, open, toggle, start, view }: { f: Form; L: Question[]; rank: number | null; exams: number; sid: string; hist: Hist; busy: boolean; open: boolean; toggle: () => void; start: () => void; view: (q: Question) => void }) {
  const [show, setShow] = useState(8)
  let info: ReactNode = `${f.qids.length} câu`; if (f.past) info = `${f.qids.length} câu, ${f.past} câu từng ra thi`
  return <div className={cn('transition-colors', open && 'bg-sunk/50')}>
    <div className="flex flex-wrap items-center gap-x-5 gap-y-3 px-5 py-4">
      {rank && <span aria-label={`Hạng ${rank}`} className={cn('w-9 shrink-0 text-center font-num text-[2.1rem] leading-none font-extrabold tabular-nums', rank <= 3 ? 'text-red' : 'text-faint')}>{rank}</span>}
      <button type="button" aria-expanded={open} onClick={toggle} className="group min-w-0 flex-[1_1_15rem] text-left"><span className="flex items-start gap-1.5 font-semibold group-hover:text-main">{f.name}<ChevronDown className={cn('mt-1 size-4 shrink-0 text-faint transition-transform', open && 'rotate-180')} /></span><span className="mt-0.5 block text-sm text-soft">{f.desc}</span></button>
      {rank && <div className="w-32 text-sm" role="img" aria-label={`Có trong ${f.exams} trên ${exams} đề`}><span aria-hidden className="flex gap-0.5">{Array.from({ length: exams }, (_, i) => <span key={i} className={cn('h-2 flex-1 rounded-[2px]', i < f.exams ? 'bg-red' : 'bg-line')} />)}</span><p aria-hidden className="mt-1 text-soft"><b className="font-semibold text-ink">{f.exams}</b>/{exams} đề</p></div>}
      <Done L={L} hist={hist} />
      <Button size="sm" v={rank && rank <= 3 ? 'main' : 'line'} disabled={busy || !L.length} aria-label={`Luyện dạng ${f.name}`} onClick={start}><Play className="size-3.5" />Luyện</Button>
    </div>
    {open && <div className="border-t px-5 pt-4 pb-5">
      {f.links.length > 0 && <div className="mb-4"><p className="mb-1.5 text-sm font-semibold">Cách giải trong bài học</p><ul className="flex flex-wrap gap-x-5 gap-y-1">{f.links.map(l => <li key={l.lid + l.id}><Link to={`/hoc/${sid}/${l.lid}${l.id && '#' + l.id}`} className="text-[.94rem] text-main hover:underline">{l.t}</Link></li>)}</ul></div>}
      <p className="mb-1.5 text-sm font-semibold">{info}</p>
      <div className="divide-y overflow-hidden rounded-lg border bg-panel">{L.slice(0, show).map(q => { const s = last(hist, q); return <button key={q.id} type="button" onClick={() => view(q)} className="flex w-full items-start gap-3 px-4 py-2.5 text-left transition-colors hover:bg-sunk"><span className="min-w-0 flex-1"><QuestionPreview q={q} /></span>{q.past > 0 && <Badge tone="main" className="mt-0.5">Từng ra thi</Badge>}{s != null && <Badge tone={s === 1 ? 'ok' : s ? 'warn' : 'red'} className="mt-0.5">{s === 1 ? 'Đúng' : s ? 'Một phần' : 'Sai'}</Badge>}</button> })}{!L.length && <p className="px-4 py-3 text-soft">Dạng này chưa có câu nào từng ra thi.</p>}</div>
      {L.length > show && <Button size="sm" className="mt-3" onClick={() => setShow(show + 20)}>Xem thêm {Math.min(20, L.length - show)} câu</Button>}
    </div>}
  </div>
}
