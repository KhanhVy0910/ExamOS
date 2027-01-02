import { useCallback, useEffect, useMemo, useState } from 'react'
import { Link, useNavigate, useSearchParams } from 'react-router'
import { useLiveQuery } from 'dexie-react-hooks'
import { AnimatePresence, motion } from 'motion/react'
import { BookmarkX, CircleCheckBig, Layers, Search } from 'lucide-react'
import { db } from '@/lib/db'
import { chapterShort, subjectColor, useCore, useQuestions, useSubjectData } from '@/lib/kb'
import { useExamDates, useHistory, useMarks, useSetting, useStudyTimer, useToday } from '@/lib/hooks'
import { buildDeck, intervalText, nextState, RATES, type Rate } from '@/lib/srs'
import { createSession } from '@/lib/session'
import type { Card as C } from '@/lib/types'
import { cn, shuffled } from '@/lib/util'
import { Badge, Button, btn, Card, Chip, Dot, Empty, input, Page, Select, TabBar, Tabs } from '@/ui/ui'
import { Md } from '@/components/Md'
import { Refs } from '@/components/Refs'
import { VocabQuiz } from '@/components/VocabQuiz'
import { QuestionPreview } from '@/components/QuestionView'
export default function Review() {
  const [sp, setSp] = useSearchParams(), { subjects } = useCore(), sid = subjects.some(s => s.id === sp.get('mon')) ? sp.get('mon')! : (localStorage.getItem('examos-mon') || 'ce'), tab = sp.get('tab') || 'the', [cid, setCid] = useState('')
  useEffect(() => { localStorage.setItem('examos-mon', sid); setCid('') }, [sid])
  const { chapters } = useCore(), C = chapters.filter(c => c.sid === sid)
  return <Page title="Ôn lại" sub="Thẻ được nhắc lại đúng lúc sắp quên và luôn kịp trước ngày thi.">
    <div className="mb-5 flex flex-wrap gap-2">{subjects.map(s => <Chip key={s.id} on={s.id === sid} onClick={() => setSp({ mon: s.id, tab })}><Dot color={subjectColor(s.id)} />{s.short}</Chip>)}</div>
    <Tabs.Root value={tab} onValueChange={t => setSp({ mon: sid, tab: t })}><TabBar items={sid === 'jp' ? [{ k: 'the', t: 'Flashcard' }, { k: 'doc', t: 'Kiểm tra cách đọc' }, { k: 'nghia', t: 'Kiểm tra nghĩa' }, { k: 'trong-tam', t: 'Trọng tâm' }, { k: 'sai', t: 'Câu từng sai' }] : [{ k: 'the', t: 'Thẻ ghi nhớ' }, { k: 'cong-thuc', t: 'Công thức' }, { k: 'trong-tam', t: 'Trọng tâm' }, { k: 'thuat-ngu', t: 'Thuật ngữ' }, { k: 'sai', t: 'Câu từng sai' }]} />
      <div className="mb-5 max-w-md"><Select value={cid} onChange={e => setCid(e.target.value)} aria-label="Chương"><option value="">Cả môn</option>{C.map(c => <option key={c.id} value={c.id}>{chapterShort(c.title)}</option>)}</Select></div>
      <Tabs.Content value="the"><Deck key={sid + cid} sid={sid} cid={cid} /></Tabs.Content>{sid === 'jp' && (['doc', 'nghia'] as const).map(m => <Tabs.Content key={m} value={m}><VocabQuiz key={m + cid} mode={m} cid={cid} /></Tabs.Content>)}<Tabs.Content value="cong-thuc"><Formulas sid={sid} cid={cid} /></Tabs.Content><Tabs.Content value="trong-tam"><Points sid={sid} cid={cid} /></Tabs.Content><Tabs.Content value="thuat-ngu"><Terms sid={sid} cid={cid} /></Tabs.Content><Tabs.Content value="sai"><Wrong sid={sid} cid={cid} /></Tabs.Content></Tabs.Root>
  </Page>
}
function Deck({ sid, cid }: { sid: string; cid: string }) {
  const all = useSubjectData(sid).cards, cards = useMemo(() => all.filter(c => !cid || c.cid === cid), [all, cid]), st = useLiveQuery(async () => new Map((await db.cards.where('sid').equals(sid).toArray()).map(c => [c.id, c])), [sid]), [lim] = useSetting('newCards', 20)
  const today = useToday(), exam = useExamDates()?.find(e => e.sid === sid && e.date > today)?.date, [run, setRun] = useState<C[] | null>(null), [flip, setFlip] = useState(false), [seen, setSeen] = useState(0)
  useStudyTimer(sid, 'review', !!run?.length)
  const cur = run?.[0], rate = useCallback((r: Rate) => {
    if (!cur || !flip) return
    void db.cards.get(cur.id).then(o => db.cards.put(nextState(cur, o, r, Date.now(), exam)))
    setRun(q => { const [a, ...rest] = q!; return r === 'again' ? [...rest.slice(0, 4), a, ...rest.slice(4)] : rest }); if (r !== 'again') setSeen(n => n + 1); setFlip(false)
  }, [cur, flip, exam])
  useEffect(() => { if (!cur) return; const f = (e: KeyboardEvent) => { if (/TEXTAREA|INPUT|SELECT/.test((e.target as HTMLElement).tagName) || document.querySelector('[role=dialog]')) return; if (e.key === ' ' || (e.key === 'Enter' && !flip)) { e.preventDefault(); setFlip(true) } else { const r = RATES.find(r => r.key === e.key); if (r) rate(r.k) } }; addEventListener('keydown', f); return () => removeEventListener('keydown', f) }, [cur, flip, rate])
  if (!st) return null
  const { due, fresh, deck } = buildDeck(cards, st, lim)
  if (!cards.length) return <Empty icon={Layers} title="Phần này chưa có thẻ">Chọn chương khác hoặc cả môn.</Empty>
  if (!run) return <Card className="flex flex-wrap items-center gap-x-10 gap-y-5 p-6"><Stat n={due.length} t="đến hạn" hot /><Stat n={fresh.length} t="chưa học" /><Stat n={cards.length - fresh.length - due.length} t="đang nhớ" /><div className="ml-auto text-right">{deck.length ? <Button v="main" onClick={() => { setSeen(0); setRun([...due, ...shuffled(fresh).slice(0, lim)]) }}>Ôn {deck.length} thẻ</Button> : <Button onClick={() => { setSeen(0); setRun(shuffled(cards)) }}>Ôn trước hạn</Button>}<p className="mt-1.5 text-sm text-soft">{deck.length ? `gồm ${Math.min(lim, fresh.length)} thẻ mới` : 'Hôm nay đã ôn hết thẻ đến hạn'}</p></div></Card>
  if (!cur) return <Empty icon={CircleCheckBig} title={`Đã ôn ${seen} thẻ`}><p className="mb-4">Thẻ sẽ được nhắc lại vào đúng ngày.</p><Button v="main" onClick={() => setRun(null)}>Xong</Button></Empty>
  return <div className="mx-auto max-w-2xl"><div className="mb-3 flex justify-between text-sm text-soft"><span>Còn {run.length} thẻ</span><button className="font-medium hover:text-ink" onClick={() => setRun(null)}>Dừng ôn</button></div>
    <AnimatePresence mode="wait" initial={false}><motion.div key={cur.id + seen + run.length} initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, x: -24 }} transition={{ duration: .16 }}><Card className="grid min-h-72 content-center gap-5 p-7 sm:p-9"><Md br className={cn('text-center font-medium', cur.jp ? 'text-4xl' : 'text-xl')}>{cur.front}</Md>{flip ? <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="grid gap-4 border-t pt-5"><Md br className="text-lg">{cur.back}</Md><Refs refs={cur.refs} /></motion.div> : cur.hint && <details className="text-center text-soft"><summary>Gợi ý</summary>{cur.hint}</details>}</Card></motion.div></AnimatePresence>
    <div className="mt-4">{flip ? <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">{RATES.map(r => <button key={r.k} onClick={() => rate(r.k)} className={cn('rounded-xl border bg-panel py-2.5 transition active:scale-[.98] hover:border-faint', r.k === 'again' && 'text-red')}><span className="block font-semibold">{r.t}</span><span className="text-sm text-soft">{intervalText(cur, st.get(cur.id), r.k, exam)}</span></button>)}</div> : <Button v="main" className="w-full" onClick={() => setFlip(true)}>Lật thẻ</Button>}<p className="mt-2 text-center text-sm text-faint">Phím cách để lật, 1–4 để chấm</p></div></div>
}
const Stat = ({ n, t, hot }: { n: number; t: string; hot?: boolean }) => <p><span className={cn('block font-num text-5xl leading-none font-bold tabular-nums', hot && n > 0 && 'text-main')}>{n}</span><span className="text-soft">{t}</span></p>
function Group<T extends { cid: string | null }>({ sid, items, children, wide }: { sid: string; items: T[]; children: (x: T, i: number) => React.ReactNode; wide?: boolean }) {
  const C = useCore().chapters.filter(c => c.sid === sid), G = [...C.map(c => ({ t: c.title, L: items.filter(x => x.cid === c.id) })), { t: 'Khác', L: items.filter(x => !C.some(c => c.id === x.cid)) }].filter(g => g.L.length)
  return <div className="grid gap-8">{G.map(g => <section key={g.t}><h2 className="mb-3 font-semibold">{g.t}</h2><div className={wide ? 'grid gap-3' : 'grid gap-3 md:grid-cols-2'}>{g.L.map(children)}</div></section>)}</div>
}
function Formulas({ sid, cid }: { sid: string; cid: string }) {
  const L = useSubjectData(sid).formulas.filter(f => !cid || f.cid === cid), [hide, setHide] = useState(false), [open, setOpen] = useState<Set<string>>(new Set())
  if (!L.length) return <Empty icon={Layers} title="Phần này không có công thức">Xem mục Trọng tâm hoặc Thuật ngữ.</Empty>
  return <><Button className="mb-4" onClick={() => { setHide(!hide); setOpen(new Set()) }}>{hide ? 'Hiện hết công thức' : 'Che công thức để tự nhớ'}</Button><Group sid={sid} items={L}>{f => { const s = !hide || open.has(f.id); return <Card key={f.id} className="p-5"><h3 className="font-semibold">{f.name}</h3>{s ? <><Md className="my-2 text-[1.05rem]">{'$$\n' + f.latex + '\n$$'}</Md>{f.vars.length > 0 && <ul className="grid gap-0.5 text-[.94rem] text-soft">{f.vars.map((v, i) => <li key={i}><Md inline>{v}</Md></li>)}</ul>}{f.cond && <div className="mt-2 text-[.94rem]"><b className="font-medium">Dùng khi: </b><Md inline>{f.cond}</Md></div>}{f.ex && <div className="mt-2 text-[.94rem]"><b className="font-medium">Ví dụ: </b><Md inline>{f.ex}</Md></div>}<div className="mt-3"><Refs refs={f.refs} /></div></> : <button className="mt-3 w-full rounded-lg border border-dashed py-6 text-soft hover:bg-sunk" onClick={() => setOpen(new Set(open).add(f.id))}>Bấm để xem</button>}</Card> }}</Group></>
}
function Points({ sid, cid }: { sid: string; cid: string }) {
  const L = useSubjectData(sid).lessons.filter(l => !l.overview && l.keyPoints.length && (!cid || l.cid === cid))
  if (!L.length) return <Empty icon={Layers} title="Phần này chưa có mục trọng tâm">Mở bài học để đọc đầy đủ.</Empty>
  return <div className="grid gap-4">{L.map(l => <Card key={l.id} className="p-5"><h2 className="mb-2.5 font-semibold"><Link to={`/hoc/${sid}/${l.id}`} className="hover:text-main hover:underline">{l.title}</Link></h2><ul className="grid gap-1.5">{l.keyPoints.map((k, i) => <li key={i} className="flex gap-2.5"><span aria-hidden className="mt-2.5 size-1.5 shrink-0 rounded-full bg-main" /><Md>{k}</Md></li>)}</ul></Card>)}</div>
}
function Terms({ sid, cid }: { sid: string; cid: string }) {
  const all = useSubjectData(sid).concepts, [t, setT] = useState(''), n = (s: string) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd'), L = all.filter(c => (!cid || c.cid === cid) && (!t || n(c.term + c.def).includes(n(t))))
  return <><label className="relative mb-5 block max-w-md"><Search className="absolute top-3 left-3 size-4 text-faint" /><input className={input + ' pl-9'} value={t} onChange={e => setT(e.target.value)} placeholder="Tìm thuật ngữ" aria-label="Tìm thuật ngữ" /></label>{L.length ? <Group sid={sid} items={L}>{c => <Card key={c.id} className="p-4"><h3 className="font-semibold"><Md inline>{c.term}</Md></h3><Md className="mt-1 text-[.95rem] text-soft">{c.def}</Md></Card>}</Group> : <Empty icon={Search} title="Không tìm thấy thuật ngữ">Thử từ khác hoặc chọn cả môn.</Empty>}</>
}
function Wrong({ sid, cid }: { sid: string; cid: string }) {
  const qs = useQuestions(sid), hist = useHistory([sid]), marks = useMarks(), nav = useNavigate()
  if (!hist || !marks) return null
  const L = qs.map(q => ({ q, h: hist.get(q.id) })).filter(({ q, h }) => !q.examOnly && h && h[h.length - 1].score < 1 && (!cid || q.cid === cid)).sort((a, b) => b.h!.filter(x => x.score < 1).length - a.h!.filter(x => x.score < 1).length || b.h![b.h!.length - 1].at - a.h![a.h!.length - 1].at)
  if (!L.length) return <Empty icon={BookmarkX} title="Chưa có câu sai nào ở phần này"><p className="mb-4">Câu làm sai khi luyện hoặc thi sẽ tự gom về đây, và biến mất khi bạn làm đúng.</p><Link className={btn('main')} to={`/luyen?mon=${sid}`}>Luyện câu hỏi</Link></Empty>
  return <><div className="mb-4 flex items-center gap-3"><Button v="main" onClick={async () => nav('/luyen/s/' + await createSession({ kind: 'practice', title: 'Chữa câu sai', sids: [sid], qids: L.slice(0, 40).map(x => x.q.id), minutes: null }))}>Làm lại {Math.min(40, L.length)} câu</Button><span className="text-soft">Câu sai nhiều lần xếp trước</span></div><Card className="divide-y">{L.slice(0, 100).map(({ q, h }) => <div key={q.id} className="flex items-start gap-3 px-5 py-3.5"><span className="min-w-0 flex-1"><QuestionPreview q={q} /></span><Badge tone="red">Sai {h!.filter(x => x.score < 1).length} lần</Badge></div>)}</Card></>
}
