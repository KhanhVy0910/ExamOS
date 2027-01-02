import { useEffect, useMemo, useState } from 'react'
import { Link, useNavigate, useSearchParams } from 'react-router'
import { useLiveQuery } from 'dexie-react-hooks'
import { Shuffle, Timer } from 'lucide-react'
import { db } from '@/lib/db'
import { isAuto, isChoice, isCounted, mixExam } from '@/lib/grade'
import { chapterShort, EXAM_KIND, subjectColor, useCore, useQuestions } from '@/lib/kb'
import { useSetting } from '@/lib/hooks'
import { createSession } from '@/lib/session'
import type { ExamSet, Question } from '@/lib/types'
import { dateVi, dur } from '@/lib/util'
import { Badge, Button, btn, Card, Chip, Dialog, Dot, Empty, Field, input, Page, Section, Toggle } from '@/ui/ui'
import { examTitle } from '@/components/QuestionView'
const REAL = ['cuoi_ky', 'giua_ky', 'past_exam', 'thi_thu', 'photo_exam']
/** Giờ mặc định: 1,5 phút mỗi câu trắc nghiệm, 6 phút câu trả lời ngắn, 15 phút câu tự luận hoặc code; làm tròn 5 phút. */
export const suggestMinutes = (qs: Question[]) => Math.max(5, Math.min(180, Math.ceil(qs.reduce((s, q) => s + (isChoice(q) ? 1.5 : q.type === 'short_answer' ? 6 : 15), 0) / 5) * 5))
export default function Exams() {
  const [sp, setSp] = useSearchParams(), { subjects } = useCore(), sid = subjects.some(s => s.id === sp.get('mon')) ? sp.get('mon')! : (localStorage.getItem('examos-mon') || 'ce')
  useEffect(() => localStorage.setItem('examos-mon', sid), [sid])
  const all = useLiveQuery(() => db.sessions.where('kind').equals('exam').reverse().sortBy('startedAt'), []) || [], open = all.filter(s => !s.finishedAt), done = all.filter(s => s.finishedAt)
  return <Page title="Thi thử" sub="Chọn xem đáp án ngay từng câu, hoặc thi như thật rồi xem sau khi nộp. Bài làm tự lưu, lỡ đóng tab vẫn vào lại được.">
    {open.map(s => <Card key={s.id} className="mb-5 flex flex-wrap items-center gap-3 border-main bg-main-soft px-5 py-4"><Timer className="size-5 text-main" /><span className="min-w-0 flex-1"><b className="font-semibold">Đang thi: {s.title}</b><span className="block text-sm text-soft">Bắt đầu {new Date(s.startedAt).toLocaleString('vi-VN', { hour: '2-digit', minute: '2-digit', day: '2-digit', month: '2-digit' })}, đồng hồ vẫn chạy</span></span><Link className={btn('main')} to={`/thi/s/${s.id}`}>Vào làm tiếp</Link></Card>)}
    <div className="mb-6 flex flex-wrap gap-2">{subjects.map(s => <Chip key={s.id} on={s.id === sid} onClick={() => setSp({ mon: s.id })}><Dot color={subjectColor(s.id)} />{s.short}</Chip>)}</div>
    <Sets key={sid} sid={sid} />
    {done.length > 0 && <Section title="Bài đã nộp" className="mt-10"><Card className="divide-y overflow-hidden">{done.slice(0, 20).map(s => { const v = Object.values(s.scores).filter((x): x is number => x != null); return <Link key={s.id} to={`/thi/ket-qua/${s.id}`} className="flex items-center gap-4 px-5 py-3.5 transition-colors hover:bg-sunk"><Dot color={subjectColor(s.sids[0])} /><span className="min-w-0 flex-1"><span className="block truncate font-medium">{s.title}</span><span className="text-sm text-soft">{dateVi(s.startedAt, { day: '2-digit', month: '2-digit', year: 'numeric' })}, {dur((s.finishedAt! - s.startedAt) / 1000)}, {s.qids.length} câu</span></span><span className="text-sm text-soft">{v.reduce((a, b) => a + b, 0).toLocaleString('vi-VN')} câu đúng</span></Link> })}</Card></Section>}
  </Page>
}
function Sets({ sid }: { sid: string }) {
  const { exams, chapters, subjects } = useCore(), qs = useQuestions(sid), by = useMemo(() => new Map(qs.map(q => [q.id, q])), [qs]), [pick, setPick] = useState<ExamSet | null>(null), [mix, setMix] = useState(false)
  const L = exams.filter(e => e.sid === sid), real = L.filter(e => REAL.includes(e.kind) && e.kind !== 'photo_exam').sort((a, b) => (b.term || '').localeCompare(a.term || '') || REAL.indexOf(a.kind) - REAL.indexOf(b.kind)), photo = L.filter(e => e.kind === 'photo_exam'), rest = L.filter(e => !e.group && !REAL.includes(e.kind) && e.kind !== 'problem_bank'), groups = [...new Set(L.flatMap(e => e.group ? [e.group] : []))]
  const row = (e: ExamSet) => { const q = e.qids.map(i => by.get(i)).filter(x => !!x), a = q.filter(isAuto).length, n = q.filter(x => !isCounted(x)).length; return <button key={e.id} onClick={() => setPick(e)} className="flex w-full items-center gap-4 px-5 py-3.5 text-left transition-colors hover:bg-sunk"><span className="min-w-0 flex-1"><span className="block truncate font-medium">{examTitle(e)}</span><span className="text-sm text-soft">{q.length} câu{a < q.length - n && `, ${q.length - n - a} câu tự chấm`}{n > 0 && `, ${n} câu chưa có đáp án`}</span></span><Badge tone={REAL.includes(e.kind) ? 'main' : 'plain'}>{EXAM_KIND[e.kind] || e.kind}</Badge></button> }
  return <div className="grid items-start gap-8 lg:grid-cols-[minmax(0,1fr)_20rem]">
    <div className="grid min-w-0 grid-cols-[minmax(0,1fr)] gap-8">
      {real.length > 0 ? <Section title="Đề thi các kỳ"><Card className="divide-y overflow-hidden">{real.map(row)}</Card></Section> : <Empty icon={Timer} title="Môn này chưa có đề các kỳ">Dùng đề trộn hoặc các bộ bên dưới.</Empty>}
      {groups.map(g => <Section key={g} title={g}><Card className="divide-y overflow-hidden">{L.filter(e => e.group === g).map(row)}</Card></Section>)}
      {rest.length > 0 && <Section title="Bài tập và quiz"><Card className="divide-y overflow-hidden">{rest.map(row)}</Card></Section>}
      {photo.length > 0 && <details><summary className="mb-3 text-lg font-semibold">Đề chụp ảnh ({photo.length} bộ nhỏ)</summary><Card className="divide-y overflow-hidden">{photo.map(row)}</Card></details>}
    </div>
    <Card className="p-5 lg:sticky lg:top-6"><Shuffle className="size-6 text-main" /><h2 className="mt-3 text-lg font-semibold">Đề trộn</h2><p className="mt-1 mb-4 text-soft">Lấy câu theo tỉ lệ từng chương, ưu tiên câu từng ra đề.</p><Button v="main" className="w-full" onClick={() => setMix(true)}>Tạo đề trộn</Button></Card>
    {pick && <Start title={examTitle(pick)} set={pick} sid={sid} build={() => pick.qids.map(i => by.get(i)).filter(q => !!q)} onClose={() => setPick(null)} />}
    {mix && <Start title={'Đề trộn ' + subjects.find(s => s.id === sid)!.short} sid={sid} chapters={chapters.filter(c => c.sid === sid && c.questions).map(c => ({ id: c.id, t: chapterShort(c.title) }))} build={(n, c, open) => mixExam(qs.filter(q => !q.examOnly && (open ? isCounted(q) && !q.practice : isAuto(q)) && (c.length ? !!q.cid && c.includes(q.cid) : !!q.cid)), n)} onClose={() => setMix(false)} />}
  </div>
}
function Start({ title, set, sid, chapters, build, onClose }: { title: string; set?: ExamSet; sid: string; chapters?: { id: string; t: string }[]; build: (n: number, c: string[], open: boolean) => Question[]; onClose: () => void }) {
  const nav = useNavigate(), [n, setN] = useState('40'), [c, setC] = useState<string[]>([]), [open, setOpen] = useState(false), [min, setMin] = useState<string | null>(null), [free, setFree] = useState(false), [busy, setBusy] = useState(false), [instant, setInstant] = useSetting('examInstant', true)
  const strict = !!set?.group
  const preview = useMemo(() => build(Math.max(1, Math.min(200, +n || 1)), c, open), [n, c, open]) // eslint-disable-line
  const sug = set?.minutes || suggestMinutes(preview), m = min ?? String(sug), ok = preview.length > 0 && (free || (+m >= 1 && +m <= 600))
  const go = async () => { if (busy || !ok) return; setBusy(true); nav('/thi/s/' + await createSession({ kind: 'exam', title, sids: [sid], qids: preview.map(q => q.id), minutes: free ? null : Math.round(+m), setId: set?.id, instant: instant && !strict })) }
  return <Dialog open onOpenChange={o => !o && onClose()} title={title} desc={`${preview.length} câu${set?.notes ? '. ' + set.notes : ''}`}><form onSubmit={e => { e.preventDefault(); void go() }} className="grid gap-4">
    {chapters && <><Field label="Số câu"><input className={input} type="number" min={1} max={200} value={n} onChange={e => setN(e.target.value)} /></Field><div><p className="mb-1.5 text-sm font-medium">Chương (để trống là cả môn)</p><div className="flex flex-wrap gap-1.5">{chapters.map(x => <Chip key={x.id} on={c.includes(x.id)} onClick={() => setC(c.includes(x.id) ? c.filter(y => y !== x.id) : [...c, x.id])}>{x.t}</Chip>)}</div></div><Toggle on={open} onChange={setOpen}>Thêm cả câu tự luận, tự chấm sau khi nộp</Toggle></>}
    <Field label="Thời gian (phút)" hint={set?.minutes ? 'Theo thời lượng ghi trong đề.' : 'Đề không ghi thời lượng. Số này ước theo dạng câu, bạn sửa cho giống thi thật.'}><input className={input} type="number" min={1} max={600} disabled={free} value={free ? '' : m} onChange={e => setMin(e.target.value)} /></Field>
    <Toggle on={free} onChange={setFree}>Không giới hạn thời gian</Toggle>
    <div hidden={strict}><Toggle on={instant} onChange={setInstant}>Xem đáp án ngay từng câu</Toggle><p className="text-sm text-soft">{instant ? 'Chọn phương án là hiện đáp án và giải thích, câu đó sẽ khóa lại. Câu nhiều đáp án và tự luận có nút Xem đáp án.' : 'Thi như thật: chỉ xem đáp án sau khi nộp.'}</p></div>
    <Button type="submit" v="main" disabled={!ok || busy}>Bắt đầu thi</Button></form></Dialog>
}
