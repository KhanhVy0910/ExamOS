import { StrictMode, type ComponentType } from 'react'
import { createRoot } from 'react-dom/client'
import { createBrowserRouter, isRouteErrorResponse, Link, RouterProvider, useRouteError } from 'react-router'
import { MotionConfig } from 'motion/react'
import { Shell } from './components/Shell'
import { initTheme } from './lib/theme'
import { startPing } from './lib/ping'
import { btn } from './ui/ui'
import './index.css'
initTheme()
if (import.meta.env.PROD) startPing()
const page = (f: () => Promise<{ default: ComponentType }>) => ({ lazy: async () => ({ Component: (await f()).default }) })
function Oops() {
  const e = useRouteError(), lost = isRouteErrorResponse(e) && e.status === 404
  return <div className="mx-auto grid max-w-lg gap-3 px-6 py-24"><h1 className="text-2xl font-bold">{lost ? 'Không có trang này' : 'Trang gặp lỗi'}</h1><p className="text-soft">{lost ? 'Địa chỉ có thể đã đổi hoặc mục này không còn trong dữ liệu.' : 'Dữ liệu học của bạn vẫn an toàn. Tải lại trang; nếu vẫn lỗi, kiểm tra cửa sổ khởi động ExamOS còn mở không.'}</p>{!lost && <pre className="overflow-x-auto rounded-lg bg-sunk p-3 text-sm">{e instanceof Error ? e.message : String(e)}</pre>}<div className="flex gap-2"><button className={btn('main')} onClick={() => location.reload()}>Tải lại</button><Link to="/" className={btn()}>Về trang Hôm nay</Link></div></div>
}
const router = createBrowserRouter([{ element: <Shell />, errorElement: <Oops />, HydrateFallback: () => null, children: [{ errorElement: <Oops />, children: [
  { path: '/', ...page(() => import('./pages/Home')) },
  { path: '/hoc', ...page(() => import('./pages/Learn')) },
  { path: '/hoc/:sid', ...page(() => import('./pages/LearnSubject')) },
  { path: '/hoc/:sid/:lid', ...page(() => import('./pages/LessonPage')) },
  { path: '/luyen', ...page(() => import('./pages/Practice')) },
  { path: '/luyen/s/:id', ...page(() => import('./pages/PracticeRun')) },
  { path: '/thi', ...page(() => import('./pages/Exams')) },
  { path: '/thi/s/:id', ...page(() => import('./pages/ExamRun')) },
  { path: '/thi/ket-qua/:id', ...page(() => import('./pages/ExamResult')) },
  { path: '/on', ...page(() => import('./pages/Review')) },
  { path: '/lich', ...page(() => import('./pages/Planner')) },
  { path: '/tien-do', ...page(() => import('./pages/Progress')) },
  { path: '/cai-dat', ...page(() => import('./pages/SettingsPage')) },
] }] }])
createRoot(document.getElementById('root')!).render(<StrictMode><MotionConfig reducedMotion="user"><RouterProvider router={router} /></MotionConfig></StrictMode>)
