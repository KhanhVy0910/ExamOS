import { useRef, useState } from 'react'
import { useLiveQuery } from 'dexie-react-hooks'
import { Download, Upload } from 'lucide-react'
import { countBackup, exportAll, parseBackup, restore, wipe, type Backup } from '@/lib/backup'
import { db, isoDate } from '@/lib/db'
import { profileKey } from '@/lib/profiles'
import { Button, Card, Dialog, input, Section } from '@/ui/ui'
export async function downloadBackup() {
  const b = await exportAll(), url = URL.createObjectURL(new Blob([JSON.stringify(b)], { type: 'application/json' })), a = document.createElement('a')
  a.href = url; a.download = `examos-sao-luu-${isoDate(new Date())}.json`; a.click(); setTimeout(() => URL.revokeObjectURL(url), 10_000)
  localStorage.setItem(profileKey('examos-backup'), String(Date.now()))
}
/** Sao lưu, khôi phục, xóa. Khôi phục luôn cho xem nội dung tệp trước khi ghi. */
export function DataSection() {
  const file = useRef<HTMLInputElement>(null), [b, setB] = useState<Backup | null>(null), [err, setErr] = useState(''), [msg, setMsg] = useState(''), [mode, setMode] = useState<'merge' | 'replace'>('merge'), [del, setDel] = useState(false), [word, setWord] = useState(''), [busy, setBusy] = useState(false)
  const cur = useLiveQuery(async () => countBackup(await exportAll()), []), last = Number(localStorage.getItem(profileKey('examos-backup'))) || 0
  const read = async (f?: File) => { setErr(''); setMsg(''); if (!f) return; try { setB(parseBackup(await f.text())); setMode('merge') } catch (e) { setErr((e as Error).message) } if (file.current) file.current.value = '' }
  const run = async () => { if (!b) return; setBusy(true); try { await restore(b, mode); setMsg('Đã khôi phục dữ liệu.'); setB(null) } catch (e) { setErr('Không khôi phục được, dữ liệu cũ vẫn giữ nguyên. ' + (e as Error).message); setB(null) } finally { setBusy(false) } }
  const list = (L: { t: string; label: string; n: number }[]) => <ul className="grid gap-x-6 gap-y-1 sm:grid-cols-2">{L.map(x => <li key={x.t} className="flex justify-between gap-3"><span className="text-soft">{x.label}</span><b className="font-medium tabular-nums">{x.n.toLocaleString('vi-VN')}</b></li>)}</ul>
  return <Section title="Dữ liệu của bạn"><Card className="grid gap-4 p-5"><p className="text-soft">Tiến độ nằm trong trình duyệt này. Xóa dữ liệu duyệt web hoặc đổi trình duyệt sẽ mất, nên hãy sao lưu định kỳ.</p>{cur && (cur.length ? list(cur) : <p className="text-soft">Chưa có dữ liệu nào để sao lưu.</p>)}
    <div className="flex flex-wrap items-center gap-2"><Button v="main" onClick={() => void downloadBackup().then(() => setMsg('Đã tạo tệp sao lưu trong thư mục Tải xuống.'))}><Download className="size-4" />Tải bản sao lưu</Button><Button onClick={() => file.current?.click()}><Upload className="size-4" />Khôi phục từ tệp</Button><input ref={file} type="file" accept=".json,application/json" className="hidden" aria-label="Tệp sao lưu" onChange={e => void read(e.target.files?.[0])} /><Button v="ghost" className="ml-auto" onClick={() => { setDel(true); setWord('') }}>Xóa toàn bộ</Button></div>
    <p className="text-sm text-faint">{last ? `Sao lưu gần nhất: ${new Date(last).toLocaleString('vi-VN')}` : 'Chưa sao lưu lần nào.'}</p>{msg && <p role="status" className="text-ok">{msg}</p>}{err && <p role="alert" className="text-red">{err}</p>}</Card>
    <Dialog open={!!b} onOpenChange={o => !o && setB(null)} title="Khôi phục dữ liệu" desc={b ? `Tệp tạo lúc ${new Date(b.createdAt).toLocaleString('vi-VN')}` : undefined}>{b && <><h3 className="mb-1.5 font-medium">Trong tệp</h3>{list(countBackup(b))}{!!cur?.length && <><h3 className="mt-4 mb-1.5 font-medium">Đang có trên máy</h3>{list(cur)}</>}
      <fieldset className="my-5 grid gap-2"><legend className="sr-only">Cách khôi phục</legend>{([['merge', 'Gộp vào dữ liệu đang có', 'Bản ghi trùng thì giữ bản mới hơn.'], ['replace', 'Thay toàn bộ', 'Dữ liệu đang có bị xóa và thay bằng tệp này.']] as const).map(([k, t, d]) => <label key={k} className="flex cursor-pointer gap-3 rounded-lg border p-3 has-checked:border-main has-checked:bg-main-soft"><input type="radio" name="mode" className="mt-1 accent-(--main)" checked={mode === k} onChange={() => setMode(k)} /><span><span className="block font-medium">{t}</span><span className="text-sm text-soft">{d}</span></span></label>)}</fieldset>
      <div className="flex justify-end gap-2"><Button onClick={() => setB(null)}>Hủy</Button><Button v={mode === 'replace' ? 'red' : 'main'} disabled={busy} onClick={() => void run()}>{mode === 'replace' ? 'Thay toàn bộ' : 'Gộp dữ liệu'}</Button></div></>}</Dialog>
    <Dialog open={del} onOpenChange={setDel} title="Xóa toàn bộ dữ liệu cá nhân?" desc="Mất hết lượt làm bài, lịch, ghi chú và cài đặt trên máy này. Kiến thức các môn không bị ảnh hưởng."><label className="block text-sm">Gõ <b>XOA</b> để xác nhận<input className={input + ' mt-1'} value={word} onChange={e => setWord(e.target.value)} /></label><div className="mt-4 flex justify-end gap-2"><Button onClick={() => void downloadBackup()}>Sao lưu trước</Button><Button v="red" disabled={word.trim().toUpperCase() !== 'XOA'} onClick={() => void wipe(db).then(() => { setDel(false); setMsg('Đã xóa dữ liệu.') })}>Xóa</Button></div></Dialog>
  </Section>
}
