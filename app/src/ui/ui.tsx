// Bộ thành phần giao diện theo cách làm của shadcn/ui: mã nằm trong dự án, hành vi lấy từ Radix.
import { Dialog as D, DropdownMenu as M, Switch as S, Tabs as T, Tooltip as Tip } from 'radix-ui'
import { Check, ChevronDown, X, type LucideIcon } from 'lucide-react'
import { motion } from 'motion/react'
import type { ButtonHTMLAttributes, ComponentProps, ReactNode } from 'react'
import { cn } from '@/lib/util'

const V = {
  main: 'bg-main text-main-ink hover:brightness-110', line: 'border bg-panel hover:bg-sunk', ghost: 'hover:bg-sunk text-soft hover:text-ink', red: 'bg-red text-white dark:text-[#2a0d10] hover:brightness-110', soft: 'bg-main-soft text-main hover:brightness-97 dark:hover:brightness-115',
}
export const btn = (v: keyof typeof V = 'line', size: 'sm' | 'md' | 'icon' = 'md', c?: string) => cn('inline-flex items-center justify-center gap-2 rounded-lg font-medium whitespace-nowrap transition duration-150 active:scale-[.98] disabled:opacity-45 disabled:pointer-events-none', size === 'sm' ? 'h-8 px-3 text-sm' : size === 'icon' ? 'size-9' : 'h-10 px-4 text-[.94rem]', V[v], c)
export function Button({ v, size, className, ...p }: ButtonHTMLAttributes<HTMLButtonElement> & { v?: keyof typeof V; size?: 'sm' | 'md' | 'icon' }) { return <button type="button" {...p} className={btn(v, size, className)} /> }
export const Card = ({ className, ...p }: ComponentProps<'div'>) => <div {...p} className={cn('rounded-xl border bg-panel shadow-card', className)} />
export const Badge = ({ tone = 'plain', className, ...p }: ComponentProps<'span'> & { tone?: 'plain' | 'ok' | 'red' | 'warn' | 'main' }) => <span {...p} className={cn('inline-flex items-center gap-1 rounded-md px-2 py-0.5 text-xs font-medium', { plain: 'bg-sunk text-soft', ok: 'bg-ok-soft text-ok', red: 'bg-red-soft text-red', warn: 'bg-warn-soft text-warn', main: 'bg-main-soft text-main' }[tone], className)} />
export const input = 'h-10 w-full rounded-lg border bg-panel px-3 text-[.94rem] placeholder:text-faint focus:outline-2 focus:outline-main'
export const Field = ({ label, children, hint }: { label: string; children: ReactNode; hint?: string }) => <label className="block"><span className="mb-1 block text-sm font-medium">{label}</span>{children}{hint && <span className="mt-1 block text-xs text-faint">{hint}</span>}</label>
export function Select({ className, ...p }: ComponentProps<'select'>) { return <span className={cn('relative block', className)}><select {...p} className={cn(input, 'appearance-none pr-9')} /><ChevronDown className="pointer-events-none absolute top-3 right-3 size-4 text-faint" /></span> }

export function Page({ title, sub, actions, children, wide }: { title: ReactNode; sub?: ReactNode; actions?: ReactNode; children: ReactNode; wide?: boolean }) {
  return <motion.div initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: .22, ease: 'easeOut' }} className={cn('mx-auto w-full px-4 pt-7 pb-16 sm:px-8', wide ? 'max-w-[1440px]' : 'max-w-6xl')}>
    <div className="mb-6 flex flex-wrap items-end justify-between gap-x-6 gap-y-3"><div className="min-w-0"><h1 className="text-[1.7rem] leading-tight font-bold">{title}</h1>{sub && <p className="mt-1 max-w-[70ch] text-soft">{sub}</p>}</div>{actions && <div className="flex flex-wrap items-center gap-2">{actions}</div>}</div>{children}
  </motion.div>
}
export const Section = ({ title, more, children, className }: { title: ReactNode; more?: ReactNode; children: ReactNode; className?: string }) => <section className={className}><div className="mb-3 flex items-baseline justify-between gap-3"><h2 className="text-lg font-semibold">{title}</h2>{more}</div>{children}</section>
export function Empty({ icon: I, title, children }: { icon: LucideIcon; title: string; children?: ReactNode }) { return <div className="grid justify-items-center gap-2 rounded-xl border border-dashed px-6 py-10 text-center"><I className="size-7 text-faint" /><p className="font-semibold">{title}</p><div className="max-w-[52ch] text-soft">{children}</div></div> }
export function Bar({ value, color = 'var(--main)', className, label }: { value: number; color?: string; className?: string; label?: string }) {
  const v = Math.min(100, Math.max(0, value))
  return <div role="progressbar" aria-label={label || 'Tiến độ'} aria-valuenow={Math.round(v)} aria-valuemin={0} aria-valuemax={100} className={cn('h-2 overflow-hidden rounded-full bg-sunk', className)}><motion.div className="h-full rounded-full" style={{ background: color }} initial={{ width: 0 }} animate={{ width: v + '%' }} transition={{ duration: .6, ease: 'easeOut' }} /></div>
}
export function Segmented<K extends string>({ value, onChange, items, label }: { value: K; onChange: (k: K) => void; items: { k: K; t: ReactNode }[]; label: string }) {
  return <div role="radiogroup" aria-label={label} className="inline-flex flex-wrap rounded-lg bg-sunk p-1">{items.map(i => <button key={i.k} type="button" role="radio" aria-checked={value === i.k} onClick={() => onChange(i.k)} className={cn('relative rounded-md px-3 py-1.5 text-sm font-medium transition-colors', value === i.k ? 'text-ink' : 'text-soft hover:text-ink')}>{value === i.k && <motion.span layoutId={'seg-' + label} className="absolute inset-0 rounded-md bg-panel shadow-sm" transition={{ type: 'spring', bounce: .15, duration: .35 }} />}<span className="relative">{i.t}</span></button>)}</div>
}
export const Chip = ({ on, children, ...p }: ButtonHTMLAttributes<HTMLButtonElement> & { on: boolean }) => <button type="button" aria-pressed={on} {...p} className={cn('inline-flex items-center gap-1.5 rounded-lg border px-2.5 py-1 text-left text-sm transition-colors', on ? 'border-main bg-main-soft font-medium text-main' : 'bg-panel text-soft hover:bg-sunk hover:text-ink')}>{on && <Check className="size-3.5 shrink-0" />}{children}</button>
export const Toggle = ({ on, onChange, children }: { on: boolean; onChange: (b: boolean) => void; children: ReactNode }) => <label className="flex cursor-pointer items-center gap-3 py-1.5"><S.Root checked={on} onCheckedChange={onChange} className="relative h-6 w-10 shrink-0 rounded-full bg-line transition-colors data-[state=checked]:bg-main"><S.Thumb className="block size-5 translate-x-0.5 rounded-full bg-white shadow transition-transform data-[state=checked]:translate-x-[1.1rem]" /></S.Root><span>{children}</span></label>
export function Dialog({ open, onOpenChange, title, desc, children, wide }: { open: boolean; onOpenChange: (b: boolean) => void; title: string; desc?: string; children: ReactNode; wide?: boolean }) {
  return <D.Root open={open} onOpenChange={onOpenChange}><D.Portal><D.Overlay className="fixed inset-0 z-50 animate-[fade_.15s] bg-black/45" /><D.Content {...(desc ? {} : { 'aria-describedby': undefined })} className={cn('fixed top-1/2 left-1/2 z-50 max-h-[88vh] w-[calc(100vw-2rem)] -translate-x-1/2 -translate-y-1/2 animate-[pop_.18s_ease-out] overflow-y-auto rounded-2xl border bg-panel p-6 shadow-2xl', wide ? 'max-w-3xl' : 'max-w-lg')}>
    <D.Title className="pr-8 text-lg font-semibold">{title}</D.Title>{desc && <D.Description className="mt-1 text-soft">{desc}</D.Description>}<div className="mt-4">{children}</div><D.Close className={btn('ghost', 'icon', 'absolute top-4 right-4')} aria-label="Đóng"><X className="size-4" /></D.Close></D.Content></D.Portal></D.Root>
}
export const Tabs = T
export function TabBar({ items }: { items: { k: string; t: ReactNode }[] }) { return <T.List className="mb-5 flex gap-1 overflow-x-auto border-b">{items.map(i => <T.Trigger key={i.k} value={i.k} className="-mb-px border-b-2 border-transparent px-3.5 py-2.5 font-medium whitespace-nowrap text-soft transition-colors hover:text-ink data-[state=active]:border-main data-[state=active]:text-ink">{i.t}</T.Trigger>)}</T.List> }
export function Tooltip({ text, children }: { text: string; children: ReactNode }) { return <Tip.Provider delayDuration={300}><Tip.Root><Tip.Trigger asChild>{children}</Tip.Trigger><Tip.Portal><Tip.Content sideOffset={6} className="z-50 max-w-xs rounded-md bg-ink px-2.5 py-1.5 text-xs text-bg shadow-lg">{text}</Tip.Content></Tip.Portal></Tip.Root></Tip.Provider> }
export { M as Menu }
export const Dot = ({ color, className }: { color: string; className?: string }) => <span aria-hidden className={cn('inline-block size-2.5 shrink-0 rounded-full', className)} style={{ background: color }} />
export const Skeleton = ({ className }: { className?: string }) => <div className={cn('skeleton', className)} />
export const PageSkeleton = () => <div className="mx-auto max-w-6xl px-8 pt-8" role="status" aria-label="Đang tải"><Skeleton className="mb-3 h-8 w-64" /><Skeleton className="mb-8 h-5 w-96 max-w-full" /><div className="grid gap-4 md:grid-cols-3"><Skeleton className="h-36" /><Skeleton className="h-36" /><Skeleton className="h-36" /></div><Skeleton className="mt-6 h-72" /></div>
/** Tờ lịch bloc đếm ngược. */
export function Bloc({ top, num, bottom, red, className }: { top: string; num: ReactNode; bottom: string; red?: boolean; className?: string }) {
  return <div className={cn('bloc w-24 shrink-0 overflow-hidden rounded-lg border bg-panel text-center shadow-card', className)}><div className={cn('pt-2 pb-1 text-xs font-semibold', red ? 'bg-red text-white dark:text-[#2a0d10]' : 'bg-main text-main-ink')}>{top}</div><div className={cn('font-num text-[3.2rem] leading-[1.05] font-extrabold tabular-nums', red ? 'text-red' : 'text-main')}>{num}</div><div className="pb-1.5 text-xs text-soft">{bottom}</div></div>
}
