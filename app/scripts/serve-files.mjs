// Phục vụ dữ liệu ngoài thư mục app: /kb (JSON đã tách), /kb-assets (ảnh), /materials (PDF gốc). Chỉ đọc.
import { createReadStream, statSync, readFileSync } from 'node:fs'
import { join, dirname, normalize, extname, sep } from 'node:path'
import { fileURLToPath } from 'node:url'
import { gzipSync } from 'node:zlib'
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..')
const MOUNT = { '/kb/': join(ROOT, '.generated/kb'), '/kb-assets/': join(ROOT, '../knowledge-base/assets'), '/materials/': join(ROOT, '../input-materials') }
export const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.woff2': 'font/woff2', '.woff': 'font/woff', '.pdf': 'application/pdf', '.ico': 'image/x-icon' }
const zipped = new Map() // bản nén gần nhất của từng tệp
export function sendFile(req, res, base, rel, cache = 'no-cache') {
  const p = normalize(join(base, rel)), type = MIME[extname(p).toLowerCase()]
  if (!(p + sep).startsWith(normalize(base) + sep) || !type) { res.statusCode = 404; return res.end() }
  let st; try { st = statSync(p); if (!st.isFile()) throw 0 } catch { res.statusCode = 404; return res.end() }
  const tag = `"${st.size}-${Math.round(st.mtimeMs)}"`
  res.setHeader('Content-Type', type); res.setHeader('ETag', tag); res.setHeader('Cache-Control', cache); res.setHeader('X-Content-Type-Options', 'nosniff')
  if (req.headers['if-none-match'] === tag) { res.statusCode = 304; return res.end() }
  if (/json|javascript|css|html|svg/.test(type) && /gzip/.test(req.headers['accept-encoding'] || '')) { res.setHeader('Content-Encoding', 'gzip'); const old = zipped.get(p), z = old?.tag === tag ? old.z : gzipSync(readFileSync(p)); zipped.set(p, { tag, z }); return res.end(z) }
  // PDF cần Range để mở nhanh đúng trang
  res.setHeader('Accept-Ranges', 'bytes')
  const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.range || '')
  if (m && (m[1] || m[2])) {
    const a = m[1] ? +m[1] : Math.max(0, st.size - +m[2]), b = m[1] && m[2] ? Math.min(+m[2], st.size - 1) : st.size - 1
    if (a > b) { res.statusCode = 416; res.setHeader('Content-Range', `bytes */${st.size}`); return res.end() }
    res.statusCode = 206; res.setHeader('Content-Range', `bytes ${a}-${b}/${st.size}`); res.setHeader('Content-Length', b - a + 1)
    return createReadStream(p, { start: a, end: b }).pipe(res)
  }
  res.setHeader('Content-Length', st.size); createReadStream(p).pipe(res)
}
export function filesMiddleware(req, res, next) {
  let u; try { u = decodeURIComponent((req.url || '/').split('?')[0]) } catch { res.statusCode = 400; return res.end() }
  for (const [k, base] of Object.entries(MOUNT)) if (u.startsWith(k)) return req.method === 'GET' || req.method === 'HEAD' ? sendFile(req, res, base, u.slice(k.length)) : (res.statusCode = 405, res.end())
  next()
}
