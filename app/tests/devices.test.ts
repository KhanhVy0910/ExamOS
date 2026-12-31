import { afterAll, beforeAll, expect, test } from 'vitest'
import { createServer, type Server } from 'node:http'
import { mkdtempSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
// @ts-expect-error tệp .mjs không có kiểu
import { devices } from '../scripts/devices.mjs'

const dir = mkdtempSync(join(tmpdir(), 'examos-'))
let srv: Server, U = ''
beforeAll(async () => {
  const guard = devices({ dir, password: 'bi-mat' })
  srv = createServer((req, res) => guard(req, res, () => res.end('web')))
  await new Promise<void>(ok => srv.listen(0, '127.0.0.1', ok))
  U = `http://127.0.0.1:${(srv.address() as { port: number }).port}`
})
afterAll(() => { srv.close(); rmSync(dir, { recursive: true, force: true }) })
const auth = { authorization: 'Basic ' + Buffer.from('admin:bi-mat').toString('base64') }
const list = async () => (await fetch(U + '/admin/api/devices', { headers: auth })).json()
const block = (id: string, blocked: boolean, type = 'application/json') => fetch(U + '/admin/api/block', { method: 'POST', headers: { ...auth, 'content-type': type }, body: JSON.stringify({ id, blocked }) })

test('đếm, chặn, gỡ chặn', async () => {
  const cookie = (await fetch(U + '/api/ping', { method: 'POST' })).headers.get('set-cookie')!.split(';')[0]!
  await fetch(U + '/api/ping', { method: 'POST', headers: { cookie } })
  const L = await list()
  expect(L).toHaveLength(1)
  expect((await block(L[0].id, true)).status).toBe(200)
  expect((await fetch(U + '/', { headers: { cookie } })).status).toBe(403)
  expect((await fetch(U + '/api/ping', { method: 'POST', headers: { cookie } })).status).toBe(403)
  expect((await block(L[0].id, false)).status).toBe(200)
  expect((await fetch(U + '/', { headers: { cookie } })).status).toBe(200)
})
test('trang quản trị cần mật khẩu và kiểu JSON', async () => {
  expect((await fetch(U + '/admin')).status).toBe(401)
  expect((await fetch(U + '/admin/api/devices', { headers: { authorization: 'Basic ' + Buffer.from('admin:sai').toString('base64') } })).status).toBe(401)
  expect((await block((await list())[0].id, true, 'text/plain')).status).toBe(404)
})
