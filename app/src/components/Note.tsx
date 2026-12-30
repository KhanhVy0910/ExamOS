import { useEffect, useRef, useState } from 'react'
import { StickyNote } from 'lucide-react'
import { db, type Note } from '@/lib/db'
import { input } from '@/ui/ui'
/** Ghi chú tự lưu sau 0,6 giây và khi rời trang. */
export function NoteBox({ refId, kind, sid, title }: { refId: string; kind: Note['kind']; sid: string; title: string }) {
  const [text, set] = useState<string | null>(null), [open, setOpen] = useState(false), [saved, setSaved] = useState(false), dirty = useRef<string | null>(null)
  const save = () => { const t = dirty.current; if (t == null) return; dirty.current = null; void (t.trim() ? db.notes.put({ id: refId, ref: refId, kind, sid, title, text: t, at: Date.now() }) : db.notes.delete(refId)).then(() => setSaved(true)) }
  const s = useRef(save); s.current = save
  useEffect(() => { let on = true; void db.notes.get(refId).then(n => { if (on) { set(n?.text || ''); setOpen(!!n) } }); const f = () => s.current(); addEventListener('pagehide', f); return () => { on = false; f(); removeEventListener('pagehide', f) } }, [refId])
  useEffect(() => { if (dirty.current == null) return; const t = setTimeout(() => s.current(), 600); return () => clearTimeout(t) }, [text])
  if (text == null) return null
  if (!open) return <button type="button" onClick={() => setOpen(true)} className="inline-flex items-center gap-2 text-sm font-medium text-soft hover:text-ink"><StickyNote className="size-4" />Thêm ghi chú</button>
  return <label className="block"><span className="mb-1 flex items-center justify-between text-sm font-medium"><span>Ghi chú của bạn</span><span aria-live="polite" className="font-normal text-faint">{saved ? 'Đã lưu' : ''}</span></span><textarea value={text} onChange={e => { dirty.current = e.target.value; setSaved(false); set(e.target.value) }} rows={3} placeholder="Mẹo nhớ, chỗ hay nhầm…" className={input + ' h-auto py-2'} /></label>
}
