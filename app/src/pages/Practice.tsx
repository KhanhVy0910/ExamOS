import { useDeferredValue, useEffect, useMemo, useState } from 'react'
import { Link, useNavigate, useSearchParams } from 'react-router'
import { useLiveQuery } from 'dexie-react-hooks'
import { ListFilter, Play, Search } from 'lucide-react'
import { db } from '@/lib/db'
import { applyFilter, chapterKey, difficultyOf, emptyFilter, type Filter } from '@/lib/grade'
import { chapterShort, subjectColor, TYPE_LABEL, useCore, useQuestions } from '@/lib/kb'
import { useHistory, useMarks, useSetting } from '@/lib/hooks'
import { createSession } from '@/lib/session'
import { dateVi, shuffled } from '@/lib/util'
import { Badge, Button, Card, Chip, Dialog, Dot, Empty, input, Page, Segmented, Select, Toggle } from '@/ui/ui'
import { Forms } from '@/components/Forms'
import { Peek } from '@/components/Peek'
import { QuestionPreview } from '@/components/QuestionView'
import type { Question } from '@/lib/types'

export default function Practice() {
  const [sp, setSp] = useSearchParams(), { subjects } = useCore(), sid = subjects.some(s => s.id === sp.get('mon')) ? sp.get('mon')! : (localStorage.getItem('examos-mon') || 'ce')
  useEffect(() => localStorage.setItem('examos-mon', sid), [sid])
  const kieu = sid === 'jp' || sp.get('kieu') === 'loc' || sp.get('chuong') ? 'loc' : 'dang'
  const open = useLiveQuery(() => db.sessions.where('kind').equals('practice').filter(s => !s.finishedAt).reverse().sortBy('startedAt'), []) || []
  return <Page title="Luyện tập" sub="Chọn phần muốn luyện. Mỗi câu chấm ngay và có giải thích." actions={<Link className="text-sm font-medium text-main hover:underline" to="/on?tab=sai">Câu từng sai</Link>}>
    {open.length > 0 && <Card className="mb-6 divide-y">{open.slice(0, 3).map(s => { const n = Object.keys(s.scores).length; return <div key={s.id} className="flex flex-wrap items-center gap-3 px-5 py-3"><Dot color={subjectColor(s.sids[0])} /><span className="min-w-0 flex-1 truncate"><b className="font-medium">{s.title}</b> <span className="text-soft">đã làm {n}/{s.qids.length}, {dateVi(s.startedAt)}</span></span><Button size="sm" v="ghost" onClick={() => void db.sessions.update(s.id, { finishedAt: Date.now() })}>Kết thúc</Button><Link className="text-sm font-semibold text-main hover:underline" to={`/luyen/s/${s.id}`}>Làm tiếp</Link></div> })}</Card>}
    <div className="mb-5 flex flex-wrap gap-2">{subjects.map(s => <Chip key={s.id} on={s.id === sid} onClick={() => setSp(kieu === 'loc' ? { mon: s.id, kieu } : { mon: s.id })}><Dot color={subjectColor(s.id)} />{s.short}</Chip>)}</div>
    <div className="mb-6" hidden={sid === 'jp'}><Segmented label="Cách luyện" value={kieu} onChange={k => setSp(k === 'loc' ? { mon: sid, kieu: k } : { mon: sid })} items={[{ k: 'dang', t: 'Theo dạng hay thi' }, { k: 'loc', t: 'Tự lọc câu' }]} /></div>
    {kieu === 'dang' ? <Forms key={sid} sid={sid} /> : <Bank key={sid + (sp.get('chuong') || '')} sid={sid} cid={sp.get('chuong')} />}
  </Page>
}
function Bank({ sid, cid }: { sid: string; cid: string | null }) {
  const all = useQuestions(sid), qs = useMemo(() => all.filter(q => !q.examOnly), [all]), { chapters, subjects } = useCore(), C = chapters.filter(c => c.sid === sid), hist = useHistory([sid]), marks = useMarks(), nav = useNavigate()
  const [f, setF] = useState<Filter>({ ...emptyFilter, cids: cid ? [cid] : [] }), [n, setN] = useState(20), [order, setOrder] = useState<'mix' | 'seq'>('mix'), [show, setShow] = useState(30), [view, setView] = useState<Question | null>(null), [busy, setBusy] = useState(false), [instant, setInstant] = useSetting('instant', true)
  const df = useDeferredValue(f), set = (p: Partial<Filter>) => { setF({ ...f, ...p }); setShow(30) }, tog = (k: 'cids' | 'types' | 'diffs', v: string) => set({ [k]: f[k].includes(v) ? f[k].filter(x => x !== v) : [...f[k], v], ...(k === 'cids' ? { topics: [] } : {}) })
  const list = useMemo(() => applyFilter(qs, df, hist || new Map(), marks || new Set()), [qs, df, hist, marks])
  const topics = useMemo(() => { const m = new Map<string, number>(); for (const q of qs) if (q.topic && (!f.cids.length || f.cids.includes(chapterKey(q)))) m.set(q.topic, (m.get(q.topic) || 0) + 1); return [...m].sort((a, b) => b[1] - a[1]) }, [qs, f.cids])
  const types = useMemo(() => [...new Set(qs.map(q => q.type))], [qs]), diffs = useMemo(() => [...new Set(qs.map(q => difficultyOf(q, hist?.get(q.id)).level || 'Chưa rõ'))].sort((a, b) => ['Dễ', 'Trung bình', 'Khó', 'Chưa rõ'].indexOf(a) - ['Dễ', 'Trung bình', 'Khó', 'Chưa rõ'].indexOf(b)), [qs, hist])
  const start = async () => {
    if (busy || !list.length) return; setBusy(true)
    const ids = (order === 'mix' ? shuffled(list) : list).slice(0, n || list.length).map(q => q.id), c = f.cids.length === 1 ? C.find(c => c.id === f.cids[0]) : null
    nav('/luyen/s/' + await createSession({ kind: 'practice', title: c ? chapterShort(c.title) : subjects.find(s => s.id === sid)!.short, sids: [sid], qids: ids, minutes: null }))
  }
  return <div className="grid items-start gap-6 lg:grid-cols-[19rem_minmax(0,1fr)]">
    <Card className="grid gap-5 p-5 lg:sticky lg:top-6 lg:max-h-[calc(100vh-3rem)] lg:overflow-y-auto">
      <h2 className="flex items-center gap-2 font-semibold"><ListFilter className="size-4" />Bộ lọc{JSON.stringify(f) !== JSON.stringify(emptyFilter) && <button className="ml-auto text-sm font-medium text-main hover:underline" onClick={() => set(emptyFilter)}>Xóa lọc</button>}</h2>
      <div><p className="mb-1.5 text-sm font-medium">Tình trạng</p><Select value={f.state} onChange={e => set({ state: e.target.value as Filter['state'] })} aria-label="Tình trạng"><option value="all">Tất cả câu</option><option value="new">Chưa làm</option><option value="wrong">Lần gần nhất làm sai</option><option value="marked">Đã đánh dấu</option></Select></div>
      <div><p className="mb-1.5 text-sm font-medium">Chương</p><div className="grid gap-1">{[...C.map(c => ({ id: c.id, t: chapterShort(c.title), n: c.questions })), ...(qs.some(q => !q.cid) ? [{ id: 'none', t: 'Ngoài chương trình', n: qs.filter(q => !q.cid).length }] : [])].map(c => <label key={c.id} className="flex cursor-pointer items-start gap-2 rounded-md px-1.5 py-1 text-[.92rem] hover:bg-sunk"><input type="checkbox" className="mt-1 size-4 accent-(--main)" checked={f.cids.includes(c.id)} onChange={() => tog('cids', c.id)} /><span className="flex-1">{c.t}</span><span className="text-faint tabular-nums">{c.n}</span></label>)}</div></div>
      <div><p className="mb-1.5 text-sm font-medium">Chủ đề</p><Select value={f.topics[0] || ''} onChange={e => set({ topics: e.target.value ? [e.target.value] : [] })} aria-label="Chủ đề"><option value="">Mọi chủ đề</option>{topics.map(([t, k]) => <option key={t} value={t}>{t} ({k})</option>)}</Select></div>
      <div><p className="mb-1.5 text-sm font-medium">Dạng câu</p><div className="flex flex-wrap gap-1.5">{types.map(t => <Chip key={t} on={f.types.includes(t)} onClick={() => tog('types', t)}>{TYPE_LABEL[t]}</Chip>)}</div></div>
      <div><p className="mb-1.5 text-sm font-medium">Độ khó</p><div className="flex flex-wrap gap-1.5">{diffs.map(t => <Chip key={t} on={f.diffs.includes(t)} onClick={() => tog('diffs', t)}>{t}</Chip>)}</div>{diffs.includes('Chưa rõ') && <p className="mt-1.5 text-xs text-faint">Câu chưa có độ khó sẽ được ước lượng sau khi bạn làm ít nhất 2 lần.</p>}</div>
      <div><Toggle on={f.pastOnly} onChange={v => set({ pastOnly: v })}>Chỉ câu từng ra đề</Toggle><Toggle on={f.sureOnly} onChange={v => set({ sureOnly: v })}>Bỏ câu có đáp án suy luận</Toggle></div>
      <div className="border-t pt-3"><Toggle on={instant} onChange={setInstant}>Chọn là hiện đáp án ngay</Toggle></div>
    </Card>
    <div className="min-w-0">
      <Card className="mb-4 flex flex-wrap items-center gap-3 p-4"><p className="mr-auto text-lg"><b className="font-num text-3xl font-bold tabular-nums">{list.length}</b> câu phù hợp</p><Segmented label="Thứ tự" value={order} onChange={setOrder} items={[{ k: 'mix', t: 'Trộn' }, { k: 'seq', t: 'Theo thứ tự' }]} /><Select className="w-32" value={n} onChange={e => setN(+e.target.value)} aria-label="Số câu">{[10, 20, 40, 60].map(x => <option key={x} value={x}>{x} câu</option>)}<option value={0}>Tất cả</option></Select><Button v="main" disabled={!list.length || busy} onClick={() => void start()}><Play className="size-4" />Bắt đầu luyện</Button></Card>
      <label className="relative mb-3 block"><Search className="absolute top-3 left-3 size-4 text-faint" /><input className={input + ' pl-9'} placeholder="Tìm trong câu hỏi (gõ không dấu cũng được)" value={f.text} onChange={e => set({ text: e.target.value })} aria-label="Tìm câu hỏi" /></label>
      {list.length ? <Card className="divide-y overflow-hidden">{list.slice(0, show).map(q => { const h = hist?.get(q.id), a = h?.[h.length - 1]; return <button key={q.id} onClick={() => setView(q)} className="flex w-full items-start gap-3 px-5 py-3.5 text-left transition-colors hover:bg-sunk"><span className="min-w-0 flex-1"><QuestionPreview q={q} /><span className="mt-1 flex flex-wrap gap-1.5"><Badge>{TYPE_LABEL[q.type]}</Badge>{q.topic && <Badge>{q.topic}</Badge>}{q.past > 0 && <Badge tone="main">{q.past} đề</Badge>}</span></span>{a && <Badge tone={a.score === 1 ? 'ok' : a.score ? 'warn' : 'red'} className="mt-0.5">{a.score === 1 ? 'Đúng' : a.score ? 'Một phần' : 'Sai'}</Badge>}</button> })}</Card>
        : <Empty icon={Search} title="Không có câu nào khớp">Bỏ bớt điều kiện lọc hoặc đổi chương.</Empty>}
      {list.length > show && <Button className="mt-4 w-full" onClick={() => setShow(show + 60)}>Xem thêm {Math.min(60, list.length - show)} câu</Button>}
    </div>
    <Dialog open={!!view} onOpenChange={o => !o && setView(null)} title="Xem câu hỏi" wide>{view && <Peek key={view.id} q={view} />}</Dialog>
  </div>
}
