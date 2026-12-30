import { memo, useEffect, useId, useState, type ReactNode } from 'react'
import Markdown from 'react-markdown'
import gfm from 'remark-gfm'
import math from 'remark-math'
import breaks from 'remark-breaks'
import katex from 'rehype-katex'
import hl from 'rehype-highlight'
import { Zoomable } from './Zoom'
import { cn } from '@/lib/util'
import { figure } from '@/lib/figures'

let seq = 0
/** Sơ đồ rộng hơn khung thì co lại, tối đa còn 60% để chữ vẫn đọc được, quá nữa mới cuộn ngang. */
const fit = (s: string) => { const w = +(/viewBox="\S+ \S+ (\S+)/.exec(s)?.[1] || 0); return w ? s.replace('<svg ', `<svg data-fit style="width:${w}px;height:auto;max-width:max(100%,${Math.round(w * .6)}px)" `) : s }
function Mermaid({ code }: { code: string }) {
  const id = 'm' + useId().replace(/\W/g, ''), [svg, set] = useState(''), [err, setErr] = useState(false), [dark, setDark] = useState(() => document.documentElement.classList.contains('dark'))
  useEffect(() => { const o = new MutationObserver(() => setDark(document.documentElement.classList.contains('dark'))); o.observe(document.documentElement, { attributeFilter: ['class'] }); return () => o.disconnect() }, [])
  useEffect(() => {
    let on = true
    import('mermaid').then(async ({ default: m }) => { m.initialize({ startOnLoad: false, securityLevel: 'strict', flowchart: { useMaxWidth: false }, sequence: { actorMargin: 24, width: 120 }, theme: dark ? 'dark' : 'neutral', fontFamily: 'Be Vietnam Pro' }); const r = await m.render(id + ++seq, code); if (on) set(fit(r.svg)) }).catch(() => on && setErr(true))
    return () => { on = false }
  }, [code, dark, id])
  if (err) return <pre><code>{code}</code></pre>
  return svg ? <div className="my-4 overflow-x-auto [&_svg]:mx-auto" dangerouslySetInnerHTML={{ __html: svg }} /> : <div className="skeleton my-4 h-40" />
}
const text = (n: ReactNode): string => typeof n === 'string' ? n : Array.isArray(n) ? n.map(text).join('') : n && typeof n === 'object' && 'props' in n ? text((n.props as { children?: ReactNode }).children) : ''
export const slug = (s: string) => 'h-' + s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')
const comps = {
  h2: ({ children }: { children?: ReactNode }) => <h2 id={slug(text(children))}>{children}</h2>,
  h3: ({ children }: { children?: ReactNode }) => <h3 id={slug(text(children))}>{children}</h3>,
  table: ({ children }: { children?: ReactNode }) => <div className="tbl"><table>{children}</table></div>,
  img: ({ src, alt }: { src?: string; alt?: string }) => <Zoomable src={src || ''} caption={alt || ''} />,
  a: ({ href, children }: { href?: string; children?: ReactNode }) => /^(https?:)?\/\//.test(href || '') ? <a href={href} target="_blank" rel="noreferrer">{children}</a> : <span>{children}</span>,
  pre: ({ children }: { children?: ReactNode }) => { const p = (children as { props?: { className?: string; children?: ReactNode } })?.props; const lang = /language-(\w+)/.exec(p?.className || '')?.[1]; if (lang === 'mermaid') return <Mermaid code={text(p!.children)} />; const f = lang && figure(lang, text(p!.children)); return f ? <div className="fig" tabIndex={0} dangerouslySetInnerHTML={{ __html: lang === 'uc' || lang === 'dothi' ? fit(f) : f }} /> : <pre tabIndex={0}>{children}</pre> },
}
const R = [gfm, [math, { singleDollarTextMath: true }]] as never[], RB = [...R, breaks] as never[], H = [[katex, { strict: false, throwOnError: false }], [hl, { plainText: ['mermaid', 'text', 'song', 'mang', 'uc', 'dothi', 'svg'] }]] as never[]
/** Nội dung là tệp của ExamOS trên máy, không phải dữ liệu người lạ nhập, nên khối svg được chèn thẳng.
 * Hiển thị Markdown + LaTeX + bảng + mã + sơ đồ. `br` giữ xuống dòng đơn (đề thi). */
export const Md = memo(function Md({ children, br, inline, className }: { children: string; br?: boolean; inline?: boolean; className?: string }) {
  return <div className={cn('md', inline && 'inline-md', className)}><Markdown remarkPlugins={br ? RB : R} rehypePlugins={H} components={comps as never}>{children}</Markdown></div>
})
