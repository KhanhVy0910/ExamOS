// Khởi động ExamOS: cập nhật dữ liệu, build lại nếu mã nguồn đổi, mở trình duyệt. Chỉ nghe trên máy này.
import { createServer } from 'node:http'
import { existsSync, statSync, readdirSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { spawn } from 'node:child_process'
import { buildData } from './build-data.mjs'
import { filesMiddleware, sendFile } from './serve-files.mjs'
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..'), DIST = join(ROOT, 'dist')
// Cổng cố định: IndexedDB gắn với địa chỉ, đổi cổng là không thấy dữ liệu cũ
const PORT = Number(process.env.EXAMOS_PORT) || 5180, URL_ = `http://localhost:${PORT}`
const open = () => { if (!process.argv.includes('--no-open')) spawn('cmd', ['/c', 'start', '', URL_], { stdio: 'ignore', detached: true, windowsHide: true }).unref() }
const newest = d => Math.max(0, ...readdirSync(d, { withFileTypes: true }).map(e => e.isDirectory() ? newest(join(d, e.name)) : statSync(join(d, e.name)).mtimeMs))
buildData()
const need = !existsSync(join(DIST, 'index.html')) || statSync(join(DIST, 'index.html')).mtimeMs < Math.max(newest(join(ROOT, 'src')), ...['index.html', 'vite.config.ts', 'package.json'].map(f => statSync(join(ROOT, f)).mtimeMs))
if (need) { console.log('Đang dựng giao diện, chờ vài giây…'); const { build } = await import('vite'); await build({ root: ROOT, logLevel: 'warn' }) }
const srv = createServer((req, res) => {
  const h = (req.headers.host || '').replace(/:\d+$/, '')
  if (h !== 'localhost' && h !== '127.0.0.1') { res.statusCode = 403; return res.end() }
  filesMiddleware(req, res, () => {
    let u; try { u = decodeURIComponent((req.url || '/').split('?')[0]) } catch { res.statusCode = 400; return res.end() }
    if (/\.\w+$/.test(u)) return sendFile(req, res, DIST, u.slice(1), u.startsWith('/static/') ? 'public, max-age=31536000, immutable' : 'no-cache')
    sendFile(req, res, DIST, 'index.html')
  })
})
srv.on('error', e => { if (e.code === 'EADDRINUSE') { console.log('ExamOS đang chạy sẵn, mở trình duyệt.'); open(); setTimeout(() => process.exit(0), 500) } else throw e })
srv.listen(PORT, 'localhost', () => { console.log(`\nExamOS: ${URL_}\nGiữ cửa sổ này mở khi học. Đóng cửa sổ để tắt.`); open() })
