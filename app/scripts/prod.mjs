// Máy chủ cho bản đưa lên mạng (Railway). Cần build trước. Biến môi trường: PORT, ADMIN_PASSWORD, DATA_DIR.
import { createServer } from 'node:http'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { devices } from './devices.mjs'
import { filesMiddleware, sendFile } from './serve-files.mjs'
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..'), DIST = join(ROOT, 'dist')
const PORT = Number(process.env.PORT) || 5180
// Trên Railway phải gắn volume, nếu không danh sách thiết bị mất sau mỗi lần triển khai
const dir = process.env.DATA_DIR || process.env.RAILWAY_VOLUME_MOUNT_PATH || join(ROOT, '.data')
const guard = devices({ dir, password: process.env.ADMIN_PASSWORD })
createServer((req, res) => guard(req, res, () => filesMiddleware(req, res, () => {
  let u; try { u = decodeURIComponent((req.url || '/').split('?')[0]) } catch { res.statusCode = 400; return res.end() }
  if (/\.\w+$/.test(u)) return sendFile(req, res, DIST, u.slice(1), u.startsWith('/static/') ? 'public, max-age=31536000, immutable' : 'no-cache')
  sendFile(req, res, DIST, 'index.html')
}))).listen(PORT, '0.0.0.0', () => console.log('ExamOS listening on', PORT, '· dữ liệu thiết bị:', dir))
