import { FileText } from 'lucide-react'
import { useCore } from '@/lib/kb'
import type { Ref } from '@/lib/types'
const pages = (p: number[]) => { const o: string[] = []; for (let i = 0; i < p.length; i++) { let j = i; while (p[j + 1] === p[j] + 1) j++; o.push(i === j ? `${p[i]}` : `${p[i]}–${p[j]}`); i = j } return o.join(', ') }
/** Nguồn: mở đúng trang trong tệp PDF gốc trên máy. */
export function Refs({ refs, label = 'Xem bài giảng' }: { refs: Ref[]; label?: string }) {
  const { sources } = useCore(), L = refs.filter(r => sources[r.s])
  if (!L.length) return null
  return <div className="flex flex-wrap items-center gap-x-3 gap-y-1 text-sm text-soft"><span>{label}:</span>{L.map((r, i) => {
    const s = sources[r.s], t = <><FileText className="size-3.5 shrink-0" /><span className="max-w-[18rem] truncate">{s.name.replace(/\.\w+$/, '')}</span>{r.p.length > 0 && <span className="whitespace-nowrap">tr. {pages(r.p)}</span>}</>
    return s.url ? <a key={i} href={s.url + (r.p.length ? `#page=${r.p[0]}` : '')} target="_blank" rel="noreferrer" title={s.name} className="inline-flex items-center gap-1 text-main underline-offset-3 hover:underline">{t}</a> : <span key={i} title={s.name} className="inline-flex items-center gap-1">{t}</span>
  })}</div>
}
