import { Suspense, useEffect, useState } from 'react'
import { NavLink, Outlet, useLocation, useNavigation } from 'react-router'
import { BookOpen, CalendarDays, ChartLine, GraduationCap, House, Menu, Moon, PanelLeftClose, PanelLeftOpen, PencilLine, Repeat2, Settings, Sun, Timer, UserRound } from 'lucide-react'
import { Button, Dialog, PageSkeleton, Tooltip } from '@/ui/ui'
import { applyTheme } from '@/lib/theme'
import { cn } from '@/lib/util'
import { currentProfile } from '@/lib/profiles'
import { ProfileDialog } from './ProfileDialog'
export const NAV = [
  { to: '/', t: 'Hôm nay', i: House }, { to: '/hoc', t: 'Bài học', i: BookOpen }, { to: '/luyen', t: 'Luyện tập', i: PencilLine }, { to: '/thi', t: 'Thi thử', i: Timer },
  { to: '/on', t: 'Ôn lại', i: Repeat2 }, { to: '/lich', t: 'Lịch học', i: CalendarDays }, { to: '/tien-do', t: 'Tiến độ', i: ChartLine }, { to: '/cai-dat', t: 'Cài đặt', i: Settings },
]
function Links({ slim, onGo }: { slim?: boolean; onGo?: () => void }) {
  return <nav aria-label="Điều hướng chính" className="grid gap-0.5">{NAV.map(({ to, t, i: I }) => {
    const l = <NavLink key={to} to={to} end={to === '/'} onClick={onGo} aria-label={slim ? t : undefined} className={({ isActive }) => cn('flex h-10 items-center gap-3 rounded-lg px-3 font-medium transition-colors', slim && 'justify-center px-0', isActive ? 'bg-main-soft text-main' : 'text-soft hover:bg-sunk hover:text-ink')}><I className="size-[1.15rem] shrink-0" />{!slim && t}</NavLink>
    return slim ? <Tooltip key={to} text={t}><span>{l}</span></Tooltip> : l
  })}</nav>
}
const Logo = ({ slim }: { slim?: boolean }) => <span className="flex items-center gap-2.5 px-2 text-xl font-bold"><span className="grid size-8 place-items-center rounded-md border-t-[7px] border-red bg-main text-main-ink"><GraduationCap className="size-4" /></span>{!slim && 'ExamOS'}</span>
function Account({ slim, onClick }: { slim?: boolean; onClick: () => void }) {
  const { name } = currentProfile()
  return <Button v="ghost" size={slim ? 'icon' : 'md'} className={slim ? undefined : 'w-full justify-start'} onClick={onClick} aria-label={`Đổi tài khoản, đang dùng ${name}`}><UserRound className="size-4 shrink-0" />{!slim && <span className="min-w-0 truncate">{name}</span>}</Button>
}
export function Shell() {
  const [pick, setPick] = useState(false)
  const [slim, setSlim] = useState(() => localStorage.getItem('examos-slim') === '1'), [menu, setMenu] = useState(false), loc = useLocation(), busy = useNavigation().state !== 'idle'
  const [dark, setDark] = useState(() => document.documentElement.classList.contains('dark'))
  useEffect(() => { if (!loc.hash) scrollTo(0, 0) }, [loc.pathname, loc.hash])
  useEffect(() => { const t = NAV.find(n => n.to !== '/' && loc.pathname.startsWith(n.to))?.t; document.title = t ? `${t} · ExamOS` : 'ExamOS' }, [loc.pathname])
  const theme = () => { const d = !document.documentElement.classList.contains('dark'); applyTheme(d ? 'dark' : 'light'); setDark(d) }
  const focus = /^\/(thi|luyen)\/s\//.test(loc.pathname)
  if (focus) return <Suspense fallback={<PageSkeleton />}><Outlet /></Suspense>
  return <div className="min-h-screen lg:flex">
    <a href="#noi-dung" className="sr-only focus:not-sr-only focus:fixed focus:top-2 focus:left-2 focus:z-50 focus:rounded-lg focus:bg-panel focus:p-3">Tới nội dung</a>
    <aside className={cn('sticky top-0 hidden h-screen shrink-0 flex-col border-r bg-panel px-3 py-5 transition-[width] duration-200 lg:flex', slim ? 'w-[4.25rem]' : 'w-56')}>
      <Logo slim={slim} /><div className="mt-7 flex-1"><Links slim={slim} /></div>
      <div className={cn('mb-1', slim && 'flex justify-center')}><Account slim={slim} onClick={() => setPick(true)} /></div>
      <div className={cn('flex gap-1', slim && 'flex-col items-center')}><Button v="ghost" size="icon" onClick={theme} aria-label={dark ? 'Chuyển sang giao diện sáng' : 'Chuyển sang giao diện tối'}>{dark ? <Sun className="size-4" /> : <Moon className="size-4" />}</Button><Button v="ghost" size="icon" onClick={() => { localStorage.setItem('examos-slim', slim ? '0' : '1'); setSlim(!slim) }} aria-label={slim ? 'Mở rộng thanh bên' : 'Thu gọn thanh bên'}>{slim ? <PanelLeftOpen className="size-4" /> : <PanelLeftClose className="size-4" />}</Button></div>
    </aside>
    <header className="top sticky top-0 z-30 flex h-14 items-center justify-between border-b bg-panel px-3 lg:hidden"><Logo /><div className="flex"><Button v="ghost" size="icon" onClick={theme} aria-label="Đổi giao diện sáng tối">{dark ? <Sun className="size-4" /> : <Moon className="size-4" />}</Button><Button v="ghost" size="icon" onClick={() => setMenu(true)} aria-label="Mở menu"><Menu className="size-5" /></Button></div></header>
    <Dialog open={menu} onOpenChange={setMenu} title="ExamOS"><Links onGo={() => setMenu(false)} /><div className="mt-3 border-t pt-3"><Account onClick={() => { setMenu(false); setPick(true) }} /></div></Dialog>
    <ProfileDialog open={pick} onOpenChange={setPick} />
    <main id="noi-dung" className={cn('min-w-0 flex-1 transition-opacity', busy && 'opacity-60')}><Suspense key={loc.pathname} fallback={<PageSkeleton />}><Outlet /></Suspense></main>
  </div>
}
