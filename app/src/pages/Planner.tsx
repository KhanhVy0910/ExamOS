import { useEffect, useMemo, useRef, useState } from 'react'
import { useLiveQuery } from 'dexie-react-hooks'
import FullCalendar from '@fullcalendar/react'
import dayGrid from '@fullcalendar/daygrid'
import timeGrid from '@fullcalendar/timegrid'
import interaction, { Draggable } from '@fullcalendar/interaction'
import vi from '@fullcalendar/core/locales/vi'
import { Check, GripVertical, Plus } from 'lucide-react'
import { db, daysBetween } from '@/lib/db'
import { chapterShort, useCore } from '@/lib/kb'
import { useExamDates, useHistory, useNow, useSetting, useToday } from '@/lib/hooks'
import { suggest } from '@/lib/plan'
import { cn, dateVi } from '@/lib/util'
import { Button, Card, Dialog, Dot, Page, TabBar, Tabs } from '@/ui/ui'
import { EventDialog, eventColor, newDraft, type Draft } from '@/components/EventDialog'
import { ExamDialog, type ExamItem } from '@/components/ExamDialog'

const mix = (c: string, p = 18) => `color-mix(in srgb, ${c} ${p}%, var(--panel))`
type Item = { key: string; title: string; sub: string; minutes: number; draft: Partial<Draft> }
export default function Planner() {
  const core = useCore(), exams = useExamDates(), today = useToday(), now = useNow(), hist = useHistory(), lessons = useLiveQuery(() => db.lessons.toArray(), []), events = useLiveQuery(() => db.events.toArray(), [])
  const [notes] = useSetting('dayNotes', true), [len] = useSetting('sessionMinutes', 60), [from] = useSetting('dayStart', 6), [to] = useSetting('dayEnd', 24)
  const [draft, setDraft] = useState<Draft | null>(null), [exam, setExam] = useState<{ e?: ExamItem } | null>(null), [day, setDay] = useState<string | null>(null), box = useRef<HTMLDivElement>(null), cal = useRef<FullCalendar>(null), wrap = useRef<HTMLDivElement>(null)
  const missed = useMemo(() => (events || []).filter(e => !e.done && e.end < now).sort((a, b) => b.start - a.start), [events, now])
  const ideas = useMemo<Item[]>(() => {
    if (!exams || !hist || !lessons || !events) return []
    const planned = new Set(events.filter(e => !e.done && e.end >= now).map(e => `${e.kind}|${e.cid ?? e.title}`))
    const own = exams.filter(e => !e.sid && e.date >= today && daysBetween(today, e.date) <= 14).map(e => ({ key: e.id, title: `Ôn ${e.name}`, sub: `Thi sau ${daysBetween(today, e.date)} ngày`, minutes: len, draft: { title: `Ôn ${e.name}`, kind: 'other' as const } }))
    const all: Item[] = [...suggest(core, exams, lessons, hist, today, 14).map(s => ({ key: s.id, title: chapterShort(s.title), sub: `${s.reason}, ${s.days === 0 ? 'thi hôm nay' : `thi sau ${s.days} ngày`}`, minutes: s.minutes, draft: { sid: s.sid, cid: s.cid, kind: s.kind } })), ...own]
    return all.filter(i => !planned.has(`${i.draft.kind}|${i.draft.cid ?? i.draft.title}`))
  }, [core, exams, hist, lessons, events, today, now, len])
  // Kéo từ cột bên vào lịch
  useEffect(() => {
    if (!box.current) return
    const d = new Draggable(box.current, { itemSelector: '[data-drag]', eventData: el => { const x = JSON.parse(el.dataset.drag!); return { title: x.title, duration: { minutes: x.minutes }, backgroundColor: mix(x.color), borderColor: x.color, textColor: 'var(--ink)', extendedProps: { drop: x } } } })
    return () => d.destroy()
  }, [])
  // Thu gọn thanh bên hoặc đổi cỡ cửa sổ thì lịch tự vẽ lại
  useEffect(() => { if (!wrap.current) return; const o = new ResizeObserver(() => cal.current?.getApi().updateSize()); o.observe(wrap.current); return () => o.disconnect() }, [])
  const list = useMemo(() => [
    ...(events || []).map(e => { const c = eventColor(e); return { id: e.id, title: e.title, start: e.start, end: e.end, editable: true, backgroundColor: mix(c), borderColor: c, textColor: 'var(--ink)', classNames: e.done || e.end < now ? ['ghost'] : [], extendedProps: { t: 'study', done: e.done } } }),
    ...(exams || []).map(e => ({ id: 'x-' + e.id, title: `Thi ${e.name}`, start: e.time ? `${e.date}T${e.time}` : e.date, allDay: !e.time, editable: false, backgroundColor: 'var(--red)', borderColor: 'var(--red)', textColor: 'var(--panel)', classNames: e.date < today ? ['ghost'] : [], extendedProps: { t: 'exam', o: 0 } })),
    ...(notes ? core.schedule.days.map(d => ({ id: 'd-' + d.date, title: d.focus, start: d.date, allDay: true, editable: false, classNames: ['note'], textColor: 'var(--soft)', extendedProps: { t: 'note', o: 1 } })) : []),
  ], [events, exams, notes, core, now, today])
  const evening = (d: Date) => { const x = new Date(d); x.setHours(19, 0, 0, 0); return x.getTime() }
  const D = core.schedule.days.find(d => d.date === day)
  const row = (i: Item, extra?: React.ReactNode) => { const color = eventColor({ sid: i.draft.sid ?? null, color: i.draft.color }); return <li key={i.key} data-drag={JSON.stringify({ title: i.title, minutes: i.minutes, color, draft: i.draft })} className="group flex cursor-grab items-start gap-2 rounded-lg border bg-panel p-2.5 transition-colors select-none hover:border-faint active:cursor-grabbing"><GripVertical aria-hidden className="mt-0.5 size-4 shrink-0 text-faint" /><div className="min-w-0 flex-1"><p className="flex items-start gap-2 text-[.92rem] leading-snug font-medium"><Dot color={color} className="mt-1.5" />{i.title}</p><p className="mt-0.5 text-sm text-soft">{i.sub}</p>{extra}</div>{!extra && <Button v="ghost" size="icon" className="size-8 shrink-0" aria-label={`Thêm ${i.title} vào lịch`} onClick={() => setDraft(newDraft(evening(new Date()), i.minutes, i.draft))}><Plus className="size-4" /></Button>}</li> }
  return <Page wide title="Lịch học" sub="Bấm vào ô giờ để thêm buổi, kéo để dời, kéo mép dưới để đổi thời lượng." actions={<><Button onClick={() => setExam({})}>Thêm buổi thi</Button><Button v="main" onClick={() => setDraft(newDraft(evening(new Date()), len))}><Plus className="size-4" />Thêm buổi học</Button></>}>
    <div className="grid items-start gap-5 xl:grid-cols-[minmax(0,1fr)_19rem]">
      <Card className="min-w-0 p-4"><div ref={wrap}><FullCalendar ref={cal} plugins={[dayGrid, timeGrid, interaction]} locale={vi} initialView={localStorage.getItem('examos-view') || 'timeGridWeek'} viewDidMount={v => localStorage.setItem('examos-view', v.view.type)}
        headerToolbar={{ left: 'prev,next today', center: 'title', right: 'dayGridMonth,timeGridWeek,timeGridDay' }} height="max(34rem, calc(100vh - 12.5rem))" nowIndicator slotMinTime={`${from}:00:00`} slotMaxTime={`${to}:00:00`} scrollTime={`${Math.max(from, Math.min(new Date().getHours() - 2, 18))}:00:00`} snapDuration="00:15:00" slotLabelFormat={{ hour: '2-digit', minute: '2-digit', hour12: false }} eventTimeFormat={{ hour: '2-digit', minute: '2-digit', hour12: false }} dayMaxEvents={4} allDayText="Cả ngày" navLinks navLinkDayClick={d => cal.current?.getApi().changeView('timeGridDay', d)}
        eventOrder="o,start,-duration,title" events={list} selectable selectMirror droppable
        select={i => { cal.current?.getApi().unselect(); const m = (i.end.getTime() - i.start.getTime()) / 60_000; setDraft(i.allDay ? newDraft(evening(i.start), len) : newDraft(i.start.getTime(), m <= 30 ? len : m)) }}
        eventClick={i => { const t = i.event.extendedProps.t, id = i.event.id; if (t === 'study') { const e = events?.find(e => e.id === id); if (e) setDraft(e) } else if (t === 'exam') setExam({ e: exams?.find(e => 'x-' + e.id === id) }); else setDay(id.slice(2)) }}
        eventDrop={i => { if (i.event.allDay || !i.event.start) return i.revert(); const o = events?.find(e => e.id === i.event.id); if (o) void db.events.update(o.id, { start: +i.event.start, end: +i.event.start + o.end - o.start }) }}
        eventResize={i => { if (i.event.start && i.event.end) void db.events.update(i.event.id, { start: +i.event.start, end: +i.event.end }) }}
        eventReceive={i => { const x = i.event.extendedProps.drop as { minutes: number; draft: Partial<Draft> }, s = i.event.start!, day = i.event.allDay; i.event.remove(); const d = newDraft(day ? evening(s) : +s, x.minutes, x.draft)
          if (day) return setDraft(d) // thả vào ô ngày: mở hộp để người dùng tự chọn giờ
          if (d.id) void db.events.update(d.id, { start: d.start, end: d.end }); else void db.events.add({ ...d, title: d.title || i.event.title, id: crypto.randomUUID() }) }}
        eventContent={a => <div className="px-1 py-px leading-tight" title={a.event.title}>{a.timeText && <span className="mr-1 text-[.78rem] tabular-nums opacity-80">{a.timeText}</span>}<span className={cn(a.event.extendedProps.t !== 'note' && 'font-medium')}>{a.event.extendedProps.done && <Check aria-label="Đã học" className="mr-0.5 inline size-3.5" />}{a.event.title}</span></div>} /></div></Card>
      <aside ref={box} aria-label="Việc để xếp vào lịch"><Tabs.Root defaultValue="idea"><TabBar items={[{ k: 'idea', t: 'Gợi ý' }, { k: 'wait', t: <>Chờ xếp lại{missed.length > 0 && <span className="ml-1.5 rounded-full bg-warn-soft px-1.5 text-sm text-warn tabular-nums">{missed.length}</span>}</> }]} />
        <Tabs.Content value="idea"><p className="mb-3 text-sm text-soft">Kéo vào lịch nếu muốn. Xếp theo ngày thi và phần còn yếu.</p><ul className="grid gap-2 xl:max-h-[calc(100vh-17rem)] xl:overflow-y-auto">{ideas.map(i => row(i))}</ul>{!ideas.length && events && <p className="text-soft">Mọi gợi ý đã nằm trên lịch.</p>}</Tabs.Content>
        <Tabs.Content value="wait"><p className="mb-3 text-sm text-soft">Buổi đã qua mà chưa đánh dấu học xong. Kéo vào giờ mới để xếp lại.</p><ul className="grid gap-2 xl:max-h-[calc(100vh-17rem)] xl:overflow-y-auto">{missed.map(e => row({ key: e.id, title: e.title, sub: `Lỡ ${dateVi(e.start, { weekday: 'short', day: '2-digit', month: '2-digit' })}`, minutes: (e.end - e.start) / 60_000, draft: e }, <div className="mt-1.5 flex gap-3 text-sm font-medium"><button className="text-main hover:underline" onClick={() => void db.events.update(e.id, { done: true })}>Đã học rồi</button><button className="text-main hover:underline" onClick={() => setDraft({ ...e, start: evening(new Date()), end: evening(new Date()) + e.end - e.start })}>Chọn giờ</button><button className="text-soft hover:underline" onClick={() => void db.events.delete(e.id)}>Bỏ</button></div>))}</ul>{!missed.length && <p className="text-soft">Không có buổi nào bị lỡ.</p>}</Tabs.Content></Tabs.Root></aside>
    </div>
    {draft && <EventDialog draft={draft} onClose={() => setDraft(null)} />}
    {exam && <ExamDialog exam={exam.e} date={today} onClose={() => setExam(null)} />}
    <Dialog open={!!D} onOpenChange={o => !o && setDay(null)} title={D ? dateVi(D.date, { weekday: 'long', day: 'numeric', month: 'long' }) : ''} desc="Ghi chú từ kế hoạch ôn trong tệp Excel của bạn">{D && <><p className="mb-3 text-lg font-semibold">{D.focus}</p><dl className="grid gap-3">{[['Ban ngày', D.main], ['Buổi tối', D.evening], ['Ghi chú', D.notes]].map(([t, x]) => x && <div key={t}><dt className="text-sm text-soft">{t}</dt><dd>{x}</dd></div>)}</dl><Button v="main" className="mt-5" onClick={() => { const t = evening(new Date(D.date + 'T00:00:00')); setDay(null); setDraft(newDraft(t, len)) }}>Thêm buổi học vào ngày này</Button></>}</Dialog>
  </Page>
}
