import { useState } from 'react'
import { Bookmark, Check, CircleHelp, Copy, X } from 'lucide-react'
import { db, type Answer } from '@/lib/db'
import { isAuto, isChoice, looksSame, picksMany } from '@/lib/grade'
import { EXAM_KIND, subjectColor, TYPE_LABEL, useCore } from '@/lib/kb'
import type { AnswerStatus, Difficulty, Question } from '@/lib/types'
import { cn } from '@/lib/util'
import { Badge, Button, Dot, input, Tooltip } from '@/ui/ui'
import { Md } from './Md'
import { Refs } from './Refs'
import { Zoomable } from './Zoom'

const STATUS: Record<AnswerStatus, { t: string; tone: 'ok' | 'warn' | 'red' | 'plain'; d: string } | null> = {
  verified_from_source: { t: 'Đáp án từ nguồn', tone: 'ok', d: 'Tài liệu có đáp án, lời giải hoặc kết quả hệ thống đã chấm.' },
  inferred: { t: 'Đáp án suy luận', tone: 'warn', d: 'Nguồn không có đáp án chính thức hoặc đáp án nguồn có dấu hiệu sai. Nên đối chiếu lại.' },
  generated_key: { t: 'Câu tự soạn', tone: 'plain', d: 'Câu và đáp án do AI soạn từ slide, không phải đề của giảng viên.' },
  not_provided: { t: 'Chưa có đáp án', tone: 'red', d: 'Câu này không tính điểm.' }, no_correct_option: { t: 'Đề không có phương án đúng', tone: 'red', d: 'Đề thiếu hoặc sai phương án. Câu này không tính điểm.' }, test_cases_only: null,
}
export const StatusBadge = ({ s }: { s: AnswerStatus }) => { const x = STATUS[s]; return x && <Tooltip text={x.d}><span tabIndex={0}><Badge tone={x.tone}>{x.t}</Badge></span></Tooltip> }
export function MarkButton({ q, on }: { q: Question; on: boolean }) { return <Button v="ghost" size="icon" aria-pressed={on} aria-label={on ? 'Bỏ đánh dấu câu' : 'Đánh dấu câu'} onClick={() => void (on ? db.marks.delete(q.id) : db.marks.put({ qid: q.id, sid: q.sid, at: Date.now() }))}><Bookmark className={cn('size-4', on && 'fill-main text-main')} /></Button> }
export const SCORES = [{ v: 0, t: 'Chưa đúng' }, { v: .5, t: 'Đúng một phần' }, { v: 1, t: 'Đúng' }]

export function QuestionMeta({ q, diff, reveal }: { q: Question; diff?: { level: Difficulty | null; estimated: boolean }; reveal?: boolean }) {
  const { chapters, subjects } = useCore(), c = chapters.find(c => c.id === q.cid)
  return <div className="flex flex-wrap items-center gap-x-2 gap-y-1.5 text-sm text-soft"><Dot color={subjectColor(q.sid)} /><span>{subjects.find(s => s.id === q.sid)?.short}{c ? `, ${(/^Chương \S+?(?=:)/.exec(c.title)?.[0] ?? `chương ${c.order}`).toLowerCase()}` : ', ngoài chương trình'}</span><Badge>{TYPE_LABEL[q.type]}</Badge>{q.past > 0 && <Badge tone="main">Đã ra trong {q.past} đề</Badge>}{diff?.level && <Badge>{diff.level}{diff.estimated && ' (ước lượng)'}</Badge>}{reveal && <StatusBadge s={q.status} />}</div>
}
export function QuestionBody({ q, value, onChange, reveal, disabled }: { q: Question; value: Answer | undefined; onChange: (a: Answer) => void; reveal: boolean; disabled?: boolean }) {
  const sel = Array.isArray(value) ? value : [], many = picksMany(q), locked = reveal || disabled
  const pick = (k: string) => { if (!locked) onChange(many ? sel.includes(k) ? sel.filter(x => x !== k) : [...sel, k].sort() : [k]) }
  return <div>
    {q.practice && <h2 className="mb-2 text-lg font-semibold">{q.practice.title}</h2>}
    <Md br className="text-[1.05rem]">{q.text}</Md>
    {q.imgs.map((i, n) => <Zoomable key={n} src={i.src} caption={i.caption} />)}
    {isChoice(q) && <div role={many ? 'group' : 'radiogroup'} aria-label="Phương án" className="mt-5 grid gap-2">
      {many && !reveal && <p className="text-sm text-soft">Chọn tất cả phương án đúng.</p>}{q.any && !reveal && <p className="text-sm text-soft">Đề chấp nhận nhiều đáp án, chỉ cần chọn một.</p>}
      {q.options.map((o, i) => {
        const on = sel.includes(o.key), right = reveal && q.answer.includes(o.key), wrong = reveal && q.answer.length > 0 && on && !right
        return <div key={o.key} className={cn('overflow-hidden rounded-xl border bg-panel transition-colors', right ? 'border-ok bg-ok-soft' : wrong ? 'border-red bg-red-soft' : on ? 'border-main bg-main-soft' : !locked && 'hover:border-faint')}>
          <button type="button" role={many ? 'checkbox' : 'radio'} aria-checked={on} aria-disabled={locked} onClick={() => pick(o.key)} className={cn('flex w-full items-start gap-3 px-4 py-3 text-left', locked && 'cursor-default!')}>
            <span className={cn('mt-px grid size-6 shrink-0 place-items-center border text-xs font-semibold', many ? 'rounded-md' : 'rounded-full', right ? 'border-ok bg-ok text-panel' : wrong ? 'border-red bg-red text-panel' : on ? 'border-main bg-main text-main-ink' : 'text-soft')}>{right ? <Check className="size-3.5" /> : wrong ? <X className="size-3.5" /> : o.key}</span>
            <span className="min-w-0 flex-1"><Md br>{o.text}</Md>{o.img && <img src={o.img.src} alt={o.img.caption || `Phương án ${o.key}`} className="mt-2 max-h-64 rounded border bg-white" />}{reveal && <span className="sr-only">{right ? ' (đáp án đúng)' : wrong ? ' (bạn chọn, sai)' : ''}</span>}</span>
            {!locked && <kbd className="mt-0.5 hidden font-mono text-xs text-faint sm:block">{i + 1}</kbd>}
          </button>
        </div>
      })}</div>}
    {q.practice && <Coding q={q} />}
    {!isChoice(q) && !q.practice && <label className="mt-5 block"><span className="mb-1 block text-sm font-medium">{q.type === 'essay' ? 'Bài làm hoặc dàn ý' : 'Câu trả lời'}</span><textarea rows={q.type === 'essay' ? 7 : 2} value={typeof value === 'string' ? value : ''} readOnly={locked} onChange={e => onChange(e.target.value)} className={cn(input, 'h-auto py-2.5')} placeholder="Viết ra trước khi xem đáp án để nhớ lâu hơn" /></label>}
  </div>
}
function Coding({ q }: { q: Question }) {
  const p = q.practice!, [ok, setOk] = useState<string | null>(null)
  const copy = (k: string, t: string) => void navigator.clipboard.writeText(t).then(() => { setOk(k); setTimeout(() => setOk(null), 1500) })
  return <div className="mt-5 grid gap-4">
    {([['Dữ liệu vào', p.input_format], ['Kết quả ra', p.output_format], ['Ràng buộc', p.constraints]] as const).map(([t, x]) => x && <div key={t}><h3 className="mb-1 font-semibold">{t}</h3><Md br>{x}</Md></div>)}
    <div><h3 className="font-semibold">Test mẫu</h3><p className="mb-2 text-sm text-soft">Viết và chạy code trên máy, dán từng dữ liệu vào rồi so kết quả. Khoảng trắng thừa không tính là sai.</p><div className="grid gap-3">{p.tests.map(t => <div key={t.test} className="grid overflow-hidden rounded-xl border bg-panel md:grid-cols-2">{([['Vào', t.input], ['Ra', t.output]] as const).map(([l, x], i) => <div key={l} className={cn('min-w-0', i && 'border-t md:border-t-0 md:border-l')}><div className="flex items-center justify-between border-b bg-sunk px-3 py-1 text-sm"><span>{l} {t.test}</span><button type="button" onClick={() => copy(l + t.test, x)} className="inline-flex items-center gap-1 text-soft hover:text-ink">{ok === l + t.test ? <Check className="size-3.5" /> : <Copy className="size-3.5" />}{ok === l + t.test ? 'Đã chép' : 'Chép'}</button></div><pre tabIndex={0} className="max-h-56 overflow-auto p-3 font-mono text-[.84rem]">{x}</pre></div>)}</div>)}</div></div>
  </div>
}
const H = ({ children }: { children: React.ReactNode }) => <h3 className="mb-2 font-semibold">{children}</h3>
/** Lời giải: đáp án, giải thích, phương án sai, kiến thức cần nhớ; tài liệu chỉ là phần bổ sung ở cuối. */
export function Explain({ q, value }: { q: Question; value?: Answer }) {
  const same = typeof value === 'string' && looksSame(q, value), src = Array.isArray(q.srcAnswer) ? q.srcAnswer.join(', ') : typeof q.srcAnswer === 'string' ? q.srcAnswer : null
  const seen = q.seen.filter(x => !q.refs.some(r => r.s === x.s))
  const right = q.options.filter(o => q.answer.includes(o.key)), wrong = isAuto(q) ? q.options.filter(o => !q.answer.includes(o.key) && q.whyNot[o.key]) : [], rightWhy = right.filter(o => q.whyNot[o.key])
  const short = !isChoice(q) && !!q.answerText && (!q.sol || q.answerText.length <= 160), has = q.sol || q.why || (!isChoice(q) && q.answerText) || q.srcWhy, more = q.alt.length > 0 || q.conflict || q.srcWhy || (q.note && q.noteUser)
  return <div className="grid gap-6">
    {isChoice(q) && !isAuto(q) && <p className="flex items-start gap-2 rounded-xl bg-warn-soft p-3 text-warn"><CircleHelp className="mt-0.5 size-4 shrink-0" />{q.status === 'no_correct_option' ? 'Không phương án nào trong đề đúng, nên câu này không tính điểm.' : 'Tài liệu không có đáp án cho câu này, nên không tính điểm.'}</p>}
    {right.length > 0 && <div className="rounded-xl bg-ok-soft p-4"><p className="mb-1 text-sm font-semibold text-ok">{q.any ? 'Đáp án được chấp nhận' : 'Đáp án đúng'}</p><ul className="grid gap-1">{right.map(o => <li key={o.key} className="flex gap-2"><b>{o.key}.</b><Md br className="min-w-0">{o.text || 'Xem hình ở phương án'}</Md></li>)}</ul></div>}
    {short && <div className="rounded-xl bg-ok-soft p-4"><p className="mb-1 text-sm font-semibold text-ok">Đáp án{same && ', trùng với bài của bạn'}</p><Md br>{q.answerText!}</Md></div>}
    {(q.sol || q.why) && <div><H>Lời giải</H>{q.sol ? <Md className="sol">{q.sol}</Md> : <Md br>{q.why!}</Md>}{rightWhy.map(o => <div key={o.key} className="mt-2 flex gap-2"><b>{o.key}.</b><Md className="min-w-0">{q.whyNot[o.key]}</Md></div>)}</div>}
    {!has && !q.practice && <p className="text-soft">Chưa có đáp án hoặc lời giải cho câu này.</p>}
    {wrong.length > 0 && <div><H>Xét từng phương án còn lại</H><ul className="grid gap-3">{wrong.map(o => <li key={o.key} className="flex gap-3"><span className="mt-0.5 grid size-6 shrink-0 place-items-center rounded-full border text-xs font-semibold text-soft">{o.key}</span><div className="min-w-0">{o.text && <Md br className="font-medium">{o.text}</Md>}<Md className="mt-0.5 text-soft">{q.whyNot[o.key]}</Md></div></li>)}</ul></div>}
    {!q.sol && !!q.know?.length && <div className="rounded-xl bg-sunk p-4"><H>Kiến thức cần nhớ</H><dl className="grid gap-3">{q.know.map(k => <div key={k.t}><dt className="font-medium"><Md inline>{k.t}</Md></dt><dd className="text-soft"><Md>{k.md}</Md></dd></div>)}</dl></div>}
    {(q.refs.length > 0 || q.seen.length > 0 || q.refNote || more) && <div className="grid gap-2 border-t pt-4"><p className="text-sm font-medium text-soft">Tài liệu tham khảo</p><Refs refs={q.refs} />{seen.length > 0 && <Refs refs={seen.slice(0, 4)} label="Xuất hiện trong" />}{q.refNote && !q.refs.length && <p className="text-sm text-faint">{q.refNote}</p>}
      {q.conflict && <p className="rounded-xl bg-warn-soft p-3 text-[.94rem] text-warn">Tài liệu gốc ghi đáp án {src || 'khác'}. Đáp án ở đây đã được đổi vì lý do nêu trong lời giải.</p>}
      {(q.alt.length > 0 || q.srcWhy || (q.note && q.noteUser)) && <details className="text-soft"><summary className="text-sm">Nội dung gốc trong tài liệu</summary><div className="mt-2 grid gap-3 text-[.94rem]">{q.srcWhy && <Md br>{q.srcWhy}</Md>}{q.alt.map((a, i) => <Md br key={i}>{a}</Md>)}{q.note && q.noteUser && <Md br>{q.note}</Md>}</div></details>}</div>}
  </div>
}
export const examTitle = (e: { title: string; kind: string; term: string | null }) => { const t = e.title.replace(/[_-]+/g, ' ').replace(/\s+/g, ' ').trim(); const p = t.match(/page (\d+) of (\d+)/); return e.term && ['cuoi_ky', 'giua_ky'].includes(e.kind) ? `${EXAM_KIND[e.kind]} ${e.term}${p ? `, trang ${p[1]}/${p[2]}` : ''}` : t }
/** Hai dòng đầu của đề, vẫn hiện đúng công thức; bỏ bảng và khối mã. */
export function QuestionPreview({ q }: { q: Question }) {
  const t = q.practice?.title || q.text.split(/\n\||\n?```|\n?\$\$|\n?!\[/)[0].replace(/\s*\n\s*(?:[-*] )?/g, ' ').replace(/^(?:#+|[-*>])\s+/, '').trim() || 'Xem đề trong ảnh hoặc bảng'
  return <span className="line-clamp-2"><Md inline>{t}</Md></span>
}
