import { readFileSync } from 'node:fs'
import { seed } from '../seed.mjs'
const start = async (p, U) => { await p.goto(U + '/cai-dat'); await p.getByText('Mục tiêu').first().waitFor() }
export default {
  async 'hom-nay'({ p, U, assert, idb }) {
    await p.goto(U + '/'); await p.getByText('Hôm nay chưa có buổi học nào').waitFor(); await p.getByText('Nên ưu tiên').waitFor(); await seed(p); await p.reload()
    await p.getByRole('checkbox', { name: /Luyện câu hỏi: Mạng/ }).click(); await p.waitForTimeout(200); assert.equal((await idb('events')).find(e => e.id === 'e2').done, true); await p.getByText('Đang đọc, tới 42%').waitFor(); await p.getByText('3 thẻ', { exact: true }).waitFor()
    await p.getByRole('link', { name: /Kỹ thuật truyền thông/ }).first().click(); await p.waitForURL('**/hoc/ce')
  },
  async 'tien-do'({ p, U, assert }) {
    await p.goto(U + '/tien-do'); await p.getByText('Chưa có dữ liệu học').waitFor(); await seed(p); await p.reload(); await p.locator('.recharts-bar-rectangle').first().waitFor(); assert.equal(await p.locator('.recharts-surface').count() >= 2, true)
    await p.getByRole('radio', { name: '30 ngày' }).click(); await p.getByLabel('Môn', { exact: true }).selectOption('os'); await p.getByText('Từng chương: Hệ điều hành').waitFor(); await p.getByLabel('Môn', { exact: true }).selectOption(''); await p.getByText('8', { exact: true }).last().waitFor()
  },
  async 'sao-luu'({ p, U, assert, idb }) {
    await start(p, U); const n = await seed(p); await p.reload(); const [d] = await Promise.all([p.waitForEvent('download'), p.getByRole('button', { name: 'Tải bản sao lưu' }).click()]), f = await d.path(), j = JSON.parse(readFileSync(f, 'utf8')); assert.equal(j.data.attempts.length, n); const file = { name: 'a.json', mimeType: 'application/json', buffer: readFileSync(f) }
    await p.getByRole('button', { name: 'Xóa toàn bộ' }).click(); await p.getByRole('dialog').getByRole('textbox').fill('xoa'); await p.getByRole('button', { name: 'Xóa', exact: true }).click(); await p.getByText('Đã xóa dữ liệu').waitFor(); assert.equal((await idb('attempts')).length, 0)
    await p.getByLabel('Tệp sao lưu').setInputFiles({ name: 'x.json', mimeType: 'application/json', buffer: Buffer.from('{"a":1}') }); await p.getByRole('alert').filter({ hasText: 'không phải tệp sao lưu' }).waitFor()
    await p.getByLabel('Tệp sao lưu').setInputFiles(file); await p.getByText('Trong tệp').waitFor(); assert.equal((await idb('attempts')).length, 0, 'chưa ghi khi mới xem trước'); await p.getByText('Thay toàn bộ').first().click(); await p.getByRole('button', { name: 'Thay toàn bộ' }).click(); await p.getByText('Đã khôi phục').waitFor(); assert.equal((await idb('attempts')).length, n); assert.equal((await idb('events')).length, 3)
  },
}
