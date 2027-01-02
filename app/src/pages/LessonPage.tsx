import { useEffect, useMemo, useState } from 'react'
import { Link, useParams } from 'react-router'
import { useLiveQuery } from 'dexie-react-hooks'
import { ArrowLeft, ArrowRight, Check } from 'lucide-react'
import { db } from '@/lib/db'
import { useSubjectData, useCore } from '@/lib/kb'
import { useStudyTimer } from '@/lib/hooks'
import { Md, slug } from '@/components/Md'
import { NoteBox } from '@/components/Note'
import { btn, Button, Card } from '@/ui/ui'
import { cn } from '@/lib/util'
// Dòng siêu dữ liệu đầu bài (ID, nguồn) không giúp người học
const clean = (md: string) => md.replace(/^#\s+[^\n]+\n+/, '').replace(/^(?:- (?:Môn:|\*\*Nguồn gốc|\*\*ID|Nguồn chính|\*\*Phạm vi)[^\n]*\n+)+(?:---\n+)?/, '')
export default function LessonPage() {
  const { sid = '', lid = '' } = useParams(), { subjects } = useCore(), data = useSubjectData(sid)
  const L = useMemo(() => [...data.lessons].sort((a, b) => +b.overview - +a.overview || a.order - b.order), [data]), i = L.findIndex(l => l.id === lid), l = L[i]
  if (!l) throw new Response('', { status: 404 })
  const p = useLiveQuery(() => db.lessons.get(lid), [lid]), [read, setRead] = useState(0), [cur, setCur] = useState('')
  const md = useMemo(() => clean(l.md), [l]), toc = useMemo(() => [...md.replace(/```[\s\S]*?```/g, '').replace(/\{([^{}:]+):[^{}:]+\}/g, '$1').matchAll(/^## (.+)$/gm)].map(m => ({ t: m[1].replace(/[*`$]/g, ''), id: slug(m[1].replace(/[*`$]/g, '')) })), [md])
  const bi = sid === 'jp', [vi, setVi] = useState(false)
  const bt = toc.find(t => t.t.startsWith('Bài tập'))
  useStudyTimer(sid, 'lesson')
  useEffect(() => {
    let last = 0, on = true
    void db.lessons.get(lid).then(x => { if (!on) return; if (!x) void db.lessons.put({ lessonId: lid, sid, cid: l.cid, status: 'reading', at: Date.now(), scroll: 0 }); else { void db.lessons.update(lid, { at: Date.now() }); if (!location.hash && x.status === 'reading' && x.scroll > .03 && x.scroll < .97) requestAnimationFrame(() => scrollTo(0, x.scroll * (document.documentElement.scrollHeight - innerHeight))) } })
    const f = () => {
      const h = document.documentElement.scrollHeight - innerHeight, r = h > 0 ? Math.min(1, scrollY / h) : 1; setRead(r)
      let c = ''; for (const e of document.querySelectorAll('.lesson h2')) if (e.getBoundingClientRect().top < 140) c = e.id; setCur(c)
      if (Date.now() - last > 1500) { last = Date.now(); void db.lessons.update(lid, { scroll: r }) }
    }
    addEventListener('scroll', f, { passive: true }); return () => { on = false; removeEventListener('scroll', f) }
  }, [lid, sid, l.cid])
  // Mở từ liên kết tới một mục: cuộn tới mục đó, canh lại vài lần vì hình và sơ đồ hiện sau
  useEffect(() => {
    const id = decodeURIComponent(location.hash.slice(1)); if (!id) return
    const go = () => document.getElementById(id)?.scrollIntoView(), T = [0, 250, 700, 1500, 2500].map(t => setTimeout(go, t)), stop = () => T.forEach(clearTimeout), ev = ['wheel', 'touchstart', 'keydown', 'pointerdown']
    ev.forEach(e => addEventListener(e, stop, { passive: true })); return () => { stop(); ev.forEach(e => removeEventListener(e, stop)) }
  }, [lid])
  const done = p?.status === 'done', next = L[i + 1], prev = L[i - 1]
  const mark = () => void db.lessons.put({ lessonId: lid, sid, cid: l.cid, status: done ? 'reading' : 'done', at: Date.now(), scroll: read })
  return <><div className="sticky top-14 z-20 h-1 lg:top-0"><div className="h-full bg-main transition-[width] duration-150" style={{ width: read * 100 + '%' }} /></div>
    <div className="mx-auto flex max-w-6xl gap-12 px-4 pt-7 pb-20 sm:px-8"><article className="lesson min-w-0 max-w-[76ch] flex-1">
      <Link to={`/hoc/${sid}`} className="inline-flex items-center gap-1.5 text-sm text-soft hover:text-ink"><ArrowLeft className="size-4" />{subjects.find(s => s.id === sid)?.name}</Link>
      <h1 className="mt-2 mb-6 text-[1.8rem] leading-tight font-bold">{l.title}</h1>
      {bt && <a href={'#' + bt.id} className="-mt-3 mb-6 inline-flex items-center gap-1.5 text-sm font-medium text-main hover:underline"><ArrowRight className="size-4" />Đến phần bài tập: công thức, dạng bài và ví dụ</a>}
      {bi && <div className="mb-6 flex flex-wrap items-center gap-3"><Button aria-pressed={vi} onClick={() => setVi(!vi)}>{vi ? 'Ẩn tiếng Việt' : 'Hiện tất cả tiếng Việt'}</Button><span className="text-sm text-soft">Rê chuột vào kanji để xem furigana, bấm “Xem bản dịch” để dịch từng đoạn.</span></div>}
      {!bi && !l.overview && l.keyPoints.length > 0 && <Card className="mb-7 p-5"><h2 className="mb-2 font-semibold">Trọng tâm cần nhớ</h2><ul className="grid gap-1.5">{l.keyPoints.map((k, n) => <li key={n} className="flex gap-2.5"><span aria-hidden className="mt-2.5 size-1.5 shrink-0 rounded-full bg-main" /><Md>{k}</Md></li>)}</ul></Card>}
      <div className={cn(bi && 'bi', vi && 'vi-all')} onClick={e => { if (bi) (e.target as HTMLElement).closest('blockquote')?.classList.toggle('open') }}><Md className={cn('text-[1.04rem] leading-[1.75]', bi && 'leading-[2.1]!')}>{md}</Md></div>
      <div className="mt-10 grid gap-5 border-t pt-6"><NoteBox refId={lid} kind="lesson" sid={sid} title={l.title} /><div className="flex flex-wrap items-center gap-2"><Button v={done ? 'soft' : 'main'} onClick={mark}><Check className="size-4" />{done ? 'Đã học xong' : 'Đánh dấu đã học'}</Button>{l.cid && <Link className={btn()} to={`/luyen?mon=${sid}&chuong=${l.cid}`}>Luyện câu của chương này</Link>}</div>
        <div className="flex justify-between gap-4 text-[.94rem]">{prev ? <Link to={`/hoc/${sid}/${prev.id}`} className="flex items-center gap-2 text-soft hover:text-ink"><ArrowLeft className="size-4 shrink-0" />{prev.title}</Link> : <span />}{next && <Link to={`/hoc/${sid}/${next.id}`} className="flex items-center gap-2 text-right font-medium text-main">{next.title}<ArrowRight className="size-4 shrink-0" /></Link>}</div></div>
    </article>
      {toc.length > 1 && <nav aria-label="Mục lục bài" className="sticky top-8 hidden max-h-[calc(100vh-4rem)] w-56 shrink-0 self-start overflow-y-auto text-sm xl:block"><p className="mb-2 font-semibold">Trong bài</p><ul className="grid gap-0.5">{toc.map(t => <li key={t.id}><a href={'#' + t.id} onClick={e => { e.preventDefault(); document.getElementById(t.id)?.scrollIntoView({ behavior: 'smooth' }) }} className={cn('block rounded-md px-2 py-1.5 transition-colors', cur === t.id ? 'bg-main-soft font-medium text-main' : 'text-soft hover:text-ink')}>{t.t}</a></li>)}</ul></nav>}
    </div></>
}
