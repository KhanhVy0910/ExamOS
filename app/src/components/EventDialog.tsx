import { useState } from 'react'
import { useNavigate } from 'react-router'
import { useLiveQuery } from 'dexie-react-hooks'
import { db, isoDate, uid, type StudyEvent } from '@/lib/db'
import { chapterShort, subjectColor, useCore } from '@/lib/kb'
import { KIND_LABEL, kindLink, weekly } from '@/lib/plan'
import { cn } from '@/lib/util'
import { Button, Dialog, Field, input, Select, Toggle } from '@/ui/ui'
export type Draft = Omit<StudyEvent, 'id'> & { id?: string }
export const newDraft = (start: number, minutes: number, p: Partial<Draft> = {}): Draft => ({ title: '', sid: null, cid: null, kind: 'practice', note: '', done: false, series: null, color: null, ...p, start, end: start + minutes * 60_000 })
const hm = (t: number) => new Date(t).toTimeString().slice(0, 5)
const COLORS = ['ce', 'cn', 'is', 'os', 'ktpm', 'ttud', 'tthcm', 'jp', 'other'], CNAME = ['Cam', 'Xanh dương', 'Tím', 'Xanh ngọc', 'Hồng', 'Xanh lá', 'Vàng', 'Đỏ', 'Xám']
export const eventColor = (e: Pick<StudyEvent, 'sid' | 'color'>) => e.color || (e.sid ? subjectColor(e.sid) : 'var(--s-other)')
export function EventDialog({ draft, onClose }: { draft: Draft; onClose: () => void }) {
  const { subjects, chapters } = useCore(), nav = useNavigate(), [e, set] = useState(draft), [date, setDate] = useState(isoDate(draft.start)), [a, setA] = useState(hm(draft.start)), [b, setB] = useState(hm(draft.end)), [rep, setRep] = useState(false), [times, setTimes] = useState('4')
  const at = (t: string) => new Date(`${date}T${t || '00:00'}:00`), start = at(a).getTime(), end0 = at(b), ok = !!date && !!a && !!b && a !== b
  if (end0.getTime() <= start) end0.setDate(end0.getDate() + 1) // học qua nửa đêm
  const end = end0.getTime(), C = chapters.filter(c => c.sid === e.sid), auto = [KIND_LABEL[e.kind], C.find(c => c.id === e.cid) ? chapterShort(C.find(c => c.id === e.cid)!.title) : subjects.find(s => s.id === e.sid)?.short].filter(Boolean).join(': ')
  const clash = useLiveQuery(async () => ok ? (await db.events.where('start').below(end).toArray()).filter(x => x.id !== e.id && x.end > start) : [], [start, end, ok, e.id]) || []
  const save = async (p: Partial<Draft> = {}) => {
    if (!ok) return
    const base = { ...e, ...p, title: e.title.trim() || auto, start, end }
    if (e.id) await db.events.put(base as StudyEvent)
    else { const series = rep ? uid() : null; await db.events.bulkAdd(weekly(start, end, rep ? +times || 1 : 1).map(t => ({ ...base, ...t, id: uid(), series }))) }
    onClose()
  }
  const link = kindLink(e, chapters)
  return <Dialog open onOpenChange={o => !o && onClose()} title={e.id ? 'Buổi học' : 'Thêm buổi học'}><form className="grid gap-4" onSubmit={x => { x.preventDefault(); void save() }}>
    <div className="grid gap-3 sm:grid-cols-2"><Field label="Việc"><Select value={e.kind} onChange={x => set({ ...e, kind: x.target.value as Draft['kind'] })}>{Object.entries(KIND_LABEL).map(([k, t]) => <option key={k} value={k}>{t}</option>)}</Select></Field>
      <Field label="Môn"><Select value={e.sid || ''} onChange={x => set({ ...e, sid: x.target.value || null, cid: null })}><option value="">Không gắn môn</option>{subjects.map(s => <option key={s.id} value={s.id}>{s.short}</option>)}</Select></Field></div>
    {C.length > 0 && <Field label="Chương"><Select value={e.cid || ''} onChange={x => set({ ...e, cid: x.target.value || null })}><option value="">Cả môn</option>{C.map(c => <option key={c.id} value={c.id}>{chapterShort(c.title)}</option>)}</Select></Field>}
    <Field label="Tên buổi"><input className={input} value={e.title} placeholder={auto} onChange={x => set({ ...e, title: x.target.value })} /></Field>
    <div className="grid grid-cols-2 gap-3 sm:grid-cols-[1.4fr_1fr_1fr]"><div className="col-span-2 sm:col-span-1"><Field label="Ngày"><input required type="date" className={input} value={date} onChange={x => setDate(x.target.value)} /></Field></div><Field label="Từ"><input required type="time" className={input} value={a} onChange={x => setA(x.target.value)} /></Field><Field label="Đến"><input required type="time" className={input} value={b} onChange={x => setB(x.target.value)} /></Field></div>
    {clash.length > 0 && <p className="text-sm text-warn">Trùng giờ với {clash.map(c => c.title).join(', ')}. Vẫn lưu được.</p>}
    <fieldset><legend className="mb-1.5 text-sm font-medium">Màu</legend><div className="flex flex-wrap items-center gap-2"><button type="button" aria-pressed={!e.color} onClick={() => set({ ...e, color: null })} className={cn('h-8 rounded-lg border px-2.5 text-sm', !e.color && 'border-main bg-main-soft font-medium text-main')}>Theo môn</button>{COLORS.map((c, i) => { const v = `var(--s-${c})`; return <button key={c} type="button" aria-label={CNAME[i]} aria-pressed={e.color === v} onClick={() => set({ ...e, color: v })} className={cn('size-7 rounded-full', e.color === v && 'ring-2 ring-ink ring-offset-2 ring-offset-panel')} style={{ background: v }} /> })}</div></fieldset>
    <Field label="Ghi chú"><textarea rows={2} className={input + ' h-auto py-2'} value={e.note} onChange={x => set({ ...e, note: x.target.value })} /></Field>
    {!e.id && <div className="flex flex-wrap items-center gap-3"><Toggle on={rep} onChange={setRep}>Lặp lại hằng tuần</Toggle>{rep && <label className="flex items-center gap-2 text-sm">trong <input type="number" min={2} max={20} className={input + ' w-18'} value={times} onChange={x => setTimes(x.target.value)} /> tuần</label>}</div>}
    <div className="flex flex-wrap items-center gap-2 border-t pt-4">{e.id && <><Button v="ghost" onClick={() => void db.events.delete(e.id!).then(onClose)}>Xóa</Button>{e.series && <Button v="ghost" onClick={() => void db.events.where('series').equals(e.series!).filter(x => x.start >= draft.start).delete().then(onClose)}>Xóa từ buổi này về sau</Button>}<Button onClick={() => void save({ done: !e.done })}>{e.done ? 'Chưa học xong' : 'Đã học xong'}</Button>{link && <Button onClick={() => nav(link)}>Mở phần học</Button>}</>}<Button type="submit" v="main" className="ml-auto" disabled={!ok}>{e.id ? 'Lưu' : 'Thêm vào lịch'}</Button></div>
  </form></Dialog>
}
