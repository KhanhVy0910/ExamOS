import { useState } from 'react'
import { db, uid } from '@/lib/db'
import { useCore } from '@/lib/kb'
import type { useExamDates } from '@/lib/hooks'
import { Button, Dialog, Field, input, Select } from '@/ui/ui'
export type ExamItem = NonNullable<ReturnType<typeof useExamDates>>[number]
export const EXAM_TYPE: Record<string, string> = { cuoi_ky: 'Cuối kỳ', giua_ky: 'Giữa kỳ', khac: 'Khác' }
/** Thêm hoặc sửa buổi thi. Lịch gốc không bị đổi, bản sửa lưu riêng trong trình duyệt. */
export function ExamDialog({ exam, date, onClose }: { exam?: ExamItem; date?: string; onClose: () => void }) {
  const { subjects } = useCore(), [f, set] = useState({ name: exam?.name || '', sid: exam?.sid || '', type: exam?.type || 'cuoi_ky', date: exam?.date || date || '', time: exam?.time || '' })
  const save = async () => { await db.examDates.put({ id: exam?.id || 'own-' + uid(), name: f.name.trim(), sid: f.sid || null, type: f.type, date: f.date, time: f.time || null }); onClose() }
  return <Dialog open onOpenChange={o => !o && onClose()} title={exam ? 'Buổi thi' : 'Thêm buổi thi'} desc={exam?.plan || undefined}><form className="grid gap-4" onSubmit={e => { e.preventDefault(); void save() }}>
    <Field label="Môn trong ExamOS" hint="Gắn môn để có đếm ngược và gợi ý chương cho môn đó."><Select value={f.sid} onChange={e => { const s = subjects.find(s => s.id === e.target.value); set({ ...f, sid: e.target.value, name: s && (!f.name || subjects.some(x => x.name === f.name)) ? s.name : f.name }) }}><option value="">Môn khác, chỉ có lịch thi</option>{subjects.map(s => <option key={s.id} value={s.id}>{s.name}</option>)}</Select></Field>
    <Field label="Tên hiển thị"><input required className={input} value={f.name} onChange={e => set({ ...f, name: e.target.value })} /></Field>
    <div className="grid gap-3 sm:grid-cols-3"><Field label="Ngày thi"><input required type="date" className={input} value={f.date} onChange={e => set({ ...f, date: e.target.value })} /></Field><Field label="Giờ thi (nếu biết)"><input type="time" className={input} value={f.time} onChange={e => set({ ...f, time: e.target.value })} /></Field><Field label="Loại"><Select value={f.type} onChange={e => set({ ...f, type: e.target.value })}>{Object.entries(EXAM_TYPE).map(([k, t]) => <option key={k} value={k}>{t}</option>)}</Select></Field></div>
    <div className="flex flex-wrap gap-2">{exam?.changed && <Button onClick={() => void db.examDates.delete(exam.id).then(onClose)}>Về lịch gốc</Button>}{exam && <Button v="ghost" onClick={() => void (exam.own ? db.examDates.delete(exam.id) : db.examDates.put({ id: exam.id, name: exam.name, sid: exam.sid, type: exam.type, date: exam.date, time: exam.time, hidden: true })).then(onClose)}>{exam.own ? 'Xóa buổi thi' : 'Ẩn khỏi lịch'}</Button>}<Button type="submit" v="main" className="ml-auto" disabled={!f.name.trim()}>Lưu</Button></div>
  </form></Dialog>
}
