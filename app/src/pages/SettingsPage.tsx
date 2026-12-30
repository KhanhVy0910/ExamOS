import { useState } from 'react'
import { useLiveQuery } from 'dexie-react-hooks'
import { db } from '@/lib/db'
import { subjectColor, useCore } from '@/lib/kb'
import { useExamDates, useSetting, useToday } from '@/lib/hooks'
import { applyTheme, applyZoom, getTheme, getZoom, type Theme } from '@/lib/theme'
import { cn, dateVi } from '@/lib/util'
import { Badge, Button, Card, Dot, Field, Page, Section, Segmented, Select, Toggle } from '@/ui/ui'
import { DataSection } from '@/components/DataSection'
import { EXAM_TYPE, ExamDialog, type ExamItem } from '@/components/ExamDialog'
const H = (n: number) => `${String(n).padStart(2, '0')}:00`
function Num({ k, init, label, hint, opts, unit }: { k: string; init: number; label: string; hint?: string; opts: number[]; unit: string }) { const [v, set] = useSetting(k, init); return <Field label={label} hint={hint}><Select value={v} onChange={e => set(+e.target.value)}>{opts.map(o => <option key={o} value={o}>{o ? `${o} ${unit}` : 'Không đặt'}</option>)}</Select></Field> }
export default function SettingsPage() {
  const exams = useExamDates() || [], today = useToday(), base = useCore().schedule.exams, own = useLiveQuery(() => db.examDates.toArray(), []) || [], [edit, setEdit] = useState<{ e?: ExamItem } | null>(null)
  const [theme, setTheme] = useState<Theme>(getTheme), [zoom, setZoom] = useState(String(getZoom())), [notes, setNotes] = useSetting('dayNotes', true), [a, setA] = useSetting('dayStart', 6), [b, setB] = useSetting('dayEnd', 24)
  const hidden = own.filter(o => o.hidden).map(o => base.find(x => x.id === o.id)).filter(x => !!x)
  return <Page title="Cài đặt" sub="Mọi thay đổi được lưu ngay trên máy này."><div className="grid max-w-3xl gap-9">
    <Section title="Giao diện"><Card className="grid gap-5 p-5"><div><p className="mb-1.5 text-sm font-medium">Màu nền</p><Segmented<Theme> label="Màu nền" value={theme} onChange={t => { setTheme(t); applyTheme(t) }} items={[{ k: 'light', t: 'Sáng' }, { k: 'dark', t: 'Tối' }, { k: 'system', t: 'Theo máy' }]} /></div><div><p className="mb-1.5 text-sm font-medium">Cỡ chữ</p><Segmented label="Cỡ chữ" value={zoom} onChange={z => { setZoom(z); applyZoom(+z) }} items={[{ k: '0.9', t: 'Nhỏ' }, { k: '1', t: 'Vừa' }, { k: '1.1', t: 'Lớn' }, { k: '1.2', t: 'Rất lớn' }]} /></div></Card></Section>
    <Section title="Mục tiêu"><Card className="grid gap-5 p-5 sm:grid-cols-3"><Num k="goalMinutes" init={120} label="Học mỗi ngày" opts={[0, 30, 60, 90, 120, 180, 240, 300, 360]} unit="phút" /><Num k="goalQuestions" init={40} label="Làm mỗi ngày" opts={[0, 10, 20, 40, 60, 80, 100]} unit="câu" /><Num k="newCards" init={20} label="Thẻ mới mỗi lần ôn" opts={[0, 5, 10, 20, 30, 50]} unit="thẻ" /></Card></Section>
    <Section title="Lịch học"><Card className="grid gap-5 p-5 sm:grid-cols-3"><Field label="Lịch bắt đầu từ"><Select value={a} onChange={e => setA(+e.target.value)}>{[0, 5, 6, 7, 8, 9, 12].map(h => <option key={h} value={h}>{H(h)}</option>)}</Select></Field><Field label="Lịch kết thúc lúc"><Select value={b} onChange={e => setB(+e.target.value)}>{[18, 20, 22, 23, 24].map(h => <option key={h} value={h}>{H(h)}</option>)}</Select></Field><Num k="sessionMinutes" init={60} label="Buổi mới dài" opts={[30, 45, 60, 90, 120, 180]} unit="phút" /><div className="sm:col-span-3"><Toggle on={notes} onChange={setNotes}>Hiện kế hoạch ôn từng ngày (từ tệp Excel) trên lịch</Toggle></div></Card></Section>
    <Section title="Lịch thi" more={<Button size="sm" onClick={() => setEdit({})}>Thêm buổi thi</Button>}><Card className="divide-y overflow-hidden">{exams.map(e => <button key={e.id} onClick={() => setEdit({ e })} className="flex w-full items-center gap-3 px-5 py-3 text-left transition-colors hover:bg-sunk"><Dot color={e.sid ? subjectColor(e.sid) : 'var(--s-other)'} /><span className={cn('min-w-0 flex-1 font-medium', e.date < today && 'text-soft')}>{e.name} <span className="font-normal text-soft">{EXAM_TYPE[e.type]?.toLowerCase()}</span></span>{e.date < today && <Badge>Đã thi</Badge>}{(e.own || e.changed) && <Badge tone="main">{e.own ? 'Bạn thêm' : 'Đã sửa'}</Badge>}<span className="text-soft tabular-nums">{dateVi(e.date, { weekday: 'short', day: '2-digit', month: '2-digit' })}{e.time && ` ${e.time}`}</span></button>)}</Card>{hidden.length > 0 && <p className="mt-3 text-sm text-soft">Đang ẩn: {hidden.map(h => <button key={h.id} className="mr-3 font-medium text-main hover:underline" onClick={() => void db.examDates.delete(h.id)}>{h.name} (hiện lại)</button>)}</p>}</Section>
    <DataSection />
  </div>{edit && <ExamDialog exam={edit.e} onClose={() => setEdit(null)} />}</Page>
}
