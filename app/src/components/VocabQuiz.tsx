import { useEffect, useState } from 'react'
import { useSubjectData } from '@/lib/kb'
import { useStudyTimer } from '@/lib/hooks'
import type { Card as C } from '@/lib/types'
import { cn, shuffled } from '@/lib/util'
import { Button, Card, Select } from '@/ui/ui'
import { Md } from './Md'

type Mode = 'doc' | 'nghia'
type Q = { card: C; options: string[] }
/** Trắc nghiệm từ vựng: nhìn từ, chọn cách đọc hoặc chọn nghĩa. */
export function VocabQuiz({ mode, cid }: { mode: Mode; cid: string }) {
  const all = useSubjectData('jp').cards, val = (c: C) => mode === 'doc' ? c.jp!.r : c.jp!.m
  // Hỏi cách đọc chỉ có nghĩa khi cách viết khác cách đọc (kanji, chữ viết tắt)
  const pool = all.filter(c => c.jp && val(c) && (mode === 'nghia' || c.jp.w !== c.jp.r && /[\u4e00-\u9fff々]|[A-Za-z]{2}/.test(c.jp.w))), cards = pool.filter(c => !cid || c.cid === cid)
  const [n, setN] = useState(20), [run, setRun] = useState<Q[] | null>(null), [i, setI] = useState(0), [picked, setPicked] = useState<string | null>(null), [wrong, setWrong] = useState<C[]>([])
  const q = run?.[i]
  useStudyTimer('jp', 'review', !!q)
  const start = (list: C[]) => {
    setRun(shuffled(list).slice(0, n || list.length).map(card => {
      const v = val(card), rest = [...new Set(shuffled(pool).map(val))].filter(x => x !== v)
      // Cách đọc nhiễu ưu tiên dài gần bằng đáp án để không đoán được qua độ dài
      if (mode === 'doc') rest.sort((a, b) => Math.abs(a.length - v.length) - Math.abs(b.length - v.length))
      return { card, options: shuffled([v, ...rest.slice(0, 3)]) }
    }))
    setI(0); setPicked(null); setWrong([])
  }
  const pick = (o: string) => { if (!q || picked != null) return; setPicked(o); if (o !== val(q.card)) setWrong(w => [...w, q.card]) }
  const next = () => { setI(i + 1); setPicked(null) }
  useEffect(() => {
    if (!q) return
    const f = (e: KeyboardEvent) => { if (/TEXTAREA|INPUT|SELECT|BUTTON/.test((e.target as HTMLElement).tagName)) return; if (picked != null && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); next() } else if (q.options[+e.key - 1]) pick(q.options[+e.key - 1]) }
    addEventListener('keydown', f); return () => removeEventListener('keydown', f)
  })
  if (!cards.length) return <Card className="p-6 text-soft">Phần này chưa có từ để kiểm tra.</Card>
  if (!run) return <Card className="flex flex-wrap items-center gap-4 p-6"><p className="mr-auto"><b className="font-num text-3xl font-bold tabular-nums">{cards.length}</b> từ. {mode === 'doc' ? 'Nhìn từ, chọn cách đọc.' : 'Nhìn từ, chọn nghĩa.'}</p><Select className="w-32" value={n} onChange={e => setN(+e.target.value)} aria-label="Số từ">{[10, 20, 40].map(x => <option key={x} value={x}>{x} từ</option>)}<option value={0}>Tất cả</option></Select><Button v="main" onClick={() => start(cards)}>Bắt đầu</Button></Card>
  if (!q) return <Card className="grid gap-4 p-6"><p className="text-lg">Đúng <b>{run.length - wrong.length}</b> trên {run.length} từ.</p>{wrong.length > 0 && <ul className="grid gap-1.5">{wrong.map(c => <li key={c.id}><b>{c.jp!.w}</b>　{c.jp!.r}　<span className="text-soft">{c.jp!.m}</span></li>)}</ul>}<div className="flex flex-wrap gap-2">{wrong.length > 0 && <Button v="main" onClick={() => start(wrong)}>Làm lại {wrong.length} từ sai</Button>}<Button onClick={() => setRun(null)}>Xong</Button></div></Card>
  const right = val(q.card)
  return <div className="mx-auto max-w-2xl"><div className="mb-3 flex justify-between text-sm text-soft"><span>Từ {i + 1}/{run.length}</span><button className="font-medium hover:text-ink" onClick={() => setRun(null)}>Dừng</button></div>
    <Card className="p-8 text-center"><p lang="ja" className="text-4xl font-semibold">{q.card.jp!.w}</p></Card>
    <div className="mt-3 grid gap-2 sm:grid-cols-2">{q.options.map((o, k) => <button key={o} onClick={() => pick(o)} className={cn('rounded-xl border bg-panel px-4 py-3 text-left transition-colors', picked == null ? 'hover:border-faint' : o === right ? 'border-ok bg-ok-soft' : o === picked ? 'border-red bg-red-soft' : 'opacity-60')}><span className="mr-2 text-sm text-faint">{k + 1}</span>{o}</button>)}</div>
    {picked != null && <Card className="mt-3 grid gap-3 p-5"><Md br>{q.card.back}</Md><Button v="main" onClick={next}>{i + 1 < run.length ? 'Từ tiếp theo' : 'Xem kết quả'}</Button></Card>}
  </div>
}
