import { Link } from 'react-router'
import { useLiveQuery } from 'dexie-react-hooks'
import { ArrowRight } from 'lucide-react'
import { db, daysBetween } from '@/lib/db'
import { subjectColor, useCore } from '@/lib/kb'
import { useExamDates, useToday } from '@/lib/hooks'
import { Bar, Card, Dot, Page, Section } from '@/ui/ui'
import { pct } from '@/lib/util'
export default function Learn() {
  const { subjects, lessons } = useCore(), prog = useLiveQuery(() => db.lessons.toArray(), []) || [], dates = useExamDates() || [], today = useToday()
  const next = (sid: string) => dates.find(d => d.sid === sid && d.date >= today)
  const last = [...prog].sort((a, b) => b.at - a.at).slice(0, 3).map(p => ({ p, l: lessons.find(l => l.id === p.lessonId) })).filter(x => x.l)
  const sorted = [...subjects].sort((a, b) => (next(a.id)?.date || '9').localeCompare(next(b.id)?.date || '9'))
  return <Page title="Bài học" sub="Xếp theo ngày thi gần nhất.">
    {last.length > 0 && <Section title="Đọc gần đây" className="mb-8"><div className="grid gap-3 md:grid-cols-3">{last.map(({ p, l }) => <Link key={l!.id} to={`/hoc/${l!.sid}/${l!.id}`} className="group flex items-center gap-3 rounded-xl border bg-panel p-4 transition hover:border-faint"><Dot color={subjectColor(l!.sid)} /><span className="min-w-0 flex-1"><span className="block truncate font-medium">{l!.title}</span><span className="text-sm text-soft">{p.status === 'done' ? 'Đã học' : 'Đang đọc'}</span></span><ArrowRight className="size-4 text-faint transition group-hover:translate-x-0.5" /></Link>)}</div></Section>}
    <div className="grid gap-4 md:grid-cols-2">{sorted.map(s => {
      const L = lessons.filter(l => l.sid === s.id && !l.overview), done = prog.filter(p => p.sid === s.id && p.status === 'done' && L.some(l => l.id === p.lessonId)).length, e = next(s.id), d = e && daysBetween(today, e.date)
      return <Link key={s.id} to={`/hoc/${s.id}`}><Card className="h-full p-5 transition hover:-translate-y-0.5 hover:border-faint"><div className="flex items-start justify-between gap-3"><h2 className="text-lg font-semibold"><Dot color={subjectColor(s.id)} className="mr-2.5 size-3" />{s.name}</h2>{d != null && <span className={d <= 3 ? 'font-semibold whitespace-nowrap text-red' : 'whitespace-nowrap text-soft'}>{d === 0 ? 'Thi hôm nay' : `Còn ${d} ngày`}</span>}</div><p className="mt-1 text-soft">{s.lessons} bài, {s.questions} câu hỏi, {s.cards} thẻ, {s.formulas} công thức</p><div className="mt-5 flex items-center gap-3"><Bar value={pct(done, L.length)} color={subjectColor(s.id)} className="flex-1" label={`Đã học ${done} trên ${L.length} bài`} /><span className="text-sm text-soft tabular-nums">{done}/{L.length}</span></div></Card></Link>
    })}</div>
  </Page>
}
