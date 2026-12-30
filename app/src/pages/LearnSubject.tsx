import { Link, useParams } from 'react-router'
import { useLiveQuery } from 'dexie-react-hooks'
import { ChevronRight, CircleCheck, Circle, CircleDot } from 'lucide-react'
import { db } from '@/lib/db'
import { subjectColor, useCore } from '@/lib/kb'
import { useHistory } from '@/lib/hooks'
import { btn, Card, Dot, Page } from '@/ui/ui'
import { pct } from '@/lib/util'
export default function LearnSubject() {
  const { sid = '' } = useParams(), { subjects, lessons, chapters } = useCore(), s = subjects.find(s => s.id === sid)
  const prog = useLiveQuery(() => db.lessons.where('sid').equals(sid).toArray(), [sid]) || [], hist = useHistory([sid])
  if (!s) throw new Response('', { status: 404 })
  const L = lessons.filter(l => l.sid === sid).sort((a, b) => +b.overview - +a.overview || a.order - b.order), st = new Map(prog.map(p => [p.lessonId, p.status]))
  const acc = (cid: string | null) => { let n = 0, p = 0; hist?.forEach(h => { const a = h[h.length - 1]; if (a.cid === cid) { n++; p += a.score } }); return { n, p } }
  return <Page title={<><Dot color={subjectColor(sid)} className="mr-3 size-3.5" />{s.name}</>} sub={<Link to="/hoc" className="hover:text-ink">Tất cả môn</Link>} actions={<><Link className={btn()} to={`/on?mon=${sid}`}>Ôn thẻ</Link><Link className={btn('main')} to={`/luyen?mon=${sid}`}>Luyện câu hỏi</Link></>}>
    <Card className="divide-y overflow-hidden">{L.map(l => {
      const c = chapters.find(c => c.id === l.cid), x = st.get(l.id), a = acc(l.cid), I = x === 'done' ? CircleCheck : x ? CircleDot : Circle
      return <Link key={l.id} to={`/hoc/${sid}/${l.id}`} className="flex items-center gap-4 px-5 py-4 transition-colors hover:bg-sunk"><I className={x === 'done' ? 'size-5 shrink-0 text-ok' : x ? 'size-5 shrink-0 text-main' : 'size-5 shrink-0 text-faint'} aria-label={x === 'done' ? 'Đã học' : x ? 'Đang đọc' : 'Chưa học'} /><span className="min-w-0 flex-1"><span className="block font-medium">{l.title}</span><span className="text-sm text-soft">{l.minutes} phút đọc{c && `, ${c.questions} câu hỏi`}{c && c.past > 0 && `, ${c.past} câu từng ra đề`}</span></span>{l.cid && a.n > 0 && <span className="text-sm whitespace-nowrap text-soft">Đúng {pct(a.p, a.n)}% của {a.n} câu</span>}<ChevronRight className="size-4 shrink-0 text-faint" /></Link>
    })}</Card>
  </Page>
}
