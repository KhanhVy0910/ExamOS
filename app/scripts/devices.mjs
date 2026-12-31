// Đếm và chặn thiết bị. Mỗi trình duyệt nhận một mã trong cookie; danh sách lưu ở <thư mục dữ liệu>/devices.json.
import { readFileSync, writeFileSync, renameSync, mkdirSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createHash, randomUUID, timingSafeEqual } from 'node:crypto'

const PAGE = join(dirname(fileURLToPath(import.meta.url)), 'admin.html')
const ID = /(?:^|;\s*)examos_did=([0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12})(?:;|$)/
const MAX = 5000, ONLINE = 150_000
const BLOCKED = '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Đã bị chặn</title><body style="font:1.1rem system-ui;text-align:center;padding:4rem 1rem"><h1>Thiết bị này đã bị chặn</h1><p>Hãy liên hệ người quản trị nếu bạn cần dùng lại.</p>'
const hash = s => createHash('sha256').update(s).digest()
const send = (res, code, type, body) => { res.statusCode = code; res.setHeader('Content-Type', type + '; charset=utf-8'); res.setHeader('Cache-Control', 'no-store'); res.end(body) }
const json = (res, code, x) => send(res, code, 'application/json', JSON.stringify(x))

export function devices({ dir, password }) {
  const file = join(dir, 'devices.json'), fails = new Map()
  mkdirSync(dir, { recursive: true })
  let list = {}
  // Tệp hỏng hoặc không đọc được thì dừng, không ghi đè mất danh sách chặn
  try { list = JSON.parse(readFileSync(file, 'utf8')) } catch (e) { if (e.code !== 'ENOENT') throw e }
  const save = () => { writeFileSync(file + '.tmp', JSON.stringify(list)); renameSync(file + '.tmp', file) }
  // Railway đặt địa chỉ thật của người dùng vào X-Real-IP
  const ipOf = req => String(req.headers['x-real-ip'] || req.socket.remoteAddress || '')

  function ping(req, res, id) {
    id ||= randomUUID()
    const now = Date.now()
    if (!list[id]) {
      const ids = Object.keys(list)
      if (ids.length >= MAX) { const old = ids.filter(i => !list[i].blocked).sort((a, b) => list[a].last - list[b].last)[0]; if (old) delete list[old] }
      list[id] = { first: now, blocked: false }
    }
    Object.assign(list[id], { last: now, ip: ipOf(req), ua: String(req.headers['user-agent'] || '').slice(0, 300) })
    save()
    const secure = req.headers['x-forwarded-proto'] === 'https' ? '; Secure' : ''
    res.setHeader('Set-Cookie', `examos_did=${id}; Path=/; Max-Age=34560000; HttpOnly; SameSite=Lax${secure}`)
    res.statusCode = 204; res.end()
  }

  function admin(req, res, path, id) {
    if (!password) return send(res, 503, 'text/plain', 'Chưa đặt biến ADMIN_PASSWORD nên trang quản trị đang tắt.')
    const ip = ipOf(req), now = Date.now(), f = fails.get(ip)
    if (f && f.n >= 10 && now - f.at < 900_000) return send(res, 429, 'text/plain', 'Sai mật khẩu quá nhiều lần. Thử lại sau 15 phút.')
    const m = /^Basic (.+)$/.exec(req.headers.authorization || ''), pair = m ? Buffer.from(m[1], 'base64').toString() : ''
    if (!m || !timingSafeEqual(hash(pair.slice(pair.indexOf(':') + 1)), hash(password))) {
      if (m) { if (fails.size > 1000) fails.clear(); fails.set(ip, { n: f && now - f.at < 900_000 ? f.n + 1 : 1, at: now }) }
      res.setHeader('WWW-Authenticate', 'Basic realm="ExamOS admin", charset="UTF-8"')
      return send(res, 401, 'text/plain', 'Cần mật khẩu quản trị.')
    }
    fails.delete(ip)
    if (path === '/admin' && req.method === 'GET') return send(res, 200, 'text/html', readFileSync(PAGE))
    if (path === '/admin/api/devices' && req.method === 'GET') return json(res, 200, Object.entries(list).map(([i, d]) => ({ id: i, ...d, online: !d.blocked && now - d.last < ONLINE, me: i === id })).sort((a, b) => b.last - a.last))
    // Bắt buộc kiểu JSON: trang web khác không gửi được yêu cầu này bằng mật khẩu trình duyệt đã nhớ
    if (path === '/admin/api/block' && req.method === 'POST' && req.headers['content-type'] === 'application/json') {
      let body = ''
      req.on('data', c => { body += c; if (body.length > 1000) req.destroy() })
      req.on('end', () => {
        let x; try { x = JSON.parse(body) } catch { return json(res, 400, {}) }
        if (!Object.hasOwn(list, x?.id) || typeof x.blocked !== 'boolean') return json(res, 404, {})
        list[x.id].blocked = x.blocked; save(); json(res, 200, {})
      })
      return
    }
    json(res, 404, {})
  }

  return (req, res, next) => {
    const path = (req.url || '/').split('?')[0], id = ID.exec(req.headers.cookie || '')?.[1]
    // Trang quản trị không bị chặn, để quản trị viên không tự khóa mình
    if (path === '/admin' || path.startsWith('/admin/')) return admin(req, res, path, id)
    if (id && Object.hasOwn(list, id) && list[id].blocked) return send(res, 403, 'text/html', BLOCKED)
    if (path === '/api/ping' && req.method === 'POST') return ping(req, res, id)
    next()
  }
}
