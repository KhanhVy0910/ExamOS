import { clsx, type ClassValue } from 'clsx'
import { twMerge } from 'tailwind-merge'
export const cn = (...a: ClassValue[]) => twMerge(clsx(a))
export function shuffled<T>(a: T[], rnd = Math.random) { const x = [...a]; for (let i = x.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [x[i], x[j]] = [x[j], x[i]] } return x }
export const nf = (n: number, d = 0) => n.toLocaleString('vi-VN', { maximumFractionDigits: d })
export const pct = (a: number, b: number) => (b ? Math.round((a / b) * 100) : 0)
export const clock = (s: number) => { s = Math.max(0, Math.floor(s)); const h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, x = String(s % 60).padStart(2, '0'); return h ? `${h}:${String(m).padStart(2, '0')}:${x}` : `${m}:${x}` }
export const dur = (s: number) => { const m = Math.round(s / 60); return m < 1 ? (s > 0 ? 'dưới 1 phút' : '0 phút') : m < 60 ? `${m} phút` : `${Math.floor(m / 60)} giờ${m % 60 ? ` ${m % 60} phút` : ''}` }
export const dateVi = (d: string | number | Date, o: Intl.DateTimeFormatOptions = { day: '2-digit', month: '2-digit' }) => new Date(typeof d === 'string' ? d + 'T00:00:00' : d).toLocaleDateString('vi-VN', o).replace(/(\d)-(?=\d)/g, '$1/')
export const reducedMotion = () => matchMedia('(prefers-reduced-motion: reduce)').matches
